import unittest
import npv_irr as m

class T(unittest.TestCase):
    def test_behaviour(self):
        self.assertAlmostEqual(m.npv(0.1,[-100,110]),0.0)
        self.assertAlmostEqual(m.irr([-100,110]),0.1,places=6)
