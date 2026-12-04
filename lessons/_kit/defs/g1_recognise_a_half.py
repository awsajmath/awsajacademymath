"""Grade 1 · Recognise a half.
Sources: WRM Y2 Summer Block 1 (Fractions) Step 3 teaching slides (1 out of 2 equal parts is one half; write 1 over 2;
is it a half?; which part is shaded does not matter; draw the missing half), worksheet, answers, true or false, TA
pre-teach and its Guide D teaching guide (Curriculum Hub). Only halves: no quarters taught. CCSS test format added:
"How much is shaded? Circle it." with word choices (one quarter, two quarters, one half, one whole). Fractions are
always stacked (1 over 2). Pictures are our own: shapes split into 2 equal or unequal parts, squared paper to finish a
half, plates of cubes. Year build yb33."""
import svg
from defs._yb18 import (gd, N, attach, finish_warm, guide, vis, big, fr, frs, pick, choices, wq, Wm, calc, W,
                        plates, rect_parts, square_grid, circle_parts, kite2, blank, labeled, nl100)
from defs.k_find_a_half_of_an_object_or_a_shape import other, HOUSE_H, TRI_H
from defs._yb33 import xeq, gurl

YN = choices(["Yes", "No"])
TF = choices(["True", "False"])
FR = vis(xeq([(None, None)], fs=46))          # a stacked fraction to write: box over a bar over box
SHP = lambda name: {"k": "shapes2d", "shape": name, "show": ["symmetry"]}
FB = {"k": "fractionbar", "den": 2, "shaded": 1}

WARM4 = [
    calc("14 − 6 =", "8", "Subtraction", "fluency"),
    Wm(wq("How many equal parts?", square_grid(1, 3, s=120), "{B}"), "3", "How many equal parts?", "Equal parts", "last week"),
    Wm(wq("Circle the greater number.", None, None) + choices(["43", "34"]), "43", "Circle the greater number: 43 or 34.", "Compare", "last month"),
    Wm(wq("What number is the arrow on?", nl100(70), "{B}"), "70", "What number is the arrow on?", "Number line", "last term"),
]

L = dict(
    id="G1_Recognise_a_half", warm_h=30, check_h=46,
    tools=["shapes2d", "fractionbar", "counters", "grid"],
    grade="Grade 1",
    title="Recognize a half",
    slug="g1-recognise-a-half",  # old title "Recognise a half" (UK spelling): the slug keeps the live URL
    ican="I can find and write one half: 1 of 2 equal parts.",
    ccss="1.G.A.3",
    wrm="WRM Year 2 · Summer Block 1 · Step 3",
    prereq=[
        dict(q=wq("Are the 2 parts equal?", rect_parts([1, 1], w=170, h=90), None) + choices(["equal", "unequal"]), a="equal", slide="Are the 2 parts equal?"),
        dict(q=wq("How many equal parts?", circle_parts([180, 180], r=55), "{B}"), a="2", slide="How many equal parts?"),
        dict(q=wq("Share 10 cubes onto 2 plates. How many on each?", W(svg.stack(svg.side_by_side(*[svg.cube(40) for _ in range(5)], gap=8), svg.side_by_side(*[svg.cube(40) for _ in range(5)], gap=8), plates([0, 0], per=3, s=52), gap=10)), "{B}"), a="5", slide="Share 10 cubes onto 2 plates."),
    ],
    intro=dict(
        vocab=[("half", "1 of 2 equal parts"), ("equal parts", "parts that are the same size"), ("whole", "all of the shape")],
        svg=svg.side_by_side(circle_parts([180, 180], shaded=(0,), r=90), xeq([(1, 2)], fs=60), gap=60),
        rule="A half is 1 of 2 equal parts. We write 1 over 2: the 2 is the equal parts, the 1 is the part shaded.",
        stem="1 out of 2 equal parts is one half.",
    ),
    ido=[
        dict(prompt="Is one half shaded? Circle yes or no.", svg=circle_parts([180, 180], shaded=(0,), r=80), work=YN, a="Yes. 1 of 2 equal parts.",
             notes="2 parts. Fold: they match, so they are equal. 1 is shaded: one half."),
        dict(prompt="Write the fraction that is shaded.", svg=rect_parts([1, 1], shaded=(1,), w=220, h=110), work=FR, a="1/2",
             notes="The bottom number is the equal parts: 2. The top number is the parts shaded: 1."),
        dict(prompt="Is one half shaded? Circle yes or no.", svg=rect_parts([1, 2], shaded=(0,), w=220, h=110), work=YN, a="No. The 2 parts are not equal.",
             notes="2 parts, but fold it: they do not match. Unequal parts are not halves."),
    ],
    wedo=[
        dict(prompt="Circle all the shapes that show one half.", svg=labeled([rect_parts([1, 1], shaded=(0,), w=120, h=80),
             rect_parts([1, 1], shaded=(1,), w=120, h=80, vertical=False), circle_parts([120, 120, 120], shaded=(0,), r=45)]), a="A and B",
             notes="A and B: 2 equal parts, 1 shaded. Which part is shaded does not matter. C has 3 parts: not a half."),
        dict(prompt="Color one half of the square.", svg=W(rect_parts([1, 1], w=150, h=150)), a="color 1 of the 2 parts",
             notes="2 equal parts. Color 1 of them. Say: “1 out of 2 equal parts is one half.”"),
        dict(prompt="Draw the other half of the house.", svg=other(HOUSE_H, 8, 7, 4), a="a matching half on the right of the red line",
             notes="The red line is the fold. Count squares from the line: the other half is the same on the other side."),
        dict(prompt="Tiny says: “I shaded the bigger half.” Circle True or False.", svg=rect_parts([3, 2], shaded=(0,), w=220, h=100),
             work=TF, a="False. Halves are equal. There is no bigger half."),
    ],
    youdo=[
        dict(stars=1, prompt="Is one half shaded? Circle yes or no.", svg=kite2(shaded=(0,), w=120, h=170), work=YN, a="Yes"),
        dict(stars=1, prompt="Color one half of the circle.", svg=W(circle_parts([180, 180], r=75)), a="color 1 of the 2 parts"),
        dict(stars=1, prompt="Write the fraction that is shaded.", svg=rect_parts([1, 1], shaded=(0,), w=200, h=100, vertical=False), work=FR, a="1/2"),
        dict(stars=2, prompt="How much is shaded? Circle it.", svg=circle_parts([180, 180], shaded=(1,), r=70),
             work=choices(["one quarter", "two quarters", "one half", "one whole"]), a="one half"),
        dict(stars=2, prompt="Is one half shaded? Circle yes or no.", svg=circle_parts([120, 120, 120], shaded=(0,), r=95), work=YN,
             a="No. There are 3 parts, not 2 equal parts."),
        dict(stars=2, prompt="Draw 1 line. Split the rectangle in half.", svg=blank("rect", s=100), a="1 line through the middle"),
        dict(stars=3, prompt="Draw the other half of the triangle.", svg=other(TRI_H, 8, 7, 4), a="a matching half on the right of the red line"),
        dict(stars=3, prompt="There are 8 cubes. Share them onto 2 plates. How many is one half?", svg=W(svg.stack(svg.side_by_side(*[svg.cube(30) for _ in range(8)], gap=8), plates([0, 0], per=3, s=52), gap=14)), work=fr("One half of 8 is {B}."),
             a="4"),
    ],
    exit=[
        dict(prompt="Split the square in half. Shade 1 part. Write the fraction.", svg=blank("square", s=90), work=FR, wide=True, a="1/2"),
        dict(prompt="Is one half shaded? Explain.", svg=rect_parts([1, 3], shaded=(0,), w=200, h=100), work=YN + fr("The parts are {B}."),
             a="No. The parts are not equal (unequal)."),
    ],
)

L["student_intro"] = "In this lesson we will find one half: 1 of 2 equal parts. We write it 1 over 2."
finish_warm(L, WARM4, "Give counters for box 1, a paper strip to fold for box 2 and a hundred square for boxes 3 and 4.")

L["guide_src"] = "Guide D · WRM Y2 · Summer · Block 1 · Step 3 · Recognize a half"
L["guide_url"] = gurl("G1", 8, 3)
L["guide"] = guide(
    one="One half is 1 of 2 equal parts of a whole, written 1 over 2 (the 2 is the equal parts, the 1 is the part shaded): “1 out of 2 equal parts is one half.”",
    dnm="the 2 parts must be equal. There is no “bigger half”. Which part is shaded does not matter. 3 parts is never halves.",
    model="Whole shape, fold into 2 equal parts, shade 1, write 1 over 2 (the bar means the whole is split).",
    avoid="Quarters and thirds as teaching (only in the test-format choices). The words numerator and denominator in every answer.",
    strands=["subtraction facts (fluency)", "equal parts (last week)", "compare (last month)", "number line (last term)"],
    checks=["Equal or unequal: 2 equal parts.", "How many equal parts: 2.", "Share 10 cubes onto 2 plates: 5."],
    gate="if students judge halves by looks or accept unequal parts, stop. Re-teach equal parts with the fold test before writing 1 over 2.",
    vocab=[("half", "1 of 2 equal parts"), ("equal parts", "parts that are the same size"), ("whole", "all of the shape")],
    words=["“Are the 2 parts equal? How do you know?”", "“How many equal parts? How many shaded?”", "“1 out of 2 equal parts is one half.”",
           "“Does it matter which part is shaded?”"],
    routine="Fold, check equal, shade 1, say the stem, write 1 over 2. Choral, partner, alone.",
    route=["A circle in 2 equal parts, 1 shaded: one half.", "Write 1 over 2: 2 equal parts, 1 shaded.", "2 unequal parts: not a half."],
    ido_watch=["<b>Calling unequal parts a half</b>: “Fold it. Do the parts match?”", "<b>Writing 2 over 1</b>: “The bottom says how many equal parts.”"],
    talk="Partner A says “equal” or “unequal”; partner B says “half” or “not a half” and why. Stem: “1 out of 2 equal parts is one half.”",
    wedo_watch=["<b>Agreeing with Tiny</b>: “Can a half be bigger? Fold it.”", "<b>Circling C</b>: “How many parts? Are halves 3 parts?”"],
    stuck="Forced choice: “Are the parts equal: yes or no?” Then: “How many parts are shaded?”",
    indep="Check every student's first ★ problem within 2 minutes. Paper shapes to fold, a ruler and cubes ready.",
    skip="Protect: is it a half? and write 1 over 2. Leave the triangle and the cubes (★★★) for later.",
    exits=["Split a square, shade 1 part, write 1 over 2. Shows: makes and writes a half.",
           "2 unequal parts: not a half, because the parts are not equal. Shows: judges by equal parts and explains."],
    show="Show a rectangle in 2 unequal parts: “Is one half shaded? How do you know?” (No: the parts are not equal.)",
    stems="“1 out of 2 equal parts is one half.” · “It is not a half because the parts are not equal.”",
    support="Paper shapes to fold, colored pencils, a ruler, cubes and 2 plates.",
)
L["learn_guide"] = gd(intro="In this lesson we will find one half: 1 of 2 equal parts. We write it 1 over 2.",
    point="A half is 1 of 2 EQUAL parts: fold the circle and the 2 parts match. The 2 in 1 over 2 says the whole is split into 2 equal parts; the 1 says 1 part is shaded.",
    ell="Pre-teach half, equal parts, whole. Fold a paper circle as you say “2 equal parts”. Point to the 2, then to the 1.",
    student="“1 out of 2 equal parts is one half.” Choral, partner, alone.",
    tier2="Fold a paper circle, open it, shade 1 part; cut along the fold and stack the parts: they match.",
    watch="Students who say “the bigger half”. Response: “Halves are equal. Fold and check.”")

attach(L, {
    "prereq": [
        N("In this problem we check if the 2 parts are equal.", "Equal parts are the same size: fold and they match.",
          ["Look at the 2 parts.", "Fold in your head: do they match?", "Circle equal."], "Frame: “The parts are equal.”", "Fold a paper rectangle.",
          "Circling unequal. Response: “Is one part bigger?”", tools=[SHP("rectangle")]),
        N("In this problem we count the equal parts.", "The circle is split into 2 equal parts.", ["Touch each part.", "Count: 2.", "Write 2."],
          "Frame: “There are 2 equal parts.”", "Fold a paper circle.", "Writing 1. Response: “Count all the parts.”", tools=[SHP("circle")]),
        N("In this problem we share 10 cubes onto 2 plates.", "Sharing equally: 1 for this plate, 1 for that plate. Each gets 5.",
          ["Draw 1 cube on each plate.", "Keep going to 10.", "Count 1 plate: 5."], "Frame: “Each plate has 5.”", "Real cubes and 2 plates.",
          "Unequal plates. Response: “Do both plates have the same?”", tools=[{"k": "counters", "n": 10, "rows": 5}],
          stuck="Gate: if equal parts is shaky, run the instructional assistant pre-teach (share 10 cubes onto 2 plates) first."),
    ],
    "ido": [
        N("In this problem we check if one half is shaded.", "2 equal parts and 1 shaded: one half.", ["Count the parts: 2.", "Are they equal? Yes.", "1 shaded: circle Yes."],
          "Frame: “1 out of 2 equal parts is one half.”", "Fold a paper circle.", "Saying no because the line goes up and down. Response: “Are the parts equal?”",
          tools=[SHP("circle"), FB], say="“2 equal parts. 1 is shaded. One half.”"),
        N("In this problem we write the fraction.", "Write 1 over 2: the bottom is the equal parts (2), the top is the parts shaded (1).",
          ["Count the equal parts: 2. Write 2 at the bottom.", "Count the shaded parts: 1. Write 1 on top."], "Frame: “2 equal parts. 1 shaded. 1 over 2.”",
          "Point to the bar: it means split.", "Writing 2 over 1. Response: “Which number is the equal parts?”", tools=[FB], say="“The bottom number is how many equal parts.”"),
        N("In this problem we check unequal parts.", "2 parts that are not equal are not halves.", ["Count the parts: 2.", "Are they equal? No.", "Circle No."],
          "Frame: “It is not a half because the parts are not equal.”", "Cut and stack the 2 paper parts.", "Saying yes because there are 2 parts. Response: “Fold it. Do they match?”",
          tools=[SHP("rectangle")], say="“2 parts, but not equal. Not a half.”"),
    ],
    "wedo": [
        N("In this problem we circle all the halves.", "A and B have 2 equal parts with 1 shaded, either part. C has 3 parts.",
          ["A: 2 equal parts, 1 shaded: yes.", "B: 2 equal parts, 1 shaded: yes.", "C: 3 parts: no.", "Circle A and B."], "Frame: “___ shows one half because ___.”",
          "Paper copies to fold.", "Circling only A. Response: “Does it matter which part is shaded?”", tools=[SHP("rectangle")]),
        N("In this problem we color one half.", "Color 1 of the 2 equal parts.", ["Count the parts: 2.", "Color 1."], "Frame: “I color 1 of the 2 equal parts.”",
          "Fold a paper square.", "Coloring both. Response: “A half is 1 part.”", tools=[SHP("square")]),
        N("In this problem we draw the other half.", "The red line is the fold: the other half is the same, flipped.",
          ["Find the red line.", "Count squares from the line to each corner.", "Draw the same on the other side."], "Frame: “The other half is the same.”",
          "A mirror on the red line.", "A different shape. Response: “Count the squares from the line.”", tools=[{"k": "grid"}]),
        N("In this problem Tiny says “the bigger half”.", "Halves are always equal. Unequal parts are not halves.", ["Look at the 2 parts.", "One is bigger.", "Circle False."],
          "Thumbs down for false. Frame: “Halves are equal.”", "Fold the paper copy.", "Agreeing with Tiny. Response: “Can one half be bigger?”", tools=[SHP("rectangle")]),
    ],
    "youdo": [
        N("In this problem we check the kite.", "The line splits the kite into 2 equal parts; 1 is shaded.", ["1. Count the parts: 2.", "2. Equal? Yes.", "3. Circle Yes."],
          "Frame: “1 out of 2 equal parts is one half.”", "Fold a paper kite.", "Saying no (it looks different). Response: “Fold it.”", tell="“Check: are the parts equal?”",
          tools=[SHP("kite")]),
        N("In this problem we color one half of the circle.", "Color 1 of the 2 equal parts.", ["1. Count 2 equal parts.", "2. Color 1."],
          "Frame: “I color 1 part.”", "Fold a paper circle.", "Coloring both. Response: “Just 1 part.”", tell="“Color just 1 part.”", tools=[SHP("circle")]),
        N("In this problem we write the fraction.", "2 equal parts, 1 shaded: 1 over 2.", ["1. Count the equal parts: 2 at the bottom.", "2. Count the shaded: 1 on top."],
          "Frame: “1 over 2.”", "Point to each part as you count.", "Writing 2 over 1. Response: “The bottom is the equal parts.”", tell="“Bottom: equal parts. Top: shaded.”",
          tools=[FB]),
        N("In this problem we circle how much is shaded.", "★★ 2 equal parts, 1 shaded: one half. This is the assessment format with words.",
          ["1. Count the equal parts: 2.", "2. Count the shaded: 1.", "3. Circle one half."], "Read each choice aloud and point.", "Forced choice: “one half or one whole?”",
          "Circling one whole. Response: “Is all of it shaded?”", tell="“Read every choice.”", tools=[SHP("circle"), FB]),
        N("In this problem we check 3 parts.", "★★ 3 parts is not halves: a half is 1 of 2 equal parts.", ["1. Count the parts: 3.", "2. Halves need 2.", "3. Circle No."],
          "Frame: “It is not a half because there are 3 parts.”", "Fold a paper circle in half: 2 parts.", "Circling Yes. Response: “How many parts for halves?”",
          tell="“Count the parts first.”", tools=[SHP("circle")]),
        N("In this problem we split a rectangle in half.", "★★ 1 line through the middle makes 2 equal parts.", ["1. Find the middle.", "2. Draw 1 line.", "3. Check: equal?"],
          "Frame: “2 equal parts.”", "Fold a paper rectangle; draw on the fold.", "A line off the middle. Response: “Fold to check.”", tell="“Use a ruler. Go through the middle.”",
          tools=[SHP("rectangle")]),
        N("In this problem we draw the other half of the triangle.", "★★★ The other half matches the first, on the other side of the red line.",
          ["1. Find the red line.", "2. Count squares to the corner.", "3. Draw the same on the right."], "Frame: “The halves match.”", "A mirror on the line.",
          "A slanted side on the wrong side. Response: “Count the squares.”", tell="“Count squares from the red line.”", tools=[{"k": "grid"}],
          reveals="Makes a half. Skip if overloaded."),
        N("In this problem we find one half of 8 cubes.", "★★★ Share 8 onto 2 plates equally: 4 each, so one half of 8 is 4.",
          ["1. Draw 1 cube on each plate.", "2. Keep going to 8.", "3. Count 1 plate: 4."], "Frame: “One half of 8 is 4.”", "8 real cubes and 2 plates.",
          "Writing 8. Response: “How many on 1 plate?”", tell="“Share 1 at a time.”", tools=[{"k": "counters", "n": 8, "rows": 4}],
          reveals="Half of a set. Skip if overloaded."),
    ],
    "exit": [
        N("In this problem we make and write a half.", "2 equal parts, shade 1, write 1 over 2.", ["Draw 1 line through the middle.", "Shade 1 part.", "Write 1 over 2."],
          "Read it aloud.", "Read aloud; allow a paper square.", "2 over 1 or unequal parts. Note it for tomorrow.", tools=[SHP("square"), FB], reveals="Makes and writes a half."),
        N("In this problem we check and explain.", "The parts are not equal, so it is not a half.", ["Look at the parts.", "Not equal: circle No.", "Write: not equal."],
          "Read it aloud. Frame: “The parts are ___.”", "Read aloud.", "Circling Yes. Note it for tomorrow.", tools=[SHP("rectangle")],
          reveals="Judges by equal parts and explains (assessment format: explain)."),
    ],
})


# ---- 27 Nov (content gaps): Visual / concrete support on every problem, warm-up box notes
from defs._gapg1 import S, add_support, warm_guides, W, TF, NL, BUN, HUND, CMP, EQG, CNT, FB, SH2  # noqa: E402
_SY = lambda s: SH2(s, show=["symmetry"])


def _fold(shape, ok, say=None, tools=None):
    """is 1 half shaded? fold it: do the 2 parts match?"""
    return S([f"Cut out a paper {shape} like the picture.", "Fold it on the line.", ("The 2 parts match exactly: equal." if ok else "The 2 parts do not match: not equal.")],
             ["Count the parts.", "Are there 2 parts? Are they the same size?"],
             say or ("“2 equal parts, 1 shaded: 1 half.”" if ok else "“The parts are not equal. It is not 1 half.”"), tools or [_SY(shape), FB(2, 1)])


add_support(L, {
    "prereq": [
        _fold("rectangle", True, "“The 2 parts match. They are equal.”"),
        S(["Cut a paper circle in 2 equal parts.", "Count the parts: 2."], ["Number each part: 1, 2."], "“2 equal parts.”", [_SY("circle"), FB(2, 0)]),
        S(["Share 10 cubes onto 2 plates: 1 for you, 1 for you.", "Count 1 plate: 5."], ["Draw 2 circles.", "Deal 10 dots: 5 each."], "“10 shared onto 2 plates: 5 each.”", [EQG(2, 5, total=10), CNT(10, rows=5)]),
    ],
    "ido": [
        _fold("circle", True),
        S(["Fold a paper strip in half.", "Color 1 part.", "1 of 2 equal parts: 1 half."], ["Draw a bar in 2 equal parts.", "Shade 1. Write 1 over 2."], "“1 part of 2 equal parts: 1 half.”", [FB(2, 1)]),
        _fold("rectangle", False),
    ],
    "wedo": [
        S(["Cut out paper copies of the shapes.", "Fold each one on the line.", "Parts match and 1 is shaded? That shows 1 half."], ["Look at each shape.", "2 equal parts? 1 shaded? Circle it."],
          "“1 half: 2 equal parts, 1 shaded.”", [_SY("rectangle"), FB(2, 1)]),
        S(["Fold a paper square on the line.", "The parts match.", "Color 1 part."], ["Draw the line.", "Shade 1 side."], "“Color 1 of the 2 equal parts.”", [_SY("square"), FB(2, 1)]),
        S(["Put a small mirror on the red line.", "Look: the mirror shows the other half.", "Draw what you see."], ["Count the squares on the left of the line.", "Draw the same on the right."],
          "“Both halves match.”", [{"k": "grid", "cols": 10, "rows": 8}, _SY("square")]),
        S(["Fold a paper rectangle in half.", "Lay the 2 halves on top of each other.", "They are the same size."], ["Draw 2 equal parts.", "Both parts are the same."],
          "“Halves are equal. There is no bigger half.”", [_SY("rectangle"), FB(2, 1)]),
    ],
    "youdo": [
        _fold("kite", True),
        S(["Fold a paper circle in half.", "Color 1 part."], ["Draw the line across the middle.", "Shade 1 side."], "“Color 1 of the 2 equal parts.”", [_SY("circle"), FB(2, 1)]),
        S(["Fold a paper strip in half.", "Color 1 part: 1 half."], ["Count the equal parts: 2. Shaded: 1."], "“1 of 2 equal parts: 1 half.”", [FB(2, 1)]),
        S(["Fold a paper circle like the picture.", "2 equal parts. 1 is shaded."], ["Count the parts: 2.", "Shaded: 1. It is 1 half."], "“1 of 2 equal parts: one half.”", [_SY("circle"), FB(2, 1)]),
        _fold("circle", False, "“3 parts, not 2. It is not 1 half.”", [_SY("circle"), FB(3, 1)]),
        S(["Fold a paper rectangle so the ends meet.", "Open it. Draw on the fold."], ["Draw a line through the middle.", "Check: both parts are the same size."], "“1 line through the middle: 2 halves.”",
          [_SY("rectangle"), FB(2, 1)]),
        S(["Put a small mirror on the red line.", "Look: the mirror shows the other half.", "Draw what you see."], ["Count the squares on the left of the line.", "Draw the same on the right."],
          "“The other half matches.”", [{"k": "grid", "cols": 10, "rows": 8}, _SY("triangle")]),
        S(["Share 8 cubes onto 2 plates.", "Count 1 plate: 4."], ["Draw 2 circles.", "Deal 8 dots: 4 each."], "“1 half of 8 is 4.”", [EQG(2, 4, total=8), CNT(8, rows=4)]),
    ],
    "exit": [
        S(["Fold a paper square in half.", "Color 1 part.", "1 of 2 equal parts: 1 half."], ["Draw a line through the middle.", "Shade 1 side."], "“1 of 2 equal parts: 1 half.”", [_SY("square"), FB(2, 1)]),
        _fold("rectangle", False),
    ],
})

warm_guides(L, [
    W("In this box we take 6 from 14.", ["Show 14: a full ten frame and 4.", "Take away 4 to get to 10.", "Take away 2 more: 8."], "14 − 6: take 4 to get to 10, then 2 more.",
      "Frame: “14 − 6 = ___.”", "Use two ten frames.", "Writing 20 (added). Response: “Take away means fewer.”", [TF(10, 4), NL(0, 20, [14, 10, "−4"], [10, 8, "−2"])],
      S(["Put 14 counters on two ten frames.", "Take 4 off the small frame, then 2 off the full one.", "Count: 8."], ["Draw a number line 0 to 20.", "Jump back 4 to 10, then 2 to 8."],
        "“6 is 4 and 2. Back to 10, then 2 more.”", [TF(10, 4), NL(0, 20, [14, 10, "−4"], [10, 8, "−2"])])),
    W("In this box we count equal parts.", ["Look at the square.", "Count the parts: 3.", "They are the same size: 3 equal parts."], "Equal parts are the same size.",
      "Frame: “There are ___ equal parts.”", "Fold a paper strip into 3.", "Counting the lines (2). Response: “Count the spaces, not the lines.”", [FB(3, 0)],
      S(["Fold a paper strip into 3 equal parts.", "Count the parts: 3."], ["Number each part: 1, 2, 3."], "“Count the parts: 3.”", [FB(3, 0)])),
    W("In this box we compare 43 and 34.", ["Look at the tens first.", "43 has 4 tens. 34 has 3 tens.", "Circle 43."], "Compare the tens first.",
      "Frame: “43 is greater than 34.”", "Build both with rods and cubes.", "Circling 34. Response: “Which has more tens?”", [CMP(43, 34), BUN(43), BUN(34)],
      S(["Build 43 and 34 with rods and cubes.", "43 has 1 more rod."], ["Find both on a hundred square.", "43 comes later: it is greater."], "“More tens means greater.”", [BUN(43), HUND([34, 43])])),
    W("In this box we read a number line.", ["The line counts in 10s: 0, 10, 20 ...", "Follow the arrow down to a mark.", "Read the number: 70."], "This number line counts in 10s.",
      "Frame: “The arrow is on ___.”", "Put a finger on the arrow. Go straight down.", "Writing 60 or 80. Response: “Go straight down from the arrow.”", [NL(0, 100, step=10, marks=[70])],
      S(["Make a floor number line: 0, 10, 20 ... 100.", "Walk in 10s. Stop at 70."], ["Draw 7 sticks of 10.", "Count in 10s: 10, 20 ... 70."], "“Count in 10s to the arrow: 70.”", [NL(0, 100, step=10, marks=[70])])),
])


# ---- 27 Nov (best tools, G1 wave): every problem's 2-3 best tools, ranked (lesson model first), pre-loaded with its
# values, and each Visual / concrete support card's concrete + visual tool (handoff/team/BESTTOOLS.md). Keep this LAST.
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "tenframe", "count": 10, "frames": 2, "count2": 4}, {"k": "numberline", "from": 0, "to": 20, "jumps": [[14, 10, "−4"], [10, 8, "−2"]]}, {"k": "partwhole", "whole": 14, "parts": [6, "?"], "answer": 8}],
        [{"k": "fractionbar", "den": 3, "shaded": 0}, {"k": "partition", "shape": "rectangle", "parts": 3}, {"k": "paperfold", "shape": "strip", "parts": 3}],
        [{"k": "compare", "a": 43, "b": 34}, {"k": "bundles", "tens": 4, "ones": 3}, {"k": "hundred", "shade": [34, 43]}],
        [{"k": "numberline", "from": 0, "to": 100, "step": 10, "marks": [70]}, {"k": "bundles", "tens": 7, "ones": 0}, {"k": "hundred", "end": 100, "shade": [70]}],
    ],
    "prereq": [
        [{"k": "partition", "shape": "rectangle", "parts": 2, "shade": 1}, {"k": "fractionbar", "den": 2, "shaded": 1}, {"k": "paperfold", "shape": "strip", "parts": 2, "shade": 1}],
        [{"k": "partition", "shape": "rectangle", "parts": 2}, {"k": "fractionbar", "den": 2, "shaded": 0}, {"k": "paperfold", "shape": "strip", "parts": 2}],
        [{"k": "counters", "n": 10, "rows": 5}, {"k": "sharemat", "total": 10, "groups": 2, "mode": "share"}, {"k": "equalgroups", "groups": 2, "each": 5, "total": 10}],
    ],
    "ido": [
        [{"k": "partition", "shape": "rectangle", "parts": 2, "shade": 1}, {"k": "fractionbar", "den": 2, "shaded": 1}, {"k": "paperfold", "shape": "strip", "parts": 2, "shade": 1}],
        [{"k": "partition", "shape": "rectangle", "parts": 2, "shade": 1}, {"k": "fractionbar", "den": 2, "shaded": 1}, {"k": "paperfold", "shape": "strip", "parts": 2, "shade": 1}],
        [{"k": "partition", "shape": "rectangle", "parts": 2, "shade": 1}, {"k": "fractionbar", "den": 2, "shaded": 1}, {"k": "paperfold", "shape": "strip", "parts": 2, "shade": 1}],
    ],
    "wedo": [
        [{"k": "partition", "shape": "rectangle", "parts": 2, "shade": 1}, {"k": "fractionbar", "den": 2, "shaded": 1}, {"k": "paperfold", "shape": "strip", "parts": 2, "shade": 1}],
        [{"k": "partition", "shape": "rectangle", "parts": 2, "shade": 1}, {"k": "fractionbar", "den": 2, "shaded": 1}, {"k": "paperfold", "shape": "strip", "parts": 2, "shade": 1}],
        [{"k": "shapes2d", "shapes": ["square"], "show": ["symmetry"]}, {"k": "grid"}, {"k": "symmetry", "line": "vertical", "shape": "house", "complete": True}],
        [{"k": "partition", "shape": "rectangle", "parts": 2, "shade": 1}, {"k": "fractionbar", "den": 2, "shaded": 1}, {"k": "paperfold", "shape": "strip", "parts": 2, "shade": 1}],
    ],
    "youdo": [
        [{"k": "partition", "shape": "rectangle", "parts": 2, "shade": 1}, {"k": "fractionbar", "den": 2, "shaded": 1}, {"k": "paperfold", "shape": "strip", "parts": 2, "shade": 1}],
        [{"k": "partition", "shape": "rectangle", "parts": 2, "shade": 1}, {"k": "fractionbar", "den": 2, "shaded": 1}, {"k": "paperfold", "shape": "strip", "parts": 2, "shade": 1}],
        [{"k": "partition", "shape": "rectangle", "parts": 2, "shade": 1}, {"k": "fractionbar", "den": 2, "shaded": 1}, {"k": "paperfold", "shape": "strip", "parts": 2, "shade": 1}],
        [{"k": "partition", "shape": "rectangle", "parts": 2, "shade": 1}, {"k": "fractionbar", "den": 2, "shaded": 1}, {"k": "paperfold", "shape": "strip", "parts": 2, "shade": 1}],
        [{"k": "partition", "shape": "rectangle", "parts": 3, "shade": 1}, {"k": "fractionbar", "den": 3, "shaded": 1}, {"k": "paperfold", "shape": "strip", "parts": 3, "shade": 1}],
        [{"k": "partition", "shape": "rectangle", "parts": 2, "shade": 1}, {"k": "fractionbar", "den": 2, "shaded": 1}, {"k": "paperfold", "shape": "strip", "parts": 2, "shade": 1}],
        [{"k": "shapes2d", "shapes": ["triangle"], "show": ["symmetry"]}, {"k": "grid"}, {"k": "symmetry", "line": "vertical", "shape": "triangle", "complete": True}],
        [{"k": "counters", "n": 8, "rows": 4}, {"k": "sharemat", "total": 8, "groups": 2, "mode": "share"}, {"k": "equalgroups", "groups": 2, "each": 4, "total": 8}],
    ],
    "exit": [
        [{"k": "partition", "shape": "rectangle", "parts": 2, "shade": 1}, {"k": "fractionbar", "den": 2, "shaded": 1}, {"k": "paperfold", "shape": "strip", "parts": 2, "shade": 1}],
        [{"k": "partition", "shape": "rectangle", "parts": 2, "shade": 1}, {"k": "fractionbar", "den": 2, "shaded": 1}, {"k": "paperfold", "shape": "strip", "parts": 2, "shade": 1}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "tenframe", "count": 10, "frames": 2, "count2": 4}, {"k": "numberline", "from": 0, "to": 20, "jumps": [[14, 10, "−4"], [10, 8, "−2"]]}),
        ({"k": "paperfold", "shape": "strip", "parts": 3}, {"k": "fractionbar", "den": 3, "shaded": 0}),
        ({"k": "base10", "a": 43, "b": 34, "op": "show", "cols": ["T", "O"]}, {"k": "hundred", "shade": [34, 43]}),
        ({"k": "numberline", "from": 0, "to": 100, "step": 10, "marks": [70]}, {"k": "bundles", "tens": 7, "ones": 0}),
    ],
    "prereq": [
        ({"k": "paperfold", "shape": "strip", "parts": 2, "shade": 1}, {"k": "fractionbar", "den": 2, "shaded": 1}),
        ({"k": "partition", "shape": "rectangle", "parts": 2}, {"k": "fractionbar", "den": 2, "shaded": 0}),
        ({"k": "sharemat", "total": 10, "groups": 2, "mode": "share"}, {"k": "dotcards", "n": 10, "layout": "scatter"}),
    ],
    "ido": [
        ({"k": "paperfold", "shape": "strip", "parts": 2, "shade": 1}, {"k": "fractionbar", "den": 2, "shaded": 1}),
        ({"k": "paperfold", "shape": "strip", "parts": 2, "shade": 1}, {"k": "fractionbar", "den": 2, "shaded": 1}),
        ({"k": "paperfold", "shape": "strip", "parts": 2, "shade": 1}, {"k": "fractionbar", "den": 2, "shaded": 1}),
    ],
    "wedo": [
        ({"k": "paperfold", "shape": "strip", "parts": 2, "shade": 1}, {"k": "shapes2d", "shapes": ["rectangle"], "show": ["symmetry"]}),
        ({"k": "paperfold", "shape": "strip", "parts": 2, "shade": 1}, {"k": "shapes2d", "shapes": ["square"], "show": ["symmetry"]}),
        ({"k": "grid", "cols": 10, "rows": 8}, {"k": "grid"}),
        ({"k": "paperfold", "shape": "strip", "parts": 2, "shade": 1}, {"k": "fractionbar", "den": 2, "shaded": 1}),
    ],
    "youdo": [
        ({"k": "paperfold", "shape": "strip", "parts": 2, "shade": 1}, {"k": "fractionbar", "den": 2, "shaded": 1}),
        ({"k": "paperfold", "shape": "strip", "parts": 2, "shade": 1}, {"k": "shapes2d", "shapes": ["circle"], "show": ["symmetry"]}),
        ({"k": "paperfold", "shape": "strip", "parts": 2, "shade": 1}, {"k": "fractionbar", "den": 2, "shaded": 1}),
        ({"k": "paperfold", "shape": "strip", "parts": 2, "shade": 1}, {"k": "fractionbar", "den": 2, "shaded": 1}),
        ({"k": "paperfold", "shape": "strip", "parts": 3, "shade": 1}, {"k": "fractionbar", "den": 3, "shaded": 1}),
        ({"k": "paperfold", "shape": "strip", "parts": 2, "shade": 1}, {"k": "fractionbar", "den": 2, "shaded": 1}),
        ({"k": "grid", "cols": 10, "rows": 8}, {"k": "grid"}),
        ({"k": "sharemat", "total": 8, "groups": 2, "mode": "share"}, {"k": "dotcards", "n": 8, "layout": "scatter"}),
    ],
    "exit": [
        ({"k": "paperfold", "shape": "strip", "parts": 2, "shade": 1}, {"k": "shapes2d", "shapes": ["square"], "show": ["symmetry"]}),
        ({"k": "paperfold", "shape": "strip", "parts": 2, "shade": 1}, {"k": "fractionbar", "den": 2, "shaded": 1}),
    ],
})

# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 14 − 6 on your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8', tool={'k': 'tenframe', 'count': 10, 'frames': 2, 'count2': 4}),
        dict(mode='hold_up', card='fingers', prompt='Show how many equal parts on your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3', tool={'k': 'fractionbar', 'den': 3, 'shaded': 0}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[43, 34], answer=43, correct_when='Points to or taps 43: 43', tool={'k': 'compare', 'a': 43, 'b': 34}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[69, 70, 71], answer=70, correct_when='Points to or taps 70: 70', tool={'k': 'numberline', 'from': 0, 'to': 100, 'step': 10, 'marks': [70]}),
    ],
    "prereq": [
        dict(mode='hold_up', card='word', prompt='Show the right word card.', choices=['equal', 'unequal'], answer='equal', correct_when='Shows equal: equal', tool={'k': 'partition', 'shape': 'rectangle', 'parts': 2, 'shade': 1}),
        dict(mode='hold_up', card='fingers', prompt='Show how many equal parts on your fingers or a card.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 (fingers or the 2 card): 2', tool={'k': 'partition', 'shape': 'rectangle', 'parts': 2}),
        dict(mode='hold_up', card='fingers', prompt='Show how many on each on your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'counters', 'n': 10, 'rows': 5}),
    ],
    "ido": [
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is one half shaded?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes: Yes. 1 of 2 equal parts.', tool={'k': 'partition', 'shape': 'rectangle', 'parts': 2, 'shade': 1}),
        dict(mode='tap', card='picture', prompt='Point to the fraction that is shaded.', choices=['1 half', '1 third', '1 quarter'], answer='1 half', correct_when='Points to or taps 1 half: a half', tool={'k': 'partition', 'shape': 'rectangle', 'parts': 2, 'shade': 1}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is one half shaded?', choices=['yes', 'no'], answer='no', correct_when='Shows no: No. The 2 parts are not equal.', tool={'k': 'partition', 'shape': 'rectangle', 'parts': 2, 'shade': 1}),
    ],
    "wedo": [
        dict(mode='point', prompt='Point to all the shapes that show one half.', correct_when='Points to A and B', tool={'k': 'partition', 'shape': 'rectangle', 'parts': 2, 'shade': 1}),
        dict(mode='build', prompt='Use a paper shape to show one half of the square.', correct_when='Builds it: color 1 of the 2 parts', tool={'k': 'partition', 'shape': 'rectangle', 'parts': 2, 'shade': 1}),
        dict(mode='build', prompt='Use shape cards to show the other half of the house.', correct_when='Builds it: a matching half on the right of the red line', tool={'k': 'shapes2d', 'shapes': ['square'], 'show': ['symmetry']}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='false', correct_when='Shows false: False. Halves are equal. There is no bigger half.', tool={'k': 'partition', 'shape': 'rectangle', 'parts': 2, 'shade': 1}),
    ],
    "youdo": [
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is one half shaded?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes: Yes', tool={'k': 'partition', 'shape': 'rectangle', 'parts': 2, 'shade': 1}),
        dict(mode='build', prompt='Use a paper shape to show one half of the circle.', correct_when='Builds it: color 1 of the 2 parts', tool={'k': 'partition', 'shape': 'rectangle', 'parts': 2, 'shade': 1}),
        dict(mode='tap', card='picture', prompt='Point to the fraction that is shaded.', choices=['1 half', '1 third', '1 quarter'], answer='1 half', correct_when='Points to or taps 1 half: a half', tool={'k': 'partition', 'shape': 'rectangle', 'parts': 2, 'shade': 1}),
        dict(mode='tap', card='picture', prompt='Point to the fraction that is shaded.', choices=['1 quarter', '2 quarters', '1 half', '1 whole'], answer='1 half', correct_when='Points to or taps 1 half: one half', tool={'k': 'partition', 'shape': 'rectangle', 'parts': 2, 'shade': 1}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is one half shaded?', choices=['yes', 'no'], answer='no', correct_when='Shows no: No. There are 3 parts, not 2 equal parts.', tool={'k': 'partition', 'shape': 'rectangle', 'parts': 3, 'shade': 1}),
        dict(mode='build', prompt='Fold a paper rectangle in half.', correct_when='Builds it: 1 line through the middle', tool={'k': 'partition', 'shape': 'rectangle', 'parts': 2, 'shade': 1}),
        dict(mode='build', prompt='Use shape cards to show the other half of the triangle.', correct_when='Builds it: a matching half on the right of the red line', tool={'k': 'shapes2d', 'shapes': ['triangle'], 'show': ['symmetry']}),
        dict(mode='hold_up', card='fingers', prompt='Show how many is one half on your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'counters', 'n': 8, 'rows': 4}),
    ],
    "exit": [
        dict(mode='tap', card='picture', prompt='Point to the fraction that is shaded.', choices=['1 half', '1 third', '1 quarter'], answer='1 half', correct_when='Points to or taps 1 half: a half', tool={'k': 'partition', 'shape': 'rectangle', 'parts': 2, 'shade': 1}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is one half shaded?', choices=['yes', 'no'], answer='no', correct_when='Shows no: No. The parts are not equal (unequal).', tool={'k': 'partition', 'shape': 'rectangle', 'parts': 2, 'shade': 1}),
    ],
})
