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
    Wm(wq("Solve 2x + 3 = 11.") + fr("x = {B}"), "4", "Solve 2x + 3 = 11.", "2-step equations", "last week"),
    Wm(wq("Find 1/10 of 350.") + fr("{B}"), "35", "Find 1/10 of 350.", "Fractions", "last month"),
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
        dict(prompt="a + b = 30. a is 4 more than b. Tiny says: “a = 15 and b = 15.” Circle True or False. Explain.",
             work=TF + frs("b = {B}", "a = {B}"), a="False. The bars are not equal. 30 − 4 = 26, 26 ÷ 2 = 13: b = 13, a = 17."),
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
finish_warm(L, WARM4, "Give a multiplication chart for box 1, cups and counters for box 2, a bar of 10 parts for box 3 and a number line from 4.6 to 4.7 for box 4.")

L["guide_src"] = "Guide D · WRM Y6 · Spring · Block 2 · Step 10 · Solve problems with two unknowns"
L["guide_url"] = "https://drive.google.com/file/d/19GEkVuYkKam_1SVcMyIH_A0QyAzZWkpW/view"
L["guide"] = guide(
    one="2 unknowns can be found from a sum and one relationship (a difference or a multiple) by drawing a bar for each and making the bars equal: “The sum is ___. The difference is ___. Make the bars equal, then divide.”",
    dnm="do not halve the sum while the bars are unequal: take the difference away first. In “a is 5 more than b”, the a bar is the longer one.",
    model="2 bars lined up on the left, the extra part (the difference) in orange, a brace with the sum. Paper strips to cut and fold.",
    avoid="Formal simultaneous equations and elimination on paper; skipping the bar on the harder problems.",
    strands=["division facts (fluency)", "2-step equations (last week)", "fractions of amounts (last month)", "decimals (last term)"],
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
                "<b>Agrees with Tiny:</b> “Is a 4 more than b? Check: 15 − 15 = 0.”"],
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
        N("In this problem we check Tiny's answer.", "15 and 15 have no difference, but a must be 4 more. Take 4 off: 26 ÷ 2 = 13. b = 13, a = 17.",
          ["Is 15 four more than 15? No.", "Circle False.", "30 − 4 = 26, 26 ÷ 2 = 13."], "Frame: “Tiny is wrong because ___.”",
          "Draw the 2 bars: are they equal?", "Circling True. Response: “What is the difference between 15 and 15?”"),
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
        N("In this problem we circle all that fit.", "y is double x: 3 and 6 fit, 5 and 10 fit. 4 and 2 is the wrong way round. 7 and 9 is not double.",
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
