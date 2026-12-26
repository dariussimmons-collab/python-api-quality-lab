from check_queue import review
import unittest
class Checks(unittest.TestCase):
    base=dict(id='1',title='Guide',alt='Meter',description='Setup',url='https://example.org/')
    def test_clean(self):
        self.assertEqual(list(review([self.base]))[0]['route'],'editor review')
    def test_both_duplicates(self):
        self.assertEqual([r['flags'] for r in review([self.base]*2)],[['duplicate ID']]*2)
    def test_whitespace(self):
        self.assertEqual(next(review([dict(self.base,alt=' ')]))['flags'],['missing alt'])
    def test_bad_url(self):
        for url in ('http://example.org','https://[','https://','javascript:void(0)'):
            self.assertIn('check URL format',next(review([dict(self.base,url=url)]))['flags'])
if __name__=='__main__':
    unittest.main()
