import unittest
from merkle_audit_log import root, proof, verify

class T(unittest.TestCase):
    def test_all_sizes(self):
        for n in range(1, 18):
            log = [str(i).encode() for i in range(n)]
            r = root(log)
            for i in range(n):
                self.assertTrue(verify(log[i], proof(log, i), r))
                self.assertFalse(verify(b"forged", proof(log, i), r))
