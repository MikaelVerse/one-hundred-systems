"""Which framework requirements are still uncovered, and which control covers the most."""
def gaps(required,controls):
    covered={r for v in controls.values() for r in v}
    return sorted(set(required)-covered)
def leverage(controls): return sorted(controls,key=lambda c:(-len(controls[c]),c))
