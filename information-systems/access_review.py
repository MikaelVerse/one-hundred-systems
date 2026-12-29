"""Find accounts that should be removed or re-certified."""
def review(accounts,active_staff,today,stale_days=90):
    out={}
    for a in accounts:
        why=[]
        if a["owner"] not in active_staff: why.append("orphaned")
        if today-a["last_used"]>stale_days: why.append("dormant")
        if a.get("admin") and not a.get("mfa"): why.append("admin without MFA")
        if why: out[a["id"]]=why
    return out
