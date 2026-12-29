import unittest
import consistent_hashing as m

class T(unittest.TestCase):
    def test_behaviour(self):
        a,b=m.Ring("abc"),m.Ring("abcd"); keys=[str(i) for i in range(2000)]
        moved=[k for k in keys if a.node(k)!=b.node(k)]
        self.assertTrue(all(b.node(k)=="d" for k in moved)); self.assertLess(len(moved),800)
