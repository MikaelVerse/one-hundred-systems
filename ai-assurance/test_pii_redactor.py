import unittest
import pii_redactor as m

class T(unittest.TestCase):
    def test_behaviour(self):
        self.assertEqual(m.redact("a.b@x.io 123-45-6789"),"[EMAIL] [SSN]")
        self.assertEqual(m.redact("card 4111 1111 1111 1111"),"card [CARD]")
        self.assertEqual(m.redact("order 1234567890123"),"order 1234567890123")
