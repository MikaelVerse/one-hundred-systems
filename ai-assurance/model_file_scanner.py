"""Static scan of pickle-based model files. Never unpickles."""
import pickletools, sys, zipfile

SAFE = ("collections", "torch", "numpy", "_codecs")

def imports(data):
    """Return imported names, resolving strings that are reused through the memo."""
    stack, memo, found, count = [], {}, [], 0
    for op, arg, _ in pickletools.genops(data):
        name = op.name
        if name in ("GLOBAL", "INST"):
            found.append(tuple(arg.split(" ", 1)))
            stack.append(None)
        elif name == "STACK_GLOBAL":
            pair = stack[-2:]
            ok = len(pair) == 2 and None not in pair
            found.append(tuple(pair) if ok else ("?", "?"))
            stack.append(None)
        elif name == "MEMOIZE":
            memo[count] = stack[-1] if stack else None
            count += 1
        elif name in ("PUT", "BINPUT", "LONG_BINPUT"):
            memo[arg] = stack[-1] if stack else None
        elif name in ("GET", "BINGET", "LONG_BINGET"):
            stack.append(memo.get(arg))
        elif "UNICODE" in name or "STRING" in name:
            stack.append(arg)
        elif name not in ("PROTO", "FRAME"):
            stack.append(None)
    return found

def scan(data):
    bad = []
    for item in imports(data):
        module = item[0].split(".")[0]
        if module not in SAFE:
            bad.append(".".join(item))
    return bad

def scan_file(path):
    if zipfile.is_zipfile(path):
        with zipfile.ZipFile(path) as z:
            return [f for n in z.namelist() if n.endswith(".pkl") for f in scan(z.read(n))]
    with open(path, "rb") as fh:
        return scan(fh.read())

if __name__ == "__main__":
    bad = scan_file(sys.argv[1])
    print("SUSPICIOUS: " + ", ".join(bad) if bad else "no unexpected imports found")
    sys.exit(1 if bad else 0)
