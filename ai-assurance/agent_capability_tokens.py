"""HMAC-chained capability tokens: holders may add restrictions, never remove them."""
import hashlib, hmac, json, time

def _mac(key, data):
    return hmac.new(key, data.encode(), hashlib.sha256).digest()

def mint(root_key, caveat):
    block = json.dumps(caveat, sort_keys=True)
    return {"blocks": [block], "sig": _mac(root_key, block).hex()}

def attenuate(token, caveat):
    block = json.dumps(caveat, sort_keys=True)
    return {"blocks": token["blocks"] + [block],
            "sig": _mac(bytes.fromhex(token["sig"]), block).hex()}

def verify(root_key, token, action, resource, now=None):
    now = time.time() if now is None else now
    if not token.get("blocks"):
        return False
    key = root_key
    for block in token["blocks"]:
        key = _mac(key, block)
    if not hmac.compare_digest(key.hex(), token.get("sig", "")):
        return False
    for block in token["blocks"]:
        c = json.loads(block)
        if "actions" in c and action not in c["actions"]:
            return False
        if "prefix" in c and not resource.startswith(c["prefix"]):
            return False
        if "expires" in c and now >= c["expires"]:
            return False
    return True

if __name__ == "__main__":
    key = b"demo-only-key"
    parent = mint(key, {"actions": ["read", "write"], "prefix": "tickets/"})
    child = attenuate(parent, {"actions": ["read"], "expires": time.time() + 60})
    print("child read :", verify(key, child, "read", "tickets/42"))
    print("child write:", verify(key, child, "write", "tickets/42"))
