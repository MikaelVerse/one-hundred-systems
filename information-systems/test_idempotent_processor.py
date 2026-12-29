import unittest
import idempotent_processor as m

class T(unittest.TestCase):
    def test_behaviour(self):
        q=m.Processor(); self.assertEqual((q.apply("k",5),q.apply("k",5),q.balance),(5,5,5))
        with self.assertRaises(ValueError): q.apply("k",6)
