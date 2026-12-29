import unittest
from temporal_runtime_monitor import Never, Response, check

class T(unittest.TestCase):
    def test_response_deadline(self):
        ok = [{"p"}, set(), {"q"}, set(), set(), set()]
        self.assertIsNone(check(ok, {"r": Response("p", "q", 2)}))
        late = [{"p"}, set(), set(), {"q"}]
        self.assertEqual(check(late, {"r": Response("p", "q", 2)}), (2, "r"))
    def test_never(self):
        self.assertEqual(check([set(), {"x"}], {"n": Never("x")}), (1, "n"))
