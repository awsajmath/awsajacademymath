"""Grade 3 · Quadrilaterals.
Sources: WRM Y4 Summer Block 4 (Shape) Step 5 teaching slides, worksheet, answers, true / false and its Guide D teaching
guide (Curriculum Hub). A quadrilateral is a closed 2D shape with 4 straight sides and 4 vertices. Square, rectangle,
rhombus, parallelogram, trapezoid (US for trapezoid) and kite are told apart by equal sides (tick marks), right angles
(square marks) and parallel sides (arrows). A square is a special rectangle and a special rhombus. Simplified for Grade 3
(SPED / ELL). CCSS test types added (gaps_by_lesson, G3 Geometry test, 3.G.A.1): circle all the quadrilaterals in a
mixed set (We Do), write 2 attributes of a shape (We Do, You Do), circle all the rectangles, rhombuses and squares (You Do
and Exit), draw 2 quadrilaterals and 2 shapes that are not quadrilaterals (You Do). Year build yb55. The site lists this
title in G3 W24 as a support-block lesson (and Quadrilaterals again in W29)."""
from defs._yb55 import (N, attach, finish_warm, guide, gd, big, fr, frs, pick, TF, wq, Wm, calc, mc, qshape, qrow, qgrid, draw_space)

S2 = {"k": "shapes2d"}
SH = lambda *s, show=("sides", "angles"): {"k": "shapes2d", "shapes": list(s), "show": list(show)}
YN = pick("Yes", "No")

WARM4 = [
    calc("9 × 4 =", "36", "Multiplication facts", "fluency"),
    calc("1,000 dh − 650 dh =", "350 dh", "Money", "last week"),
    calc("4 × 5 cm =", "20 cm", "Perimeter of a square", "last month"),
    Wm(big("Round 4,385 to the nearest 100.") + big("{B}"), "4,400", "Round 4,385 to the nearest 100.", "Rounding", "last term"),
]


def _named(pic, *names):
    """the row of shapes with its real names under it, not A, B, C, D (Learn slide)"""
    for letter, name in zip("ABCD", names):
        pic = pic.replace(f">{letter}</text>", f">{name}</text>")
    return pic


L = dict(
    id="G3_Quadrilaterals", warm_h=30, check_h=46,
    tools=["shapes2d", "geoboard", "dots", "angle"],
    grade="Grade 3",
    title="Quadrilaterals",
    ican="I can name quadrilaterals by their sides and angles.",
    ccss="3.G.A.1",
    wrm="WRM Year 4 · Summer Block 4 · Step 5",
    prereq=[
        dict(q=wq("Count the sides.", qshape("pentagon", 120, marks=False)) + big("{B} sides"), a="5", slide="How many sides?"),
        dict(q=wq("Count the right angles.", qshape("rectangle", 90, marks=False)) + big("{B} right angles"), a="4",
             slide="How many right angles does a rectangle have?"),
        dict(q=wq("Circle the name of the shape.", qshape("triangle", 110, marks=False)) + fr(pick("triangle", "square", "pentagon")), a="triangle",
             slide="Name the shape."),
    ],
    intro=dict(
        vocab=[("quadrilateral", "a 2D shape with 4 straight sides and 4 vertices"), ("parallel", "lines that never meet"),
               ("right angle", "a square corner: a quarter turn")],
        svg=_named(qrow(["square", "rectangle", "rhombus", "trapezoid"], s=80), "square", "rectangle", "rhombus", "trapezoid"),
        rule="Check the equal sides, the right angles and the parallel sides. Then name it.",
        stem="This is a ___ because it has ___.",
    ),
    ido=[
        dict(prompt="Is it a quadrilateral? Circle Yes or No.", svg=qrow(["quad", "pentagon", "curved"], s=100, marks=False),
             work=frs(f"A: {YN}", f"B: {YN}", f"C: {YN}"), a="A Yes; B No; C No",
             notes="A has 4 straight sides and 4 vertices. B has 5 sides. C has a curved side."),
        dict(prompt="Circle the name of the shape.", svg=qshape("rectangle", 120), work=fr(pick("square", "rectangle", "rhombus")), a="rectangle",
             notes="4 right angles. Opposite sides are equal, but not all 4 sides."),
        dict(prompt="Circle the name of the shape.", svg=qshape("rhombus", 130), work=fr(pick("square", "rectangle", "rhombus")), a="rhombus",
             notes="4 equal sides (the tick marks), but no right angles."),
    ],
    wedo=[
        dict(wide=True, prompt="Circle all the quadrilaterals.",
             svg=qgrid(["square", "kite", "hexagon", "trapezoid", "triangle", "parallelogram"], per=6, cw=150, ch=170,
                       rots=[45, 0, 0, 0, 0, 0], s=80), work="", a="A, B, D, F"),
        dict(prompt="Circle the name of the shape.", svg=qshape("trapezoid", 120, par=True), work=fr(pick("trapezoid", "parallelogram", "kite")),
             a="trapezoid"),
        dict(prompt="Circle True or False. A square is a rectangle.", svg=qshape("square", 110), work=TF,
             a="True. A square has 4 right angles, so it is a special rectangle."),
        dict(prompt="Write 2 attributes of this shape.", svg=qshape("rectangle", 110), work=frs("It has {B} sides.", "It has {B} right angles."),
             a="4 sides; 4 right angles"),
    ],
    youdo=[
        dict(stars=1, prompt="Circle the best name for the shape.", svg=qshape("square", 120), work=fr(pick("square", "rectangle", "rhombus")), a="square"),
        dict(stars=1, prompt="Circle the name of the shape.", svg=qshape("parallelogram", 100, par=True),
             work=fr(pick("rhombus", "parallelogram", "trapezoid")), a="parallelogram"),
        dict(stars=1, prompt="Count the right angles.", svg=qshape("dtrap", 120), work=big("{B} right angles"), a="2"),
        dict(stars=2, wide=True, prompt="Circle all the rectangles, rhombuses and squares.",
             svg=qgrid(["rectangle", "kite", "rhombus", "trapezoid", "square", "tallrect"], per=6, cw=150, ch=170,
                       rots=[0, 0, 0, 0, 45, 0], s=80, marks=True), work="", a="A, C, E, F"),
        dict(stars=2, prompt="Write 2 attributes of this shape.", svg=qshape("trapezoid", 110, par=True),
             work=frs("It has {B} sides.", "It has {B} pair of parallel sides."), a="4 sides; 1 pair of parallel sides"),
        dict(stars=2, prompt="Luay says: “It has 4 equal sides, so it is a square.” Circle True or False. Explain.", svg=qshape("rhombus", 110),
             work=TF + fr("It is a {B}. It has no right angles."), a="False. It is a rhombus."),
        dict(stars=3, prompt="1. Draw 2 different quadrilaterals. 2. Draw 2 shapes that are not quadrilaterals.", work=draw_space(w=360, h=210),
             a="for example a square and a kite; a triangle and a pentagon"),
        dict(stars=3, prompt="A shape has 4 sides and 4 right angles. Its sides are not all equal. Circle the name.",
             work=mc(["square", "rectangle", "rhombus"]), a="b) rectangle"),
    ],
    exit=[
        dict(wide=True, prompt="Circle all the rectangles, rhombuses and squares.", svg=qgrid(["square", "trapezoid", "rhombus", "kite"], per=4, cw=170, ch=170, s=80, marks=True),
             work="", a="A and C"),
        dict(wide=True, prompt="A shape has 4 equal sides and no right angles. Circle the name.", work=mc(["square", "rhombus", "rectangle"]),
             a="b) rhombus"),
    ],
)
L["student_intro"] = "In this lesson we will name quadrilaterals. We look at their sides and their angles."
finish_warm(L, WARM4, "Give a multiplication chart for box 1, coins for box 2, a ruler for box 3 and a number line for box 4.")

L["guide_src"] = "Guide D · WRM Y4 · Summer · Block 4 · Step 5 · Quadrilaterals"
L["guide_url"] = "https://drive.google.com/file/d/1FiFkhfj0yHoNiSK5Eg9cUoXVbXH4_qN7/view"
L["guide"] = guide(
    one="A quadrilateral is a closed 2D shape with 4 straight sides and 4 vertices; we name each kind by its equal sides, right angles and parallel sides.",
    dnm="name a shape from ALL its attributes, not one: 4 equal sides with no right angles is a rhombus, not a square. A square is a special rectangle.",
    model="A property check on each shape: tick marks for equal sides, square marks for right angles, arrows for parallel sides.",
    avoid="“diamond” (say rhombus); naming a shape from one attribute; measuring angles in degrees.",
    strands=["multiplication facts (fluency)", "money (last week)", "perimeter (last month)", "rounding (last term)"],
    checks=["Counts 5 sides.", "A rectangle has 4 right angles.", "Names a triangle."],
    gate="if sides, vertices and right angles are not secure, count them on shape cards with a right angle checker first.",
    vocab=[("quadrilateral", "4 straight sides, 4 vertices"), ("parallel", "lines that never meet"), ("right angle", "a square corner")],
    words=["“How many straight sides? How many vertices?”", "“Are any sides equal? Are there right angles?”", "“How many pairs of parallel sides?”"],
    routine="Count the sides, mark equal sides and right angles, look for parallel sides, name it, say why. Read the 4 names on the slide together.",
    route=["Quadrilateral or not: 4 straight sides, closed, 4 vertices.", "Rectangle: 4 right angles.", "Square: 4 right angles and 4 equal sides.",
           "Rhombus: 4 equal sides. Parallelogram: 2 pairs of parallel sides.", "Trapezoid: 1 pair of parallel sides. Kite: 2 pairs of equal sides next to each other.",
           "Sort, circle all, write attributes, draw."],
    ido_watch=["<b>Calls a curved shape a quadrilateral:</b> “Are all the sides straight?”",
               "<b>Calls a rhombus a square:</b> “A square also has 4 right angles. Check the corners.”"],
    talk="Partner A points to the marks; partner B says “This is a ___ because it has ___.”",
    wedo_watch=["<b>Misses the turned square:</b> “Turn the page. Count the sides.”",
                "<b>Says a square is not a rectangle:</b> “Does it have 4 right angles? Then it is a rectangle too.”"],
    stuck="Sort by one attribute first (right angles: yes or no), then add the next.",
    indep="Check every student's first ★ problem within 2 minutes. Keep shape cards and a right angle checker on the desk.",
    skip="Protect: quadrilateral or not, and naming square, rectangle, rhombus. Leave the drawing and the clue item until it is secure.",
    exits=["A and C.", "b) rhombus."],
    show="Show a rhombus and a square. “Both have 4 equal sides. Which is the square? How do you know?” (The one with right angles.)",
    stems="“This is a ___ because it has ___.” “A quadrilateral has 4 straight sides and 4 vertices.”",
    support="Shape cards, geoboards, dot paper, right angle checkers, rulers.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: quadrilateral, parallel, right angle.",
                      point="All quadrilaterals have 4 straight sides; their other attributes (equal sides, right angles, parallel sides) give each kind its name.",
                      ell="Gesture: arms side by side for parallel, arms in an L for a right angle. “Quad means 4.”",
                      student="“A quadrilateral has 4 straight sides and 4 vertices.” Rehearse: choral, partner, on your own.",
                      tier2="Give shape cards to touch: count the sides and the vertices with a finger.",
                      watch="Students who call a rhombus a “diamond”. Response: “We say rhombus.”")

attach(L, {
    "prereq": [
        N("In this problem we count sides.", "A pentagon has 5 straight sides.", ["Touch each side.", "Count: 5."], "Frame: “It has 5 sides.”",
          "Mark the first side with a dot.", "Counting 4. Response: “Start at the dot.”", tools=[SH("pentagon", show=("sides",))]),
        N("In this problem we count right angles.", "A rectangle has 4 square corners: 4 right angles.", ["Check each corner.", "Count: 4."],
          "Frame: “A rectangle has 4 right angles.”", "Use a right angle checker.", "Writing 2. Response: “Check all 4 corners.”",
          tools=[SH("rectangle", show=("angles",))]),
        N("In this problem we name a shape.", "3 straight sides: a triangle.", ["Count the sides.", "Circle triangle."], "Frame: “It is a triangle.”",
          "Count the sides with a finger.", "Circling square. Response: “How many sides?”", tools=[SH("triangle", show=("sides",))]),
    ],
    "ido": [
        N("In this problem we check for a quadrilateral.", "A quadrilateral is closed, with 4 straight sides and 4 vertices. Only A is.",
          ["Count the sides of A, B, C.", "Check the sides are straight.", "Circle Yes for A only."], "Frame: “A is a quadrilateral because it has 4 straight sides.”",
          "Trace each side with a finger.", "Yes for C. Response: “Is the top side straight?”", say="“How many straight sides? How many vertices?”",
          tools=[SH("pentagon", "square", show=("sides", "vertices"))]),
        N("In this problem we name a rectangle.", "4 right angles and opposite sides equal: a rectangle.", ["Check the corners: 4 right angles.", "Check the sides: not all equal.", "Circle rectangle."],
          "Frame: “It is a rectangle because it has 4 right angles.”", "Use the checker on each corner.", "Circling square. Response: “Are all 4 sides equal?”",
          tools=[SH("rectangle")]),
        N("In this problem we name a rhombus.", "4 equal sides (the tick marks) but no right angles: a rhombus.", ["Look at the tick marks: 4 equal sides.", "Check the corners: no right angles.", "Circle rhombus."],
          "Frame: “It is a rhombus because it has 4 equal sides and no right angles.”", "Put the checker on a corner.", "Circling square. Response: “Is there a right angle?”",
          student="“A rhombus has 4 equal sides.”", tools=[SH("rhombus")]),
    ],
    "wedo": [
        N("In this problem we circle all the quadrilaterals.", "A, B, D and F have 4 straight sides. A is a turned square.",
          ["Count the sides of each shape.", "Circle every shape with 4 sides."], "Frame: “A is a quadrilateral. It has 4 sides.”",
          "Write the number of sides under each shape first.", "Missing A or B. Response: “Count the sides. Turning does not change it.”",
          tools=[SH("square", "kite", "hexagon", "trapezoid", show=("sides",))]),
        N("In this problem we name a trapezoid.", "Only 1 pair of parallel sides (the arrows): a trapezoid.", ["Find the arrows.", "1 pair of parallel sides.", "Circle trapezoid."],
          "Frame: “It is a trapezoid because it has 1 pair of parallel sides.”", "Lay 2 pencils on the top and bottom sides.", "Circling parallelogram. Response: “Are the slanted sides parallel?”",
          tools=[SH("trapezoid")]),
        N("In this problem we check a statement.", "A rectangle has 4 right angles. A square has 4 right angles too, so it is a rectangle.",
          ["Say what a rectangle needs.", "Check the square.", "Circle True."], "Frame: “A square is a special rectangle.”", "Check the square's corners with the checker.",
          "Circling False. Response: “Does it have 4 right angles?”", tools=[SH("square", "rectangle")]),
        N("In this problem we write attributes.", "An attribute is something true about the shape: 4 sides, 4 right angles.",
          ["Count the sides: 4.", "Count the right angles: 4."], "Frame: “It has 4 sides. It has 4 right angles.”", "Point to each side, then each corner.",
          "Writing “it is long”. Response: “Count sides or angles.”", tools=[SH("rectangle")]),
    ],
    "youdo": [
        N("In this problem we name a shape.", "4 equal sides and 4 right angles: a square.", ["1. Look at the tick marks.", "2. Look at the corners.", "3. Circle square."],
          "Frame: “It is a square.”", "Use the checker.", "Circling rhombus. Response: “Are there right angles?”", tell="“Check the sides and the corners.”",
          tools=[SH("square")]),
        N("In this problem we name a shape.", "2 pairs of parallel sides, sides not all equal, no right angles: a parallelogram.",
          ["1. Find the arrows: 2 pairs.", "2. Check the sides: not all equal.", "3. Circle parallelogram."], "Frame: “It is a parallelogram.”",
          "Lay pencils on each pair of sides.", "Circling rhombus. Response: “Are all 4 sides equal?”", tell="“Look for the arrows.”", tools=[SH("parallelogram")]),
        N("In this problem we count right angles.", "Only the 2 left corners are square: 2 right angles.", ["1. Check each corner.", "2. Count the square marks."],
          "Frame: “It has 2 right angles.”", "Put the checker in each corner.", "Writing 4. Response: “Check the slanted corners.”",
          tell="“Check all 4 corners.”", tools=[SH("trapezoid", show=("angles",))]),
        N("In this problem we circle all the rectangles, rhombuses and squares.", "A and F are rectangles, C is a rhombus, E is a turned square.",
          ["1. Check each shape for right angles.", "2. Check for 4 equal sides.", "3. Circle the ones that fit."], "Frame: “E is a square. It is turned.”",
          "Cross out the shapes that are not quadrilaterals first.", "Circling the kite. Response: “Are its 4 sides equal?”",
          tell="“Circle all. A turned shape keeps its name.”", tools=[SH("rectangle", "rhombus", "square", "kite")]),
        N("In this problem we write attributes.", "A trapezoid has 4 sides and exactly 1 pair of parallel sides.", ["1. Count the sides.", "2. Count the pairs of arrows."],
          "Frame: “It has 1 pair of parallel sides.”", "Lay 2 pencils on the arrows.", "Writing 2 pairs. Response: “Are the slanted sides parallel?”",
          tell="“Count sides, then parallel pairs.”", tools=[SH("trapezoid")]),
        N("In this problem we explain Luay's mistake.", "4 equal sides but no right angles: a rhombus, not a square.",
          ["1. Check the corners.", "2. Circle False.", "3. Write rhombus."], "Frame: “It is a rhombus. It has no right angles.”", "Use the checker on a corner.",
          "Agreeing with Luay. Response: “What else does a square need?”", tell="“A square needs right angles too.”", tools=[SH("rhombus", "square")]),
        N("In this problem we draw shapes.", "Quadrilaterals have 4 straight sides; the others must not (3 sides, 5 sides).",
          ["1. Join 4 dots for a quadrilateral.", "2. Draw a different one.", "3. Join 3 or 5 dots for the others."],
          "Frame: “This is a quadrilateral. It has 4 sides.”", "Use a geoboard first, then copy it.", "Drawing 2 rectangles of the same kind. Response: “Make them different.”",
          tell="“Use a ruler. Join the dots.”", reveals="Knows the definition well enough to make examples. Skip if overloaded.", tools=[{"k": "dots"}]),
        N("In this problem we use clues.", "4 right angles but the sides are not all equal: a rectangle.", ["1. Read each clue.", "2. Cross out the shapes that do not fit.", "3. Circle b."],
          "Frame: “It is a rectangle because ___.”", "Hold shape cards; remove each card a clue rules out.", "Circling square. Response: “Are the sides all equal?”",
          tell="“Check every clue.”", reveals="Names a shape from its attributes. Skip if overloaded.", tools=[SH("square", "rectangle", "rhombus")]),
    ],
    "exit": [
        N("In this problem we circle all the rectangles, rhombuses and squares.", "A is a square, C is a rhombus.", ["Check each shape."], "Read the question aloud.",
          "Read aloud; no prompting.", "Circling the kite. Note it.", reveals="Sorts quadrilaterals by attributes."),
        N("In this problem we name a shape from clues.", "4 equal sides, no right angles: rhombus.", ["Read the clues."], "Read the question aloud.",
          "Read aloud.", "Circling square. Note it.", reveals="Uses all the attributes, not one."),
    ],
})

# ---------- 27 Nov gap fix: warm-up box notes, a support card and tools on every problem (defs/_g3gap.py)
from defs._g3gap import done, S, W, wmul, wsub, SH, NL, GRID  # noqa: E402

SA = lambda *n: SH(*n, show=("sides", "angles"))
TEST = "Fold a paper corner to test for right angles. Lay a ruler on the sides to compare lengths."


def nm(shape, clues):
    """support card: name one quadrilateral from its attributes."""
    return S([f"Make the shape on a geoboard or with straws.", TEST, f"Check the clues: {clues}. It is a {shape}."],
             ["Trace the shape. Mark equal sides with the same tick mark. Mark right angles with a small square.", "Read the marks to name it."],
             "“Count the sides. Check the angles. Check which sides are equal.”", [SA(shape)])


done(L, warm=[
    wmul(9, 4),
    W("In this box we subtract 1,000 dh − 650 dh.", ["Count on from 650 to 700: 50.", "Count on from 700 to 1,000: 300.", "50 + 300 = 350 dh."],
      "Subtraction is the difference: count on to friendly numbers.", "Frame: “1,000 − 650 = ___.”", "Use a number line from 650 to 1,000.",
      "Writing 450 or 1,650. Response: “Count on from 650 to 1,000.”", [NL(600, 1000, 50, labels="all", jumps=[[650, 700, "+50"], [700, 1000, "+300"]])],
      S(["Show 1,000 dh as 10 piles of 100 dh. Take away 650 dh: break 1 pile.", "Count what is left: 350 dh."], ["Draw a number line from 650 to 1,000.", "Jump +50, then +300."], "“Count on to a friendly number first.”",
        [NL(600, 1000, 50, labels="all", jumps=[[650, 700, "+50"], [700, 1000, "+300"]])])),
    W("In this box we multiply 4 × 5 cm: the perimeter of a square.", ["A square has 4 equal sides.", "4 sides of 5 cm: 4 × 5.", "20 cm."],
      "Perimeter of a square: 4 times one side.", "Frame: “4 sides of 5 cm is ___ cm.”", "Make a square with 4 straws of 5 cm.",
      "Writing 9 (4 + 5) or 25. Response: “4 sides of 5. Count in 5s.”", [GRID(5, 5)],
      S(["Make a square with 4 straws of 5 cm.", "Lay them end to end: 5, 10, 15, 20."], ["Draw the square. Write 5 on each side.", "Count in 5s: 20."], "“4 equal sides of 5 cm.”", [GRID(5, 5)])),
    W("In this box we round 4,385 to the nearest 100.", ["4,385 is between 4,300 and 4,400.", "The tens digit is 8: 5 or more rounds up.", "4,400."],
      "Find the 2 hundreds on each side. Which is nearer?", "Frame: “4,385 is nearer ___.”", "Use a number line from 4,300 to 4,400.",
      "Writing 4,390 (nearest 10). Response: “Nearest 100: look at the tens.”", [NL(4300, 4400, 10, labels=[4300, 4350, 4400], marks=[4385])],
      S(["Make a floor line from 4,300 to 4,400. Stand on 4,385.", "Walk to the nearer end: 4,400."], ["Draw the line. Mark the halfway 4,350.", "4,385 is past halfway."], "“4,385 is nearer 4,400.”", [NL(4300, 4400, 10, labels=[4300, 4350, 4400], marks=[4350, 4385])])),
], sup={
    "prereq": [
        S(["Make the shape with straws.", "Count the straws: 5."], ["Trace it. Check off each side.", "5 tick marks."], "“Count each side once.”", [SH("pentagon")]),
        S(["Put a paper corner in each corner of a book.", "It fits 4 times."], ["Draw a rectangle. Draw a small square in each corner.", "Count: 4."], "“A rectangle has 4 right angles.”", [SA("rectangle")]),
        S(["Make the shape with 3 straws.", "3 sides, 3 corners: a triangle."], ["Trace it. Check off each side: 3.", "Tri means 3."], "“3 sides is a triangle.”", [SH("triangle")]),
    ],
    "ido": [
        S(["Make each shape with straws. Count the straws.", "4 straws and closed: a quadrilateral."], ["Trace each shape. Check off each side.", "Circle the shapes with 4 tick marks and no gaps."], "“Quad means 4: 4 straight sides.”", [SH("pentagon", "square", show=("sides", "vertices"))]),
        nm("rectangle", "4 sides, 4 right angles, opposite sides equal"),
        nm("rhombus", "4 equal sides, no right angles"),
    ],
    "wedo": [
        S(["Make each shape with straws. Count the straws.", "Keep the shapes with 4 straight sides."], ["Trace each shape. Check off each side.", "Circle the shapes with 4 tick marks."], "“4 straight sides: a quadrilateral.”", [SH("square", "kite", "hexagon", "trapezoid")]),
        nm("trapezoid", "4 sides, 1 pair of parallel sides"),
        S(["Make a square and a rectangle with straws.", "Test the corners of the square: 4 right angles, just like a rectangle."], ["Draw both. Mark the right angles.", "The square has every rectangle mark, and its sides are equal too."], "“A square is a special rectangle.”", [SA("square", "rectangle")]),
        S(["Make the shape with straws.", TEST], ["Trace it. Mark equal sides and right angles.", "Write 2 things you see: 4 sides, 4 right angles."], "“Attributes are the sides and angles.”", [SA("rectangle")]),
    ],
    "youdo": [
        nm("square", "4 equal sides, 4 right angles"),
        nm("parallelogram", "2 pairs of parallel sides, opposite sides equal, no right angles"),
        S(["Make the shape on a geoboard.", "Test each corner with a paper corner. Count the ones that fit: 2."], ["Trace it. Draw a small square in each right angle.", "Count the small squares."], "“Test every corner.”", [SH("trapezoid", show=("angles",))]),
        S(["Make each shape with straws.", TEST, "Keep the rectangles, rhombuses and squares."], ["Trace each shape. Mark equal sides and right angles.", "Circle the shapes you keep."], "“Check the sides and the angles.”", [SA("rectangle", "rhombus", "square", "kite")]),
        S(["Make the shape with straws.", "Lay a ruler along the top and the bottom: they never meet."], ["Trace it. Draw arrows on the parallel sides.", "Write: 4 sides, 1 pair of parallel sides."], "“Parallel sides never meet.”", [SA("trapezoid")]),
        S(["Make the shape with 4 equal straws.", "Test the corners: no right angles."], ["Draw a square and a rhombus.", "Both have 4 equal sides. Only the square has right angles."], "“4 equal sides is not enough for a square.”", [SA("rhombus", "square")]),
        S(["Make 2 shapes with 4 straws each: a square and a kite.", "Make 2 shapes with 3 and 5 straws."], ["Draw them on dot paper.", "Check off the sides to check."], "“A quadrilateral has 4 sides.”", [{"k": "dots"}]),
        S(["Make the shape: 4 sides, 4 right angles, sides not all equal.", "That is a rectangle, not a square."], ["Draw it on grid paper: 2 long sides, 2 short sides.", "Mark the right angles."], "“4 right angles and unequal sides: a rectangle.”", [SA("square", "rectangle", "rhombus")]),
    ],
    "exit": [
        S(["Make each shape with straws.", TEST, "Keep the rectangles, rhombuses and squares."], ["Trace each shape. Mark equal sides and right angles.", "Circle the shapes you keep."], "“Check the sides and the angles.”", [SA("square", "trapezoid", "rhombus", "kite")]),
        nm("rhombus", "4 equal sides, no right angles"),
    ],
})

# ---------- best tools (G3 best-tools wave, 27 Nov; handoff/team/BESTTOOLS.md) ----------
# Each problem's 2-3 best tools, best first, pre-loaded with its own numbers (rank 1 = the model that shows the
# problem's structure; planned tools show as coming soon, at least one built tool in every row), then the Visual /
# concrete support card's (concrete_tool, visual_tool). Called last, after any no_slash / post-processing.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "array", "rows": 9, "cols": 4, "showTotal": True}, {"k": "countingstick", "step": 4, "ask": [9]}, {"k": "multchart", "col": 4, "hit": [9, 4]}],
        [{"k": "numberline", "from": 600, "to": 1000, "step": 50, "labels": "all", "jumps": [[650, 700, "+50"], [700, 1000, "+300"]]}, {"k": "barmodel", "mode": "partwhole", "whole": 1000, "parts": [650, "?"], "answer": 350}, {"k": "column", "op": "-", "a": 1000, "b": 650, "mode": "steps"}],
        [{"k": "grid", "cols": 5, "rows": 5}, {"k": "areatiles", "cols": 5, "rows": 5}, {"k": "geoboard", "size": 6}],
        [{"k": "numberline", "from": 4300, "to": 4400, "step": 10, "labels": [4300, 4350, 4400], "marks": [4385]}, {"k": "zoomline", "n": 4385, "from": 4300, "to": 4400, "showHalf": True}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 4385}],
    ],
    "prereq": [
        [{"k": "shapes2d", "shapes": ["pentagon"], "show": ["sides"]}, {"k": "geoboard", "size": 6, "shapes": [[[1, 0], [3, 0], [4, 2], [2, 4], [0, 2]]], "show": ["sides", "angles"]}],
        [{"k": "shapes2d", "shapes": ["rectangle"], "show": ["angles"]}, {"k": "geoboard", "size": 6, "shapes": [[[0, 0], [4, 0], [4, 2], [0, 2]]], "show": ["sides", "angles"]}],
        [{"k": "shapes2d", "shapes": ["triangle"], "show": ["sides"]}, {"k": "geoboard", "size": 6, "shapes": [[[0, 0], [4, 0], [2, 3]]], "show": ["sides", "angles"]}],
    ],
    "ido": [
        [{"k": "shapes2d", "shapes": ["pentagon", "square"], "show": ["sides", "vertices"]}, {"k": "geoboard", "size": 9, "shapes": [[[1, 0], [3, 0], [4, 2], [2, 4], [0, 2]], [[5, 0], [8, 0], [8, 3], [5, 3]]], "show": ["sides", "angles"]}],
        [{"k": "shapes2d", "shapes": ["rectangle"], "show": ["sides", "angles"]}, {"k": "geoboard", "size": 6, "shapes": [[[0, 0], [4, 0], [4, 2], [0, 2]]], "show": ["sides", "angles"]}],
        [{"k": "shapes2d", "shapes": ["rhombus"], "show": ["sides", "angles"]}, {"k": "geoboard", "size": 6, "shapes": [[[2, 0], [4, 2], [2, 4], [0, 2]]], "show": ["sides", "angles"]}],
    ],
    "wedo": [
        [{"k": "shapes2d", "shapes": ["square", "kite", "hexagon", "trapezoid"], "show": ["sides"]}, {"k": "geoboard", "size": 9, "shapes": [[[0, 0], [3, 0], [3, 3], [0, 3]], [[6, 0], [8, 2], [6, 5], [4, 2]]], "show": ["sides", "angles"]}],
        [{"k": "shapes2d", "shapes": ["trapezoid"], "show": ["sides", "angles"]}, {"k": "geoboard", "size": 6, "shapes": [[[0, 0], [5, 0], [4, 2], [1, 2]]], "show": ["sides", "angles"]}],
        [{"k": "shapes2d", "shapes": ["square", "rectangle"], "show": ["sides", "angles"]}, {"k": "geoboard", "size": 9, "shapes": [[[0, 0], [3, 0], [3, 3], [0, 3]], [[4, 0], [8, 0], [8, 2], [4, 2]]], "show": ["sides", "angles"]}],
        [{"k": "shapes2d", "shapes": ["rectangle"], "show": ["sides", "angles"]}, {"k": "geoboard", "size": 6, "shapes": [[[0, 0], [4, 0], [4, 2], [0, 2]]], "show": ["sides", "angles"]}],
    ],
    "youdo": [
        [{"k": "shapes2d", "shapes": ["square"], "show": ["sides", "angles"]}, {"k": "geoboard", "size": 6, "shapes": [[[0, 0], [3, 0], [3, 3], [0, 3]]], "show": ["sides", "angles"]}],
        [{"k": "shapes2d", "shapes": ["parallelogram"], "show": ["sides", "angles"]}, {"k": "geoboard", "size": 6, "shapes": [[[0, 0], [3, 0], [4, 2], [1, 2]]], "show": ["sides", "angles"]}],
        [{"k": "shapes2d", "shapes": ["trapezoid"], "show": ["angles"]}, {"k": "geoboard", "size": 6, "shapes": [[[0, 0], [5, 0], [4, 2], [1, 2]]], "show": ["sides", "angles"]}],
        [{"k": "shapes2d", "shapes": ["rectangle", "rhombus", "square", "kite"], "show": ["sides", "angles"]}, {"k": "geoboard", "size": 10, "shapes": [[[0, 0], [4, 0], [4, 2], [0, 2]], [[7, 0], [9, 2], [7, 4], [5, 2]]], "show": ["sides", "angles"]}],
        [{"k": "shapes2d", "shapes": ["trapezoid"], "show": ["sides", "angles"]}, {"k": "geoboard", "size": 6, "shapes": [[[0, 0], [5, 0], [4, 2], [1, 2]]], "show": ["sides", "angles"]}],
        [{"k": "shapes2d", "shapes": ["rhombus", "square"], "show": ["sides", "angles"]}, {"k": "geoboard", "size": 9, "shapes": [[[2, 0], [4, 2], [2, 4], [0, 2]], [[5, 0], [8, 0], [8, 3], [5, 3]]], "show": ["sides", "angles"]}],
        [{"k": "geoboard", "size": 6}, {"k": "dots"}],
        [{"k": "shapes2d", "shapes": ["square", "rectangle", "rhombus"], "show": ["sides", "angles"]}, {"k": "geoboard", "size": 9, "shapes": [[[0, 0], [3, 0], [3, 3], [0, 3]], [[4, 0], [8, 0], [8, 2], [4, 2]]], "show": ["sides", "angles"]}],
    ],
    "exit": [
        [{"k": "shapes2d", "shapes": ["square", "trapezoid", "rhombus", "kite"], "show": ["sides", "angles"]}, {"k": "geoboard", "size": 10, "shapes": [[[0, 0], [3, 0], [3, 3], [0, 3]], [[4, 0], [9, 0], [8, 2], [5, 2]]], "show": ["sides", "angles"]}],
        [{"k": "shapes2d", "shapes": ["rhombus"], "show": ["sides", "angles"]}, {"k": "geoboard", "size": 6, "shapes": [[[2, 0], [4, 2], [2, 4], [0, 2]]], "show": ["sides", "angles"]}],
    ],
})
set_support_tools(L, {
    "warm": [
        ({"k": "array", "rows": 9, "cols": 4, "showTotal": True}, {"k": "array", "rows": 9, "cols": 4, "showTotal": True}),
        ({"k": "numberline", "from": 600, "to": 1000, "step": 50, "labels": "all", "jumps": [[650, 700, "+50"], [700, 1000, "+300"]]}, {"k": "numberline", "from": 600, "to": 1000, "step": 50, "labels": "all", "jumps": [[650, 700, "+50"], [700, 1000, "+300"]]}),
        ({"k": "geoboard", "size": 6}, {"k": "grid", "cols": 5, "rows": 5}),
        ({"k": "numberline", "from": 4300, "to": 4400, "step": 10, "labels": [4300, 4350, 4400], "marks": [4385]}, {"k": "numberline", "from": 4300, "to": 4400, "step": 10, "labels": [4300, 4350, 4400], "marks": [4385]}),
    ],
    "prereq": [
        ({"k": "geoboard", "size": 6, "shapes": [[[1, 0], [3, 0], [4, 2], [2, 4], [0, 2]]], "show": ["sides", "angles"]}, {"k": "shapes2d", "shapes": ["pentagon"], "show": ["sides"]}),
        ({"k": "shapes2d", "shapes": ["rectangle"], "show": ["sides", "angles"]}, {"k": "geoboard", "size": 6, "shapes": [[[0, 0], [4, 0], [4, 2], [0, 2]]], "show": ["sides", "angles"]}),
        ({"k": "geoboard", "size": 6, "shapes": [[[0, 0], [4, 0], [2, 3]]], "show": ["sides", "angles"]}, {"k": "shapes2d", "shapes": ["triangle"], "show": ["sides"]}),
    ],
    "ido": [
        ({"k": "geoboard", "size": 9, "shapes": [[[1, 0], [3, 0], [4, 2], [2, 4], [0, 2]], [[5, 0], [8, 0], [8, 3], [5, 3]]], "show": ["sides", "angles"]}, {"k": "shapes2d", "shapes": ["pentagon", "square"], "show": ["sides", "vertices"]}),
        ({"k": "geoboard", "size": 6, "shapes": [[[0, 0], [4, 0], [4, 2], [0, 2]]], "show": ["sides", "angles"]}, {"k": "shapes2d", "shapes": ["rectangle"], "show": ["sides", "angles"]}),
        ({"k": "geoboard", "size": 6, "shapes": [[[2, 0], [4, 2], [2, 4], [0, 2]]], "show": ["sides", "angles"]}, {"k": "shapes2d", "shapes": ["rhombus"], "show": ["sides", "angles"]}),
    ],
    "wedo": [
        ({"k": "geoboard", "size": 9, "shapes": [[[0, 0], [3, 0], [3, 3], [0, 3]], [[6, 0], [8, 2], [6, 5], [4, 2]]], "show": ["sides", "angles"]}, {"k": "shapes2d", "shapes": ["square", "kite", "hexagon", "trapezoid"], "show": ["sides"]}),
        ({"k": "geoboard", "size": 6, "shapes": [[[0, 0], [5, 0], [4, 2], [1, 2]]], "show": ["sides", "angles"]}, {"k": "shapes2d", "shapes": ["trapezoid"], "show": ["sides", "angles"]}),
        ({"k": "geoboard", "size": 9, "shapes": [[[0, 0], [3, 0], [3, 3], [0, 3]], [[4, 0], [8, 0], [8, 2], [4, 2]]], "show": ["sides", "angles"]}, {"k": "shapes2d", "shapes": ["square", "rectangle"], "show": ["sides", "angles"]}),
        ({"k": "geoboard", "size": 6, "shapes": [[[0, 0], [4, 0], [4, 2], [0, 2]]], "show": ["sides", "angles"]}, {"k": "shapes2d", "shapes": ["rectangle"], "show": ["sides", "angles"]}),
    ],
    "youdo": [
        ({"k": "geoboard", "size": 6, "shapes": [[[0, 0], [3, 0], [3, 3], [0, 3]]], "show": ["sides", "angles"]}, {"k": "shapes2d", "shapes": ["square"], "show": ["sides", "angles"]}),
        ({"k": "geoboard", "size": 6, "shapes": [[[0, 0], [3, 0], [4, 2], [1, 2]]], "show": ["sides", "angles"]}, {"k": "shapes2d", "shapes": ["parallelogram"], "show": ["sides", "angles"]}),
        ({"k": "geoboard", "size": 6, "shapes": [[[0, 0], [5, 0], [4, 2], [1, 2]]], "show": ["sides", "angles"]}, {"k": "shapes2d", "shapes": ["trapezoid"], "show": ["angles"]}),
        ({"k": "geoboard", "size": 10, "shapes": [[[0, 0], [4, 0], [4, 2], [0, 2]], [[7, 0], [9, 2], [7, 4], [5, 2]]], "show": ["sides", "angles"]}, {"k": "shapes2d", "shapes": ["rectangle", "rhombus", "square", "kite"], "show": ["sides", "angles"]}),
        ({"k": "geoboard", "size": 6, "shapes": [[[0, 0], [5, 0], [4, 2], [1, 2]]], "show": ["sides", "angles"]}, {"k": "shapes2d", "shapes": ["trapezoid"], "show": ["sides", "angles"]}),
        ({"k": "geoboard", "size": 9, "shapes": [[[2, 0], [4, 2], [2, 4], [0, 2]], [[5, 0], [8, 0], [8, 3], [5, 3]]], "show": ["sides", "angles"]}, {"k": "shapes2d", "shapes": ["rhombus", "square"], "show": ["sides", "angles"]}),
        ({"k": "geoboard", "size": 6}, {"k": "dots"}),
        ({"k": "shapes2d", "shapes": ["square", "rectangle", "rhombus"], "show": ["sides", "angles"]}, {"k": "shapes2d", "shapes": ["square", "rectangle", "rhombus"], "show": ["sides", "angles"]}),
    ],
    "exit": [
        ({"k": "geoboard", "size": 10, "shapes": [[[0, 0], [3, 0], [3, 3], [0, 3]], [[4, 0], [9, 0], [8, 2], [5, 2]]], "show": ["sides", "angles"]}, {"k": "shapes2d", "shapes": ["square", "trapezoid", "rhombus", "kite"], "show": ["sides", "angles"]}),
        ({"k": "geoboard", "size": 6, "shapes": [[[2, 0], [4, 2], [2, 4], [0, 2]]], "show": ["sides", "angles"]}, {"k": "shapes2d", "shapes": ["rhombus"], "show": ["sides", "angles"]}),
    ],
})
