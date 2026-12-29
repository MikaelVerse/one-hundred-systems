import unittest
import weighted_scorecard as m

class T(unittest.TestCase):
    def test_behaviour(self):
        v={"a":{"cost":5,"sso":1},"b":{"cost":9,"sso":0},"c":{"cost":3,"sso":1}}
        self.assertEqual([n for n,_ in m.rank(v,{"cost":1},("sso",))],["a","c"])
