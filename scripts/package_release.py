"""Produce a deterministic, self-contained reader bundle. No remote actions."""
import hashlib,re,zipfile
from pathlib import Path
from catalog import ROOT,VERSION,outputs,read,validate

FILES = (
    'VERSION','LICENSE','NOTICE.md','README.md','README.zh-CN.md','CONTRIBUTING.md',
    'CHANGELOG.md','catalog.html',
    'data/catalog.csv','data/catalog.json','data/labels.json','data/references.csv','data/schema.json',
    'docs/china.md','docs/standards.md','docs/maintenance.md','docs/source-log.csv',
    'docs/evidence.md','docs/link-audit.csv','docs/publication-audit.csv',
    'data/pisa.json','data/relations.json','docs/model.md',
    *(f"datasets/{r['series']}.md" for r in read('catalog')),
    *(f"datasets/pisa/{c['year']}.md" for c in read('pisa')['cycles']),
)
def digest(data):
    return hashlib.sha256(data).hexdigest()
def manifest(files):
    return ''.join(f'{digest(files[k])}  {k}\n' for k in sorted(files)).encode('utf-8')
def reader_copy(name):
    raw=(ROOT/name).read_bytes()
    if name in ('README.md','README.zh-CN.md'):
        raw=raw.replace(b'![Epistely](assets/banner.svg)\n\n',b'')
    if name=='catalog.html':
        mark=(ROOT/'assets/epistely.svg').read_bytes().strip()
        if raw.count(mark)!=1:
            raise ValueError('Unexpected catalogue header')
        raw=raw.replace(mark,b'').replace('Epistely · Education datasets'.encode(),b'Education datasets')
    if name.endswith(('.md','.html')) and any(t in raw.lower() for t in (b'assets/',b'<svg',b'data:image/',b'<img',b'![')):
        raise ValueError('Check artwork in '+name)
    return raw

def build(dest):
    if not re.fullmatch(r'\d+\.\d+\.\d+(?:-rc\.\d+)?',VERSION):
        raise ValueError('Invalid release version')
    rows=read('catalog')
    validate(rows)
    for path,body in outputs(rows):
        if (ROOT/path).read_text(encoding='utf-8')!=body:raise ValueError('Stale file '+path)
    files={k:reader_copy(k) for k in FILES}
    files['CONTENTS.sha256']=manifest(files)
    name='awesome-education-datasets-v'+VERSION
    dest=Path(dest)
    dest.mkdir(parents=True,exist_ok=True)
    archive=dest/(name+'.zip')
    with zipfile.ZipFile(archive,'w') as z:
        for k in sorted(files):
            info=zipfile.ZipInfo(name+'/'+k,(1980,1,1,0,0,0))
            info.create_system=3
            info.external_attr=0o100644<<16
            z.writestr(info,files[k])
    (dest/'SHA256SUMS').write_bytes(manifest({archive.name:archive.read_bytes()}))
    return archive
if __name__=='__main__':print(build(ROOT/'dist'))
