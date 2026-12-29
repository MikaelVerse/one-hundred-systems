"""Reject agent tool calls whose arguments do not match a declared schema, including extra arguments."""
def validate(call,schema):
    spec=schema.get(call.get("tool"))
    if spec is None: return ["unknown tool"]
    args=call.get("args",{})
    errors=[f"unexpected {k}" for k in args if k not in spec]
    for k,(typ,check) in spec.items():
        if k not in args: errors.append(f"missing {k}")
        elif type(args[k]) is not typ: errors.append(f"bad type {k}")
        elif not check(args[k]): errors.append(f"rejected {k}")
    return errors
