import unittest
import saas_unit_economics as m

class T(unittest.TestCase):
    def test_behaviour(self):
        r=m.metrics(100,0.8,0.02,1000)
        self.assertAlmostEqual(r["ltv"],4000); self.assertAlmostEqual(r["ltv_to_cac"],4); self.assertAlmostEqual(r["payback_months"],12.5)
