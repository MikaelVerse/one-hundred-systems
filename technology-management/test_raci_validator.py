import unittest
import raci_validator as m

class T(unittest.TestCase):
    def test_behaviour(self):
        self.assertEqual(m.problems({"x":{"a":"A","b":"R"},"y":{"a":"A","b":"A"}}),[("y","needs exactly one A"),("y","no R")])
