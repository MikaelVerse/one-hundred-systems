"""Merkle tree with inclusion proofs, using RFC 6962 leaf and node prefixes."""
import hashlib

def H(b):
    return hashlib.sha256(b).digest()

def leaf(e):
    return H(b"\x00" + e)

def node(a, b):
    return H(b"\x01" + a + b)

def split(n):
    k = 1
    while k * 2 < n:
        k *= 2
    return k

def root(entries):
    if not entries:
        return H(b"")
    if len(entries) == 1:
        return leaf(entries[0])
    k = split(len(entries))
    return node(root(entries[:k]), root(entries[k:]))

def proof(entries, i):
    if len(entries) == 1:
        return []
    k = split(len(entries))
    if i < k:
        return proof(entries[:k], i) + [("R", root(entries[k:]))]
    return proof(entries[k:], i - k) + [("L", root(entries[:k]))]

def verify(entry, path, expected_root):
    h = leaf(entry)
    for side, sib in path:
        h = node(sib, h) if side == "L" else node(h, sib)
    return h == expected_root

if __name__ == "__main__":
    log = [b"alice login", b"bob export", b"alice logout"]
    r = root(log)
    print("root", r.hex()[:16], "proof ok:", verify(log[1], proof(log, 1), r))
