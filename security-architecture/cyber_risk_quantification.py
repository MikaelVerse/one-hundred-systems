"""FAIR-style Monte Carlo: event frequency times loss magnitude."""
import math, random

def poisson(lam, r):
    limit, k, p = math.exp(-lam), 0, 1.0
    while True:
        p *= r.random()
        if p <= limit:
            return k
        k += 1

def simulate(events_per_year, loss_low, loss_high, years=20000, seed=1):
    """loss_low and loss_high are the 5th and 95th percentiles of one event's loss."""
    r = random.Random(seed)
    mu = (math.log(loss_low) + math.log(loss_high)) / 2
    sigma = (math.log(loss_high) - math.log(loss_low)) / (2 * 1.645)
    return sorted(sum(r.lognormvariate(mu, sigma) for _ in range(poisson(events_per_year, r)))
                  for _ in range(years))

def summary(losses):
    n = len(losses)
    return {"mean": sum(losses) / n, "p50": losses[n // 2], "p95": losses[int(n * 0.95)]}

if __name__ == "__main__":
    for label, freq in (("today", 0.4), ("with control", 0.1)):
        s = summary(simulate(freq, 50_000, 900_000))
        print(f"{label:13} mean ${s['mean']:,.0f}  95th ${s['p95']:,.0f}")
