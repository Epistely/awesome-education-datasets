"""Check public destinations only. Log transport metadata, never page contents."""
import concurrent.futures, time, json, re, threading
from collections import defaultdict,Counter
from urllib.parse import urlsplit,urljoin,urldefrag
from urllib.request import build_opener,Request
from urllib.error import HTTPError
from links import inventory
from monitor import HOSTS,MANUAL,StopRedirect

def allowed(url):
    p=urlsplit(url)
    return p.scheme=='https' and p.netloc in HOSTS-MANUAL and not p.username

locks=defaultdict(threading.Lock)
last={}
def request(url):
    host=urlsplit(url).hostname
    with locks[host]:
        time.sleep(max(0,last.get(host,0)+0.65-time.monotonic()))
        last[host]=time.monotonic()
        try:
            response=build_opener(StopRedirect).open(Request(url,headers={'User-Agent':'Epistely-Catalogue/1.0 (public link check)'}),timeout=12)
        except HTTPError as e:response=e
        with response as res:
            code=res.code
            kind=res.headers.get_content_type()
            body=b''
            if code in (200,203) and kind in ('text/html','application/xhtml+xml','application/pdf'):
                body=res.read(32768)
            return code,kind,res.headers.get('Location',''),body

def inspect(url):
    codes=[]
    seen=set()
    for _ in range(7):
        if urlsplit(url).hostname in MANUAL:return 'manual-policy',codes
        if urlsplit(url).hostname in ('idp.nature.com','idp.springer.com'):return 'identity-redirect',codes
        if urlsplit(url).scheme!='https':return 'non-https',codes
        if not allowed(url):return 'review-host.'+re.sub('[^a-zA-Z0-9.-]','',urlsplit(url).hostname or 'unknown'),codes
        if url in seen:return 'loop',codes
        seen.add(url)
        try:code,mime,dest,body=request(url)
        except OSError as e:return type(getattr(e,'reason',e)).__name__,codes
        codes.append(code)
        if code in (301,302,303,307,308) and dest:
            url=urldefrag(urljoin(url,dest)).url
            continue
        if code in (404,410):return 'possible-loss',codes
        if code in (401,403,405,429,451):return 'restricted',codes
        if code not in (200,203):return 'review',codes
        if mime=='application/pdf' and b'%PDF-' not in body[:1024]:return 'check-format',codes
        if mime in ('text/html','application/xhtml+xml'):
            if not body:return 'empty',codes
            if re.search(rb'checking your browser|<title[^>]*>\s*(just a moment|captcha|access denied|security check|robot check|request rejected|attention required|404|page not found|sign in|log in)|challenge-platform|<title>[^<]*not found',body,re.I):
                return 'interstitial',codes
            if urlsplit(url).path.lower().endswith('.pdf'):return 'check-format',codes
        return 'responded',codes
    return 'redirect-limit',codes

def main():
    urls=list(inventory())
    results=[]
    def check(i):
        result,codes=inspect(urls[i])
        print('LINK',i,result,','.join(map(str,codes)) or '-',flush=True)
        return result
    with concurrent.futures.ThreadPoolExecutor(8) as pool:
        results=list(pool.map(check,range(len(urls))))
    print('Inventory',len(urls),dict(Counter(results)))
    if len(results)!=len(urls):raise RuntimeError('Incomplete inventory')
    if set(results)-{'responded','manual-policy'}:print('::warning::Review outstanding entries by index using python3 scripts/links.py (zero-based).')
if __name__=='__main__':main()
