"""Use 'python3 test_regression.py original' to reproduce the two prior failures."""
import sys
import unittest
if sys.argv[1:] == ['original']:
    sys.argv.pop()
    from original_checker import review
else:
    from check_queue import review

class Regression(unittest.TestCase):
    def route(self,url):
        return next(review([dict(id='42', title='Setup', alt='Cable', description='Audio', url=url)]))['route']
    def test_letters_in_port(self):
        self.assertEqual(self.route('https://example.org:abc/a'),'repair')
    def test_port_too_large(self):
        self.assertEqual(self.route('https://example.org:70000/a'),'repair')
    def test_valid_custom_port(self):
        self.assertEqual(self.route('https://example.org:8443/a'),'editor review')
if __name__=='__main__':
    unittest.main()
