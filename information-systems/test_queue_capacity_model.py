import unittest
import queue_capacity_model as m

class T(unittest.TestCase):
    def test_behaviour(self):
        self.assertAlmostEqual(m.wait_probability(0.5,1),0.5)
        self.assertAlmostEqual(m.wait_probability(1,2),1/3)
        self.assertEqual(m.staff_needed(1,0.34),2)
