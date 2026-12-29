import unittest
import critical_path as m

class T(unittest.TestCase):
    def test_behaviour(self):
        end,slack=m.schedule({"a":(3,[]),"b":(5,["a"]),"c":(1,["a"]),"d":(2,["b","c"])})
        self.assertEqual((end,slack["b"],slack["c"]),(10,0,4))
