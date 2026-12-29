import unittest
import monte_carlo_schedule as m

class T(unittest.TestCase):
    def test_behaviour(self):
        t=[(1,2,3)]*4
        self.assertEqual(m.on_time(t,12),1.0); self.assertEqual(m.on_time(t,3),0.0)
        self.assertAlmostEqual(m.on_time(t,8),0.5,delta=0.02)
