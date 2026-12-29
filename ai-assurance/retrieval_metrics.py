"""Recall@k, mean reciprocal rank and nDCG for judging a retrieval pipeline."""
from math import log2
def recall_at_k(ranked,relevant,k):
    return len(set(ranked[:k])&set(relevant))/len(set(relevant))
def mrr(ranked,relevant):
    return next((1/i for i,d in enumerate(ranked,1) if d in relevant),0.0)
def ndcg(ranked,relevant,k):
    dcg=sum(1/log2(i+1) for i,d in enumerate(ranked[:k],1) if d in relevant)
    best=sum(1/log2(i+1) for i in range(1,min(k,len(relevant))+1))
    return dcg/best if best else 0.0
