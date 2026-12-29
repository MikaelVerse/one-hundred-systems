import unittest
import fairness_gap as m

class T(unittest.TestCase):
    def test_behaviour(self):
        rows=[("a",1,1),("a",1,0),("b",1,1),("b",0,1)]
        self.assertEqual(m.impact_ratio(rows),0.5)
        self.assertEqual(m.rates(rows)["b"]["tpr"],0.5)
