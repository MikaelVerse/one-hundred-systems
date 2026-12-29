"""Stop calling a failing dependency, then probe it again after a cool-off."""
class Circuit:
    def __init__(self,limit,cooloff): self.limit,self.cooloff,self.fails,self.opened=limit,cooloff,0,None
    def call(self,fn,now):
        if self.opened is not None and now-self.opened<self.cooloff: raise RuntimeError("open")
        try: out=fn()
        except Exception:
            self.fails+=1
            if self.fails>=self.limit: self.opened=now
            raise
        self.fails,self.opened=0,None
        return out
