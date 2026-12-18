"""Round 3 (Dec 18) rules of the Multiplication and Division strand, written into multdiv_rules.json.

Each rule goes to the front of "rules" (first match wins, so before multdiv_three, multdiv_fact ...), and all their
patterns go to the front of "not_yet" as a negative lookahead between (?#round3) and (?#end3), so the problems they take
are not not-yet. Rerun after changing a pattern here: it replaces the old lookahead and adds only new rules (a changed
pattern: delete the old rule from multdiv_rules.json first).

    python3 lessons/regen/strands/multdiv_rules_build3.py
"""
import json, re
from pathlib import Path

RULES = json.loads(r'''[
 {
  "type": "multdiv_combos",
  "grades": "G3",
  "note": "round 3 (Dec 18): combinations: 4 shirts. 3 caps. How many combinations? (two, three kinds, menu, cafe, or back from the total)",
  "pattern": "^(?:(?:A menu has )?\\d+ [a-z ]+?(?:\\.| and) \\d+ [a-z ]+|(?:A cafe has )?\\d+ [a-z ]+?(?:\\.|,) \\d+ [a-z ]+?(?:\\.| and) \\d+ [a-z ]+)\\. How many (?:combinations|choices|drinks|meals|ice creams|outfits|sandwiches|pizzas)\\? \\| (?:\\d+ × \\d+(?: × \\d+)?|×(?: ×)?) =(?: combinations)?$|^There are \\d+ combinations\\. There are \\d+ [a-z]+\\. How many [a-z]+\\? \\| \\d+ × = \\d+$"
 },
 {
  "type": "multdiv_timesword",
  "grades": "G4",
  "note": "round 3 (Dec 18): times as many word problems (bigger, how many times, smaller, more and times)",
  "pattern": "^(?!.*(?:Tiny|True or False|Circle|Shade|Which|bars|is it true))(?=[^|]*\\d[^|]*\\d)[^|]*(?:times as (?:many|much|tall|long|heavy)|How many more\\?)[^|]*\\?(?: Use n\\.)? \\|"
 },
 {
  "type": "multdiv_onezero",
  "grades": "G3",
  "note": "round 3 (Dec 18): multiply and divide by 1 and 0: 2 or 3 lines in the lesson's own order, or the vases",
  "pattern": "^(?:Complete|Find the missing numbers?)\\. \\| (?:(?:(\\d+) ÷ \\1 =|\\d+ × [01] =|[01] × \\d+ =|\\d+ ÷ 1 =|1 × = \\d+|× 1 = \\d+|\\d+ × = 0|÷ 1 = \\d+|\\d+ ÷ = 1)(?: |$)){2,3}$|^There are \\d+ [a-z]+\\. There (?:are 0|is 1) [a-z]+ (?:in|on) each [a-z]+\\. Write a multiplication\\. \\| × =$"
 },
 {
  "type": "addsub_column",
  "grades": "G5",
  "note": "round 3 (Dec 18): cross-strand: G5 Add and subtract integers, 'Work out 8,113 + 3,926.' (the type's own prompt); not a near-thousand mental one (3,001 - 2,999)",
  "pattern": "^(?!.*(?:99[89]|00[12])\\b)Work out [\\d,]+ [+−] [\\d,]+\\. \\| [\\d,]+ [+−] [\\d,]+ =$"
 },
 {
  "type": "multdiv_twostep",
  "grades": "G3 G4",
  "note": "round 3 (Dec 18): two steps, multiply then take away (n × k = [], [] − c = [])",
  "pattern": "^(?!.*(?:Tiny|Circle|Explain|QR|triangle))[^|]*\\b(?:gives away|uses|break|go home|are hurt|are sold|gives \\d+ [a-z]+ to)\\b[^|]*\\? \\| (?:\\d+ × \\d+ = − \\d+ =(?: [a-z]+)?|\\d+ × \\d+ = n, n = n − \\d+ = Answer: [a-z]+|[a-z]+)$"
 },
 {
  "type": "multdiv_pkshare",
  "grades": "PK",
  "note": "round 3 (Dec 18): PK share between teddies: how many each, or the left over (not Draw or Circle)",
  "pattern": "^(?:[^|]*\\bjoins?\\. )?Share \\d+ [a-z]+ between \\d+ teddies\\.(?: Find (?:how many each|the left over)\\.)? \\|$"
 },
 {
  "type": "multdiv_x5",
  "grades": "G3 G4 G5",
  "note": "round 3 (Dec 18): × 5 as × 10, then halve (one way, not 'two ways')",
  "pattern": "^(?:Find|Work out) (\\d+) × 5\\. (?:Multiply by 10|Do \\d+ × 10), then halve\\. \\| \\d+ × 10 = (?:Half of (?:\\d+ )?=|÷ 2 =)$"
 },
 {
  "type": "multdiv_adjust",
  "grades": "G3",
  "note": "round 3 (Dec 18): × 9 from × 10, 'Use Jack's way' (the lesson's name for it)",
  "pattern": "^Use \\w+'s way to work out \\d+ × 9\\. \\| \\d+ × 10 = − \\d+ =$"
 }
]''')


def main():
    p = Path(__file__).with_name("multdiv_rules.json")
    d = json.loads(p.read_text())
    have = {r["type"] + "|" + r["pattern"] for r in d["rules"]}
    add = [r for r in RULES if r["type"] + "|" + r["pattern"] not in have]
    d["rules"] = add + d["rules"]
    old = d["not_yet"]
    if old.startswith("(?#round3)"):
        old = old[old.index("(?#end3)") + len("(?#end3)"):]
    d["not_yet"] = "(?#round3)^(?!(?:" + "|".join("(?:" + r["pattern"] + ")" for r in RULES) + "))(?#end3)" + old
    for r in RULES:
        re.compile(r["pattern"])
    re.compile(d["not_yet"])
    p.write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n")
    print("added", len(add))


if __name__ == "__main__":
    main()
