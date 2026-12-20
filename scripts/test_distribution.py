"""Check the distribution, bilingual templates and reader experience."""
import csv, hashlib, re, tempfile, unittest, zipfile
from pathlib import Path
from xml.etree import ElementTree
import yaml
from catalog import ROOT, VERSION, read
from package_release import build, FILES, reader_copy

def text(p):return (ROOT/p).read_text(encoding='utf-8')
class Distribution(unittest.TestCase):
    def test_version(self):
        self.assertIn('## '+VERSION+' ·',text('CHANGELOG.md'))
        for path in ['README.md','README.zh-CN.md','catalog.html']:
            self.assertIn('v'+VERSION,text(path))
    def test_scope(self):
        self.assertTrue(text('LICENSE').startswith('MIT License'))
        self.assertIn('Copyright (c) 2026 Epistely contributors',text('LICENSE'))
        for page in ('README.md','README.zh-CN.md','CONTRIBUTING.md'):
            for path in ('LICENSE','NOTICE.md','CHANGELOG.md'):
                self.assertIn(']('+path+')',text(page))
    def test_issues(self):
        forms=sorted((ROOT/'.github/ISSUE_TEMPLATE').glob('[0-9]*.yml'))
        self.assertEqual(len(forms),3)
        self.assertFalse(yaml.safe_load(text('.github/ISSUE_TEMPLATE/config.yml'))['blank_issues_enabled'])
        names=set()
        for path in forms:
            f=yaml.safe_load(path.read_text())
            self.assertNotIn(f['name'],names)
            names.add(f['name'])
            for k in ('name','description'):
                self.assertRegex(f[k],r'[一-龥]')
                self.assertRegex(f[k],r'[A-Za-z]')
            fields=f['body'][1:]
            self.assertEqual(f['body'][0]['type'],'markdown')
            self.assertEqual(len(fields),len(set(x['id'] for x in fields)))
            self.assertTrue(any(x['validations']['required'] for x in fields))
            for x in fields:
                self.assertRegex(x['id'],r'^[a-z][a-z0-9_-]*$')
                self.assertIn(x['type'],['input','textarea'])
                self.assertRegex(x['attributes']['label'],r'[一-龥]')
                self.assertIsInstance(x['validations']['required'],bool)
    def test_pr(self):
        s=text('.github/pull_request_template.md')
        self.assertGreaterEqual(s.count('- [ ]'),4)
        self.assertIn('受限材料',s)
    def test_artwork(self):
        for name in ['assets/banner.svg','assets/epistely.svg']:
            s=text(name)
            svg=ElementTree.fromstring(s)
            self.assertIn('viewBox',svg.attrib)
            for e in svg.iter():
                self.assertIn(e.tag.split('}')[-1],{'svg','g','title','rect','text','path'})
                self.assertFalse(any(k.startswith('on') or 'href' in k for k in e.attrib))
            self.assertIn('#4CDBAC',s)
        self.assertIn(text('assets/epistely.svg').strip(),text('catalog.html'))
        for page in ['README.md','README.zh-CN.md']:
            self.assertIn('![Epistely](assets/banner.svg)',text(page))
    def test_archive_rebuild(self):
        with tempfile.TemporaryDirectory() as d:
            a=build(Path(d)/'one')
            b=build(Path(d)/'two')
            self.assertEqual(a.read_bytes(),b.read_bytes())
            self.assertEqual((a.parent/'SHA256SUMS').read_text(),hashlib.sha256(a.read_bytes()).hexdigest()+'  '+a.name+'\n')
            with zipfile.ZipFile(a) as z:
                self.assertIsNone(z.testzip())
                self.assertEqual(len(z.namelist()),len(FILES)+1)
                base=a.stem+'/'
                hashes=z.read(base+'CONTENTS.sha256').decode().splitlines()
                self.assertEqual(len(hashes),len(FILES))
                for line in hashes:
                    checksum,filename=line.split('  ')
                    self.assertIn(filename,FILES)
                    self.assertEqual(checksum,hashlib.sha256(z.read(base+filename)).hexdigest())
                    expected=(ROOT/filename).read_bytes()
                    if filename.startswith('README'):
                        expected=expected.replace(b'![Epistely](assets/banner.svg)\n\n',b'')
                    if filename=='catalog.html':
                        expected=expected.replace(text('assets/epistely.svg').strip().encode(),b'').replace('Epistely · Education datasets'.encode(),b'Education datasets')
                    self.assertEqual(z.read(base+filename),expected)
                z.extractall(Path(d)/'reader')
            root=Path(d)/'reader'/a.stem
            for page in root.rglob('*.md'):
                for link in re.findall(r'\]\(([^)]*)\)',page.read_text()):
                    if not link.startswith(('https://','#')):
                        target=(page.parent/link.split("#",1)[0]).resolve()
                        self.assertTrue(target.is_relative_to(root) and target.is_file(),link)
    def test_reference_parity(self):
        with (ROOT/'docs/publication-audit.csv').open(encoding='utf-8-sig') as f:
            data=list(csv.DictReader(f))
        self.assertEqual([(x['series'],x['DOI'],x['title']) for x in data],
                         [(r['series'],r['paper_doi'],r['paper_title']) for r in read('catalog')])
    def test_workflow_permissions(self):
        workflow=yaml.safe_load(text('.github/workflows/catalog.yml'))
        self.assertEqual(workflow['permissions'],{'contents':'read'})
        for job in workflow['jobs'].values():
            self.assertEqual(job.get('permissions',workflow['permissions']),{'contents':'read'})
            for step in job['steps']:
                if 'uses' in step:self.assertRegex(step['uses'],r'@[0-9a-f]{40}$')
    def test_no_art_in_bundle(self):
        for name in FILES:
            self.assertFalse(name.startswith('assets/'))
            self.assertNotIn(b'<svg',reader_copy(name))
            self.assertNotIn(b'assets/banner.svg',reader_copy(name))
    def test_history_detection(self):
        from history import scan
        for sample in [b'ghp_'+b'x'*36,b'password='+b'X'*15,b'https:'+b'//user:'+b'x@host',b'-----BEGIN '+b'PRIVATE KEY-----',b'person'+b'@example.org',b'/home/'+b'example/project']:
            self.assertTrue(scan(sample))
        self.assertFalse(scan(b'https://example.org/path/home/series'))
    def test_history_addresses(self):
        from history import private_addresses
        def header(name,domain):
            return b'author Example <'+name+b'@'+domain+b'> 0 +0000\n'
        web=header(b'noreply',b'github.com')
        masked=header(b'123+author',b'users.noreply.github.com')
        personal=header(b'example',b'example.org')
        self.assertFalse(private_addresses(web+masked))
        self.assertEqual(len(private_addresses(personal+personal+web)),1)
    def test_archive_routes(self):
        for r in read('catalog'):
            if any(x in r['citation'] for x in ('48529/','C5KK69','WBO7LK')):
                self.assertIn('DOI ',r['citation'])
                self.assertTrue(r['citation'].endswith(r['entry']))
    def test_agreement_scope(self):
        r={x['series']:x for x in read('catalog')}
        self.assertIn('WBO7LK&version=2.0',r['clhls']['policy'])
        for lang in ('en','zh'):
            self.assertIn('CC0',r['clhls']['terms'][lang])
            self.assertIn('2022',r['cfps']['terms'][lang])
        self.assertIn('2026-08-31',text('docs/source-log.csv'))
    def test_history_strict(self):
        import subprocess
        import sys
        with tempfile.TemporaryDirectory() as tmp:
            def git(*args):
                subprocess.run(['git',*args],cwd=tmp,check=True,capture_output=True)
            def check(expected):
                result=subprocess.run([sys.executable,str(ROOT/'scripts/history.py'),'--strict'],cwd=tmp,capture_output=True)
                self.assertEqual(result.returncode,expected)
                self.assertNotIn(b'example.org',result.stdout+result.stderr)
            git('init','-b','main')
            git('config','user.name','Example')
            git('config','user.email','example'+'@users.noreply.github.com')
            git('commit','--allow-empty','-m','First')
            check(0)
            git('commit','--allow-empty','--author','Example <test'+'@example.org>','-m','Second')
            git('commit','--allow-empty','-m','Third')
            check(1)
    def test_brand_scope(self):
        notice=text('NOTICE.md')
        self.assertIn('excluded from the MIT licence',notice)
        self.assertIn('本项目在仓库和目录中展示与分发',notice)
        self.assertIn('不适用 MIT',notice)
    def test_snapshot_targets(self):
        from links import inventory
        with (ROOT/'docs/link-audit.csv').open(encoding='utf-8-sig') as f:
            self.assertEqual([x['URL'] for x in csv.DictReader(f)],list(inventory(include_cycles=False)))
    def test_link_snapshot(self):
        with (ROOT/'docs/link-audit.csv').open(encoding='utf-8-sig') as f:
            rows=list(csv.DictReader(f))
        self.assertEqual([int(x['index']) for x in rows],list(range(len(rows))))
        self.assertEqual(len({x['URL'] for x in rows}),len(rows))
        self.assertGreater(len(rows),150)
        self.assertEqual(sum(x['result']=='manual-policy' for x in rows),5)
        self.assertTrue(all(x['result'] and x['HTTP'] and x['checked'] for x in rows))
if __name__=='__main__':unittest.main()
