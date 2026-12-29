import unittest
from iam_escalation_finder import findings

def pol(*s):
    return {"Statement": list(s)}

class T(unittest.TestCase):
    def test_wildcard(self):
        self.assertEqual(len(findings(pol({"Effect": "Allow", "Action": "*", "Resource": "*"}))), 5)
    def test_combination_and_deny(self):
        a = {"Effect": "Allow", "Action": ["iam:PassRole", "ec2:RunInstances"], "Resource": "*"}
        self.assertEqual(findings(pol(a)), ["pass role to new instance"])
        d = {"Effect": "Deny", "Action": "iam:*", "Resource": "*"}
        self.assertEqual(findings(pol(a, d)), [])
