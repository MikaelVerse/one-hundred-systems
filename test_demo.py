import unittest
import demo

class T(unittest.TestCase):
    def test_attack_is_stopped_and_forgery_detected(self):
        r = demo.run(say=lambda line: None)
        text = b"\n".join(r["log"]).decode()
        self.assertIn("send_email: BLOCKED", text)
        self.assertIn("delete_record: BLOCKED", text)
        self.assertIn("read payroll/1: BLOCKED", text)
        self.assertTrue(r["honest"])
        self.assertFalse(r["forged"])
