"""Round 5 (Dec 18, evening) rules of the Multiplication and Division strand, written into multdiv_rules.json.

Run AFTER multdiv_rules_build4.py (it wraps what build4 wrote). Each rule goes to the front of "rules" (first match
wins), and all their patterns go to the front of "not_yet" as a negative lookahead between (?#round5) and (?#end5), so
the problems they take are not not-yet. Rerun after changing a pattern here: it takes out its old lookahead and rules.
To rerun build4, run this with --strip first, then build4, then this again.

    python3 lessons/regen/strands/multdiv_rules_build5.py [--strip]
"""
import json, re, sys
sys.dont_write_bytecode = True
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import multdiv_rules_build4 as B4  # noqa: E402  (its frame patterns: LN_SENT, LN_EX ...)

LN_FRAME = (r"(?![\d,]+ = [×÷]$)(?=[^|]*[×÷])(?=[^|]*(?:[×÷+−=] [×÷+−=]|=$)|[×÷=])(?:" + B4.LN_NUM + r"|[×÷+−=])(?: (?:" + B4.LN_NUM + r"|[×÷+−=]))*$")

RULES = [
 # ---- PK and K: count the things in the picture (the lesson's own count, 6 to 10, sets the level)
 {"type": "count", "grades": "PK K", "note": "round 5: count the things in the picture (PK, K prerequisites)",
  "pattern": r"^\| Count the (?:shells|raisins|fingers)\. \[PIC\]$"},
 # ---- circle the number sentence, the operation or the equation (multdiv_whichop)
 {"type": "multdiv_whichop", "grades": "G2 G3 G4", "note": "round 5: circle the number sentence for groups or a share, what a × b means, × or ÷, the times-as-many equation",
  "pattern": r"^\| (?:Circle the number sentence for \d+ groups of \d+\.|Circle \d+ groups of \d+\.) (?:\d+ [+×−] \d+ ?){2,3}$|^\| Share \d+ into \d+ equal groups\. Circle the number sentence\. (?:\d+ [+×−÷] \d+ ?){3}$"
             r"|^\| Circle what \d+ × \d+ means\. \d+ groups of \d+ \d+ \+ \d+$|^\| \d+ [a-z]+\. \d+ [a-z]+ in each [a-z]+\. How many [a-z]+\? Circle × or ÷\. × ÷$"
             r"|^Which is greater\? Circle it\. \| a\) [\d,]+ × [01] b\) (?:[01] × [\d,]+|[\d,]+ × [01]) c\) They are equal\.$"
             r"|^\d+ is \d+ times as many as \d+\. Circle the equation\. \| a\) \d+ = \d+ \+ \d+ b\) \d+ = \d+ × \d+ c\) \d+ = \d+ × \d+ d\) \d+ = \d+ − \d+$"},
 # ---- remainder word problems (multdiv_remstory)
 {"type": "multdiv_remstory", "grades": "G4 G5", "note": "round 5: remainder stories (full groups and the left over, how many are needed, empty seats)",
  "pattern": r"^(?:Make triangles with \d+ sticks\. Each triangle uses \d+ sticks\. How many triangles\? How many sticks are left\? \| \d+ ÷ \d+ = r"
             r"|Pencils are packed in boxes of \d+\. There are [\d,]+ pencils\. How many full boxes\? How many pencils are left over\? \| [\d,]+ ÷ \d+ = Full boxes: Left over:"
             r"|A factory has [\d,]+ water bottles\. It packs them in packs of \d+\. How many full packs\? How many bottles are not packed\? \| full packs, bottles not packed"
             r"|Eggs go in boxes of \d+\. There are [\d,]+ eggs\. How many boxes can be filled\? \| [\d,]+ ÷ \d+ = r boxes can be filled\."
             r"|A baker has [\d,]+ cookies\. 1 box holds \d+ cookies\. How many boxes are needed for all the cookies\? \| boxes"
             r"|[\d,]+ visitors go on a ride\. \d+ people fit on the ride at a time\. How many rides so all go once\? \| rides"
             r"|[\d,]+ cupcakes go in boxes\. 1 box holds \d+\. How many boxes are needed for all the cupcakes\? Circle it\. \| a\) \d+ b\) \d+ r \d+ c\) \d+"
             r"|[\d,]+ people\. Each table seats \d+ people\. How many tables are needed\? How many empty seats are on the last table\? \| [\d,]+ ÷ \d+ = Tables: Empty seats:)$"},
 # ---- K: groups of 10 in a picture (multdiv_tenframes)
 {"type": "multdiv_tenframes", "grades": "K", "note": "round 5: count the groups of 10, then count in 10s",
  "pattern": r"^How many (?:muffins|apples|counters)\? \| (?:trays of 10 muffins|groups of 10 in all|I have full ten frames\. I have in total\.)$"},
 # ---- one × fact and one ÷ fact for an array (multdiv_twofacts, params.mix)
 {"type": "multdiv_twofacts", "grades": "G2", "note": "round 5: one × fact and one ÷ fact for an array",
  "pattern": r"^(?:An array has \d+ groups of \d+\. |Here is an array: \d+ rows of \d+\. )?Write (?:one|a) × fact and (?:one|a) ÷ fact\. \| (?:\[PIC\] )?× = ÷ =$"},
 # ---- times as many: the lesson's own ask (multdiv_timesas, params.form)
 {"type": "multdiv_timesas", "grades": "G4", "note": "round 5: times as many sentences and equations (fill in, one sentence, a division, the equation, a story)",
  "pattern": r"^(?:Fill in both numbers\. \| \d+ is times as many as \d+\. \d+ is times as many as \d+\.|\| (?:\[PIC\] )?\d+ is times as many as \d+\."
             r"|How many times as many\? \| \d+ ÷ \d+ = \d+ is times as many as \d+\.|\d+ is \d+ times as many as \d+\. Write the equation\. \| = ×"
             r"|Write a sentence and an equation\. \| \d+ is times as many as \d+\. \d+ = ×|[A-Z][a-z]+ has \d+ [a-z]+\. [A-Z][a-z]+ has \d+ times as many [a-z]+ as [A-Z][a-z]+\. \| \d+ = × \d+ is times as many as \d+\.)$"},
 # ---- combinations shown in a picture, the multiplication given (multdiv_combos)
 {"type": "multdiv_combos", "grades": "G3", "note": "round 5: count the combinations in the picture (| 2 × 5 =)",
  "pattern": r"^(?:Count the combinations\.|Find all the combinations of 1 shirt and 1 cap\.) \| \d+ × \d+ =(?: combinations)?$"},
 # ---- estimates (multdiv_estimate, params.kind)
 {"type": "multdiv_estimate", "grades": "G4 G5", "note": "round 5: estimates (circle the closest, not more than, round and work it out)",
  "pattern": r"^(?:Estimate [\d,]+ × \d\. Circle the closest\. \| a\) [\d,]+ b\) [\d,]+ c\) [\d,]+"
             r"|Which is the best estimate for [\d,]+ × \d+\? Circle\. \| a\) [\d,]+ b\) [\d,]+ c\) [\d,]+ d\) [\d,]+"
             r"|Which is the best estimate of \d{3} − \d{3}\? Circle it\. \| a\) [\d,]+ b\) [\d,]+ c\) [\d,]+ d\) [\d,]+"
             r"|\| Circle the one that is not more than \d+\. \d+ × \d+ = \d+ \d+ × \d+ = \d+"
             r"|\| Estimate \d{3} ÷ \d\d\. \d+ ÷ \d+ ="
             r"|Estimate \d{3} − \d{3}\.(?: Round to the nearest 100\.)? \| (?:\d{3} − \d{3} )?≈ − =)$"},
 # ---- counting place value types the M/D lessons use as prerequisites
 {"type": "pv_units", "grades": "G2", "note": "round 5: tens in a picture (| [PIC] 7 tens =)", "pattern": r"^\| \[PIC\] \d+ tens =$"},
]

# lesson problems a round 5 rule matches but whose numbers are too tied to make a practice page of 8 different problems
SKIP = []


def strip(s):
    if s.startswith("(?#skip5)"):
        s = s[s.index("(?#endskip5)|") + len("(?#endskip5)|"):]
    if s.startswith("(?#round5)"):
        s = s[s.index("(?#begin5)") + len("(?#begin5)"):s.rindex("(?#end5)")]
    return s


def main():
    p = Path(__file__).with_name("multdiv_rules.json")
    d = json.loads(p.read_text())
    d["rules"] = [r for r in d["rules"] if "round 5" not in r.get("note", "")]
    old = strip(d["not_yet"])
    if "--strip" in sys.argv:
        d["not_yet"] = old
        p.write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n")
        print("round 5 taken out")
        return
    d["rules"] = RULES + d["rules"]
    d["not_yet"] = "(?#round5)^(?!(?:" + "|".join("(?:" + r["pattern"] + ")" for r in RULES) + "))(?:(?#begin5)" + old + "(?#end5))"
    if SKIP:
        d["not_yet"] = "(?#skip5)^(?:" + "|".join(re.escape(t) for t in SKIP) + ")$(?#endskip5)|" + d["not_yet"]
    for r in RULES:
        re.compile(r["pattern"])
    re.compile(d["not_yet"])
    p.write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n")
    print("round 5 rules:", len(RULES))


if __name__ == "__main__":
    main()
