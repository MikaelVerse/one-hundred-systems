import unittest
from zero_trust_policy_engine import decide, POLICIES

OK = {"role": "finance", "device": "managed", "mfa": "phishing-resistant"}
class T(unittest.TestCase):
    def test_allow_deny(self):
        self.assertEqual(decide(POLICIES, OK)[0], "allow")
        self.assertEqual(decide(POLICIES, {**OK, "risk": "high"})[0], "deny")
        self.assertEqual(decide(POLICIES, {**OK, "device": "personal"}), ("deny", "default"))
        self.assertEqual(decide(POLICIES, {}), ("deny", "default"))
