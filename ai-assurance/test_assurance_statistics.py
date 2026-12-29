import unittest
from assurance_statistics import trials_needed, wilson, alert_precision

class T(unittest.TestCase):
    def test_rule_of_three(self):
        self.assertEqual(trials_needed(0.01), 299)
    def test_interval(self):
        lo, hi = wilson(95, 100)
        self.assertTrue(0.88 < lo < 0.95 < hi < 0.99)
    def test_base_rate(self):
        self.assertLess(alert_precision(0.99, 0.01, 1e-5), 0.001)
