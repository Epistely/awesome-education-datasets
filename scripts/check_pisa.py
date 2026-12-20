"""Check public PISA documentation against the reviewed bytes. Never fetch archives."""
import hashlib
import time
import subprocess
from catalog import read

from series import validate_pisa


def fetch(url):
    time.sleep(0.75)
    result = subprocess.run(['curl','-q','--proto','=https','--max-time','40',
                             '--max-filesize','16777216','-fsS',url],capture_output=True)
    if result.returncode:
        raise ValueError(result.returncode)
    return result.stdout


def main():
    data = read('pisa')
    validate_pisa(data)
    problems = []
    try:
        listing = fetch(data['index'])
    except (OSError,ValueError):
        listing = b''
    for c in data['cycles']:
        year = c['year']
        if ('/'+c['archive']+'"').encode() not in listing:
            problems.append((year,'listing'))
        for k,doc in c['documents'].items():
            if 'sha256' not in doc:
                continue
            try:
                digest = hashlib.sha256(fetch(doc['url'])).hexdigest()
                if digest != doc['sha256']:
                    problems.append((year,k,'check response or revision'))
                else:
                    print(year,k,'match',flush=True)
            except (OSError,ValueError) as err:
                problems.append((year,k,type(err).__name__))
    if problems:
        raise SystemExit(str(problems))
    print('PISA documents and listings verified')


if __name__=='__main__':
    main()
