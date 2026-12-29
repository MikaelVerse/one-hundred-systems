import unittest
import decision_tree_ev as m

class T(unittest.TestCase):
    def test_behaviour(self):
        t={"choose":{"build":{"chance":[(0.5,{"payoff":100}),(0.5,{"payoff":-40})]},"buy":{"payoff":20}}}
        self.assertEqual(m.value(t),30)
