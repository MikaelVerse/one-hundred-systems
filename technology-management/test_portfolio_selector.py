import unittest
import portfolio_selector as m

class T(unittest.TestCase):
    def test_behaviour(self):
        self.assertEqual(m.select([("a",6,30),("b",5,20),("c",5,20)],10),(40,["b","c"]))
