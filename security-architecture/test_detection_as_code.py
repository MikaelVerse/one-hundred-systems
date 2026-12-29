import unittest
from detection_as_code import detect

def ev(times, ok_at):
    return [(t, "u", "ip", False) for t in times] + [(ok_at, "u", "ip", True)]

class T(unittest.TestCase):
    def test_fires(self):
        self.assertEqual(len(detect(ev(range(5), 6))), 1)
    def test_quiet_below_threshold_or_outside_window(self):
        self.assertEqual(detect(ev(range(4), 6)), [])
        self.assertEqual(detect(ev(range(5), 1000)), [])
