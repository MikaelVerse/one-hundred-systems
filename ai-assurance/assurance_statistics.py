"""Confidence bounds for reliability claims."""
import math

def trials_needed(max_failure_rate, confidence=0.95):
    """Failure-free independent trials needed to support the claim."""
    return math.ceil(math.log(1 - confidence) / math.log1p(-max_failure_rate))

def wilson(successes, n, z=1.96):
    p = successes / n
    d = 1 + z * z / n
    centre = p + z * z / (2 * n)
    half = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n))
    return (centre - half) / d, (centre + half) / d

def alert_precision(sensitivity, false_positive_rate, prevalence):
    tp = sensitivity * prevalence
    return tp / (tp + false_positive_rate * (1 - prevalence))

if __name__ == "__main__":
    for rate in (1e-2, 1e-4, 1e-6):
        print(f"failure rate <= {rate:g}: {trials_needed(rate):,} clean trials")
    print(f"99% detector, 1 in 100,000: precision {alert_precision(0.99, 0.01, 1e-5):.4%}")
