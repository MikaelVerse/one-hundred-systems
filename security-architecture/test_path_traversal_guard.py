import unittest
import path_traversal_guard as m

class T(unittest.TestCase):
    def test_behaviour(self):
        self.assertTrue(m.safe_join("/srv/data","a/b.txt").endswith("b.txt"))
        for bad in ["../etc/passwd","/etc/passwd","a/../../x"]:
            with self.assertRaises(ValueError): m.safe_join("/srv/data",bad)
