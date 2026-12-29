"""Progress on objectives, including measures that should go down."""
def progress(kr):
    start,target,now=kr
    return max(0.0,min(1.0,(now-start)/(target-start)))
def objective(krs): return sum(map(progress,krs))/len(krs)
