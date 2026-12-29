"""Redact emails, US SSNs and Luhn-valid card numbers before text reaches a model or a log."""
import re
def luhn(n):
    d=[int(c) for c in n][::-1]
    return sum(x if i%2==0 else (x*2-9 if x>4 else x*2) for i,x in enumerate(d))%10==0
def redact(t):
    t=re.sub(r"[\w.+-]+@[\w-]+\.[\w.]+\w","[EMAIL]",t)
    t=re.sub(r"\b\d{3}-\d{2}-\d{4}\b","[SSN]",t)
    def card(m):
        n=re.sub(r"\D","",m.group())
        return "[CARD]" if luhn(n) else m.group()
    return re.sub(r"\b\d(?:[ -]?\d){12,18}\b",card,t)
