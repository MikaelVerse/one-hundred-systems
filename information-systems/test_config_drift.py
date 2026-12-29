import unittest
import config_drift as m

class T(unittest.TestCase):
    def test_behaviour(self):
        self.assertEqual(m.drift({"ssh":{"root":"no"}},{"ssh":{"root":"yes"},"x":1}),{"ssh.root":("no","yes"),"x":(None,1)})
