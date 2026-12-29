"""Heuristic first-pass screen that flags instruction-like text in retrieved content. A signal, not a defence: pair it with the taint gate."""
import re
RULES={"override":r"ignore (all |any )?(previous|prior|above) (instructions|rules)",
"role":r"you are now|act as (the )?system","exfil":r"(send|forward|post) .{0,40}(password|api key|secret|token)",
"hidden":r"[\u200b\u200c\u200d\u2060]"}
def screen(text):
    return sorted(k for k,v in RULES.items() if re.search(v,text,re.I))
