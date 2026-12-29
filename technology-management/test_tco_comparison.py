import unittest
import tco_comparison as m

class T(unittest.TestCase):
    def test_behaviour(self):
        o={"cloud":{"upfront":0,"annual":50},"own":{"upfront":120,"annual":10}}
        self.assertEqual((m.cheapest(o,2),m.cheapest(o,5)),("cloud","own"))
