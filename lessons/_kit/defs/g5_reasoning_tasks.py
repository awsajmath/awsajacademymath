"""Grade 5 · Reasoning tasks. End-of-year review (G5 W38), custom lesson (no WRM step), CCSS 5.NBT.A.3.B, 5.NF.B.5, 5.G.B.3, 4.OA.B.4.
Reasoning with the year's number work: always, sometimes or never; true or false with "Explain"; spot the mistake;
odd one out; find all the possibilities; find 2 numbers from clues. One routine: try examples, look for a pattern,
explain with math words and a model, and test a counterexample. Test formats practised: multiple choice, "circle all
that apply", True / False with "Explain", a multi-step puzzle with its own working grid. Year build yb71."""
from defs._yb71 import N, attach, finish_warm, guide, gd, fr, TF, wq, Wm, calc, mc, choices

ASN = choices(["always", "sometimes", "never"])
GRID = {"k": "grid"}

WARM4 = [
    calc("9 × 7 =", "63", "Multiplication facts", "fluency"),
    Wm(wq("Circle the shape that is always a parallelogram.") + choices(["rhombus", "trapezoid", "kite"]), "rhombus", "Which is always a parallelogram: rhombus, trapezoid or kite?", "Classify shapes", "last week"),   # off-grade audit 27 Nov: was a net (6.G.A.4)
    calc("3,452 − 1,267 =", "2,185", "Subtraction", "last month"),
    calc("3/8 + 4/8 =", "7/8", "Add fractions", "last term"),
]
WARM4[3]["slide"] = "3 eighths + 4 eighths = ___"   # slide text in words (the sheet stacks 3/8 + 4/8)
WARM4[3]["a"] = "7 eighths"

L = dict(
    id="G5_Reasoning_tasks", warm_h=30, check_h=46,
    tools=["grid", "counters", "fractionbar", "numberline"],
    grade="Grade 5",
    title="Reasoning tasks",
    ican="I can explain my thinking with examples and math words.",
    ccss="5.NBT.A.3.B, 5.NF.B.5, 5.G.B.3, 4.OA.B.4",
    wrm="Custom end-of-year lesson · no WRM step",
    prereq=[
        calc("0.5 + 0.25 =", "0.75", "Add decimals", "check"),
        dict(q=wq("Is 15 odd or even? Circle.") + choices(["odd", "even"]), a="odd", slide="Is 15 odd or even?"),
        dict(q=wq("Circle the multiple of 4.") + choices(["18", "24", "30"]), a="24", slide="Which is a multiple of 4: 18, 24 or 30?"),
    ],
    intro=dict(
        vocab=[("reason", "explain why with math"), ("example", "one case that shows an idea"), ("always / sometimes / never", "true every time / some times / no times")],
        rule="Try examples. Look for a pattern. Explain with math words. 1 example that does not work shows it is not always true.",
        stem="It is ___ true because ___. For example, ___.",
    ),
    ido=[
        dict(prompt="The sum of 2 odd numbers is even. Circle always, sometimes or never.", work=ASN,
             a="always (3 + 5 = 8, 7 + 9 = 16: the 2 odd ones make a pair)", notes="Try examples: 3 + 5 = 8, 1 + 7 = 8, 11 + 9 = 20. Each odd number has 1 left over; 2 left overs make a pair."),
        dict(multistep=True, prompt="Bilal says: “Multiplying always makes a number bigger.” Circle True or False. Explain.", work=TF,
             a="False. 6 × 1 = 6 and 6 × 0.5 = 3. 1 example shows it is not always true.", notes="Look for a counterexample: × 1 keeps it the same; × 0.5 makes it smaller."),
        dict(multistep=True, prompt="Circle the odd one out. Explain.", work=mc(["1/2", "0.5", "5/10", "0.05"]), a="d) 0.05 (the others are all one half)",
             notes="1/2 = 0.5 = 5/10. 0.05 is 5 hundredths, not 5 tenths."),
    ],
    wedo=[
        dict(prompt="A multiple of 6 is a multiple of 3. Circle always, sometimes or never.", work=ASN, a="always (6 = 2 × 3, so every multiple of 6 is a multiple of 3)"),
        dict(prompt="A rectangle is a square. Circle always, sometimes or never.", work=ASN, a="sometimes (only when all 4 sides are equal)"),
        dict(multistep=True, prompt="Khadija says: “3.4 × 10 = 3.40.” Circle True or False. Explain.", work=TF, a="False. Each digit moves 1 place to the left: 3.4 × 10 = 34."),
        dict(prompt="Use the digits 1, 2 and 3 once each. Circle how many 3-digit numbers you can make.", work=mc(["3", "6", "9", "12"]),
             a="b) 6 (123, 132, 213, 231, 312, 321)"),
    ],
    youdo=[
        dict(stars=1, prompt="An even number ends in 0, 2, 4, 6 or 8. Circle always, sometimes or never.", work=ASN, a="always"),
        dict(multistep=True, stars=1, prompt="3/4 is greater than 2/3. Circle True or False. Explain.", work=TF, a="True. 3/4 = 9/12 and 2/3 = 8/12."),
        dict(multistep=True, stars=1, prompt="Circle the odd one out. Explain.", work=mc(["12", "18", "24", "32"]), a="d) 32 (the others are multiples of 6). 18 also works (the others are multiples of 4)"),
        dict(stars=2, prompt="The product of 2 even numbers is a multiple of 4. Circle always, sometimes or never.", work=ASN,
             a="always (each even number has a factor 2, so 2 × 2 = 4 is a factor)"),
        dict(multistep=True, stars=2, prompt="Eman says: “0.25 is greater than 0.3, because 25 is greater than 3.” Circle True or False. Explain.", work=TF,
             a="False. 0.3 = 0.30 and 30 hundredths is more than 25 hundredths."),
        dict(stars=2, prompt="Circle all the numbers equal to 1/4.", work=choices(["0.25", "25/100", "2/8", "0.4"]), a="0.25, 25/100 and 2/8"),
        dict(stars=3, prompt="2 numbers have a sum of 20 and a product of 96. Find the numbers.", work=fr("{B} and {B}"), a="8 and 12 (8 + 12 = 20, 8 × 12 = 96)",
             multistep=True),
        dict(multistep=True, stars=3, prompt="Nasser says: “Add 1 to the numerator and the denominator. The fraction stays equal.” Circle True or False. Explain.", work=TF,
             a="False. 1/2 becomes 2/3, and 2/3 is not equal to 1/2."),
    ],
    exit=[
        dict(wide=True, prompt="The sum of 3 odd numbers is odd. Circle always, sometimes or never.", work=ASN, a="always"),
        dict(wide=True, prompt="0.6 is greater than 0.58. Circle True or False.", work=TF, a="True (0.60 > 0.58)"),
    ],
)
L["student_intro"] = "In this lesson we will reason about numbers. We explain our thinking with examples."

L["guide_src"] = "Awsaj custom guide (Guide D format) · 5.NBT.A.3.B, 5.NF.B.5, 5.G.B.3, 4.OA.B.4"
L["guide_url"] = ""
L["guide"] = guide(
    one="We reason by trying examples, finding the pattern and explaining with math words: “It is ___ true because ___. For example, ___.”",
    dnm="1 example that does not work proves “not always”. Many examples that work are a pattern; a model (pairs of counters, a fraction bar) shows why.",
    model="Counters in pairs for odd and even; place value charts for decimals; fraction bars for comparing fractions.",
    avoid="Answering from a feeling (“it looks bigger”). Saying “always” after only 1 example.",
    strands=["multiplication facts (fluency)", "classify shapes (last week)", "subtraction (last month)", "add fractions (last term)"],
    checks=["0.5 + 0.25 = 0.75.", "15 is odd.", "24 is a multiple of 4."],
    gate="if students cannot sort odd and even numbers, stop: build each number with counters in pairs; an odd number has 1 left over.",
    vocab=[("reason", "explain why with math"), ("example", "one case that shows an idea"), ("always / sometimes / never", "true every time / some times / no times")],
    words=["“Try 3 examples. What do you notice?”", "“Can you find 1 example where it does not work?”", "“How do you know? Show me with a model.”",
           "“Is it always, or only sometimes?”"],
    routine="Read the statement. Try 3 examples. Look for one that does not work. Decide. Explain with the stem and a model.",
    route=["Odd + odd with counters in pairs.", "A counterexample: × 1, × 0.5.", "Odd one out: the same value in 3 forms.", "Multiples and factors.",
           "Shapes: sometimes true.", "Find all the possibilities in order."],
    ido_watch=["<b>Says “sometimes” after 1 try:</b> “Try 3 more. Is there one that does not work?”", "<b>Agrees with Bilal:</b> “Try 6 × 0.5.”"],
    talk="Partner A tries 2 examples. Partner B looks for 1 that does not work. Together: decide and say the stem.",
    wedo_watch=["<b>Says a rectangle is never a square:</b> “Is a square a rectangle with equal sides?”", "<b>Finds 3 numbers:</b> “Start with 1 first: 123, 132. Then 2 first.”"],
    stuck="Give counters, a place value chart and fraction bars. Build 2 examples before deciding.",
    indep="Check every student's first ★ problem within 2 minutes. Read each statement aloud. Ask for an example with every answer.",
    skip="Protect: always / sometimes / never with examples, and True or False with a reason. Leave the sum and product puzzle (★★★ 7) and the fraction claim (★★★ 8) for students who finish.",
    exits=["3 odd numbers: always odd.", "0.6 > 0.58: True."],
    show="Show “Multiplying always makes a number bigger.” “Find 1 example that breaks it.” 6 × 0.5 = 3.",
    stems="“It is ___ true because ___.” “For example, ___.” “This example does not work: ___.”",
    support="Counters, place value charts, fraction bars, a hundred square.",
)
finish_warm(L, WARM4, "Give a multiplication chart for box 1, paper rhombus, trapezoid and kite for box 2, place value counters for box 3 and eighths fraction strips for box 4.")
L["learn_guide"] = gd(intro="In this part we learn 3 words: reason, example and always / sometimes / never.",
                      point="An example shows one case. To say “always” we need a reason that works for every case; to say “not always” 1 example that breaks it is enough.",
                      ell="Use 3 cards: always (every time), sometimes (some times), never (no times). Students hold up a card for simple statements.",
                      student="“It is always true because ___. For example, ___.” Choral, partner, alone.",
                      tier2="Counters in pairs: build 3 + 5 and see the pairs.",
                      watch="Students who decide after 1 example. Response: “Try 2 more. Look for one that breaks it.”")

attach(L, {
    "prereq": [
        N("In this problem we add decimals.", "5 tenths + 25 hundredths: 0.50 + 0.25 = 0.75.", ["Write 0.50.", "Add 0.25: 0.75."], "Frame: “0.5 + 0.25 = 0.75.”",
          "Hundred square: shade 50, then 25.", "Writing 0.30. Response: “0.5 is 50 hundredths.”", tools=[{"k": "decimalgrid", "shaded": 50, "shaded2": 25}]),
        N("In this problem we sort odd and even.", "15 in pairs leaves 1 over, so 15 is odd.", ["Look at the ones digit: 5.", "5 is odd."], "Frame: “15 is odd.”",
          "15 counters in pairs.", "Circling even. Response: “Is there 1 left over?”", tools=[{"k": "counters", "n": 15, "rows": 2}]),
        N("In this problem we find a multiple of 4.", "4 × 6 = 24, so 24 is a multiple of 4. 18 and 30 are not.", ["Count in 4s.", "24 is in the count."],
          "Frame: “24 is a multiple of 4.”", "Multiplication chart: the 4 column.", "Circling 18. Response: “Count in 4s: do you say 18?”",
          tools=[{"k": "multchart", "col": 4}]),
    ],
    "ido": [
        N("In this problem we test a statement.", "Each odd number is pairs and 1 left over. 2 left overs make 1 more pair, so the sum is always even.",
          ["Try 3 + 5 = 8.", "Try 7 + 9 = 16.", "Explain with pairs."], "Frame: “It is always true because the 2 left overs make a pair.”",
          "Counters: build 3 and 5 in pairs.", "Saying sometimes. Response: “Can you find 1 that does not work?”", say="“Try 3 examples. What do you notice?”",
          tools=[{"k": "counters", "n": 8, "rows": 2}]),
        N("In this problem we find a counterexample.", "6 × 1 = 6 (the same) and 6 × 0.5 = 3 (smaller). 1 example is enough to show “not always”.",
          ["Try 6 × 2 = 12.", "Try 6 × 0.5 = 3.", "Circle False."], "Frame: “It is not always true. For example, 6 × 0.5 = 3.”",
          "Number line: 6, then half of 6.", "Circling True. Response: “Try × 1 and × 0.5.”", tools=[{"k": "numberline", "from": 0, "to": 12}]),
        N("In this problem we find the odd one out.", "1/2 = 0.5 = 5/10: all one half. 0.05 is 5 hundredths, so it is different.", ["Change each to a decimal.", "Which is different?", "Circle d)."],
          "Frame: “0.05 is the odd one out because ___.”", "Hundred square: 50 shaded and 5 shaded.", "Circling 5/10. Response: “5/10 is 5 tenths: 0.5.”",
          tools=[{"k": "decimalgrid", "shaded": 50}]),
    ],
    "wedo": [
        N("In this problem we test a statement.", "6 = 2 × 3, so 6, 12, 18 are all 3s too: always.", ["Try 6, 12, 18.", "Each is in the 3s.", "Circle always."],
          "Frame: “It is always true because 6 is 2 lots of 3.”", "Multiplication chart: 3 and 6 columns.", "Saying sometimes. Response: “Find a multiple of 6 that is not in the 3s.”",
          tools=[{"k": "multchart", "col": 3}]),
        N("In this problem we test a shape statement.", "A rectangle has 4 right angles. Only some rectangles have 4 equal sides: sometimes.",
          ["Draw a long rectangle: not a square.", "Draw a square: it is a rectangle.", "Circle sometimes."], "Frame: “It is sometimes true.”",
          "Sort rectangle cards.", "Circling never. Response: “Is a square a rectangle?”", tools=[{"k": "shapes2d", "shapes": ["rectangle", "square"]}]),
        N("In this problem we spot a mistake.", "× 10 makes each digit 10 times bigger: 3 ones → 3 tens. 3.4 × 10 = 34.", ["Place value chart: 3.4.", "Each digit 1 place left.", "34. Circle False."],
          "Frame: “3.4 × 10 = 34.”", "Place value chart with digit cards.", "Circling True. Response: “Is 3.40 bigger than 3.4?”",
          tools=[{"k": "pvchart", "cols": ["T", "O", "t"], "digits": "3.4"}]),
        N("In this problem we find all the ways.", "Work in order: 1 first (123, 132), 2 first (213, 231), 3 first (312, 321). 6 numbers.",
          ["List with 1 first.", "Then 2 first, then 3 first.", "Count: 6."], "Frame: “I work in order, so I find them all.”",
          "Digit cards 1, 2, 3 to move.", "Finding 3 or 4. Response: “Start with 1. What can come next?”"),
    ],
    "youdo": [
        N("In this problem we test a statement.", "Even numbers are pairs; the ones digit shows it: 0, 2, 4, 6 or 8. Always.", ["Try 14, 30, 58.", "Circle always."],
          "Frame: “It is always true.”", "Hundred square: color the evens.", "Circling sometimes. Response: “Find an even number that ends in 5.”",
          tell="“Try 3 examples first.”", tools=[{"k": "hundred", "multiples": 2}]),
        N("In this problem we compare fractions.", "Change to twelfths: 3/4 = 9/12 and 2/3 = 8/12. 9/12 > 8/12: True.", ["3/4 = 9/12.", "2/3 = 8/12.", "Circle True."],
          "Frame: “9 twelfths is more than 8 twelfths.”", "Fraction bars of 4 and 3 parts, the same length.", "Circling False. Response: “Make the parts the same size.”",
          tell="“Use the same denominator.”", tools=[{"k": "fractionlines", "dens": [3, 4, 12]}]),
        N("In this problem we find the odd one out.", "12, 18 and 24 are multiples of 6. 32 is not.", ["Count in 6s.", "32 is not in the count.", "Circle d)."],
          "Frame: “32 is the odd one out because ___.”", "Multiplication chart: the 6 column.", "Circling 12. Response: “What do 3 of them share?”",
          tell="“Find what 3 numbers share.”", tools=[{"k": "multchart", "col": 6}]),
        N("In this problem we test a statement.", "Each even number has a 2 in it. 2 × 2 = 4, so the product is a multiple of 4: 2 × 6 = 12, 4 × 6 = 24.",
          ["Try 2 × 6 = 12.", "Try 4 × 10 = 40.", "Circle always."], "Frame: “It is always true because ___.”", "Arrays of counters.",
          "Circling sometimes. Response: “Find 2 even numbers that do not work.”", tell="“Look for a pattern, then a reason.”"),
        N("In this problem we spot a mistake.", "0.3 = 0.30. 30 hundredths > 25 hundredths, so 0.3 is greater.", ["Write 0.3 as 0.30.", "Compare 30 and 25.", "Circle False."],
          "Frame: “0.30 is more than 0.25.”", "Hundred square: shade 30 and 25.", "Circling True. Response: “Write 0.3 with 2 decimal places.”",
          tell="“Give both numbers the same number of places.”", tools=[{"k": "decimalgrid", "shaded": 30}]),
        N("In this problem we circle all equal to 1/4.", "1/4 = 0.25 = 25/100 = 2/8. 0.4 is 4 tenths: not a quarter.", ["Change each to a decimal.", "Which are 0.25?", "Circle 3."],
          "Frame: “___ is equal to 1/4.”", "Hundred square: 25 shaded.", "Circling 0.4. Response: “0.4 is 40 hundredths.”", tell="“There can be more than 1 answer.”",
          tools=[{"k": "decimalgrid", "shaded": 25}]),
        N("In this problem we use 2 clues.", "Pairs that make 20: 10 and 10 (100), 9 and 11 (99), 8 and 12 (96). 8 and 12.", ["List pairs with sum 20.", "Find each product.", "8 × 12 = 96."],
          "Frame: “8 + 12 = 20 and 8 × 12 = 96.”", "Table on the grid: pair, sum, product.", "Stopping at 1 clue. Response: “Check both clues.”",
          tell="“Make a table on the grid.”", reveals="Works systematically.", tools=[GRID]),
        N("In this problem we test a claim.", "1/2 + 1 on top and bottom makes 2/3. 1/2 is not 2/3, so it is False.", ["Try 1/2 → 2/3.", "Compare: not equal.", "Circle False."],
          "Frame: “It is not true. For example, ___.”", "Fraction bars for 1/2 and 2/3.", "Circling True. Response: “Try 1 example and compare.”",
          tell="“1 example that breaks it is enough.”", reveals="Uses a counterexample.", tools=[{"k": "fractionlines", "dens": [2, 3]}]),
    ],
    "exit": [
        N("In this problem we test a statement.", "Odd + odd = even, then even + odd = odd. Always.", ["Try 1 + 3 + 5 = 9."], "Read the question aloud.", "Read aloud; no prompting.",
          "Circling sometimes. Note it.", reveals="Odd and even reasoning."),
        N("In this problem we compare decimals.", "0.60 > 0.58.", ["Write 0.6 as 0.60."], "Read the question aloud.", "Read aloud.",
          "Circling False (58 > 6). Note it.", reveals="Decimal place value."),
    ],
})


# ---------- 26 Nov: visual / concrete support card on every problem + warm-up guides (def-only; fractions in words) ----------
from lessons import _gd


def _S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _add_support(L, S):
    for sec, lst in S.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            g = p.get("guide", "")
            ng = type(g)(g + _gd(support=s))
            if hasattr(g, "kw"): ng.kw = dict(g.kw, support=s)
            p["guide"] = ng


DG = lambda n, n2=0: dict({"k": "decimalgrid", "shaded": n}, **({"shaded2": n2} if n2 else {}))
CT = lambda n: {"k": "counters", "n": n, "rows": 2}
_add_support(L, {
    "prereq": [
        _S(["Shade 50 squares of a hundred square yellow (0.5).", "Shade 25 more blue (0.25).", "Count all shaded: 75 = 0.75."], ["Hundred square: 5 columns, then 2 columns and 5 squares."],
           "“0.5 is 50 hundredths. 50 + 25 = 75 hundredths.”", [DG(50, 25), {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.75"}]),
        _S(["Take 15 counters. Put them in pairs.", "1 is left over: odd."], ["Draw 15 dots in 2 rows: one dot has no partner."], "“Odd: 1 left over when we make pairs.”", [CT(15)]),
        _S(["Make towers of 4 cubes.", "Try to make 18, 24 and 30 with towers of 4: only 24 works (6 towers)."], ["Number line: jumps of 4 from 0. 24 is on a jump."],
           "“A multiple of 4 is in the 4s count.”", [{"k": "numberline", "from": 0, "to": 32, "step": 4, "jumps": [[0, 4, "+ 4"], [4, 8, "+ 4"], [8, 12, "+ 4"], [12, 16, "+ 4"], [16, 20, "+ 4"], [20, 24, "+ 4"]]}, {"k": "multchart", "col": 4}]),
    ],
    "ido": [
        _S(["Build 3 and 5 with counters in pairs: each has 1 left over.", "Push them together: the 2 left overs make a pair.", "Try 7 + 9 the same way."],
           ["Draw dot pairs for 3 and 5. Ring the 2 odd dots as a new pair."], "“2 left overs always make a pair, so the sum is even.”", [CT(8), CT(16)]),
        _S(["Make 6 cubes. × 2: 12 cubes (bigger).", "× 1: still 6. × 0.5: half of 6 = 3 (smaller)."], ["Number line 0 to 12: mark 6, 12 and 3."],
           "“1 example that breaks it is enough: 6 × 0.5 = 3.”", [{"k": "numberline", "from": 0, "to": 12, "marks": [3, 6, 12]}, {"k": "barmodel", "mode": "share", "total": 6, "groups": 2, "each": "?", "answer": 3}]),
        _S(["Shade 1 half of a fraction bar, 50 squares of a hundred square, and 5 squares.", "Three show the same amount. 5 squares is much less."], ["Hundred squares: 50 and 5 shaded."],
           "“1 half = 0.5 = 5/10. 0.05 is only 5 hundredths.”", [DG(50), DG(5)]),
    ],
    "wedo": [
        _S(["Make towers of 6 cubes: 1 red group of 3 and 1 blue group of 3 in each.", "Every tower of 6 splits into 3s."], ["Hundred square: shade the 6s; they are all in the 3s too."],
           "“6 is 2 lots of 3, so every multiple of 6 is a multiple of 3.”", [{"k": "hundred", "multiples": 6}, {"k": "multchart", "col": 3}]),
        _S(["Build rectangles on a geoboard: a long one and a square.", "Both have 4 right angles. Only the square has 4 equal sides."], ["Draw a long rectangle and a square."],
           "“Some rectangles are squares: sometimes.”", [{"k": "shapes2d", "shapes": ["rectangle", "square"], "show": ["sides", "angles"]}, {"k": "grid", "cols": 8, "rows": 6}]),
        _S(["Put 3.4 on a place value chart with counters.", "× 10: swap each counter for one worth 10 times as much: 3 tens, 4 ones."], ["Draw arrows 1 place left: 34."],
           "“3.40 is the same as 3.4. × 10 makes 34.”", [{"k": "pvchart", "cols": ["T", "O", "t"], "digits": "3.4"}, {"k": "pvchart", "cols": ["T", "O", "t"], "digits": 34}]),
        _S(["Use digit cards 1, 2, 3.", "Put 1 first: 2 ways. 2 first: 2 ways. 3 first: 2 ways.", "6 numbers."], ["Draw a tree: 3 branches, each with 2."],
           "“Work in order so you find them all.”", [{"k": "numcards", "from": 1, "to": 3}]),
    ],
    "youdo": [
        _S(["Make 14, 30 and 58 with counters in pairs: none left over.", "Look at the ones digit each time."], ["Hundred square: color the evens; they make columns ending 0, 2, 4, 6, 8."],
           "“Even numbers end in 0, 2, 4, 6 or 8.”", [{"k": "hundred", "multiples": 2}]),
        _S(["Lay 3 quarter strips and 2 third strips side by side.", "Swap for twelfths: 9 twelfths and 8 twelfths."], ["Draw 2 bars the same length: 9 of 12 and 8 of 12 shaded."],
           "“Same size parts: 9 twelfths is more than 8 twelfths.”", [{"k": "fractionlines", "dens": [3, 4, 12], "marks": ["3/4", "2/3"]}, {"k": "fractionbar", "den": 12, "shaded": 9}]),
        _S(["Make towers of 6 cubes. Build 12, 18, 24 and 32.", "32 does not split into towers of 6."], ["Number line in 6s: 12, 18, 24 are on it; 32 is not."],
           "“3 of them are multiples of 6.”", [{"k": "multchart", "col": 6}, {"k": "numberline", "from": 0, "to": 36, "step": 6, "marks": [12, 18, 24, 32]}]),
        _S(["Make 2 × 6 as an array: 2 rows of 6.", "Each even number has a 2: split the array into groups of 4.", "Try 4 × 10 too."], ["Draw arrays 2 × 6 and 4 × 10; ring groups of 4."],
           "“2 × 2 = 4 is a factor of every product of 2 even numbers.”", [{"k": "array", "rows": 2, "cols": 6}, {"k": "array", "rows": 4, "cols": 10}]),
        _S(["Shade 30 squares (0.3) and 25 squares (0.25) on 2 hundred squares.", "Compare: 30 is more."], ["Place value chart: 0.30 and 0.25 lined up."],
           "“0.3 is 30 hundredths, more than 25 hundredths.”", [DG(30), DG(25)]),
        _S(["Shade 1 quarter of a hundred square: 25 squares.", "Check each card: 0.25, 25/100, 2 eighths all cover 25. 0.4 covers 40."], ["Draw the card amounts on hundred squares."],
           "“3 names for the same amount; 0.4 is different.”", [DG(25), {"k": "fractionbar", "den": 8, "shaded": 2}]),
        _S(["Make 20 counters into 2 groups: 10 and 10, 9 and 11, 8 and 12.", "Find each product with arrays: 100, 99, 96."], ["Table: pair, sum, product."],
           "“Check both clues: 8 + 12 = 20 and 8 × 12 = 96.”", [{"k": "array", "rows": 8, "cols": 12, "showTotal": True}, {"k": "datatable", "cols": ["Pair", "Sum", "Product"], "data": [["10 and 10", 20, 100], ["9 and 11", 20, 99], ["8 and 12", 20, "?"]], "answers": [96]}]),
        _S(["Shade 1 half of a fraction bar.", "Add 1 to the top and bottom: 2 thirds. Shade it on a bar the same length.", "The bars do not match."],
           ["Draw 1 half and 2 thirds bars under each other."], "“1 example that does not work shows it is false.”", [{"k": "fractionlines", "dens": [2, 3], "marks": ["1/2", "2/3"]}]),
    ],
    "exit": [
        _S(["Build 1, 3 and 5 with counters in pairs.", "Join them: 9, one left over."], ["Dot pairs: 2 left overs pair up, 1 stays."], "“3 odd numbers make an odd sum.”", [CT(9)]),
        _S(["Shade 60 squares (0.6) and 58 squares (0.58).", "Compare: 60 is more."], ["Number line 0.5 to 0.7: 0.58 and 0.6 marked."], "“0.6 is 60 hundredths.”",
           [DG(60), DG(58)]),
    ],
})

L["warm4_guides"] = [
    gd(intro="In this box we multiply 9 × 7.", steps=["Think 10 × 7 = 70.", "Take away one 7: 63.", "Write 63."],
       point="9 groups of 7 is one group less than 10 groups of 7.", ell="Frame: “9 times 7 is ___.”", tier2="Multiplication chart: column 7, down to row 9.",
       watch="Writing 56 or 72. Response: “10 sevens is 70. Take one 7 away.”", tools=[{"k": "multchart", "col": 7, "hit": [9, 7]}, {"k": "array", "rows": 9, "cols": 7}],
       support=_S(["Make 9 rows of 7 counters.", "10 rows would be 70; take 1 row: 63."], ["Draw a 9 by 7 array."], "“9 × 7 = 10 × 7 − 7.”", [{"k": "array", "rows": 9, "cols": 7}])),
    gd(intro="In this box we find the shape that is always a parallelogram.", steps=["A parallelogram has 2 pairs of parallel sides.", "A rhombus always has 2 pairs of parallel sides.", "Circle rhombus."],
       point="Shapes sit in a hierarchy: every rhombus is a parallelogram (5.G.B.3).", ell="Frame: “A ___ is always a parallelogram.”", tier2="Draw each shape and mark the parallel sides.",
       watch="Circling trapezoid (only 1 pair). Response: “Count the pairs of parallel sides.”", tools=[{"k": "shapes2d", "shapes": ["rhombus", "trapezoid", "kite"], "show": ["parallel"]}],
       support=_S(["Hold a paper rhombus, trapezoid and kite.", "Lay a ruler along each pair of sides: which pairs never meet?"], ["Draw the 3 shapes. Mark the parallel sides with arrows."], "“2 pairs of parallel sides: a parallelogram.”",
                  [{"k": "shapes2d", "shapes": ["rhombus", "trapezoid", "kite"], "show": ["parallel"]}])),
    gd(intro="In this box we subtract 1,267 from 3,452.", steps=["Ones: 2 − 7: exchange 1 ten. 12 − 7 = 5.", "Tens: 4 − 6: exchange 1 hundred. 14 − 6 = 8.", "Hundreds: 3 − 2 = 1.", "Thousands: 3 − 1 = 2. Write 2,185."],
       point="When a place does not have enough, we exchange 1 from the next place.", ell="Frame: “3,452 minus 1,267 is ___.”", tier2="Place value counters on a chart.",
       watch="Writing 2,215 (smaller digit from bigger). Response: “2 − 7: do we have enough ones? Exchange.”",
       tools=[{"k": "column", "op": "-", "a": "3,452", "b": "1,267"}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 3452}],
       support=_S(["Show 3,452 with place value counters.", "Exchange where a place does not have enough.", "Take away 1,267."], ["Number line: 1,267 to 1,300 (33), to 3,300 (2,000), to 3,452 (152)."],
                  "“33 + 2,000 + 152 = 2,185.”", [{"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 3452}, {"k": "numberline", "from": 1200, "to": 3500, "step": 100, "labels": [1267, 1300, 3300, 3452], "jumps": [[1267, 1300, "+ 33"], [1300, 3300, "+ 2,000"], [3300, 3452, "+ 152"]]}])),
    gd(intro="In this box we add 3 eighths and 4 eighths.", steps=["The parts are the same size: eighths.", "3 + 4 = 7.", "Write 7 eighths."],
       point="When the denominators are the same, we add the numerators: the size of each part does not change.", ell="Frame: “3 eighths plus 4 eighths is ___ eighths.”", tier2="Eighths fraction strips.",
       watch="Writing 7 sixteenths (adding the denominators). Response: “The parts are still eighths.”", tools=[{"k": "fractionbar", "den": 8, "shaded": 7}],
       support=_S(["Lay 3 eighth strips, then 4 more.", "Count the eighths: 7."], ["Bar of 8 parts: shade 3 in one color, 4 in another."], "“3 eighths and 4 eighths make 7 eighths.”",
                  [{"k": "fractionbar", "den": 8, "shaded": 7}])),
]

# the renderer reads each warm-up box guide from L["warm4"][i]["guide"]
for w, g in zip(L["warm4"], L["warm4_guides"]): w["guide"] = g

# ---------- best tools (G5 wave, 27 Nov; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# decimalgrid counters multchart pvchart numberline fractionlines (lesson order); word problems: barbuilder (planned) then barmodel. Support: (concrete_tool, visual_tool).
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "col": 7, "hit": [9, 7]}, {"k": "array", "rows": 9, "cols": 7}, {"k": "areamodel", "a": 7, "b": 9, "split": [[7], [5, 4]]}],
        [{"k": "shapes2d", "shapes": ["rhombus", "trapezoid", "kite"], "show": ["parallel"]}, {"k": "geoboard", "size": 6, "shapes": [[[2, 0], [4, 2], [2, 4], [0, 2]]], "show": ["sides", "angles"]}, {"k": "venn", "type": "carroll", "rules": ["4 right angles", "4 equal sides"], "items": ["square", "rectangle", "rhombus", "parallelogram", "trapezoid", "kite"]}],
        [{"k": "column", "op": "-", "a": "3,452", "b": "1,267"}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 3452}, {"k": "base10", "a": 3452, "b": 1267, "op": "-"}],
        [{"k": "fractionbar", "den": 8, "shaded": 7}, {"k": "fractionstrips", "dens": [1, 8], "shade": {"8": 7}}, {"k": "numberline", "from": 0, "to": 1, "den": 8, "labels": "ends", "marks": [{"at": "7/8", "show": "?", "answer": "7/8"}]}],
    ],
    "prereq": [
        [{"k": "decimalgrid", "shaded": 50, "shaded2": 25}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.75"}, {"k": "numberline", "open": True, "from": 0.5, "to": 0.75, "jumps": [[0.5, 0.75, "+0.25"]]}],
        [{"k": "counters", "n": 15, "rows": 2}, {"k": "sharemat", "total": 15, "mode": "fair", "pairs": True}],
        [{"k": "multchart", "col": 4}, {"k": "numberline", "from": 0, "to": 32, "step": 4, "jumps": [[0, 4, "+ 4"], [4, 8, "+ 4"], [8, 12, "+ 4"], [12, 16, "+ 4"], [16, 20, "+ 4"], [20, 24, "+ 4"]]}, {"k": "hundred", "start": 1, "end": 100, "multiples": 4}],
    ],
    "ido": [
        [{"k": "counters", "n": 8, "rows": 2}, {"k": "sharemat", "total": 8, "mode": "fair", "pairs": True}],
        [{"k": "barbuilder", "story": "Bilal says: “Multiplying always makes a number bigger.” Circle True or False. Explain.", "target": {"mode": "share", "total": 6, "groups": 2, "each": "?", "answer": 3, "k": "barmodel"}}, {"k": "barmodel", "mode": "share", "total": 6, "groups": 2, "each": "?", "answer": 3}, {"k": "numberline", "from": 0, "to": 12}],
        [{"k": "decimalgrid", "shaded": 50}, {"k": "pvchart", "digits": "0.50", "cols": ["O", "t", "h"]}, {"k": "thousandgrid", "shaded": 500}],
    ],
    "wedo": [
        [{"k": "multchart", "col": 3}, {"k": "hundred", "multiples": 6}],
        [{"k": "shapes2d", "shapes": ["rectangle", "square"]}, {"k": "grid", "cols": 8, "rows": 6}, {"k": "geoboard", "size": 9, "shapes": [[[0, 0], [8, 0], [0, 6]]], "show": ["area"]}],
        [{"k": "pvchart", "cols": ["T", "O", "t"], "digits": "3.4"}, {"k": "numberline", "from": 3, "to": 4, "step": 0.1, "decimals": 1, "labels": "ends", "marks": [3.4]}, {"k": "base10", "a": "3.4", "op": "show", "whole": "flat"}],
        [{"k": "pvchart", "digits": "123", "cols": ["H", "T", "O"]}, {"k": "numberline", "from": 100, "to": 200, "step": 10, "labels": "ends", "marks": [123]}, {"k": "arrowcards", "n": "123"}],
    ],
    "youdo": [
        [{"k": "multchart", "col": 2}, {"k": "hundred", "multiples": 2}],
        [{"k": "numberline", "from": 0, "to": 1, "den": 12, "labels": "ends", "marks": [{"at": "9/12", "show": "?", "answer": "9/12"}]}, {"k": "fractionlines", "dens": [3, 4, 12]}, {"k": "fractionbar", "den": 12, "shaded": 9}],
        [{"k": "multchart", "col": 6}, {"k": "numberline", "from": 0, "to": 36, "step": 6, "marks": [12, 18, 24, 32]}, {"k": "hundred", "start": 1, "end": 100, "multiples": 6}],
        [{"k": "counters", "n": 12, "rows": 6}, {"k": "multchart", "col": 6, "hit": [2, 6]}, {"k": "array", "rows": 2, "cols": 6}],
        [{"k": "decimalgrid", "shaded": 30}, {"k": "pvchart", "digits": "0.30", "cols": ["O", "t", "h"]}, {"k": "thousandgrid", "shaded": 300}],
        [{"k": "decimalgrid", "shaded": 25}, {"k": "pvchart", "digits": "0.25", "cols": ["O", "t", "h"]}, {"k": "numberline", "from": 0, "to": 1, "den": 8, "labels": "ends", "marks": [{"at": "2/8", "show": "?", "answer": "2/8"}]}],
        [{"k": "counters", "n": 96, "rows": 12}, {"k": "multchart", "col": 12, "hit": [8, 12]}, {"k": "array", "rows": 8, "cols": 12, "showTotal": True}],
        [{"k": "fractionlines", "dens": [2, 3]}, {"k": "fractionstrips", "dens": [1, 2, 3]}],
    ],
    "exit": [
        [{"k": "counters", "n": 9, "rows": 2}, {"k": "sharemat", "total": 9, "mode": "fair", "pairs": True}],
        [{"k": "decimalgrid", "shaded": 60}, {"k": "pvchart", "digits": "0.60", "cols": ["O", "t", "h"]}, {"k": "thousandgrid", "shaded": 600}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "counters", "n": 63, "rows": 7}, {"k": "array", "rows": 9, "cols": 7}),
        ({"k": "shapes2d", "shapes": ["rhombus", "trapezoid", "kite"], "show": ["parallel"]}, {"k": "geoboard", "size": 6, "shapes": [[[2, 0], [4, 2], [2, 4], [0, 2]]], "show": ["sides", "angles"]}),
        ({"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 3452}, {"k": "numberline", "from": 1200, "to": 3500, "step": 100, "labels": [1267, 1300, 3300, 3452], "jumps": [[1267, 1300, "+ 33"], [1300, 3300, "+ 2,000"], [3300, 3452, "+ 152"]]}),
        ({"k": "fractionstrips", "dens": [1, 8], "shade": {"8": 7}}, {"k": "fractionbar", "den": 8, "shaded": 7}),
    ],
    "prereq": [
        ({"k": "decimalgrid", "shaded": 50, "shaded2": 25}, {"k": "column", "op": "+", "a": "0.5", "b": "0.25", "mode": "steps"}),
        ({"k": "counters", "n": 15, "rows": 2}, {"k": "sharemat", "total": 15, "mode": "fair", "pairs": True}),
        ({"k": "numberline", "from": 0, "to": 32, "step": 4, "jumps": [[0, 4, "+ 4"], [4, 8, "+ 4"], [8, 12, "+ 4"], [12, 16, "+ 4"], [16, 20, "+ 4"], [20, 24, "+ 4"]]}, {"k": "multchart", "col": 4}),
    ],
    "ido": [
        ({"k": "counters", "n": 8, "rows": 2}, {"k": "counters", "n": 16, "rows": 2}),
        ({"k": "numberline", "from": 0, "to": 12, "marks": [3, 6, 12]}, {"k": "barmodel", "mode": "share", "total": 6, "groups": 2, "each": "?", "answer": 3}),
        ({"k": "decimalgrid", "shaded": 50}, {"k": "pvchart", "digits": "0.50", "cols": ["O", "t", "h"]}),
    ],
    "wedo": [
        ({"k": "hundred", "multiples": 6}, {"k": "multchart", "col": 3}),
        ({"k": "geoboard", "size": 9, "shapes": [[[0, 0], [8, 0], [0, 6]]], "show": ["area"]}, {"k": "shapes2d", "shapes": ["rectangle", "square"], "show": ["sides", "angles"]}),
        ({"k": "pvchart", "cols": ["T", "O", "t"], "digits": "3.4"}, {"k": "numberline", "from": 3, "to": 4, "step": 0.1, "decimals": 1, "labels": "ends", "marks": [3.4]}),
        ({"k": "pvchart", "digits": "123", "cols": ["H", "T", "O"]}, {"k": "numcards", "from": 1, "to": 3}),
    ],
    "youdo": [
        ({"k": "hundred", "multiples": 2}, {"k": "multchart", "col": 2}),
        ({"k": "fractionstrips", "dens": [1, 3, 4, 12], "line": "3/4"}, {"k": "fractionbar", "den": 12, "shaded": 9}),
        ({"k": "multchart", "col": 6}, {"k": "numberline", "from": 0, "to": 36, "step": 6, "marks": [12, 18, 24, 32]}),
        ({"k": "counters", "n": 12, "rows": 6}, {"k": "array", "rows": 2, "cols": 6}),
        ({"k": "decimalgrid", "shaded": 30}, {"k": "pvchart", "digits": "0.30", "cols": ["O", "t", "h"]}),
        ({"k": "decimalgrid", "shaded": 25}, {"k": "fractionbar", "den": 8, "shaded": 2}),
        ({"k": "counters", "n": 96, "rows": 12}, {"k": "datatable", "cols": ["Pair", "Sum", "Product"], "data": [["10 and 10", 20, 100], ["9 and 11", 20, 99], ["8 and 12", 20, "?"]], "answers": [96]}),
        ({"k": "fractionlines", "dens": [2, 3], "marks": ["1/2", "2/3"]}, {"k": "fractionlines", "dens": [2, 3]}),
    ],
    "exit": [
        ({"k": "counters", "n": 9, "rows": 2}, {"k": "sharemat", "total": 9, "mode": "fair", "pairs": True}),
        ({"k": "pvchart", "digits": "0.60", "cols": ["O", "t", "h"]}, {"k": "decimalgrid", "shaded": 60}),
    ],
})
