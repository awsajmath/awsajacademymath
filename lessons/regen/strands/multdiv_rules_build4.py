"""Round 4 (Dec 18) rules of the Multiplication and Division strand: Tiny checks, Draw it, Circle the picture, Circle all
(lessons/regen/strands/multdiv.js, section ROUND 4), written into multdiv_rules.json.

As multdiv_rules_build3.py: each rule goes to the front of "rules" (first match wins), and all their patterns go to the
front of "not_yet" as a negative lookahead between (?#round4) and (?#end4), so the problems they take are not not-yet.
Rerun after changing a pattern here: it replaces the old lookahead and the old round 4 rules.

    python3 lessons/regen/strands/multdiv_rules_build4.py
"""
import json, re
from pathlib import Path

SENT = (r"(?:[\d,]+ [×÷] [\d,]+ = [\d,]+(?: r \d+)?|half of \d+ is \d+|double \d+ is \d+|\d+ is (?:even|odd)|\d+ is a multiple of \d+"
        r"|\d+, \d+ and \d+ are factors of \d+|\d+ is prime|All multiples of \d+ are multiples of \d+|Every number divisible by \d+ is divisible by \d+)")
ASKS = r"(?: (?:Circle True or False|Is \w+ (?:right|correct)\?|Circle Yes or No|Circle Agree or Disagree|Circle|Explain(?: why)?|Find the answer)\.?)+"
THINGS = r"(cookies|apples|buttons|counters|coins|strawberries|dates|shells)"

RULES = [
 # ---- Tiny checks
 {"type": "multdiv_claim", "grades": "K G1 G2 G3 G4 G5", "note": "round 4: one claim said by Tiny or a name, True or False / Yes or No",
  "pattern": r"^(?:Tiny|[A-Z][a-z]+) says:? “?" + SENT + r"(?: because it is odd)?\.?”?(?: It ends in \d\.”)?" + ASKS + r" \|(?: (?:True False|Yes No|Agree Disagree)\b.*)?$"},
 {"type": "multdiv_claim", "grades": "G3 G4", "note": "round 4: a claim with no speaker (15 × 0 = 15. Circle True or False.)",
  "pattern": r"^[\d,]+ × [01] = [\d,]+\. Circle True or False\.(?: Explain\.)? \| True False [\d,]+ × [01] =$"},
 {"type": "multdiv_claim", "grades": "G3 G4 G5", "note": "round 4: True or False for each one (factors, primes)",
  "pattern": r"^Circle True or False\. \| (?:(?:\d+ is a factor of \d+|\d+ is a prime number)\. True False ?){3}$"},
 # ---- fair or not, equal groups in a picture
 {"type": "multdiv_fairpic", "grades": "PK K G1 G2", "note": "round 4: is it fair / are the groups equal (yes or no), circle the fair one",
  "pattern": r"^(?:Is it fair\?(?: How do you know\?)? \|$|(?:\| )?Compare the plates\. Circle yes if it is fair\.|Are the groups equal\?(?: Why not\?)? \|$|\| Are the groups equal\? \[PIC\] Yes No$"
             r"|Is it a double\? Circle Yes or No\.|\| The same\? Circle yes or no\.|\| Are the 2 (?:parts|groups) equal \?|Circle the plates that are fair\. \|$|(?:\| )?Circle the equal groups\.)"},
 # ---- Draw it: share
 {"type": "multdiv_pkdraw", "grades": "PK K G2", "note": "round 4: share and draw (PK, G2 equal groups)",
  "pattern": r"^(?:Share \d+ " + THINGS + r" between \d+ (?:teddies|plates)\. (?:Draw them|Circle how many each|Circle the one left over)\. \|$|Share the \d+ " + THINGS + r"\. Draw them on the (?:\d+ )?plates\. \|$"
             r"|Draw the \d+ counters on the \d+ plates\. \|$|Share \d+ counters into \d+ equal groups\. Draw them\. \| There are \d+ equal groups of \.$|Put the \d+ " + THINGS + r" into \d+ equal groups\. Draw them\. \| There are [a-z]+ in each group\.$)"},
 # ---- grouping
 {"type": "multdiv_pkgroup", "grades": "PK G3", "note": "round 4: make groups of k, count the groups or the left over",
  "pattern": r"^(?:Put \d+ sheep in each field\. How many fields do we need\?|Put the \d+ sheep \d+ in a field\. How many fields do you use\? Circle\.|Put the cows in groups of \d+\. How many fields\?"
             r"|Put the chicks in groups of \d+\. Any left over\?|Put \d+ cakes on each plate\. How many plates\?|Show \d+ raisins on each cookie\. (?:Count the cookies\.|How many cookies have \d+ raisins\?)"
             r"|Show towers of \d+ cubes\. Count the towers\.|Show \d+ seeds in each pot\. Find what is left\.|Count the groups of \d+\. Circle the number\.|1\. Circle groups of \d+\. 2\. (?:Circle the number of groups|Color the one left over)\."
             r"|Draw a loop around each group of \d+\.(?: Circle the one left over\.)?) \|$|^\| Put \d+ counters in groups of \d+\. How many groups\? \[PIC\] groups$"},
 # ---- odd or even
 {"type": "multdiv_oddeven", "grades": "PK G2", "note": "round 4: circle odd or even (PK counters, G2 pairs, 3 lines)",
  "pattern": r"^(?:Show \d+ counters in 2 groups\. (?:Circle|Find:) (?:odd or even|even or odd)\. \|$|Count all the counters\. Circle even or odd\. \|$|(?:Circle the pairs|Make pairs)\. Is \d+ odd or even\? \| pairs\. left over\. \d+ is odd even$|Circle odd or even\. \| (?:\d+ is odd even ?){3}$)"},
 # ---- circle all, a fixed number right
 {"type": "multdiv_circleall", "grades": "G2 G3 G4 G5", "note": "round 4: circle all the multiples / factors / primes / divisible / even (write-in, the count given)",
  "pattern": r"^(?:Circle (?:all )?the (?:multiples of (?:[2-9]|1[012])|factors of \d+|prime numbers(?: up to 20)?|numbers divisible by (?:[2-6]|9|10)|even numbers)(?:: [\d, ]+)?\.(?: \| (?:\[PIC\] and|(?:[a-d]\) )?\d+(?: (?:[a-d]\) )?\d+){3,}))?(?: \|)?$)"},
]

# ---- number lines with boxes (multdiv_lines): a frame of only numbers, ×, ÷, +, −, = with at least one box,
# after an instruction (never a story: word problems are tagged by the word-problem rules)
LN_NUM = r"[\d,.]+"
LN_EQ = r"\d+ [×÷] \d+ = \d+"
LN_LEADS = (r"(?:Complete\.(?: What do you notice\?| Then explain (?:how|why) [a-z0-9 ]+\.)?|Complete the division\.|Complete the fact family for \d+\.|Write the fact family\."
            r"|Work out\.|Work out \d+ × \d+(?: from \d+ × 10| in your head)?\.(?: Break apart \d+ into \d+ and \d+\.| Use factors or double and halve\.)?"
            r"|(?:Find|Write|Fill in) the missing numbers?\.|Use " + LN_EQ + r"(?: to work these out)?\.(?: Make it 10 times bigger\.| Add 1 row of \d+\.| Find \d+ × \d+\.)?|" + LN_EQ + r"\. Use it\."
            r"|Use a factor pair of \d+\. Complete\.|Use the array\. Complete\.|Split \d+ into \d+ × \d+\. Complete\.|Write the multiplications for the arrays\."
            r"|Find [\d,.]+ [×÷] [\d,.]+\.(?: Split \d+ into \d+ (?:× \d+|\+ \d+|and \d+)\.| Then divide\.| Multiply by \d+, then by [\d,]+\.| Divide by \d+, then by \d+\.| Look at the groups of \d+\.| Which columns? (?:is|are) empty\?)?"
            r"|Find \d+ × 1 × \d+\. The 1 does not change the number\.|Use the tracks\. Find the facts for \d+\.|Use the \d+s to find the \d+s\. \d+ is double \d+\."
            r"|Use the Gattegno chart\. What is [\d,.]+ ÷ [\d,]+\? What is [\d,.]+ ÷ [\d,]+\?|Draw counters to show half of \d+\.|Draw an array for \d+ × \d+\."
            r"|Share \d+ into \d+ rows\. Draw the counters\.|Draw the counters after × 10\. Complete\.|Double it twice to find \d+ × \d+\.|Double, then double again\."
            r"|\d+ ÷ \d+\. Choose how to split \d+\.|Choose the best method: \d+ × \d+ × \d+|Explain how \d+ × \d+ helps you find \d+ × \d+\."
            r"|Tiny says: “\d+ × \d+ = \d+\.” Explain why Tiny is wrong\. Use \d+ × \d+\.)")
LN_EX = r"[\d,.]+(?: [×÷+−] [\d,.]+)+"
LN_SENT = LN_EX + r" = (?:" + LN_EX + r"|[\d,.]+)"
TF_LEADS = r"(?:Circle True or False(?: for each one)?\.|True or [Ff]alse\? Circle(?: one)?\.|Is it true or false\? Circle\.)"
PK_LEADS = (r"(?:(?:Do not work it out\. )?(?:" + LN_SENT + r"\. )?(?:Which is|What is) " + LN_EX + r"\? Circle(?: it| the answer)?\.|Find " + LN_EX + r"\. Circle the answer\."
            r"|Circle the answer to " + LN_EX + r"\.|" + LN_EX + r" = \? Circle the answer\.|Which is equal to " + LN_EX + r"\? Circle it\.)")
DBL_PAT = (r"^(?:Count \d+ and \d+\. Complete: double \d+ is ___\.|Count the spots\. Double \d+ is ___\.|1\. Find double \d+\. 2\. Find it on the caterpillar\."
           r"|(?:Find|Circle) the number (?:that was )?doubled to make \d+\.) \|$|^Write the same number in both boxes\. \| \+ = \d+$"
           r"|^Draw counters to show half of \d+\. \| (?:Half of|Halve) \d+ =$|^(?:\d+ is even\. Write it as a doubles fact\.|Complete the doubles facts\.|Share \d+ counters into 2 equal groups\. Draw them\. Write the doubles fact\.) \| (?:\d+ = \+ ?){1,3}$"
           r"|^Find the missing numbers\. \| (?:(?:Double|Half of|Halve) (?:\d+ = |= \d+ ?)){2,3}$")
UN_W = r"(?:ones?|tens?|hundreds?|thousands?)"
LINES_RULES = [
 {"type": "multdiv_units", "grades": "G2 G3 G4 G5", "note": "round 4b: ones, tens, hundreds, thousands (1 hundred = tens; How many hundreds are in 300?)",
  "pattern": r"^\| (?:Complete\. )?(?:\d+ " + UN_W + r" = " + UN_W + r"|How many (?:ones|tens|hundreds) (?:are in [\d,]+|make \d+ (?:ten|hundred|thousand)s?)\? (?:ones|tens|hundreds))$"},
 {"type": "multdiv_dbl", "grades": "PK K G1 G2", "note": "round 4b: doubles in words and boxes (double 3 is, the number doubled to make 8, doubles facts)", "pattern": DBL_PAT},
 {"type": "multdiv_tfrows", "grades": "G2 G3 G4 G5", "note": "round 4b: True or False for each number sentence (rows), or one sentence",
  "pattern": r"^(?=.*[×÷])(?:" + TF_LEADS + r" \| (?:" + LN_SENT + r" True False ?){1,4}|Is " + LN_SENT + r"\? Circle True or False\. \| True False|True or false\? " + LN_SENT + r" \| True False)$"},
 {"type": "multdiv_pick", "grades": "G2 G3 G4 G5", "note": "round 4b: circle the answer (lettered or in place)",
  "pattern": r"^(?=.*[×÷])(?:\| " + LN_EX + r" = \? Circle\.(?: [\d,.]+){3,4}|" + PK_LEADS + r" \| (?:(?:[a-d]\) [\d,.]+ ?){3,4}|[\d,.]+(?: [\d,.]+){2,3}))$"},
 {"type": "multdiv_circlex", "grades": "G2 G3 G4 G5", "note": "round 4b: circle all the calculations that equal a number, that find a division, or that are true (letters)",
  "pattern": r"^(?=.*[×÷])(?:Circle all (?:the (?:facts|divisions|calculations) )?(?:that equal [\d,.]+|that are equal to [\d,.]+|with an answer of [\d,.]+|with a product of [\d,.]+)\.|Circle all the ways that find " + LN_EX + r"\.) \| (?:(?:[a-d]\) )?" + LN_EX + r" ?){3,4}$"
             r"|^(?:I know " + LN_SENT + r"\. Which facts are true\? Circle all that apply\.) \| (?:(?:[a-d]\) )?" + LN_SENT + r" ?){3,4}$"},
 {"type": "multdiv_divcheck", "grades": "G4 G5", "note": "round 4b: divisibility checks, Yes or No on each line (Check 702 for 3, 6 and 9)",
  "pattern": r"^Check [\d,]+ for \d+(?:(?:,|,? and) (?:for )?\d+)*\.(?: Explain\.)? \| (?:÷ \d+\? ?){2,4}$|^(?:Use the digit sum\. )?Divisible by \d+\? \| (?:[\d,]+: ÷ \d+\? ?){2,4}$"},
 {"type": "multdiv_lines", "grades": "G3 G4 G5", "note": "round 4b: one short prerequisite sentence (40 − 4 =, 26 = 20 +, 28 = 4 ×)",
  "pattern": r"^\| (?:[\d,]+ [+−] (?!0 )[\d,]+ =|[\d,]+ = [\d,]+ ×)$"},
 {"type": "multdiv_lines", "grades": "G1 G2 G3 G4 G5", "note": "round 4b: number lines with boxes (chains, fact families, known facts, × and ÷ by 10, 100, 1,000); last, after every other rule",
  "pattern": r"^(?:" + LN_LEADS + r" )?\| (?:I know: )?(?![\d,]+ = [×÷]$)(?!(?:[\d,]+ [×÷] 1|1 × [\d,]+) =$)(?=[^|]*[×÷])(?=[^|]*(?:[×÷+−=] [×÷+−=]|=$)|[×÷=])(?:" + LN_NUM + r"|[×÷+−=])(?: (?:" + LN_NUM + r"|[×÷+−=]))*$"},
]


# lesson problems a round 4 rule matches but whose numbers are too tied to make a practice page of 8 different problems
# (lessons/player/build_regen_matches.py: the engine could not make them): left not yet
SKIP = [
    "1. Circle groups of 3. 2. Color the one left over. |",
    "Draw counters to show half of 8. | 8 ÷ 2 =",
    "Use the 3s to find the 6s. 6 is double 3. | 4 × 3 = 12 4 × 6 =",
    "True or False? Circle. | 6 × 6 = 32 True False 60 ÷ 6 = 10 True False",
    "Find 11 × 12. Split 11 into 10 + 1. | 10 × 12 = 1 × 12 = 11 × 12 =",
    "Explain how 10 × 11 helps you find 11 × 11. | 10 × 11 = + 11 =",
    "True or false? Circle one. | 9 ÷ 1 ÷ 3 = 3 True False",
    "Do not work it out. 6 × 4 × 2 = 48. What is 2 × 6 × 4? Circle it. | a) 24 b) 48 c) 96",
    "Find the missing numbers. | 300 × = 9,000 × 90 = 27,000",
]


def main():
    p = Path(__file__).with_name("multdiv_rules.json")
    d = json.loads(p.read_text())
    d["rules"] = [r for r in d["rules"] if "round 4" not in r.get("note", "")]
    old = d["not_yet"]
    if old.startswith("(?#skip4)"):
        old = old[old.index("(?#endskip4)|") + len("(?#endskip4)|"):]
    if old.startswith("(?#round4)"):
        old = old[old.index("(?#end4)") + len("(?#end4)"):]
    # the lines rule takes only problems the older rules leave not yet (it goes before them, as a lookahead on the old not-yet)
    lines = [dict(r, pattern="(?=.*?(?:" + old + "))" + r["pattern"]) for r in LINES_RULES]
    # and again last, without the lookahead, for the problems no older rule takes (a grade the older rule leaves out)
    tail = [dict(r, note=r["note"] + " (last)") for r in LINES_RULES]
    d["rules"] = RULES + lines + d["rules"] + tail
    d["not_yet"] = "(?#round4)^(?!(?:" + "|".join("(?:" + r["pattern"] + ")" for r in RULES + LINES_RULES) + "))(?#end4)" + old
    d["not_yet"] = "(?#skip4)^(?:" + "|".join(re.escape(t) for t in SKIP) + ")$(?#endskip4)|" + d["not_yet"]
    for r in RULES + LINES_RULES:
        re.compile(r["pattern"])
    re.compile(d["not_yet"])
    p.write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n")
    print("round 4 rules:", len(RULES))


if __name__ == "__main__":
    main()
