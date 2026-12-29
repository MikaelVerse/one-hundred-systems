"""Explainable lexical checks for look-alike links."""
from urllib.parse import urlsplit
def reasons(url,brands=("paypal","microsoft","google")):
    u=urlsplit(url); h=u.hostname or ""
    out=[]
    if "@" in u.netloc: out.append("userinfo trick")
    if "xn--" in h: out.append("punycode")
    if h.replace(".","").isdigit(): out.append("raw ip")
    reg=".".join(h.split(".")[-2:])
    out+=[f"brand {b} on foreign domain" for b in brands if b in h and reg!=b+".com"]
    return out
