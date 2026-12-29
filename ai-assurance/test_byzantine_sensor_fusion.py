import random, unittest
from byzantine_sensor_fusion import fuse

class T(unittest.TestCase):
    def test_bounded_by_honest_values(self):
        r = random.Random(0)
        for _ in range(500):
            good = [r.uniform(19, 21) for _ in range(3)]
            bad = [r.uniform(-1e9, 1e9) for _ in range(2)]
            self.assertTrue(min(good) <= fuse(good + bad, 2) <= max(good))
    def test_rejects_too_few(self):
        with self.assertRaises(ValueError):
            fuse([1, 2], 1)
