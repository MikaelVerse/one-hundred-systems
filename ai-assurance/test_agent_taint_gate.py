import unittest
from agent_taint_gate import Session, TOOLS

class T(unittest.TestCase):
    def test_blocks_exfiltration(self):
        s = Session(TOOLS); s.request("read_email"); s.request("read_crm")
        self.assertFalse(s.request("send_email")[0])
    def test_clean_session_may_send(self):
        self.assertTrue(Session(TOOLS).request("send_email")[0])
    def test_unknown_denied_and_approval(self):
        s = Session(TOOLS); s.request("read_email")
        self.assertFalse(s.request("nope")[0])
        self.assertFalse(s.request("delete_record")[0])
        self.assertTrue(s.request("delete_record", approved=True)[0])
