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
    calc("9 × 12 =", "108", "Multiplication", "fluency"),
    Wm(wq("How many faces does a cube have?", None, "{B}"), "6", "How many faces does a cube have?", "Shape", "last week"),
    calc("45/100 + 3/10 =", "75/100", "Fractions", "last month"),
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
        dict(prompt="This rhombus has 4 equal sides. Is it regular? Explain.", svg=tri(RHOM, s=55, ticks=[1, 1, 1, 1]),
             work=fr(REG) + fr("because") + lines(1), a="Irregular. The sides are equal but the angles are not.",
             notes="Equal sides alone are not enough. 2 angles are small (60°) and 2 are big (120°): irregular."),
        dict(prompt="Each angle of this pentagon is 108°. Is it regular?", svg=regpoly(5, R=90),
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
        dict(prompt="True or false? A triangle is always regular. Explain why.", work=TF + fr("because") + lines(1),
             a="False. Only an equilateral triangle is regular.", notes="An equilateral triangle has equal sides and equal angles. Isosceles and scalene triangles do not."),
        dict(prompt="A square and an equilateral triangle make this shape. All sides are equal. Is it regular?", svg=tri(HOUSE, s=50, ticks=[1, 1, 1, 1, 1]),
             work=fr(REG) + fr("because") + lines(1), a="Irregular. The sides are equal but the angles are not (90°, 150°, 60°).",
             notes="Joining 2 regular shapes does not make a regular shape. The angles are 60°, 150° and 90°: not equal."),
    ],
    youdo=[
        dict(stars=1, prompt="Is this hexagon regular or irregular?", svg=regpoly(6, R=80), work=fr(REG), a="regular"),
        dict(stars=1, prompt="Is this rectangle regular or irregular?", svg=tri(RECT, s=60, fs=30, labels=["6 cm", "3 cm", None, None], right=0), work=fr(REG), a="irregular"),
        dict(stars=1, prompt="What makes a polygon regular? Circle the answer.",
             work=mc(["all sides equal", "all sides equal and all angles equal", "all angles equal"]), a="b) all sides equal and all angles equal"),
        dict(stars=2, wide=True, prompt="Circle all the regular polygons.",
             svg=row([tri(SQ, s=45, ticks=[1, 1, 1, 1], right=0), tri(RHOM, s=40, ticks=[1, 1, 1, 1]), regpoly(8, R=58), regpoly(5, R=58, **IRR5)], gap=30),
             work=fr("{S}, {S}"), a="A and C"),
        dict(stars=2, prompt="A shape has 5 equal sides. Its angles are not all equal. Is it regular? Explain.", work=fr(REG) + fr("because") + lines(1),
             a="Irregular. The angles must be equal too."),
        dict(stars=2, prompt="A regular octagon has sides of 4 cm. 1. How many sides? 2. Find the perimeter.", svg=regpoly(8, side=4, R=70),
             work=fr("{S} sides") + fr("{S} cm"), a="8 sides; 32 cm"),
        dict(stars=3, prompt="Draw an irregular quadrilateral on the grid.", multistep=True, a="any 4-sided shape with sides or angles not all equal"),
        dict(stars=3, prompt="Draw a shape with 4 equal sides that is not regular.", multistep=True, a="a rhombus (equal sides, angles not 90°)"),
    ],
    exit=[
        dict(wide=True, prompt="What 2 things must be true for a polygon to be regular?", work=fr("All the sides are {B}.") + fr("All the angles are {B}."), a="equal; equal"),
        dict(wide=True, prompt="A shape has 5 equal sides. The angles are not all equal. Circle.", work=fr(REG), a="irregular"),
    ],
)
L["student_intro"] = "In this lesson we will tell if a polygon is regular or irregular. We check the sides and the angles."
finish_warm(L, WARM4, "Split 9 × 12 into 9 × 10 + 9 × 2; hold a cube; add tenths with a decimal grid; mark 4,650 halfway on a number line.")

L["guide_src"] = "Guide D · WRM Y5 · Summer · Block 1 · Step 9 · Regular and irregular polygons"
L["guide_url"] = "https://drive.google.com/file/d/1chPo0gygBFpd1JjlcCYXQd54UNUv1SNg/view"
L["guide"] = guide(
    one="A polygon is regular only when all its sides are equal AND all its angles are equal; equal sides alone is not enough: “It is regular because all the sides are equal and all the angles are equal.”",
    dnm="both conditions. A rhombus (equal sides) and a rectangle (equal angles) are irregular. Joining 2 regular shapes does not make a regular shape.",
    model="Shapes with equal-side marks and angle sizes; a regular pentagon (all 108°) next to a rhombus (60° and 120°).",
    avoid="Saying regular means “normal” or “looks nice”. Judging by eye without marks or measures.",
    strands=["multiplication (fluency)", "shape (last week)", "fractions (last month)", "rounding (last term)"],
    checks=["A circle is not a polygon.", "A hexagon has 6 sides.", "A 60° angle is acute."],
    gate="if students cannot say what a polygon is or name angles, run the TA pre-teach (polygon or not; right, acute, obtuse) first.",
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

attach(L, {
    "prereq": [
        N("In this problem we check a polygon.", "A polygon has straight sides; a circle is curved.", ["Is it closed? Yes.", "Straight sides? No.", "Not a polygon."],
          "Frame: “It is not a polygon because it curves.”", "Trace a circle.", "Saying yes. Response: “Are there straight sides?”", tools=[S2D("circle")]),
        N("In this problem we count sides.", "Hexa means 6.", ["Draw a hexagon.", "6 sides."], "Frame: “A hexagon has 6 sides.”", "Use a pattern block hexagon.",
          "Writing 8. Response: “Count again.”", tools=[S2D("hexagon")]),
        N("In this problem we check an angle.", "Acute means less than a right angle.", ["Compare with a paper corner.", "It is smaller: acute."],
          "Frame: “It is acute.”", "Use a paper corner.", "Saying no. Response: “Is it smaller than the corner?”", stuck="Gate: if this is not secure, run the TA pre-teach first.",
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
          "Frame: “___ is regular because ___.”", "Cover all but one shape.", "Putting D in regular. Response: “Are the sides equal?”"),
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
          "Use the vocab card.", "Circling a). Response: “Is a rhombus regular?”", tell="“Think of the rhombus.”"),
        N("In this problem we circle all that apply.", "Check both rules on each shape.", ["A: square: regular.", "B: rhombus: irregular.", "C: octagon: regular.", "D: irregular pentagon."],
          "Frame: “___ is regular.”", "Check marks and angles.", "Circling B. Response: “Angles too.”", tell="“Check every shape. Circle all that are regular.”",
          tools=[S2D("square", "rhombus", "regular octagon")]),
        N("In this problem we explain.", "Equal sides but not equal angles: irregular.", ["Sides: yes.", "Angles: no.", "Irregular."], "Frame: “It is irregular because ___.”",
          "Draw it with uneven angles.", "Saying regular. Response: “What about the angles?”", tell="“Check both rules.”"),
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
          "Writing only sides. Note it; do not correct now.", reveals="Knows both conditions."),
        N("In this problem we apply the rule.", "irregular.", ["Angles not equal."], "Read the question aloud.", "Read aloud.",
          "Circling regular. Note it for tomorrow.", reveals="Applies the angle condition."),
    ],
})
keep_amounts(L)
