"""Detect added, removed and modified files against a hashed baseline."""
import hashlib,pathlib
def snapshot(root):
    r=pathlib.Path(root)
    return {str(f.relative_to(r)):hashlib.sha256(f.read_bytes()).hexdigest() for f in r.rglob("*") if f.is_file()}
def diff(a,b):
    return {"added":sorted(b.keys()-a.keys()),"removed":sorted(a.keys()-b.keys()),
            "changed":sorted(k for k in a.keys()&b.keys() if a[k]!=b[k])}
