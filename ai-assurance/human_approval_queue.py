"""Two-person approval for high-impact agent actions; the requester can never approve their own."""
class Queue:
    def __init__(self,needed=2): self.needed,self.items=needed,{}
    def request(self,i,who): self.items[i]={"by":who,"ok":set()}
    def approve(self,i,who):
        it=self.items[i]
        if who==it["by"]: raise PermissionError("self-approval")
        it["ok"].add(who)
    def released(self,i): return len(self.items[i]["ok"])>=self.needed
