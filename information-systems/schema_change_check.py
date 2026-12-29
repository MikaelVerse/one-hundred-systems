"""Classify a schema change as safe or breaking for existing consumers."""
def breaking(old,new):
    out=[f"removed {f}" for f in old if f not in new]
    out+=[f"type changed {f}" for f in old if f in new and new[f]["type"]!=old[f]["type"]]
    out+=[f"new required {f}" for f in new if f not in old and new[f].get("required")]
    return out
