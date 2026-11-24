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
    Wm(wq("Write the time.", clock(2, 45, r=96), "{B}"), "2:45", "Write the time: the clock shows 2:45.", "Time", "last month"),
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
        dict(prompt="Tiny says: “If I join the 4 crosses, I make a square.” Circle True or False.",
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
        N("In this problem we check Tiny's idea.", "The sides are 4 squares and 2 squares, not all equal, so it is a rectangle.", ["Count the top: 4.", "Count the side: 2.", "Circle False."],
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
