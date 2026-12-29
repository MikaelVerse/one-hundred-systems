"""Circuit breaker that stops a runaway agent on spend, step count or repeated identical actions."""
class Breaker:
    def __init__(self,max_tokens,max_steps,max_repeat=3):
        self.tokens,self.steps,self.repeat=max_tokens,max_steps,max_repeat
        self.history=[]; self.open=False
    def allow(self,action,cost):
        self.history.append(action); self.tokens-=cost; self.steps-=1
        tail=self.history[-self.repeat:]
        loop=len(tail)==self.repeat and len(set(tail))==1
        if self.tokens<0 or self.steps<0 or loop: self.open=True
        return not self.open
