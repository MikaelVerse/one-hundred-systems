import unittest
import licence_optimiser as m

class T(unittest.TestCase):
    def test_behaviour(self):
        self.assertEqual(m.reclaim([{"user":"a","last_used":0,"cost":30},{"user":"b","last_used":99,"cost":30}],100),{"users":["a"],"monthly_saving":30})
