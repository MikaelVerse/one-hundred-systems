import unittest
from permission_aware_retrieval import Index

class T(unittest.TestCase):
    def test_access_enforced(self):
        ix = Index()
        ix.add("open", "network guide", {"all"})
        ix.add("secret", "network secret keys", {"sec"})
        self.assertEqual(ix.search("network", {"all"}), ["open"])
        self.assertIn("secret", ix.search("secret", {"sec"}))
        self.assertEqual(ix.search("secret", {"all"}), [])
        self.assertEqual(ix.search("network", set()), [])
