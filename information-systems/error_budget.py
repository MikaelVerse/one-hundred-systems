"""Service level objective burn rate and when to freeze releases."""
def burn_rate(slo,errors,total): return (errors/total)/(1-slo)
def decision(slo,short,long):
    if burn_rate(slo,*short)>14.4 and burn_rate(slo,*long)>14.4: return "page"
    return "freeze" if burn_rate(slo,*long)>1 else "ship"
