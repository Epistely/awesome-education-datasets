"""Generate both homepages from one catalogue. Python 3.10+."""
from pathlib import Path
import json,sys,re,datetime as dt
from urllib.parse import urlsplit
ROOT=Path(__file__).resolve().parents[1]
VERSION=(ROOT/'VERSION').read_text().strip()
def read(name):
    return json.loads((ROOT/'data'/f'{name}.json').read_text(encoding='utf-8'))
def check(v,s,path='catalog'):
    def require(ok):
        if not ok: raise ValueError(path)
    require(isinstance(v,{'array':list,'object':dict,'string':str}[s['type']]))
    if isinstance(v,list):
        require(len(v)>=s['minItems'])
        for i,r in enumerate(v):check(r,s['items'],f'{path}.{i}')
    elif isinstance(v,dict):
        require(set(v)==set(s['properties']))
        for k,w in v.items():check(w,s['properties'][k],path+'.'+k)
    else:
        require(v.strip() and not any(c in v for c in '\r\n|<>[]' ))
        if 'enum' in s:require(v in s['enum'])
        if 'pattern' in s:require(re.search(s['pattern'],v))
        if s.get('format')=='date':
            d=dt.date.fromisoformat(v)
            require(d.isoformat()==v and d<=dt.date.today())
def validate(rows):
    check(rows,read('schema'))
    if len({r['paper_doi'].lower() for r in rows})!=len(rows):raise ValueError('Duplicate paper DOI in pilot')
    keys=set()
    for r in rows:
        key=tuple(r[k] for k in ('series','edition','variable'))+(r['unit']['en'],)
        if key in keys:raise ValueError('duplicate '+str(key))
        keys.add(key)
        if r['review']=='verified' and r['access'] in ('unknown','unavailable'):raise ValueError('access')
        for k in LINKS:
            url=urlsplit(r[k])
            if not url.hostname or url.username or url.port or ')' in r[k]:raise ValueError(k)
        if not r['paper_source'].startswith('https://') or not urlsplit(r['paper_source']).hostname:raise ValueError('paper source')
        for k in ('access','fee','measure_type','design','category','paper_role','measure_source'):
            if r[k] not in LABELS:raise ValueError(k)
        if not r['citation'].endswith(r['entry']) and not re.search(r'https://doi.org/10\.\d{4,9}/\S+$',r['citation']):
            raise ValueError('citation')
        for k,v in r.items():
            if isinstance(v,dict) and not re.search(r'[一-龥]',v['zh']):raise ValueError((r['name'],k))
    if len({r['series'] for r in rows})!=len(rows):raise ValueError('One representative record per series')
LINKS=['entry','evidence','context','policy','fee_source','supplement']
LABELS=read('labels')
def render(rows,l,details=None):
    pisa_latest=next(x['supplement'] for x in rows if x['series']=='pisa')
    def t(a,b):return a if l=='en' else b
    def label(k):return LABELS[k][l]
    def g(k):return label(r[k])
    def f(k):return r[k][l]
    categories=list(dict.fromkeys(r['category'] for r in rows))
    nav=' · '.join(f'[{label(c)}](#cat-{c})' for c in categories)
    out=['<a id="directory"></a>\n\n![Epistely](assets/banner.svg)\n\n# '+t('Awesome Education Datasets','全球教育研究数据库精选'),
         t('English · [简体中文](README.zh-CN.md) · [Contribute](CONTRIBUTING.md) · [Changelog](CHANGELOG.md)','[English](README.md) · 简体中文 · [参与维护](CONTRIBUTING.md) · [版本记录](CHANGELOG.md)')+' · [v'+VERSION+'](VERSION)',
         t(f'Find data for education research across **{len(rows)} studies and statistical series**. Select a study for measures, access terms and published research.',f'收录 **{len(rows)} 个调查项目与统计系列**。点击项目名称，查看测量方法、获取条件和代表文献。'),
         t('[PISA 2000–2025](datasets/pisa.md) · [PISA 2025 files]('+pisa_latest+') · [Comparing Chinese surveys](docs/china.md)','[PISA 九轮对照](datasets/pisa.md) · [PISA 2025 官方数据]('+pisa_latest+') · [中国调查教育变量对照](docs/china.md)'),
         t('[CSV](data/catalog.csv) · [Papers](data/references.csv) · [Offline search](catalog.html) · [Data model](docs/model.md) · [Evidence](docs/source-log.csv)','[目录 CSV](data/catalog.csv) · [论文与 DOI](data/references.csv) · [离线检索](catalog.html) · [数据结构](docs/model.md) · [来源台账](docs/source-log.csv)'),
         nav,
         t('**Access and reuse** · Unstated fees do not imply free access. Check the current agreements for [CFPS](#ds-cfps) and [CLHLS](#ds-clhls). Permission to analyse data does not establish redistribution rights.','**获取与使用**　未说明费用不等于免费。[CFPS](#ds-cfps) 和 [CLHLS](#ds-clhls) 的现行协议仍需核实。获准分析数据不代表可以再次分发。')]
    suffix='' if l=='en' else '#zh'
    home=t('../README.md','../README.zh-CN.md')
    out[-1]=re.sub(r'#ds-([a-z]+)',r'datasets/\1.md'+suffix,out[-1])
    for cat in categories:
        subset=[r for r in rows if r['category']==cat]
        out.extend([f'<a id="cat-{cat}"></a>\n\n## '+label(cat)+' · '+str(len(subset)),t('|Study|Release|Example measure|Access|Fees|','|项目|选定版本|测量示例|获取方式|费用|')+'\n|---|---|---|---|---|'])
        for r in subset:
            cards=[]
            edition='2000–2025' if r['series']=='pisa' else r['edition']
            out[-1]+=f"\n|[{r['name']}](datasets/{r['series']}.md{suffix if r['series']!='pisa' else ''})|{edition}|{f('topic')}|{g('access')}|{g('fee')}|"
            names=t(['Provider','Measure','Context','Terms','Fees','Supplement'],['数据入口','测量依据','背景资料','使用条款','费用依据','补充材料'])
            if r['series']=='pisa':
                names[-1]=t('PISA 2025 database and codebook','PISA 2025 数据库与代码本')
            grouped={}
            for k,a in zip(LINKS,names):grouped.setdefault(r[k],[]).append(a)
            sources=' · '.join('['+' / '.join(a)+']('+u+')' for u,a in grouped.items())
            cards.extend([f'<a id="{l}"></a>\n\n### '+r['name']+' · '+f('title'), '**'+f('question')+'**',
              ' · '.join([r['edition'],f('region'),f('population'),g('design')])+'<br>\n'+t('Unit of observation','记录单位')+' · '+f('unit'),
              '**'+t('Measurement','测量')+'**　`'+r['variable']+'` · '+g('measure_type')+' · '+g('measure_source')+'<br>\n'+f('locator'),
              f('caution'),
              '**'+t('Access','数据获取')+'**　'+g('access')+' · '+g('fee')+'<br>\n'+f('terms')])
            if r['source_limits']!='none':
                gaps=', '.join(names[LINKS.index(k)] for k in r['source_limits'].split(', '))
                cards.append('> **'+gaps+'**　'+t('Only indexed text was available for this source. Confirm the current agreement with the provider.','仅取得该页面的索引文本。使用前请向提供方核实当前协议。'))
            if r['series'] in ('cfps','cgss','clhls'):
                cards.append(t('[Coding and permitted uses](../docs/china.md)','[编码详解与使用条件](../docs/china.md)'))
            target=r['paper_source'] if r['series'] in ('ednet','dfe-spc') else 'https://doi.org/'+r['paper_doi']
            cards.extend([sources,
              '**'+t('Dataset reference','数据引用线索')+'**<br>\n'+r['citation'],
              '**'+t('Selected publication','代表文献')+' · '+g('paper_role')+'**<br>\n'+f"[{r['paper_title']}]({target})<br>\n*{r['paper_venue']}* ({r['paper_year']}) · DOI `{r['paper_doi']}`"+('' if target==r['paper_source'] else ' · ['+t('Publication record','出版记录')+']('+r['paper_source']+')'),f('paper_scope'),
              t('Document review','文档核查')+' '+r['checked']+'　 ·　 ['+label(cat)+']('+home+'#cat-'+cat+')'])
            if details is not None:
                details[r['series']]='\n\n'.join(cards)
    return '\n\n'.join(out+[t('## Sources and reuse','## 来源与使用'),
        t('Cite the provider, release and files you used. Cite the example paper only when you discuss that study. The [MIT licence](LICENSE) covers original repository material. [Third-party terms and brand exclusions](NOTICE.md) apply.','引用数据时请注明提供方、版本及实际使用的文件。讨论示例研究时另引原论文。仓库原创内容采用 [MIT 许可](LICENSE)，适用范围见[第三方资料与品牌说明](NOTICE.md)。'),
        t('[Contribute](CONTRIBUTING.md) · [Changelog](CHANGELOG.md) · [Evidence and limitations](docs/evidence.md) · [Back to top](#directory)','[参与维护](CONTRIBUTING.md) · [版本记录](CHANGELOG.md) · [核查依据与限制](docs/evidence.md) · [返回目录](#directory)')])+'\n'
def outputs(rows):
    import csv,io
    from series import guide,overview,relations
    pisa=read('pisa')
    index=relations(rows,pisa)
    yield 'data/relations.json',json.dumps(index,ensure_ascii=False,indent=2)+'\n'
    cards={'en':{},'zh':{}}
    for lang,path in [('en','README.md'),('zh','README.zh-CN.md')]:
        yield path,render(rows,lang,cards[lang])
    for r in rows:
        s=r['series']
        body=['# '+r['name'],'[English](#en) · [简体中文](#zh) · [Directory](../README.md) · [总目录](../README.zh-CN.md)']
        if s=='pisa':
            body.append(overview(pisa))
        body.extend([cards['en'][s],'---',cards['zh'][s]])
        yield f'datasets/{s}.md','\n\n'.join(body)+'\n'
    for c in pisa['cycles']:
        yield f"datasets/pisa/{c['year']}.md",guide(c,pisa)
    refs=io.StringIO()
    fields=['series','paper_year','paper_title','paper_venue','paper_doi','paper_source','paper_role','scope_en','scope_zh']
    writer=csv.DictWriter(refs,fieldnames=fields,lineterminator='\n')
    writer.writeheader()
    for r in rows:
        writer.writerow({**{k:r[k] for k in fields[:-2]},'scope_en':r['paper_scope']['en'],'scope_zh':r['paper_scope']['zh']})
    yield 'data/references.csv','\ufeff'+refs.getvalue()
    buf=io.StringIO()
    flat=[]
    for r in rows:
        d={}
        for k,v in r.items():
            if isinstance(v,dict):d.update({k+'_'+l:x for l,x in v.items()})
            else:d[k]=v
        flat.append(d)
    w=csv.DictWriter(buf,fieldnames=flat[0],lineterminator='\n')
    w.writeheader()
    w.writerows(flat)
    yield 'data/catalog.csv','\ufeff'+buf.getvalue()
    data=json.dumps([rows,LABELS],ensure_ascii=False).replace('<',r'\u003c')
    yield 'catalog.html',(ROOT/'scripts/page.html').read_text(encoding='utf-8').replace('<!--WORDMARK-->',(ROOT/'assets/epistely.svg').read_text().strip()).replace('<!--VERSION-->',VERSION).replace('/*CATALOG*/',data)
if __name__=='__main__':
    rows=read('catalog')
    validate(rows)
    for name,body in outputs(rows):
        p=ROOT/name
        if '--write' in sys.argv:
            p.parent.mkdir(parents=True,exist_ok=True)
            p.write_text(body,encoding='utf-8')
        elif p.read_text(encoding='utf-8')!=body:sys.exit('Drift: '+name)
    print('OK',len(rows),'records, 2 languages, CSV and HTML')
