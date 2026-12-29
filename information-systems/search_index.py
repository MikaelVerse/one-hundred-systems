"""Inverted index with TF-IDF ranking, built from scratch."""
import re
from math import log
def tokens(t): return re.findall(r"\w+",t.lower())
def search(docs,query):
    n=len(docs); tf={d:tokens(t) for d,t in docs.items()}; score={}
    for q in set(tokens(query)):
        hits=[d for d in tf if q in tf[d]]
        for d in hits: score[d]=score.get(d,0)+tf[d].count(q)/len(tf[d])*log(1+n/len(hits))
    return sorted(score,key=lambda d:(-score[d],d))
