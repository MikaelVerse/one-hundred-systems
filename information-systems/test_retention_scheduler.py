import unittest
import retention_scheduler as m

class T(unittest.TestCase):
    def test_behaviour(self):
        s={"invoice":7}
        self.assertEqual([m.decide(r,2030,s) for r in [{"class":"invoice","created":2020},{"class":"invoice","created":2020,"legal_hold":True},{"class":"memo","created":2029}]],["delete","hold","classify"])
