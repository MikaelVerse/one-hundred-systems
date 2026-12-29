"""Candidate keys and BCNF violations from functional dependencies."""
from itertools import combinations
def closure(attrs,fds):
    s=set(attrs)
    while True:
        new={a for l,r in fds if set(l)<=s for a in r}-s
        if not new: return s
        s|=new
def keys(rel,fds):
    found=[]
    for n in range(1,len(rel)+1):
        for c in combinations(sorted(rel),n):
            if not any(set(k)<=set(c) for k in found) and closure(c,fds)>=set(rel): found.append(c)
    return found
def bcnf_violations(rel,fds):
    return [(l,r) for l,r in fds if not set(r)<=set(l) and not closure(l,fds)>=set(rel)]
