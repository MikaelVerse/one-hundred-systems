import unittest
from attack_path_analyzer import paths, choke_points

G = {"i": ["a", "b"], "a": ["c"], "b": ["c"], "c": ["db", "a"]}
class T(unittest.TestCase):
    def test_paths(self):
        self.assertEqual(len(list(paths(G, "i", "db"))), 2)
    def test_choke(self):
        self.assertEqual(choke_points(G, "i", "db")[0], ("c", 1.0))
