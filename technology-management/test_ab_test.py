import unittest
import ab_test as m

class T(unittest.TestCase):
    def test_behaviour(self):
        self.assertAlmostEqual(m.p_value(50,100,50,100),1.0)
        self.assertLess(m.p_value(100,1000,150,1000),0.01); self.assertGreater(m.p_value(5,50,7,50),0.3)
