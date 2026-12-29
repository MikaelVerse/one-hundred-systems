import unittest
import retrieval_metrics as m

class T(unittest.TestCase):
    def test_behaviour(self):
        self.assertEqual(m.recall_at_k(["a","b","c"],["b","z"],2),0.5)
        self.assertEqual(m.mrr(["a","b"],["b"]),0.5)
        self.assertAlmostEqual(m.ndcg(["r","x"],["r"],2),1.0)
