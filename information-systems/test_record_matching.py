import unittest
import record_matching as m

class T(unittest.TestCase):
    def test_behaviour(self):
        self.assertEqual(m.matches(["Smith, John","john smith","Jane Doe"]),[(0,1)])
