import unittest
import forecast_backtest as m

class T(unittest.TestCase):
    def test_behaviour(self):
        self.assertTrue(m.beats_naive([10,14,9,13,10,14,9,13],0.3))
        self.assertFalse(m.beats_naive([1,2,3,4,5,6],0.3))
