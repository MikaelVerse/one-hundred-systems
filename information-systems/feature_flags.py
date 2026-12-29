"""Stable percentage rollouts with an instant off switch."""
import hashlib
def enabled(flag,user,percent,killed=False):
    if killed: return False
    return int(hashlib.sha256(f"{flag}:{user}".encode()).hexdigest()[:8],16)%100<percent
