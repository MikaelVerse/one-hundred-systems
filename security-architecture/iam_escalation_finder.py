"""Flag permission combinations that allow privilege escalation in an AWS-style policy."""
import json, sys
from fnmatch import fnmatchcase

PATHS = {
    "pass role to new function": ["iam:PassRole", "lambda:CreateFunction", "lambda:InvokeFunction"],
    "pass role to new instance": ["iam:PassRole", "ec2:RunInstances"],
    "rewrite own policy": ["iam:CreatePolicyVersion"],
    "attach admin policy": ["iam:AttachUserPolicy"],
    "mint keys for others": ["iam:CreateAccessKey"],
}

def _list(v):
    return v if isinstance(v, list) else [v]

def granted(policy, action):
    allow = False
    for s in _list(policy["Statement"]):
        if not any(fnmatchcase(action.lower(), a.lower()) for a in _list(s.get("Action", []))):
            continue
        if s["Effect"] == "Deny" and "*" in _list(s.get("Resource", "*")) and "Condition" not in s:
            return False
        allow |= s["Effect"] == "Allow"
    return allow

def findings(policy):
    return [name for name, needed in PATHS.items() if all(granted(policy, a) for a in needed)]

if __name__ == "__main__":
    print(findings(json.load(open(sys.argv[1]))))
