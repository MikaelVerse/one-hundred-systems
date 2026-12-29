import unittest
import okr_tracker as m

class T(unittest.TestCase):
    def test_behaviour(self):
        self.assertEqual(m.progress((100,50,75)),0.5); self.assertEqual(m.objective([(0,10,10),(0,10,0)]),0.5)
