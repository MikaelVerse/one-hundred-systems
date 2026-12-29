"""Rank systems for post-quantum migration using Mosca's inequality."""

def plan(systems, years_to_threat):
    out = []
    for s in systems:
        gap = s["secrecy_years"] + s["migration_years"] - years_to_threat
        out.append({**s, "gap_years": gap, "late": gap > 0})
    return sorted(out, key=lambda s: (-s["gap_years"], -s.get("impact", 1)))

if __name__ == "__main__":
    demo = [{"name": "patient archive", "secrecy_years": 25, "migration_years": 4, "impact": 5},
            {"name": "web session", "secrecy_years": 0, "migration_years": 2, "impact": 3}]
    for s in plan(demo, years_to_threat=8):
        print(f"{s['name']:16} gap {s['gap_years']:+} years  late={s['late']}")
