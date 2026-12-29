import unittest
import human_approval_queue as m

class T(unittest.TestCase):
    def test_behaviour(self):
        q=m.Queue(); q.request(1,"agent")
        with self.assertRaises(PermissionError): q.approve(1,"agent")
        q.approve(1,"a"); q.approve(1,"a"); self.assertFalse(q.released(1))
        q.approve(1,"b"); self.assertTrue(q.released(1))
