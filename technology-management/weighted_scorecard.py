"""Vendor selection with weights, must-haves and a tie you can explain."""
def rank(vendors,weights,must=()):
    total=sum(weights.values())
    scores={n:round(sum(v.get(k,0)*w for k,w in weights.items())/total,3)
            for n,v in vendors.items() if all(v.get(x) for x in must)}
    return sorted(scores.items(),key=lambda x:(-x[1],x[0]))
