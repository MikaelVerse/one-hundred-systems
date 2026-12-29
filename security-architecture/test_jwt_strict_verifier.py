import unittest
import jwt_strict_verifier as m

class T(unittest.TestCase):
    def test_behaviour(self):
        k=b"k"*32; t=m.sign({"sub":"a","exp":100},k)
        self.assertEqual(m.verify(t,k,50)["sub"],"a")
        none=m.enc(b'{"alg":"none"}')+"."+t.split(".")[1]+"."
        for tok,now in [(t,100),(none,50),(t[:-4]+"AAAA",50)]:
            with self.assertRaises(ValueError): m.verify(tok,k,now)
