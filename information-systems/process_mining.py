"""Discover the real workflow from event logs and spot rework."""
from collections import Counter
def follows(traces): return Counter((a,b) for t in traces for a,b in zip(t,t[1:]))
def rework_rate(traces): return sum(len(set(t))<len(t) for t in traces)/len(traces)
