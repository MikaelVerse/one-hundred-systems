import unittest
import password_hashing as m

class T(unittest.TestCase):
    def test_behaviour(self):
        s=m.make("correct horse"); self.assertTrue(m.check("correct horse",s))
        self.assertFalse(m.check("wrong",s)); self.assertNotEqual(s,m.make("correct horse"))
