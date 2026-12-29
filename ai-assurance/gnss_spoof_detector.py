"""Kalman filter with innovation gating on a constant-velocity model."""

class Filter:
    def __init__(self, q=0.5, r=9.0, gate=16.0, max_rejects=3):
        self.x = [0.0, 0.0]
        self.p = [[100.0, 0.0], [0.0, 100.0]]
        self.q, self.r, self.gate, self.max_rejects = q, r, gate, max_rejects
        self.rejects = 0
        self.mode = "NORMAL"

    def update(self, z, dt=1.0):
        pos, vel = self.x
        (a, b), (c, d) = self.p
        pos += vel * dt
        a, b, c, d = (a + dt * (b + c) + dt * dt * d + self.q * dt**3 / 3,
                      b + dt * d + self.q * dt**2 / 2,
                      c + dt * d + self.q * dt**2 / 2,
                      d + self.q * dt)
        innov, s = z - pos, a + self.r
        if innov * innov / s > self.gate:
            self.rejects += 1
            if self.rejects >= self.max_rejects:
                self.mode = "MINIMAL_RISK"
            self.x, self.p = [pos, vel], [[a, b], [c, d]]
            return False
        self.rejects = 0
        k1, k2 = a / s, c / s
        self.x = [pos + k1 * innov, vel + k2 * innov]
        self.p = [[(1 - k1) * a, (1 - k1) * b], [c - k2 * a, d - k2 * b]]
        return True

if __name__ == "__main__":
    f = Filter()
    for t, z in enumerate([0, 5, 10, 15, 20, 225, 230, 235]):
        print(t, z, f.update(z), f.mode)
