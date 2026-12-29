import unittest
import vuln_prioritiser as m

class T(unittest.TestCase):
    def test_behaviour(self):
        self.assertEqual(m.queue([{"id":"crit","cvss":9.8},{"id":"kev","cvss":6.5,"exploited":True,"internet_facing":True}]),["kev","crit"])
