"""Verify that firewall rules never let one zone reach another, directly or by pivoting."""
def reachable(rules,start):
    seen,todo={start},[start]
    while todo:
        z=todo.pop()
        for a,b in rules:
            if a==z and b not in seen: seen.add(b); todo.append(b)
    return seen
def violations(rules,forbidden):
    return [(a,b) for a,b in forbidden if b in reachable(rules,a)]
