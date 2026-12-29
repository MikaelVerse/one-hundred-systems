import unittest
import risk_register as m

class T(unittest.TestCase):
    def test_behaviour(self):
        self.assertEqual(m.triage([{"id":"a","likelihood":2,"impact":2},{"id":"b","likelihood":5,"impact":4}]),[("b",20,"escalate"),("a",4,"assign owner")])
