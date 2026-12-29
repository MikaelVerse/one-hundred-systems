import unittest
import secret_scanner as m

class T(unittest.TestCase):
    def test_behaviour(self):
        sample="key = AKIA" + "A"*16 + "\nname = hello_world\nt = " + "aB3dE6gH9jK2mN5pQ8sT1vW4yZ7cF0"
        self.assertEqual(m.scan(sample),[(1,"known pattern"),(3,"high entropy")])
