import unittest
import event_sourced_ledger as m

class T(unittest.TestCase):
    def test_behaviour(self):
        l=m.Ledger(); l.move("bank","a",10); l.move("a","b",4)
        self.assertEqual((l.balance("a"),l.balance("b"),l.balance("a",1)),(6,4,10))
        with self.assertRaises(ValueError): l.move("b","a",100)
