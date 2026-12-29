"""Route a production change to the right level of approval."""
def route(c):
    s=3*c.get("customer_facing",0)+3*(not c.get("rollback",0))+2*(not c.get("tested",0))+c.get("services",1)
    return "board" if s>=8 else "peer" if s>=4 else "standard"
