"""Months left before storage or compute runs out."""
def months_left(history,limit):
    n=len(history); xm=(n-1)/2; ym=sum(history)/n
    slope=sum((i-xm)*(y-ym) for i,y in enumerate(history))/sum((i-xm)**2 for i in range(n))
    return None if slope<=0 else max(0.0,(limit-history[-1])/slope)
