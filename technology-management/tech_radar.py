"""Which technologies to adopt, hold or retire, from support dates and use."""
def ring(t,year):
    if t["end_of_support"]<=year: return "retire now"
    if t["end_of_support"]-year<=1: return "plan exit"
    return "adopt" if t["teams_using"]>=3 else "trial"
