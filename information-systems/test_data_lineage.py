import unittest
import data_lineage as m

class T(unittest.TestCase):
    def test_behaviour(self):
        e=[("crm","mart"),("mart","board_report"),("erp","ledger")]
        self.assertEqual(m.impacted(e,"crm"),["board_report","mart"])
