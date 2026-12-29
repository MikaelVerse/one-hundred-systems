import unittest
from agent_capability_tokens import mint, attenuate, verify

K = b"test-key"
class T(unittest.TestCase):
    def setUp(self):
        self.p = mint(K, {"actions": ["read", "write"], "prefix": "a/"})
        self.c = attenuate(self.p, {"actions": ["read"], "expires": 100})
    def test_scope(self):
        self.assertTrue(verify(K, self.c, "read", "a/1", now=1))
        self.assertFalse(verify(K, self.c, "write", "a/1", now=1))
        self.assertFalse(verify(K, self.c, "read", "b/1", now=1))
        self.assertFalse(verify(K, self.c, "read", "a/1", now=101))
    def test_cannot_strip_restriction(self):
        forged = {"blocks": self.c["blocks"][:1], "sig": self.c["sig"]}
        self.assertFalse(verify(K, forged, "write", "a/1", now=1))
