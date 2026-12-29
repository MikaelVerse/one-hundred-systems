"""Build and verify a manifest of model, data and config files."""
import hashlib, json, sys
from pathlib import Path

def digest(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()

def build(root):
    root = Path(root)
    return {p.relative_to(root).as_posix(): digest(p)
            for p in sorted(root.rglob("*")) if p.is_file()}

def verify(root, manifest):
    now = build(root)
    return {"changed": sorted(k for k in manifest if k in now and now[k] != manifest[k]),
            "missing": sorted(set(manifest) - set(now)),
            "added": sorted(set(now) - set(manifest))}

if __name__ == "__main__":
    print(json.dumps(build(sys.argv[1] if len(sys.argv) > 1 else "."), indent=2))
