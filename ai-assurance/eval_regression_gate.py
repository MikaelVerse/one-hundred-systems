"""Stop a model upgrade that passes on average but breaks cases that used to work."""
def gate(before,after,max_broken=0):
    broken=sorted(k for k,v in before.items() if v and not after.get(k,False))
    fixed=sorted(k for k,v in after.items() if v and not before.get(k,False))
    return {"ship":len(broken)<=max_broken,"broken":broken,"fixed":fixed}
