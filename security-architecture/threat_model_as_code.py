"""Generate STRIDE threats from a data-flow description."""

STRIDE = {"external": "SR", "process": "STRIDE", "store": "TRID", "flow": "TID"}
NAMES = {"S": "Spoofing", "T": "Tampering", "R": "Repudiation",
         "I": "Information disclosure", "D": "Denial of service", "E": "Elevation of privilege"}

def threats(model):
    zone = {e["name"]: e["zone"] for e in model["elements"]}
    items = [(e["name"], e["type"], False) for e in model["elements"]]
    items += [(f"{a} -> {b}", "flow", zone[a] != zone[b]) for a, b in model["flows"]]
    out = [{"target": n, "threat": NAMES[c], "crosses_boundary": x}
           for n, kind, x in items for c in STRIDE[kind]]
    return sorted(out, key=lambda t: not t["crosses_boundary"])

DEMO = {"elements": [{"name": "browser", "type": "external", "zone": "internet"},
                     {"name": "api", "type": "process", "zone": "app"},
                     {"name": "db", "type": "store", "zone": "app"}],
        "flows": [["browser", "api"], ["api", "db"]]}

if __name__ == "__main__":
    for t in threats(DEMO)[:6]:
        print(t)
