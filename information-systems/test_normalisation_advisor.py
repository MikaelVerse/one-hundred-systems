import unittest
import normalisation_advisor as m

class T(unittest.TestCase):
    def test_behaviour(self):
        fds=[("A","B"),("B","C")]
        self.assertEqual(m.keys("ABC",fds),[("A",)])
        self.assertEqual(m.bcnf_violations("ABC",fds),[("B","C")])
