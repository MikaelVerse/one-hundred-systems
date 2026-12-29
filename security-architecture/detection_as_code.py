"""Alert when repeated failures for one account and source are followed by success."""
from collections import defaultdict, deque

def detect(events, threshold=5, window=300):
    """events: (epoch_seconds, user, source_ip, succeeded) in time order."""
    fails = defaultdict(deque)
    alerts = []
    for ts, user, ip, ok in events:
        q = fails[(user, ip)]
        while q and ts - q[0] > window:
            q.popleft()
        if ok:
            if len(q) >= threshold:
                alerts.append({"time": ts, "user": user, "ip": ip, "failures": len(q),
                               "technique": "T1110 Brute Force"})
            q.clear()
        else:
            q.append(ts)
    return alerts

if __name__ == "__main__":
    ev = [(i, "admin", "203.0.113.9", False) for i in range(6)] + [(7, "admin", "203.0.113.9", True)]
    print(detect(ev))
