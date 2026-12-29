import unittest
import dependency_order as m

class T(unittest.TestCase):
    def test_behaviour(self):
        o,c=m.order({"web":["app"],"app":["db"]}); self.assertEqual(o,["db","app","web"])
        self.assertIsNotNone(m.order({"a":["b"],"b":["a"]})[1])
