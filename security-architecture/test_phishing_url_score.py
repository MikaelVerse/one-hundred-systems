import unittest
import phishing_url_score as m

class T(unittest.TestCase):
    def test_behaviour(self):
        self.assertEqual(m.reasons("https://paypal.com/x"),[])
        self.assertIn("brand paypal on foreign domain",m.reasons("http://paypal.com.evil.io"))
        self.assertIn("userinfo trick",m.reasons("http://google.com@1.2.3.4"))
