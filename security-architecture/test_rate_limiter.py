import unittest
import rate_limiter as m

class T(unittest.TestCase):
    def test_behaviour(self):
        b=m.Bucket(1,2)
        self.assertEqual([b.allow(0),b.allow(0),b.allow(0),b.allow(1)],[True,True,False,True])
