import unittest
import lru_cache as m

class T(unittest.TestCase):
    def test_behaviour(self):
        c=m.LRU(2); c.put("a",1); c.put("b",2); c.get("a"); c.put("c",3)
        self.assertEqual((c.get("b"),c.get("a"),c.hits),(None,1,2))
