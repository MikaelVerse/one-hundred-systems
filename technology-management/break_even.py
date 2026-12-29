"""Units and months until a product pays back."""
from math import ceil
def units(fixed,price,variable):
    if price<=variable: raise ValueError("never breaks even")
    return ceil(fixed/(price-variable))
def payback_months(upfront,monthly_profit): return ceil(upfront/monthly_profit) if monthly_profit>0 else None
