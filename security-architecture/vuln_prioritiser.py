"""Order patching by real exposure: known exploitation, internet reach and asset value before raw score."""
def priority(v):
    s=v["cvss"]/10*(1+v.get("asset_value",1))
    if v.get("exploited"): s*=3
    if v.get("internet_facing"): s*=2
    return round(s,2)
def queue(vulns): return [v["id"] for v in sorted(vulns,key=priority,reverse=True)]
