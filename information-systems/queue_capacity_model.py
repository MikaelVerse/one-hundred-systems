"""Erlang C: how many agents or workers keep waiting time acceptable."""
from math import factorial,exp
def wait_probability(load,servers):
    if load>=servers: return 1.0
    top=load**servers/factorial(servers)*servers/(servers-load)
    return top/(sum(load**k/factorial(k) for k in range(servers))+top)
def staff_needed(load,max_wait_prob):
    n=int(load)+1
    while wait_probability(load,n)>max_wait_prob: n+=1
    return n
