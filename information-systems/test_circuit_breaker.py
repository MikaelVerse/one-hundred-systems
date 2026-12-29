import unittest
import circuit_breaker as m

class T(unittest.TestCase):
    def test_behaviour(self):
        c=m.Circuit(2,10)
        for t in (0,1):
            with self.assertRaises(ZeroDivisionError): c.call(lambda:1/0,t)
        with self.assertRaises(RuntimeError): c.call(lambda:1,5)
        self.assertEqual(c.call(lambda:1,12),1)
