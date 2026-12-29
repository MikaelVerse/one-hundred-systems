"""Percentiles by nearest rank, because averages hide the slow requests."""
from math import ceil
def percentile(values,q):
    s=sorted(values)
    return s[max(0,ceil(q/100*len(s))-1)]
def summary(values): return {q:percentile(values,q) for q in (50,95,99)}
