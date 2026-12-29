import unittest
import totp_verifier as m

class T(unittest.TestCase):
    def test_behaviour(self):
        self.assertEqual(m.totp(b"12345678901234567890",59),"94287082")
        self.assertEqual(m.totp(b"12345678901234567890",1111111109),"07081804")
