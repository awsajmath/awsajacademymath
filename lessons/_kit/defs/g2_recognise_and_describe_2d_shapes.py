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
    calc("6 × 2 =", "12", "Times tables", "fluency"),
    Wm(wq("Write the time.", clock(4, 15, r=96), "{B}"), "4:15", "What time does the clock show?", "Time", "last month"),
    Wm(wq(f"Is {SF(1, 2)} shaded? Circle.", bar_parts(2, 1, w=220, h=70)) + f'<p class="frame">{pick("Yes", "No")}</p>', "Yes", "Is 1 half shaded?", "Fractions", "last week"),
    dict(q='<p class="big">52 − 17 =</p>', a="35", slide="52 − 17 = ___ (column method)", strand="Subtract 2-digit numbers",
         when="last term", calc=True),
]

L = dict(
    id="G2_Recognise_and_describe_2D_shapes", warm_h=30, check_h=46,
    tools=["shapes2d", "dots", "geoboard", "ruler"],
    grade="Grade 2",
    title="Recognize and describe 2D shapes",
    slug="g2-recognise-and-describe-2d-shapes",  # old title "Recognise and describe 2D shapes" (UK spelling): the slug keeps the live URL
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
        dict(prompt="Dana says: “This shape is a triangle.” Is Dana right?", svg=pshape("curved_tri", 120), work=TF,
             a="False. It has a curved side. A triangle has 3 straight sides.",
             notes="Count the sides: 3, but one is curved. A triangle needs 3 STRAIGHT sides, so it is not a triangle."),
    ],
    wedo=[
        dict(prompt="Count the sides and vertices.", svg=pshape("hex_irr", 110), work=frs("{B} sides", "{B} vertices"), a="6 sides, 6 vertices"),
        dict(prompt="Write the name of the shape.", svg=pshape("quad", 120), work=fr("It is a {B}."), a="quadrilateral (4 straight sides)"),
        dict(prompt="Esraa says: “Only shape A is a hexagon.” Circle True or False.", svg=shape_row(["hexagon", "hex_irr", "hex_L"], s=70, gap=30),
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
        dict(stars=3, prompt="Rashid says: “This is a house.” Write the math name. Explain why.", svg=pshape("pent_house", 100),
             work=fr("It is a {B} because it has {B} straight sides."), a="pentagon, 5"),
        dict(stars=3, prompt="Draw a quadrilateral that is not a square.", svg=dotpaper(7, 5), work="",
             a="Any closed shape with 4 straight sides that is not a square (a rectangle, a rhombus, a kite)."),
    ],
    exit=[
        dict(wide=True, prompt="Name the shape. How do you know?", svg=pshape("hex_L", 60), work=fr("It is a {B}. It has {B} straight sides."),
             a="hexagon, 6"),
        dict(wide=True, prompt="Is this shape a triangle? Circle.", svg=pshape("tri_right", 90),
             work=f'<p class="frame">{pick("Yes", "No")}</p>' + fr(f"A triangle has 3 {pick('straight', 'curved')} sides."), a="Yes. Straight."),
    ],
)
L["student_intro"] = "In this lesson we will name 2D shapes. We count the straight sides."
finish_warm(L, WARM4, "Make 6 groups of 2 with cubes; use a clock with hands; fold a paper strip in 2; subtract with base ten.")

L["guide_src"] = "Guide D · WRM Y3 · Summer · Block 4 · Step 7 · Recognize and describe 2-D shapes"
L["guide_url"] = "https://drive.google.com/file/d/1caFLKQ3SKxGOLQBLm_RyC05p1AbrqLNm/view"
L["guide"] = guide(
    one="A 2D shape is named by counting its straight sides; any closed shape with that many straight sides has that name, however it looks: “This shape is a ___ because it has ___ straight sides.”",
    dnm="check it is CLOSED with STRAIGHT sides, then count the sides. A shape that is not neat or is turned keeps its name (an L shape with 6 sides is a hexagon).",
    model="Real shape cards sorted by the number of sides, with irregular and turned shapes in each group.",
    avoid="Judging by a typical picture. Everyday names (“house”, “diamond”). Heptagon to decagon until 3 to 6 sides are secure.",
    strands=["times tables (fluency)", "time (last month)", "fractions (last week)", "subtract 2-digit numbers (last term)"],
    checks=["A triangle has 3 sides.", "A square has 4 vertices.", "Picks the closed shape."],
    gate="if naming common shapes is not secure, run the instructional assistant pre-teach shape hunt and sort real shapes first.",
    vocab=[("side", "a straight edge of a 2D shape"), ("vertex", "a corner point where 2 sides meet (2 or more: vertices)"),
           ("closed", "the sides join up, no gaps")],
    words=["“How many straight sides? How many vertices?”", "“Is it a closed shape?”", "“It looks different. Count the sides. What is it?”"],
    routine="Trace it, check closed and straight, count the sides, say the name and why.",
    route=["Check it is closed with straight sides.", "Count the sides (and vertices).", "Name it: 3 triangle, 4 quadrilateral, 5 pentagon, 6 hexagon.",
           "Check the name when the shape is not neat or is turned.", "Square and rectangle are special quadrilaterals.", "Then name from words alone (6 sides)."],
    ido_watch=["<b>Says “not a pentagon, it is not neat”:</b> “Count the sides. 5 sides is a pentagon.”",
               "<b>Calls the curved shape a triangle:</b> “Are all the sides straight?”"],
    talk="Partner A traces and counts the sides aloud; partner B says the stem “It is a ___ because it has ___ straight sides.” Swap.",
    wedo_watch=["<b>Only the neat hexagon:</b> “Count the sides of B and C.”", "<b>Counts a side twice:</b> “Start at one vertex; mark it; go around once.”"],
    stuck="Put a dot on the first vertex and check off each side as you count it.",
    indep="Check every student's first ★ problem within 2 minutes. Shape cards on the tables. Read each question aloud.",
    skip="Protect: closed, straight, count the sides, name 3 to 6 sides. Leave Rashid's house and the drawing until naming is secure.",
    exits=["An L-shaped hexagon: hexagon, 6 straight sides.", "A right triangle is a triangle: 3 straight sides."],
    show="Show the 3 hexagons (neat, uneven, L shape). “Which are hexagons? How do you know?” (All: 6 straight sides.)",
    stems="“This shape is a ___ because it has ___ straight sides.” “It is closed.” “It is not a ___ because it has a curved side.”",
    support="Shape cards (regular and irregular), geoboards and bands, dot paper, rulers.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: side, vertex, closed.",
                      point="The number of straight sides names the shape, so we count sides, not judge how it looks.",
                      ell="Trace a side: “side”. Touch a corner: “vertex”. Trace all around: “closed”. Students echo and point.",
                      student="“This shape is a pentagon because it has 5 straight sides.” Rehearse: choral, partner, on your own.",
                      tier2="Give a shape card; students put a counter on each side as they count.",
                      watch="Students who name by look (“it is not a pentagon, it is crooked”). Response: “Count the sides.”")

T1 = "“Count the straight sides, then name it.”"
attach(L, {
    "prereq": [
        N("In this problem we count sides.", "A triangle has 3 straight sides.", ["Trace each side.", "Count: 1, 2, 3.", "Write 3."],
          "Frame: “A triangle has 3 sides.”", "Trace the sides with a finger.", "Counting a side twice. Response: “Start at one vertex, go around once.”", tools=[SH("triangle")]),
        N("In this problem we count vertices.", "A square has 4 vertices, where the sides meet.", ["Touch each vertex.", "Count 4.", "Write 4."],
          "Frame: “A square has 4 vertices.”", "Put a counter on each vertex.", "Writing 3. Response: “Touch each corner point once.”", tools=[SH("square")]),
        N("In this problem we find a closed shape.", "B is closed: the sides join up. A has a gap.", ["Trace A: a gap.", "Trace B: back to the start.", "Circle b."],
          "Frame: “B is closed.”", "Trace with a finger: can you get back to the start?", "Circling A. Response: “Is there a gap?”",
          stuck="Gate: if students cannot count sides, sort real shape cards first.", tools=[SH("triangle")]),
    ],
    "ido": [
        N("In this problem we name a shape that is not neat.", "It is closed with 5 straight sides, so it is a pentagon, whatever it looks like.",
          ["Check: closed, straight.", "Mark a start vertex.", "Count the sides: 5.", "5 sides: pentagon."],
          "Point and count aloud together.", "Check off each side with a pencil as you count.", "Saying “not a shape I know”. Response: " + T1,
          say="“It looks different. Count the sides. What is it?”", student="“This shape is a pentagon because it has 5 straight sides.”", tools=[SH("pentagon")]),
        N("In this problem we check Dana's idea.", "A triangle needs 3 straight sides; one side is curved, so it is not a triangle.",
          ["Count the sides: 3.", "Are they all straight? No.", "Circle False."], "Frame: “It is not a triangle because it has a curved side.”",
          "Lay a ruler on each side: does it touch all along?", "Saying True (3 sides). Response: “Are all the sides straight?”", tools=[SH("triangle")]),
    ],
    "wedo": [
        N("In this problem we count sides and vertices.", "6 sides and 6 vertices: the counts match on a polygon.", ["Count the sides: 6.", "Count the vertices: 6."],
          "Partners: A counts sides, B counts vertices.", "Counter on each vertex.", "Different numbers. Response: “Count again from a marked vertex.”", tools=[SH("hexagon")]),
        N("In this problem we name a 4-sided shape.", "4 straight sides: a quadrilateral, even when the sides are not equal.",
          ["Count the sides: 4.", "Not a square or rectangle.", "Write quadrilateral."], "Word card: quadrilateral = 4 sides.",
          "Show 3 different quadrilateral cards.", "Writing square. Response: “Are the sides equal? Are there right angles?”", tools=[SH("square", "rectangle")]),
        N("In this problem we check Esraa's idea.", "All 3 shapes have 6 straight sides, so all are hexagons; the neat one is not the only one.",
          ["Count A: 6.", "Count B: 6. Count C: 6.", "Circle False."], "Frame: “B is a hexagon because it has 6 straight sides.”",
          "Check off the sides of each shape.", "Circling True. Response: “Count the sides of B and C.”", tools=[SH("hexagon")]),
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
        N("In this problem we name 3 shapes.", "★★ Square (4 equal sides), pentagon (5), hexagon (6) (an assessment format: write the name).",
          ["1. Count the sides of A.", "2. Write its name.", "3. Do B and C."], "Word bank on the board.", "Write the number of sides first.",
          "Mixing pentagon and hexagon. Response: “5 or 6 sides?”", tell="“Count, then name.”", tools=[SH("square", "pentagon", "hexagon")]),
        N("In this problem we circle all the quadrilaterals.", "★★ Every shape with 4 straight sides: square, kite, rectangle, rhombus.",
          ["1. Count the sides of each.", "2. Circle every 4."], "Frame: “A quadrilateral has 4 sides.”", "Write the count under each shape.",
          "Missing the kite. Response: “Count its sides.”", tell="“There can be more than 1 answer.”", tools=[SH("square", "rectangle")]),
        N("In this problem we name from words.", "★★ 6 straight sides is a hexagon (an assessment format: circle 1 answer).", ["1. Read: 6 sides.", "2. Circle b."],
          "Read the choices aloud.", "Show a hexagon card.", "Circling pentagon. Response: “Pentagon is 5.”", tell="“Read the number of sides.”", tools=[SH("hexagon")]),
        N("In this problem we explain Rashid's name.", "★★★ It has 5 straight sides, so its math name is pentagon.", ["1. Count the sides: 5.", "2. Write pentagon and 5."],
          "Frame: “It is a pentagon because it has 5 straight sides.”", "Trace the sides.", "Writing house. Response: “What is its math name?”",
          tell="“Use the math name.”", reveals="Uses the math name with a reason. Skip if overloaded.", tools=[SH("pentagon")]),
        N("In this problem we draw a quadrilateral.", "★★★ Any closed shape with 4 straight sides that is not a square.",
          ["1. Choose 4 dots.", "2. Join them with a ruler.", "3. Check: 4 sides, closed."], "Frame: “My shape has 4 straight sides.”",
          "Give the first 2 dots.", "Draws a square. Response: “Make the sides different.”", tell="“Use a ruler. Close the shape.”",
          reveals="Draws to a property. Skip if overloaded.", tools=[DOTS]),
    ],
    "exit": [
        N("In this problem we name an L-shaped hexagon.", "6 straight sides: hexagon, even though it looks like an L.", ["Count the sides.", "Write the name."], "Read the question aloud.",
          "Read aloud; no prompting.", "Writing pentagon or “L”. Note it.", reveals="Names an irregular shape by counting."),
        N("In this problem we check a triangle.", "3 straight sides and closed: a triangle, even with a square corner.", ["Look at each side.", "Circle Yes, straight."], "Read the question aloud.",
          "Read aloud.", "Circling No (it looks different). Note it.", reveals="Uses straight and closed."),
    ],
})
finish(L)


# ---------------- 26 Nov: visual / concrete support card on every problem, warm-up teacher wording + tools (def-only)
from lessons import _gd as _gd_s


def S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _add_support(L, cards):
    for sec, lst in cards.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            g = p.get("guide") or ""
            ng = type(g)(g + _gd_s(support=s))
            if hasattr(g, "kw"): ng.kw = {**g.kw, "support": s}
            p["guide"] = ng


def WG(intro, steps, point, ell, tier2, watch, tools, support):
    return _gd_s(intro=intro, steps=steps, point=point, ell=ell, tier2=tier2, watch=watch, tools=tools, support=support)


GEO = lambda: {"k": "grid", "cols": 7, "rows": 5}


def _name(n, name, tool):
    return S([f"Hold a shape card like the picture (or make it on a geoboard).", f"Put a counter on each side as you trace it: {n} counters.", f"{n} straight sides: it is a {name}."],
             ["Put a dot on one vertex. Check off each side as you go around once.", f"Write {n} by the shape, then the name: {name}."],
             f"“The number of straight sides gives the name, not how it looks.”", [tool, DOTS])


_add_support(L, {
    "prereq": [_name(3, "triangle", SH("triangle")),
               S(["Put a counter on each corner of a square card.", "Count the counters: 4 vertices."], ["Draw a square. Put a dot on each vertex. Count: 4."],
                 "“A vertex is where 2 sides meet.”", [SH("square")]),
               S(["Make shape A and B with a band on a geoboard.", "Run a finger around each. Can you get back to the start without a gap?"],
                 ["Trace each shape with a pencil. A has a gap: open. B joins up: closed."], "“A closed shape has no gaps.”", [SH("triangle"), GEO()])],
    "ido": [_name(5, "pentagon", SH("pentagon")),
            S(["Lay a ruler along each side of the shape card.", "One side bends away from the ruler: it is curved."], ["Trace the curved side in red.", "A triangle needs 3 straight sides."],
              "“Count the sides, then check they are all straight.”", [SH("triangle")])],
    "wedo": [S(["Make the hexagon on a geoboard.", "Counter on each side: 6. Counter on each vertex: 6."], ["Check off the sides, dot the vertices. Count both."],
               "“A shape like this has as many vertices as sides.”", [SH("hexagon")]),
             _name(4, "quadrilateral", SH("square", "rectangle", "kite")),
             S(["Make A, B and C on geoboards.", "Count the sides of each: 6, 6, 6."], ["Write 6 under each shape."], "“All 3 have 6 straight sides, so all 3 are hexagons.”",
               [SH("hexagon", {"name": "hexagon", "regular": False})]),
             S(["Sort shape cards into piles by number of sides.", "Pick out the pile with 5 sides."], ["Write the number of sides under each shape: 5, 6, 5, 4, 5, 3.", "Circle the 5s."],
               "“Pentagons have 5 sides, whatever they look like.”", [SH("pentagon", "hexagon", "triangle")])],
    "youdo": [_name(3, "triangle", SH("triangle")),
              S(["Pentagon card: counters on the sides, then on the vertices.", "Count both: 5 and 5."], ["Check off the sides, dot the vertices."], "“5 sides and 5 vertices.”", [SH("pentagon")]),
              S(["Rectangle card: measure the sides with a ruler.", "2 long sides the same, 2 short sides the same, square corners."], ["Mark the long sides in red, short sides in blue."],
                "“A rectangle is a quadrilateral with square corners.”", [SH("rectangle", "square")]),
              S(["Count the sides of each card: 4, 5, 6."], ["Write the number under each shape, then the name."], "“4 equal sides and square corners: a square. 5: pentagon. 6: hexagon.”",
                [SH("square", "pentagon", "hexagon")]),
              S(["Sort the cards: count sides. Keep every card with 4 sides."], ["Write the number of sides under each shape. Circle all the 4s."],
                "“Square, kite, rectangle and rhombus all have 4 sides: quadrilaterals.”", [SH("square", "kite", "rectangle", "rhombus")]),
              S(["Make a shape with 6 straws on the table.", "Count the sides: 6. It is a hexagon."], ["Draw any shape with 6 straight sides."], "“6 sides is a hexagon.”", [SH("hexagon")]),
              _name(5, "pentagon", SH("pentagon")),
              S(["Make a 4-sided shape on a geoboard with sides of different lengths.", "Check: 4 sides, closed, not a square."],
                ["Join 4 dots on dot paper with a ruler.", "Count the sides: 4."], "“Any closed shape with 4 straight sides is a quadrilateral.”", [DOTS, GEO()])],
    "exit": [_name(6, "hexagon", SH("hexagon")), _name(3, "triangle", SH("right triangle"))],
})

L["warm4_guides"] = [
    gd(intro="In this box we multiply: 6 groups of 2.", steps=["Count in 2s 6 times.", "2, 4, 6, 8, 10, 12.", "Write 12."],
       point="6 × 2 is 6 equal groups of 2, the same as double 6.", ell="Frame: “6 groups of 2 is ___.”", tier2="Use 6 pairs of cubes.",
       watch="Writing 8. Response: “× means groups of.”", tools=[{"k": "equalgroups", "groups": 6, "each": 2, "total": 12}],
       support=S(["Make 6 pairs of cubes. Count in 2s."], ["Draw 6 pairs of dots."], "“6 twos is double 6: 12.”", [{"k": "array", "rows": 6, "cols": 2}])),
    gd(intro="In this box we read the time.", steps=["The short hand is just past 4.", "The long hand is on 3: 15 minutes.", "Write 4:15."],
       point="The long hand on 3 is 3 jumps of 5 minutes: 15 past 4.", ell="Frame: “It is ___.”", tier2="Use a clock with hands.",
       watch="Writing 3:20. Response: “Which is the hour hand?”", tools=[{"k": "clock", "time": "4:15"}],
       support=S(["Set a clock to 4 o’clock. Turn the long hand to 3.", "Count in 5s: 5, 10, 15."], ["Write 5, 10, 15 by the 1, 2, 3 on a clock drawing."], "“Quarter past 4 is 4:15.”",
                 [{"k": "clock", "time": "4:15"}])),
    gd(intro="In this box we check for 1 half.", steps=["Count the equal parts: 2.", "Count the shaded parts: 1.", "Circle Yes."],
       point="2 equal parts are halves; 1 shaded part is 1 half.", ell="Frame: “1 of 2 equal parts is shaded.”", tier2="Fold a paper strip in 2.",
       watch="Circling No. Response: “Are the 2 parts equal?”", tools=[{"k": "fractionbar", "den": 2, "shaded": 1}],
       support=S(["Fold a strip in half. Color 1 part."], ["Draw a bar in 2 equal parts. Shade 1."], "“Halves are 2 equal parts.”", [{"k": "fractionbar", "den": 2, "shaded": 1}])),
    gd(intro="In this box we subtract 52 − 17.", steps=["52 − 10 = 42.", "42 − 2 = 40.", "40 − 5 = 35."],
       point="Taking 17 as 10, 2 and 5 uses 40 as a stop.", ell="Frame: “52 take away 17 is ___.”", tier2="Use base 10.",
       watch="Writing 45 (7 − 2). Response: “Can we take 7 ones from 2 ones?”",
       tools=[{"k": "numberline", "from": 30, "to": 55, "step": 5, "labels": "all", "jumps": [[52, 42, "−10"], [42, 40, "−2"], [40, 35, "−5"]]}],
       support=S(["Build 52 with rods and cubes. Swap 1 rod for 10 cubes.", "Take 1 rod and 7 cubes away.", "Count: 35."], ["Number line: back 10, back 2, back 5."],
                 "“A ten can be split into 10 ones.”", [{"k": "column", "op": "-", "a": 52, "b": 17, "mode": "steps"}])),
]

# ---------- best tools (best-tools wave G2; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# The 2D shapes (tap sides and vertices) first, then the geoboard, then dot paper.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "equalgroups", "groups": 6, "each": 2, "total": 12}, {"k": "array", "rows": 6, "cols": 2}, {"k": "numberline", "from": 0, "to": 12, "step": 2, "labels": "all", "jumps": [[0, 2, "+2"], [2, 4, "+2"], [4, 6, "+2"], [6, 8, "+2"], [8, 10, "+2"], [10, 12, "+2"]]}],
        [{"k": "clock", "time": "4:15"}, {"k": "fractioncircles", "den": 4, "shaded": 1}],
        [{"k": "fractionbar", "den": 2, "shaded": 1}, {"k": "partition", "shape": "rectangle", "parts": 2, "shade": 1}, {"k": "fractioncircles", "den": 2, "shaded": 1}],
        [{"k": "column", "op": "-", "a": 52, "b": 17, "mode": "steps"}, {"k": "numberline", "from": 30, "to": 55, "step": 5, "labels": "all", "jumps": [[52, 42, "−10"], [42, 40, "−2"], [40, 35, "−5"]]}, {"k": "base10", "a": 52, "b": 17, "op": "-"}],
    ],
    "prereq": [
        [{"k": "shapes2d", "shapes": ["triangle"], "show": ["sides", "vertices"]}, {"k": "geoboard", "size": 5, "shapes": [[[0, 0], [4, 0], [2, 3]]], "show": ["sides"]}, {"k": "dots"}],
        [{"k": "shapes2d", "shapes": ["square"], "show": ["sides", "vertices"]}, {"k": "geoboard", "size": 5, "shapes": [[[0, 0], [3, 0], [3, 3], [0, 3]]], "show": ["sides"]}, {"k": "dots"}],
        [{"k": "shapes2d", "shapes": ["triangle"], "show": ["sides", "vertices"]}, {"k": "geoboard", "size": 5, "shapes": [[[0, 0], [4, 0], [2, 3]]], "show": ["sides"]}, {"k": "dots"}],
    ],
    "ido": [
        [{"k": "shapes2d", "shapes": ["pentagon"], "show": ["sides", "vertices"]}, {"k": "geoboard", "size": 5, "shapes": [[[2, 0], [4, 1], [3, 3], [1, 3], [0, 1]]], "show": ["sides"]}, {"k": "dots"}],
        [{"k": "shapes2d", "shapes": ["triangle"], "show": ["sides", "vertices"]}, {"k": "geoboard", "size": 5, "shapes": [[[0, 0], [4, 0], [2, 3]]], "show": ["sides"]}, {"k": "dots"}],
    ],
    "wedo": [
        [{"k": "shapes2d", "shapes": ["hexagon"], "show": ["sides", "vertices"]}, {"k": "geoboard", "size": 5, "shapes": [[[1, 0], [3, 0], [4, 2], [3, 4], [1, 4], [0, 2]]], "show": ["sides"]}, {"k": "dots"}],
        [{"k": "shapes2d", "shapes": ["square", "rectangle"], "show": ["sides", "vertices"]}, {"k": "geoboard", "size": 5, "shapes": [[[0, 0], [3, 0], [3, 3], [0, 3]], [[0, 0], [4, 0], [4, 2], [0, 2]]], "show": ["sides"]}, {"k": "dots"}],
        [{"k": "shapes2d", "shapes": ["hexagon"], "show": ["sides", "vertices"]}, {"k": "geoboard", "size": 5, "shapes": [[[1, 0], [3, 0], [4, 2], [3, 4], [1, 4], [0, 2]]], "show": ["sides"]}, {"k": "dots"}],
        [{"k": "shapes2d", "shapes": ["pentagon"], "show": ["sides", "vertices"]}, {"k": "geoboard", "size": 5, "shapes": [[[2, 0], [4, 1], [3, 3], [1, 3], [0, 1]]], "show": ["sides"]}, {"k": "dots"}],
    ],
    "youdo": [
        [{"k": "shapes2d", "shapes": ["triangle"], "show": ["sides", "vertices"]}, {"k": "geoboard", "size": 5, "shapes": [[[0, 0], [4, 0], [2, 3]]], "show": ["sides"]}, {"k": "dots"}],
        [{"k": "shapes2d", "shapes": ["pentagon"], "show": ["sides", "vertices"]}, {"k": "geoboard", "size": 5, "shapes": [[[2, 0], [4, 1], [3, 3], [1, 3], [0, 1]]], "show": ["sides"]}, {"k": "dots"}],
        [{"k": "shapes2d", "shapes": ["rectangle"], "show": ["sides", "vertices"]}, {"k": "geoboard", "size": 5, "shapes": [[[0, 0], [4, 0], [4, 2], [0, 2]]], "show": ["sides"]}, {"k": "dots"}],
        [{"k": "shapes2d", "shapes": ["square", "pentagon", "hexagon"], "show": ["sides", "vertices"]}, {"k": "geoboard", "size": 5, "shapes": [[[0, 0], [3, 0], [3, 3], [0, 3]], [[2, 0], [4, 1], [3, 3], [1, 3], [0, 1]], [[1, 0], [3, 0], [4, 2], [3, 4], [1, 4], [0, 2]]], "show": ["sides"]}, {"k": "dots"}],
        [{"k": "shapes2d", "shapes": ["square", "rectangle"], "show": ["sides", "vertices"]}, {"k": "geoboard", "size": 5, "shapes": [[[0, 0], [3, 0], [3, 3], [0, 3]], [[0, 0], [4, 0], [4, 2], [0, 2]]], "show": ["sides"]}, {"k": "dots"}],
        [{"k": "shapes2d", "shapes": ["hexagon"], "show": ["sides", "vertices"]}, {"k": "geoboard", "size": 5, "shapes": [[[1, 0], [3, 0], [4, 2], [3, 4], [1, 4], [0, 2]]], "show": ["sides"]}, {"k": "dots"}],
        [{"k": "shapes2d", "shapes": ["pentagon"], "show": ["sides", "vertices"]}, {"k": "geoboard", "size": 5, "shapes": [[[2, 0], [4, 1], [3, 3], [1, 3], [0, 1]]], "show": ["sides"]}, {"k": "dots"}],
        [{"k": "dots"}, {"k": "grid", "cols": 7, "rows": 5}],
    ],
    "exit": [
        [{"k": "shapes2d", "shapes": ["hexagon"], "show": ["sides", "vertices"]}, {"k": "geoboard", "size": 5, "shapes": [[[1, 0], [3, 0], [4, 2], [3, 4], [1, 4], [0, 2]]], "show": ["sides"]}, {"k": "dots"}],
        [{"k": "shapes2d", "shapes": ["right triangle"], "show": ["sides", "vertices"]}, {"k": "dots"}],
    ],
})
# the Visual / concrete support card's own tools: (concrete_tool, visual_tool) per problem
set_support_tools(L, {
    "warm": [
        ({"k": "equalgroups", "groups": 6, "each": 2, "total": 12}, {"k": "array", "rows": 6, "cols": 2}),
        ({"k": "clock", "time": "4:15"}, {"k": "fractioncircles", "den": 4, "shaded": 1}),
        ([{"k": "paperfold", "shape": "strip", "parts": 2, "shade": 1, "line": True}, {"k": "fractioncircles", "den": 2, "shaded": 1}], {"k": "fractionbar", "den": 2, "shaded": 1}),
        ([{"k": "base10", "a": 52, "b": 17, "op": "-"}, {"k": "bundles", "tens": 5, "ones": 2}], {"k": "numberline", "from": 30, "to": 55, "step": 5, "labels": "all", "jumps": [[52, 42, "−10"], [42, 40, "−2"], [40, 35, "−5"]]}),
    ],
    "prereq": [
        ([{"k": "geoboard", "size": 5, "shapes": [[[0, 0], [4, 0], [2, 3]]], "show": ["sides"]}, {"k": "dots"}], {"k": "shapes2d", "shapes": ["triangle"], "show": ["sides", "vertices"]}),
        ({"k": "shapes2d", "shapes": ["square"], "show": ["sides", "vertices"]}, {"k": "dots"}),
        ([{"k": "geoboard", "size": 5, "shapes": [[[0, 0], [4, 0], [2, 3]]], "show": ["sides"]}, {"k": "grid", "cols": 7, "rows": 5}], {"k": "shapes2d", "shapes": ["triangle"], "show": ["sides", "vertices"]}),
    ],
    "ido": [
        ([{"k": "geoboard", "size": 5, "shapes": [[[2, 0], [4, 1], [3, 3], [1, 3], [0, 1]]], "show": ["sides"]}, {"k": "dots"}], {"k": "shapes2d", "shapes": ["pentagon"], "show": ["sides", "vertices"]}),
        ({"k": "shapes2d", "shapes": ["triangle"], "show": ["sides", "vertices"]}, [{"k": "geoboard", "size": 5, "shapes": [[[0, 0], [4, 0], [2, 3]]], "show": ["sides"]}, {"k": "shapes2d", "shapes": ["triangle"], "show": ["sides", "vertices"]}]),
    ],
    "wedo": [
        ([{"k": "geoboard", "size": 5, "shapes": [[[1, 0], [3, 0], [4, 2], [3, 4], [1, 4], [0, 2]]], "show": ["sides"]}, {"k": "dots"}], {"k": "shapes2d", "shapes": ["hexagon"], "show": ["sides", "vertices"]}),
        ([{"k": "geoboard", "size": 5, "shapes": [[[0, 0], [3, 0], [3, 3], [0, 3]], [[0, 0], [4, 0], [4, 2], [0, 2]]], "show": ["sides"]}, {"k": "dots"}], {"k": "shapes2d", "shapes": ["square", "rectangle"], "show": ["sides", "vertices"]}),
        ({"k": "shapes2d", "shapes": ["hexagon", {"name": "hexagon", "regular": False}], "show": ["sides", "vertices"]}, [{"k": "geoboard", "size": 5, "shapes": [[[1, 0], [3, 0], [4, 2], [3, 4], [1, 4], [0, 2]]], "show": ["sides"]}, {"k": "shapes2d", "shapes": ["hexagon"], "show": ["sides", "vertices"]}]),
        ({"k": "shapes2d", "shapes": ["pentagon"], "show": ["sides", "vertices"]}, [{"k": "geoboard", "size": 5, "shapes": [[[2, 0], [4, 1], [3, 3], [1, 3], [0, 1]]], "show": ["sides"]}, {"k": "shapes2d", "shapes": ["pentagon"], "show": ["sides", "vertices"]}]),
    ],
    "youdo": [
        ([{"k": "geoboard", "size": 5, "shapes": [[[0, 0], [4, 0], [2, 3]]], "show": ["sides"]}, {"k": "dots"}], {"k": "shapes2d", "shapes": ["triangle"], "show": ["sides", "vertices"]}),
        ({"k": "shapes2d", "shapes": ["pentagon"], "show": ["sides", "vertices"]}, [{"k": "geoboard", "size": 5, "shapes": [[[2, 0], [4, 1], [3, 3], [1, 3], [0, 1]]], "show": ["sides"]}, {"k": "shapes2d", "shapes": ["pentagon"], "show": ["sides", "vertices"]}]),
        ({"k": "shapes2d", "shapes": ["rectangle", "square"], "show": ["sides", "vertices"]}, [{"k": "geoboard", "size": 5, "shapes": [[[0, 0], [4, 0], [4, 2], [0, 2]]], "show": ["sides"]}, {"k": "shapes2d", "shapes": ["rectangle"], "show": ["sides", "vertices"]}]),
        ({"k": "shapes2d", "shapes": ["square", "pentagon", "hexagon"], "show": ["sides", "vertices"]}, [{"k": "geoboard", "size": 5, "shapes": [[[0, 0], [3, 0], [3, 3], [0, 3]], [[2, 0], [4, 1], [3, 3], [1, 3], [0, 1]], [[1, 0], [3, 0], [4, 2], [3, 4], [1, 4], [0, 2]]], "show": ["sides"]}, {"k": "shapes2d", "shapes": ["square", "pentagon", "hexagon"], "show": ["sides", "vertices"]}]),
        ({"k": "shapes2d", "shapes": ["square", "kite", "rectangle", "rhombus"], "show": ["sides", "vertices"]}, [{"k": "geoboard", "size": 5, "shapes": [[[0, 0], [3, 0], [3, 3], [0, 3]], [[0, 0], [4, 0], [4, 2], [0, 2]]], "show": ["sides"]}, {"k": "shapes2d", "shapes": ["square", "rectangle"], "show": ["sides", "vertices"]}]),
        ({"k": "shapes2d", "shapes": ["hexagon"], "show": ["sides", "vertices"]}, [{"k": "geoboard", "size": 5, "shapes": [[[1, 0], [3, 0], [4, 2], [3, 4], [1, 4], [0, 2]]], "show": ["sides"]}, {"k": "shapes2d", "shapes": ["hexagon"], "show": ["sides", "vertices"]}]),
        ([{"k": "geoboard", "size": 5, "shapes": [[[2, 0], [4, 1], [3, 3], [1, 3], [0, 1]]], "show": ["sides"]}, {"k": "dots"}], {"k": "shapes2d", "shapes": ["pentagon"], "show": ["sides", "vertices"]}),
        ({"k": "dots"}, {"k": "grid", "cols": 7, "rows": 5}),
    ],
    "exit": [
        ([{"k": "geoboard", "size": 5, "shapes": [[[1, 0], [3, 0], [4, 2], [3, 4], [1, 4], [0, 2]]], "show": ["sides"]}, {"k": "dots"}], {"k": "shapes2d", "shapes": ["hexagon"], "show": ["sides", "vertices"]}),
        ({"k": "shapes2d", "shapes": ["right triangle"], "show": ["sides", "vertices"]}, {"k": "dots"}),
    ],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 6 × 2 with your number cards.', choices=[11, 12, 13], answer=12, correct_when='Shows 12 (the number cards): 12', tool={'k': 'equalgroups', 'groups': 6, 'each': 2, 'total': 12}),
        dict(mode='tap', card='word', prompt='Point to the clock that shows the time.', choices=['4:10', '4:15', '4:20'], answer='4:15', correct_when='Points to or taps 4:15: 4:15', tool={'k': 'clock', 'time': '4:15'}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is 1 half shaded?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes: Yes', tool={'k': 'fractionbar', 'den': 2, 'shaded': 1}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 52 − 17 with your number cards.', choices=[34, 35, 36], answer=35, correct_when='Shows 35 (the number cards): 35', tool={'k': 'numberline', 'from': 30, 'to': 55, 'step': 5, 'labels': 'all', 'jumps': [[52, 42, '−10'], [42, 40, '−2'], [40, 35, '−5']]}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show how many sides on your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3', tool={'k': 'shapes2d', 'shapes': ['triangle'], 'show': ['sides', 'vertices']}),
        dict(mode='hold_up', card='fingers', prompt='Show how many vertices on your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'shapes2d', 'shapes': ['square'], 'show': ['sides', 'vertices']}),
        dict(mode='say', prompt='Tell me the name of the shape.', frame='It is a ___.', correct_when='Says it (or points while the adult says it): b) B', tool={'k': 'shapes2d', 'shapes': ['triangle'], 'show': ['sides', 'vertices']}),
    ],
    "ido": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 straight sides (fingers or the 5 card): 5 straight sides. It is a pentagon.', tool={'k': 'shapes2d', 'shapes': ['pentagon'], 'show': ['sides', 'vertices']}),
        dict(mode='say', prompt='Tell me your answer.', frame='It is ___.', correct_when='Says it (or points while the adult says it): False. It has a curved side. A triangle has 3 straight sides.', tool={'k': 'shapes2d', 'shapes': ['triangle'], 'show': ['sides', 'vertices']}),
    ],
    "wedo": [
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ sides.', 'choices': [5, 6, 7], 'answer': 6, 'card': 'fingers'}, {'prompt': '___ vertices.', 'choices': [5, 6, 7], 'answer': 6, 'card': 'fingers'}], correct_when='Says 6 sides, 6 vertices (or holds up the number cards): 6 sides, 6 vertices', tool={'k': 'shapes2d', 'shapes': ['hexagon'], 'show': ['sides', 'vertices']}),
        dict(mode='say', prompt='Tell me the name of the shape.', frame='It is a ___.', correct_when='Says it (or points while the adult says it): quadrilateral (4 straight sides)', tool={'k': 'shapes2d', 'shapes': ['square', 'rectangle'], 'show': ['sides', 'vertices']}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='false', correct_when='Shows false: False. A, B and C all have 6 straight sides. They are all hexagons.', tool={'k': 'shapes2d', 'shapes': ['hexagon'], 'show': ['sides', 'vertices']}),
        dict(mode='tap', card='word', prompt='Point to all the pentagons.', choices=['A', 'B', 'C', 'D', 'E', 'F'], answers=['A', 'C', 'E'], correct_when='Points to A, C and E', tool={'k': 'shapes2d', 'shapes': ['pentagon'], 'show': ['sides', 'vertices']}),
    ],
    "youdo": [
        dict(mode='say', prompt='Tell me the name of the shape.', frame='It is a ___.', correct_when='Says it (or points while the adult says it): triangle', tool={'k': 'shapes2d', 'shapes': ['triangle'], 'show': ['sides', 'vertices']}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ sides.', 'choices': [4, 5, 6], 'answer': 5, 'card': 'fingers'}, {'prompt': '___ vertices.', 'choices': [4, 5, 6], 'answer': 5, 'card': 'fingers'}], correct_when='Says 5 sides, 5 vertices (or holds up the number cards): 5 sides, 5 vertices', tool={'k': 'shapes2d', 'shapes': ['pentagon'], 'show': ['sides', 'vertices']}),
        dict(mode='say', prompt='Tell me the name of the shape.', frame='It is a ___.', correct_when='Says it (or points while the adult says it): rectangle', tool={'k': 'shapes2d', 'shapes': ['rectangle'], 'show': ['sides', 'vertices']}),
        dict(mode='say', prompt='Tell me the name of the shape.', frame='It is a ___.', correct_when='Says it (or points while the adult says it): A square, B pentagon, C hexagon', tool={'k': 'shapes2d', 'shapes': ['square', 'pentagon', 'hexagon'], 'show': ['sides', 'vertices']}),
        dict(mode='tap', card='word', prompt='Point to all the quadrilaterals.', choices=['A', 'B', 'C', 'D', 'E', 'F'], answers=['A', 'B', 'D', 'F'], correct_when='Points to A, B, D and F', tool={'k': 'shapes2d', 'shapes': ['square', 'rectangle'], 'show': ['sides', 'vertices']}),
        dict(mode='say', prompt='Tell me your answer.', frame='b) ___.', correct_when='Says it (or points while the adult says it): b) hexagon', tool={'k': 'shapes2d', 'shapes': ['hexagon'], 'show': ['sides', 'vertices']}),
        dict(mode='say', prompt='Tell me your answer and how you know.', frame='I know because ___.', correct_when='Says it (or points while the adult says it): pentagon, 5', tool={'k': 'shapes2d', 'shapes': ['pentagon'], 'show': ['sides', 'vertices']}),
        dict(mode='build', prompt='Use the dot paper to show a quadrilateral that is not a square.', correct_when='Builds it: Any closed shape with 4 straight sides that is not a square (a rectangle, a rhombus, a kite).', tool={'k': 'dots'}),
    ],
    "exit": [
        dict(mode='say', prompt='Tell me your answer and how you know.', frame='I know because ___.', correct_when='Says it (or points while the adult says it): hexagon, 6', tool={'k': 'shapes2d', 'shapes': ['hexagon'], 'show': ['sides', 'vertices']}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is this shape a triangle?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes: Yes. Straight.', tool={'k': 'shapes2d', 'shapes': ['right triangle'], 'show': ['sides', 'vertices']}),
    ],
})
