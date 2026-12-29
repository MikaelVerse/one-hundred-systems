import unittest
import delivery_metrics as m

class T(unittest.TestCase):
    def test_behaviour(self):
        r=m.dora([{"failed":False,"lead_hours":2},{"failed":True,"lead_hours":6,"restore_hours":1}],2)
        self.assertEqual(r,{"per_day":1.0,"lead_hours":4,"failure_rate":0.5,"restore_hours":1})
