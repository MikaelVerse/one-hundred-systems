import unittest
from crypto_inventory import scan_text

def algos(t):
    return {h["algorithm"] for h in scan_text(t)}

class T(unittest.TestCase):
    def test_detects(self):
        self.assertIn("RSA", algos("alg: RS256"))
        self.assertIn("ECC", algos("curve = secp256r1"))
        self.assertIn("Legacy", algos("hashlib: MD5"))
    def test_hybrid_is_not_flagged_as_classical(self):
        self.assertEqual(algos("group: X25519MLKEM768"), {"PQC"})
    def test_clean(self):
        self.assertEqual(algos("AES-256-GCM with SHA-384"), set())
