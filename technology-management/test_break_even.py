import unittest
import break_even as m

class T(unittest.TestCase):
    def test_behaviour(self):
        self.assertEqual(m.units(1000,25,5),50); self.assertEqual(m.payback_months(1000,300),4)
        with self.assertRaises(ValueError): m.units(1,5,5)
