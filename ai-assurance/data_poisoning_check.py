"""Flag training labels that disagree with their nearest neighbours."""
def suspects(points,k=3):
    out=[]
    for i,(x,y) in enumerate(points):
        near=sorted((sum((a-b)**2 for a,b in zip(x,x2)),y2) for j,(x2,y2) in enumerate(points) if j!=i)[:k]
        if sum(y2!=y for _,y2 in near)>k/2: out.append(i)
    return out
