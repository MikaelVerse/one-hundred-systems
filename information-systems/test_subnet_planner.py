import unittest
import subnet_planner as m

class T(unittest.TestCase):
    def test_behaviour(self):
        self.assertEqual(m.plan("10.0.0.0/24",{"a":50,"b":100}),{"b":"10.0.0.0/25","a":"10.0.0.128/26"})
        with self.assertRaises(ValueError): m.plan("10.0.0.0/28",{"a":50})
