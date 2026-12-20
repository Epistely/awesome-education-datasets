import unittest,datetime as dt
from catalog import read,validate,render
from monitor import status,due,probe
class Tests(unittest.TestCase):
    def setUp(self):self.r=read('catalog')
    def bad(self):
        with self.assertRaises(ValueError):validate(self.r)
    def test_duplicate(self):
        self.r.append(self.r[0]);self.bad()
    def test_language(self):
        del self.r[0]['topic']['zh'];self.bad()
    def test_http(self):
        self.r[0]['entry']='http://example.org';self.bad()
    def test_date(self):
        self.r[0]['checked']='2099-02-01';self.bad()
    def test_review(self):
        self.r[0].update(review='verified',access='unknown');self.bad()
    def test_access(self):
        self.r[0]['access']='free';self.bad()
    def test_boundary(self):
        r=dict(checked='2026-01-01',review='documented')
        self.assertFalse(due(r,dt.date(2026,3,31)))
        self.assertTrue(due(r,dt.date(2026,4,1)))
    def test_codes(self):
        self.assertEqual([status(i) for i in [200,301,403,404,429,503]],['responded','redirect','manual','possible-loss','manual','retry'])
    def test_host(self):self.assertEqual(probe('https://example.org/'),'review-host')
    def test_parity(self):
        for lang in ['en','zh']:
            for r in self.r:
                cards={}
                render(self.r,lang,cards)
                body=cards[r['series']]
                for k in ['variable','entry','evidence','checked']:self.assertIn(r[k],body)
    def test_invalid_doi(self):
        self.r[0]['paper_doi']='10.fake/abc';self.bad()
    def test_duplicate_doi(self):
        self.r[0]['paper_doi']=self.r[1]['paper_doi'].upper();self.bad()
    def test_missing_title(self):
        self.r[0]['paper_title']=' ';self.bad()
    def test_unsafe_source(self):
        self.r[0]['paper_source']='http://example.org';self.bad()
    def test_role(self):
        self.r[0]['paper_role']='confirmed';self.bad()
    def test_scope(self):
        del self.r[0]['paper_scope']['en'];self.bad()
    def test_manual_policy(self):
        from unittest.mock import patch
        with patch('monitor.build_opener') as network:
            self.assertEqual(probe('https://cssd.ruc.edu.cn/guide'),'manual-policy')
            network.assert_not_called()
    def test_map(self):
        from catalog import ROOT,LINKS
        import csv
        with (ROOT/'docs/source-log.csv').open(encoding='utf-8-sig') as f:log=list(csv.DictReader(f))
        self.assertCountEqual([(x['Series'],x['Field'],x['URL']) for x in log],[(r['name'],k,r[k]) for r in self.r for k in LINKS])
        for x in log:
            self.assertIn(x['Evidence route'],('page','index','browser'))
            self.assertTrue(x['Discovery query or locator'].strip())
        for r in self.r:
            self.assertEqual({x['Field'] for x in log if x['Series']==r['name'] and x['Evidence route']=='index'},set(r['source_limits'].split(', '))-{'none'})
    def test_references(self):
        from catalog import ROOT
        import csv
        with (ROOT/'data/references.csv').open(encoding='utf-8-sig') as f:refs=list(csv.DictReader(f))
        self.assertEqual(len(refs),len(self.r))
        for x,r in zip(refs,self.r):
            for k in x:self.assertEqual(x[k],r['paper_scope'][k[-2:]] if k.startswith('scope_') else r[k])
    def test_cgss_questionnaire(self):
        r=next(x for x in self.r if x['series']=='cgss')
        self.assertEqual((r['variable'],r['measure_type'],r['measure_source']),('A7a','item','itemform'))
        self.assertIn('EASS2015WorkLifeModuleCodebook.pdf',r['evidence'])
        for v in r['caution'].values():
            for k in ('A7b','01','02','14'):self.assertIn(k,v)
    def test_pisa_cycles(self):
        r=next(x for x in self.r if x['series']=='pisa')
        self.assertEqual((r['edition'],r['variable']),('2022','BELONG'))
        self.assertTrue(r['entry'].endswith('pisa-2022-database.html'))
        self.assertTrue(r['supplement'].endswith('pisa-2025-database.html'))
        for lang in ('en','zh'):
            self.assertIn(r['supplement'],render(self.r,lang))
            self.assertIn('PISA 2025',r['caution'][lang])
    def test_cfps_2022(self):
        r=next(x for x in self.r if x['series']=='cfps')
        self.assertEqual((r['variable'],r['fee']),('CFPS2022EDUY','unconfirmed'))
        self.assertIn('en/data/public',r['entry'])
        for lang in ['en','zh']:
            self.assertIn('3.2.4',r['locator'][lang])
            self.assertIn('_IM',r['caution'][lang])
    def test_clhls_release_boundary(self):
        r=next(x for x in self.r if x['series']=='clhls')
        self.assertIn('WBO7LK',r['citation'])
        self.assertIn('Z6TVA0',r['context'])
        self.assertIn('fileId=292',r['supplement'])
        self.assertEqual((r['measure_type'],r['measure_source'],r['fee']),('construct','secondary','historical'))
    def test_navigation(self):
        for lang in ('en','zh'):
            cards={}
            home=render(self.r,lang,cards)
            for r in self.r:
                page=cards[r['series']]
                self.assertIn('datasets/'+r['series']+'.md',home)
                self.assertEqual(page.count('id="'+lang+'"'),1)
                self.assertIn(r['paper_doi'],page)
                self.assertIn(r['paper_source'] if r['series'] in ('ednet','dfe-spc') else 'https://doi.org/'+r['paper_doi'],page)
            for key in {r['category'] for r in self.r}:
                self.assertEqual(home.count('id="cat-'+key+'"'),1)
                self.assertIn('(#cat-'+key+')',home)
    def test_scope_warnings(self):
        for lang in ('en','zh'):
            for r in self.r:
                cards={}
                render(self.r,lang,cards)
                page=cards[r['series']]
                self.assertEqual('\n> ' in page,r['source_limits']!='none')
    def test_offline_hosts(self):
        from monitor import HOSTS, MANUAL
        from catalog import LINKS
        from urllib.parse import urlsplit
        self.assertFalse({urlsplit(r[k]).hostname for r in self.r for k in LINKS}-HOSTS-MANUAL)
    def test_all_links(self):
        from links import inventory
        from online import allowed
        from monitor import MANUAL
        from urllib.parse import urlsplit
        urls=inventory()
        self.assertTrue(all(allowed(u) or urlsplit(u).hostname in MANUAL for u in urls))
        self.assertTrue(all('https://doi.org/'+r['paper_doi'] in urls for r in self.r))
        self.assertFalse(any('#' in u for u in urls))
    def test_manual_urls(self):
        from online import inspect
        from unittest.mock import patch
        with patch('online.request') as http:
            self.assertEqual(inspect('https://cssd.ruc.edu.cn/guide'),('manual-policy',[]))
            self.assertEqual(inspect('http://doi.org/x')[0],'non-https')
            self.assertTrue(inspect('https://example.org/')[0].startswith('review-host'))
            http.assert_not_called()
    def test_redirect_boundary(self):
        from online import inspect
        from unittest.mock import patch
        with patch('online.request',return_value=(302,'text/html','https://cssd.ruc.edu.cn/guide',b'')) as http:
            self.assertEqual(inspect('https://doi.org/x'),('manual-policy',[302]))
            self.assertEqual(http.call_count,1)
    def test_http_classification(self):
        from online import inspect
        from unittest.mock import patch
        for code,page,result in [(404,b'','possible-loss'),(403,b'','restricted'),(200,b'checking your browser','interstitial'),(200,b'','empty'),(200,b'<title>Study</title>','responded'),(202,b'','review')]:
            with patch('online.request',return_value=(code,'text/html','',page)):
                self.assertEqual(inspect('https://doi.org/x'),(result,[code]))
    def test_crossref(self):
        from publications import compare
        r=dict(paper_doi='10.1234/X',paper_title='Schools & learning')
        for doi,title,status in [('10.1234/x','Schools &amp; Learning','match'),('10.1234/x','Schools','review'),('10.1234/y','Schools & learning','doi-mismatch')]:
            self.assertEqual(compare(r,dict(DOI=doi,title=[title]))[0],status)
    def test_china_access_evidence(self):
        r={x['series']:x for x in self.r}
        self.assertEqual(r['clhls']['access'],'application')
        self.assertIn('1379028.htm',r['cfps']['supplement'])
        self.assertEqual(r['cfps']['paper_doi'],'10.3390/bs16060860')
        for k in ('clhls','cfps'):self.assertEqual(r[k]['source_limits'],'policy')
if __name__=='__main__':unittest.main()
