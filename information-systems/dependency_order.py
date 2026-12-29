"""Order services for safe start-up and report dependency cycles."""
from graphlib import TopologicalSorter,CycleError
def order(deps):
    try: return list(TopologicalSorter(deps).static_order()),None
    except CycleError as e: return None,e.args[1]
