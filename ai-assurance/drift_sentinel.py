"""Population Stability Index and two-sample Kolmogorov-Smirnov distance."""
import bisect, math, random

def psi(expected, actual, bins=10):
    ref = sorted(expected)
    edges = [ref[int(len(ref) * i / bins)] for i in range(1, bins)]
    def share(xs):
        counts = [0] * bins
        for x in xs:
            counts[bisect.bisect_right(edges, x)] += 1
        return [max(c / len(xs), 1e-6) for c in counts]
    return sum((a - e) * math.log(a / e) for e, a in zip(share(expected), share(actual)))

def ks(a, b):
    a, b = sorted(a), sorted(b)
    return max(abs(bisect.bisect_right(a, x) / len(a) - bisect.bisect_right(b, x) / len(b))
               for x in a + b)

def report(ref, live):
    p, d = psi(ref, live), ks(ref, live)
    critical = 1.36 * math.sqrt((len(ref) + len(live)) / (len(ref) * len(live)))
    return {"psi": p, "ks": d, "drift": p > 0.2 or d > critical}

if __name__ == "__main__":
    r = random.Random(3)
    ref = [r.gauss(0, 1) for _ in range(2000)]
    print(report(ref, [r.gauss(0.6, 1) for _ in range(2000)]))
