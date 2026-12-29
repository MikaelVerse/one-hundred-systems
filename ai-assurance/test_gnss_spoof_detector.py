import unittest
from gnss_spoof_detector import Filter

class T(unittest.TestCase):
    def test_jump_rejected_then_safe_state(self):
        f = Filter()
        for t in range(20):
            self.assertTrue(f.update(5.0 * t))
        self.assertFalse(f.update(300.0))
        self.assertEqual(f.mode, "NORMAL")
        f.update(305.0); f.update(310.0)
        self.assertEqual(f.mode, "MINIMAL_RISK")
