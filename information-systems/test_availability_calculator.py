import unittest
import availability_calculator as m

class T(unittest.TestCase):
    def test_behaviour(self):
        self.assertAlmostEqual(m.series(0.99,0.99),0.9801)
        self.assertAlmostEqual(m.parallel(0.99,0.99),0.9999)
        self.assertAlmostEqual(m.downtime_minutes_per_year(0.999),525.6)
