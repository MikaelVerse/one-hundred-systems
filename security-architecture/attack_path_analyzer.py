"""Enumerate paths to a crown-jewel asset and rank choke points."""
from collections import Counter

def paths(graph, start, target, seen=()):
    if start == target:
        yield seen + (start,)
        return
    for nxt in graph.get(start, []):
        if nxt not in seen and nxt != start:
            yield from paths(graph, nxt, target, seen + (start,))

def choke_points(graph, start, target):
    found = list(paths(graph, start, target))
    count = Counter(n for p in found for n in p[1:-1])
    return [(n, c / len(found)) for n, c in count.most_common()]

if __name__ == "__main__":
    g = {"internet": ["vpn", "web"], "web": ["app"], "vpn": ["jump"],
         "app": ["jump", "db"], "jump": ["db"]}
    print(choke_points(g, "internet", "db"))
