import unittest
import search_index as m

class T(unittest.TestCase):
    def test_behaviour(self):
        docs={"a":"zero trust network","b":"zero zero budget","c":"cooking"}
        self.assertEqual(m.search(docs,"zero trust"),["a","b"])
