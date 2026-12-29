import unittest
import control_mapping as m

class T(unittest.TestCase):
    def test_behaviour(self):
        c={"mfa":["AC-1","IA-2"],"logs":["AU-2"]}
        self.assertEqual(m.gaps(["AC-1","AU-2","CP-9"],c),["CP-9"]); self.assertEqual(m.leverage(c)[0],"mfa")
