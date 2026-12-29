"""Compare running configuration with the approved baseline."""
def flat(d,pre=""):
    out={}
    for k,v in d.items():
        if isinstance(v,dict): out.update(flat(v,f"{pre}{k}."))
        else: out[pre+k]=v
    return out
def drift(base,live):
    a,b=flat(base),flat(live)
    return {k:(a.get(k),b.get(k)) for k in sorted(a.keys()|b.keys()) if a.get(k)!=b.get(k)}
