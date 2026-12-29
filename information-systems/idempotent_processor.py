"""Process each message once even when the network delivers it twice."""
class Processor:
    def __init__(self): self.seen,self.balance={},0
    def apply(self,key,amount):
        if key in self.seen:
            if self.seen[key][0]!=amount: raise ValueError("key reused with new payload")
            return self.seen[key][1]
        self.balance+=amount; self.seen[key]=(amount,self.balance)
        return self.balance
