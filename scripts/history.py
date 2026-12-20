"""Read-only checks on reachable history. Report counts, never matched strings."""
from collections import Counter
import re
import subprocess

def git(*args):
    return subprocess.check_output(['git', *args])

RULES = {
    'private-key': rb'-----BEGIN (?:[A-Z0-9]+ )*PRIVATE KEY-----',
    'token': rb'\b(?:gh[pousr]_[\w-]{30,}|github_pat_[\w-]{40,}|(?:AKIA|ASIA)[A-Z0-9]{16}|xox[baprs]-[\w-]{16,}|sk-[\w-]{25,}|AIza[\w-]{35}|eyJ[\w-]{12,}\.eyJ[\w-]{12,}\.[\w-]{12,})',
    'secret': rb'(?i)(?:password|passwd|api[_-]?key|client[_-]?secret|access[_-]?token|authorization|signature|x-amz-credential|sig)\s*["\x27]?\s*[:=]\s*["\x27]?(?:bearer )?[a-z0-9_+/=-]{10,}',
    'userinfo': rb'(?i)\b[a-z]+://[^/\s:@]+:[^/\s@]+@',
    'home-directory': rb'(?i)(?<![a-z0-9_./-])(?:/(?:home|users|mnt/data|workspace)/|[a-z]:\\users\\)[\w.-]+',
    'mail': rb'(?i)\b[\w.+-]+@[\w.-]+\.[a-z]{2,}\b',
    'personal-id': rb'(?<![\w])\d{6}(?:19|20)\d\d(?:0[1-9]|1[012])(?:0[1-9]|[12]\d|3[01])\d{3}[0-9Xx](?!\w)',
    'phone': rb'(?<![\w.])1[3-9]\d{9}(?![\w.])',
}
def scan(data):
    return {name for name,pattern in RULES.items() if re.search(pattern,data)}

def private_addresses(headers):
    addresses=re.findall(rb'^(?:author|committer|tagger) .*<([^>]*@[^>]+)>',headers,re.M)
    return {a.lower() for a in addresses if a.lower()!=b'noreply'+b'@github.com'
            and not a.lower().endswith((b'@users.noreply.github.com',b'@noreply.github.com'))}

def history():
    if git('rev-parse','--is-shallow-repository').strip()!=b'false':
        raise ValueError('Full history required')
    objects=git('rev-list','--objects','--all','HEAD').splitlines()
    counts,alerts=Counter(),Counter()
    addresses=set()
    for row in objects:
        oid=row.split()[0].decode()
        kind=git('cat-file','-t',oid).strip().decode()
        counts[kind]+=1
        data=git('cat-file','-p',oid)
        if kind=='tree':
            if re.search(rb'^(?:120000|160000) ',data,re.M): alerts['external-tree-entry']+=1
            if re.search(rb'(?im)\t(?:\.env(?:\..*)?|id_rsa|credentials.*|.*\.(?:pem|p12|dta|sav|sas7bdat|rds|xlsx?|zip|rar|sqlite|db))$',data):
                alerts['sensitive-filename']+=1
        if kind=='blob' and b'\0' in data:alerts['binary']+=1
        if kind in ('commit','tag'):
            headers,_,data=data.partition(b'\n\n')
            addresses.update(private_addresses(headers))
        alerts.update(scan(data))
    counts['distinct-addresses-for-review']=len(addresses)
    print('Reachable objects',dict(counts),'tags',len(git('tag','--list').splitlines()))
    print('Review counts',dict(alerts))
    if alerts or addresses:
        print('::warning::Review flagged history privately before release. No values logged.')
    if addresses: alerts['author-addresses']=len(addresses)
    return alerts

if __name__=='__main__':
    import argparse
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--strict',action='store_true',help='Exit with a failure if review is required')
    args=parser.parse_args()
    issues=history()
    if args.strict and issues:
        raise SystemExit(1)
