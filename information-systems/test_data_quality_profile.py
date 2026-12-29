import unittest
import data_quality_profile as m

class T(unittest.TestCase):
    def test_behaviour(self):
        rows=[{"id":1,"age":30},{"id":1,"age":999},{"id":2}]
        self.assertEqual(m.profile(rows,{"id":{"unique":True},"age":{"range":(0,120)}}),{"id":["duplicates"],"age":["incomplete","out of range"]})
