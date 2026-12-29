import unittest
import eval_regression_gate as m

class T(unittest.TestCase):
    def test_behaviour(self):
        r=m.gate({"a":True,"b":False},{"a":False,"b":True})
        self.assertEqual((r["ship"],r["broken"],r["fixed"]),(False,["a"],["b"]))
