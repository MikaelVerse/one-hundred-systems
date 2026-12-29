"""Two-proportion significance test, so a lucky week is not called a win."""
from math import sqrt,erf
def p_value(a_wins,a_n,b_wins,b_n):
    p=(a_wins+b_wins)/(a_n+b_n); se=sqrt(p*(1-p)*(1/a_n+1/b_n))
    if not se: return 1.0
    z=abs(a_wins/a_n-b_wins/b_n)/se
    return 1-erf(z/sqrt(2))
