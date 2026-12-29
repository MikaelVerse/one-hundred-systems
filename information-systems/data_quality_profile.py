"""Completeness, uniqueness and range checks on tabular records."""
def profile(rows,rules):
    out={}
    for col,r in rules.items():
        vals=[x.get(col) for x in rows]; present=[v for v in vals if v not in (None,"")]
        issues=[]
        if len(present)/len(vals)<r.get("min_complete",1): issues.append("incomplete")
        if r.get("unique") and len(set(present))!=len(present): issues.append("duplicates")
        if "range" in r and any(not r["range"][0]<=v<=r["range"][1] for v in present): issues.append("out of range")
        out[col]=issues
    return out
