import unittest
import impossible_travel as m

class T(unittest.TestCase):
    def test_behaviour(self):
        boston,paris=(42.36,-71.06),(48.86,2.35)
        self.assertEqual(m.flags([(0,boston),(1,paris)]),[1])
        self.assertEqual(m.flags([(0,boston),(9,paris)]),[])
