"""The four DORA delivery measures from a deployment log."""
from statistics import median
def dora(deploys,days):
    failed=[d for d in deploys if d["failed"]]
    return {"per_day":len(deploys)/days,"lead_hours":median(d["lead_hours"] for d in deploys),
            "failure_rate":len(failed)/len(deploys),
            "restore_hours":median(d["restore_hours"] for d in failed) if failed else 0}
