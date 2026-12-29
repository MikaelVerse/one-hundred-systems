"""Small attribute-based policy decision point."""

def matches(conditions, request):
    for key, want in conditions.items():
        have = request.get(key)
        if isinstance(want, list):
            if have not in want:
                return False
        elif have != want:
            return False
    return True

def decide(policies, request):
    hits = [p for p in policies if matches(p["when"], request)]
    for p in hits:
        if p["effect"] == "deny":
            return "deny", p["id"]
    for p in hits:
        if p["effect"] == "allow":
            return "allow", p["id"]
    return "deny", "default"

POLICIES = [
    {"id": "finance-managed", "effect": "allow",
     "when": {"role": "finance", "device": "managed", "mfa": "phishing-resistant"}},
    {"id": "block-high-risk", "effect": "deny", "when": {"risk": "high"}},
]

if __name__ == "__main__":
    print(decide(POLICIES, {"role": "finance", "device": "managed", "mfa": "phishing-resistant"}))
