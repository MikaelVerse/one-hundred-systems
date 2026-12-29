import unittest
from mosca_migration_planner import plan

class T(unittest.TestCase):
    def test_order_and_flag(self):
        r = plan([{"name": "b", "secrecy_years": 1, "migration_years": 1},
                  {"name": "a", "secrecy_years": 20, "migration_years": 3}], 10)
        self.assertEqual([s["name"] for s in r], ["a", "b"])
        self.assertEqual([s["late"] for s in r], [True, False])
