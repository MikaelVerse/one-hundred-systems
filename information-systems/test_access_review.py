import unittest
import access_review as m

class T(unittest.TestCase):
    def test_behaviour(self):
        a=[{"id":"x","owner":"gone","last_used":0,"admin":True},{"id":"y","owner":"me","last_used":199,"mfa":True}]
        self.assertEqual(m.review(a,{"me"},200),{"x":["orphaned","dormant","admin without MFA"]})
