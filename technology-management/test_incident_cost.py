import unittest
import incident_cost as m

class T(unittest.TestCase):
    def test_behaviour(self):
        self.assertEqual(m.cost(60,1000,3,100,5000),1800.0); self.assertEqual(m.cost(10,0,0,0,5000),0.0)
