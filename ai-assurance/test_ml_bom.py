import tempfile, unittest
from pathlib import Path
from ml_bom import build, verify

class T(unittest.TestCase):
    def test_tamper(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d, "w.bin"); p.write_bytes(b"1")
            m = build(d)
            p.write_bytes(b"2"); Path(d, "new").write_bytes(b"x")
            r = verify(d, m)
            self.assertEqual((r["changed"], r["added"], r["missing"]), (["w.bin"], ["new"], []))
