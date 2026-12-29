import unittest
import data_poisoning_check as m

class T(unittest.TestCase):
    def test_behaviour(self):
        pts=[((0,0),"a"),((0,1),"a"),((1,0),"a"),((1,1),"b"),((9,9),"b"),((9,8),"b"),((8,9),"b")]
        self.assertEqual(m.suspects(pts),[3])
