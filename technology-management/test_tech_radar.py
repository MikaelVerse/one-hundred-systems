import unittest
import tech_radar as m

class T(unittest.TestCase):
    def test_behaviour(self):
        self.assertEqual([m.ring({"end_of_support":e,"teams_using":u},2027) for e,u in [(2027,9),(2028,9),(2035,5),(2035,1)]],["retire now","plan exit","adopt","trial"])
