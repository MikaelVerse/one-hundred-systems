import unittest
import error_budget as m

class T(unittest.TestCase):
    def test_behaviour(self):
        self.assertAlmostEqual(m.burn_rate(0.999,1,1000),1.0)
        self.assertEqual(m.decision(0.999,(20,1000),(20,1000)),"page")
        self.assertEqual(m.decision(0.999,(0,10),(2,1000)),"freeze")
