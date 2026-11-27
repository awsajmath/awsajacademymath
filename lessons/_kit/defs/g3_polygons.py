"""Grade 3 · Polygons.
Sources: WRM Y4 Summer Block 4 (Shape) Step 6 teaching slides, worksheet, answers, TA pre-teach and its Guide D teaching
guide (Curriculum Hub). A polygon is a closed 2D shape with straight sides, named by its number of sides (triangle to
octagon); it is regular only when all sides AND all angles are equal (a rhombus or a plus shape has equal sides but is
irregular); perimeter of a regular polygon = side length × number of sides. Angles are compared as equal or not equal,
never measured. Support-block lesson; CCSS domain test items added: draw 2 different quadrilaterals and 2 shapes that
are not quadrilaterals (3.G.A.1) and the regular octagon perimeter word problem (3.MD.D.8). Multi-step problems get
grid paper. Test formats practised: circle all, circle 1 answer (a, b, c), True / False with Explain why, draw.
Pictures are our own (equal-side marks on regular shapes). Year build yb57."""
from defs._yb47 import N, attach, finish_warm, guide, gd, wq, fr, frs, big, calc, Wm, TF, pick, dotpaper
from defs._yb38 import mc
from defs._yb36 import finish
from defs._yb57 import pshape, shape_row, shape_grid

SH = lambda *names: {"k": "shapes2d", "shapes": list(names), "show": ["sides", "vertices"]}
DOTS = {"k": "dots"}
RI = f'<p class="frame">{pick("regular", "irregular")}</p>'

WARM4 = [
    calc("8 × 7 =", "56", "Times tables", "fluency"),
    Wm(big("2 hours = {B} minutes"), "120", "2 hours = ___ minutes", "Time", "last month"),
    Wm(big("12 + 8 + 6 = {B}"), "26", "Total of 12, 8 and 6?", "Statistics", "last week"),
    dict(q='<p class="big">4 × 23 =</p>', a="92", slide="4 × 23 = ___", strand="Multiplication", when="last term", calc=True),
]

L = dict(
    id="G3_Polygons", warm_h=30, check_h=46,
    tools=["shapes2d", "dots", "geoboard", "ruler"],
    grade="Grade 3",
    title="Polygons",
    ican="I can name polygons and say if they are regular.",
    ccss="3.G.A.1",
    wrm="WRM Year 4 · Summer Block 4 · Step 6",
    prereq=[
        dict(q=wq("Write the number of sides.", pshape("hexagon", 70)) + big("{B} sides"), a="6", slide="How many sides does a hexagon have?"),
        dict(q=wq("Find the perimeter.", pshape("rectangle", 119, labels=[5, 2, None, None], fs=46)) + big("{B} cm"), a="14", slide="Perimeter of a 5 cm by 2 cm rectangle?"),
        dict(q=wq("Circle the shape with all sides equal.", shape_row(["rectangle", "square"], s=60)) + mc(["A", "B"]), a="b) B", slide="Which shape has all sides equal?"),
    ],
    intro=dict(
        vocab=[("polygon", "a closed 2D shape with straight sides"), ("regular", "all sides equal AND all angles equal"),
               ("irregular", "the sides or the angles are not all equal")],
        svg=shape_row(["hexagon", "hex_irr"], s=110, gap=60, ticks=False).replace("", ""),
        rule="A polygon is closed with straight sides. Count the sides to name it. Regular: all sides equal and all angles equal.",
        stem="A polygon with ___ sides is called a ___. It is regular when all the sides and all the angles are equal.",
    ),
    ido=[
        dict(prompt="Circle all the polygons.", svg=shape_grid(["triangle", "circle", "open", "hexagon", "curved_tri", "pent_irr"], per=6, s=70, cw=190), wide=True,
             work="", a="A, D and F",
             notes="Test each: closed? straight sides? The circle and the curved shape have curves; the open shape has a gap."),
        dict(prompt="All the sides are equal. Is this shape regular?", svg=pshape("rhombus", 120, ticks=True), work=RI,
             a="irregular. The sides are equal but the angles are not.",
             notes="Equal sides: yes (the marks). Equal angles: no, 2 are sharp and 2 are wide. Both tests must pass, so it is irregular."),
    ],
    wedo=[
        dict(prompt="Count the sides. Write the name.", svg=pshape("octagon", 70, ticks=True), work=frs("{B} sides", "It is an {B}."), a="8 sides. octagon."),
        dict(prompt="Tiny says: “All the sides are equal, so it is regular.” Circle True or False.", svg=pshape("cross", 80, ticks=True), work=TF,
             a="False. The sides are equal but the angles are not (some point in, some point out)."),
        dict(prompt="Circle all the regular polygons.", svg=shape_grid(["square", "rectangle", "triangle", "rhombus", "hexagon", "pent_irr"], per=6, s=70, cw=190, ticks=False),
             wide=True, work="", a="A, C and E (square, equal triangle, regular hexagon)"),
        dict(prompt="A regular hexagon has sides of 4 cm. Find the perimeter.", svg=pshape("hexagon", 119, ticks=True, labels=[4] + [None] * 5, fs=46),
             work=True, a="6 × 4 = 24 cm"),
    ],
    youdo=[
        dict(stars=1, prompt="Count the sides. Write the name.", svg=pshape("pentagon", 80, ticks=True), work=fr("It is a {B}."), a="pentagon"),
        dict(stars=1, prompt="Is this shape a polygon? Circle.", svg=pshape("curved_tri", 100), work=f'<p class="frame">{pick("Yes", "No")}</p>',
             a="No. It has a curved side."),
        dict(stars=1, prompt="Count the sides. Write the name.", svg=pshape("hex_L", 80), work=fr("It is a {B}."), a="hexagon (6 straight sides)"),
        dict(stars=2, prompt="A polygon has 8 sides. What is it? Circle.", svg="", work=mc(["hexagon", "octagon", "pentagon"]), a="b) octagon"),
        dict(stars=2, prompt="Is this rectangle regular? Circle.", svg=pshape("rectangle", 90), work=RI, a="irregular. The angles are equal but the sides are not."),
        dict(stars=2, prompt="Draw 2 different quadrilaterals.", svg=dotpaper(9, 5, cell=42), wide=True, work="",
             a="Any 2 closed shapes with 4 straight sides that are different (for example a square and a kite)."),
        dict(stars=3, prompt="Draw 2 shapes that are not quadrilaterals.", svg=dotpaper(9, 5, cell=42), wide=True, work="",
             a="Any 2 polygons that do not have 4 sides (for example a triangle and a pentagon)."),
        dict(stars=3, prompt="An octagon has 8 equal sides. Each side is 4 inches. What is the perimeter?", svg=pshape("octagon", 119, ticks=True, labels=[None, "4 in"] + [None] * 6, unit="", fs=46),
             work=True, a="8 × 4 = 32 inches"),
    ],
    exit=[
        dict(wide=True, prompt="This polygon has 8 straight sides. Write the name.", svg=pshape("octagon", 60, ticks=True),
             work=fr("It is an {B}.") + f'<p class="frame">A regular octagon has {pick("equal", "different")} sides.</p>', a="octagon; equal"),
        dict(wide=True, prompt="A regular pentagon has sides of 5 cm. Find the perimeter.", svg=pshape("pentagon", 119, ticks=True, labels=[5] + [None] * 4, fs=46),
             work=fr("{B} cm"), a="25"),
    ],
)
L["intro"]["svg"] = shape_row(["hexagon", "hex_irr"], s=110, gap=60)
L["student_intro"] = "In this lesson we will name polygons. We check if they are regular."
finish_warm(L, WARM4, "Times table grid for box 1; a clock for box 2; tens and ones for box 3; base ten for box 4.")

L["guide_src"] = "Guide D · WRM Y4 · Summer · Block 4 · Step 6 · Polygons"
L["guide_url"] = "https://drive.google.com/file/d/1p9j1yJ4WmY4WgZvrYeFjDAxPWVpPQOqI/view"
L["guide"] = guide(
    one="A polygon is a closed 2D shape with straight sides, named by its number of sides; it is regular only when all sides AND all angles are equal: “A polygon with ___ sides is called a ___.”",
    dnm="regular needs BOTH tests: equal sides (marks) and equal angles. A rhombus or a plus shape has equal sides but is irregular. Angles are compared, not measured.",
    model="Shape cards sorted twice: polygon or not, then regular or irregular, with equal-side marks drawn on.",
    avoid="Calling a shape regular from equal sides alone. Measuring angles in degrees. Everyday names (diamond).",
    strands=["times tables (fluency)", "time (last month)", "statistics (last week)", "multiplication (last term)"],
    checks=["A hexagon has 6 sides.", "Rectangle 5 cm by 2 cm: perimeter 14 cm.", "Picks the square (all sides equal)."],
    gate="if naming by sides is shaky, run the TA pre-teach (draw triangle to octagon, count sides and vertices) first.",
    vocab=[("polygon", "a closed 2D shape with straight sides"), ("regular", "all sides equal AND all angles equal"),
           ("irregular", "the sides or the angles are not all equal")],
    words=["“Is it a polygon? Closed? Straight sides?”", "“How many sides? So what is it called?”", "“Are all the sides equal? Are all the angles equal?”",
           "“Equal sides is not enough. Check the angles too.”"],
    routine="Read it, check closed and straight, count sides, test sides, test angles, name it, say why.",
    route=["Polygon or not: closed, straight sides, flat.", "Count the sides: name it (pentagon to octagon).", "Regular test 1: all sides equal?",
           "Regular test 2: all angles equal?", "Sort regular or irregular.", "Perimeter of a regular polygon: side × number of sides."],
    ido_watch=["<b>Circles the circle:</b> “Are the sides straight?”", "<b>Says the rhombus is regular:</b> “Sides yes. Angles: look at the corners.”"],
    talk="Partner A says “sides equal?”, partner B says “angles equal?”. Both tests yes: regular.",
    wedo_watch=["<b>Plus shape is regular:</b> “Some corners point in, some point out.”", "<b>Adds 4 + 4 (2 sides):</b> “How many sides does a hexagon have?”"],
    stuck="Give the shape card: tick each side as you count; cut out a corner and lay it on the other corners.",
    indep="Check every student's first ★ problem within 2 minutes. Dot paper and rulers out. Read each question aloud.",
    skip="Protect: the polygon test, naming by sides, the two-test rule for regular. Leave the drawing and the octagon perimeter until these are secure.",
    exits=["8 sides: octagon; a regular one has equal sides (and equal angles).", "Regular pentagon, 5 cm sides: 25 cm."],
    show="Show the plus shape: “All the sides are equal. Is it regular? How do you know?” (No: the angles are not all equal.)",
    stems="“A polygon is a closed 2D shape with straight sides.” “It is regular because all the sides and all the angles are equal.” “It is irregular because ___.”",
    support="Shape cards, dot paper, geoboards, rulers, straws of equal length.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: polygon, regular, irregular.",
                      point="Regular means 2 things are equal: the sides and the angles. If one test fails, the polygon is irregular.",
                      ell="Point: “sides equal?”, then “angles equal?”. Thumbs up or down for each test.",
                      student="“It is regular because all the sides and all the angles are equal.” Rehearse: choral, partner, on your own.",
                      tier2="Equal straws to build shapes; then push the shape so the angles change: still equal sides, not regular.",
                      watch="Students who check only sides. Response: “Now check the angles.”")

TB = "“Check the sides, then the angles.”"
attach(L, {
    "prereq": [
        N("In this problem we count sides.", "A hexagon has 6 sides.", ["Tick each side.", "Write 6."], "Frame: “It has 6 sides.”", "Counter on each side.",
          "Writing 5. Response: “Mark where you start.”", tools=[SH("hexagon")], stuck="Gate: if counting sides is shaky, draw triangle to octagon first."),
        N("In this problem we find a perimeter.", "Add all 4 sides: 5 + 2 + 5 + 2 = 14.", ["Label all 4 sides.", "Add: 14."], "Frame: “The perimeter is 14 cm.”",
          "Trace the outside with a finger.", "Writing 7 (2 sides). Response: “A rectangle has 4 sides.”", tools=[{"k": "grid", "cols": 8, "rows": 5}]),
        N("In this problem we find equal sides.", "A square has 4 equal sides; a rectangle does not.", ["Look at the side lengths.", "Circle b."], "Frame: “A square has 4 equal sides.”",
          "Measure with a strip of paper.", "Circling A. Response: “Are the long and short sides the same?”", tools=[SH("square", "rectangle")]),
    ],
    "ido": [
        N("In this problem we find polygons.", "A polygon is closed with straight sides: triangle, hexagon and the uneven pentagon.",
          ["Check closed.", "Check straight sides.", "Circle A, D and F."], "Thumbs up or down for each test.", "Trace each shape with a finger.",
          "Circling the circle. Response: “Are the sides straight?”", say="“Is it a polygon? Closed? Straight sides?”",
          student="“A polygon is a closed 2D shape with straight sides.”", tools=[SH("triangle", "hexagon")]),
        N("In this problem we test a rhombus.", "Its sides are equal but its angles are not (2 sharp, 2 wide), so it is irregular.",
          ["Test 1: sides equal? Yes.", "Test 2: angles equal? No.", "Circle irregular."], "Frame: “It is irregular because the angles are not equal.”",
          "Cut out a corner and lay it on the next corner.", "Circling regular. Response: " + TB, tools=[SH("rhombus")]),
    ],
    "wedo": [
        N("In this problem we name an octagon.", "8 straight sides: octagon.", ["Count the sides: 8.", "Write octagon."], "Word card: octagon = 8.",
          "Tick each side.", "Writing hexagon. Response: “Count again.”", tools=[SH("octagon")]),
        N("In this problem we test Tiny's idea.", "The plus shape has 12 equal sides but its angles are not equal, so it is not regular.",
          ["Sides equal? Yes.", "Angles equal? No: some point in.", "Circle False."], "Frame: “It is irregular because the angles are not equal.”",
          "Trace the corners: in, out.", "Agreeing with Tiny. Response: " + TB, tools=[SH("square")]),
        N("In this problem we circle all the regular polygons.", "Square, equal triangle and regular hexagon pass both tests; rectangle, rhombus and the uneven pentagon fail one.",
          ["Test sides for each.", "Test angles for each.", "Circle A, C and E."], "Read “circle all”.", "Mark equal sides with ticks first.",
          "Circling the rhombus. Response: " + TB, tools=[SH("square", "triangle", "hexagon")]),
        N("In this problem we find the perimeter of a regular hexagon.", "6 equal sides of 4 cm: 6 × 4 = 24 cm.", ["Regular: all sides 4 cm.", "6 sides.", "6 × 4 = 24."],
          "Frame: “The perimeter is 24 cm because 6 sides × 4 cm.”", "Write 4 on every side; add or multiply.", "Writing 4. Response: “All the way around.”",
          tools=[SH("hexagon")]),
    ],
    "youdo": [
        N("In this problem we name a pentagon.", "5 straight sides: pentagon.", ["1. Count the sides.", "2. Write the name."], "Frame: “It is a pentagon.”", "Word cards.",
          "Writing hexagon. Response: “Count the sides.”", tell="“Count, then name.”", tools=[SH("pentagon")]),
        N("In this problem we test a polygon.", "One side is curved, so it is not a polygon.", ["1. Check each side.", "2. Circle No."], "Frame: “It is not a polygon. It has a curved side.”",
          "Lay a ruler on each side.", "Circling Yes. Response: “Is every side straight?”", tell="“Polygons have only straight sides.”", tools=[SH("triangle")]),
        N("In this problem we name an L shape.", "6 straight sides: a hexagon, even if it does not look like one.", ["1. Tick each side: 6.", "2. Write hexagon."],
          "Frame: “It is a hexagon because it has 6 sides.”", "Tick the sides.", "Writing “L”. Response: “Count the sides.”", tell="“Count every side.”", tools=[SH("hexagon")]),
        N("In this problem we name from a number.", "★★ 8 sides: octagon (a test format: circle 1 answer).", ["1. Read: 8.", "2. Circle b."], "Read the choices aloud.",
          "Word card list 3 to 8.", "Circling hexagon. Response: “Hexagon is 6.”", tell="“Read the number of sides.”", tools=[SH("octagon")]),
        N("In this problem we test a rectangle.", "★★ Its angles are all right angles but its sides are not all equal, so it is irregular.",
          ["1. Angles equal? Yes.", "2. Sides equal? No.", "3. Circle irregular."], "Frame: “It is irregular because the sides are not equal.”",
          "Measure 2 sides with a strip.", "Circling regular. Response: " + TB, tell=TB, tools=[SH("rectangle")]),
        N("In this problem we draw 2 quadrilaterals.", "★★ Any 2 different closed shapes with 4 straight sides (a CCSS test item).",
          ["1. Join 4 dots with a ruler.", "2. Make a second, different one."], "Frame: “A quadrilateral has 4 straight sides.”", "Give a geoboard first.",
          "Drawing 2 squares the same. Response: “Make them different.”", tell="“4 sides each. Make them different.”", tools=[DOTS]),
        N("In this problem we draw 2 shapes that are not quadrilaterals.", "★★★ Any polygons with 3, 5, 6 or more sides (a CCSS test item).",
          ["1. Draw a triangle.", "2. Draw a pentagon or hexagon."], "Frame: “It is not a quadrilateral because it has ___ sides.”",
          "Give a geoboard.", "Drawing a rectangle. Response: “Count its sides.”", tell="“Not 4 sides.”", reveals="Knows the meaning of quadrilateral. Skip if overloaded.", tools=[DOTS]),
        N("In this problem we find the perimeter of a regular octagon.", "★★★ 8 equal sides of 4 inches: 8 × 4 = 32 inches (a CCSS test item).",
          ["1. Regular: every side 4 in.", "2. 8 sides.", "3. 8 × 4 = 32."], "Frame: “The perimeter is 32 inches.”",
          "Write 4 on every side.", "Writing 12 (8 + 4). Response: “8 sides of 4: multiply.”", tell="“How many sides? How long is each?”",
          reveals="Uses side × number of sides. Skip if overloaded.", tools=[SH("octagon")]),
    ],
    "exit": [
        N("In this problem we name an octagon.", "8 sides: octagon; regular: equal sides.", ["Count.", "Name."], "Read aloud.", "Read aloud; no prompting.",
          "Writing hexagon. Note it.", reveals="Names by sides and knows the regular rule."),
        N("In this problem we find a perimeter.", "5 × 5 = 25 cm.", ["5 sides of 5 cm."], "Read aloud.", "Read aloud.", "Writing 10. Note it.",
          reveals="Perimeter of a regular polygon."),
    ],
})
finish(L)
