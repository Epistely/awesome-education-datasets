"""Build the relational index and bilingual PISA reading guides."""
import datetime
import re
from urllib.parse import urlsplit

YEARS = [2000, 2003, 2006, 2009, 2012, 2015, 2018, 2022, 2025]
KINDS = {'item':'Item 题项', 'sampling':'Sampling 抽样',
         'standardised':'Standardised 标准化', 'index':'Index 指数'}
DOCS = {'database':'OECD database 数据库', 'q':'Student form 学生卷',
        'B':'Form B', 'C':'Form C', 'UH':'Form UH', 'b':'Codebook 代码本',
        'syntax':'SPSS syntax 导入语法'}


def validate_pisa(data):
    def need(ok, where):
        if not ok:
            raise ValueError(where)

    def official(url):
        p = urlsplit(url)
        return (p.scheme == 'https' and p.netloc in {'www.oecd.org','webfs.oecd.org'}
                and not re.search(r'[\s()<>]', url))

    need(datetime.date.fromisoformat(data['checked']) <= datetime.date.today(), 'date')
    need(official(data['index']) and official(data['policy']), 'OECD')
    need(data['puf'] == 'https://survey.oecd.org/index.php?r=survey/index&sid=197663&lang=en', 'PUF')
    need([c['year'] for c in data['cycles']] == YEARS, 'coverage')
    for c in data['cycles']:
        y = c['year']
        need(re.fullmatch(r'[A-Za-z0-9_]+\.zip',c['archive']), y)
        required = {'q','b','database'}
        if y < 2015:
            required.add('syntax')
        if y == 2012:
            required.update(('B','C','UH'))
        need(set(c['documents']) == required, y)
        need(bool(c['sheet']) == (y >= 2015), y)
        need(all(c['note'][k].strip() for k in ('en','zh')), y)
        for key, doc in c['documents'].items():
            need(official(doc['url']), key)
            if key == 'database':
                need(doc['url'].endswith(f'/pisa-{y}-database.html'), y)
            else:
                need(re.fullmatch('[0-9a-f]{64}',doc['sha256']), key)
        seen = set()
        for v in c['variables']:
            name = v['name']
            need(re.fullmatch('[A-Z][A-Z0-9]+', name) and name not in seen, name)
            seen.add(name)
            need(v['kind'] in KINDS and v['construct'] in data['constructs'], name)
            need(re.fullmatch(r'[1-9]\d*(?:–\d+)?', v['codebook']), name)
            need(v['kind'] != 'item' or v['questions'], name)
            for form, locator in v['questions'].items():
                need(form in required & {'q','B','C','UH'} and locator.strip(), name)
            for k in ('values','special'):
                need(v[k] in data[k], name)
            values, missing = data['values'][v['values']], data['special'][v['special']]
            if isinstance(values,dict) and isinstance(missing,dict):
                need(not values.keys() & missing.keys(), name)
        need(c['belonging'] == ('located' if 'BELONG' in seen else 'not-located'), y)


def relations(rows, data):
    """IDs are local to a table. References resolve to either a DOI or provider URL."""
    validate_pisa(data)
    db = {k:{} for k in ('series','cycles','files','constructs','variables','references')}
    db['constructs'].update(data['constructs'])
    for r in rows:
        s = r['series']
        doi = 'doi:' + r['paper_doi'].lower()
        db['references'][doi] = dict(url=r['paper_source'], role=r['paper_role'], scope=r['paper_scope'])
        db['series'][s] = dict(provider=r['provider'], name=r['name'], paper=doi,
                               example=s+(':2022' if s=='pisa' else ':example'))
        if s == 'pisa':
            continue
        cid = s+':example'
        fid = cid+':source'
        db['cycles'][cid] = dict(series=s, edition=r['edition'], policy=r['policy'])
        db['files'][fid] = dict(cycle=cid, kind='logical', url=r['entry'], unit=r['unit'])
        db['constructs'][s+':topic'] = r['topic']
        db['references'][cid] = dict(url=r['evidence'], role=r['measure_source'])
        db['variables'][fid+':example'] = dict(file=fid, construct=s+':topic',
            name=r['variable'], kind=r['measure_type'], locator=r['locator'], references=[cid])
    for c in data['cycles']:
        cid = 'pisa:'+str(c['year'])
        fid = cid+':student'
        db['cycles'][cid] = dict(series='pisa', edition=str(c['year']), policy=data['puf'], general_policy=data['policy'],
                                 reference=cid+':database')
        db['files'][fid] = dict(cycle=cid, kind='archive', url=c['documents']['database']['url'],
                               name=c['archive'], listing=data['index'])
        for role, doc in c['documents'].items():
            db['references'][cid+':'+role] = dict(role=role, **doc)
        for v in c['variables']:
            refs = ['b', *v['questions']]
            if 'syntax' in c['documents']:
                refs.append('syntax')
            db['variables'][fid+':'+v['name']] = dict(file=fid, **v,
                references=[cid+':'+k for k in refs])
    return db


def overview(data):
    lines = ['## PISA 2000–2025 · 学生问卷',
        'Select a year for source documents, response codes and exclusions. A dash means the selected item and index were not located in the student documentation reviewed.',
        '点击年份查看原件、选项及特殊码。横线表示在所查学生材料中未定位到所选单题和指数。各轮为重复横断面调查。',
        '|Cycle 轮次|Sex / gender 性别|Books 藏书|Belonging item 归属感单题|Index 指数|',
        '|---|---|---|---|---|']
    for c in reversed(data['cycles']):
        y = c['year']
        names = [v['name'] for v in c['variables'] if v['name'] != 'MALE']
        lines.append(f'|[{y}](pisa/{y}.md)|'+'|'.join(names+['—']*(4-len(names)))+'|')
    lines.extend(['',f"[PUF registration and terms · 数据登记与专项条款]({data['puf']})",
        '', '**2000 → 2003** · Agreement coding reverses. 归属感单题的计分方向反转。',
        '', '**2012** · Check booklet assignment. 核对分卷后再判断未作答原因。',
        '', '**2025** · Gender comes from sampling records. 公开性别字段来自抽样记录。',
        '', '[Model and scope · 结构与范围](../docs/model.md) · [JSON](../data/pisa.json)',
        '', '## 2022 · Research example / 研究示例'])
    return '\n\n'.join(lines[:3])+'\n\n'+'\n'.join(lines[3:])


def describe(values):
    if isinstance(values, str):
        return values
    return ' · '.join(f'{key} {value}' for key,value in values.items())


def guide(c, data):
    y = c['year']
    def form(k):
        return ('A' if y==2012 else 'Q') if k=='q' else k
    lines = [f'# PISA {y} · Student questionnaire / 学生问卷',
        '[PISA](../pisa.md) · [English](../../README.md) · [中文](../../README.zh-CN.md) · [Scope 核查范围](../../docs/model.md)',
        c['note']['en'], c['note']['zh']]
    if c['belonging']=='not-located':
        lines.append('No matching belonging item or BELONG index located in these materials. 所查材料未定位到相应归属感题项或 BELONG，不能据此赋零。')
    docs = c['documents']
    lines.append(' · '.join(f"[{DOCS[k]+(' A' if y==2012 and k=='q' else '')}]({docs[k]['url']})"
                            for k in DOCS if k in docs))
    lines.append(f"Student file 学生文件 · `{c['archive']}`")
    lines.append('## Field guide · 字段对照')
    lines.append(('Worksheet 工作表 · `'+c['sheet']+'` · row 行' if c['sheet'] else 'Codebook PDF · page 页')+
                 '  /  Q = student form 学生卷 · p = PDF page 页' if y!=2012 else 'Codebook PDF · page 页 / A, B, C, UH = booklet 卷别 · p = PDF page 页')
    table = ['|Field 字段|Construct 构念|Type 类型|Question 题目|Codebook 代码本|','|---|---|---|---|---|']
    for v in c['variables']:
        t = data['constructs'][v['construct']]
        q = ' · '.join(form(k)+' '+s for k,s in v['questions'].items()) or '—'
        if v['kind']=='sampling' and v['questions']:
            q = 'Separate item 独立题目 · '+q
        table.append(f"|`{v['name']}`|{t['en']} {t['zh']}|{KINDS[v['kind']]}|{q}|{v['codebook']}|")
    lines.extend(['\n'.join(table),'## Coding · 编码'])
    for v in c['variables']:
        lines.append(f"**`{v['name']}`**　{describe(data['values'][v['values']])}<br>\n"+
                     'Special codes 特殊码 · '+describe(data['special'][v['special']]))
    lines.extend(['Check system missing separately. A single response cannot substitute for a scaled index. 核对系统缺失。单题回答与量表指数不可互换。',
        '## Access and citation · 获取与引用',
        f"[PISA PUF §§1–4, 9 · 登记与专项条款]({data['puf']}) · [OECD §3]({data['policy']})",
        'Register through the database and review the current terms. Protect files, do not share them with third parties or attempt identification. Report only non-identifying aggregates and credit OECD as specified.',
        '通过数据库登记并确认现行条款。须保护文件，禁止向第三方提供数据或尝试再识别。仅报告无法识别个体和学校的汇总结果，按指定方式注明 OECD 来源。',
        f"Source · OECD, PISA {y} database, student questionnaire file. Documentation checked 文档核查 {data['checked']} · [SHA-256](../../data/pisa.json)"])
    return '\n\n'.join(lines)+'\n'
