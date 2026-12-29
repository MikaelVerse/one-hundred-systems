import unittest
import model_card_gate as m

class T(unittest.TestCase):
    def test_behaviour(self):
        card={k:"x" for k in m.REQUIRED}; card["evaluation"]={"accuracy":0.95}
        self.assertEqual(m.gate(card),[])
        card["evaluation"]={"accuracy":0.5}; del card["owner"]
        self.assertEqual(m.gate(card),["missing owner","accuracy below threshold"])
