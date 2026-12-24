"""Grade 5 · Solve problems with two unknowns.
Sources: WRM Y6 Spring Block 2 (Algebra) Step 10 teaching slides, worksheet, TA pre-teach and its Guide D teaching guide
(Curriculum Hub). Two facts fix two unknowns: a sum and one relationship (a difference or a multiple). Draw one bar for
each unknown, lined up on the left. Sum and difference: take the difference away, halve what is left (the smaller
unknown), add the difference back (the larger). Sum and multiple: count the equal parts, divide the sum. Two items:
compare the 2 totals to find the extra items. Bar models only, no formal simultaneous equations.
Pictures are our own comparison bar models. Money in Qatari riyals (QR). Test formats practised: multiple choice,
"circle all that apply", True / False with "Explain", multi-step problems with their own working grid. Year build yb68."""
from defs._yb68 import (N, attach, finish_warm, guide, gd, fr, frs, TF, wq, Wm, calc, mc, choices, tbars)

CMPB = lambda a, b, la="a", lb="b": {"k": "barmodel", "mode": "compare", "bars": [{"label": la, "value": a}, {"label": lb, "value": b}], "diff": "?"}
BAR = lambda whole, parts: {"k": "barmodel", "mode": "partwhole", "whole": whole, "parts": parts}
EQ = lambda g, e, t: {"k": "barmodel", "mode": "equal", "groups": g, "each": e, "total": t}
GRID = {"k": "grid", "cols": 12, "rows": 8}
U, D = "u", "d"


def sd(big_, small_, total, diff, k=4, dl=2):
    """sum and difference bars: big_ is the longer bar (difference in orange), small_ the shorter."""
    return tbars([(big_, [("", k, U), (str(diff), dl, D)]), (small_, [("", k, U)])], total=str(total), unit=46)


def sm(one, many, total, n, k=3):
    """sum and multiple bars: `many` is n times `one`."""
    return tbars([(one, [("", k, U)]), (many, [("", k, U)] * n)], total=str(total), unit=40)


WARM4 = [
    calc("48 ÷ 6 =", "8", "Division facts", "fluency"),
    Wm(wq("Convert to meters.") + fr("2 km = {B} m"), "2,000", "2 km = ___ m", "Measurement", "last week"),
    calc("6,432 − 2,519 =", "3,913", "Subtraction", "last month"),
    Wm(wq("Round 4.68 to 1 decimal place.") + fr("{B}"), "4.7", "Round 4.68 to 1 decimal place.", "Decimals", "last term"),
]

L = dict(
    id="G5_Solve_problems_with_two_unknowns", warm_h=30, check_h=46,
    tools=["barmodel", "partwhole", "coins", "grid"],
    grade="Grade 5",
    title="Solve problems with two unknowns",
    ican="I can find 2 unknowns from a sum and a difference, or a sum and a multiple. I draw a bar model.",
    ccss="3.OA.D.8, 6.EE.B.7",
    wrm="WRM Year 6 · Spring Block 2 · Step 10",
    prereq=[
        dict(q=wq("Share 12 into 2 equal parts.") + fr("Each part = {B}"), a="6", slide="12 shared into 2 equal parts?"),
        dict(q=wq("a is 5 more than b. Circle the longer bar.", tbars([("a", [("", 3, U), ("5", 2, D)]), ("b", [("", 3, U)])], unit=50))
             + choices(["a", "b"]), a="a", slide="a is 5 more than b. Which bar is longer?"),
        dict(q=wq("Solve 3d + 2 = 32.") + fr("d = {B}"), a="10", slide="3d + 2 = 32. What is d?"),
    ],
    intro=dict(
        vocab=[("sum", "the total when we add"), ("difference", "how much more one number is than the other"),
               ("unknown", "a number we must find")],
        svg=sd("a", "b", "30", 4),
        rule="Draw 1 bar for each unknown. Take away the difference. Now the bars are equal: halve. Then add the difference back.",
        stem="The sum is ___. The difference is ___. ___ − ___ = ___. ___ ÷ 2 = ___.",
    ),
    ido=[
        dict(prompt="a + b = 30. a is 4 more than b. Find a and b.", svg=sd("a", "b", "30", 4),
             work=frs("30 − 4 = {B}", "b = {B}", "a = {B}"), a="26; 13; 17",
             notes="Take the extra 4 away: 26. Now the bars are equal: 26 ÷ 2 = 13, so b = 13. Add the 4 back: a = 17."),
        dict(prompt="p + q = 36. q is double p. Find p and q.", svg=sm("p", "q", "36", 2),
             work=frs("36 ÷ 3 = {B}", "p = {B}", "q = {B}"), a="12; 12; 24",
             notes="Count the equal parts: 1 for p, 2 for q, 3 in all. 36 ÷ 3 = 12. p = 12, q = 2 × 12 = 24."),
        dict(prompt="1 apple and 2 bananas cost QR 5. 1 apple and 4 bananas cost QR 9. Find the cost of each.",
             svg=tbars([("QR 5", [("A", 2, U), ("B", 2, U), ("B", 2, U)]),
                        ("QR 9", [("A", 2, U), ("B", 2, U), ("B", 2, U), ("B", 2, D), ("B", 2, D)])], unit=42),
             work=frs("banana = QR {B}", "apple = QR {B}"), a="banana QR 2; apple QR 1",
             notes="Compare the bars: the extra 2 bananas cost QR 9 − QR 5 = QR 4. 1 banana is QR 2. Then the apple: 5 − 2 − 2 = QR 1."),
    ],
    wedo=[
        dict(prompt="c + d = 20. d is 4 less than c. Find c and d.", svg=sd("c", "d", "20", 4),
             work=frs("20 − 4 = {B}", "d = {B}", "c = {B}"), a="16; 8; 12"),
        dict(prompt="The sum of e and f is 51. e is 13 more than f. Draw a bar model. Find e and f.", work=frs("f = {B}", "e = {B}"),
             a="51 − 13 = 38, 38 ÷ 2 = 19: f = 19, e = 32", multistep=True),
        dict(prompt="x + y = 16. x is 3 times y. Circle the value of y.", svg=sm("y", "x", "16", 3),
             work=mc(["y = 4", "y = 8", "y = 12", "y = 5"]), a="a) y = 4 (4 equal parts, 16 ÷ 4)"),
        dict(prompt="a + b = 40. a is 6 more than b. Khadija says: “a = 20 and b = 20.” Circle True or False. Explain.",
             work=TF + frs("b = {B}", "a = {B}"), a="False. The bars are not equal. 40 − 6 = 34, 34 ÷ 2 = 17: b = 17, a = 23."),
    ],
    youdo=[
        dict(stars=1, prompt="a + b = 17. a is 5 more than b. Find a and b.", svg=sd("a", "b", "17", 5),
             work=frs("17 − 5 = {B}", "b = {B}", "a = {B}"), a="12; 6; 11"),
        dict(stars=1, prompt="p + q = 24. q is double p. Find p and q.", svg=sm("p", "q", "24", 2),
             work=frs("24 ÷ 3 = {B}", "p = {B}", "q = {B}"), a="8; 8; 16"),
        dict(stars=1, prompt="r + s = 18. s is half of r. Find r and s.", svg=sm("s", "r", "18", 2),
             work=frs("s = {B}", "r = {B}"), a="s = 6; r = 12"),
        dict(stars=2, prompt="The sum of 2 numbers is 40. One number is 12 more than the other. Draw a bar model. Find the numbers.",
             work=frs("smaller = {B}", "larger = {B}"), a="40 − 12 = 28, 28 ÷ 2 = 14: 14 and 26", multistep=True),
        dict(stars=2, prompt="y is double x. Circle all the pairs that fit.",
             work=choices(["x = 3, y = 6", "x = 4, y = 2", "x = 5, y = 10", "x = 7, y = 9"]), a="x = 3, y = 6 and x = 5, y = 10"),
        dict(stars=2, prompt="1 pen and 1 ruler cost QR 9. 1 pen and 3 rulers cost QR 15. Find the cost of 1 ruler and 1 pen.",
             work=frs("ruler = QR {B}", "pen = QR {B}"), a="2 rulers = QR 6, so 1 ruler = QR 3; 1 pen = QR 6", multistep=True),
        dict(stars=3, prompt="A bag is 3 times the mass of a box. The bag is 240 g heavier than the box. Find the total mass.",
             work=fr("Total = {B} g"), a="2 parts = 240 g, 1 part = 120 g: box 120 g, bag 360 g, total 480 g", multistep=True),
        dict(stars=3, prompt="x + y = 184. x − y = 56. Find x and y.", work=frs("x = {B}", "y = {B}"),
             a="184 − 56 = 128, 128 ÷ 2 = 64: y = 64, x = 120", multistep=True),
    ],
    exit=[
        dict(wide=True, prompt="a + b = 13. a is 5 more than b. Find a and b.", svg=sd("a", "b", "13", 5), work=frs("b = {B}", "a = {B}"), a="b = 4; a = 9"),
        dict(wide=True, prompt="The sum of p and q is 30. q is double p. Find p and q.", work=frs("p = {B}", "q = {B}"), a="p = 10; q = 20",
             multistep=True),
    ],
)
L["student_intro"] = "In this lesson we will find 2 unknowns. We draw a bar for each one, make the bars equal, then divide."
finish_warm(L, WARM4, "Give a multiplication chart for box 1, a conversion table for box 2, place value counters for box 3 and a number line from 4.6 to 4.7 for box 4.")

L["guide_src"] = "Guide D · WRM Y6 · Spring · Block 2 · Step 10 · Solve problems with two unknowns"
L["guide_url"] = "https://drive.google.com/file/d/19GEkVuYkKam_1SVcMyIH_A0QyAzZWkpW/view"
L["guide"] = guide(
    one="2 unknowns can be found from a sum and one relationship (a difference or a multiple) by drawing a bar for each and making the bars equal: “The sum is ___. The difference is ___. Make the bars equal, then divide.”",
    dnm="do not halve the sum while the bars are unequal: take the difference away first. In “a is 5 more than b”, the a bar is the longer one.",
    model="2 bars lined up on the left, the extra part (the difference) in orange, a brace with the sum. Paper strips to cut and fold.",
    avoid="Formal simultaneous equations and elimination on paper; skipping the bar on the harder problems.",
    strands=["division facts (fluency)", "measurement (last week)", "subtraction (last month)", "decimals (last term)"],
    checks=["12 in 2 equal parts is 6.", "a is 5 more, so the a bar is longer.", "3d + 2 = 32, so d = 10."],
    gate="if students cannot see that the 2 bars share 1 total, stay here. Build each bar with cubes and line them up before any calculation.",
    vocab=[("sum", "the total when we add"), ("difference", "how much more one number is than the other"), ("unknown", "a number we must find")],
    words=["“What is the total? What is the second clue?”", "“Which bar is longer, and by how much?”",
           "“Take the difference away: now the bars are equal. What is 1 bar?”", "“How many equal parts in all? Divide the total by that.”"],
    routine="Read the sum and the clue. Draw 1 bar for each unknown. Mark the sum and the difference or the parts. Make the bars equal. Divide. Add back.",
    route=["Recall: halve, and solve 3d + 2 = 32.", "Read a + b = 30, a is 4 more than b: draw 2 bars.", "Cut off the 4: 26 is 2 equal bars.",
           "26 ÷ 2 = 13 is b. Add 4 back: a = 17.", "Sum and multiple: count the equal parts, divide.", "Only then 2 items (compare 2 totals) and problems with no bar."],
    ido_watch=["<b>Halves the sum (15 and 15):</b> “The bars are not equal yet. Take the 4 away first.”",
               "<b>Counts 2 parts for “double”:</b> “Count every box: 1 for p and 2 for q. How many?”"],
    talk="Partner A reads the sum and the clue. Partner B points to the longer bar and the extra part. Then both say the steps.",
    wedo_watch=["<b>Adds the difference to the sum:</b> “Point to the extra part. Do we take it off or add it?”",
                "<b>Agrees with Khadija:</b> “Is a 6 more than b? Check: 20 − 20 = 0.”"],
    stuck="Give 2 paper strips. Make 1 longer, cut the extra part off, fold the rest in half.",
    indep="Check every student's first ★ problem within 2 minutes. Read each problem aloud. Multi-step problems have a grid to draw and work on.",
    skip="Protect: sum and difference with a drawn bar (take away, halve, add back). Leave the pens and rulers (★★ 6) and x − y (★★★ 8) until one bar method is secure.",
    exits=["b = 4, a = 9.", "p = 10, q = 20."],
    show="Show 2 bars, sum 30, difference 4. “Where do we cut? What is each unknown? How do you know?”",
    stems="“The sum is ___ and the difference is ___.” “I take away the difference, then halve.” “There are ___ equal parts, so I divide ___ by ___.”",
    support="Paper strips, cubes to build bars, a bar model frame, a multiplication chart.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: sum, difference and unknown.",
                      point="a and b together make 30, and a is 4 longer. Cut the 4 off: the 2 bars are now equal and make 26, so each is 13. The 2 facts together fix both numbers.",
                      ell="Hold up 2 paper strips: “sum” (run a hand over both), “difference” (point to the extra part), “unknown” (point to each bar). Students echo.",
                      student="“The sum is 30. The difference is 4. 30 − 4 = 26. 26 ÷ 2 = 13.” Choral, partner, alone.",
                      tier2="2 paper strips: cut the extra 4 off the longer one, then fold the rest in half.",
                      watch="Students who halve 30 straight away. Response: “Are the bars equal? Take the difference off first.”")

attach(L, {
    "prereq": [
        N("In this problem we halve.", "2 equal parts of 12: each part is 6, because 6 + 6 = 12.", ["Share 12 into 2.", "Each part is 6."],
          "Frame: “12 in 2 equal parts is ___.”", "12 cubes into 2 rows.", "Writing 24 (doubled). Response: “Share, do not double.”",
          tools=[EQ(2, "?", 12)]),
        N("In this problem we read “more than”.", "a is 5 more than b, so the a bar is longer by 5.", ["Read “a is 5 more”.", "Find the longer bar.", "Circle a."],
          "Frame: “a is longer by 5.”", "2 paper strips: which needs the extra piece?", "Circling b (the first letter it reads after “than”). Response: “Who has the 5 more?”"),
        N("In this problem we solve a 2-step equation.", "Subtract 2: 3d = 30. Divide by 3: d = 10.", ["32 − 2 = 30.", "30 ÷ 3 = 10."],
          "Frame: “First I subtract ___. Then I divide by ___.”", "Bar model: d, d, d, 2.", "Writing 11.33 (32 ÷ 3). Response: “Undo the + 2 first.”",
          tools=[BAR(32, ["d", "d", "d", 2])]),
    ],
    "ido": [
        N("In this problem we use a sum and a difference.", "The sum is 30, a is 4 longer. Cut off the 4: 26 for 2 equal bars, 13 each. b = 13, a = 13 + 4 = 17.",
          ["30 − 4 = 26.", "26 ÷ 2 = 13: b = 13.", "13 + 4 = 17: a = 17.", "Check: 13 + 17 = 30."],
          "Frame: “The sum is ___. The difference is ___.”", "Paper strips: cut off the 4, fold the rest.", "Writing 15 and 15. Response: “The bars are not equal yet.”",
          say="“Take the difference away: now the bars are equal.”", tools=[CMPB(17, 13)]),
        N("In this problem we use a sum and a multiple.", "Double p means 2 p parts. 1 + 2 = 3 equal parts make 36: 1 part is 12. p = 12, q = 24.",
          ["Count the parts: 3.", "36 ÷ 3 = 12.", "p = 12, q = 24."], "Frame: “There are ___ equal parts, so I divide by ___.”",
          "Build with 3 cube towers.", "Dividing by 2 (18 and 18). Response: “Count every part. How many?”", tools=[EQ(3, 12, 36)]),
        N("In this problem we compare 2 totals.", "Both rows have 1 apple and 2 bananas. The second has 2 more bananas, and costs QR 4 more. So 2 bananas = QR 4, 1 banana = QR 2, 1 apple = QR 1.",
          ["9 − 5 = 4: the extra 2 bananas.", "4 ÷ 2 = 2: 1 banana.", "5 − 2 − 2 = 1: 1 apple."], "Frame: “The extra ___ cost QR ___.”",
          "Cover the matching parts with a card.", "Dividing QR 9 by 5 items. Response: “What is different between the rows?”",
          tools=[{"k": "coins", "bills": [5, 1, 1, 1, 1]}]),
    ],
    "wedo": [
        N("In this problem we use a sum and a difference.", "d is 4 less, so c is the longer bar. 20 − 4 = 16, 16 ÷ 2 = 8: d = 8, c = 12.",
          ["20 − 4 = 16.", "16 ÷ 2 = 8: d = 8.", "8 + 4 = 12: c = 12."], "Frame: “d is shorter by ___.”", "Paper strips.",
          "Giving c = 8 (wrong bar). Response: “Which bar is longer? That one gets the 4.”", tools=[CMPB(12, 8, "c", "d")]),
        N("In this problem we draw our own bars.", "Draw e longer than f by 13, brace 51. 51 − 13 = 38, 38 ÷ 2 = 19: f = 19, e = 32.",
          ["Draw 2 bars, e longer.", "51 − 13 = 38.", "38 ÷ 2 = 19: f.", "19 + 13 = 32: e."], "Frame: “e is longer by ___.”",
          "Give a bar frame to fill in.", "Writing 64 and 13 (51 + 13). Response: “Take the difference off, do not add it.”", tools=[CMPB(32, 19, "e", "f"), GRID]),
        N("In this problem we choose the value of y.", "x is 3 parts, y is 1 part: 4 equal parts make 16. 16 ÷ 4 = 4.", ["Count the parts: 4.", "16 ÷ 4 = 4.", "Circle a)."],
          "Frame: “There are ___ equal parts.”", "Point to each part as you count.", "Circling 5 (16 ÷ 3). Response: “Count y's part too.”"),
        N("In this problem we check Khadija's answer.", "20 and 20 have no difference, but a must be 6 more. Take 6 off: 34 ÷ 2 = 17. b = 17, a = 23.",
          ["Is 20 six more than 20? No.", "Circle False.", "40 − 6 = 34, 34 ÷ 2 = 17.", "17 + 6 = 23."], "Frame: “Khadija is wrong because ___.”",
          "Draw the 2 bars: are they equal?", "Circling True. Response: “What is the difference between 20 and 20?”", tools=[CMPB(23, 17)]),
    ],
    "youdo": [
        N("In this problem we use a sum and a difference.", "17 − 5 = 12, 12 ÷ 2 = 6: b = 6, a = 11.", ["Take away 5.", "Halve.", "Add 5 back."],
          "Frame: “I take away ___, then halve.”", "Paper strips.", "Writing 8.5 and 8.5. Response: “Take the 5 off first.”",
          tell="“Take the difference away first.”", tools=[CMPB(11, 6)]),
        N("In this problem we use a sum and a multiple.", "Double: 3 equal parts. 24 ÷ 3 = 8: p = 8, q = 16.", ["Count the parts: 3.", "24 ÷ 3 = 8.", "q = 2 × 8."],
          "Frame: “There are ___ equal parts.”", "3 cube towers.", "Writing 12 and 12. Response: “Count every part.”",
          tell="“Count all the equal parts.”", tools=[EQ(3, 8, 24)]),
        N("In this problem we use “half of”.", "s is half of r, so r is 2 parts and s is 1: 3 parts make 18. 1 part = 6: s = 6, r = 12.",
          ["Count the parts: 3.", "18 ÷ 3 = 6.", "s = 6, r = 12."], "Frame: “s is 1 part. r is ___ parts.”", "3 cube towers.",
          "Writing 9 and 9. Response: “Is 9 half of 9?”", tell="“Half of r means r is 2 parts.”", tools=[EQ(3, 6, 18)]),
        N("In this problem we draw our own bars.", "2 bars, one 12 longer, sum 40. 40 − 12 = 28, 28 ÷ 2 = 14: 14 and 26.",
          ["Draw 2 bars.", "40 − 12 = 28.", "28 ÷ 2 = 14.", "14 + 12 = 26."], "Frame: “The sum is ___. The difference is ___.”",
          "Give a 2-bar frame to label.", "Writing 52 and 14 (40 + 12). Response: “Do we take the 12 off or add it?”",
          tell="“Draw the bars before you calculate.”", tools=[CMPB(26, 14, "larger", "smaller"), GRID]),
        N("In this problem we circle all that fit.", "y is double x: 3 and 6 fit, 5 and 10 fit. 4 and 2 is the wrong way around. 7 and 9 is not double.",
          ["For each pair: is y = 2 × x?", "Circle each one that fits."], "Frame: “2 × ___ = ___, so it fits.”", "Check each pair with a multiplication chart.",
          "Circling 4 and 2. Response: “Which letter is double? Read it again.”", tell="“Check every pair. Which letter is double?”"),
        N("In this problem we compare 2 totals.", "Both have 1 pen and 1 ruler. The second has 2 more rulers and costs QR 6 more. 1 ruler = QR 3, so 1 pen = QR 9 − QR 3 = QR 6.",
          ["15 − 9 = 6: 2 rulers.", "6 ÷ 2 = 3: 1 ruler.", "9 − 3 = 6: 1 pen."], "Frame: “The extra ___ cost QR ___.”",
          "Draw both rows of items and cover the matching ones.", "Dividing QR 15 by 4 items. Response: “What is different between the 2 rows?”",
          tell="“Find what is different between the 2 rows.”", tools=[{"k": "coins", "bills": [5, 1, 1, 1, 1]}, GRID]),
        N("In this problem we use a multiple and a difference.", "The bag is 3 parts, the box is 1 part. The bag is heavier by 2 parts = 240 g, so 1 part = 120 g. Box 120 g, bag 360 g, total 480 g.",
          ["Draw box: 1 part. Bag: 3 parts.", "The extra 2 parts = 240 g.", "1 part = 120 g.", "120 + 360 = 480 g."], "Frame: “The extra ___ parts are ___ g.”",
          "Draw the bars and color the extra parts.", "Writing 240 + 720 (240 as 1 part). Response: “How many parts is the difference?”",
          tell="“The difference is more than 1 part.”", tools=[GRID], reveals="Uses a difference with a multiple."),
        N("In this problem we use a sum and a difference with no bars.", "x + y is the sum, x − y the difference. 184 − 56 = 128, 128 ÷ 2 = 64: y = 64, x = 120.",
          ["Draw x longer than y by 56.", "184 − 56 = 128.", "128 ÷ 2 = 64: y.", "64 + 56 = 120: x."], "Frame: “The sum is ___. The difference is ___.”",
          "Draw the 2 bars yourself first.", "Writing 92 and 92. Response: “x − y = 56 tells us x is longer.”",
          tell="“x − y tells you the difference.”", tools=[CMPB(120, 64, "x", "y"), GRID], reveals="Solves without a given bar."),
    ],
    "exit": [
        N("In this problem we use a sum and a difference.", "13 − 5 = 8, 8 ÷ 2 = 4: b = 4, a = 9.", ["Take away 5.", "Halve.", "Add 5 back."], "Read the question aloud.",
          "Read aloud; no prompting.", "Writing 6.5 and 6.5. Note it.", reveals="Sum and difference on a drawn bar."),
        N("In this problem we use a sum and a multiple.", "3 equal parts: 30 ÷ 3 = 10. p = 10, q = 20.", ["Count the parts.", "Divide."], "Read the question aloud.",
          "Read aloud.", "Writing 15 and 15. Note it.", reveals="Sum and multiple (counts the equal parts)."),
    ],
})


# ---------- 26 Nov: visual / concrete support card on every problem + warm-up guides (def-only) ----------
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


def SDs(big_, small_, total, diff, unit=""):
    """sum and difference: 2 cube towers, take the extra off, share the rest equally."""
    sm_ = (total - diff) // 2
    return _S([f"Take {total} cubes. Build 2 towers: {big_} is {diff} taller than {small_}.", f"Take the {diff} extra cubes off {big_}'s tower: {total - diff} cubes are left.",
               f"Share them into 2 equal towers: {sm_} each. Put the {diff} back on {big_}: {sm_ + diff}."],
              [f"Draw 2 bars lined up, {big_} longer by {diff}, brace {total}.", f"Cross out the {diff}. {total - diff} ÷ 2 = {sm_}."],
              f"“The sum is {total}. The difference is {diff}. Make the bars equal, then halve.”", [CMPB(sm_ + diff, sm_, big_, small_), BAR(total, [sm_ + diff, sm_])])


def SMs(one, many, total, n):
    """sum and multiple: n + 1 equal cube towers."""
    p = total // (n + 1)
    return _S([f"Take {total} cubes. {one} is 1 tower; {many} is {n} towers the same size.", f"Share the cubes into {n + 1} equal towers: {p} each."],
              [f"Draw 1 box for {one} and {n} boxes for {many}, brace {total}.", f"{total} ÷ {n + 1} = {p}."],
              f"“Count every equal part: {n + 1}. Divide the sum by {n + 1}.”", [EQ(n + 1, p, total), {"k": "array", "rows": n + 1, "cols": p}])


_add_support(L, {
    "prereq": [
        _S(["Take 12 cubes. Share into 2 rows, one at a time.", "Count one row: 6."], ["Bar of 12 in 2 equal parts."], "“Halving: 2 equal parts.”", [EQ(2, "?", 12)]),
        _S(["Build 2 cube towers: b, and a with 5 more cubes on top.", "The tower with the extra 5 is longer: a."], ["Draw 2 bars; color the extra 5 on a."], "“a has the 5 more, so a is longer.”",
           [CMPB(8, 3)]),
        _S(["Put 32 counters out: 3 cups (d) and 2 loose counters.", "Take the 2 loose counters away: 30.", "Share 30 into the 3 cups: 10 each."], ["Bar: d, d, d and 2 make 32."],
           "“Undo + 2, then share into 3.”", [BAR(32, ["d", "d", "d", 2])]),
    ],
    "ido": [SDs("a", "b", 30, 4), SMs("p", "q", 36, 2),
            _S(["Lay out the 2 shopping rows with picture cards and QR notes: QR 5 and QR 9.", "Cover the matching apple and 2 bananas in both rows.", "The 2 extra bananas cost QR 4: QR 2 each. The apple: QR 1."],
               ["Draw both rows of boxes. Shade the extra 2 bananas."], "“Compare the 2 totals: what is different costs the difference.”",
               [{"k": "coins", "bills": [1, 1, 1, 1], "price": "QR 4"}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "row 2", "value": 9}, {"label": "row 1", "value": 5}], "diff": "?"}])],
    "wedo": [SDs("c", "d", 20, 4), SDs("e", "f", 51, 13), SMs("y", "x", 16, 3),
             _S(["Take 40 cubes. Build 2 towers of 20: is one 6 taller? No.", "Take 6 off and share 34: 17 each. Put 6 back: 23."], ["Draw 2 bars, a longer by 6, brace 40."],
                "“Equal towers have no difference. a must be 6 more.”", [CMPB(23, 17), BAR(40, [23, 17])])],
    "youdo": [SDs("a", "b", 17, 5), SMs("p", "q", 24, 2), SMs("s", "r", 18, 2), SDs("larger", "smaller", 40, 12),
              _S(["Build a tower for x. Build y with 2 towers the same size as x.", "Check each pair: is y 2 towers of x?"], ["Draw x and y bars for each pair: y should be 2 x-bars."],
                 "“Double: y is 2 times x.”", [{"k": "multchart", "col": 2}, EQ(2, 3, 6)]),
              _S(["Lay out the 2 rows with picture cards and QR notes: QR 9 and QR 15.", "Cover the matching pen and ruler in both rows.", "2 extra rulers cost QR 6: QR 3 each. The pen: QR 6."],
                 ["Draw both rows of boxes. Shade the 2 extra rulers."], "“What is different between the rows costs the difference.”",
                 [{"k": "coins", "bills": [5, 1], "price": "QR 6"}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "row 2", "value": 15}, {"label": "row 1", "value": 9}], "diff": "?"}]),
              _S(["Build the box as 1 tower, the bag as 3 towers the same size.", "The bag has 2 more towers: they weigh 240 g, so 1 tower is 120 g.", "4 towers in all: 480 g."],
                 ["Draw box 1 part, bag 3 parts. Brace the 2 extra parts: 240 g."], "“The difference is 2 parts, not 1.”",
                 [{"k": "barmodel", "mode": "compare", "bars": [{"label": "bag", "value": 360}, {"label": "box", "value": 120}], "diff": "?"}, EQ(4, 120, "?")]),
              SDs("x", "y", 184, 56)],
    "exit": [SDs("a", "b", 13, 5), SMs("p", "q", 30, 2)],
})

L["warm4_guides"] = [
    gd(intro="In this box we divide 48 by 6.", steps=["Think: 6 times what is 48?", "6 × 8 = 48.", "Write 8."],
       point="Division undoes multiplication: 48 shared into 6 equal groups is 8 each.", ell="Frame: “48 divided by 6 is ___.”", tier2="Multiplication chart: column 6, find 48.",
       watch="Writing 7 or 9. Response: “Check: 6 × 8 = 48.”", tools=[{"k": "multchart", "col": 6, "hit": [8, 6]}, {"k": "array", "rows": 6, "cols": 8}],
       support=_S(["Take 48 counters. Share into 6 rows.", "Count one row: 8."], ["Draw 48 as 6 rows of 8."], "“How many 6s make 48?”", [{"k": "array", "rows": 6, "cols": 8}])),
    gd(intro="In this box we convert 2 kilometers to meters.", steps=["1 km = 1,000 m.", "2 km = 2 × 1,000 m.", "Write 2,000."],
       point="Each kilometer is 1,000 meters, so 2 kilometers is 2 groups of 1,000.", ell="Frame: “2 kilometers is ___ meters.”", tier2="Conversion table: 1, 2 km.",
       watch="Writing 200 or 20. Response: “1 kilometer is 1,000 meters.”", tools=[{"k": "convert", "pair": "km-m", "rows": [1, 2]}],
       support=_S(["Walk 100 m on the school track 10 times: 1 km.", "2 km is that twice: 2,000 m."], ["Draw 2 bars of 1,000 m."], "“2 kilometers is 2 thousand meters.”",
                  [{"k": "convert", "pair": "km-m", "rows": [1, 2]}, {"k": "barmodel", "mode": "equal", "groups": 2, "each": 1000, "total": "?", "unit": "m", "answer": 2000}])),
    gd(intro="In this box we subtract 2,519 from 6,432.", steps=["Ones: 2 − 9: exchange 1 ten. 12 − 9 = 3.", "Tens: 2 − 1 = 1.", "Hundreds: 4 − 5: exchange 1 thousand. 14 − 5 = 9.", "Thousands: 5 − 2 = 3. Write 3,913."],
       point="When a place does not have enough, we exchange 1 from the next place.", ell="Frame: “6,432 minus 2,519 is ___.”", tier2="Place value counters on a chart.",
       watch="Writing 4,127 (smaller digit from bigger). Response: “2 − 9: do we have enough ones? Exchange.”",
       tools=[{"k": "column", "op": "-", "a": "6,432", "b": "2,519"}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 6432}],
       support=_S(["Show 6,432 with place value counters.", "Exchange where a place does not have enough.", "Take away 2,519."], ["Number line: 2,519 to 2,600 (81), to 6,400 (3,800), to 6,432 (32)."],
                  "“81 + 3,800 + 32 = 3,913.”", [{"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 6432}, {"k": "numberline", "from": 2500, "to": 6500, "step": 100, "labels": [2519, 2600, 6400, 6432], "jumps": [[2519, 2600, "+ 81"], [2600, 6400, "+ 3,800"], [6400, 6432, "+ 32"]]}])),
    gd(intro="In this box we round 4.68 to 1 decimal place.", steps=["The tenths before and after: 4.6 and 4.7.", "Halfway is 4.65.", "4.68 is past halfway: 4.7."],
       point="We round to the closer tenth; the hundredths digit 8 is 5 or more.", ell="Frame: “4.68 is closer to ___.”", tier2="Number line 4.6 to 4.7.",
       watch="Writing 4.6 or 5. Response: “1 decimal place means tenths.”", tools=[{"k": "numberline", "from": 4.6, "to": 4.7, "step": 0.01, "decimals": 2, "labels": [4.6, 4.65, 4.7], "marks": [4.68]}],
       support=_S(["Show 4.68 with place value counters.", "8 hundredths is 5 or more: round up to 4.7."], ["Number line 4.6 to 4.7. Mark 4.68."], "“4.68 is closer to 4.7.”",
                  [{"k": "pvchart", "cols": ["O", "t", "h"], "digits": "4.68"}, {"k": "numberline", "from": 4.6, "to": 4.7, "step": 0.01, "decimals": 2, "labels": [4.6, 4.65, 4.7], "marks": [4.68]}])),
]

# the renderer reads each warm-up box guide from L["warm4"][i]["guide"]
for w, g in zip(L["warm4"], L["warm4_guides"]): w["guide"] = g

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 5 CCSS: Equations with two letters are Grade 6+ (6.EE.B.6-7)."
