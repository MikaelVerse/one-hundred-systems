import random, unittest
from drift_sentinel import psi, ks, report

class T(unittest.TestCase):
    def test_identical(self):
        x = list(range(100))
        self.assertAlmostEqual(psi(x, x), 0.0)
        self.assertEqual(ks(x, x), 0.0)
    def test_shift_detected(self):
        r = random.Random(5)
        ref = [r.gauss(0, 1) for _ in range(1500)]
        self.assertTrue(report(ref, [r.gauss(1, 1) for _ in range(1500)])["drift"])
