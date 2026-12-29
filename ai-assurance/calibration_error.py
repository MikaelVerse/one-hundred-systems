"""Expected calibration error: does 90% confidence really mean right 90% of the time?"""
def ece(conf,correct,bins=10):
    buckets={}
    for c,y in zip(conf,correct):
        buckets.setdefault(min(int(c*bins),bins-1),[]).append((c,y))
    n=len(conf)
    return sum(len(b)/n*abs(sum(y for _,y in b)/len(b)-sum(c for c,_ in b)/len(b)) for b in buckets.values())
