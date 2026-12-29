"""Ring with virtual nodes so adding a server moves only a fraction of keys."""
import bisect,hashlib
def h(s): return int(hashlib.sha256(s.encode()).hexdigest()[:16],16)
class Ring:
    def __init__(self,nodes,v=100):
        self.ring=sorted((h(f"{n}#{i}"),n) for n in nodes for i in range(v))
    def node(self,key):
        i=bisect.bisect(self.ring,(h(key),""))%len(self.ring)
        return self.ring[i][1]
