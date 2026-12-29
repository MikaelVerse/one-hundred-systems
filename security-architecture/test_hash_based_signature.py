import unittest
from hash_based_signature import Signer, verify

class T(unittest.TestCase):
    def test_sign_verify_reuse(self):
        s = Signer(); sig = s.sign(b"m")
        self.assertTrue(verify(s.public, b"m", sig))
        self.assertFalse(verify(s.public, b"n", sig))
        with self.assertRaises(RuntimeError):
            s.sign(b"n")
