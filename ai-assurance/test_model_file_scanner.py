import pickle, unittest
from collections import OrderedDict
from model_file_scanner import scan

class Evil:
    def __reduce__(self):
        return (print, ("owned",))

class T(unittest.TestCase):
    def test_flags_code_execution(self):
        for proto in (0, 2, 4, 5):
            self.assertTrue(scan(pickle.dumps(Evil(), protocol=proto)), proto)
    def test_reused_strings_cannot_disguise_an_import(self):
        # "os" and "system" are memoized, decoys are pushed and popped, then both are recalled
        data = (b"\x80\x04\x8c\x02os\x94\x8c\x06system\x94"
                b"\x8c\x05torch0\x8c\x01x000h\x00h\x01\x93.")
        self.assertEqual(scan(data), ["os.system"])
    def test_plain_data_passes(self):
        self.assertEqual(scan(pickle.dumps({"w": [1.0, 2.0]})), [])
        self.assertEqual(scan(pickle.dumps(OrderedDict(a=1))), [])
