"""Least-recently-used cache with hit-rate reporting."""
from collections import OrderedDict
class LRU:
    def __init__(self,size): self.size,self.d,self.hits,self.calls=size,OrderedDict(),0,0
    def get(self,k):
        self.calls+=1
        if k not in self.d: return None
        self.hits+=1; self.d.move_to_end(k); return self.d[k]
    def put(self,k,v):
        self.d[k]=v; self.d.move_to_end(k)
        if len(self.d)>self.size: self.d.popitem(last=False)
