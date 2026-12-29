import unittest
import process_mining as m

class T(unittest.TestCase):
    def test_behaviour(self):
        t=[["open","approve","pay"],["open","approve","open","approve","pay"]]
        self.assertEqual(m.follows(t)[("open","approve")],3); self.assertEqual(m.rework_rate(t),0.5)
