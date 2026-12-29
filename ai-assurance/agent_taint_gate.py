"""Deterministic information-flow gate for agent tool calls."""
from dataclasses import dataclass, field

@dataclass(frozen=True)
class Tool:
    name: str
    reads_untrusted: bool = False
    reads_private: bool = False
    sends_external: bool = False
    irreversible: bool = False

@dataclass
class Session:
    tools: dict
    tainted: bool = False
    holds_private: bool = False
    log: list = field(default_factory=list)

    def request(self, name, approved=False):
        tool = self.tools.get(name)
        if tool is None:
            return self._record(name, False, "unknown tool")
        if not approved:
            if self.tainted and tool.irreversible:
                return self._record(name, False, "irreversible action after untrusted input")
            if tool.sends_external and self.tainted and self.holds_private:
                return self._record(name, False, "exfiltration path: untrusted input plus private data")
        self.tainted |= tool.reads_untrusted
        self.holds_private |= tool.reads_private
        return self._record(name, True, "approved by human" if approved else "allowed")

    def _record(self, name, ok, reason):
        self.log.append((name, ok, reason))
        return ok, reason

TOOLS = {t.name: t for t in [
    Tool("read_email", reads_untrusted=True),
    Tool("read_crm", reads_private=True),
    Tool("send_email", sends_external=True),
    Tool("delete_record", irreversible=True),
]}

if __name__ == "__main__":
    s = Session(TOOLS)
    for call in ["read_email", "read_crm", "send_email", "delete_record"]:
        print(call, *s.request(call))
