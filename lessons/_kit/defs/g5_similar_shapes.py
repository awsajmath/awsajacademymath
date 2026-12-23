"""Grade 5 · Similar shapes.
Sources: WRM Y6 Spring Block 1 (Ratio) Step 7 teaching slides, worksheet, answers, true or false, TA pre-teach and its
Guide D teaching guide (Curriculum Hub). Two shapes are similar when one is an exact enlargement of the other: every
side × the same scale factor, and the angles stay the same (a turned shape can still be similar). Check EVERY pair of
matching (corresponding) sides; × to the bigger shape, ÷ back to the smaller one. No area scaling, no a : b notation.
Pictures are our own: labeled rectangles and right triangles, rectangles on squared paper.
Test formats practised: multiple choice, "circle all that apply", True / False and Yes / No with "Explain", multi-step
problems with their own working grid (multistep=True). Year build yb65."""
from lessons import lines
from defs._yb65 import (N, attach, finish_warm, guide, gd, big, fr, frs, TF, wq, Wm, calc, mc, choices, pick, poly, raw_row,
                        grid_rects, beads, rpair, SHAPE, SHAPE2)
from defs._yb42_g5 import two_rects

RT = lambda rule, ins: {"k": "ruletable", "rule": rule, "inputs": ins}
SH = [{"k": "shapes2d", "shapes": ["rectangle", "right triangle"], "show": ["angles"]}]
MC = lambda col: {"k": "multchart", "col": col, "upTo": 12}
YN = pick("Yes", "No")
SIM = pick("similar", "not similar")


def R2(a, b, k=34, labs=None):
    """two labeled rectangles A and B: a, b = (length, width) in cm, drawn to scale (k px per cm)."""
    return rpair(a, b, k=k, labs=labs)


def rtri(base, height, labs, k=26, fill=SHAPE):
    """a right triangle (base along the bottom, height up the left side): labs = [base, slant side, height]."""
    return poly([(0, height), (base, height), (0, 0)], labs, scale=k, fs=42, fill=fill)


def tri2(a, b, la, lb, k=26):
    return raw_row([rtri(*a, la, k=k), rtri(*b, lb, k=k, fill=SHAPE2)], gap=50)


WARM4 = [
    calc("7 × 12 =", "84", "Multiplication facts", "fluency"),
    Wm(wq("Round 4,650 to the nearest 100.") + big("{B}"), "4,700", "Round 4,650 to the nearest 100.", "Rounding", "last year"),
    Wm(wq("3 angles in a quadrilateral are 90°, 90° and 100°. Find the 4th angle.") + big("{B} °"), "80°",
       "A quadrilateral has angles 90°, 90° and 100°. Find the 4th angle.", "Angles", "last month"),
    dict(calc("1/4 + 2/4 =", "3 quarters", "Add fractions", "last term"), slide="1 quarter + 2 quarters = ___"),
]

L = dict(
    id="G5_Similar_shapes", warm_h=30, check_h=46,
    tools=["ruletable", "grid", "shapes2d", "multchart"],
    grade="Grade 5",
    title="Similar shapes",
    ican="I can tell if 2 shapes are similar and find a missing side.",
    ccss="6.RP.A.3",
    wrm="WRM Year 6 · Spring Block 1 · Step 7",
    prereq=[
        dict(q=wq("A side is 5 cm. Enlarge it by scale factor 2.") + big("{B} cm"), a="10 cm", slide="5 cm, scale factor 2. New length?"),
        dict(q=wq("3 cm becomes 6 cm. Find the scale factor.") + big("3 × {B} = 6"), a="2", slide="3 cm becomes 6 cm. Scale factor?"),
        calc("12 ÷ 4 =", "3", "Divide", "check"),
    ],
    intro=dict(
        vocab=[("similar", "the same shape, a different size: every side × the same number"), ("corresponding", "matching: the sides in the same place"),
               ("scale factor", "the number every side is multiplied by")],
        svg=R2((3, 2), (6, 4)),
        rule="A is 3 cm by 2 cm. B is 6 cm by 4 cm. 3 × 2 = 6 and 2 × 2 = 4. Every side × 2, so A and B are similar.",
        stem="Each side is ___ times the size, so the scale factor is ___. The shapes are similar.",
    ),
    ido=[
        dict(prompt="Are A and B similar? Find the scale factor.", svg=R2((3, 2), (6, 4)), work=fr(SIM) + fr("scale factor {B}"),
             a="similar; 2",
             notes="Match the sides: 3 and 6, 2 and 4. 6 ÷ 3 = 2 and 4 ÷ 2 = 2. The same scale factor on every side: similar."),
        dict(prompt="B is similar to A. Find x.", svg=tri2((4, 3), (8, 6), ["4 cm", "5 cm", "3 cm"], ["8 cm", "x", "6 cm"]),
             work=fr("x = {B} cm"), a="10 cm",
             notes="Find the scale factor from a pair we know: 4 to 8 is × 2. Then x is 5 × 2 = 10 cm.", multistep=True),
        dict(prompt="A is 10 cm long and 6 cm wide. B is similar to A. B is 5 cm long. Find the width of B.",
             svg=R2((10, 6), (5, 3), k=22, labs=[("10 cm", "6 cm"), ("5 cm", "? cm")]), work=fr("{B} cm"), a="3 cm",
             notes="Going to the smaller shape: 10 to 5 is ÷ 2. Do ÷ 2 to the width: 6 ÷ 2 = 3 cm.", multistep=True),
    ],
    wedo=[
        dict(wide=True, prompt="Which rectangle is similar to A? Circle it.", svg=grid_rects([(2, 1, (1, 2), "A"), (4, 2, (5, 2), "B"), (4, 3, (11, 2), "C")], 17, 6, cell=30),
             a="B"),
        dict(prompt="B is turned. Ebtisam says: “A and B cannot be similar.” Circle True or False. Explain.",
             svg=grid_rects([(3, 2, (1, 1), "A"), (4, 6, (6, 1), "B")], 11, 8, cell=26), work=TF + lines(1),
             a="False. 3 × 2 = 6 and 2 × 2 = 4. Every side × 2. Turning does not change it."),
        dict(prompt="A is 4 cm by 2 cm. B is 6 cm by 4 cm. Are they similar? Circle Yes or No. Explain.", svg=R2((4, 2), (6, 4)),
             work=fr(YN) + lines(1), a="No. 2 was added to each side. 4 × 2 = 8, not 6."),
        dict(prompt="Triangle A has sides 2 cm, 3 cm and 4 cm. Which triangle is similar to A? Circle it.",
             work=mc(["4, 6, 8 cm", "4, 5, 6 cm", "3, 4, 5 cm", "3, 6, 8 cm"]), a="a) 4, 6, 8 cm"),
    ],
    youdo=[
        dict(stars=1, prompt="A and B are similar. Find the scale factor.", svg=R2((4, 1), (8, 2)), work=fr("scale factor {B}"), a="2"),
        dict(stars=1, prompt="Are A and B similar? Circle the words.", svg=R2((3, 1), (9, 3), k=26), work=fr(SIM), a="Similar"),
        dict(stars=1, prompt="Are A and B similar? Circle the words.", svg=R2((5, 2), (10, 3), k=24), work=fr(SIM), a="Not similar"),
        dict(stars=2, prompt="A is 4 cm by 2 cm. B is similar to A. The scale factor is 3. Find the sides of B.",
             work=frs("length = {B} cm", "width = {B} cm"), a="12 cm and 6 cm"),
        dict(stars=2, prompt="A is 2 cm by 3 cm. Circle all the rectangles similar to A.", work=choices(["4 cm by 6 cm", "6 cm by 9 cm", "3 cm by 4 cm", "10 cm by 15 cm"]),
             a="4 by 6, 6 by 9 and 10 by 15"),
        dict(stars=2, prompt="B is similar to A. Find y and z.", svg=tri2((8, 6), (4, 3), ["8 cm", "10 cm", "6 cm"], ["y", "z", "3 cm"], k=22),
             work=frs("y = {B} cm", "z = {B} cm"), a="y = 4 cm, z = 5 cm", multistep=True),
        dict(stars=3, prompt="A is 3 cm by 2 cm. B is similar to A. The scale factor is 4. Find the perimeter of B.",
             work=fr("{B} cm"), a="40 cm (B is 12 cm by 8 cm)", multistep=True),
        dict(stars=3, prompt="Are all squares similar? Circle Yes or No. Explain.", work=fr(YN) + fr("Every side is × the {B} number."),
             a="Yes. same"),
    ],
    exit=[
        dict(wide=True, prompt="Triangle A has sides 6 cm, 8 cm and 10 cm. Triangle B has sides 12 cm, 16 cm and 20 cm. Are they similar? Explain.",
             work=fr(YN) + fr("Every side is × {B}"), a="Yes; 2"),
        dict(wide=True, prompt="2 rectangles are similar. The small one is 4 cm wide and 6 cm long. The big one is 12 cm wide. Find its length.",
             work=fr("{B} cm"), a="18 cm (scale factor 3)", multistep=True),
    ],
)
L["student_intro"] = "In this lesson we will find similar shapes. Every side is multiplied by the same number."
finish_warm(L, WARM4, "Give a multiplication chart for box 1, a number line from 4,600 to 4,700 for box 2, a 360° circle for box 3 and fraction bars for box 4.")

L["guide_src"] = "Guide D · WRM Y6 · Spring · Block 1 · Step 7 · Similar shapes"
L["guide_url"] = "https://drive.google.com/file/d/1ABANle-GzCaZczoV1lFS8tzTArjZy3a4/view"
L["guide"] = guide(
    one="2 shapes are similar when one is an exact enlargement of the other: “Each side is ___ times the size, so the scale factor is ___, so the shapes are similar.”",
    dnm="check EVERY pair of corresponding sides, not just one. Similar means × the same number, never + the same number. Turned shapes can be similar.",
    model="A ratio table of corresponding sides: shape A on top, shape B below; the same × on every column.",
    avoid="Area scaling; formal a : b notation; saying a turned shape “cannot be similar”.",
    strands=["multiplication facts (fluency)", "rounding (last year)", "angles (last month)", "add fractions (last term)"],
    checks=["5 cm × 2 = 10 cm.", "3 to 6: × 2.", "12 ÷ 4 = 3."],
    gate="if “multiply every side by the scale factor” is not secure, stay on enlarging. Draw a 2 by 1 rectangle and its × 2 copy on squared paper.",
    vocab=[("similar", "the same shape, a different size: every side × the same number"), ("corresponding", "matching: the sides in the same place"),
           ("scale factor", "the number every side is multiplied by")],
    words=["“What does similar mean in math?”", "“Have ALL the sides been × the same number?”", "“Which sides correspond?”",
           "“Does it matter that the shape is turned?”"],
    routine="Match the corresponding sides, divide to find the scale factor for each pair, check they are all the same, then × or ÷ for a missing side.",
    route=["Recap: enlarging multiplies every side by the scale factor.", "Define similar: one shape is an exact enlargement of the other.",
           "Check every pair of sides; the angles stay the same.", "Find a missing side: × to the big shape.", "÷ back to the small shape.",
           "Then turned shapes: match the corresponding sides first."],
    ido_watch=["<b>Checks 1 side only:</b> “Walk around the shape: is EVERY side × 2?”", "<b>Uses × to go to the smaller shape:</b> “Smaller shape: divide.”"],
    talk="Partner A points to a side; partner B points to the corresponding side and says the scale factor.",
    wedo_watch=["<b>Agrees with Ebtisam (turned):</b> “Turn B. Match the short side to the short side.”", "<b>Says Yes (added 2):</b> “Is 4 to 6 × 2?”"],
    stuck="Give the scale factor and one pair of sides filled in. Ask for the next pair only.",
    indep="Check every student's first ★ problem within 2 minutes. Read each problem aloud. Multi-step problems have a grid to work on.",
    skip="Protect: decide similar or not with the same × on every side. Leave the perimeter (★★★) and the turned shapes until that is secure.",
    exits=["Yes: every side × 2.", "18 cm (scale factor 3)."],
    show="Show Ebtisam's “They face different ways, so they cannot be similar.” “Do you agree? How do you check?”",
    stems="“Each side is ___ times the size.” “The scale factor is ___.” “They are similar because every side is × ___.”",
    support="Squared paper, colored pens for matching sides, a multiplication chart.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: similar, corresponding and scale factor.",
                      point="3 cm goes to 6 cm and 2 cm goes to 4 cm: both × 2. Every side grows by the same number, so B is A made bigger: they are similar.",
                      ell="Point to a side of A, then the matching side of B: “These sides correspond.” Students echo.",
                      student="“Each side is 2 times the size, so the scale factor is 2.” Choral, partner, alone.",
                      tier2="Color the corresponding sides the same color. Make a table: A on top, B below.",
                      watch="Students who say “similar” means “a bit alike”. Response: “In math it means every side × the same number.”")

attach(L, {
    "prereq": [
        N("In this problem we enlarge a side.", "Scale factor 2: 5 × 2 = 10 cm.", ["5 × 2 = 10.", "Write cm."], "Frame: “5 cm × 2 = 10 cm.”",
          "Draw 5 squares, then 10.", "Writing 7 (5 + 2). Response: “Scale factor means ×.”", tools=[RT("× 2", [5])]),
        N("In this problem we find a scale factor.", "3 × what = 6? 2.", ["Count in 3s to 6.", "2 jumps."], "Frame: “3 × 2 = 6.”",
          "Multiplication chart: the 3 column.", "Writing 3 (6 − 3). Response: “Multiply, not subtract.”", tools=[MC(3)]),
        N("In this problem we divide.", "How many 4s in 12? 3.", ["Count in 4s to 12.", "3."], "Frame: “12 ÷ 4 = 3.”", "Multiplication chart.",
          "Writing 8. Response: “How many groups of 4?”", tools=[MC(4)]),
    ],
    "ido": [
        N("In this problem we test 2 rectangles.", "3 to 6 is × 2 and 2 to 4 is × 2. Every side has the same scale factor, so they are similar.",
          ["Match the sides: 3 and 6, 2 and 4.", "6 ÷ 3 = 2. 4 ÷ 2 = 2.", "The same: similar."], "Frame: “Each side is 2 times the size.”",
          "Build A and B on squared paper.", "Checking only the long side. Response: “Check EVERY side.”",
          say="“Have all the sides been × the same number?”", tools=SH),
        N("In this problem we find a missing side.", "4 to 8 is × 2, so the slant side 5 × 2 = 10 cm.", ["Find a known pair: 4 and 8.", "Scale factor 2.", "x = 5 × 2 = 10."],
          "Frame: “The scale factor is 2, so x = 5 × 2.”", "Table: A on top (4, 5, 3), B below (8, x, 6).", "Writing 9 (5 + 4). Response: “× 2, not + 4.”",
          tools=[RT("× 2", [4, 5, 3])]),
        N("In this problem we go to the smaller shape.", "10 to 5 is ÷ 2, so the width 6 ÷ 2 = 3 cm.", ["10 to 5 is ÷ 2.", "6 ÷ 2 = 3."],
          "Frame: “Smaller shape: divide by 2.”", "Table: A on top, B below.", "Writing 12 (× 2). Response: “Is B bigger or smaller?”",
          tools=[RT("÷ 2", [10, 6])]),
    ],
    "wedo": [
        N("In this problem we choose the similar rectangle.", "A is 2 by 1. B is 4 by 2: both × 2. C is 4 by 3: 1 × 2 is not 3.",
          ["Count A: 2 by 1.", "B: 4 by 2. C: 4 by 3.", "Circle B."], "Frame: “B is similar because both sides are × 2.”",
          "Count squares with a finger.", "Choosing C. Response: “Is 1 × 2 = 3?”", tools=[{"k": "grid", "cols": 17, "rows": 6}]),
        N("In this problem we test Ebtisam's idea.", "A is 3 by 2. B is 6 by 4 turned. 3 × 2 = 6 and 2 × 2 = 4: similar.",
          ["Match short with short: 2 and 4.", "Long with long: 3 and 6.", "Both × 2: circle False."], "Frame: “Turning does not change the shape.”",
          "Turn the page so B lies flat.", "Circling True. Response: “Match the corresponding sides.”"),
        N("In this problem we spot adding.", "4 to 6 is + 2 and 2 to 4 is + 2. Similar needs ×: 4 × 2 = 8, not 6.",
          ["4 to 6: × 1 1/2.", "2 to 4: × 2.", "Not the same: No."], "Frame: “They are not similar because ___.”", "Make a table of the sides.",
          "Saying Yes (+ 2 on both). Response: “Same × , not same +.”"),
        N("In this problem we choose the similar triangle.", "2, 3, 4 × 2 is 4, 6, 8.", ["× 2 each side.", "4, 6, 8.", "Circle a)."],
          "Frame: “Every side is × 2.”", "Multiply each side on the grid.", "Circling c) 3, 4, 5 (+ 1). Response: “+ 1 is not ×.”"),
    ],
    "youdo": [
        N("In this problem we find the scale factor.", "4 to 8 and 1 to 2: × 2.", ["8 ÷ 4 = 2.", "2 ÷ 1 = 2."], "Frame: “The scale factor is 2.”",
          "Multiplication chart.", "Writing 4 (8 − 4). Response: “Divide new by old.”", tell="“Check both sides.”"),
        N("In this problem we test 2 rectangles.", "3 to 9 is × 3 and 1 to 3 is × 3: similar.", ["9 ÷ 3 = 3.", "3 ÷ 1 = 3.", "The same: similar."],
          "Frame: “Every side is × 3.”", "Table of sides.", "Checking 1 side only. Response: “Check both.”", tell="“Check EVERY side.”"),
        N("In this problem we test 2 rectangles.", "5 to 10 is × 2, but 2 to 3 is not × 2: not similar.", ["10 ÷ 5 = 2.", "2 × 2 = 4, not 3.", "Not similar."],
          "Frame: “Not similar because ___.”", "Table of sides.", "Saying similar (long side only). Response: “Check the short side too.”",
          tell="“One side is not enough.”"),
        N("In this problem we use a scale factor.", "4 × 3 = 12 cm and 2 × 3 = 6 cm.", ["4 × 3 = 12.", "2 × 3 = 6."], "Frame: “Every side × 3.”",
          "Draw A and B on squared paper.", "Writing 7 and 5 (+ 3). Response: “× 3.”", tell="“Multiply both sides.”", tools=[RT("× 3", [4, 2])]),
        N("In this problem we circle all the similar rectangles.", "2 by 3 × 2 = 4 by 6, × 3 = 6 by 9, × 5 = 10 by 15. 3 by 4 is + 1.",
          ["Test each: same × on both sides?", "Circle all that work."], "Frame: “It is × ___ on both sides.”", "Multiplication chart.",
          "Circling 3 by 4. Response: “Is 2 to 3 the same × as 3 to 4?”", tell="“There may be more than 1.”"),
        N("In this problem we go to the smaller triangle.", "6 to 3 is ÷ 2: y = 8 ÷ 2 = 4, z = 10 ÷ 2 = 5.", ["6 to 3 is ÷ 2.", "y = 4.", "z = 5."],
          "Frame: “Smaller shape: ÷ 2.”", "Table: A on top, B below.", "Writing 16 and 20 (× 2). Response: “Is B smaller?”",
          tell="“Smaller shape: divide.”", tools=[RT("÷ 2", [8, 10, 6])]),
        N("In this problem we find a perimeter.", "B is 12 by 8. Perimeter 12 + 8 + 12 + 8 = 40 cm. A's perimeter 10 × 4 = 40 too.",
          ["B: 3 × 4 = 12, 2 × 4 = 8.", "Add 4 sides: 40 cm."], "Frame: “B is 12 cm by 8 cm.”", "Draw B and label all 4 sides.",
          "Writing 20 (2 sides). Response: “A rectangle has 4 sides.”", tell="“Find B's sides first.”", reveals="Perimeter scales too. Skip if overloaded."),
        N("In this problem we explain.", "All 4 sides of a square are equal and all angles are 90°, so one square × a number makes any other square.",
          ["Sides are all equal.", "Every side × the same number.", "Circle Yes."], "Frame: “Every side is × the same number.”",
          "Draw 2 squares on squared paper.", "Saying No (different sizes). Response: “Similar shapes can be different sizes.”",
          tell="“Similar means same shape, any size.”", reveals="Reasons about all squares."),
    ],
    "exit": [
        N("In this problem we test 2 triangles.", "8 to 16 is × 2 and 10 to 20 is × 2: similar.", ["16 ÷ 8 = 2.", "20 ÷ 10 = 2.", "Yes."],
          "Read the question aloud.", "Read aloud; no prompting.", "Checking 1 side only. Note it.", reveals="Uses the same × on every side."),
        N("In this problem we find a missing side.", "4 to 12 is × 3, so 6 × 3 = 18 cm.", ["12 ÷ 4 = 3.", "6 × 3 = 18."],
          "Read the question aloud.", "Read aloud.", "Writing 14 (+ 8). Note it.", reveals="Finds the scale factor, then scales."),
    ],
})


# ---- 26 Nov additions: support card on every problem, warm-up guides, tools pre-loaded with each problem's numbers ----
from lessons import _gd as _gdl


def SC(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _support(L, cards, warm):
    for sec, lst in cards.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            g = p.get("guide", "")
            kw = getattr(g, "kw", None)
            if kw is not None:
                kw = dict(kw, support=s); kw.setdefault("tools", s["tools"])
                g2 = type(g)(_gdl(**kw)); g2.kw = kw; p["guide"] = g2
            else:
                p["guide"] = ("" if "gtools" in g else _gdl(tools=s["tools"])) + g + _gdl(support=s)
    assert len(warm) == 4
    L["warm4_guides"] = [_gdl(**w) for w in warm]
    for w, g in zip(L["warm4"], L["warm4_guides"]): w["guide"] = g

def _sim(a, b, ans, find=None):
    """a, b: side lists of 2 shapes (matching order)"""
    pairs = ", ".join(f"{x} → {y}" for x, y in zip(a, b))
    return SC([f"Build shape A on squared paper or a geoboard: sides {', '.join(map(str, a))}.", f"Build B next to it: {', '.join(map(str, b))}.", f"Match each side of A to its side in B ({pairs}): is it the same × every time?"],
              [f"Table: A sides {', '.join(map(str, a))}; B sides {', '.join(map(str, b))}.", f"Write × or ÷ between each pair. {ans}"],
              "“Similar means every side is multiplied by the same number. Turning or moving the shape does not change it.”",
              [{"k": "grid", "cols": max(max(a), max(b)) * 2 + 3, "rows": max(max(a), max(b)) + 2}, RT(f"× {b[0] / a[0]:g}", list(a))])
_support(L, {
    "prereq": [SC(["Lay 5 cubes in a line. Make it 2 times as long: 2 rows of 5 end to end: 10."], ["Bar: 5, then 5 + 5 = 10."], "“Scale factor 2: every length doubles.”", [RT("× 2", [5])]),
               SC(["Lay 3 cubes. How many 3-cube sticks make 6? 2."], ["Number line 0 to 6: 2 jumps of 3."], "“The scale factor is what we multiply by.”", [RT("× 2", [3])]),
               SC(["Take 12 counters. Make groups of 4: 3 groups."], ["Array 3 by 4."], "“How many 4s in 12?”", [{"k": "array", "rows": 3, "cols": 4, "showTotal": True}])],
    "ido": [_sim([3, 2], [6, 4], "Both × 2: similar, scale factor 2."), _sim([4, 5, 3], [8, 10, 6], "4 → 8 is × 2, so x = 5 × 2 = 10."), _sim([10, 6], [5, 3], "10 → 5 is ÷ 2, so 6 ÷ 2 = 3.")],
    "wedo": [_sim([2, 1], [4, 2], "B: both × 2. C: 2 → 4 is × 2 but 1 → 3 is × 3: not similar."), _sim([3, 2], [6, 4], "Turn B: 3 → 6 and 2 → 4, both × 2: similar."),
             _sim([4, 2], [6, 4], "4 → 6 is + 2 and 2 → 4 is + 2: adding is not the same ×. 4 × 2 = 8, not 6: not similar."),
             _sim([2, 3, 4], [4, 6, 8], "Only 4, 6, 8 is every side × 2.")],
    "youdo": [_sim([4, 1], [8, 2], "Both × 2: scale factor 2."), _sim([3, 1], [9, 3], "Both × 3: similar."), _sim([5, 2], [10, 3], "5 → 10 is × 2 but 2 → 3 is not: not similar."),
              _sim([4, 2], [12, 6], "Scale factor 3: 4 × 3 = 12, 2 × 3 = 6."), _sim([2, 3], [4, 6], "4 by 6 (× 2), 6 by 9 (× 3), 10 by 15 (× 5) are similar; 3 by 4 is not."),
              _sim([8, 10, 6], [4, 5, 3], "6 → 3 is ÷ 2: y = 8 ÷ 2 = 4, z = 10 ÷ 2 = 5."), _sim([3, 2], [12, 8], "× 4: 12 by 8. Perimeter 12 + 8 + 12 + 8 = 40 cm."),
              SC(["Make squares of 2, 3 and 5 on a geoboard.", "Each one: all 4 sides the same, all angles right angles."], ["Draw 3 squares; write the × from the small one."], "“Every square is an enlargement of every other square.”",
                 [{"k": "shapes2d", "shapes": ["square", "square", "square"]}, RT("× 3", [1, 1, 1, 1])])],
    "exit": [_sim([8, 10], [16, 20], "Both × 2: similar."), _sim([4, 6], [12, 18], "4 → 12 is × 3, so 6 × 3 = 18.")],
}, [
    dict(intro="In this box we multiply 7 by 12.", point="7 × 12 is 7 tens and 7 twos: 70 + 14 = 84.", steps=["7 × 10 = 70.", "7 × 2 = 14.", "70 + 14 = 84."],
         ell="Frame: “7 times 12 is ___.”", tier2="Multiplication chart: the 12 column.", watch="Writing 74. Response: “7 tens and 7 twos.”",
         tools=[{"k": "array", "rows": 7, "cols": 12, "split": 10, "showTotal": True}],
         support=SC(["Make 7 rows of 12 cubes; split each row into 10 and 2."], ["Area model 7 by 10 and 7 by 2: 70 + 14."], "“12 is 10 and 2.”", [{"k": "array", "rows": 7, "cols": 12, "split": 10, "showTotal": True}])),
    dict(intro="In this box we round to the nearest hundred.", point="4,650 is exactly halfway between 4,600 and 4,700. Halfway rounds up: 4,700.", steps=["Ends: 4,600 and 4,700.", "Halfway: 4,650.", "Halfway rounds up."],
         ell="Frame: “4,650 rounds to ___.”", tier2="Number line 4,600 to 4,700.", watch="Writing 4,600. Response: “Halfway rounds up.”",
         tools=[{"k": "numberline", "from": 4600, "to": 4700, "step": 10, "labels": [4600, 4650, 4700], "marks": [4650]}],
         support=SC(["Tape line 4,600 to 4,700 with 10 steps. Stand on 4,650: the middle.", "The rule: halfway goes up."], ["Number line with 4,650 marked in the middle."], "“Halfway rounds up.”",
                    [{"k": "numberline", "from": 4600, "to": 4700, "step": 10, "labels": [4600, 4650, 4700], "marks": [4650]}])),
    dict(intro="In this box we find the 4th angle of a quadrilateral.", point="Angles in a quadrilateral add to 360°: 90 + 90 + 100 = 280; 360 − 280 = 80.", steps=["Add the 3 angles: 280.", "360 − 280 = 80."],
         ell="Frame: “The 4th angle is ___°.”", tier2="A 360° bar.", watch="Using 180. Response: “A quadrilateral is 2 triangles: 360°.”",
         tools=[{"k": "barmodel", "mode": "partwhole", "whole": 360, "parts": [90, 90, 100, "?"]}],
         support=SC(["Tear the 4 corners off a paper quadrilateral; they make a full turn: 360°.", "Put 90, 90 and 100 together; the gap is 80."], ["Bar of 360: 90, 90, 100 and ?."], "“The 4 angles make a full turn.”",
                    [{"k": "barmodel", "mode": "partwhole", "whole": 360, "parts": [90, 90, 100, "?"]}, {"k": "angle", "deg": 80, "protractor": True}])),
    dict(intro="In this box we add quarters.", point="1 quarter and 2 quarters make 3 quarters.", steps=["Both are quarters.", "1 + 2 = 3: 3 quarters."], ell="Frame: “1 quarter and 2 quarters is ___ quarters.”",
         tier2="Fraction strips in quarters.", watch="Writing 3/8. Response: “The parts stay quarters.”", tools=[{"k": "fractionbar", "den": 4, "shaded": 3}],
         support=SC(["Take 1 quarter strip and 2 quarter strips: 3 quarters."], ["Bar in 4 parts: shade 1, then 2 more."], "“We count the parts.”", [{"k": "fractionbar", "den": 4, "shaded": 3}])),
])

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 5 CCSS: Similar shapes are Grade 7-8 (7.G.A.1, 8.G.A.4)."
