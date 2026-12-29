import unittest
import tool_call_validator as m

class T(unittest.TestCase):
    def test_behaviour(self):
        s={"pay":{"amount":(int,lambda a:0<a<=100)}}
        self.assertEqual(m.validate({"tool":"pay","args":{"amount":5}},s),[])
        self.assertEqual(m.validate({"tool":"pay","args":{"amount":500,"to":"x"}},s),["unexpected to","rejected amount"])
        self.assertEqual(m.validate({"tool":"rm"},s),["unknown tool"])
