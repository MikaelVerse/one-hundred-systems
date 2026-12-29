"""Net present value and internal rate of return for technology investments."""
def npv(rate,flows): return sum(c/(1+rate)**i for i,c in enumerate(flows))
def irr(flows,lo=-0.99,hi=10.0):
    if npv(lo,flows)*npv(hi,flows)>0: raise ValueError("no rate in range")
    for _ in range(100):
        mid=(lo+hi)/2
        if npv(lo,flows)*npv(mid,flows)<=0: hi=mid
        else: lo=mid
    return mid
