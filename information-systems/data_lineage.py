"""Trace which reports are affected when a source table is wrong."""
def impacted(edges,source):
    seen,todo=set(),[source]
    while todo:
        x=todo.pop()
        for a,b in edges:
            if a==x and b not in seen: seen.add(b); todo.append(b)
    return sorted(seen)
