import unittest,sys,os
sys.path.insert(0,os.path.dirname(os.path.dirname(__file__)))
from linkcheck import extract_links
class T(unittest.TestCase):
 def test_extract(self):self.assertEqual(extract_links('<a href="/a">x</a><a href="#top">y</a>','https://e.com'),['https://e.com/a'])
if __name__=='__main__':unittest.main()
