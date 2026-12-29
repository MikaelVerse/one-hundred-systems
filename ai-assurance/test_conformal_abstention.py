import random, unittest
from conformal_abstention import threshold, predict_set, decide, simulate

class T(unittest.TestCase):
    def test_coverage(self):
        rng = random.Random(1)
        q = threshold(*simulate(3000, rng))
        x, y = simulate(6000, rng)
        cover = sum(t in predict_set(p, q) for p, t in zip(x, y)) / len(y)
        self.assertGreater(cover, 0.875)
    def test_abstains(self):
        self.assertIsNone(decide([0.5, 0.5], 0.6))
        self.assertEqual(decide([0.99, 0.01], 0.5), 0)
