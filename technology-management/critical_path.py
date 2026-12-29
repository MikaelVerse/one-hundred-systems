"""Project duration, critical tasks and slack."""
from graphlib import TopologicalSorter
def schedule(tasks):
    order=list(TopologicalSorter({k:v[1] for k,v in tasks.items()}).static_order())
    early={}
    for t in order: early[t]=max((early[d] for d in tasks[t][1]),default=0)+tasks[t][0]
    end=max(early.values()); late={}
    for t in reversed(order):
        late[t]=min((late[s]-tasks[s][0] for s in tasks if t in tasks[s][1]),default=end)
    return end,{t:late[t]-early[t] for t in order}
