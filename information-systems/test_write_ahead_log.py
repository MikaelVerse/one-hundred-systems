import unittest
import write_ahead_log as m

class T(unittest.TestCase):
    def test_behaviour(self):
        import tempfile,os
        with tempfile.TemporaryDirectory() as d:
            path=os.path.join(d,"w"); s=m.Store(path); s.put("a",1)
            with open(path,"ab") as f: f.write(b"123 [torn")
            s2=m.Store(path); self.assertEqual(s2.data,{"a":1})
            s2.put("b",2); self.assertEqual(m.Store(path).data,{"a":1,"b":2})
