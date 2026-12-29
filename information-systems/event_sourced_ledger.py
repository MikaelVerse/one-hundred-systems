"""Balances rebuilt from immutable events, with overdraft refused."""
class Ledger:
    def __init__(self): self.events=[]
    def balance(self,a,upto=None):
        return sum((amt if to==a else 0)-(amt if frm==a else 0) for frm,to,amt in self.events[:upto])
    def move(self,frm,to,amt):
        if amt<=0: raise ValueError("amount")
        if frm!="bank" and self.balance(frm)<amt: raise ValueError("insufficient")
        self.events.append((frm,to,amt))
