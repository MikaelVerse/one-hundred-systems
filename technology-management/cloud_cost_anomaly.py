"""Catch a runaway bill using the median, so one spike cannot hide the next."""
from statistics import median
def anomalies(costs,window=7,factor=4):
    out=[]
    for i in range(window,len(costs)):
        past=costs[i-window:i]; mid=median(past)
        spread=median(abs(x-mid) for x in past) or mid*0.05
        if costs[i]-mid>factor*spread: out.append(i)
    return out
