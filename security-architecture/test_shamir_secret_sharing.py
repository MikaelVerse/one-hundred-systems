import itertools, unittest
from shamir_secret_sharing import split, combine

class T(unittest.TestCase):
    def test_threshold(self):
        s = split(123456789, 3, 5)
        for group in itertools.combinations(s, 3):
            self.assertEqual(combine(list(group)), 123456789)
        self.assertNotEqual(combine(s[:2]), 123456789)
