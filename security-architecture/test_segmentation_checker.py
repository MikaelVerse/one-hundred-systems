import unittest
import segmentation_checker as m

class T(unittest.TestCase):
    def test_behaviour(self):
        rules=[("web","app"),("app","db"),("guest","web")]
        self.assertEqual(m.violations(rules,[("guest","db"),("db","guest")]),[("guest","db")])
