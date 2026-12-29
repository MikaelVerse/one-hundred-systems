import unittest
import schema_change_check as m

class T(unittest.TestCase):
    def test_behaviour(self):
        old={"id":{"type":"int"},"n":{"type":"str"}}; new={"id":{"type":"str"},"x":{"type":"int","required":True}}
        self.assertEqual(m.breaking(old,new),["removed n","type changed id","new required x"])
