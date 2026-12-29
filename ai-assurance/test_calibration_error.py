import unittest
import calibration_error as m

class T(unittest.TestCase):
    def test_behaviour(self):
        self.assertAlmostEqual(m.ece([0.75]*4,[1,1,1,0]),0.0)
        self.assertAlmostEqual(m.ece([0.9]*2,[0,0]),0.9)
