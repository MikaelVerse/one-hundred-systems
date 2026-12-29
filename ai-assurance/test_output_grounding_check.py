import unittest
import output_grounding_check as m

class T(unittest.TestCase):
    def test_behaviour(self):
        self.assertEqual(m.ungrounded("Revenue was 1,200 up 9%",["revenue 1200, growth 7%"]),["9"])
