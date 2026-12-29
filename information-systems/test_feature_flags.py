import unittest
import feature_flags as m

class T(unittest.TestCase):
    def test_behaviour(self):
        on=[u for u in range(1000) if m.enabled("new",u,20)]
        self.assertTrue(150<len(on)<250); self.assertTrue(all(m.enabled("new",u,50) for u in on))
        self.assertFalse(m.enabled("new",on[0],100,killed=True))
