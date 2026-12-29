import unittest
import file_integrity_monitor as m

class T(unittest.TestCase):
    def test_behaviour(self):
        import tempfile,pathlib
        with tempfile.TemporaryDirectory() as d:
            p=pathlib.Path(d); (p/"a").write_text("1"); (p/"b").write_text("1"); one=m.snapshot(d)
            (p/"a").write_text("2"); (p/"b").unlink(); (p/"c").write_text("3")
            self.assertEqual(m.diff(one,m.snapshot(d)),{"added":["c"],"removed":["b"],"changed":["a"]})
