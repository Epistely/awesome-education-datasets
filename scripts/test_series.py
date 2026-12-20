"""Relational integrity and cycle-specific regression fixtures."""
import unittest
from catalog import ROOT, read
from series import relations, validate_pisa, YEARS


class Series(unittest.TestCase):
    def setUp(self):
        self.data = read('pisa')
        self.cycles = {c['year']:c for c in self.data['cycles']}
        self.rows = read('catalog')

    def test_joins(self):
        db = relations(self.rows, self.data)
        self.assertEqual(db, read('relations'))
        self.assertEqual(set(db['series']), {r['series'] for r in self.rows})
        self.assertEqual(len(db['cycles']), 38)
        self.assertEqual({f['cycle'] for f in db['files'].values()},set(db['cycles']))
        self.assertEqual({v['file'] for v in db['variables'].values()},set(db['files']))
        self.assertEqual({v['construct'] for v in db['variables'].values()},set(db['constructs']))
        for s, record in db['series'].items():
            self.assertEqual(db['cycles'][record['example']]['series'],s)
            self.assertIn(record['paper'],db['references'])
        for v in db['variables'].values():
            cycle = db['files'][v['file']]['cycle']
            for key in v['references']:
                self.assertIn(key,db['references'])
                self.assertTrue(key==cycle or key.startswith(cycle+':'))

    def test_examples(self):
        db = read('relations')
        for r in self.rows:
            series = db['series'][r['series']]
            self.assertEqual(db['cycles'][series['example']]['edition'], r['edition'])
            self.assertEqual(series['paper'], 'doi:'+r['paper_doi'].lower())
            page = (ROOT/'datasets'/(r['series']+'.md')).read_text()
            for lang in ('en','zh'):
                for k in ('terms','caution','locator','paper_scope'):
                    self.assertIn(r[k][lang],page)

    def test_sources(self):
        hashes = []
        for y in YEARS:
            page = (ROOT/f'datasets/pisa/{y}.md').read_text()
            c = self.cycles[y]
            for doc in c['documents'].values():
                self.assertIn(doc['url'],page)
                if 'sha256' in doc:
                    hashes.append(doc['sha256'])
            for v in c['variables']:
                self.assertIn(v['name'],page)
            self.assertIn(c['archive'],page)
            self.assertNotIn('.zip)',page)
            self.assertIn(self.data['puf'],page)
            self.assertEqual(read('relations')['cycles'][f'pisa:{y}']['policy'],self.data['puf'])
        self.assertEqual(self.rows[0]['access'],'registration')
        self.assertEqual(self.rows[0]['rights'],'OECD-PISA-PUF')
        self.assertEqual(len(set(hashes)),26)

    def field(self,y,name):
        return next(v for v in self.cycles[y]['variables'] if v['name']==name)

    def test_direction_and_bands(self):
        def label(y, name, code):
            return self.data['values'][self.field(y,name)['values']][code]
        self.assertEqual(label(2000,'ST31Q03','4'),label(2003,'ST27Q03','1'))
        self.assertEqual(label(2018,'ST013Q01TA','1'),'0–10')
        self.assertEqual(label(2022,'ST255Q01JA','1'),'0')
        self.assertEqual(label(2025,'ST255Q01JA','2'),'1–10')

    def test_noncoverage(self):
        self.assertEqual([y for y,c in self.cycles.items() if c['belonging']=='not-located'],[2006,2009])

    def test_forms(self):
        self.assertEqual(self.field(2012,'ST87Q03')['questions'],dict(B='Q37c p29',C='Q51c p41'))
        self.assertEqual(self.field(2012,'ST28Q01')['questions']['q'],'Q27 p17')

    def test_sampling(self):
        v = self.field(2025,'ST004D01T')
        self.assertEqual(v['kind'],'sampling')
        self.assertEqual(v['questions']['q'],'ST430Q01DA p6')
        self.assertEqual(self.field(2025,'MALE')['values'],'male')

    def test_missing_codes(self):
        for y,key in [(2018,'9'),(2022,'99'),(2025,'9')]:
            self.assertIn(key,self.data['special'][self.field(y,'ST034Q03TA')['special']])
        for y,key in [(2022,'9999999'),(2025,'99')]:
            self.assertIn(key,self.data['special'][self.field(y,'BELONG')['special']])

    def test_missing_document(self):
        del self.cycles[2012]['documents']['B']
        self.assertRaises(ValueError,validate_pisa,self.data)

    def test_unknown_form(self):
        self.field(2003,'ST03Q01')['questions']['C']='p1'
        self.assertRaises(ValueError,validate_pisa,self.data)

    def test_duplicate_field(self):
        self.cycles[2025]['variables'].append(self.field(2025,'MALE'))
        self.assertRaises(ValueError,validate_pisa,self.data)

    def test_untrusted_host(self):
        self.cycles[2000]['documents']['b']['url']='https://www.oecd.org.example.com/book'
        self.assertRaises(ValueError,validate_pisa,self.data)

    def test_overlapping_codes(self):
        self.data['special']['all']['1']='invalid'
        self.assertRaises(ValueError,validate_pisa,self.data)

    def test_missing_cycle(self):
        self.data['cycles'].pop()
        self.assertRaises(ValueError,validate_pisa,self.data)


if __name__=='__main__':
    unittest.main()
