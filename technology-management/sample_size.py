"""How many users a test needs before it can answer the question."""
from math import sqrt,ceil
def per_group(base,lift,z_alpha=1.959964,z_power=0.841621):
    p2=base+lift; mid=(base+p2)/2
    n=(z_alpha*sqrt(2*mid*(1-mid))+z_power*sqrt(base*(1-base)+p2*(1-p2)))**2/lift**2
    return ceil(n)
