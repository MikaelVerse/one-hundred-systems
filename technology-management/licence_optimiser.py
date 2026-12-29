"""Unused software seats and the money they cost."""
def reclaim(seats,today,idle=60):
    idle_seats=[s for s in seats if today-s["last_used"]>idle]
    return {"users":sorted(s["user"] for s in idle_seats),"monthly_saving":sum(s["cost"] for s in idle_seats)}
