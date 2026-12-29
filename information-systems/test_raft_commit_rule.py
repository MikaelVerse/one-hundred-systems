import unittest
import raft_commit_rule as m

class T(unittest.TestCase):
    def test_behaviour(self):
        self.assertEqual(m.commit_index([3,3,1,0,3],[1,2,2],2,0),3)
        self.assertEqual(m.commit_index([2,2,2],[1,1],2,0),0)
