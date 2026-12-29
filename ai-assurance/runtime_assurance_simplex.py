"""Simplex architecture for a vehicle approaching a wall."""
import random

DT, BRAKE, ACC = 0.1, 4.0, 2.0

def step(pos, vel, a):
    nv = max(0.0, vel + a * DT)
    return pos + (vel + nv) / 2 * DT, nv

def stop_distance(vel):
    return vel * vel / (2 * BRAKE) + vel * DT

def monitor(pos, vel, proposed, wall):
    """Accept the proposal only if braking afterwards still stops short of the wall."""
    p, v = step(pos, vel, proposed)
    if p + stop_distance(v) < wall:
        return proposed, "complex"
    return -BRAKE, "fallback"

def run(controller, wall=100.0, steps=1000):
    pos = vel = 0.0
    trace = []
    for _ in range(steps):
        a = max(-BRAKE, min(ACC, controller(pos, vel)))
        a, who = monitor(pos, vel, a, wall)
        pos, vel = step(pos, vel, a)
        trace.append((pos, vel, who))
    return trace

if __name__ == "__main__":
    t = run(lambda p, v: ACC)
    print(f"final position {t[-1][0]:.2f} m of 100, fallback steps {sum(w == 'fallback' for *_, w in t)}")
