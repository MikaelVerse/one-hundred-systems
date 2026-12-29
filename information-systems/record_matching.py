"""Link duplicate customer records that are spelled differently."""
import re
from difflib import SequenceMatcher
def norm(s): return " ".join(sorted(re.findall(r"\w+",s.lower())))
def matches(names,threshold=0.88):
    n=[norm(x) for x in names]
    return [(i,j) for i in range(len(n)) for j in range(i+1,len(n)) if SequenceMatcher(None,n[i],n[j]).ratio()>=threshold]
