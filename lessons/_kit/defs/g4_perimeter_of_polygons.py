"""Grade 4 · Perimeter of polygons.
Sources: WRM Y5 Spring Block 4 (Perimeter and area) Step 3 teaching slides, worksheet, answers, TA pre-teach and its
Guide D teaching guide (Curriculum Hub). Perimeter is the distance all the way around a 2D shape: add every side once
(irregular polygons); for a regular polygon multiply one side by the number of sides; work back with a bar model
(perimeter ÷ number of sides = 1 side). No area in this step. CCSS 3.MD.D.8 (as the site lists it); the domain test
items on perimeter are practised: the regular octagon word problem and a labeled rectangle. Multi-step problems get
grid paper. Test formats practised: circle 1 answer (a, b, c), circle all, True / False with Explain why. Year build yb57."""
from defs._yb47 import N, attach, finish_warm, guide, gd, wq, fr, frs, big, calc, Wm, TF, pick
from defs._yb38 import mc
from defs._yb36 import finish
from defs._yb48 import bar_parts as barp
from defs._yb57 import pshape, shape_grid

SH = lambda *names: {"k": "shapes2d", "shapes": list(names)}
G = lambda c, r: {"k": "grid", "cols": c, "rows": r}
RUL = lambda n: {"k": "ruler", "unit": "cm", "length": max(n + 2, 10), "start": 0, "end": n}
P = lambda: fr("Perimeter = {B} cm")

WARM4 = [
    calc("7 × 9 =", "63", "Times tables", "fluency"),
    Wm(wq("Count the lines of symmetry.", pshape("square", 80)) + big("{B}"), "4", "How many lines of symmetry does a square have?", "Symmetry", "last week"),
    dict(q='<p class="big">250 + 350 =</p>', a="600", slide="250 + 350 = ___", strand="Add", when="last month", calc=True),
    dict(q='<p class="big">500 − 125 =</p>', a="375", slide="500 − 125 = ___ (column method)", strand="Subtract 3-digit numbers", when="last term", calc=True),
]

L = dict(
    id="G4_Perimeter_of_polygons", warm_h=30, check_h=46,
    tools=["shapes2d", "grid", "barmodel", "ruler"],
    grade="Grade 4",
    title="Perimeter of polygons",
    ican="I can find the perimeter of any polygon.",
    ccss="3.MD.D.8",
    wrm="WRM Year 5 · Spring Block 4 · Step 3",
    prereq=[
        dict(q=wq("Find the perimeter.", pshape("rectangle", 119, labels=[8, 3, None, None], fs=46)) + big("{B} cm"), a="22", slide="Perimeter of an 8 cm by 3 cm rectangle?"),
        dict(q=wq("Is it regular? Circle.", pshape("hexagon", 60, ticks=True)) + f'<p class="frame">{pick("regular", "irregular")}</p>', a="regular", slide="Is the hexagon regular?"),
        dict(q=big("90 ÷ 5 = {B}"), a="18", slide="90 ÷ 5 = ___", calc=True),
    ],
    intro=dict(
        vocab=[("perimeter", "the distance all the way around a 2D shape"), ("regular", "all sides equal and all angles equal"),
               ("irregular", "the sides are not all equal")],
        svg=pshape("pentagon", 153, ticks=True, labels=[6] + [None] * 4, fs=46),
        rule="Irregular: add every side once. Regular: multiply 1 side by the number of sides.",
        stem="Perimeter is the distance all the way around. I add every side: ___ + ___ + ___ = ___.",
    ),
    ido=[
        dict(prompt="Find the perimeter of the triangle.", svg=pshape("tri_scalene", 119, labels=[9, 7, 5], fs=46), work=P(), a="21",
             notes="Irregular: add every side once. Start at one vertex, check off each side: 5 + 9 + 7 = 21 cm."),
        dict(prompt="A regular octagon has sides of 3 cm. Find the perimeter.", svg=pshape("octagon", 119, ticks=True, labels=[3] + [None] * 7, fs=46), work=P(), a="24",
             notes="Regular: all 8 sides are 3 cm. Adding 3 eight times is 3 × 8 = 24 cm: multiplying is faster."),
    ],
    wedo=[
        dict(prompt="Find the perimeter of the rectangle.", svg=pshape("rectangle", 136, labels=[8, 3, None, None], unit="m", fs=46),
             work=fr("Perimeter = {B} m"), a="22"),
        dict(prompt="A regular pentagon has sides of 7 cm. Find the perimeter.", svg=pshape("pentagon", 119, ticks=True, labels=[7] + [None] * 4, fs=46), work=P(), a="35"),
        dict(prompt="A regular pentagon has a perimeter of 90 cm. How long is 1 side?", svg=barp("90 cm", ["", "", "", "", ""]), work=fr("1 side = {B} cm"), a="18",
             notes="Bar model: 90 cm split into 5 equal parts. 90 ÷ 5 = 18 cm."),
        dict(prompt="Find the perimeter.", svg=pshape("pent_irr", 119, labels=[3.5, 4, 3.5, 5, 6], fs=46), work=True, a="3.5 + 4 + 3.5 + 5 + 6 = 22 cm"),
    ],
    youdo=[
        dict(stars=1, prompt="Find the perimeter of the triangle.", svg=pshape("tri_scalene", 119, labels=[8, 6, 4], fs=46), work=P(), a="18"),
        dict(stars=1, prompt="A regular hexagon has sides of 4 cm. Find the perimeter.", svg=pshape("hexagon", 119, ticks=True, labels=[4] + [None] * 5, fs=46), work=P(), a="24"),
        dict(stars=1, prompt="A square has sides of 6 cm. Find the perimeter.", svg=pshape("square", 119, ticks=True, labels=[6, None, None, None], fs=46), work=P(), a="24"),
        dict(stars=2, prompt="A regular octagon has a perimeter of 56 cm. How long is 1 side?", svg=barp("56 cm", [""] * 8), work=fr("1 side = {B} cm"), a="7"),
        dict(stars=2, prompt="Circle all the shapes where you can multiply 1 side by the number of sides.", wide=True,
             svg=shape_grid(["square", "rectangle", "hexagon", "tri_scalene", "pentagon", "rhombus"], per=6, s=70, cw=190, ticks=True), work="",
             a="A, C, E and F (all sides equal: the square, hexagon, pentagon and rhombus)"),
        dict(stars=2, prompt="A rectangle is 12 cm long and 5 cm wide. What is its perimeter? Circle.", svg=pshape("rectangle", 136, labels=[12, 5, None, None], fs=46),
             work=mc(["17 cm", "34 cm", "60 cm"]), a="b) 34 cm"),
        dict(stars=3, prompt="2 squares with 5 cm sides are joined. Badr says: “The perimeter is 40 cm.” Circle True or False. Explain why.",
             svg=pshape([(0, 0), (2, 0), (2, 1), (0, 1)], 110, labels=[10, 5, 10, 5], fs=46, inner=[((1, 0), (1, 1))]),
             work=True, a="False. 2 sides are inside now. 10 + 5 + 10 + 5 = 30 cm."),
        dict(stars=3, prompt="3 sides of a regular octagon measure 21 cm in all. Find the perimeter of the octagon.", svg=pshape("octagon", 60, ticks=True),
             work=True, a="21 ÷ 3 = 7 cm. 7 × 8 = 56 cm"),
    ],
    exit=[
        dict(wide=True, prompt="A regular pentagon has sides of 5 cm. Find the perimeter.", svg=pshape("pentagon", 102, ticks=True, labels=[5] + [None] * 4, fs=46),
             work=P(), a="25"),
        dict(wide=True, prompt="A triangle has sides of 6 cm, 10 cm and 8 cm. Find the perimeter.", svg=pshape("tri_scalene", 102, labels=[10, 8, 6], fs=46),
             work=P(), a="24"),
    ],
)
L["student_intro"] = "In this lesson we will find the perimeter of polygons. We add every side, or multiply for regular polygons."
finish_warm(L, WARM4, "Times table grid for box 1; a mirror and a paper square for box 2; base 10 blocks for boxes 3 and 4.")

L["guide_src"] = "Guide D · WRM Y5 · Spring · Block 4 · Step 3 · Perimeter of polygons"
L["guide_url"] = "https://drive.google.com/file/d/1qlwYzxQs0xwuqfuVEwXci-2bMp4r5w7k/view"
L["guide"] = guide(
    one="The perimeter of any polygon is the distance all the way around: add every side once, and for a regular polygon multiply one side by the number of sides.",
    dnm="decide first: regular or irregular? Regular: side × number of sides. Irregular: add every side, checking off each one. Every side once, none missed.",
    model="The shape with each side length written on it and checked as it is added; a bar model split into equal sides to work back.",
    avoid="Any area. Using side × sides on an irregular shape. Adding the 2 labeled sides of a rectangle only.",
    strands=["times tables (fluency)", "symmetry (last week)", "add (last month)", "subtract 3-digit numbers (last term)"],
    checks=["Rectangle 8 cm by 3 cm: 22 cm.", "A hexagon with equal-side marks is regular.", "90 ÷ 5 = 18."],
    gate="if regular and irregular are unclear, students will multiply on irregular shapes: run the instructional assistant pre-teach sort first.",
    vocab=[("perimeter", "the distance all the way around a 2D shape"), ("regular", "all sides equal and all angles equal"),
           ("irregular", "the sides are not all equal")],
    words=["“Perimeter is the distance all the way around the outside.”", "“Is this polygon regular or irregular? How do you know?”",
           "“Have you used every side exactly once?”", "“It is regular: can you multiply one side by the number of sides?”"],
    routine="Trace the outside, decide regular or irregular, check off each side as you add (or multiply), say the stem, check no side is missed.",
    route=["Perimeter = around the outside: trace it.", "Regular or irregular?", "Irregular: add every side, checking off each.", "Regular: side × number of sides.",
           "Work back: perimeter ÷ number of sides = 1 side (bar model).", "Then joined shapes and missing sides."],
    ido_watch=["<b>Misses a side:</b> “Start at one vertex. Check off each side.”", "<b>Adds 3 + 8:</b> “How many sides of 3 cm are there?”"],
    talk="Partner A says “regular” or “irregular” and why; partner B chooses add or multiply. Swap.",
    wedo_watch=["<b>Rectangle 8 + 3 = 11:</b> “A rectangle has 4 sides: 8 + 3 + 8 + 3.”", "<b>90 × 5:</b> “We know the whole; split it into 5 equal parts.”"],
    stuck="Write each side length on its side and check it off as you add. Draw the bar for the perimeter.",
    indep="Check every student's first ★ problem within 2 minutes. Grid paper for the ★★★ problems. Read each question aloud.",
    skip="Protect: add all sides, then regular side × sides. Leave the joined squares and the 3-sides octagon until these are secure.",
    exits=["Regular pentagon, 5 cm: 5 × 5 = 25 cm.", "Triangle 6, 10, 8: 24 cm."],
    show="Show a regular hexagon (5 cm sides) and an uneven triangle (3.5, 4, 3.5 cm). “Which method for each?” (30 cm, 11 cm.)",
    stems="“Perimeter is the distance all the way around.” “All the sides are equal, so it is regular.” “1 side × number of sides = the perimeter.” “The perimeter ÷ number of sides = 1 side.”",
    support="Rulers, string to go around shapes, 2D shapes, grid paper, a bar model template.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: perimeter, regular, irregular.",
                      point="Perimeter adds lengths around the outside; when all sides are equal, adding the same length many times is multiplying.",
                      ell="Trace the outside of a desk: “perimeter”. Point to the equal-side marks: “regular”. Students echo.",
                      student="“The perimeter is 30 cm because 6 sides × 5 cm.” Rehearse: choral, partner, on your own.",
                      tier2="Lay string around the shape, then measure the string; check off each side as it is added.",
                      watch="Students who confuse perimeter with area. Response: “Perimeter is the fence, not the field.”")

TT = "“Check off each side as you add it.”"
TR = "“Regular or irregular first.”"
attach(L, {
    "prereq": [
        N("In this problem we find a rectangle's perimeter.", "4 sides: 8 + 3 + 8 + 3 = 22.", ["Label all 4 sides.", "Add: 22."], "Frame: “The perimeter is 22 cm.”",
          "Trace the outside.", "Writing 11. Response: “A rectangle has 4 sides.”", tools=[G(8, 3), RUL(8)], stuck="Gate: if regular and irregular are unclear, sort shape cards first."),
        N("In this problem we decide regular or irregular.", "The marks show all sides equal and the angles look equal: regular.", ["Look at the marks.", "Circle regular."],
          "Frame: “It is regular. All sides are equal.”", "Measure 2 sides.", "Circling irregular. Response: “What do the marks mean?”", tools=[SH("hexagon")]),
        N("In this problem we divide.", "90 ÷ 5 = 18 (10 × 5 = 50, 8 × 5 = 40).", ["50 + 40 = 90.", "10 + 8 = 18."], "Frame: “90 shared into 5 is 18.”", "Bar model of 90 in 5.",
          "Writing 450. Response: “Divide, not multiply.”", tools=[{"k": "barmodel", "mode": "share", "total": 90, "groups": 5, "each": "?"}]),
    ],
    "ido": [
        N("In this problem we add the sides of a triangle.", "Irregular: add every side once: 5 + 9 + 7 = 21 cm.", ["Start at a vertex.", "Check off each side as you add.", "5 + 9 + 7 = 21."],
          "Trace and check off together.", "String around the triangle.", "Writing 14 (2 sides). Response: " + TT, say="“Have you used every side exactly once?”",
          student="“I add every side once: 5 + 9 + 7 = 21.”", tools=[SH("triangle")]),
        N("In this problem we multiply for a regular octagon.", "All 8 sides are 3 cm; adding 3 eight times is 3 × 8 = 24 cm.",
          ["Regular: all sides 3 cm.", "Count the sides: 8.", "3 × 8 = 24."], "Frame: “1 side × number of sides = the perimeter.”",
          "Write 3 on every side; skip count in 3s.", "Writing 11 (3 + 8). Response: “8 sides of 3.”", tools=[SH("octagon")]),
    ],
    "wedo": [
        N("In this problem we find a rectangle's perimeter.", "Only 2 sides are labeled; opposite sides are equal: 8 + 3 + 8 + 3 = 22 m.",
          ["Label the other 2 sides.", "Add all 4: 22."], "Partners: A labels, B adds.", "Write the missing lengths first.", "Writing 11. Response: “4 sides.”", tools=[G(8, 3), RUL(8)]),
        N("In this problem we multiply for a regular pentagon.", "5 sides of 7 cm: 5 × 7 = 35 cm.", ["Regular? Yes.", "5 sides.", "5 × 7 = 35."],
          "Frame: “The perimeter is 35 cm because 5 sides × 7 cm.”", "Skip count in 7s.", "Writing 12. Response: " + TR, tools=[SH("pentagon")]),
        N("In this problem we work back to 1 side.", "The perimeter is split into 5 equal sides: 90 ÷ 5 = 18 cm.", ["Draw the bar: 90 cm.", "Split into 5.", "90 ÷ 5 = 18."],
          "Frame: “The perimeter ÷ number of sides gives 1 side.”", "Bar model with 5 equal parts.", "Writing 450. Response: “We know the whole.”",
          tools=[{"k": "barmodel", "mode": "share", "total": 90, "groups": 5, "each": "?"}]),
        N("In this problem we add decimal sides.", "Irregular: add all 5 sides: 3.5 + 3.5 = 7; 7 + 4 + 5 + 6 = 22 cm.", ["Check off each side.", "Pair 3.5 and 3.5: 7.", "7 + 4 + 5 + 6 = 22."],
          "Frame: “I add every side once.”", "Column addition on the grid.", "Multiplying 3.5 × 5. Response: " + TR, tools=[SH("pentagon")]),
    ],
    "youdo": [
        N("In this problem we add the sides of a triangle.", "4 + 8 + 6 = 18 cm.", ["1. Check off each side.", "2. Add: 18."], "Frame: “The perimeter is 18 cm.”", "String around it.",
          "Missing a side. Response: " + TT, tell=TT, tools=[SH("triangle")]),
        N("In this problem we multiply for a regular hexagon.", "6 × 4 = 24 cm.", ["1. Regular: all 4 cm.", "2. 6 sides.", "3. 6 × 4 = 24."], "Frame: “6 sides × 4 cm.”",
          "Skip count in 4s.", "Writing 10. Response: “6 sides of 4.”", tell=TR, tools=[SH("hexagon")]),
        N("In this problem we find a square's perimeter.", "4 sides of 6 cm: 24 cm.", ["1. 4 equal sides.", "2. 4 × 6 = 24."], "Frame: “4 sides × 6 cm.”",
          "Label all 4 sides.", "Writing 36 (area). Response: “Around the outside, not inside.”", tell="“Around the outside.”", tools=[G(6, 6), RUL(6)]),
        N("In this problem we work back to 1 side.", "★★ 56 ÷ 8 = 7 cm.", ["1. Bar: 56 in 8 parts.", "2. 56 ÷ 8 = 7."], "Frame: “1 side is 7 cm.”", "Bar model.",
          "Writing 448. Response: “Divide the whole.”", tell="“Perimeter ÷ number of sides.”", tools=[{"k": "barmodel", "mode": "share", "total": 56, "groups": 8, "each": "?"}]),
        N("In this problem we find shapes with all sides equal.", "★★ Side × number of sides works when every side is the same length: the square, hexagon, pentagon and rhombus (the rhombus is not regular, but its 4 sides are equal).",
          ["1. Look for the equal-side marks.", "2. Are all the sides marked equal?", "3. Circle A, C, E and F."], "Read “circle all”.", "Mark equal sides.",
          "Circling the rectangle. Response: “Are all 4 sides the same length?”", tell="“All sides equal: then you can multiply.”",
          tools=[SH("square", "rectangle", "hexagon", "triangle", "pentagon", "rhombus")]),
        N("In this problem we choose the perimeter.", "★★ 12 + 5 + 12 + 5 = 34 cm (an assessment format: circle 1 answer; 17 is 2 sides, 60 is the area).",
          ["1. Add all 4 sides.", "2. Circle b."], "Read the choices aloud.", "Label all 4 sides.", "Circling 60. Response: “That is the space inside.”",
          tell="“All 4 sides.”", tools=[G(12, 5), RUL(12)]),
        N("In this problem we check Badr's idea.", "★★★ Joined, 2 sides are inside the new shape: the outside is 10 + 5 + 10 + 5 = 30 cm, not 40.",
          ["1. Trace the outside only.", "2. Add: 30.", "3. Circle False."], "Frame: “It is false. 2 sides are inside now.”",
          "Cut 2 paper squares, join them, trace the outside.", "Adding 20 + 20. Response: “Which sides are on the outside now?”",
          tell="“Trace only the outside.”", reveals="Finds the perimeter of a joined shape. Skip if overloaded.", tools=[G(10, 5), G(5, 5)]),
        N("In this problem we solve 2 steps.", "★★★ 3 sides are 21 cm, so 1 side is 7 cm; 8 sides: 7 × 8 = 56 cm.", ["1. 21 ÷ 3 = 7.", "2. 7 × 8 = 56."],
          "Frame: “First 1 side, then the perimeter.”", "Bar model: 21 in 3 parts.", "Writing 168 (21 × 8). Response: “21 is 3 sides, not 1.”",
          tell="“Find 1 side first.”", reveals="Works back then forward. Skip if overloaded.", tools=[{"k": "barmodel", "mode": "share", "total": 21, "groups": 3, "each": "?"}]),
    ],
    "exit": [
        N("In this problem we multiply for a regular pentagon.", "5 × 5 = 25 cm.", ["Multiply."], "Read aloud.", "Read aloud; no prompting.", "Writing 10. Note it.",
          reveals="Uses side × sides."),
        N("In this problem we add 3 sides.", "6 + 10 + 8 = 24 cm.", ["Add every side."], "Read aloud.", "Read aloud.", "Missing a side. Note it.", reveals="Adds every side once."),
    ],
})
finish(L)

# ---- 27 Nov QA (qw5 b05): visual / concrete support cards, warm-up notes and pre-loaded tools
from defs._yb24 import fwords as _fw  # noqa: E402
from lessons import _gd  # noqa: E402


def S(concrete, visual, say, tools, ideas=None, ptools=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas:
        d["ideas"] = ideas
    return (d, ptools)


def _sup(L, d):
    """append the support card to each (plain html) note; ptools adds a tools row on top of a note that had none."""
    for sec, lst in d.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, (s, pt) in zip(L[sec], lst):
            g = p["guide"]
            if pt is not None:
                g = _gd(tools=pt) + g
            p["guide"] = _fw(g + _gd(support=s))

BM = lambda tot, n: {"k": "barmodel", "mode": "share", "total": tot, "groups": n, "each": "?", "unit": "cm"}
EQ = lambda n, side: {"k": "barmodel", "mode": "equal", "groups": n, "each": side, "total": "?", "answer": n * side, "unit": "cm"}
_sup(L, {
    "prereq": [
        S(["Make an 8 by 3 rectangle on cm grid paper.", "Lay string around it. Measure the string: 22 cm."], ["Write 8, 3, 8, 3 on the sides. Add."],
          "“Perimeter goes all the way around: 4 sides.”", [G(8, 3), RUL(22)]),
        S(["Measure 2 sides of a hexagon block with a ruler.", "Are they the same?"], ["Look at the equal-side marks on every side."],
          "“The marks show all sides equal.”", [SH("hexagon"), {"k": "patternblocks", "pieces": ["hexagon"]}]),
        S(["Share 90 counters (9 tens rods) into 5 groups.", "Exchange rods for ones when needed."], ["Bar model: 90 in 5 equal parts. 50 + 40: 10 + 8."],
          "“90 shared into 5 is 18.”", [BM(90, 5)]),
    ],
    "ido": [
        S(["Make the triangle with straws: 5 cm, 9 cm, 7 cm.", "Lay the straws end to end. Measure: 21 cm."], ["Number line: 0 → 5 → 14 → 21."],
          "“We walk around each side once.”", [RUL(21), {"k": "numberline", "from": 0, "to": 22, "marks": [5, 14, 21], "jumps": [[0, 5, "5"], [5, 14, "9"], [14, 21, "7"]]}],
          ptools=[RUL(21), SH("triangle")]),
        S(["Make an octagon with 8 straws of 3 cm.", "Lay them end to end: 8 jumps of 3."], ["Bar model: 8 equal parts of 3 cm."],
          "“8 sides of 3 cm is 8 × 3 = 24.”", [EQ(8, 3)], ptools=[SH("octagon"), EQ(8, 3)]),
    ],
    "wedo": [
        S(["Make an 8 by 3 rectangle on grid paper.", "Count the cm all the way around."], ["Write all 4 sides. Add 8 + 3 + 8 + 3."], "“Opposite sides are equal.”", [G(8, 3)]),
        S(["Use 5 straws of 7 cm. Lay them end to end."], ["Bar model: 5 equal parts of 7."], "“5 sides × 7 cm = 35 cm.”", [EQ(5, 7)], ptools=[SH("pentagon"), EQ(5, 7)]),
        S(["Cut a 90 cm string into 5 equal pieces.", "Measure 1 piece: 18 cm."], ["Bar model: 90 in 5 equal parts."], "“The perimeter split into 5 equal sides.”", [BM(90, 5)]),
        S(["Make the pentagon with straws: 3.5, 4, 3.5, 5, 6 cm.", "Lay them end to end and measure: 22 cm."], ["Pair 3.5 + 3.5 = 7. Then 7 + 4 + 5 + 6."],
          "“Add every side once.”", [RUL(22), {"k": "column", "op": "+", "a": "3.5", "b": "3.5"}], ptools=[RUL(22), SH({"name": "pentagon", "regular": False})]),
    ],
    "youdo": [
        S(["Make the triangle with straws: 4, 8, 6 cm.", "Lay them end to end: 18 cm."], ["Number line: 0 → 4 → 12 → 18."], "“Each side once.”", [RUL(18)], ptools=[SH("triangle"), RUL(18)]),
        S(["Use 6 straws of 4 cm."], ["Bar model: 6 equal parts of 4."], "“6 × 4 = 24.”", [EQ(6, 4)], ptools=[SH("hexagon"), EQ(6, 4)]),
        S(["Draw a 6 cm square on grid paper.", "Count the cm all around: 24."], ["Bar model: 4 equal parts of 6."], "“4 sides × 6 cm.”", [G(6, 6), EQ(4, 6)]),
        S(["Cut 56 cm of string into 8 equal pieces.", "Measure 1 piece: 7 cm."], ["Bar model: 56 in 8 equal parts."], "“56 ÷ 8 = 7.”", [BM(56, 8)], ptools=[BM(56, 8)]),
        S(["Hold each shape. Measure every side with a ruler.", "Are all sides the same?"], ["Mark equal sides with tick marks. Circle the shapes with every side checked."],
          "“All sides equal: we can multiply.”", [SH("square", "rectangle", "hexagon", "triangle", "pentagon", "rhombus")]),
        S(["Make a 12 by 5 rectangle on grid paper.", "Count the cm all around: 34."], ["Write 12, 5, 12, 5. Add."], "“17 is only 2 sides. 60 is the space inside.”", [G(12, 5)]),
        S(["Cut 2 paper squares of 5 cm. Join them.", "Trace the outside with a finger. Measure it: 30 cm."], ["Draw the joined shape. Cross out the 2 inside sides."],
          "“The 2 inside sides are not on the outside now.”", [G(10, 5), RUL(30)]),
        S(["Cut 21 cm of string into 3 equal pieces: 7 cm.", "Lay 8 pieces of 7 cm end to end."], ["Bar 1: 21 in 3 parts. Bar 2: 8 parts of 7."],
          "“First 1 side, then all 8 sides.”", [BM(21, 3), EQ(8, 7)], ptools=[BM(21, 3), EQ(8, 7)]),
    ],
    "exit": [
        S(["Use 5 straws of 5 cm."], ["Bar model: 5 equal parts of 5."], "“5 × 5 = 25.”", [EQ(5, 5)], ptools=[SH("pentagon"), EQ(5, 5)]),
        S(["Make the triangle with straws: 6, 10, 8 cm.", "Lay them end to end: 24 cm."], ["Add 6 + 10 + 8."], "“Each side once.”", [RUL(24)], ptools=[SH("triangle"), RUL(24)]),
    ],
})

L["warm4_guides"] = [
    _gd(intro="In this box we multiply 7 × 9.", steps=["Think 7 × 10 = 70.", "Take away 1 group of 7.", "Write 63."],
        point="7 × 9 is 7 groups of 9, which is 7 less than 7 groups of 10.", ell="Frame: “7 times 9 is ___.”",
        tier2="Use the multiplication chart: row 7, column 9.", watch="Writing 56 or 72. Response: “Count in 9s 7 times.”",
        tools=[{"k": "multchart", "hit": [7, 9]}],
        support=dict(concrete=["Make 7 rows of 9 counters."], visual=["Draw a 7 by 10 array. Cross out 1 column: 70 − 7 = 63."],
                     say="“7 groups of 9 make 63.”", tools=[{"k": "array", "rows": 7, "cols": 9, "showTotal": True}])),
    _gd(intro="In this box we count lines of symmetry.", steps=["Fold a paper square in half 4 ways.", "Count the folds that match.", "Write 4."],
        point="A line of symmetry folds a shape into 2 matching halves; a square folds 4 ways.", ell="Frame: “A square has ___ lines of symmetry.”",
        tier2="Fold a paper square and open it.", watch="Writing 2 (forgot the diagonals). Response: “Try folding corner to corner.”",
        tools=[{"k": "shapes2d", "shape": "square", "show": ["symmetry"]}],
        support=dict(concrete=["Fold a paper square: side to side, top to bottom, corner to corner 2 ways."], visual=["Draw a square. Draw the 4 fold lines."],
                     say="“Each fold makes 2 matching halves.”", tools=[{"k": "shapes2d", "shape": "square", "show": ["symmetry"]}])),
    _gd(intro="In this box we add 250 + 350.", steps=["Hundreds: 200 + 300 = 500.", "Tens: 50 + 50 = 100.", "500 + 100 = 600."],
        point="We add the same places; 10 tens make 1 hundred.", ell="Frame: “250 + 350 = ___.”",
        tier2="Build both with base 10 blocks.", watch="Writing 500 or 5,100. Response: “10 tens make 1 hundred.”",
        tools=[{"k": "column", "op": "+", "a": 250, "b": 350}],
        support=dict(concrete=["Build 250 and 350 with base 10 blocks.", "Put the 10 rods together: 1 hundred."], visual=["Number line: 250 + 300 = 550, + 50 = 600."],
                     say="“10 tens make 1 hundred.”", tools=[{"k": "numberline", "from": 200, "to": 650, "step": 50, "marks": [250, 600], "jumps": [[250, 550, "+ 300"], [550, 600, "+ 50"]]}])),
    _gd(intro="In this box we subtract 500 − 125.", steps=["Ones: 0 − 5: exchange. Tens are 0, so exchange 1 hundred first.", "10 − 5 = 5. 9 − 2 = 7 tens. 4 − 1 = 3 hundreds.", "Write 375."],
        point="We exchange 1 hundred for 10 tens, then 1 ten for 10 ones; 500 keeps its value.", ell="Frame: “500 − 125 = ___.”",
        tier2="Build 500 with base 10 blocks and exchange.", watch="Writing 425 (took the small digit from the big one). Response: “Can we take 5 from 0? Exchange.”",
        tools=[{"k": "column", "op": "-", "a": 500, "b": 125}],
        support=dict(concrete=["Build 500 with 5 flats.", "Exchange 1 flat for 10 rods, 1 rod for 10 cubes.", "Take away 125."],
                     visual=["Number line: count on from 125 to 500: 75 + 300 = 375."], say="“We exchange so each column has enough.”",
                     tools=[{"k": "column", "op": "-", "a": 500, "b": 125}])),
]


# ---- best tools (BESTTOOLS.md, Tim 27 Nov): 2-3 ranked tools per problem, pre-loaded; support card concrete/visual tools ----
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "hit": [7, 9]}, {"k": "array", "rows": 7, "cols": 9, "showTotal": True}, {"k": "column", "op": "x", "a": "7", "b": "9"}],
        [{"k": "shapes2d", "shape": "square", "show": ["symmetry"]}, {"k": "geoboard", "size": 5}],
        [{"k": "column", "op": "+", "a": 250, "b": 350}, {"k": "base10", "a": 250, "b": 350, "op": "+"}, {"k": "pvchart", "digits": "250"}],
        [{"k": "column", "op": "-", "a": 500, "b": 125}, {"k": "base10", "a": 500, "b": 125, "op": "-"}, {"k": "pvchart", "digits": "500"}],
    ],
    "prereq": [
        [{"k": "grid", "cols": 8, "rows": 3}, {"k": "ruler", "unit": "cm", "length": 10, "start": 0, "end": 8}, {"k": "array", "rows": 3, "cols": 8, "showTotal": True}],
        [{"k": "shapes2d", "shapes": ["hexagon"]}, {"k": "geoboard", "size": 5}, {"k": "patternblocks", "pieces": ["hexagon"]}],
        [{"k": "barmodel", "mode": "share", "total": 90, "groups": 5, "each": "?"}, {"k": "barbuilder", "story": "90 ÷ 5 =", "target": {"mode": "share", "total": 90, "groups": 5, "each": "?"}}, {"k": "column", "op": "÷", "a": "90", "b": "5", "layout": "short"}],
    ],
    "ido": [
        [{"k": "ruler", "unit": "cm", "length": 23, "start": 0, "end": 21}, {"k": "geoboard", "size": 5}, {"k": "shapes2d", "shapes": ["triangle"]}],
        [{"k": "shapes2d", "shapes": ["octagon"]}, {"k": "geoboard", "size": 5}, {"k": "barmodel", "mode": "equal", "groups": 8, "each": 3, "total": "?", "answer": 24, "unit": "cm"}],
    ],
    "wedo": [
        [{"k": "grid", "cols": 8, "rows": 3}, {"k": "ruler", "unit": "cm", "length": 10, "start": 0, "end": 8}, {"k": "array", "rows": 3, "cols": 8, "showTotal": True}],
        [{"k": "shapes2d", "shapes": ["pentagon"]}, {"k": "geoboard", "size": 5}, {"k": "barmodel", "mode": "equal", "groups": 5, "each": 7, "total": "?", "answer": 35, "unit": "cm"}],
        [{"k": "barmodel", "mode": "share", "total": 90, "groups": 5, "each": "?"}, {"k": "barbuilder", "story": "A regular pentagon has a perimeter of 90 cm. How long is 1 side?", "target": {"mode": "share", "total": 90, "groups": 5, "each": "?"}}],
        [{"k": "ruler", "unit": "cm", "length": 24, "start": 0, "end": 22}, {"k": "geoboard", "size": 5}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": ["3.5", "3.5"], "answer": 7}],
    ],
    "youdo": [
        [{"k": "shapes2d", "shapes": ["triangle"]}, {"k": "geoboard", "size": 5}, {"k": "ruler", "unit": "cm", "length": 20, "start": 0, "end": 18}],
        [{"k": "shapes2d", "shapes": ["hexagon"]}, {"k": "geoboard", "size": 5}, {"k": "barmodel", "mode": "equal", "groups": 6, "each": 4, "total": "?", "answer": 24, "unit": "cm"}],
        [{"k": "grid", "cols": 6, "rows": 6}, {"k": "ruler", "unit": "cm", "length": 10, "start": 0, "end": 6}, {"k": "barmodel", "mode": "equal", "groups": 4, "each": 6, "total": "?", "answer": 24, "unit": "cm"}],
        [{"k": "barmodel", "mode": "share", "total": 56, "groups": 8, "each": "?", "unit": "cm"}, {"k": "barbuilder", "story": "A regular octagon has a perimeter of 56 cm. How long is 1 side?", "target": {"mode": "share", "total": 56, "groups": 8, "each": "?", "unit": "cm"}}],
        [{"k": "shapes2d", "shapes": ["square", "rectangle", "hexagon", "triangle", "pentagon", "rhombus"]}, {"k": "geoboard", "size": 5}],
        [{"k": "grid", "cols": 12, "rows": 5}, {"k": "ruler", "unit": "cm", "length": 14, "start": 0, "end": 12}, {"k": "array", "rows": 5, "cols": 12, "showTotal": True}],
        [{"k": "grid", "cols": 10, "rows": 5}, {"k": "ruler", "unit": "cm", "length": 32, "start": 0, "end": 30}, {"k": "array", "rows": 5, "cols": 10, "showTotal": True}],
        [{"k": "barmodel", "mode": "share", "total": 21, "groups": 3, "each": "?", "unit": "cm"}, {"k": "barbuilder", "story": "3 sides of a regular octagon measure 21 cm in all. Find the perimeter of the octagon.", "target": {"mode": "share", "total": 21, "groups": 3, "each": "?", "unit": "cm"}}],
    ],
    "exit": [
        [{"k": "shapes2d", "shapes": ["pentagon"]}, {"k": "geoboard", "size": 5}, {"k": "barmodel", "mode": "equal", "groups": 5, "each": 5, "total": "?", "answer": 25, "unit": "cm"}],
        [{"k": "shapes2d", "shapes": ["triangle"]}, {"k": "geoboard", "size": 5}, {"k": "ruler", "unit": "cm", "length": 26, "start": 0, "end": 24}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "array", "rows": 7, "cols": 9, "showTotal": True}, {"k": "array", "rows": 7, "cols": 9, "showTotal": True}),
        ([{"k": "symmetry", "shape": "square", "line": "vertical"}, {"k": "shapes2d", "shape": "square", "show": ["symmetry"]}], {"k": "shapes2d", "shape": "square", "show": ["symmetry"]}),
        ([{"k": "base10", "a": 250, "b": 350, "op": "+"}, {"k": "pvchart", "digits": "250"}], {"k": "numberline", "from": 200, "to": 650, "step": 50, "marks": [250, 600], "jumps": [[250, 550, "+ 300"], [550, 600, "+ 50"]]}),
        ([{"k": "base10", "a": 500, "b": 125, "op": "-"}, {"k": "pvchart", "digits": "500"}], {"k": "numberline", "from": 375, "to": 500, "open": True, "jumps": [[500, 375, "−125"]]}),
    ],
    "prereq": [
        ({"k": "ruler", "unit": "cm", "length": 24, "start": 0, "end": 22}, {"k": "grid", "cols": 8, "rows": 3}),
        ({"k": "shapes2d", "shapes": ["hexagon"]}, {"k": "patternblocks", "pieces": ["hexagon"]}),
        ({"k": "pvchart", "digits": "90"}, {"k": "barmodel", "mode": "share", "total": 90, "groups": 5, "each": "?", "unit": "cm"}),
    ],
    "ido": [
        ({"k": "ruler", "unit": "cm", "length": 23, "start": 0, "end": 21}, {"k": "numberline", "from": 0, "to": 22, "marks": [5, 14, 21], "jumps": [[0, 5, "5"], [5, 14, "9"], [14, 21, "7"]]}),
        ({"k": "barmodel", "mode": "equal", "groups": 8, "each": 3, "total": "?", "answer": 24, "unit": "cm"}, {"k": "barmodel", "mode": "equal", "groups": 8, "each": 3, "total": "?", "answer": 24, "unit": "cm"}),
    ],
    "wedo": [
        ({"k": "grid", "cols": 8, "rows": 3}, {"k": "grid", "cols": 8, "rows": 3}),
        ({"k": "barmodel", "mode": "equal", "groups": 5, "each": 7, "total": "?", "answer": 35, "unit": "cm"}, {"k": "barmodel", "mode": "equal", "groups": 5, "each": 7, "total": "?", "answer": 35, "unit": "cm"}),
        ({"k": "barmodel", "mode": "share", "total": 90, "groups": 5, "each": "?", "unit": "cm"}, {"k": "barmodel", "mode": "share", "total": 90, "groups": 5, "each": "?", "unit": "cm"}),
        ({"k": "ruler", "unit": "cm", "length": 24, "start": 0, "end": 22}, {"k": "column", "op": "+", "a": "3.5", "b": "3.5"}),
    ],
    "youdo": [
        ({"k": "shapes2d", "shapes": ["triangle"]}, {"k": "numberline", "from": 0, "to": 20, "step": 1, "labels": "all", "marks": [18]}),
        ({"k": "barmodel", "mode": "equal", "groups": 6, "each": 4, "total": "?", "answer": 24, "unit": "cm"}, {"k": "barmodel", "mode": "equal", "groups": 6, "each": 4, "total": "?", "answer": 24, "unit": "cm"}),
        ({"k": "grid", "cols": 6, "rows": 6}, {"k": "barmodel", "mode": "equal", "groups": 4, "each": 6, "total": "?", "answer": 24, "unit": "cm"}),
        ({"k": "barmodel", "mode": "share", "total": 56, "groups": 8, "each": "?", "unit": "cm"}, {"k": "barmodel", "mode": "share", "total": 56, "groups": 8, "each": "?", "unit": "cm"}),
        ({"k": "shapes2d", "shapes": ["square", "rectangle", "hexagon", "triangle", "pentagon", "rhombus"]}, {"k": "shapes2d", "shapes": ["square", "rectangle", "hexagon", "triangle", "pentagon", "rhombus"]}),
        ({"k": "grid", "cols": 12, "rows": 5}, {"k": "ruler", "unit": "cm", "length": 14, "start": 0, "end": 12}),
        ({"k": "ruler", "unit": "cm", "length": 32, "start": 0, "end": 30}, {"k": "grid", "cols": 10, "rows": 5}),
        ({"k": "barmodel", "mode": "share", "total": 21, "groups": 3, "each": "?", "unit": "cm"}, {"k": "barmodel", "mode": "share", "total": 21, "groups": 3, "each": "?", "unit": "cm"}),
    ],
    "exit": [
        ({"k": "barmodel", "mode": "equal", "groups": 5, "each": 5, "total": "?", "answer": 25, "unit": "cm"}, {"k": "barmodel", "mode": "equal", "groups": 5, "each": 5, "total": "?", "answer": 25, "unit": "cm"}),
        ({"k": "shapes2d", "shapes": ["triangle"]}, {"k": "ruler", "unit": "cm", "length": 26, "start": 0, "end": 24}),
    ],
})
# ---- end best tools ----
