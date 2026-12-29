"""Probability of hitting a delivery date from three-point estimates."""
import random
def on_time(tasks,deadline,runs=20000,seed=1):
    r=random.Random(seed)
    return sum(sum(r.triangular(lo,hi,mode) for lo,mode,hi in tasks)<=deadline for _ in range(runs))/runs
