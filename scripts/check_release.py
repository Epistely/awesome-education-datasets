# Pilot snapshot check. Run at repository root with PyYAML and jsonschema installed.
from pathlib import Path
import json,csv,re,jsonschema,yaml
r=json.load(open('data/catalog.json'))
schema=json.load(open('data/schema.json'))
jsonschema.validate(r,schema,format_checker=jsonschema.FormatChecker())
assert len(r)==len(list(csv.DictReader(open('data/catalog.csv',encoding='utf-8-sig'))))==30
yaml.safe_load(open('.github/workflows/catalog.yml'))
for p in [*Path('datasets').rglob('*.md'),*Path('.').glob('*.md'),*Path('docs').glob('*.md'),*Path('.github').rglob('*.md')]:
 for u in re.findall(r'\]\(([^)]*)\)',p.read_text()):
  if u.startswith('https://'):continue
  path,_,anchor=u.partition('#')
  target=(p.parent/path if path else p).resolve()
  assert target.is_relative_to(Path.cwd()) and target.is_file(),(p,u)
  if anchor:assert target.read_text().count('id="'+anchor+'"')==1,(p,u)
import collections
s=list(csv.DictReader(open('docs/source-log.csv',encoding='utf-8-sig')))
assert {x['URL'] for x in s}=={x[k] for x in r for k in ['entry','evidence','context','fee_source','policy','supplement']}
print('PASS: schema, record count, Markdown links, anchors, YAML, source map')
