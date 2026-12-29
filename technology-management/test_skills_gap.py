import unittest
import skills_gap as m

class T(unittest.TestCase):
    def test_behaviour(self):
        self.assertEqual(m.gaps({"k8s":3,"iam":2,"sql":1},{"a":{"k8s":3,"sql":2},"b":{"sql":1}}),{"k8s":"single point of failure","iam":"none"})
