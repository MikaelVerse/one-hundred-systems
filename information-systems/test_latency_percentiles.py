import unittest
import latency_percentiles as m

class T(unittest.TestCase):
    def test_behaviour(self):
        self.assertEqual(m.summary(range(1,101)),{50:50,95:95,99:99})
