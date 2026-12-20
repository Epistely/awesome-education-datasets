"""Compare DOI and title against public Crossref metadata, without fetching papers."""
import json,re,time,unicodedata,html
from difflib import SequenceMatcher
from urllib.request import Request,build_opener
from urllib.parse import quote
from catalog import read,validate
from monitor import StopRedirect

def normal(s):
    plain=html.unescape(re.sub(r'<[^>]+>', '', s))
    return ''.join(c for c in unicodedata.normalize('NFKD',plain.casefold()) if c.isalnum())

def compare(r,m):
    if m['DOI'].casefold()!=r['paper_doi'].casefold():return 'doi-mismatch',0
    a,b=map(normal,(r['paper_title'],m['title'][0]))
    if not a or not b:return 'missing-title',0
    return ('match' if a==b else 'review'),round(SequenceMatcher(None,a,b,autojunk=False).ratio(),4)
def main():
    rows=read('catalog')
    validate(rows)
    for r in rows:
        url='https://api.crossref.org/works/'+quote(r['paper_doi'],safe='/')
        try:
            with build_opener(StopRedirect).open(Request(url,headers={'User-Agent':'Epistely-Catalogue/1.0 (reference check)'}),timeout=9) as res:
                m=json.loads(res.read(1024*1024))['message']
            result,score=compare(r,m)
        except (OSError,ValueError,KeyError,IndexError,TypeError) as e:
            result,score=type(e).__name__,0
        print('PAPER',r['series'],result,score,flush=True)
        if result!='match':print('::warning::Check bibliographic record for '+r['series'])
        time.sleep(1.2)
if __name__=='__main__':main()
