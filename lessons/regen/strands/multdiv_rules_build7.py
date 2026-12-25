"""Round 7 (regen-80 round 5, Dec 18 late night) rules of the Multiplication and Division strand, written into
multdiv_rules.json.

Run AFTER multdiv_rules_build6.py (it wraps what build6 wrote). Each rule goes to the front of "rules" (first match
wins), and all their patterns go to the front of "not_yet" as a negative lookahead between (?#round7) and (?#end7), so
the problems they take are not not-yet. Rerun after changing a pattern here: it takes out its old lookahead and rules.
To rerun build6 (or an earlier build), run this with --strip first, then the earlier builds, then this again.

    python3 lessons/regen/strands/multdiv_rules_build7.py [--strip]
"""
import json, re, sys
sys.dont_write_bytecode = True
from pathlib import Path

N = r"\d[\d,]*"
NAME = r"(?:Tiny|[A-Z][a-z]+)"
RULES = [
 # ---- count in 10s (K): circle the tens word, the next number, will it be said, Tiny's ten frames, enough
 {"type": "multdiv_count10", "grades": "K", "note": "round 7: count in 10s (circle fifty, what comes next, will Saad say 26, 3 full ten frames, enough balloons)",
  "pattern": r"^(?:\| Circle (?:twenty|thirty|forty|fifty|sixty|seventy|eighty|ninety) ?\. \d+ \d+|\| \d+, \d+, \d+, \? Circle\. \d+ \d+|Count in 10s\. What comes next\? Circle\. \| \d+ \d+ \d+"
             r"|[A-Z][a-z]+ starts at \d+ and counts in 10s\. Will [A-Z][a-z]+ say \d+\? \| Yes No"
             r"|" + NAME + r" says: “There are \d+ full ten frames, so there are \d+ counters\.” Is " + NAME + r" right\? \| Yes No There are counters\."
             r"|[A-Z][a-z]+ has these bags of [a-z]+\. [A-Z][a-z]+ needs \d+ [a-z]+\. Does [A-Z][a-z]+ have enough\? \| Yes No [A-Z][a-z]+ has [a-z]+\.)$"},
 # ---- circle the one that is the same (lettered)
 {"type": "multdiv_eqchoice", "grades": "G3 G4 G5", "note": "round 7: circle the one that is the same (split a factor, double, a part of the area model, × 500, × 99, the missing parts, ÷ ___, factor pair, ÷ 8 in 2 steps, divisible by 9)",
  "pattern": r"^(?:Which is the same as \d+ × \d+\? Circle\. \| a\) .+|Which fact is double \d+ × \d+\? Circle\. \| a\) .+|Which part of \d+ × \d+ is \d+ × \d+\? Circle it\. \| a\) .+"
             r"|Which one is equal to \d+ × " + N + r"\? Circle it\. \| a\) .+|" + NAME + r" finds \d+ × \d+ with only \d+ × \d+ and \d × \d\. Circle what is missing\. \| a\) .+"
             r"|Find the missing number\. " + N + r" ÷ ___ = " + N + r"\. Circle it\. \| a\) .+|\| Circle the factor pair of \d+\. a\) .+"
             r"|Circle the way that is the same as ÷ \d+\. \| .+|Is " + N + r" divisible by 9\? Circle the answer\. \| a\) .+)$"},
 # ---- remainders: the greatest, which one, fix it, can it be
 {"type": "multdiv_remq", "grades": "G4 G5", "note": "round 7: the greatest remainder, which division has remainder r, a remainder too big (fix it), can the remainder be r",
  "pattern": r"^(?:Write the greatest remainder you can have\. \| (?:÷ \d+: ?){3}|Which division has a remainder of \d+\? Circle\. \| (?:[a-d]\) " + N + r" ÷ \d+ ?){4}"
             r"|" + NAME + r" says: “" + N + r" ÷ \d+ = " + N + r" r \d+\.” Explain why " + NAME + r" is wrong\. \| " + N + r" ÷ \d+ = r The remainder must be less than \."
             r"|" + NAME + r" divides a number by \d+\. " + NAME + r" gets a remainder of \d+\. Can " + NAME + r" be right\? Explain\. \| Yes No)$"},
 # ---- change the units
 {"type": "multdiv_convert", "grades": "G3 G4", "note": "round 7: change the units (m to cm, g to kg, cm to m; weeks to days)",
  "pattern": r"^(?:1 m = 100 cm\. A rope is \d+ m long\. Find its length in cm\. \| \d+ × 100 = cm|A bag of rice has a mass of " + N + r" g\. 1,000 g = 1 kg\. What is its mass in kg\? \| " + N + r" ÷ 1,000 = kg"
             r"|A rope is " + N + r" cm long\. 100 cm = 1 m\. How long is it in m\? \| m|1 week is 7 days\. Find the days in \d+ weeks\. \| \d+ × 7 = days)$"},
 # ---- multiples: complete the list, the next 3, the next and the one before
 {"type": "multdiv_multiples", "grades": "G2 G3 G5", "note": "round 7: complete the multiples of 13, the next 3 multiples of 9, the next multiple of 2 and the one before",
  "pattern": r"^(?:\| Complete the multiples of \d+\. \[PIC\]|Complete the multiples of \d+\. \||Look at the shaded multiples of \d+\. Write the next 3\. \| \d+, \d+, \d+, , ,"
             r"|Write the next multiple of \d+ after " + N + r", and the one before " + N + r"\. \| Next: Before:)$"},
 # ---- two steps with a multiple of 10
 {"type": "multdiv_steps10", "grades": "G4", "note": "round 7: show the 2 steps for 13 × 300 and 4,200 ÷ 70",
  "pattern": r"^Show the 2 steps for " + N + r" [×÷] " + N + r"\. \|$"},
 # ---- mental + and − (G5)
 {"type": "multdiv_mental", "grades": "G5", "note": "round 7: mental + and − (in your head, same difference, count on, break apart, round and adjust)",
  "pattern": r"^(?:Work out \d+ \+ \d+ in your head\. (?:Two ways\.|Say your strategy\.) \| \d+ \+ \d+ =(?: I used)?|Work out \d+ − \d+ in your head\. \| \d+ − \d+ = \d+ − \d+ ="
             r"|Work out " + N + r" − " + N + r"\. \| " + N + r" − " + N + r" =|Break apart to add\. \| \d+ \+ \d+ \d+ \+ \d+ = \d+ \+ \d+ = \d+ \+ \d+ ="
             r"|Round and adjust: QR \d+ \+ QR \d+ \| QR \d+ \+ QR \d+ = QR \d+ \+ QR \d+ =)$"},
 # ---- use a factor pair
 {"type": "multdiv_usefactors", "grades": "G3 G5", "note": "round 7: use factors (16 × 6 = 8 × 2 × 6, 36 × 4 = 12 × [], 15 × 8 = 15 × 2 × [])",
  "pattern": r"^(?:Use factors\. Complete\. \| \d+ × \d+ = \d+ × \d+ × \d+ \d+ × \d+ = \d+ × \d+ × \d+ =|Use factors\. Complete\. \| \d+ × \d+ = \d+ × \d+ × \d+ ="
             r"|A [a-z]+ has \d+ [a-z]+\. How many [a-z]+ are in \d+ [a-z]+\? Use a factor pair of \d+\. \| \d+ × \d+ = \d+ × \d+ × = \d+ × = [a-z]+)$"},
 # ---- tens in a story (G3)
 {"type": "multdiv_tenstory", "grades": "G3", "note": "round 7: 7 tickets at QR 30, 7 books of 40 pages, 30 m run 6 times",
  "pattern": r"^(?:1 bus ticket costs QR \d+0\. How much do \d tickets cost\? \| \d × \d+0 = QR|[A-Z][a-z]+ reads \d books\. Each book has \d+0 pages\. How many pages does [A-Z][a-z]+ read\? \| pages"
             r"|[A-Z][a-z]+ runs \d+0 m\. (?:She|He) runs it \d times\. How many meters does (?:she|he) run\? \| m)$"},
 # ---- round the price and adjust (G5)
 {"type": "multdiv_adjprice", "grades": "G5", "note": "round 7: QR 1,999 × 3; 19 children at QR 24 (24 × 20, then adjust)",
  "pattern": r"^(?:A [a-z]+ costs QR " + N + r"\. A school buys \d+ [a-z]+\. Find the total cost\. \| QR " + N + r" × \d+ = QR Total: QR"
             r"|\d+ children go on a trip\. A ticket costs QR \d+\. Find the total cost\. Use \d+ × \d+, then adjust\. \| \d+ × \d+ = QR QR − QR \d+ = QR)$"},
 # ---- claims (round 7 kinds of multdiv_claim)
 {"type": "multdiv_claim", "grades": "G3 G4 G5", "note": "round 7: claims (split a factor, × 9 as × 10 − 1 group, 2 of the 4 parts, a split by adding, combinations added, divide in 2 steps)",
  "pattern": r"^(?:" + NAME + r" says:? “?(?:\d+ × \d+ = \d+ × \d+ \+ \d+(?: = \d+)?|\d+ × 9 = \d+ − \d+|\d\d × \d\d = \d+ × \d+ \+ \d+ × \d+|\d+ × \d+ = \d+ × \d+ × \d+|To find " + N + r" ÷ \d+, I divide by \d+, then by \d+)\.”?"
             r" (?:Circle True or False\.(?: Explain\.)?|Is " + NAME + r" right\? Circle\. Explain why\.) \| True False.*"
             r"|True or false\? \d+ × \d+ = \d+ × \d+ × \d+ \| True False \d+ × \d+ ="
             r"|[A-Z][a-z]+ says \d+ [a-z]+ and \d+ [a-z]+ make \d+ choices\. Circle True or False\. \| True False \d+ × \d+ ="
             r"|" + NAME + r" works out " + N + r" ÷ \d+ by dividing by \d+, then by \d+\. Is " + NAME + r" right\? \| Yes No " + N + r" ÷ \d+ =)$"},
 # ---- 1 or 0 on each plate, with the lesson's own lines (multdiv_onezero, kind vase)
 {"type": "multdiv_onezero", "grades": "G3", "note": "round 7: There are 4 plates. There is 1 strawberry on each plate. | 4 × 1 = 1 × 4 =",
  "pattern": r"^There are \d+ [a-z]+\. There (?:are 0|is 1) [a-z]+ (?:in|on) each [a-z]+\. \| (?:\d+ × [01] = [01] × \d+ =|\d+ × [01] =)$"},
 # ---- estimate, then multiply (multdiv_estimate, kind then, form thenmul)
 {"type": "multdiv_estimate", "grades": "G4 G5", "note": "round 7: Estimate 2,607 × 4. Then multiply.",
  "pattern": r"^Estimate " + N + r" × \d+\. Then multiply\. \| Estimate: " + N + r" × \d+ =$"},
 # ---- use a fact you know (G3)
 {"type": "multdiv_derive", "grades": "G3", "note": "round 7: use the 3s for the 6s, treble, 8 is 4 and 4, double double double, × 12 split, 10 × 11 + 11, halve and double, both ways for × 5",
  "pattern": r"^(?:Use the 3s to find the 6s\. 6 is double 3\. \| \d+ × 3 = \d+ \d+ × 6 =|Treble the 3s fact\. \d+ × 3 = \d+\. \| \d+ × 9 = \d+ \+ \d+ \+ \d+ ="
             r"|Work out \d+ × 8 another way\. 8 is 4 and 4\. \| \d+ × 4 = Double =|Work out \d+ × 8\. Double, double, double\. \|"
             r"|Use " + NAME + r"'s method: \d+ × 12 = \d+ × 10 \+ \d+ × 2\. \| \d+ × 12 = \+ =|Explain how 10 × \d+ helps you find 11 × \d+\. \| 10 × \d+ = \+ \d+ ="
             r"|Halve one number\. Double the other\. Work out \d+ × 5\. \| So \d+ × 5 =|[A-Z][a-z]+ and [A-Z][a-z]+ work out \d+ × 5\. Use both ways\. \| \d+ \+ \d+ = \d+ × 10 = Half of \d+ =)$"},
 # ---- compare with × and ÷ 10, 100, 1,000 (G5)
 {"type": "multdiv_cmp10", "grades": "G5", "note": "round 7: compare 7.2 × 10 × 10 and 7.2 × 1,000; 5.7 ÷ 10 and 57 ÷ 100",
  "pattern": r"^Compare\. Circle <, > or =\. \| [\d.]+ (?:× 10 × 10|÷ 10) < > = [\d.,]+ [×÷] [\d,]+$"},
]


def strip(s):
    if s.startswith("(?#round7)"):
        s = s[s.index("(?#begin7)") + len("(?#begin7)"):s.rindex("(?#end7)")]
    return s


def main():
    p = Path(__file__).with_name("multdiv_rules.json")
    d = json.loads(p.read_text())
    d["rules"] = [r for r in d["rules"] if "round 7" not in r.get("note", "")]
    old = strip(d["not_yet"])
    if "--strip" in sys.argv:
        d["not_yet"] = old
        p.write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n")
        print("round 7 taken out")
        return
    d["rules"] = RULES + d["rules"]
    d["not_yet"] = "(?#round7)^(?!(?:" + "|".join("(?:" + r["pattern"] + ")" for r in RULES if not r.get("pic")) + "))(?:(?#begin7)" + old + "(?#end7))"
    for r in RULES:
        re.compile(r["pattern"])
    re.compile(d["not_yet"])
    p.write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n")
    print("round 7 rules:", len(RULES))


if __name__ == "__main__":
    main()
