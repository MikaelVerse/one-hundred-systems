import unittest
import earned_value as m

class T(unittest.TestCase):
    def test_behaviour(self):
        s=m.status(100,0.5,0.4,50)
        self.assertAlmostEqual(s["cpi"],0.8); self.assertAlmostEqual(s["spi"],0.8); self.assertAlmostEqual(s["forecast"],125)
