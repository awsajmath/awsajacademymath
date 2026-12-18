"""Round 6 (Dec 18, night) rules of the Multiplication and Division strand, written into multdiv_rules.json.

Run AFTER multdiv_rules_build5.py (it wraps what build5 wrote). Each rule goes to the front of "rules" (first match
wins), and all their patterns go to the front of "not_yet" as a negative lookahead between (?#round6) and (?#end6), so
the problems they take are not not-yet. Rerun after changing a pattern here: it takes out its old lookahead and rules.
To rerun build5 (or an earlier build), run this with --strip first, then the earlier builds, then this again.

    python3 lessons/regen/strands/multdiv_rules_build6.py [--strip]
"""
import json, re, sys
sys.dont_write_bytecode = True
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import multdiv_params as MP  # noqa: E402  (MS_RX: the two-step stories the params reader knows)

RULES = [
 # ---- two-step word problems in the lesson's own frame (multdiv_multistep: form, ctx, fr and c from multdiv_params._multistep)
 {"type": "multdiv_multistep", "grades": "G2 G3 G4 G5", "note": "round 6: two-step word problems (× then ×, × then ÷, change, two products, price of 1, empty seats, who has more, enough, packs then cost)",
  "pattern": "^(?:" + "|".join("(?:" + rx.lstrip("^") + ")" for _, _, rx in MP.MS_RX) + r")[^|]*\|"},
 # ---- split a factor (multdiv_split): "Split each row into 10 and 1." (the 11s; "Find 11 × 12. Split 11 ..." stays not yet:
 # its own level, 11 × 12, is the only problem of the top tier for the 11s)
 {"type": "multdiv_split", "grades": "G3", "note": "round 6: split each row of 11 into 10 and 1",
  "pattern": r"^Split each row into 10 and 1\. \| (?:\[PIC\] )?\d+ × \d+ = \d+ × \d+ = \d+ × \d+ =$"},
 # ---- estimate first, then the exact product (multdiv_estimate, kind then)
 {"type": "multdiv_estimate", "grades": "G4 G5", "note": "round 6: estimate first, then the exact product (given, first, est)",
  "pattern": r"^(?:Find [\d,]+ × \d+\. Estimate first: [\d,]+ × \d+ = [\d,]+\. \|$|Estimate first: \d+ × \d+\. Then work out \d+ × \d+\. \|$|Find [\d,]+ × \d+\. Estimate first\. \| Estimate: [\d,]+ × \d+ =$)"},
 # ---- repeated addition and multiplication (multdiv_repadd)
 {"type": "multdiv_repadd", "grades": "G2 G3 G4", "note": "round 6: equal groups as repeated addition (find the total, add the 2s, write as a multiplication, both, read the rows, look at the groups)",
  "pattern": r"^(?:\| (?:Find the total\.|Add the \d+s\.) (?:\d+ \+ )+\d+ =|\| Write as a multiplication\. (?:\d+ \+ )+\d+ = × \d+|Write the addition and the multiplication\. \| (?:\d+ \+ )+\d+ = × \d+ ="
             r"|[A-Z][a-z]+ makes an array with \d+ counters\. Read the rows\. \| (?:\d+ \+ )+\d+ = \d+ × \d+ =|\| Look at the groups\. ?\[PIC\] (?:\d+ \+ )+\d+ = × \d+ =)$"},
 # ---- divide one place at a time (multdiv_placediv)
 {"type": "multdiv_placediv", "grades": "G4", "note": "round 6: divide one place at a time; the 0 digit in the hundreds or tens place",
  "pattern": r"^(?:(?:Find|Work out) [\d,]+ ÷ \d, one place at a time\. \| (?:\d (?:thousands|hundreds|tens|ones) ÷ \d = (?:thousands?|hundreds?|tens?|ones?) )+[\d,]+ ÷ \d ="
             r"|(?:Find|Work out) [\d,]+ ÷ \d\. (?:Write the digit in the hundreds place|What goes in the tens place\?)\.? \| In the (?:hundreds|tens) place I write [\d,]+ ÷ \d =)$"},
 # ---- column pictures with no numbers in the words ("Multiply. |" and the column drawn): the picture's text sets the rule
 {"type": "multdiv_tens", "grades": "G3", "note": "round 6: a tens number times a 1-digit number in a column picture (40 × 3, Use 4 × 3 = 12)",
  "pattern": r"^Multiply\.(?: Use \d × \d = \d+\.)? \|$", "pic": r"^H T O \d 0 \d ×$"},
 {"type": "multdiv_column", "grades": "G4", "note": "round 6: 4-digit × 1-digit in a column picture",
  "pattern": r"^Multiply\. \|$", "pic": r"^Th H T O \d \d \d \d \d ×$"},
 {"type": "addsub_cols", "grades": "G5", "note": "round 6: 5-digit column addition and subtraction (G5 Add and subtract integers)",
  "pattern": r"^(?:Add|Subtract)\. (?:Line up the columns|Exchange when (?:a column has 10 or more|the top digit is too small))\. \|$", "pic": r"^TTh Th H T O [\d ]+ [+−] [\d ]+ =$"},
]


def strip(s):
    if s.startswith("(?#round6)"):
        s = s[s.index("(?#begin6)") + len("(?#begin6)"):s.rindex("(?#end6)")]
    return s


def main():
    p = Path(__file__).with_name("multdiv_rules.json")
    d = json.loads(p.read_text())
    d["rules"] = [r for r in d["rules"] if "round 6" not in r.get("note", "")]
    old = strip(d["not_yet"])
    if "--strip" in sys.argv:
        d["not_yet"] = old
        p.write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n")
        print("round 6 taken out")
        return
    d["rules"] = RULES + d["rules"]
    d["not_yet"] = "(?#round6)^(?!(?:" + "|".join("(?:" + r["pattern"] + ")" for r in RULES if not r.get("pic")) + "))(?:(?#begin6)" + old + "(?#end6))"
    for r in RULES:
        re.compile(r["pattern"])
    re.compile(d["not_yet"])
    p.write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n")
    print("round 6 rules:", len(RULES))


if __name__ == "__main__":
    main()
