"""Find public-key and legacy cryptography references and emit an inventory."""
import json, re, sys
from pathlib import Path

RULES = {
    "RSA": (r"\bRSA(?![A-Za-z])|ssh-rsa|RS(256|384|512)\b", "quantum-vulnerable"),
    "ECC": (r"ECDSA|ECDH|\bES(256|384|512)\b|secp\d+[rk]1|prime256v1|[Ee]d25519|[Xx]25519(?!MLKEM)", "quantum-vulnerable"),
    "FiniteFieldDH": (r"Diffie.?Hellman|\bDHE?[-_]RSA|\bffdhe\d+", "quantum-vulnerable"),
    "Legacy": (r"\bMD5\b|\bSHA-?1\b|\b3DES\b|\bRC4\b", "broken-or-weak"),
    "PQC": (r"ML-?KEM|ML-?DSA|SLH-?DSA|X25519MLKEM768", "post-quantum"),
}

def scan_text(text, name="<text>"):
    hits = []
    for no, line in enumerate(text.splitlines(), 1):
        for algo, (pattern, status) in RULES.items():
            if re.search(pattern, line):
                hits.append({"file": name, "line": no, "algorithm": algo, "status": status})
    return hits

def scan_tree(root):
    hits = []
    for p in sorted(Path(root).rglob("*")):
        if p.is_file() and p.stat().st_size < 2_000_000 and ".git" not in p.parts:
            hits += scan_text(p.read_text(errors="ignore"), str(p))
    return hits

if __name__ == "__main__":
    print(json.dumps(scan_tree(sys.argv[1] if len(sys.argv) > 1 else "."), indent=2))
