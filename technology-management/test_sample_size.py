import unittest
import sample_size as m

class T(unittest.TestCase):
    def test_behaviour(self):
        self.assertEqual(m.per_group(0.10,0.02),3841)
