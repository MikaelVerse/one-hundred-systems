import unittest
from sbom_release_gate import gate

ADV = [{"name": "libx", "fixed_in": "2.4.0", "id": "DEMO-1"}]
def sbom(v):
    return {"components": [{"name": "libx", "version": v}]}

class T(unittest.TestCase):
    def test_versions(self):
        for v in ("2.3.9", "1.0", "2.4.0-rc1"):
            self.assertTrue(gate(sbom(v), ADV), v)
        for v in ("2.4", "2.4.0", "2.10.1"):
            self.assertFalse(gate(sbom(v), ADV), v)
