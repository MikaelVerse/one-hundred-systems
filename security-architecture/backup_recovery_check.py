"""Test whether backups actually meet recovery point and recovery time objectives."""
def check(system,now):
    problems=[]
    good=[b for b in system["backups"] if b["restore_tested"]]
    if not good: return ["no restore-tested backup"]
    latest=max(good,key=lambda b:b["at"])
    if now-latest["at"]>system["rpo_hours"]: problems.append("RPO missed")
    if latest["restore_hours"]>system["rto_hours"]: problems.append("RTO missed")
    if not any(b["immutable"] for b in good): problems.append("no immutable copy")
    return problems
