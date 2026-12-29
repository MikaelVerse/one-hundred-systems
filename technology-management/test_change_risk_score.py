import unittest
import change_risk_score as m

class T(unittest.TestCase):
    def test_behaviour(self):
        self.assertEqual(m.route({"rollback":1,"tested":1}),"standard")
        self.assertEqual(m.route({"customer_facing":1,"rollback":1,"tested":1}),"peer")
        self.assertEqual(m.route({"customer_facing":1,"services":2}),"board")
