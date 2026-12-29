"""Choose the projects that return the most within a fixed budget."""
def select(projects,budget):
    best={0:(0,[])}
    for name,cost,value in projects:
        for spent,(v,names) in list(best.items()):
            c=spent+cost
            if c<=budget and v+value>best.get(c,(-1,None))[0]: best[c]=(v+value,names+[name])
    return max(best.values())
