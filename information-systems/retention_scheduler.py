"""Decide what to keep, delete or hold for litigation."""
def decide(record,today,schedule):
    if record.get("legal_hold"): return "hold"
    if record["class"] not in schedule: return "classify"
    return "delete" if today-record["created"]>schedule[record["class"]] else "keep"
