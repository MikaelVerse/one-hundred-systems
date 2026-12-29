import unittest
from cyber_risk_quantification import simulate, summary

class T(unittest.TestCase):
    def test_control_reduces_loss(self):
        a = summary(simulate(0.5, 1e4, 1e6))
        b = summary(simulate(0.1, 1e4, 1e6))
        self.assertLess(b["mean"], a["mean"])
        self.assertLessEqual(a["p50"], a["p95"])
    def test_frequency(self):
        losses = simulate(0.3, 1, 1.0001, years=40000)
        self.assertAlmostEqual(summary(losses)["mean"], 0.3, delta=0.02)
