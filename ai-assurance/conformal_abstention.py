"""Split conformal prediction for classifiers."""
import math, random

def threshold(cal_probs, cal_labels, alpha=0.1):
    scores = sorted(1 - p[y] for p, y in zip(cal_probs, cal_labels))
    k = math.ceil((len(scores) + 1) * (1 - alpha))
    return scores[k - 1] if k <= len(scores) else 1.0

def predict_set(probs, q):
    return [i for i, p in enumerate(probs) if 1 - p <= q]

def decide(probs, q):
    s = predict_set(probs, q)
    return s[0] if len(s) == 1 else None

def simulate(n, rng):
    data, labels = [], []
    for _ in range(n):
        raw = [rng.random() ** 3 for _ in range(3)]
        p = [r / sum(raw) for r in raw]
        data.append(p)
        labels.append(rng.choices(range(3), weights=p)[0])
    return data, labels

if __name__ == "__main__":
    rng = random.Random(7)
    q = threshold(*simulate(2000, rng))
    x, y = simulate(5000, rng)
    cover = sum(t in predict_set(p, q) for p, t in zip(x, y)) / len(y)
    print(f"target 0.900  observed {cover:.3f}")
