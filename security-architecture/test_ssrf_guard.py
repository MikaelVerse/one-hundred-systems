import unittest
import ssrf_guard as m

class T(unittest.TestCase):
    def test_behaviour(self):
        pub=lambda h:["93.184.216.34"]; priv=lambda h:["93.184.216.34","169.254.169.254"]
        self.assertTrue(m.allowed("https://example.com",pub))
        self.assertFalse(m.allowed("https://rebind.test",priv))
        self.assertFalse(m.allowed("file:///etc/passwd",pub))
