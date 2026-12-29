import unittest
from threat_model_as_code import threats, DEMO

class T(unittest.TestCase):
    def test_counts_and_priority(self):
        r = threats(DEMO)
        self.assertEqual(len(r), 2 + 6 + 4 + 3 + 3)
        self.assertTrue(all(t["crosses_boundary"] for t in r[:3]))
        self.assertEqual(r[0]["target"], "browser -> api")
