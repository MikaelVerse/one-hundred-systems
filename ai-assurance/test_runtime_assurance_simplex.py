import random, unittest
from runtime_assurance_simplex import run, ACC, BRAKE

class T(unittest.TestCase):
    def test_reckless_controller_never_hits(self):
        self.assertLess(max(p for p, _, _ in run(lambda p, v: 1e9)), 100.0)
    def test_random_controllers(self):
        for seed in range(50):
            r = random.Random(seed)
            t = run(lambda p, v: r.uniform(-BRAKE, ACC * 3))
            self.assertLess(max(p for p, _, _ in t), 100.0)
