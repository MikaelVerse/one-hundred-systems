"""Score, rank and escalate risks against a stated appetite."""
def triage(risks,appetite=12):
    scored=sorted(((r["likelihood"]*r["impact"],r["id"],r) for r in risks),reverse=True)
    return [(i,s,"escalate" if s>appetite else "accept" if r.get("owner") else "assign owner") for s,i,r in scored]
