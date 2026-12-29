"""Selection-rate ratio and true-positive-rate gap between groups. A screening metric, not a legal finding."""
def rates(rows):
    g={}
    for group,pred,truth in rows:
        s=g.setdefault(group,[0,0,0,0]); s[0]+=1; s[1]+=pred; s[2]+=truth; s[3]+=pred and truth
    return {k:{"selection":s[1]/s[0],"tpr":s[3]/s[2] if s[2] else None} for k,s in g.items()}
def impact_ratio(rows):
    v=[x["selection"] for x in rates(rows).values()]
    return min(v)/max(v) if max(v) else 1.0
