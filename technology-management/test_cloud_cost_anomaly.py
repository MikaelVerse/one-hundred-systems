import unittest
import cloud_cost_anomaly as m

class T(unittest.TestCase):
    def test_behaviour(self):
        self.assertEqual(m.anomalies([10,11,10,9,10,11,10,10,60,10]),[8])
