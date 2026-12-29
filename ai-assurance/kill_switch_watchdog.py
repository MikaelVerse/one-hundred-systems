"""Heartbeat watchdog that latches a system into safe state until a human resets it."""
class Watchdog:
    def __init__(self,timeout): self.timeout,self.last,self.tripped=timeout,0,False
    def beat(self,now):
        if self.check(now): self.last=now
    def check(self,now):
        if now-self.last>self.timeout: self.tripped=True
        return not self.tripped
    def reset(self,now,operator):
        if not operator: raise PermissionError("human required")
        self.tripped,self.last=False,now
