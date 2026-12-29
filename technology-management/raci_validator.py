"""Every task needs exactly one accountable owner and someone doing the work."""
def problems(matrix):
    out=[]
    for task,roles in matrix.items():
        v="".join(roles.values())
        if v.count("A")!=1: out.append((task,"needs exactly one A"))
        if "R" not in v: out.append((task,"no R"))
    return out
