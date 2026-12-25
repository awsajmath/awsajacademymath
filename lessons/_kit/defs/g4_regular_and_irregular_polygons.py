"""Grade 4 · Regular and irregular polygons (4.G.A.2, 5.G.B.3).
Sources: WRM Y5 Summer Block 1 (Shape) Step 9 teaching slides, worksheet, answers, true or false, TA pre-teach and its
Guide D teaching guide (Curriculum Hub). A polygon is a closed 2D shape with straight sides; it is regular only when
ALL its sides are equal AND all its angles are equal (a rhombus has equal sides but is irregular; a rectangle has equal
angles but is irregular). Pictures redrawn: regular polygons with equal-side marks, irregular look-alikes, a "house"
made of a square and an equilateral triangle (equal sides, unequal angles). CCSS test types added: circle the shapes
with acute angles AND box the shapes with parallel lines (G test Q5), circle all that apply, 3-option multiple choice,
true or false with "Explain why". Year build yb53 (24 Nov)."""
from defs._yb53 import (gd, N, attach, finish_warm, guide, big, fr, pick, wq, Wm, calc, TF, choices, keep_amounts,
                        mc, lines, tri, row)
from defs._yb48 import angle, regpoly

SQ = [(0, 0), (2, 0), (2, 2), (0, 2)]
RECT = [(0, 0), (3, 0), (3, 1.6), (0, 1.6)]
RHOM = [(0, 0), (2, 0), (3, 1.732), (1, 1.732)]
TRAP = [(0.8, 0), (2.2, 0), (3, 1.6), (0, 1.6)]
PARA = [(0.8, 0), (3, 0), (2.2, 1.4), (0, 1.4)]
EQT = [(0, 1.732), (2, 1.732), (1, 0)]
HOUSE = [(0, 1.732), (1, 0), (2, 1.732), (2, 3.732), (0, 3.732)]
IRR6 = dict(irregular=[1, 0.7, 1.05, 0.8, 1.1, 0.72], ticks=False)
IRR5 = dict(irregular=[1, 0.75, 1.1, 0.8, 0.95], ticks=False)
S2D = lambda *n: {"k": "shapes2d", "shapes": list(n)}
REG = pick("regular", "irregular")

WARM4 = [
    calc("8 × 9 =", "72", "Multiplication", "fluency"),
    Wm(wq("How many minutes are in 1 hour?", None, "{B} minutes"), "60", "How many minutes are in 1 hour?", "Time", "earlier grade"),
    Wm(wq("Circle the fraction equal to 1/2.", None, None) + choices(["2/4", "2/3", "3/4"]), "2/4", "Which fraction is equal to 1/2: 2/4, 2/3 or 3/4?", "Fractions", "earlier grade"),
    Wm(big("Round 4,672 to the nearest 100.") + big("{B}"), "4,700", "Round 4,672 to the nearest 100.", "Rounding", "last term"),
]

L = dict(
    id="G4_Regular_and_irregular_polygons", warm_h=30, check_h=46,
    tools=["shapes2d", "angle", "protractor", "grid"],
    grade="Grade 4",
    title="Regular and irregular polygons",
    ican="I can tell if a polygon is regular or irregular.",
    ccss="4.G.A.2, 5.G.B.3",
    wrm="WRM Year 5 · Summer Block 1 · Step 9",
    prereq=[
        dict(q=wq("Is a circle a polygon?", None, pick("yes", "no")), a="no", slide="Is a circle a polygon?"),
        dict(q=wq("How many sides does a hexagon have?", None, "{B}"), a="6", slide="How many sides does a hexagon have?"),
        dict(q=wq("Is this angle acute?", angle(60, R=80), pick("yes", "no")), a="yes", slide="Is a 60° angle acute?"),
    ],
    intro=dict(
        vocab=[("polygon", "a closed 2D shape with straight sides"), ("regular", "all sides equal and all angles equal"),
               ("irregular", "not regular: sides or angles not all equal")],
        svg=row([regpoly(5, R=80), regpoly(5, R=80, **IRR5)], gap=50),
        rule="A is a regular pentagon: all 5 sides are equal and all 5 angles are equal. B is an irregular pentagon: its sides and angles are not all equal.",
        stem="It is regular because all the sides are equal and all the angles are equal.",
    ),
    ido=[
        dict(prompt="Regular or irregular? Circle the word for each.", svg=row([tri(SQ, s=55, ticks=[1, 1, 1, 1], right=0), tri(RECT, s=45, labels=["6 cm", "3 cm", None, None], right=0)], gap=40),
             work=fr("A " + REG) + fr("B " + REG), a="A regular; B irregular",
             notes="A square: 4 equal sides, 4 right angles: regular. A rectangle: 4 right angles but the sides are not all equal: irregular."),
        dict(prompt="This rhombus has 4 equal sides. Circle regular or irregular. Explain.", svg=tri(RHOM, s=55, ticks=[1, 1, 1, 1]),
             work=fr(REG) + fr("because") + lines(1), a="Irregular. The sides are equal but the angles are not.",
             notes="Equal sides alone are not enough. 2 angles are small (60°) and 2 are big (120°): irregular."),
        dict(prompt="Each angle of this pentagon is 108°. Circle regular or irregular. Explain.", svg=regpoly(5, R=90),
             work=fr(REG) + fr("because") + lines(1), a="Regular. All sides are equal and all angles are 108°.",
             notes="The marks show 5 equal sides. Every angle is 108°: equal angles. Both rules: regular."),
    ],
    wedo=[
        dict(wide=True, prompt="1. Circle the shapes with acute angles. 2. Draw a box around the shapes with parallel lines.",
             svg=row([tri(TRAP, s=42), regpoly(5, R=60, ticks=False), tri(EQT, s=45), tri(PARA, s=42)], gap=34),
             work=fr("acute angles: {S}, {S}, {S}") + fr("parallel lines: {S}, {S}"), a="acute: A, C, D; parallel: A, D",
             notes="Acute: the trapezoid's bottom corners, every corner of the triangle, 2 corners of the parallelogram. The pentagon's angles are 108°. Parallel: the trapezoid's top and bottom, both pairs in the parallelogram."),
        dict(wide=True, prompt="Sort the shapes. Write the letters.",
             svg=row([regpoly(6, R=55), regpoly(6, R=55, **IRR6), tri(EQT, s=45, ticks=[1, 1, 1]), tri(RECT, s=38, right=0)], gap=34),
             work=fr("regular: {S}, {S} &nbsp; irregular: {S}, {S}"), a="regular: A, C; irregular: B, D",
             notes="A and C: equal-side marks and equal angles. B: sides not equal. D: a rectangle, sides not all equal."),
        dict(prompt="A triangle is always regular. Circle True or False. Explain.", work=TF + fr("because") + lines(1),
             a="False. Only an equilateral triangle is regular.", notes="An equilateral triangle has equal sides and equal angles. Isosceles and scalene triangles do not."),
        dict(prompt="A square and an equilateral triangle make this shape. All sides are equal. Circle regular or irregular. Explain.", svg=tri(HOUSE, s=50, ticks=[1, 1, 1, 1, 1]),
             work=fr(REG) + fr("because") + lines(1), a="Irregular. The sides are equal but the angles are not (90°, 150°, 60°).",
             notes="Joining 2 regular shapes does not make a regular shape. The angles are 60°, 150° and 90°: not equal."),
    ],
    youdo=[
        dict(stars=1, prompt="Circle regular or irregular for this hexagon.", svg=regpoly(6, R=80), work=fr(REG), a="regular"),
        dict(stars=1, prompt="Circle regular or irregular for this rectangle.", svg=tri(RECT, s=60, fs=30, labels=["6 cm", "3 cm", None, None], right=0), work=fr(REG), a="irregular"),
        dict(stars=1, prompt="What makes a polygon regular? Circle the answer.",
             work=mc(["all sides equal", "all sides equal and all angles equal", "all angles equal"]), a="b) all sides equal and all angles equal"),
        dict(stars=2, wide=True, prompt="Circle all the regular polygons.",
             svg=row([tri(SQ, s=45, ticks=[1, 1, 1, 1], right=0), tri(RHOM, s=40, ticks=[1, 1, 1, 1]), regpoly(8, R=58), regpoly(5, R=58, **IRR5)], gap=30),
             work=fr("{S}, {S}"), a="A and C"),
        dict(stars=2, prompt="A shape has 5 equal sides. Its angles are not all equal. Circle regular or irregular. Explain.", work=fr(REG) + fr("because") + lines(1),
             a="Irregular. The angles must be equal too."),
        dict(stars=2, prompt="A regular octagon has sides of 4 cm. 1. Write the number of sides. 2. Find the perimeter.", svg=regpoly(8, side=4, R=70),
             work=fr("{S} sides") + fr("{S} cm"), a="8 sides; 32 cm"),
        dict(stars=3, prompt="Draw an irregular quadrilateral on the grid.", multistep=True, a="any 4-sided shape with sides or angles not all equal"),
        dict(stars=3, prompt="Draw a shape with 4 equal sides that is not regular.", multistep=True, a="a rhombus (equal sides, angles not 90°)"),
    ],
    exit=[
        dict(wide=True, prompt="Complete the 2 rules for a regular polygon.", work=fr("All the sides are {B}.") + fr("All the angles are {B}."), a="equal; equal"),
        dict(wide=True, prompt="A shape has 5 equal sides. The angles are not all equal. Circle.", work=fr(REG), a="irregular"),
    ],
)
L["student_intro"] = "In this lesson we will tell if a polygon is regular or irregular. We check the sides and the angles."
finish_warm(L, WARM4, "Split 8 × 9 into 8 × 10 − 8; show 1 hour on a clock; lay 2 quarter strips on a half strip; mark 4,650 halfway on a number line.")

L["guide_src"] = "Guide D · WRM Y5 · Summer · Block 1 · Step 9 · Regular and irregular polygons"
L["guide_url"] = "https://drive.google.com/file/d/1chPo0gygBFpd1JjlcCYXQd54UNUv1SNg/view"
L["guide"] = guide(
    one="A polygon is regular only when all its sides are equal AND all its angles are equal; equal sides alone is not enough: “It is regular because all the sides are equal and all the angles are equal.”",
    dnm="both conditions. A rhombus (equal sides) and a rectangle (equal angles) are irregular. Joining 2 regular shapes does not make a regular shape.",
    model="Shapes with equal-side marks and angle sizes; a regular pentagon (all 108°) next to a rhombus (60° and 120°).",
    avoid="Saying regular means “normal” or “looks nice”. Judging by eye without marks or measures.",
    strands=["multiplication (fluency)", "time (earlier grade)", "fractions (earlier grade)", "rounding (last term)"],
    checks=["A circle is not a polygon.", "A hexagon has 6 sides.", "A 60° angle is acute."],
    gate="if students cannot say what a polygon is or name angles, run the instructional assistant pre-teach (polygon or not; right, acute, obtuse) first.",
    vocab=[("polygon", "a closed 2D shape with straight sides"), ("regular", "all sides equal and all angles equal"), ("irregular", "not regular: sides or angles not all equal")],
    words=["“Are all the sides equal? How do you know?”", "“Are all the angles equal? How do you know?”",
           "“Both? Then it is regular.”", "“Equal sides only: is that enough?”"],
    routine="Check it is a polygon, check the sides (marks or lengths), check the angles (marks or degrees), say regular or irregular with both reasons.",
    route=["Polygon or not: closed, straight sides.", "Sort shapes by equal sides first.", "Add the angle rule: pentagon 108° all; rhombus 60° and 120°.",
           "A rectangle: equal angles, unequal sides: irregular.", "Joined shapes: equal sides but unequal angles.", "Draw irregular shapes on a grid."],
    ido_watch=["<b>Calls the rhombus regular (equal sides):</b> “Check the angles too. Are they all the same?”",
               "<b>Calls the rectangle regular (right angles):</b> “Are all 4 sides the same length?”"],
    talk="Partner A checks the sides, partner B the angles. Together: “It is ___ because ___.” Swap.",
    wedo_watch=["<b>Marks only one property on each shape:</b> “Two jobs: circle for acute, box for parallel.”", "<b>Says all triangles are regular:</b> “Is an isosceles triangle regular?”"],
    stuck="Use paper shapes: fold or overlay to compare sides; compare angles with a paper corner or an angle tester.",
    indep="Check every student's first ★ problem within 2 minutes. Rulers and angle testers on the tables. Read each question aloud.",
    skip="Protect: regular needs equal sides AND equal angles. Leave the ★★★ drawing until classifying is secure.",
    exits=["equal; equal: states both conditions.", "irregular: applies the angle condition."],
    show="Show the rhombus. “Equal sides: is it regular?” (No: the angles are 60° and 120°.)",
    stems="“It is regular because all the sides are equal and all the angles are equal.” “It is irregular because ___ are not equal.”",
    support="Paper polygons, rulers, angle testers or protractors, grid paper.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: polygon, regular, irregular.",
                      point="A regular polygon needs 2 things: all sides equal and all angles equal. If either is missing, it is irregular.",
                      ell="Trace the closed outline: “polygon”. Touch equal marks and equal corners: “regular”. Point to a different side: “irregular”. Students echo.",
                      student="“It is regular because all the sides are equal and all the angles are equal.” Choral, partner, alone.",
                      tier2="Compare a paper square and a paper rhombus: lay one side on another, then one corner on another.")

NOTES = {
    "prereq": [
        N("In this problem we check a polygon.", "A polygon has straight sides; a circle is curved.", ["Is it closed? Yes.", "Straight sides? No.", "Not a polygon."],
          "Frame: “It is not a polygon because it curves.”", "Trace a circle.", "Saying yes. Response: “Are there straight sides?”", tools=[S2D("circle")]),
        N("In this problem we count sides.", "Hexa means 6.", ["Draw a hexagon.", "6 sides."], "Frame: “A hexagon has 6 sides.”", "Use a pattern block hexagon.",
          "Writing 8. Response: “Count again.”", tools=[S2D("hexagon")]),
        N("In this problem we check an angle.", "Acute means less than a right angle.", ["Compare with a paper corner.", "It is smaller: acute."],
          "Frame: “It is acute.”", "Use a paper corner.", "Saying no. Response: “Is it smaller than the corner?”", stuck="Gate: if this is not secure, run the instructional assistant pre-teach first.",
          tools=[{"k": "angle", "deg": 60}]),
    ],
    "ido": [
        N("In this problem we check 2 shapes.", "Regular needs equal sides and equal angles. The square has both; the rectangle has only equal angles.",
          ["A: 4 equal sides, 4 right angles: regular.", "B: right angles, but 6 cm and 3 cm: irregular."], "Point: “sides”, “angles”.",
          "Lay paper strips on the sides.", "Calling B regular. Response: “Are the sides all equal?”", say="“Are all the sides equal? All the angles?”",
          student="“A is regular because ___.”", tools=[S2D("square", "rectangle")]),
        N("In this problem the sides are equal.", "Equal sides are not enough: the rhombus has 2 small and 2 big angles.", ["Sides: equal.", "Angles: 60° and 120°.", "Irregular."],
          "Frame: “It is irregular because the angles are not equal.”", "Put a paper corner on 2 different angles.", "Saying regular. Response: “Check the angles.”",
          tools=[S2D("rhombus"), {"k": "protractor", "deg": 60}]),
        N("In this problem we check a pentagon.", "5 equal sides and every angle 108°: both rules, so regular.", ["Sides: 5 marks.", "Angles: all 108°.", "Regular."],
          "Frame: “It is regular because ___ and ___.”", "Measure 2 angles with a protractor.", "Giving only one reason. Response: “Say both.”",
          tools=[S2D("regular pentagon"), {"k": "protractor", "deg": 108}]),
    ],
    "wedo": [
        N("In this problem we mark 2 properties.", "Two jobs on the same shapes: circle for acute angles, box for parallel lines.",
          ["Acute: A, C, D (the pentagon's angles are 108°).", "Parallel: A (top and bottom), D (2 pairs).", "Some shapes get both."], "Frame: “___ has acute angles.”",
          "Use a paper corner for angles and 2 rulers for parallel lines.", "Doing only one job. Response: “2 jobs: circle and box.”",
          tools=[S2D("trapezoid", "regular pentagon", "equilateral triangle", "parallelogram")]),
        N("In this problem we sort shapes.", "Regular: equal-side marks and equal angles. Irregular: anything else.", ["A: regular hexagon.", "B: irregular.", "C: equilateral: regular.", "D: rectangle: irregular."],
          "Frame: “___ is regular because ___.”", "Cover all but one shape.", "Putting D in regular. Response: “Are the sides equal?”", tools=[S2D("regular hexagon", {"name": "hexagon", "regular": False}, "equilateral triangle", "rectangle")]),
        N("In this problem we check a statement.", "Only an equilateral triangle has equal sides and angles. Others are irregular.", ["Equilateral: regular.", "Isosceles: no.", "False."],
          "Frame: “It is false because ___.”", "Show 3 kinds of triangle.", "Circling true. Response: “Is a scalene triangle regular?”", tools=[S2D("equilateral triangle", "isosceles triangle", "scalene triangle")]),
        N("In this problem we join 2 regular shapes.", "All sides equal, but the angles are 60°, 150° and 90°: irregular.", ["Sides: equal.", "Angles: not equal.", "Irregular."],
          "Frame: “It is irregular because ___.”", "Build it with pattern blocks (square and triangle).", "Saying regular. Response: “Compare the top angle with a bottom one.”",
          tools=[{"k": "patternblocks", "set": "blocks", "pieces": ["square", "triangle"]}]),
    ],
    "youdo": [
        N("In this problem we check a hexagon.", "Equal marks and equal angles: regular.", ["Sides equal.", "Angles equal.", "Regular."], "Frame: “It is regular.”",
          "Use a pattern block hexagon.", "Circling irregular. Response: “Check the marks.”", tell="“Check sides. Check angles.”", tools=[S2D("regular hexagon")]),
        N("In this problem we check a rectangle.", "6 cm and 3 cm: sides not equal: irregular.", ["Angles equal.", "Sides not equal.", "Irregular."], "Frame: “It is irregular because ___.”",
          "Compare 2 sides.", "Circling regular (right angles). Response: “Both rules.”", tell="“Both rules must be true.”", tools=[S2D("rectangle")]),
        N("In this problem we choose the rule.", "Regular needs both equal sides and equal angles.", ["Read each choice.", "Circle b)."], "Read each choice aloud.",
          "Use the vocab card.", "Circling a). Response: “Is a rhombus regular?”", tell="“Think of the rhombus.”", tools=[S2D("rhombus", "rectangle", "square")]),
        N("In this problem we circle all that apply.", "Check both rules on each shape.", ["A: square: regular.", "B: rhombus: irregular.", "C: octagon: regular.", "D: irregular pentagon."],
          "Frame: “___ is regular.”", "Check marks and angles.", "Circling B. Response: “Angles too.”", tell="“Check every shape. Circle all that are regular.”",
          tools=[S2D("square", "rhombus", "regular octagon")]),
        N("In this problem we explain.", "Equal sides but not equal angles: irregular.", ["Sides: yes.", "Angles: no.", "Irregular."], "Frame: “It is irregular because ___.”",
          "Draw it with uneven angles.", "Saying regular. Response: “What about the angles?”", tell="“Check both rules.”", tools=[S2D({"name": "pentagon", "regular": False})]),
        N("In this problem we find a perimeter.", "Regular octagon: 8 equal sides of 4 cm. 8 × 4 = 32 cm.", ["8 sides.", "8 × 4 = 32.", "32 cm."], "Frame: “The perimeter is ___ cm.”",
          "Count the sides.", "Writing 12 (4 + 8). Response: “8 sides of 4 cm.”", tell="“Count the sides. Multiply.”", tools=[S2D("regular octagon")]),
        N("In this problem we draw an irregular quadrilateral.", "4 straight sides; make the sides or the angles not all equal.", ["Draw 4 sides.", "Make them different lengths.", "Close the shape."],
          "Frame: “It is irregular because ___.”", "Use grid lines and a ruler.", "Drawing a square. Response: “A square is regular.”",
          tell="“Make the sides different.”", reveals="Builds from the definition.", tools=[{"k": "grid", "cols": 10, "rows": 6}]),
        N("In this problem we draw a rhombus.", "4 equal sides but angles not 90°: a slanted square (rhombus).", ["Draw a side 5 squares across.", "From each end go 3 right and 4 up.", "Join the top: 5 squares across.", "Every side is 5 units long."],
          "Frame: “The sides are equal but the angles are not.”", "Use a pattern block rhombus to trace.", "Drawing a square. Response: “Tilt it so the corners are not square.”",
          tell="“Equal sides. Corners not square.”", reveals="Separates the 2 rules. Skip if overloaded.", tools=[{"k": "patternblocks", "set": "blocks", "pieces": ["blue rhombus"]}]),
    ],
    "exit": [
        N("In this problem we state the rule.", "equal; equal.", ["Sides equal.", "Angles equal."], "Read the question aloud.", "Read aloud.",
          "Writing only sides. Note it; do not correct now.", tools=[S2D("regular hexagon", "rhombus")], reveals="Knows both conditions."),
        N("In this problem we apply the rule.", "irregular.", ["Angles not equal."], "Read the question aloud.", "Read aloud.",
          "Circling regular. Note it for tomorrow.", tools=[S2D({"name": "pentagon", "regular": False})], reveals="Applies the angle condition."),
    ],
}

# ---- 26 Nov (QA qw7): Visual / concrete support card on every problem; warm-up wording and tools (pre-loaded)
def S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


SA = lambda *n: {"k": "shapes2d", "shapes": list(n), "show": ["sides", "angles"]}
PROT = lambda d: {"k": "protractor", "deg": d}
SUP = {
    "prereq": [
        S(["Hold a paper circle and a paper square.", "Run a finger around each: the circle has no straight sides."], ["Draw both. Mark the straight sides of the square."],
          "“A polygon has straight sides. A circle curves.”", [S2D("circle", "square")]),
        S(["Hold a hexagon pattern block.", "Put a counter on each side: 6."], ["Draw the hexagon. Number the sides 1 to 6."],
          "“Hexa means 6.”", [SA("hexagon")]),
        S(["Fold a paper corner: a right angle.", "Put it on the 60° angle: the angle is smaller."], ["Draw a right angle mark next to the 60° angle."],
          "“Acute: smaller than a right angle.”", [{"k": "angle", "deg": 60}]),
    ],
    "ido": [
        S(["Lay paper strips on the 4 sides of a paper square: all the same.", "Put a paper corner in each angle: all right angles.", "Do the same for the rectangle: 2 long and 2 short sides."],
          ["Mark equal sides with tick marks. Mark right angles with squares."], "“Regular: equal sides AND equal angles.”", [SA("square", "rectangle")]),
        S(["Hold a rhombus pattern block (blue). Measure the sides: equal.", "Put the narrow corner on the wide corner: they do not match."],
          ["Draw the rhombus. Write 60° and 120° in the corners."], "“Equal sides are not enough. The angles must match too.”", [SA("rhombus"), PROT(120)]),
        S(["Cut out a regular pentagon. Fold it to match sides: all equal.", "Measure 2 angles with a protractor: both 108°."], ["Mark 5 equal-side tick marks. Write 108° in each corner."],
          "“Both rules are true: regular.”", [SA("regular pentagon"), PROT(108)]),
    ],
    "wedo": [
        S(["Put a paper corner in each angle: smaller means acute.", "Lay 2 rulers along 2 sides: if they never meet, they are parallel."],
          ["Shade the acute angles red. Color parallel sides the same color."], "“2 jobs: circle for acute, box for parallel.”",
          [SA("trapezoid", "regular pentagon", "equilateral triangle", "parallelogram")]),
        S(["Lay the 4 paper shapes out.", "For each: compare the sides with a strip, then the angles with a paper corner."], ["Make a table: sides equal? angles equal? regular?"],
          "“Only shapes with both are regular.”", [SA("regular hexagon", {"name": "hexagon", "regular": False}, "equilateral triangle", "rectangle")]),
        S(["Make 3 triangles from straws: equal sides, 2 equal sides, all different.", "Only the first has equal sides and equal angles."],
          ["Draw an equilateral, an isosceles and a scalene triangle. Check off the equal sides."], "“Only the equilateral triangle is regular.”",
          [SA("equilateral triangle", "isosceles triangle", {"name": "triangle", "regular": False})]),
        S(["Build the house: a square pattern block and a triangle block.", "Compare the top angle with a bottom angle: different."], ["Write 60°, 150°, 90° in the corners."],
          "“Equal sides, but the angles are not equal: irregular.”", [{"k": "patternblocks", "set": "blocks", "pieces": ["square", "triangle"]}, PROT(150)]),
    ],
    "youdo": [
        S(["Lay a hexagon pattern block on the picture.", "Compare sides and angles by turning it: it fits every way."], ["Check off the 6 equal sides. Mark the equal angles."],
          "“Equal sides and equal angles: regular.”", [SA("regular hexagon")]),
        S(["Lay a paper strip on the 6 cm side and the 3 cm side: different.", "The angles are all right angles."], ["Write 6, 3, 6, 3 on the sides."],
          "“Equal angles, but not equal sides: irregular.”", [SA("rectangle")]),
        S(["Hold a rhombus (equal sides) and a rectangle (equal angles).", "Neither is regular. A square has both."], ["Draw the 3 shapes. Check off sides and mark angles."],
          "“Regular needs both.”", [SA("rhombus", "rectangle", "square")]),
        S(["Check each shape with a strip (sides) and a paper corner (angles).", "Keep only shapes that pass both: A and C."], ["Table: sides equal? angles equal? for A, B, C, D."],
          "“Circle all the shapes that pass both checks.”", [SA("square", "rhombus", "regular octagon", {"name": "pentagon", "regular": False})]),
        S(["Make a pentagon from 5 equal straws.", "Push it out of shape: the sides stay equal but the angles change."], ["Draw a squashed pentagon with 5 tick marks. Angles different."],
          "“The angles must be equal too.”", [SA({"name": "pentagon", "regular": False})]),
        S(["Make the octagon from 8 straws of 4 cm.", "Lay them in a line: 8 × 4 = 32 cm."], ["Write 4 on every side. 8 sides × 4 cm."],
          "“Regular: every side is 4 cm.”", [SA("regular octagon"), {"k": "barmodel", "mode": "equal", "groups": 8, "each": 4, "total": "?", "unit": "cm", "answer": 32}]),
        S(["Make a quadrilateral on a geoboard with 4 different side lengths."], ["Draw it on grid paper. Check: are the sides different?"],
          "“4 sides, not all equal: irregular.”", [{"k": "grid", "cols": 10, "rows": 6}]),
        S(["Push a square of 4 equal straws so it leans: a rhombus.", "Sides still equal; corners not square."], ["Trace a rhombus pattern block on grid paper."],
          "“Equal sides, corners not right angles: not regular.”", [{"k": "patternblocks", "set": "blocks", "pieces": ["blue rhombus"]}, SA("rhombus")]),
    ],
    "exit": [
        S(["Hold a square and a rhombus.", "Square: sides equal, angles equal. Rhombus: only sides."], ["Write the 2 checks: sides? angles?"],
          "“Both must be equal.”", [SA("square", "rhombus")]),
        S(["Make a pentagon from 5 equal straws with uneven corners.", "Check the angles: not equal."], ["Draw it. Mark the different angles."],
          "“Angles not equal: irregular.”", [SA({"name": "pentagon", "regular": False})]),
    ],
}
for _sec, _l in SUP.items():
    for _d, _s in zip(NOTES[_sec], _l): _d["support"] = _s
attach(L, NOTES)
keep_amounts(L)

L["warm4_guides"] = [
    gd(intro="In this box we multiply 8 × 9.", steps=["Find column 8 on the chart.", "Go down to row 9.", "Write 72."],
       point="8 × 9 is 8 groups of 9. 8 tens are 80; take away 8: 72.", ell="Frame: “8 times 9 is 72.”",
       tier2="Use 8 × 10 = 80, then take away 8.", watch="Writing 63 or 81. Response: “Count 8 groups of 9.”",
       tools=[{"k": "multchart", "col": 8, "hit": [9, 8]}, {"k": "array", "rows": 8, "cols": 9, "showTotal": True}],
       support=S(["Make 8 rows of 10 counters: 80.", "Take 1 counter off each row: 72."], ["Draw an 8 by 9 array. Split after 4 rows: 36 + 36."],
                 "“8 nines is 8 tens take away 8.”", [{"k": "array", "rows": 8, "cols": 9, "split": 4, "showTotal": True}])),
    gd(intro="In this box we find the minutes in 1 hour.", steps=["Watch the minute hand go all the way around.", "Count in 5s: 5, 10 ... 60.", "Write 60."],
       point="The minute hand goes once around the clock in 1 hour: 12 jumps of 5 minutes is 60 minutes.", ell="Frame: “1 hour is 60 minutes.”",
       tier2="Count the 5s on a clock face with a finger.", watch="Writing 100 or 12. Response: “Count the minutes in 5s.”",
       tools=[{"k": "clock", "time": "3:00", "to": "4:00"}],
       support=S(["Turn the minute hand of a clock from 3:00 to 4:00.", "Count each 5 minutes: 60."], ["Draw a clock. Write 5, 10 ... 60 round it."],
                 "“Once around is 60 minutes.”", [{"k": "clock", "time": "3:00", "to": "4:00"}])),
    gd(intro="In this box we find the fraction equal to 1 half.", steps=["Shade 1 half of a bar.", "Shade 2 quarters of a bar the same size.", "They match: circle 2 quarters."],
       point="Equivalent fractions are the same amount: 2 quarters cover the same part as 1 half.", ell="Frame: “2 quarters is equal to 1 half.”",
       tier2="Lay 2 quarter strips on a half strip.", watch="Circling 2 thirds. Response: “Do they cover the same amount?”",
       tools=[{"k": "fractionlines", "dens": [2, 4, 3], "marks": ["1/2", "2/4"]}],
       support=S(["Lay 2 quarter strips on a 1 half strip.", "They fit exactly."], ["Draw 2 bars the same length: halves and quarters. Shade 1 half and 2 quarters."],
                 "“Same amount, different name.”", [{"k": "fractionbar", "den": 2, "shaded": 1}, {"k": "fractionbar", "den": 4, "shaded": 2}])),
    gd(intro="In this box we round 4,672 to the nearest 100.", steps=["Find the hundreds before and after: 4,600 and 4,700.", "The middle is 4,650. 4,672 is past it.", "Write 4,700."],
       point="4,672 is between 4,600 and 4,700. It is closer to 4,700, so it rounds up.", ell="Frame: “4,672 is closer to 4,700.”",
       tier2="Mark 4,672 on the number line and look at the 2 ends.", watch="Writing 4,600 or 4,670. Response: “Nearest hundred: which hundred is closer?”",
       tools=[{"k": "numberline", "from": 4600, "to": 4700, "step": 10, "labels": "ends", "marks": [4650, 4672]}],
       support=S(["Build 4,672 with counters.", "Look at the tens: 7 tens. 5 tens or more: closer to 4,700."], ["Number line 4,600 to 4,700. Mark 4,650 and 4,672."],
                 "“Closer to 4,700.”", [{"k": "numberline", "from": 4600, "to": 4700, "step": 10, "labels": "ends", "marks": [4650, 4672]}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g


# ---- best tools (BESTTOOLS.md, Tim 27 Nov): 2-3 ranked tools per problem, pre-loaded; support card concrete/visual tools ----
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "col": 8, "hit": [9, 8]}, {"k": "array", "rows": 8, "cols": 9, "showTotal": True}, {"k": "countingstick", "step": 8}],
        [{"k": "clock", "time": "3:00", "to": "4:00"}, {"k": "timeline", "start": "3:00", "end": "4:00", "ticks": 5}],
        [{"k": "fractionlines", "dens": [2, 4, 3], "marks": ["1/2", "2/4"]}, {"k": "fractionstrips", "dens": [1, 2, 3, 4], "line": "1/2"}, {"k": "fractionbar", "den": 2, "shaded": 1}],
        [{"k": "numberline", "from": 4600, "to": 4700, "step": 10, "labels": "ends", "marks": [4650, 4672]}, {"k": "pvchart", "digits": 4650}],
    ],
    "prereq": [
        [{"k": "shapes2d", "shapes": ["circle"]}, {"k": "geoboard", "size": 5}],
        [{"k": "shapes2d", "shapes": ["hexagon"]}, {"k": "geoboard", "size": 5}],
        [{"k": "angle", "deg": 60}, {"k": "protractor", "deg": 60}],
    ],
    "ido": [
        [{"k": "shapes2d", "shapes": ["square", "rectangle"]}, {"k": "geoboard", "size": 5}],
        [{"k": "shapes2d", "shapes": ["rhombus"]}, {"k": "geoboard", "size": 5}, {"k": "angle", "deg": 60}],
        [{"k": "shapes2d", "shapes": ["regular pentagon"]}, {"k": "geoboard", "size": 5}, {"k": "angle", "deg": 108}],
    ],
    "wedo": [
        [{"k": "shapes2d", "shapes": ["trapezoid", "regular pentagon", "equilateral triangle", "parallelogram"]}, {"k": "geoboard", "size": 5}],
        [{"k": "shapes2d", "shapes": ["regular hexagon", {"name": "hexagon", "regular": False}, "equilateral triangle", "rectangle"]}, {"k": "geoboard", "size": 5}],
        [{"k": "shapes2d", "shapes": ["equilateral triangle", "isosceles triangle", "scalene triangle"]}, {"k": "geoboard", "size": 5}],
        [{"k": "patternblocks", "set": "blocks", "pieces": ["square", "triangle"]}, {"k": "angle", "deg": 150}, {"k": "protractor", "deg": 150}],
    ],
    "youdo": [
        [{"k": "shapes2d", "shapes": ["regular hexagon"]}, {"k": "geoboard", "size": 5}],
        [{"k": "shapes2d", "shapes": ["rectangle"]}, {"k": "geoboard", "size": 5}],
        [{"k": "shapes2d", "shapes": ["rhombus", "rectangle", "square"]}, {"k": "geoboard", "size": 5}],
        [{"k": "shapes2d", "shapes": ["square", "rhombus", "regular octagon"]}, {"k": "geoboard", "size": 5}],
        [{"k": "shapes2d", "shapes": [{"name": "pentagon", "regular": False}]}, {"k": "geoboard", "size": 5}],
        [{"k": "shapes2d", "shapes": ["regular octagon"]}, {"k": "geoboard", "size": 5}, {"k": "barmodel", "mode": "equal", "groups": 8, "each": 4, "total": "?", "unit": "cm", "answer": 32}],
        [{"k": "grid", "cols": 10, "rows": 6}, {"k": "array", "rows": 6, "cols": 10, "showTotal": True}, {"k": "areatiles", "cols": 10, "rows": 6}],
        [{"k": "patternblocks", "set": "blocks", "pieces": ["blue rhombus"]}, {"k": "geoboard", "size": 5}, {"k": "shapes2d", "shapes": ["rhombus"], "show": ["sides", "angles"]}],
    ],
    "exit": [
        [{"k": "shapes2d", "shapes": ["regular hexagon", "rhombus"]}, {"k": "geoboard", "size": 5}],
        [{"k": "shapes2d", "shapes": [{"name": "pentagon", "regular": False}]}, {"k": "geoboard", "size": 5}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "array", "rows": 8, "cols": 9, "split": 4, "showTotal": True}, {"k": "array", "rows": 8, "cols": 9, "split": 4, "showTotal": True}),
        ({"k": "clock", "time": "3:00", "to": "4:00"}, {"k": "clock", "time": "3:00", "to": "4:00"}),
        ([{"k": "fractionstrips", "dens": [1, 2, 3, 4], "line": "1/2"}, {"k": "fractionbar", "den": 2, "shaded": 1}], {"k": "fractionbar", "den": 2, "shaded": 1}),
        ({"k": "pvchart", "digits": 4650}, {"k": "numberline", "from": 4600, "to": 4700, "step": 10, "labels": "ends", "marks": [4650, 4672]}),
    ],
    "prereq": [
        ({"k": "shapes2d", "shapes": ["circle", "square"]}, {"k": "shapes2d", "shapes": ["circle", "square"]}),
        ({"k": "shapes2d", "shapes": ["hexagon"], "show": ["sides", "angles"]}, {"k": "shapes2d", "shapes": ["hexagon"], "show": ["sides", "angles"]}),
        ({"k": "angle", "deg": 60}, {"k": "angle", "deg": 60}),
    ],
    "ido": [
        ({"k": "shapes2d", "shapes": ["square", "rectangle"], "show": ["sides", "angles"]}, {"k": "shapes2d", "shapes": ["square", "rectangle"], "show": ["sides", "angles"]}),
        ({"k": "shapes2d", "shapes": ["rhombus"], "show": ["sides", "angles"]}, {"k": "shapes2d", "shapes": ["rhombus"], "show": ["sides", "angles"]}),
        ([{"k": "symmetry", "shape": "regular pentagon", "line": "vertical"}, {"k": "shapes2d", "shapes": ["regular pentagon"]}], {"k": "shapes2d", "shapes": ["regular pentagon"], "show": ["sides", "angles"]}),
    ],
    "wedo": [
        ({"k": "shapes2d", "shapes": ["trapezoid", "regular pentagon", "equilateral triangle", "parallelogram"], "show": ["sides", "angles"]}, {"k": "shapes2d", "shapes": ["trapezoid", "regular pentagon", "equilateral triangle", "parallelogram"], "show": ["sides", "angles"]}),
        ({"k": "shapes2d", "shapes": ["regular hexagon", {"name": "hexagon", "regular": False}, "equilateral triangle", "rectangle"], "show": ["sides", "angles"]}, {"k": "shapes2d", "shapes": ["regular hexagon", {"name": "hexagon", "regular": False}, "equilateral triangle", "rectangle"], "show": ["sides", "angles"]}),
        ({"k": "shapes2d", "shapes": ["equilateral triangle", "isosceles triangle", {"name": "triangle", "regular": False}], "show": ["sides", "angles"]}, {"k": "shapes2d", "shapes": ["equilateral triangle", "isosceles triangle", {"name": "triangle", "regular": False}], "show": ["sides", "angles"]}),
        ({"k": "patternblocks", "set": "blocks", "pieces": ["square", "triangle"]}, {"k": "protractor", "deg": 150}),
    ],
    "youdo": [
        ({"k": "shapes2d", "shapes": ["regular hexagon"], "show": ["sides", "angles"]}, {"k": "shapes2d", "shapes": ["regular hexagon"], "show": ["sides", "angles"]}),
        ({"k": "shapes2d", "shapes": ["rectangle"], "show": ["sides", "angles"]}, {"k": "shapes2d", "shapes": ["rectangle"], "show": ["sides", "angles"]}),
        ({"k": "shapes2d", "shapes": ["rhombus", "rectangle", "square"], "show": ["sides", "angles"]}, {"k": "shapes2d", "shapes": ["rhombus", "rectangle", "square"], "show": ["sides", "angles"]}),
        ({"k": "shapes2d", "shapes": ["square", "rhombus", "regular octagon", {"name": "pentagon", "regular": False}], "show": ["sides", "angles"]}, {"k": "shapes2d", "shapes": ["square", "rhombus", "regular octagon", {"name": "pentagon", "regular": False}], "show": ["sides", "angles"]}),
        ({"k": "shapes2d", "shapes": [{"name": "pentagon", "regular": False}], "show": ["sides", "angles"]}, {"k": "shapes2d", "shapes": [{"name": "pentagon", "regular": False}]}),
        ({"k": "shapes2d", "shapes": ["regular octagon"], "show": ["sides", "angles"]}, {"k": "shapes2d", "shapes": ["regular octagon"], "show": ["sides", "angles"]}),
        ({"k": "grid", "cols": 10, "rows": 6}, {"k": "grid", "cols": 10, "rows": 6}),
        ({"k": "patternblocks", "set": "blocks", "pieces": ["blue rhombus"]}, {"k": "shapes2d", "shapes": ["rhombus"], "show": ["sides", "angles"]}),
    ],
    "exit": [
        ({"k": "shapes2d", "shapes": ["square", "rhombus"], "show": ["sides", "angles"]}, {"k": "shapes2d", "shapes": ["square", "rhombus"], "show": ["sides", "angles"]}),
        ({"k": "shapes2d", "shapes": [{"name": "pentagon", "regular": False}], "show": ["sides", "angles"]}, {"k": "shapes2d", "shapes": [{"name": "pentagon", "regular": False}]}),
    ],
})
# ---- end best tools ----
