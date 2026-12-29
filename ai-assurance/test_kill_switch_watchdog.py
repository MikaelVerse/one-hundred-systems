import unittest
import kill_switch_watchdog as m

class T(unittest.TestCase):
    def test_behaviour(self):
        w=m.Watchdog(5); w.beat(3); self.assertTrue(w.check(8))
        self.assertFalse(w.check(9)); w.beat(10); self.assertFalse(w.check(10))
        w.reset(11,"micke"); self.assertTrue(w.check(12))
