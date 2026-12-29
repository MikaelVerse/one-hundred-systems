import unittest
import token_budget_breaker as m

class T(unittest.TestCase):
    def test_behaviour(self):
        b=m.Breaker(100,10)
        self.assertEqual([b.allow("search",1) for _ in range(3)],[True,True,False])
        self.assertFalse(m.Breaker(10,10).allow("a",11))
