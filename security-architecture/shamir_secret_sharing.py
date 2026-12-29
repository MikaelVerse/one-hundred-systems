"""Shamir secret sharing over a prime field."""
import secrets

P = 2**521 - 1

def split(secret, k, n):
    if not (0 <= secret < P and 1 < k <= n < P):
        raise ValueError("bad parameters")
    coeffs = [secret] + [secrets.randbelow(P) for _ in range(k - 1)]
    def f(x):
        y = 0
        for c in reversed(coeffs):
            y = (y * x + c) % P
        return y
    return [(x, f(x)) for x in range(1, n + 1)]

def combine(shares):
    total = 0
    for i, (xi, yi) in enumerate(shares):
        num = den = 1
        for j, (xj, _) in enumerate(shares):
            if i != j:
                num = num * -xj % P
                den = den * (xi - xj) % P
        total = (total + yi * num * pow(den, -1, P)) % P
    return total

if __name__ == "__main__":
    shares = split(int.from_bytes(b"root-key", "big"), 3, 5)
    print(combine(shares[1:4]).to_bytes(8, "big"))
