"""Report only. Use on the reviewed default branch, never on pull requests."""
import datetime as dt,sys
from urllib.parse import urlsplit,urldefrag
from urllib.request import build_opener,HTTPRedirectHandler,Request
from urllib.error import HTTPError
from catalog import read,validate,LINKS,ROOT
import json
HOSTS=set(json.loads((ROOT/'scripts'/'hosts.json').read_text()))
MANUAL={"cssd.ruc.edu.cn"}
class StopRedirect(HTTPRedirectHandler):
    def redirect_request(self,*a,**kw):return None
def status(code):
    if 200<=code<300:return 'responded'
    if 300<=code<400:return 'redirect'
    if code in (401,403,405,429):return 'manual'
    if code in (404,410):return 'possible-loss'
    return 'retry'
def probe(url):
    if urlsplit(url).hostname in MANUAL:return "manual-policy"
    if urlsplit(url).netloc not in HOSTS:return 'review-host'
    try:
        with build_opener(StopRedirect).open(Request(url,method='HEAD'),timeout=8) as res:
            return status(res.status)
    except HTTPError as err:return status(err.code)
    except OSError:return 'retry'
def due(r,today):
    return r['review']=='stale' or (today-dt.date.fromisoformat(r['checked'])).days>=90
if __name__=='__main__':
    rows=read('catalog')
    validate(rows)
    issues=0
    for r in rows:
        if due(r,dt.date.today()):
            issues+=1
            print('review due',r['series'],r['edition'])
    from links import cycle_urls
    if due(dict(review='documented',checked=read('pisa')['checked']),dt.date.today()):
        issues+=1
        print('review due PISA documents')
    for u in sorted({urldefrag(r[k]).url for r in rows for k in LINKS} | set(cycle_urls())):
        result='manual-policy' if urlsplit(u).hostname in MANUAL else ('offline' if '--dry-run' in sys.argv else probe(u))
        print(result,u)
        issues+=result not in ('responded','offline','manual-policy')
    sys.exit(int(issues>0))
