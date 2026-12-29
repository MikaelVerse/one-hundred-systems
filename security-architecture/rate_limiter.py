"""Token-bucket limiter for brute-force and abuse control."""
class Bucket:
    def __init__(self,rate,burst): self.rate,self.burst,self.tokens,self.t=rate,burst,burst,0.0
    def allow(self,now):
        self.tokens=min(self.burst,self.tokens+(now-self.t)*self.rate); self.t=now
        if self.tokens>=1: self.tokens-=1; return True
        return False
