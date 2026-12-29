"""Lamport one-time signature (educational). Refuses key reuse."""
import hashlib, hmac, secrets

def H(b):
    return hashlib.sha256(b).digest()

def bits(msg):
    d = int.from_bytes(H(msg), "big")
    return [(d >> (255 - i)) & 1 for i in range(256)]

class Signer:
    def __init__(self):
        self._sk = [(secrets.token_bytes(32), secrets.token_bytes(32)) for _ in range(256)]
        self.public = [(H(a), H(b)) for a, b in self._sk]
        self.used = False

    def sign(self, msg):
        if self.used:
            raise RuntimeError("one-time key already used")
        self.used = True
        return [self._sk[i][b] for i, b in enumerate(bits(msg))]

def verify(public, msg, sig):
    return len(sig) == 256 and all(
        hmac.compare_digest(H(s), public[i][b]) for i, (s, b) in enumerate(zip(sig, bits(msg))))

if __name__ == "__main__":
    s = Signer()
    sig = s.sign(b"release 1.0")
    print(verify(s.public, b"release 1.0", sig), verify(s.public, b"release 1.1", sig))
