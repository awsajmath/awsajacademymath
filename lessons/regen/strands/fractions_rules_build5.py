"""Round 5 (18 Dec) and round 6 (r3: word problems) rules of the Fractions strand: Tiny checks, circle the shape, shade it, circle all, lettered picks,
rows and columns, scaling (lessons/regen/strands/fractions.js, section ROUND 5), written into fractions_rules.json.

As multdiv_rules_build4.py: each rule goes to the front of "rules" (first match wins) with a lookahead on the old
"not_yet", so it takes only lesson problems no older rule takes (and once more, plain, at the end: for problems the old
"not_yet" does not list and no older rule matches); all their patterns go to the front of "not_yet" as a
negative lookahead between (?#round5) and (?#end5). Rerun after changing a pattern here or in fractions_params.py.

    python3 lessons/regen/strands/fractions_rules_build5.py
"""
import json, re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import fractions_params as fp  # noqa: E402

RULES = [
    {"type": "fractions_claim", "grades": "G1 G2 G3 G4 G5", "note": "round 5: one claim said by Tiny or a name (True or False, Yes or No, Agree)",
     "pattern": fp.CLAIM_PATTERN},
] + fp.ROUND5_RULES + fp.ROUND6_RULES + fp.ROUND8_RULES + fp.ROUND9_RULES + fp.ROUND10_RULES

# lesson problems a round 5 rule matches but the type cannot make at the lesson's own level: left not yet
SKIP = fp.ROUND5_SKIP


def main():
    p = HERE / "fractions_rules.json"
    d = json.loads(p.read_text())
    d["rules"] = [r for r in d["rules"] if not any(k in r.get("note", "") for k in ("round 5", "round 6", "round 8", "round 9", "round 10"))]
    old = d["not_yet"]
    if old.startswith("(?#skip5)"):
        old = old[old.index("(?#endskip5)|") + len("(?#endskip5)|"):]
    if old.startswith("(?#round5)"):
        old = old[old.index("(?#end5)") + len("(?#end5)"):]
    new = [dict(r, pattern="(?=[\\s\\S]*?(?:" + old + "))" + r["pattern"]) for r in RULES]
    # and once more at the end, plain: lesson problems the old "not_yet" does not list but no older rule takes either
    end = [dict(r, note=r["note"] + " (after the older rules)") for r in RULES]
    d["rules"] = new + d["rules"] + end
    d["not_yet"] = "(?#round5)^(?!(?:" + "|".join("(?:" + r["pattern"] + ")" for r in RULES if not r.get("pic")) + "))(?#end5)" + old
    if SKIP:
        d["not_yet"] = "(?#skip5)^(?:" + "|".join(re.escape(t) for t in SKIP) + ")$(?#endskip5)|" + d["not_yet"]
    for r in RULES:
        re.compile(r["pattern"])
    re.compile(d["not_yet"])
    p.write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n")
    print("round 5 rules:", len(RULES))


if __name__ == "__main__":
    main()
