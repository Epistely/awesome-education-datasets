"""Public URLs in the directory, DOI references, guides and historical notes."""
from catalog import ROOT, LINKS, read
from urllib.parse import urldefrag
import csv,re

def cycle_urls():
    data=read('pisa')
    yield data['index']
    yield data['policy']
    yield data['puf']
    for c in data['cycles']:
        for doc in c['documents'].values():
            yield doc['url']

def inventory(include_cycles=True):
    used={}
    def add(url,where):
        used.setdefault(urldefrag(url).url,set()).add(where)
    for r in read('catalog'):
        for key in LINKS+['paper_source']:
            add(r[key],r['series']+'.'+key)
        add('https://doi.org/'+r['paper_doi'],r['series']+'.paper')
        add(r['citation'].split()[-1],r['series']+'.citation')
    for p in [*ROOT.glob('*.md'),*ROOT.glob('docs/*.md')]:
        for url in re.findall(r'https://[^\s<>"\]|)]+',p.read_text()):
            add(url.rstrip('.,'),str(p.relative_to(ROOT)))
    for p in [*ROOT.glob('data/*.csv'),ROOT/'docs/source-log.csv']:
        with p.open(encoding='utf-8-sig') as f:
            for row in csv.reader(f):
                for v in row:
                    if v.startswith('https://'):add(v,p.name)
    add(read("schema")["$schema"],"schema")
    if include_cycles:
        for url in cycle_urls():add(url,"pisa.documents")
    return dict(sorted(used.items()))
if __name__=='__main__':
    for url in inventory():print(url)
