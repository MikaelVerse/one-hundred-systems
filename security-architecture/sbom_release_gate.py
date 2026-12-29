"""Fail a build when an SBOM component falls below the fixed version in an advisory list."""
import json, re, sys

def key(version):
    nums = [int(x) for x in re.findall(r"\d+", version.split("+")[0].split("-")[0])]
    while nums and nums[-1] == 0:
        nums.pop()
    return nums, "-" not in version

def gate(sbom, advisories):
    bad = []
    for c in sbom.get("components", []):
        for a in advisories:
            if a["name"] == c["name"] and key(c["version"]) < key(a["fixed_in"]):
                bad.append({"name": c["name"], "version": c["version"], "id": a["id"],
                            "fixed_in": a["fixed_in"]})
    return bad

if __name__ == "__main__":
    result = gate(json.load(open(sys.argv[1])), json.load(open(sys.argv[2])))
    print(json.dumps(result, indent=2))
    sys.exit(1 if result else 0)
