"""Find likely hard-coded secrets by known prefixes and string entropy."""
import re
from math import log2
def entropy(s): return -sum(s.count(c)/len(s)*log2(s.count(c)/len(s)) for c in set(s))
def scan(text):
    hits=[]
    for n,line in enumerate(text.splitlines(),1):
        if re.search(r"AKIA[0-9A-Z]{16}|-----BEGIN [A-Z ]*PRIVATE KEY-----",line): hits.append((n,"known pattern"))
        elif any(entropy(t)>4.3 for t in re.findall(r"[A-Za-z0-9+/_-]{24,}",line)): hits.append((n,"high entropy"))
    return hits
