import unittest
import segregation_of_duties as m

class T(unittest.TestCase):
    def test_behaviour(self):
        self.assertEqual(m.conflicts({"u":{"create_vendor","pay_vendor"},"v":{"pay_vendor"}},[("create_vendor","pay_vendor")]),[("u","create_vendor","pay_vendor")])
