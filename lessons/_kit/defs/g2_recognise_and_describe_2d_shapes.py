"""Grade 2 · Recognise and describe 2D shapes.
Sources: WRM Y3 Summer Block 4 (Shape) Step 7 teaching slides, worksheet, answers, true or false, TA pre-teach and its
Guide D teaching guide (Curriculum Hub). A 2D shape is named by counting its straight sides (and vertices); it must be
closed with straight sides; a shape keeps its name when it is irregular or turned (3 triangle, 4 quadrilateral,
5 pentagon, 6 hexagon). Heptagon to decagon are left out (Guide D: skip if overloaded). Support-block lesson: the site
lists no CCSS code; it serves 2.G.A.1 (the G2 Geometry test asks to NAME shapes: rectangle, pentagon, square). Test
formats practised: write the name, circle all, circle 1 answer (a, b, c), True / False, Explain why, draw on dot paper.
Pictures are our own. Year build yb57."""
from defs._yb47 import N, attach, finish_warm, guide, gd, wq, fr, frs, big, calc, Wm, TF, pick, clock, dotpaper
from defs._yb38 import mc
from defs._yb36 import finish, bar_parts, SF
from defs._yb57 import pshape, shape_row, shape_grid

SH = lambda *names: {"k": "shapes2d", "shapes": list(names), "show": ["sides", "vertices"]}
DOTS = {"k": "dots"}
NAME = fr("It is a {B}.")

WARM4 = [
    calc("6 × 3 =", "18", "Times tables", "fluency"),
    Wm(wq("Write the time.", clock(4, 15, r=96), "{B}"), "4:15", "What time does the clock show?", "Time", "last month"),
    Wm(wq(f"Is {SF(1, 2)} shaded? Circle.", bar_parts(2, 1, w=220, h=70)) + f'<p class="frame">{pick("Yes", "No")}</p>', "Yes", "Is 1 half shaded?", "Fractions", "last week"),
    dict(q='<p class="big">52 − 17 =</p>', a="35", slide="52 − 17 = ___ (column method)", strand="Subtract 2-digit numbers",
         when="last term", calc=True),
]

L = dict(
    id="G2_Recognise_and_describe_2D_shapes", warm_h=30, check_h=46,
    tools=["shapes2d", "dots", "geoboard", "ruler"],
    grade="Grade 2",
    title="Recognise and describe 2D shapes",
    ican="I can name a 2D shape by counting its straight sides.",
    ccss="",
    wrm="WRM Year 3 · Summer Block 4 · Step 7",
    prereq=[
        dict(q=wq("Write the number of sides.", pshape("triangle", 90)) + big("{B} sides"), a="3", slide="How many sides does a triangle have?"),
        dict(q=wq("Write the number of vertices.", pshape("square", 80)) + big("{B} vertices"), a="4", slide="How many vertices does a square have?"),
        dict(q=wq("Circle the closed shape.", shape_row(["open", "triangle"], s=60, gap=30)) + mc(["A", "B"]), a="b) B",
             slide="Which shape is closed?"),
    ],
    intro=dict(
        vocab=[("side", "a straight edge of a 2D shape"), ("vertex", "a corner point where 2 sides meet (2 or more: vertices)"),
               ("closed", "the sides join up, no gaps")],
        svg=pshape("pent_irr", 150),
        rule="Check it is closed with straight sides. Count the sides. The number of sides gives the name.",
        stem="This shape is a ___ because it has ___ straight sides.",
    ),
    ido=[
        dict(prompt="Name the shape. Count the sides.", svg=pshape("pent_irr", 120), work=frs("{B} straight sides", "It is a {B}."),
             a="5 straight sides. It is a pentagon.",
             notes="Trace each side with a finger and count: 5. It is closed and every side is straight, so it is a pentagon, even though it is not neat."),
        dict(prompt="Dora says: “This shape is a triangle.” Is Dora right?", svg=pshape("curved_tri", 120), work=TF,
             a="False. It has a curved side. A triangle has 3 straight sides.",
             notes="Count the sides: 3, but one is curved. A triangle needs 3 STRAIGHT sides, so it is not a triangle."),
    ],
    wedo=[
        dict(prompt="Count the sides and vertices.", svg=pshape("hex_irr", 110), work=frs("{B} sides", "{B} vertices"), a="6 sides, 6 vertices"),
        dict(prompt="Write the name of the shape.", svg=pshape("quad", 120), work=fr("It is a {B}."), a="quadrilateral (4 straight sides)"),
        dict(prompt="Tiny says: “Only shape A is a hexagon.” Circle True or False.", svg=shape_row(["hexagon", "hex_irr", "hex_L"], s=70, gap=30),
             work=TF, a="False. A, B and C all have 6 straight sides. They are all hexagons."),
        dict(prompt="Circle all the pentagons.", svg=shape_grid(["pentagon", "hexagon", "pent_house", "quad", "pent_irr", "triangle"], per=6, s=70, cw=190), wide=True,
             work="", a="A, C and E"),
    ],
    youdo=[
        dict(stars=1, prompt="Write the name of the shape.", svg=pshape("tri_scalene", 110), work=NAME, a="triangle"),
        dict(stars=1, prompt="Count the sides and vertices.", svg=pshape("pentagon", 70), work=frs("{B} sides", "{B} vertices"), a="5 sides, 5 vertices"),
        dict(stars=1, prompt="Write the name of the shape.", svg=pshape("rectangle", 90), work=NAME, a="rectangle"),
        dict(stars=2, prompt="Write the name of each shape.", svg=shape_row(["square", "pentagon", "hexagon"], s=80, gap=50), wide=True,
             work=fr("A is a {B}. B is a {B}. C is a {B}."), a="A square, B pentagon, C hexagon"),
        dict(stars=2, prompt="Circle all the quadrilaterals.", svg=shape_grid(["square", "kite", "triangle", "rectangle", "pentagon", "rhombus"], per=6, s=70, cw=190),
             wide=True, work="", a="A, B, D and F"),
        dict(stars=2, prompt="A shape has 6 straight sides. What is it? Circle.", svg="", work=mc(["pentagon", "hexagon", "triangle"]), a="b) hexagon"),
        dict(stars=3, prompt="Ron says: “This is a house.” Write the math name. Explain why.", svg=pshape("pent_house", 100),
             work=fr("It is a {B} because it has {B} straight sides."), a="pentagon, 5"),
        dict(stars=3, prompt="Draw a quadrilateral that is not a square.", svg=dotpaper(7, 5), work="",
             a="Any closed shape with 4 straight sides that are not all equal (a rectangle, a kite, any 4-sided shape)."),
    ],
    exit=[
        dict(wide=True, prompt="Name the shape. How do you know?", svg=pshape("pent_irr", 100), work=fr("It is a {B}. It has {B} straight sides."),
             a="pentagon, 5"),
        dict(wide=True, prompt="Is this shape a triangle? Circle.", svg=pshape("curved_tri", 90),
             work=f'<p class="frame">{pick("Yes", "No")}</p>' + fr(f"A triangle has 3 {pick('straight', 'curved')} sides."), a="No. Straight."),
    ],
)
L["student_intro"] = "In this lesson we will name 2D shapes. We count the straight sides."
finish_warm(L, WARM4, "Make 6 groups of 3 with cubes; use a clock with hands; fold a paper strip in 2; subtract with base ten.")

L["guide_src"] = "Guide D · WRM Y3 · Summer · Block 4 · Step 7 · Recognise and describe 2-D shapes"
L["guide_url"] = "https://drive.google.com/file/d/1caFLKQ3SKxGOLQBLm_RyC05p1AbrqLNm/view"
L["guide"] = guide(
    one="A 2D shape is named by counting its straight sides; any closed shape with that many straight sides has that name, however it looks: “This shape is a ___ because it has ___ straight sides.”",
    dnm="check it is CLOSED with STRAIGHT sides, then count the sides. A shape that is not neat or is turned keeps its name (an L shape with 6 sides is a hexagon).",
    model="Real shape cards sorted by the number of sides, with irregular and turned shapes in each group.",
    avoid="Judging by a typical picture. Everyday names (“house”, “diamond”). Heptagon to decagon until 3 to 6 sides are secure.",
    strands=["times tables (fluency)", "time (last month)", "fractions (last week)", "subtract 2-digit numbers (last term)"],
    checks=["A triangle has 3 sides.", "A square has 4 vertices.", "Picks the closed shape."],
    gate="if naming common shapes is not secure, run the TA pre-teach shape hunt and sort real shapes first.",
    vocab=[("side", "a straight edge of a 2D shape"), ("vertex", "a corner point where 2 sides meet (2 or more: vertices)"),
           ("closed", "the sides join up, no gaps")],
    words=["“How many straight sides? How many vertices?”", "“Is it a closed shape?”", "“It looks different. Count the sides. What is it?”"],
    routine="Trace it, check closed and straight, count the sides, say the name and why.",
    route=["Check it is closed with straight sides.", "Count the sides (and vertices).", "Name it: 3 triangle, 4 quadrilateral, 5 pentagon, 6 hexagon.",
           "Check the name when the shape is not neat or is turned.", "Square and rectangle are special quadrilaterals.", "Then name from words alone (6 sides)."],
    ido_watch=["<b>Says “not a pentagon, it is not neat”:</b> “Count the sides. 5 sides is a pentagon.”",
               "<b>Calls the curved shape a triangle:</b> “Are all the sides straight?”"],
    talk="Partner A traces and counts the sides aloud; partner B says the stem “It is a ___ because it has ___ straight sides.” Swap.",
    wedo_watch=["<b>Only the neat hexagon:</b> “Count the sides of B and C.”", "<b>Counts a side twice:</b> “Start at one vertex; mark it; go round once.”"],
    stuck="Put a dot on the first vertex and tick each side as you count it.",
    indep="Check every student's first ★ problem within 2 minutes. Shape cards on the tables. Read each question aloud.",
    skip="Protect: closed, straight, count the sides, name 3 to 6 sides. Leave Ron's house and the drawing until naming is secure.",
    exits=["An irregular pentagon: pentagon, 5 straight sides.", "A shape with a curved side is not a triangle."],
    show="Show the 3 hexagons (neat, uneven, L shape). “Which are hexagons? How do you know?” (All: 6 straight sides.)",
    stems="“This shape is a ___ because it has ___ straight sides.” “It is closed.” “It is not a ___ because it has a curved side.”",
    support="Shape cards (regular and irregular), geoboards and bands, dot paper, rulers.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: side, vertex, closed.",
                      point="The number of straight sides names the shape, so we count sides, not judge how it looks.",
                      ell="Trace a side: “side”. Touch a corner: “vertex”. Trace all round: “closed”. Students echo and point.",
                      student="“This shape is a pentagon because it has 5 straight sides.” Rehearse: choral, partner, on your own.",
                      tier2="Give a shape card; students put a counter on each side as they count.",
                      watch="Students who name by look (“it is not a pentagon, it is crooked”). Response: “Count the sides.”")

T1 = "“Count the straight sides, then name it.”"
attach(L, {
    "prereq": [
        N("In this problem we count sides.", "A triangle has 3 straight sides.", ["Trace each side.", "Count: 1, 2, 3.", "Write 3."],
          "Frame: “A triangle has 3 sides.”", "Trace the sides with a finger.", "Counting a side twice. Response: “Start at one vertex, go round once.”", tools=[SH("triangle")]),
        N("In this problem we count vertices.", "A square has 4 vertices, where the sides meet.", ["Touch each vertex.", "Count 4.", "Write 4."],
          "Frame: “A square has 4 vertices.”", "Put a counter on each vertex.", "Writing 3. Response: “Touch each corner point once.”", tools=[SH("square")]),
        N("In this problem we find a closed shape.", "B is closed: the sides join up. A has a gap.", ["Trace A: a gap.", "Trace B: back to the start.", "Circle b."],
          "Frame: “B is closed.”", "Trace with a finger: can you get back to the start?", "Circling A. Response: “Is there a gap?”",
          stuck="Gate: if students cannot count sides, sort real shape cards first.", tools=[SH("triangle")]),
    ],
    "ido": [
        N("In this problem we name a shape that is not neat.", "It is closed with 5 straight sides, so it is a pentagon, whatever it looks like.",
          ["Check: closed, straight.", "Mark a start vertex.", "Count the sides: 5.", "5 sides: pentagon."],
          "Point and count aloud together.", "Tick each side with a pencil as you count.", "Saying “not a shape I know”. Response: " + T1,
          say="“It looks different. Count the sides. What is it?”", student="“This shape is a pentagon because it has 5 straight sides.”", tools=[SH("pentagon")]),
        N("In this problem we check Dora's idea.", "A triangle needs 3 straight sides; one side is curved, so it is not a triangle.",
          ["Count the sides: 3.", "Are they all straight? No.", "Circle False."], "Frame: “It is not a triangle because it has a curved side.”",
          "Lay a ruler on each side: does it touch all along?", "Saying True (3 sides). Response: “Are all the sides straight?”", tools=[SH("triangle")]),
    ],
    "wedo": [
        N("In this problem we count sides and vertices.", "6 sides and 6 vertices: the counts match on a polygon.", ["Count the sides: 6.", "Count the vertices: 6."],
          "Partners: A counts sides, B counts vertices.", "Counter on each vertex.", "Different numbers. Response: “Count again from a marked vertex.”", tools=[SH("hexagon")]),
        N("In this problem we name a 4-sided shape.", "4 straight sides: a quadrilateral, even when the sides are not equal.",
          ["Count the sides: 4.", "Not a square or rectangle.", "Write quadrilateral."], "Word card: quadrilateral = 4 sides.",
          "Show 3 different quadrilateral cards.", "Writing square. Response: “Are the sides equal? Are there right angles?”", tools=[SH("square", "rectangle")]),
        N("In this problem we check Tiny's idea.", "All 3 shapes have 6 straight sides, so all are hexagons; the neat one is not the only one.",
          ["Count A: 6.", "Count B: 6. Count C: 6.", "Circle False."], "Frame: “B is a hexagon because it has 6 straight sides.”",
          "Tick the sides of each shape.", "Circling True. Response: “Count the sides of B and C.”", tools=[SH("hexagon")]),
        N("In this problem we circle all the pentagons.", "A, C and E each have 5 straight sides; the others have 6, 4 or 3.",
          ["Count the sides of each shape.", "Circle every shape with 5."], "Read “circle all”: more than 1 answer.",
          "Write the number of sides under each shape first.", "Circling only A. Response: “Count C and E too.”", tools=[SH("pentagon")]),
    ],
    "youdo": [
        N("In this problem we name a triangle.", "3 straight sides: a triangle, even when the sides are not equal.", ["1. Count the sides: 3.", "2. Write triangle."],
          "Frame: “It is a triangle.”", "Word cards to copy.", "Writing “not a triangle”. Response: " + T1, tell=T1, tools=[SH("triangle")]),
        N("In this problem we count sides and vertices.", "A pentagon: 5 sides, 5 vertices.", ["1. Count the sides.", "2. Count the vertices."],
          "Frame: “It has 5 sides and 5 vertices.”", "Counters on the vertices.", "Counting a vertex twice. Response: “Mark where you start.”",
          tell="“Mark where you start.”", tools=[SH("pentagon")]),
        N("In this problem we name a rectangle.", "4 straight sides, 4 right angles, 2 long and 2 short: a rectangle.", ["1. Count the sides: 4.", "2. Look: 2 long, 2 short.", "3. Write rectangle."],
          "Word cards: square, rectangle.", "Compare with a square card.", "Writing square. Response: “Are all sides the same?”", tell="“Look at the side lengths.”",
          tools=[SH("rectangle")]),
        N("In this problem we name 3 shapes.", "★★ Square (4 equal sides), pentagon (5), hexagon (6) (a test format: write the name).",
          ["1. Count the sides of A.", "2. Write its name.", "3. Do B and C."], "Word bank on the board.", "Write the number of sides first.",
          "Mixing pentagon and hexagon. Response: “5 or 6 sides?”", tell="“Count, then name.”", tools=[SH("square", "pentagon", "hexagon")]),
        N("In this problem we circle all the quadrilaterals.", "★★ Every shape with 4 straight sides: square, kite, rectangle, rhombus.",
          ["1. Count the sides of each.", "2. Circle every 4."], "Frame: “A quadrilateral has 4 sides.”", "Write the count under each shape.",
          "Missing the kite. Response: “Count its sides.”", tell="“There can be more than 1 answer.”", tools=[SH("square", "rectangle")]),
        N("In this problem we name from words.", "★★ 6 straight sides is a hexagon (a test format: circle 1 answer).", ["1. Read: 6 sides.", "2. Circle b."],
          "Read the choices aloud.", "Show a hexagon card.", "Circling pentagon. Response: “Pentagon is 5.”", tell="“Read the number of sides.”", tools=[SH("hexagon")]),
        N("In this problem we explain Ron's name.", "★★★ It has 5 straight sides, so its math name is pentagon.", ["1. Count the sides: 5.", "2. Write pentagon and 5."],
          "Frame: “It is a pentagon because it has 5 straight sides.”", "Trace the sides.", "Writing house. Response: “What is its math name?”",
          tell="“Use the math name.”", reveals="Uses the math name with a reason. Skip if overloaded.", tools=[SH("pentagon")]),
        N("In this problem we draw a quadrilateral.", "★★★ Any closed shape with 4 straight sides; not a square, so not all sides equal.",
          ["1. Choose 4 dots.", "2. Join them with a ruler.", "3. Check: 4 sides, closed."], "Frame: “My shape has 4 straight sides.”",
          "Give the first 2 dots.", "Draws a square. Response: “Make the sides different.”", tell="“Use a ruler. Close the shape.”",
          reveals="Draws to a property. Skip if overloaded.", tools=[DOTS]),
    ],
    "exit": [
        N("In this problem we name a pentagon.", "5 straight sides: pentagon.", ["Count the sides.", "Write the name."], "Read the question aloud.",
          "Read aloud; no prompting.", "Writing hexagon. Note it.", reveals="Names an irregular shape by counting."),
        N("In this problem we check a triangle.", "A curved side: not a triangle.", ["Look at each side.", "Circle No, straight."], "Read the question aloud.",
          "Read aloud.", "Circling Yes. Note it.", reveals="Uses straight and closed."),
    ],
})
finish(L)
