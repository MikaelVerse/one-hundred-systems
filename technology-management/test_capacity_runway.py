import unittest
import capacity_runway as m

class T(unittest.TestCase):
    def test_behaviour(self):
        self.assertAlmostEqual(m.months_left([10,20,30],90),6.0); self.assertIsNone(m.months_left([5,5,5],10))
