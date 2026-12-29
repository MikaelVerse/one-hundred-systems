"""Where a team has a single point of failure or no cover at all."""
def gaps(required,team,depth=2):
    out={}
    for skill,level in required.items():
        have=sum(p.get(skill,0)>=level for p in team.values())
        if have<depth: out[skill]="none" if not have else "single point of failure"
    return out
