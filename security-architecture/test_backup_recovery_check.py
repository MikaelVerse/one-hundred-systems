import unittest
import backup_recovery_check as m

class T(unittest.TestCase):
    def test_behaviour(self):
        s={"rpo_hours":24,"rto_hours":4,"backups":[{"at":0,"restore_tested":True,"restore_hours":6,"immutable":False}]}
        self.assertEqual(m.check(s,48),["RPO missed","RTO missed","no immutable copy"])
