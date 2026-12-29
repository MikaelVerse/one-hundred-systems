"""Exponential smoothing judged against the naive forecast it has to beat."""
def smooth(series,a):
    level=series[0]; out=[]
    for x in series[1:]:
        out.append(level); level=a*x+(1-a)*level
    return out
def mae(actual,pred): return sum(abs(a-b) for a,b in zip(actual,pred))/len(actual)
def beats_naive(series,a): return mae(series[1:],smooth(series,a))<mae(series[1:],series[:-1])
