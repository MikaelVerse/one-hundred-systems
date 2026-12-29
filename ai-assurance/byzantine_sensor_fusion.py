"""Fault-tolerant averaging."""

def fuse(readings, f):
    if f < 0 or len(readings) < 2 * f + 1:
        raise ValueError("need at least 2f+1 readings")
    xs = sorted(readings)[f:len(readings) - f]
    return sum(xs) / len(xs)

if __name__ == "__main__":
    print(fuse([20.1, 19.9, 20.0, 500.0, -80.0], f=2))
