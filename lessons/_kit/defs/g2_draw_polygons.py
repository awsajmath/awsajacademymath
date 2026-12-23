"""Grade 2 · Draw polygons.
Sources: WRM Y3 Summer Block 4 (Shape) Step 8 teaching slides, worksheet, answers, TA pre-teach and its Guide D teaching
guide (Curriculum Hub). A polygon is a closed 2D shape with straight sides; draw one by putting each vertex on a dot and
joining the dots with a ruler, closing the shape; count squares to keep the sides of a square equal; a rectangle has 2
pairs of equal sides. No measuring angles (later). Simplified for Grade 2 (SPED / ELL). Support lesson: the site lists
no CCSS code; we label it 2.G.A.1 (recognize and draw shapes with given attributes) because the G2 Geometry test asks to
name shapes and to draw a triangle and a hexagon. Test formats practised: name the shape, draw a triangle and a
hexagon, "circle all", True / False, "Explain why". Pictures are our own (dot paper, square grids). Year build yb47."""
from defs._yb47 import (N, attach, finish_warm, guide, gd, big, fr, frs, choices, TF, wq, Wm, calc, mc,
                        dotpaper, path, shape, shapes_abc, clock, trk)

SH = lambda *names: {"k": "shapes2d", "shapes": list(names), "show": ["sides", "vertices"]}
DOTS = {"k": "dots"}
GRID = {"k": "grid", "cols": 8, "rows": 6}
SQ = [(1, 1), (4, 1), (4, 4), (1, 4)]

WARM4 = [
    calc("40 + 30 =", "70", "Add tens", "fluency"),
    Wm(wq("Write the time.", clock(2, 45, r=96), "{B}"), "2:45", "What time does the clock show?", "Time", "last month"),
    dict(q='<p class="big">63 − 28</p>', a="35", slide="63 − 28 = ___ (column method)", strand="Subtract 2-digit numbers",
         when="last term", calc=True),
    Wm(wq("Count in 5s.", trk([5, 10, 15, None], cell=64, h=60, fs=30)), "20", "5, 10, 15, ___", "Times tables", "last week"),
]

L = dict(
    id="G2_Draw_polygons", warm_h=30, check_h=46,
    tools=["shapes2d", "dots", "grid", "ruler"],
    grade="Grade 2",
    title="Draw polygons",
    ican="I can draw polygons with straight sides on dot paper.",
    ccss="2.G.A.1",
    wrm="WRM Year 3 · Summer Block 4 · Step 8",
    prereq=[
        dict(q=wq("Write the number of sides.", shape("triangle", 110), "{B} sides"), a="3", slide="How many sides does a triangle have?"),
        dict(q=wq("Circle the polygon.", shapes_abc(["circle", "hexagon", "open"], s=110, gap=30), None), a="B (the hexagon)",
             slide="Which shape is closed with straight sides?"),
        dict(q=wq("Write the number of vertices.", shape("square", 100), "{B} vertices"), a="4", slide="How many vertices does a square have?"),
    ],
    intro=dict(
        vocab=[("polygon", "a closed 2D shape with straight sides"), ("side", "a straight edge of a shape"),
               ("vertex", "a corner point where 2 sides meet (2 or more: vertices)")],
        svg=dotpaper(7, 5, segs=path(*SQ), pts=SQ, write=False),
        rule="Put each vertex on a dot. Join the dots with a ruler. Close the shape.",
        stem="To make a ___ I need ___ sides and ___ vertices.",
    ),
    ido=[
        dict(prompt="Draw the last side. Make a square.", svg=dotpaper(7, 5, segs=path(*SQ, close=False), pts=SQ), work="",
             a="Join the bottom left vertex to the top left vertex: a square with 4 equal sides.",
             notes="3 sides are drawn. The last side joins the last vertex back to the first, so the shape is closed."),
        dict(prompt="Draw a rectangle. 1 side is drawn.", svg=dotpaper(7, 5, segs=[((1, 1), (5, 1))], pts=[(1, 1), (5, 1)]), work="",
             a="For example go down 2 dots from each end and join: 2 long sides and 2 short sides.",
             notes="Count dots: the opposite side is the same length. Go down, across, back up: 2 pairs of equal sides."),
        dict(prompt="Join the 3 crosses with a ruler. Write the name.", svg=dotpaper(7, 5, grid=True, crosses=[(1, 3), (5, 3), (3, 0)]),
             work=fr("It is a {B}."), a="triangle", notes="3 crosses joined by 3 straight sides make a triangle: 3 sides, 3 vertices."),
    ],
    wedo=[
        dict(prompt="Draw 2 sides to finish the rectangle.", svg=dotpaper(7, 5, segs=[((1, 1), (5, 1)), ((5, 1), (5, 3))], pts=[(1, 1), (5, 1), (5, 3)]),
             work="", a="A bottom side 4 squares long, then a left side 2 squares long."),
        dict(prompt="Draw a square. Each side is 3 squares long.", svg=dotpaper(8, 6, grid=True), work="", a="A square 3 squares by 3 squares."),
        dict(prompt="Write the name of the shape.", svg=shape("pentagon", 150), work=fr("It is a {B}."), a="pentagon (5 sides)"),
        dict(prompt="Maha says: “If I join the 4 crosses, I make a square.” Circle True or False.",
             svg=dotpaper(7, 5, grid=True, crosses=[(1, 1), (5, 1), (5, 3), (1, 3)]), work=TF,
             a="False. It makes a rectangle: 2 sides are 4 squares, 2 sides are 2 squares."),
    ],
    youdo=[
        dict(stars=1, prompt="Draw the last side. Make a triangle.", svg=dotpaper(7, 5, segs=[((1, 4), (5, 4)), ((5, 4), (3, 1))], pts=[(1, 4), (5, 4), (3, 1)]),
             work="", a="Join the top vertex to the bottom left vertex."),
        dict(stars=1, prompt="Write the name of the shape.", svg=shape("rectangle", 130), work=fr("It is a {B}."), a="rectangle"),
        dict(stars=1, prompt="Draw a triangle.", svg=dotpaper(7, 5), work="", a="Any 3 dots, not in a line, joined with 3 straight sides."),
        dict(stars=2, prompt="Draw a square. Each side is 2 squares long.", svg=dotpaper(8, 6, grid=True), work="", a="A 2 by 2 square."),
        dict(stars=2, prompt="Draw a hexagon. It has 6 sides.", svg=dotpaper(7, 5), work="", a="Any closed shape with 6 straight sides and 6 vertices."),
        dict(stars=2, prompt="Circle all the polygons.", svg=shapes_abc(["triangle", "circle", "pentagon", "open"], s=120, gap=30),
             work="", a="A and C"),
        dict(stars=3, prompt="Draw a rectangle that is not a square.", svg=dotpaper(8, 6, grid=True), work="",
             a="Any rectangle with 2 long and 2 short sides (e.g. 4 by 2)."),
        dict(stars=3, prompt="Explain why this shape is not a polygon.", svg=shape("curved", 130),
             work=fr("A polygon has only {B} sides."), a="straight (it has a curved side)"),
    ],
    exit=[
        dict(wide=True, prompt="Draw a rectangle that is not a square.", svg=dotpaper(8, 4), work="", a="Any rectangle with 2 long and 2 short sides."),
        dict(wide=True, prompt="Write the name of the shape.", svg=shape("hexagon", 120), work=fr("It is a {B}."), a="hexagon"),
    ],
)
L["student_intro"] = "In this lesson we will draw polygons. We put each vertex on a dot and join the dots with a ruler."
finish_warm(L, WARM4, "Give base ten rods for box 1, a clock for box 2, grid paper for box 3 and a hundred square for box 4.")

L["guide_src"] = "Guide D · WRM Y3 · Summer · Block 4 · Step 8 · Draw polygons"
L["guide_url"] = "https://drive.google.com/file/d/1ZoKg1dr9nUIUJsRYrp-inRcV10xfYI88/view"
L["guide"] = guide(
    one="A polygon is a closed 2D shape with straight sides; we draw one by putting each vertex on a dot and joining the dots with a ruler: “To make a ___ I need ___ sides and ___ vertices.”",
    dnm="every vertex sits on a dot and every side is drawn with a ruler, then the last vertex joins back to the first so the shape is closed. Count squares to make sides equal.",
    model="Dot paper (or square grid paper) and a ruler; a half-drawn shape to finish first.",
    avoid="Free-hand drawing; accepting only one right shape (most shapes can be drawn many ways); measuring angles (later).",
    strands=["add tens (fluency)", "time (last month)", "subtract 2-digit numbers (last term)", "times tables (last week)"],
    checks=["A triangle has 3 sides.", "Picks the closed shape with straight sides.", "A square has 4 vertices."],
    gate="if students cannot name the sides and vertices of a shape, build shapes on a geoboard with a band first, then copy them onto dots.",
    vocab=[("polygon", "a closed 2D shape with straight sides"), ("side", "a straight edge of a shape"),
           ("vertex", "a corner point where 2 sides meet (2 or more: vertices)")],
    words=["“Use your ruler to join the dots. Keep it straight.”", "“How many squares along? How many down?”",
           "“Is your shape closed? Are the sides straight?”"],
    routine="See it, touch the dot, say “vertex”, join with a ruler, check it is closed.",
    route=["Name the polygon: how many sides and vertices?", "Mark one vertex on a dot, then the next.", "Join the 2 dots with a ruler: 1 straight side.",
           "For a square, count squares so all sides are equal.", "Add the last vertices; join back to the first to close.", "Then draw from a name only (triangle, hexagon)."],
    ido_watch=["<b>Wobbly free-hand sides:</b> “Put the ruler on 2 dots, then draw.”",
               "<b>Leaves the shape open:</b> “Join the last vertex back to the first.”"],
    talk="Partner A says the vertices (“on this dot, then this dot”), partner B draws with the ruler. Swap for the next shape.",
    wedo_watch=["<b>Square with unequal sides:</b> “Count the squares on each side. Are they all 3?”",
                "<b>Says 4 crosses always make a square:</b> “Count the squares: 4 along, 2 down.”"],
    stuck="Give a geoboard and a band to build it first, then copy onto the dots. Give the first vertex.",
    indep="Check every student's first ★ problem within 2 minutes. A ruler on every desk. Read each question aloud.",
    skip="Protect: vertex on a dot, ruler, closed shape. Leave the hexagon and the Explain item until finishing shapes is secure.",
    exits=["A rectangle that is not a square: 2 pairs of equal sides, vertices on dots.", "Names a hexagon from 6 sides."],
    show="Show a finished and a half-finished shape. “Where does the last vertex go? How do you know it is a square?”",
    stems="“A polygon has straight sides and is closed.” “To make a ___ I need ___ sides and ___ vertices.” “Each vertex is on a dot.”",
    support="Dot paper, square grid paper, rulers, a geoboard and bands, 2D shapes.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: polygon, side, vertex.",
                      point="A polygon is closed and every side is straight, so a circle or an open shape is not a polygon; sides meet at vertices.",
                      ell="Trace a side with a finger: “side”. Touch a corner: “vertex”. Students echo and touch.",
                      student="“A polygon has straight sides and is closed.” Rehearse: choral, partner, on your own.",
                      tier2="Students make a square on a geoboard, touch each vertex and count the sides.",
                      watch="Students who call a circle a polygon. Response: “Is every side straight?”")

attach(L, {
    "prereq": [
        N("In this problem we count sides.", "A triangle has 3 straight sides.", ["Trace each side.", "Count: 1, 2, 3.", "Write 3."],
          "Frame: “A triangle has 3 sides.”", "Trace the sides with a finger.", "Counting a side twice. Response: “Start at one vertex, go around once.”", tools=[SH("triangle")]),
        N("In this problem we find a polygon.", "A polygon is closed with straight sides: the hexagon. The circle is curved; C is open.", ["Is it closed?", "Are the sides straight?", "Circle B."],
          "Frame: “B is closed with straight sides.”", "Trace each shape: does the finger get back to the start?", "Circling the circle. Response: “Is the side straight?”", tools=[SH("hexagon", "circle")]),
        N("In this problem we count vertices.", "A square has 4 vertices, where the sides meet.", ["Touch each vertex.", "Count 4.", "Write 4."],
          "Frame: “A square has 4 vertices.”", "Put a counter on each vertex.", "Writing 3. Response: “Touch each corner point once.”", tools=[SH("square")]),
    ],
    "ido": [
        N("In this problem we finish a square.", "3 sides are drawn; the last side joins the last vertex to the first, so the shape is closed.", ["Find the 2 ends.", "Put the ruler on both dots.", "Draw the side."],
          "Frame: “I join the last vertex to the first.”", "Hold the ruler for the student; they draw.", "Draws free-hand. Response: “Ruler on 2 dots, then draw.”",
          say="“Is your shape closed? Are the sides straight?”", tools=[DOTS]),
        N("In this problem we draw a rectangle.", "A rectangle has 2 pairs of equal sides, so the side opposite the drawn one has the same length.", ["Go down 2 dots from each end.", "Join the new dots.", "Close the shape."],
          "Frame: “A rectangle has 2 long sides and 2 short sides.”", "Count the dots aloud with the student.", "Opposite sides not equal. Response: “Count the dots on each side.”", tools=[DOTS, SH("rectangle")]),
        N("In this problem we join 3 crosses.", "3 crosses joined with straight sides make 3 sides and 3 vertices: a triangle.", ["Join cross 1 to cross 2.", "Then 2 to 3, then 3 to 1.", "Write triangle."],
          "Frame: “It has 3 sides, so it is a triangle.”", "Number the crosses 1, 2, 3.", "Leaves a gap. Response: “Join back to the start.”",
          student="“To make a triangle I need 3 sides and 3 vertices.”", tools=[SH("triangle")]),
    ],
    "wedo": [
        N("In this problem we finish a rectangle.", "The bottom side matches the top (4 squares); the left side matches the right (2 squares).", ["Draw the bottom side.", "Draw the left side.", "Check it is closed."],
          "Frame: “Opposite sides are equal.”", "Count the dots with a finger.", "Bottom side too short. Response: “Count: is it 4 like the top?”", tools=[DOTS]),
        N("In this problem we draw a square.", "All 4 sides are 3 squares long, so the square is equal on every side.", ["Mark a vertex on a corner.", "Count 3 squares along, 3 down.", "Join with a ruler."],
          "Frame: “All 4 sides are 3 squares long.”", "Give a 3-square paper strip to check each side.", "3 along but 2 down. Response: “Count each side.”", tools=[GRID]),
        N("In this problem we name a shape.", "It has 5 straight sides and 5 vertices: a pentagon.", ["Count the sides: 5.", "5 sides is a pentagon.", "Write pentagon."],
          "Frame: “It has 5 sides, so it is a pentagon.”", "Show word cards: hexagon, pentagon.", "Writing hexagon. Response: “Count the sides again.”", tools=[SH("pentagon", "hexagon")]),
        N("In this problem we check Maha's idea.", "The sides are 4 squares and 2 squares, not all equal, so it is a rectangle.", ["Count the top: 4.", "Count the side: 2.", "Circle False."],
          "Frame: “The sides are not equal, so it is not a square.”", "Count squares with a finger.", "Circling True. Response: “Are all 4 sides the same?”", tools=[GRID]),
    ],
    "youdo": [
        N("In this problem we finish a triangle.", "2 sides are drawn; join the last vertex to the first to close it.", ["Find the 2 open ends.", "Ruler on both dots.", "Draw."],
          "Frame: “I close the shape.”", "Hold the ruler steady for them.", "Free-hand line. Response: “Use the ruler.”", tell="“Use your ruler. Close the shape.”", tools=[DOTS]),
        N("In this problem we name a shape.", "4 straight sides, 2 long and 2 short: a rectangle.", ["Count the sides.", "Compare the lengths.", "Write rectangle."],
          "Frame: “It has 2 long and 2 short sides.”", "Show shape word cards.", "Writing square. Response: “Are all sides the same?”", tell="“Look at the side lengths.”", tools=[SH("rectangle", "square")]),
        N("In this problem we draw a triangle.", "Any 3 dots that are not in a line make a triangle.", ["Choose 3 dots.", "Join them with a ruler.", "Close the shape."],
          "Frame: “3 sides, 3 vertices.”", "Mark 3 dots for them first.", "3 dots in a line. Response: “Can that make a shape?”", tell="“There are many right answers.”", tools=[DOTS]),
        N("In this problem we draw a square.", "Each side is 2 squares long, so all 4 sides are equal.", ["Mark a vertex.", "Count 2 along, 2 down.", "Join and close."],
          "Frame: “All 4 sides are 2 squares long.”", "Give a 2-square strip to check.", "Unequal sides. Response: “Count each side.”", tell="“Count the squares on each side.”", tools=[GRID]),
        N("In this problem we draw a hexagon.", "A hexagon has 6 straight sides and 6 vertices; it can look many ways.", ["Mark 6 dots in a ring.", "Join them in order.", "Count 6 sides."],
          "Frame: “To make a hexagon I need 6 sides and 6 vertices.”", "Show a pattern block hexagon.", "5 or 7 sides. Response: “Count the sides.”", tell="“Count your sides at the end.”", tools=[DOTS, SH("hexagon")]),
        N("In this problem we circle all the polygons.", "The triangle and the pentagon are closed with straight sides; the circle is curved, D is open.", ["Check each: closed?", "Check: straight sides?", "Circle A and C."],
          "Frame: “A polygon is closed with straight sides.”", "Trace each shape with a finger.", "Circling the open shape. Response: “Does it close?”", tell="“There can be more than 1 answer.”", tools=[SH("triangle", "pentagon", "circle")]),
        N("In this problem we draw a rectangle that is not a square.", "A rectangle has 2 pairs of equal sides; not a square means the long and short sides are different.", ["Draw a long side.", "Draw a shorter side.", "Match the opposite sides."],
          "Frame: “2 long sides and 2 short sides.”", "Give the first 2 vertices.", "Draws a square. Response: “Are all sides the same?”",
          tell="“Make the long sides longer than the short sides.”", reveals="Draws to a rule. Skip if overloaded.", tools=[GRID]),
        N("In this problem we explain.", "A polygon has only straight sides; this shape has a curved side.", ["Find the curved side.", "Write straight."],
          "Frame: “It is not a polygon because it has a curved side.”", "Trace the curved side.", "Writing 4. Response: “What kind of sides?”",
          tell="“Look at every side.”", reveals="Explains polygon. Skip if overloaded.", tools=[SH("semicircle")]),
    ],
    "exit": [
        N("In this problem we draw a rectangle.", "2 pairs of equal sides, long and short.", ["Draw.", "Close it."], "Read the question aloud.",
          "Read aloud; no prompting.", "A square or an open shape. Note it.", reveals="Draws a polygon to a rule."),
        N("In this problem we name a shape.", "6 sides: hexagon.", ["Count the sides.", "Write the name."], "Read the question aloud.",
          "Read aloud.", "Writing pentagon. Note it.", reveals="Names a hexagon."),
    ],
})


# ---- 27 Nov (player QA gaps): Visual / concrete support card on every problem; wording and tools for each warm-up box
from defs._g2gap import S, close_gaps, SHAPE, GRID, BUN, COL, CLK, MULT, NLJ  # noqa: E402

GEO = "Make it on a geoboard with a rubber band."


def _sh(*names):
    return {"k": "shapes2d", "shapes": list(names), "show": ["sides", "vertices"]}


DOTS = {"k": "dots"}

close_gaps(L, {
    "prereq": [
        S(["Make a triangle with 3 straws.", "Touch each straw: 3."], ["Number each side 1, 2, 3."], "“Tri means 3.”", [_sh("triangle")]),
        S(["Trace each shape with a finger.", "Curved part? Not a polygon. All straight and closed? Polygon."], ["Color the straight sides. Ring any curve."], "“A polygon: closed, straight sides only.”", [_sh("hexagon", "circle")]),
        S(["Make a square with 4 straws.", "Put a dot of clay on each corner: 4."], ["Dot each corner. Count the dots."], "“A vertex is a corner.”", [_sh("square")]),
    ],
    "ido": [
        S([GEO, "3 sides are there. Stretch the band to close the shape."], ["Count the dots on each side: all the same.", "Join the last 2 vertices with a ruler."], "“A square has 4 equal sides.”", [DOTS, _sh("square")]),
        S([GEO, "Go down the same number of dots from each end."], ["Draw 2 short sides the same length. Join them."], "“2 long sides, 2 short sides.”", [DOTS, _sh("rectangle")]),
        S(["Put 3 counters on the crosses. Join them with 3 straws."], ["Use a ruler to join the crosses. Count the sides."], "“3 straight sides: a triangle.”", [_sh("triangle")]),
    ],
    "wedo": [
        S([GEO, "Copy the long side. Copy the short side."], ["Count the squares on the top side: 4. Draw the bottom side 4 too."], "“Opposite sides are the same length.”", [DOTS, _sh("rectangle")]),
        S(["Make a square with 4 strips each 3 squares long."], ["Count 3 squares along each side on the grid."], "“4 sides, all 3 squares long.”", [GRID(8, 6), _sh("square")]),
        S(["Make the shape with straws. Count the straws: 5."], ["Number each side. 5 sides."], "“5 sides: a pentagon.”", [_sh("pentagon")]),
        S(["Join the crosses with straws.", "Compare the straws: 2 long, 2 short."], ["Count the squares along each side: 4 and 2."], "“A square needs 4 equal sides.”", [GRID(8, 6), _sh("rectangle", "square")]),
    ],
    "youdo": [
        S([GEO, "Stretch the band from the top to close the shape."], ["Join the top dot to the bottom left dot with a ruler."], "“3 sides, closed.”", [DOTS, _sh("triangle")]),
        S(["Make the shape with straws.", "Compare the sides: 2 long, 2 short."], ["Count the squares along each side."], "“2 long and 2 short sides: a rectangle.”", [_sh("rectangle", "square")]),
        S(["Put 3 counters on dots, not in a line. Join them."], ["Pick 3 dots. Join them with a ruler."], "“Any 3 corners make a triangle.”", [DOTS, _sh("triangle")]),
        S(["Make a square with 4 strips each 2 squares long."], ["Count 2 squares along each side."], "“All 4 sides the same.”", [GRID(8, 6), _sh("square")]),
        S([GEO, "Count the corners as you go: 6."], ["Put 6 dots. Join them in order. Close the shape."], "“6 sides, 6 vertices.”", [DOTS, _sh("hexagon")]),
        S(["Trace each shape with a finger: curves or all straight?"], ["Ring each curve. Color each straight side."], "“Polygons: only straight sides.”", [_sh("triangle", "pentagon", "circle")]),
        S([GEO, "Make 2 long sides and 2 short sides."], ["Draw 4 squares across, 2 squares down."], "“Long and short sides: not a square.”", [GRID(8, 6), _sh("rectangle")]),
        S(["Trace the shape with a finger. Feel the curve."], ["Color the curved side."], "“A curved side: not a polygon.”", [_sh("semicircle")]),
    ],
    "exit": [
        S([GEO, "Make 2 long sides and 2 short sides."], ["Draw 4 squares across, 2 down."], "“Long and short sides.”", [GRID(8, 6), _sh("rectangle")]),
        S(["Make the shape with straws. Count them: 6."], ["Number each side."], "“6 sides: a hexagon.”", [_sh("hexagon")]),
    ],
}, [
    dict(intro="In this box we add 40 + 30.", steps=["4 tens and 3 tens is 7 tens.", "Write 70."], point="Add tens like ones: 4 + 3 = 7, so 40 + 30 = 70.",
         ell="Frame: “4 tens and 3 tens is ___ tens.”", tier2="Use rods.", watch="Writing 7. Response: “7 tens. Write 70.”", tools=[BUN(70)],
         support=S(["Put out 4 rods and 3 rods. Count in 10s: 70."], ["Draw 4 sticks and 3 sticks."], "“7 tens is 70.”", [BUN(70)])),
    dict(intro="In this box we read the time.", steps=["The short hand is between 2 and 3: 2.", "The long hand is on 9: count in 5s, 45.", "Write 2:45."],
         point="The short hand is the hour. The long hand shows the minutes in 5s.", ell="Frame: “It is ___.”", tier2="Count in 5s around a clock.",
         watch="Writing 3:45. Response: “The short hand has not reached 3.”", tools=[CLK("2:45")],
         support=S(["Set a clock to 2:00. Move the long hand to 9, counting in 5s."], ["Draw the clock. Write 5, 10, 15 ... by the numbers."], "“Long hand on 9: 45 minutes.”", [CLK("2:45")])),
    dict(intro="In this box we find 63 − 28.", steps=["Ones: 3 − 8 cannot. Exchange 1 ten.", "13 − 8 = 5.", "Tens: 5 − 2 = 3. 35."], point="Exchange 1 ten for 10 ones when there are not enough ones.",
         ell="Frame: “63 − 28 = ___.”", tier2="Build 63 with base 10.", watch="Writing 45 (takes 3 from 8). Response: “Top number first. Exchange.”", tools=[COL("-", 63, 28)],
         support=S(["Build 63. Swap 1 rod for 10 cubes: 13.", "Take 8 cubes and 2 rods: 35."], ["Draw sticks and dots. Break 1 stick."], "“1 ten is 10 ones.”", [BUN(63), COL("-", 63, 28)])),
    dict(intro="In this box we count in 5s.", steps=["5, 10, 15.", "5 more: 20."], point="Each number is 5 more.", ell="Frame: “5 more than 15 is ___.”",
         tier2="Count fingers in 5s.", watch="Writing 16. Response: “Count in 5s, not 1s.”", tools=[MULT(5), NLJ(0, 20, 5, [[15, 20, "+5"]])],
         support=S(["Hold up 4 hands, one at a time: 5, 10, 15, 20."], ["Draw a line in 5s. Jump 5 from 15."], "“Add 5 each time.”", [MULT(5)])),
])

# ---------- best tools (best-tools wave G2; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# The geoboard (make the polygon with bands) first, then the named 2D shapes, then dot paper.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "bundles", "tens": 7, "ones": 0}, {"k": "base10", "a": 40, "b": 30, "op": "+"}, {"k": "pvchart", "digits": 70}],
        [{"k": "clock", "time": "2:45"}, {"k": "fractioncircles", "den": 4, "shaded": 3}],
        [{"k": "column", "op": "-", "a": 63, "b": 28, "mode": "steps"}, {"k": "bundles", "tens": 6, "ones": 3}, {"k": "base10", "a": 63, "b": 28, "op": "-"}],
        [{"k": "multchart", "col": 5}, {"k": "numberline", "from": 0, "to": 20, "step": 5, "labels": "all", "jumps": [[15, 20, "+5"]]}, {"k": "base10", "a": 15, "b": 5, "op": "+"}],
    ],
    "prereq": [
        [{"k": "geoboard", "size": 5, "shapes": [[[0, 0], [4, 0], [2, 3]]], "show": ["sides"]}, {"k": "shapes2d", "shapes": ["triangle"], "show": ["sides", "vertices"]}, {"k": "dots"}],
        [{"k": "geoboard", "size": 5, "shapes": [[[1, 0], [3, 0], [4, 2], [3, 4], [1, 4], [0, 2]]], "show": ["sides"]}, {"k": "shapes2d", "shapes": ["hexagon", "circle"], "show": ["sides", "vertices"]}, {"k": "dots"}],
        [{"k": "geoboard", "size": 5, "shapes": [[[0, 0], [3, 0], [3, 3], [0, 3]]], "show": ["sides"]}, {"k": "shapes2d", "shapes": ["square"], "show": ["sides", "vertices"]}, {"k": "dots"}],
    ],
    "ido": [
        [{"k": "geoboard", "size": 5, "shapes": [[[0, 0], [3, 0], [3, 3], [0, 3]]], "show": ["sides"]}, {"k": "shapes2d", "shapes": ["square"], "show": ["sides", "vertices"]}, {"k": "dots"}],
        [{"k": "geoboard", "size": 5, "shapes": [[[0, 0], [4, 0], [4, 2], [0, 2]]], "show": ["sides"]}, {"k": "shapes2d", "shapes": ["rectangle"], "show": ["sides", "vertices"]}, {"k": "dots"}],
        [{"k": "geoboard", "size": 5, "shapes": [[[0, 0], [4, 0], [2, 3]]], "show": ["sides"]}, {"k": "shapes2d", "shapes": ["triangle"], "show": ["sides", "vertices"]}, {"k": "dots"}],
    ],
    "wedo": [
        [{"k": "geoboard", "size": 5, "shapes": [[[0, 0], [4, 0], [4, 2], [0, 2]]], "show": ["sides"]}, {"k": "shapes2d", "shapes": ["rectangle"], "show": ["sides", "vertices"]}, {"k": "dots"}],
        [{"k": "geoboard", "size": 5, "shapes": [[[0, 0], [3, 0], [3, 3], [0, 3]]], "show": ["sides"]}, {"k": "shapes2d", "shapes": ["square"], "show": ["sides", "vertices"]}, {"k": "dots"}],
        [{"k": "geoboard", "size": 5, "shapes": [[[2, 0], [4, 1], [3, 3], [1, 3], [0, 1]], [[1, 0], [3, 0], [4, 2], [3, 4], [1, 4], [0, 2]]], "show": ["sides"]}, {"k": "shapes2d", "shapes": ["pentagon", "hexagon"], "show": ["sides", "vertices"]}, {"k": "dots"}],
        [{"k": "geoboard", "size": 5, "shapes": [[[0, 0], [4, 0], [4, 2], [0, 2]], [[0, 0], [3, 0], [3, 3], [0, 3]]], "show": ["sides"]}, {"k": "shapes2d", "shapes": ["rectangle", "square"], "show": ["sides", "vertices"]}, {"k": "dots"}],
    ],
    "youdo": [
        [{"k": "geoboard", "size": 5, "shapes": [[[0, 0], [4, 0], [2, 3]]], "show": ["sides"]}, {"k": "shapes2d", "shapes": ["triangle"], "show": ["sides", "vertices"]}, {"k": "dots"}],
        [{"k": "geoboard", "size": 5, "shapes": [[[0, 0], [4, 0], [4, 2], [0, 2]], [[0, 0], [3, 0], [3, 3], [0, 3]]], "show": ["sides"]}, {"k": "shapes2d", "shapes": ["rectangle", "square"], "show": ["sides", "vertices"]}, {"k": "dots"}],
        [{"k": "geoboard", "size": 5, "shapes": [[[0, 0], [4, 0], [2, 3]]], "show": ["sides"]}, {"k": "shapes2d", "shapes": ["triangle"], "show": ["sides", "vertices"]}, {"k": "dots"}],
        [{"k": "geoboard", "size": 5, "shapes": [[[0, 0], [3, 0], [3, 3], [0, 3]]], "show": ["sides"]}, {"k": "shapes2d", "shapes": ["square"], "show": ["sides", "vertices"]}, {"k": "dots"}],
        [{"k": "geoboard", "size": 5, "shapes": [[[1, 0], [3, 0], [4, 2], [3, 4], [1, 4], [0, 2]]], "show": ["sides"]}, {"k": "shapes2d", "shapes": ["hexagon"], "show": ["sides", "vertices"]}, {"k": "dots"}],
        [{"k": "geoboard", "size": 5, "shapes": [[[0, 0], [4, 0], [2, 3]], [[2, 0], [4, 1], [3, 3], [1, 3], [0, 1]]], "show": ["sides"]}, {"k": "shapes2d", "shapes": ["triangle", "pentagon", "circle"], "show": ["sides", "vertices"]}, {"k": "dots"}],
        [{"k": "geoboard", "size": 5, "shapes": [[[0, 0], [4, 0], [4, 2], [0, 2]]], "show": ["sides"]}, {"k": "shapes2d", "shapes": ["rectangle"], "show": ["sides", "vertices"]}, {"k": "dots"}],
        [{"k": "shapes2d", "shapes": ["semicircle"], "show": ["sides", "vertices"]}, {"k": "dots"}],
    ],
    "exit": [
        [{"k": "geoboard", "size": 5, "shapes": [[[0, 0], [4, 0], [4, 2], [0, 2]]], "show": ["sides"]}, {"k": "shapes2d", "shapes": ["rectangle"], "show": ["sides", "vertices"]}, {"k": "dots"}],
        [{"k": "geoboard", "size": 5, "shapes": [[[1, 0], [3, 0], [4, 2], [3, 4], [1, 4], [0, 2]]], "show": ["sides"]}, {"k": "shapes2d", "shapes": ["hexagon"], "show": ["sides", "vertices"]}, {"k": "dots"}],
    ],
})
# the Visual / concrete support card's own tools: (concrete_tool, visual_tool) per problem
set_support_tools(L, {
    "warm": [
        ([{"k": "base10", "a": 40, "b": 30, "op": "+"}, {"k": "pvchart", "digits": 40}], {"k": "bundles", "tens": 7, "ones": 0}),
        ({"k": "clock", "time": "2:45"}, {"k": "fractioncircles", "den": 4, "shaded": 3}),
        ([{"k": "base10", "a": 63, "b": 28, "op": "-"}, {"k": "pvchart", "digits": 63}], {"k": "bundles", "tens": 6, "ones": 3}),
        ({"k": "multchart", "col": 5}, {"k": "numberline", "from": 0, "to": 20, "step": 5, "labels": "all", "jumps": [[15, 20, "+5"]]}),
    ],
    "prereq": [
        ({"k": "shapes2d", "shapes": ["triangle"], "show": ["sides", "vertices"]}, {"k": "dots"}),
        ({"k": "shapes2d", "shapes": ["hexagon", "circle"], "show": ["sides", "vertices"]}, [{"k": "geoboard", "size": 5, "shapes": [[[1, 0], [3, 0], [4, 2], [3, 4], [1, 4], [0, 2]]], "show": ["sides"]}, {"k": "shapes2d", "shapes": ["hexagon", "circle"], "show": ["sides", "vertices"]}]),
        ({"k": "shapes2d", "shapes": ["square"], "show": ["sides", "vertices"]}, {"k": "dots"}),
    ],
    "ido": [
        ([{"k": "geoboard", "size": 5, "shapes": [[[0, 0], [3, 0], [3, 3], [0, 3]]], "show": ["sides"]}, {"k": "shapes2d", "shapes": ["square"], "show": ["sides", "vertices"]}], {"k": "dots"}),
        ([{"k": "geoboard", "size": 5, "shapes": [[[0, 0], [4, 0], [4, 2], [0, 2]]], "show": ["sides"]}, {"k": "dots"}], {"k": "shapes2d", "shapes": ["rectangle"], "show": ["sides", "vertices"]}),
        ({"k": "shapes2d", "shapes": ["triangle"], "show": ["sides", "vertices"]}, [{"k": "geoboard", "size": 5, "shapes": [[[0, 0], [4, 0], [2, 3]]], "show": ["sides"]}, {"k": "shapes2d", "shapes": ["triangle"], "show": ["sides", "vertices"]}]),
    ],
    "wedo": [
        ([{"k": "geoboard", "size": 5, "shapes": [[[0, 0], [4, 0], [4, 2], [0, 2]]], "show": ["sides"]}, {"k": "shapes2d", "shapes": ["rectangle"], "show": ["sides", "vertices"]}], {"k": "dots"}),
        ({"k": "shapes2d", "shapes": ["square"], "show": ["sides", "vertices"]}, {"k": "grid", "cols": 8, "rows": 6}),
        ({"k": "shapes2d", "shapes": ["pentagon", "hexagon"], "show": ["sides", "vertices"]}, [{"k": "geoboard", "size": 5, "shapes": [[[2, 0], [4, 1], [3, 3], [1, 3], [0, 1]], [[1, 0], [3, 0], [4, 2], [3, 4], [1, 4], [0, 2]]], "show": ["sides"]}, {"k": "shapes2d", "shapes": ["pentagon", "hexagon"], "show": ["sides", "vertices"]}]),
        ({"k": "shapes2d", "shapes": ["rectangle", "square"], "show": ["sides", "vertices"]}, {"k": "grid", "cols": 8, "rows": 6}),
    ],
    "youdo": [
        ([{"k": "geoboard", "size": 5, "shapes": [[[0, 0], [4, 0], [2, 3]]], "show": ["sides"]}, {"k": "shapes2d", "shapes": ["triangle"], "show": ["sides", "vertices"]}], {"k": "dots"}),
        ({"k": "shapes2d", "shapes": ["rectangle", "square"], "show": ["sides", "vertices"]}, {"k": "dots"}),
        ({"k": "shapes2d", "shapes": ["triangle"], "show": ["sides", "vertices"]}, {"k": "dots"}),
        ({"k": "shapes2d", "shapes": ["square"], "show": ["sides", "vertices"]}, {"k": "grid", "cols": 8, "rows": 6}),
        ([{"k": "geoboard", "size": 5, "shapes": [[[1, 0], [3, 0], [4, 2], [3, 4], [1, 4], [0, 2]]], "show": ["sides"]}, {"k": "shapes2d", "shapes": ["hexagon"], "show": ["sides", "vertices"]}], {"k": "dots"}),
        ({"k": "shapes2d", "shapes": ["triangle", "pentagon", "circle"], "show": ["sides", "vertices"]}, {"k": "dots"}),
        ([{"k": "geoboard", "size": 5, "shapes": [[[0, 0], [4, 0], [4, 2], [0, 2]]], "show": ["sides"]}, {"k": "shapes2d", "shapes": ["rectangle"], "show": ["sides", "vertices"]}], {"k": "grid", "cols": 8, "rows": 6}),
        ({"k": "shapes2d", "shapes": ["semicircle"], "show": ["sides", "vertices"]}, {"k": "dots"}),
    ],
    "exit": [
        ([{"k": "geoboard", "size": 5, "shapes": [[[0, 0], [4, 0], [4, 2], [0, 2]]], "show": ["sides"]}, {"k": "shapes2d", "shapes": ["rectangle"], "show": ["sides", "vertices"]}], {"k": "grid", "cols": 8, "rows": 6}),
        ({"k": "shapes2d", "shapes": ["hexagon"], "show": ["sides", "vertices"]}, {"k": "dots"}),
    ],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 40 + 30 with your number cards.', choices=[60, 70, 80], answer=70, correct_when='Shows 70 (the number cards): 70', tool={'k': 'bundles', 'tens': 7, 'ones': 0}),
        dict(mode='tap', card='word', prompt='Point to the clock that shows the time.', choices=['2:40', '2:45', '2:50'], answer='2:45', correct_when='Points to or taps 2:45: 2:45', tool={'k': 'clock', 'time': '2:45'}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 63 − 28 with your number cards.', choices=[34, 35, 36], answer=35, correct_when='Shows 35 (the number cards): 35', tool={'k': 'bundles', 'tens': 6, 'ones': 3}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[10, 20, 30], answer=20, correct_when='Shows 20 (the number cards): 20', tool={'k': 'multchart', 'col': 5}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show how many sides on your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3', tool={'k': 'geoboard', 'size': 5, 'shapes': [[[0, 0], [4, 0], [2, 3]]], 'show': ['sides']}),
        dict(mode='say', prompt='Tell me the name of the shape.', frame='It is a ___.', correct_when='Says it (or points while the adult says it): B (the hexagon)', tool={'k': 'geoboard', 'size': 5, 'shapes': [[[1, 0], [3, 0], [4, 2], [3, 4], [1, 4], [0, 2]]], 'show': ['sides']}),
        dict(mode='hold_up', card='fingers', prompt='Show how many vertices on your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'geoboard', 'size': 5, 'shapes': [[[0, 0], [3, 0], [3, 3], [0, 3]]], 'show': ['sides']}),
    ],
    "ido": [
        dict(mode='build', prompt='Use the geoboard to show a square.', correct_when='Builds it: Join the bottom left vertex to the top left vertex: a square with 4 equal sides.', tool={'k': 'geoboard', 'size': 5, 'shapes': [[[0, 0], [3, 0], [3, 3], [0, 3]]], 'show': ['sides']}),
        dict(mode='build', prompt='Use the geoboard to show a rectangle.', correct_when='Builds it: For example go down 2 dots from each end and join: 2 long sides and 2 short sides.', tool={'k': 'geoboard', 'size': 5, 'shapes': [[[0, 0], [4, 0], [4, 2], [0, 2]]], 'show': ['sides']}),
        dict(mode='say', prompt='Tell me the name of the shape.', frame='It is a ___.', correct_when='Says it (or points while the adult says it): triangle', tool={'k': 'geoboard', 'size': 5, 'shapes': [[[0, 0], [4, 0], [2, 3]]], 'show': ['sides']}),
    ],
    "wedo": [
        dict(mode='build', prompt='Use the geoboard to show 2 sides to finish the rectangle.', correct_when='Builds it: A bottom side 4 squares long, then a left side 2 squares long.', tool={'k': 'geoboard', 'size': 5, 'shapes': [[[0, 0], [4, 0], [4, 2], [0, 2]]], 'show': ['sides']}),
        dict(mode='build', prompt='Use the geoboard to show a square.', correct_when='Builds it: A square 3 squares by 3 squares.', tool={'k': 'geoboard', 'size': 5, 'shapes': [[[0, 0], [3, 0], [3, 3], [0, 3]]], 'show': ['sides']}),
        dict(mode='say', prompt='Tell me the name of the shape.', frame='It is a ___.', correct_when='Says it (or points while the adult says it): pentagon (5 sides)', tool={'k': 'geoboard', 'size': 5, 'shapes': [[[2, 0], [4, 1], [3, 3], [1, 3], [0, 1]], [[1, 0], [3, 0], [4, 2], [3, 4], [1, 4], [0, 2]]], 'show': ['sides']}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='false', correct_when='Shows false: False. It makes a rectangle: 2 sides are 4 squares, 2 sides are 2 squares.', tool={'k': 'geoboard', 'size': 5, 'shapes': [[[0, 0], [4, 0], [4, 2], [0, 2]], [[0, 0], [3, 0], [3, 3], [0, 3]]], 'show': ['sides']}),
    ],
    "youdo": [
        dict(mode='build', prompt='Use the geoboard to show a triangle.', correct_when='Builds it: Join the top vertex to the bottom left vertex.', tool={'k': 'geoboard', 'size': 5, 'shapes': [[[0, 0], [4, 0], [2, 3]]], 'show': ['sides']}),
        dict(mode='say', prompt='Tell me the name of the shape.', frame='It is a ___.', correct_when='Says it (or points while the adult says it): rectangle', tool={'k': 'geoboard', 'size': 5, 'shapes': [[[0, 0], [4, 0], [4, 2], [0, 2]], [[0, 0], [3, 0], [3, 3], [0, 3]]], 'show': ['sides']}),
        dict(mode='build', prompt='Use the geoboard to show a triangle.', correct_when='Builds it: Any 3 dots, not in a line, joined with 3 straight sides.', tool={'k': 'geoboard', 'size': 5, 'shapes': [[[0, 0], [4, 0], [2, 3]]], 'show': ['sides']}),
        dict(mode='build', prompt='Use the geoboard to show a square.', correct_when='Builds it: A 2 by 2 square.', tool={'k': 'geoboard', 'size': 5, 'shapes': [[[0, 0], [3, 0], [3, 3], [0, 3]]], 'show': ['sides']}),
        dict(mode='build', prompt='Use the geoboard to show a hexagon.', correct_when='Builds it: Any closed shape with 6 straight sides and 6 vertices.', tool={'k': 'geoboard', 'size': 5, 'shapes': [[[1, 0], [3, 0], [4, 2], [3, 4], [1, 4], [0, 2]]], 'show': ['sides']}),
        dict(mode='point', prompt='Point to all the polygons.', correct_when='Points to A and C', tool={'k': 'geoboard', 'size': 5, 'shapes': [[[0, 0], [4, 0], [2, 3]], [[2, 0], [4, 1], [3, 3], [1, 3], [0, 1]]], 'show': ['sides']}),
        dict(mode='build', prompt='Use the geoboard to show a rectangle that is not a square.', correct_when='Builds it: Any rectangle with 2 long and 2 short sides (e.g. 4 by 2).', tool={'k': 'geoboard', 'size': 5, 'shapes': [[[0, 0], [4, 0], [4, 2], [0, 2]]], 'show': ['sides']}),
        dict(mode='say', prompt='Tell me your answer and how you know.', frame='I know because ___.', correct_when='Says it (or points while the adult says it): straight (it has a curved side)', tool={'k': 'shapes2d', 'shapes': ['semicircle'], 'show': ['sides', 'vertices']}),
    ],
    "exit": [
        dict(mode='build', prompt='Use the geoboard to show a rectangle that is not a square.', correct_when='Builds it: Any rectangle with 2 long and 2 short sides.', tool={'k': 'geoboard', 'size': 5, 'shapes': [[[0, 0], [4, 0], [4, 2], [0, 2]]], 'show': ['sides']}),
        dict(mode='say', prompt='Tell me the name of the shape.', frame='It is a ___.', correct_when='Says it (or points while the adult says it): hexagon', tool={'k': 'geoboard', 'size': 5, 'shapes': [[[1, 0], [3, 0], [4, 2], [3, 4], [1, 4], [0, 2]]], 'show': ['sides']}),
    ],
})
