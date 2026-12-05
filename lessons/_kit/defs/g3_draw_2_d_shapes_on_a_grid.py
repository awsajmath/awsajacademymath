"""Grade 3 · Draw 2-D shapes on a grid (support-block lesson).
Sources: WRM Y4 Summer Block 6 (Position and direction) Step 3 teaching slides, worksheet, answers, TA pre-teach and its
Guide D teaching guide (Curriculum Hub). Plot every vertex first (across, then up), then join the vertices in order
with a ruler, then name the shape by counting its vertices. Use the shape's properties to find a missing vertex; a
missing vertex can have more than one answer. First quadrant only. Simplified for Grade 3 (SPED / ELL).
Test formats practised: 4-option multiple choice, True / False with "Explain" (a tilted square; joining out of
order), "find 2 ways", a 2-step item with its own working grid (multistep=True). Year build yb58."""
from defs._yb58 import (N, attach, finish_warm, guide, gd, big, fr, frs, pick, TF, wq, Wm, calc, mc, choices, cg, PAIR, BLU)

GM = lambda pts, plot=False: [{"k": "coordgrid", "xmax": 8, "ymax": 6, "points": [list(p) for p in pts], **({"plot": True} if plot else {})}]
NAMES = pick("triangle", "rectangle", "square")


def g(pts=(), shapes=(), xmax=8, ymax=6, write=False, cell=44):
    return cg(xmax, ymax, cell, pts=pts, shapes=shapes, write=write)


def plot(vs, cell=46):
    """the points to plot, written above an empty grid (the coordinates are not in the prompt)."""
    from defs._yb58 import T, svg, vstack
    txt = "   ".join(f"{'ABCDE'[i]} ({x}, {y})" for i, (x, y) in enumerate(vs))
    row = svg._svg(len(txt) * 17 + 20, 50, T(10, 36, txt, 34, anchor="start"))
    return vstack(row, g(cell=cell), gap=6, write=False)


def lab(vs, letters="ABCDE"):
    return [(x, y, letters[i]) for i, (x, y) in enumerate(vs)]


WARM4 = [
    calc("8 × 4 =", "32", "Multiplication facts", "fluency"),
    Wm(wq("Lunch starts at 11:40. It lasts 30 minutes. When does it end?") + big("{B}"), "12:10", "11:40 plus 30 minutes.",
       "Problems with time", "last week"),
    Wm(wq("You have QR 5. You spend QR 1 and 50 dh. How much is left?") + big("{B}"), "QR 3 and 50 dh", "QR 5 − QR 1 and 50 dh = ___", "Money", "last month"),
    Wm(wq("Round 260 to the nearest 100.") + big("{B}"), "300", "Round 260 to the nearest 100.", "Rounding", "last term"),
]

L = dict(
    id="G3_Draw_2_D_shapes_on_a_grid", warm_h=30, check_h=46,
    tools=["coordgrid", "shapes2d", "grid"],
    grade="Grade 3",
    title="Draw 2-D shapes on a grid",
    ican="I can plot vertices on a grid, join them in order and name the shape.",
    ccss="",
    wrm="WRM Year 4 · Summer Block 6 · Step 3",
    prereq=[
        dict(q=wq("Plot (3, 5). Label it P.", g(xmax=5, ymax=6, cell=48)), a="P at (3, 5)", slide="Plot (3, 5): 3 across, then 5 up."),
        dict(q=wq("Write the coordinates of B.", g([(5, 2, "B")], xmax=6, ymax=5)) + big(PAIR), a="(5, 2)", slide="Write the coordinates of B."),
        dict(q=wq("A triangle has how many vertices?") + choices(["3", "4", "5"]), a="3", slide="How many vertices does a triangle have?"),
    ],
    intro=dict(
        vocab=[("vertex (vertices)", "a corner of a shape"), ("plot", "mark a point with a cross"), ("join", "draw a straight line between 2 vertices")],
        svg=g(lab([(1, 1), (1, 5), (4, 5), (4, 1)]), shapes=[([(1, 1), (1, 5), (4, 5), (4, 1)], BLU)], write=False),
        rule="Plot every vertex. Join them in order with a ruler. Count the vertices to name the shape.",
        stem="It has ___ vertices, so it is a ___.",
    ),
    ido=[
        dict(prompt="Plot A (1, 1), B (1, 5), C (4, 5), D (4, 1). Join them in order. Name the shape.", svg=g(), work=fr("It is a {B}."),
             a="a rectangle (4 vertices)", notes="Across, then up for each point. Join A to B to C to D and back to A with a ruler. 4 vertices, opposite sides equal, square corners: a rectangle."),
        dict(prompt="Plot A (2, 1), B (6, 1), C (4, 5). Join them in order. Name the shape.", svg=g(), work=fr("It is a {B}."),
             a="a triangle (3 vertices)", notes="3 points, 3 straight sides. Count the vertices: 3, so it is a triangle."),
        dict(prompt="A, B and C are 3 vertices of a rectangle. Find D. Plot it.", svg=g(lab([(1, 1), (1, 4), (5, 4)])), work=big("D " + PAIR),
             a="D (5, 1)", notes="Opposite sides of a rectangle are equal. D is under C (x = 5) and level with A (y = 1): (5, 1)."),
    ],
    wedo=[
        dict(prompt="Plot A (2, 1), B (4, 1), C (4, 3), D (2, 3). Join them in order. Name the shape.", svg=g(), work=fr("It is a {B}."), a="a square (4 vertices)"),
        dict(prompt="Count the vertices. Circle the name.", svg=g(shapes=[([(1, 1), (5, 1), (4, 4), (2, 3)], BLU)], write=False),
             work=choices(["triangle", "quadrilateral", "pentagon"]), a="quadrilateral (4 vertices)"),
        dict(prompt="A, B and C are 3 vertices of a square. Find D. Plot it.", svg=g(lab([(2, 1), (5, 1), (5, 4)])), work=big("D " + PAIR), a="D (2, 4)"),
        dict(prompt="Tiny joins (1, 1), (4, 4), (4, 1), (1, 4) in this order. Tiny says: “It is a rectangle.” Circle True or False.",
             svg=g(shapes=[([(1, 1), (4, 4), (4, 1), (1, 4)], BLU)], write=False), work=TF,
             a="False. Join the vertices in order around the shape: (1, 1), (4, 1), (4, 4), (1, 4) makes a square."),
    ],
    youdo=[
        dict(stars=1, prompt="Plot A (1, 1), B (5, 1), C (5, 3), D (1, 3). Join them in order. Name the shape.", svg=g(), work=fr("It is a {B}."), a="a rectangle (4 vertices)"),
        dict(stars=1, prompt="Plot A (1, 1), B (5, 1), C (3, 4). Join them in order. Name the shape.", svg=g(), work=fr("It is a {B}."), a="a triangle (3 vertices)"),
        dict(stars=1, prompt="Count the vertices. Name the shape.", svg=g(shapes=[([(1, 1), (5, 1), (6, 3), (3, 5), (0, 3)], BLU)], write=False),
             work=fr("It has {B} vertices.") + choices(["quadrilateral", "pentagon", "hexagon"]), a="5 vertices; a pentagon"),
        dict(stars=2, prompt="A, B and C are 3 vertices of a rectangle. Find D. Plot it.", svg=g(lab([(2, 2), (2, 5), (6, 5)])), work=big("D " + PAIR), a="D (6, 2)"),
        dict(stars=2, prompt="Write the coordinates of each vertex.", svg=g(lab([(1, 1), (4, 1), (1, 4)]), shapes=[([(1, 1), (4, 1), (1, 4)], BLU)], write=False),
             work=fr("A " + PAIR) + fr("B " + PAIR) + fr("C " + PAIR), a="A (1, 1), B (4, 1), C (1, 4)"),
        dict(stars=2, prompt="(1, 1), (3, 1) and (3, 3) are vertices of a square. Which point is the 4th vertex? Circle it.", svg=g(lab([(1, 1), (3, 1), (3, 3)]), write=False),
             work=mc(["(1, 3)", "(3, 5)", "(2, 3)", "(0, 3)"]), a="a) (1, 3)"),
        dict(stars=3, prompt="(3, 1) and (3, 3) are 2 vertices of a square. Find the other 2 vertices. Find 2 ways.", svg=g([(3, 1, "A"), (3, 3, "B")]),
             work=fr("Way 1: " + PAIR + " " + PAIR) + fr("Way 2: " + PAIR + " " + PAIR), a="(1, 1) and (1, 3), or (5, 1) and (5, 3)", multistep=True),
        dict(stars=3, prompt="Tiny says: “This is not a square. The sides do not go along the grid lines.” Circle True or False. Explain.",
             svg=g(shapes=[([(1, 2), (3, 4), (5, 2), (3, 0)], BLU)], write=False), work=TF + fr("It has 4 equal {B} and 4 right angles."),
             a="False. It is a square turned: 4 equal sides and 4 right angles."),
    ],
    exit=[
        dict(prompt="Plot A (1, 1), B (3, 4), C (6, 1). Join them in order. Name the shape.", svg=g(), work=fr("It is a {B}."), a="a triangle (3 vertices)"),
        dict(prompt="(2, 3) and (4, 3) are 2 vertices of a square. Write the other 2.", svg=g([(2, 3, "A"), (4, 3, "B")]),
             work=fr(PAIR) + fr(PAIR), a="(2, 5) and (4, 5), or (2, 1) and (4, 1)"),
    ],
)
L["student_intro"] = "In this lesson we will plot vertices on a grid, join them and name the shape."
finish_warm(L, WARM4, "Give a multiplication chart for box 1, a clock for box 2, plastic coins for box 3 and a number line for box 4.")

L["guide_src"] = "Guide D · WRM Y4 · Summer · Block 6 · Step 3 · Draw 2-D shapes on a grid"
L["guide_url"] = "https://drive.google.com/file/d/17mjxLKeiHa3_bd2k0tsjJpAkTStICNe-/view"
L["guide"] = guide(
    one="A 2-D shape is drawn by plotting each vertex, then joining the vertices in order with a ruler: “It has ___ vertices, so it is a ___.”",
    dnm="plot ALL the vertices first, then join them in order around the shape. Use a ruler. A missing vertex can have more than one answer.",
    model="A coordinate grid and a ruler: crosses at each vertex, then straight lines around the outside; count squares to keep sides equal.",
    avoid="Freehand lines; joining across the shape; negative coordinates (first quadrant only); one “right” answer for a missing vertex.",
    strands=["multiplication facts (fluency)", "problems with time (last week)", "money (last month)", "rounding (last term)"],
    checks=["Plots (3, 5).", "Reads B at (5, 2).", "A triangle has 3 vertices."],
    gate="if plotting a point is shaky, stay here: across first, then up, cross on the grid point.",
    vocab=[("vertex (vertices)", "a corner of a shape"), ("plot", "mark a point with a cross"), ("join", "draw a straight line between 2 vertices")],
    words=["“Plot every vertex first, then join them in order.”", "“Use a ruler. Keep the lines straight.”", "“How many vertices? So which shape is it?”",
           "“Which property helps you find the missing vertex?”"],
    routine="Plot each vertex (across, then up), join in order with a ruler, count the vertices, name the shape, check with a property.",
    route=["Recap: plot one point.", "Plot 4 vertices, join in order: a rectangle.", "3 vertices: a triangle.", "Missing vertex of a rectangle: use equal sides.",
           "Name shapes by counting vertices.", "Then: 2 ways for a missing vertex; a turned square."],
    ido_watch=["<b>Joins in the wrong order (crossed lines):</b> “Join them in order, around the outside.”", "<b>Plots up first:</b> “Across first, then up.”"],
    talk="Partner A reads each pair aloud; partner B plots it. Swap for joining and naming.",
    wedo_watch=["<b>Agrees with Tiny:</b> “Are the lines crossing? Join around the outside.”", "<b>D at (5, 4) for the square:</b> “Is that a new corner?”"],
    stuck="Mark all the vertices with crosses first; give a ruler and join 2 at a time. Tell them the shape name first.",
    indep="Rulers on every table. Check every student's first ★ problem within 2 minutes. Read each problem aloud.",
    skip="Protect: plot, join in order, name. Leave the 2-ways and turned-square items until it is secure.",
    exits=["A triangle.", "(2, 5) and (4, 5), or (2, 1) and (4, 1)."],
    show="Show (3, 3) (7, 3) (3, 5) (7, 5). “Plot and join in order. What shape? How do you know?”",
    stems="“I plot each vertex, then join them in order.” “It has ___ vertices, so it is a ___.” “There is more than one answer.”",
    support="Grid paper, rulers, colored pencils, the coordinate grid tool.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: vertex, plot, join.",
                      point="The vertices fix the shape: once every corner is plotted, joining them in order with straight lines gives the only shape they make.",
                      ell="Point to each corner: “vertex”. Make a cross: “plot”. Draw a line with a ruler: “join”. Students echo.",
                      student="“It has 4 vertices, so it is a quadrilateral.” Rehearse: choral, partner, on your own.",
                      tier2="Plot with stickers first, then join with a ruler.",
                      watch="Students who say “vertexes”. Response: “One vertex, two vertices.”")

_NOTES = {
    "prereq": [
        N("In this problem we plot a point.", "Across 3, then up 5: a cross on the grid point.", ["Go across: 3.", "Go up: 5.", "Draw a cross. Label P."],
          "Frame: “Across 3, up 5.”", "Slide a finger along, then up.", "Plotting (5, 3). Response: “Across first.”", tools=GM([(3, 5, "P")], plot=True)),
        N("In this problem we read a point.", "B is 5 across and 2 up: (5, 2).", ["Go across: 5.", "Go up: 2."], "Frame: “B is at (5, 2).”",
          "Trace with a finger.", "Writing (2, 5). Response: “Across first.”", tools=GM([(5, 2, "B")])),
        N("In this problem we count vertices.", "A triangle has 3 corners: 3 vertices.", ["Count the corners: 3."], "Frame: “A triangle has 3 vertices.”",
          "Touch each corner of a paper triangle.", "Circling 4. Response: “Count the corners.”", tools=[{"k": "shapes2d", "shape": "triangle", "show": ["vertices"]}]),
    ],
    "ido": [
        N("In this problem we plot and join 4 vertices.", "4 vertices joined in order with square corners and opposite sides equal: a rectangle.",
          ["Plot each point.", "Join in order with a ruler.", "Name it."], "Frame: “It has 4 vertices. It is a rectangle.”",
          "Plot with stickers.", "Joining across the shape. Response: “Join in order, around the outside.”",
          say="“Plot every vertex first, then join them in order.”", tools=GM([(1, 1, "A"), (1, 5, "B"), (4, 5, "C"), (4, 1, "D")], plot=True)),
        N("In this problem we plot 3 vertices.", "3 vertices make a triangle.", ["Plot 3 points.", "Join them.", "Count: 3 vertices."],
          "Frame: “It has 3 vertices, so it is a triangle.”", "Plot with stickers.", "Plotting (4, 5) as (5, 4). Response: “Across first.”",
          tools=GM([(2, 1, "A"), (6, 1, "B"), (4, 5, "C")], plot=True)),
        N("In this problem we find a missing vertex.", "Opposite sides of a rectangle are equal and corners are square, so D is below C and level with A: (5, 1).",
          ["Look across from A.", "Look down from C.", "D is where they meet: (5, 1)."], "Frame: “D is level with A and under C.”",
          "Use a ruler along the grid lines from A and C.", "Writing (1, 5). Response: “Where is the 4th corner?”",
          student="“A rectangle has opposite sides equal.”", tools=GM([(1, 1, "A"), (1, 4, "B"), (5, 4, "C")])),
    ],
    "wedo": [
        N("In this problem we draw a square.", "4 vertices, 4 equal sides of 2 squares: a square.", ["Plot.", "Join in order.", "Check: sides equal."],
          "Frame: “It is a square because ___.”", "Count squares along each side.", "Calling it a rectangle only. Response: “Are all sides equal?”",
          tools=GM([(2, 1, "A"), (4, 1, "B"), (4, 3, "C"), (2, 3, "D")], plot=True)),
        N("In this problem we name by vertices.", "4 vertices: a quadrilateral.", ["Count the vertices: 4.", "Circle quadrilateral."],
          "Frame: “It has 4 vertices, so it is a quadrilateral.”", "Put a counter on each corner.", "Circling pentagon. Response: “Count again.”"),
        N("In this problem we find the 4th vertex of a square.", "Each side is 3 squares; D is above A and level with C: (2, 4).",
          ["Side AB is 3 squares.", "Go up 3 from A.", "D (2, 4)."], "Frame: “D is above A.”", "Count squares up from A.",
          "Writing (4, 2). Response: “Across first.”", tools=GM([(2, 1, "A"), (5, 1, "B"), (5, 4, "C")])),
        N("In this problem we check Tiny's joining.", "Joining out of order crosses the lines. In order around the outside, the points make a square.",
          ["Look: the lines cross.", "Join around the outside.", "Circle False."], "Frame: “Join them in order, around the outside.”",
          "Re-join with a finger around the outside.", "Circling True. Response: “Is a rectangle made of crossing lines?”"),
    ],
    "youdo": [
        N("In this problem we draw a rectangle.", "4 vertices, opposite sides equal: a rectangle.", ["Plot.", "Join in order.", "Name it."],
          "Frame: “It is a rectangle.”", "Stickers, then a ruler.", "Plotting up first. Response: “Across first.”",
          tell="“Plot all 4 first. Then join.”", tools=GM([(1, 1, "A"), (5, 1, "B"), (5, 3, "C"), (1, 3, "D")], plot=True)),
        N("In this problem we draw a triangle.", "3 vertices: a triangle.", ["Plot.", "Join.", "Name it."], "Frame: “It is a triangle.”",
          "Stickers, then a ruler.", "Plotting (4, 3) for (3, 4). Response: “Across first.”", tell="“Use a ruler.”",
          tools=GM([(1, 1, "A"), (5, 1, "B"), (3, 4, "C")], plot=True)),
        N("In this problem we count vertices.", "5 vertices: a pentagon.", ["Count the corners.", "Circle pentagon."], "Frame: “It has 5 vertices, so it is a pentagon.”",
          "Counter on each corner.", "Writing 4. Response: “Count again, start at the bottom.”", tell="“Touch each corner once.”"),
        N("In this problem we find the 4th vertex.", "D is level with A and under C: (6, 2).", ["Across from A.", "Down from C.", "D (6, 2)."],
          "Frame: “D is level with A and under C.”", "Ruler along the grid lines.", "Writing (2, 6). Response: “Across first.”",
          tell="“Opposite sides are equal.”", tools=GM([(2, 2, "A"), (2, 5, "B"), (6, 5, "C")])),
        N("In this problem we read the vertices.", "A (1, 1), B (4, 1), C (1, 4).", ["Across, then up for each."], "Frame: “A is at (___, ___).”",
          "Trace each with a finger.", "Swapping the numbers. Response: “Across first.”", tell="“Across first, then up.”",
          tools=GM([(1, 1, "A"), (4, 1, "B"), (1, 4, "C")])),
        N("In this problem we choose the 4th vertex.", "Sides of 2 squares: the 4th corner is above (1, 1): (1, 3).", ["Side is 2 squares.", "Go up 2 from (1, 1).", "Circle a)."],
          "Frame: “The 4th vertex is (1, 3).”", "Plot each choice and check.", "Circling c). Response: “Are the sides equal?”",
          tell="“Plot it to check.”", tools=GM([(1, 1, "A"), (3, 1, "B"), (3, 3, "C")])),
        N("In this problem there are 2 answers.", "AB is 2 squares long. The square can go left: (1, 1), (1, 3); or right: (5, 1), (5, 3).",
          ["Side AB is 2 squares.", "Go 2 left: way 1.", "Go 2 right: way 2."], "Frame: “There is more than one answer.”",
          "Cut a 2 by 2 paper square; slide it left and right.", "Only one way. Response: “Could it go on the other side?”",
          tell="“Look left and right.”", reveals="Finds more than one answer. Skip if overloaded.", tools=GM([(3, 1, "A"), (3, 3, "B")])),
        N("In this problem we check Tiny's idea.", "A turned square is still a square: 4 equal sides and 4 right angles.",
          ["Check the 4 sides are equal.", "Check the corners are square.", "Circle False."], "Frame: “It has 4 equal sides and 4 right angles.”",
          "Turn a paper square on the grid.", "Agreeing with Tiny. Response: “Turn the page. Is it a square now?”",
          tell="“Turning does not change the shape.”", reveals="Shape properties, not position. Skip if overloaded."),
    ],
    "exit": [
        N("In this problem we draw and name.", "3 vertices: a triangle.", ["Plot, join, count."], "Read the question aloud.", "Read aloud; no prompting.",
          "Joining out of order. Note it.", reveals="Plots, joins and names by vertices."),
        N("In this problem we find 2 vertices.", "AB is 2 squares long: (2, 5) and (4, 5), or (2, 1) and (4, 1).", ["Use equal sides."], "Read the question aloud.", "Read aloud.",
          "Wrong length side. Note it.", reveals="Uses properties to find vertices."),
    ],
}

# Tools for the problems that had none, and the Visual / concrete support card for every problem (27 Nov).
_NOTES["wedo"][1]["tools"] = GM([(1, 1), (5, 1), (4, 4), (2, 3)]) + [{"k": "shapes2d", "shape": "quadrilateral", "show": ["vertices"]}]
_NOTES["wedo"][3]["tools"] = GM([(1, 1, "1"), (4, 4, "2"), (4, 1, "3"), (1, 4, "4")]) + [{"k": "shapes2d", "shape": "square", "show": ["sides", "vertices"]}]
_NOTES["youdo"][2]["tools"] = GM([(1, 1), (5, 1), (6, 3), (3, 5), (0, 3)]) + [{"k": "shapes2d", "shape": "pentagon", "show": ["vertices"]}]
_NOTES["youdo"][7]["tools"] = GM([(1, 2), (3, 4), (5, 2), (3, 0)]) + [{"k": "shapes2d", "shape": "square", "rotate": 45, "show": ["sides", "angles"]}]
_NOTES["exit"][0]["tools"] = GM([(1, 1, "A"), (3, 4, "B"), (6, 1, "C")], plot=True)
_NOTES["exit"][1]["tools"] = GM([(2, 3, "A"), (4, 3, "B")])
S = lambda concrete, visual, say, ideas, tools: dict(concrete=concrete, visual=visual, say=say, ideas=ideas, tools=tools)
PLOT = lambda pts, name: S(["Use a floor grid or a geoboard.", "Walk across first, then up, to each point. Put a sticker on it.", "Join the stickers in order with string."],
                           ["Draw a cross at each point.", "Join them with a ruler.", f"Count the vertices: it is a {name}."],
                           "“Across first, then up. Plot every vertex, then join them in order.”", "Plot 1 point at a time; check each with a partner.", GM(pts, plot=True))
_SUP = {
    "prereq": [
        S(["Walk on a floor grid: 3 steps across, then 5 steps up.", "Stand on the point."], ["Put a finger on 0.", "Slide 3 across, then 5 up.", "Draw a cross."],
          "“Across first, then up.”", "Say “along the corridor, up the stairs”.", GM([(3, 5, "P")], plot=True)),
        S(["Put a counter on B.", "Count the steps across to it: 5. Count the steps up: 2."], ["Trace from 0 along the bottom to under B.", "Trace up to B."],
          "“Across first, then up: (5, 2).”", "Write the across number first, in the first box.", GM([(5, 2, "B")])),
        S(["Hold a paper triangle.", "Put a counter on each corner: 3."], ["Draw a triangle.", "Circle each corner and count."], "“A vertex is a corner. A triangle has 3.”", "Tri means 3.",
          [{"k": "shapes2d", "shape": "triangle", "show": ["vertices"]}]),
    ],
    "ido": [
        PLOT([(1, 1, "A"), (1, 5, "B"), (4, 5, "C"), (4, 1, "D")], "rectangle"),
        PLOT([(2, 1, "A"), (6, 1, "B"), (4, 5, "C")], "triangle"),
        S(["On a geoboard, put bands on A, B and C.", "Move a ruler across from A and down from C.", "Put the 4th peg where they meet."], ["Draw a line across from A.", "Draw a line down from C.", "D is where they cross."],
          "“Opposite sides of a rectangle are equal.”", "Use a paper rectangle: put 3 corners on A, B and C.", GM([(1, 1, "A"), (1, 4, "B"), (5, 4, "C")])),
    ],
    "wedo": [
        PLOT([(2, 1, "A"), (4, 1, "B"), (4, 3, "C"), (2, 3, "D")], "square"),
        S(["Put a counter on each corner of the shape.", "Count the counters: 4."], ["Circle each vertex.", "Write 1, 2, 3, 4 next to them."], "“4 vertices: a quadrilateral.”", "Quad means 4.",
          GM([(1, 1), (5, 1), (4, 4), (2, 3)])),
        S(["Use a paper square with sides of 3 squares.", "Put 3 corners on A, B and C.", "The 4th corner is D."], ["Count the squares from A to B: 3.", "Count 3 up from A.", "D is at (2, 4)."],
          "“All 4 sides of a square are equal.”", "Count the side AB first.", GM([(2, 1, "A"), (5, 1, "B"), (5, 4, "C")])),
        S(["Put 4 pegs on a geoboard.", "Join them with a band in Tiny's order: it crosses.", "Join them around the outside: a square."], ["Draw Tiny's shape.", "Draw the shape again going around the outside."],
          "“Join the vertices in order around the outside.”", "Walk around the 4 points on a floor grid.", GM([(1, 1), (4, 1), (4, 4), (1, 4)])),
    ],
    "youdo": [
        PLOT([(1, 1, "A"), (5, 1, "B"), (5, 3, "C"), (1, 3, "D")], "rectangle"),
        PLOT([(1, 1, "A"), (5, 1, "B"), (3, 4, "C")], "triangle"),
        S(["Put a counter on each corner.", "Count: 5."], ["Circle each vertex.", "Number them 1 to 5."], "“5 vertices: a pentagon.”", "Penta means 5.", GM([(1, 1), (5, 1), (6, 3), (3, 5), (0, 3)])),
        S(["Put a paper rectangle on A, B and C.", "The 4th corner is D."], ["Draw a line across from A.", "Draw a line down from C.", "D is where they cross."],
          "“D is level with A and under C.”", "Use a ruler along the grid lines.", GM([(2, 2, "A"), (2, 5, "B"), (6, 5, "C")])),
        S(["Put a finger on 0.", "Slide across to under A, count; then up, count.", "Do the same for B and C."], ["Draw an arrow across, then up, for each vertex."],
          "“Across first, then up.”", "Do A with a partner first.", GM([(1, 1, "A"), (4, 1, "B"), (1, 4, "C")])),
        S(["Put a paper square with sides of 2 squares on the 3 points.", "Read the 4th corner."], ["Plot each choice.", "Which one makes 4 equal sides?"], "“All sides of a square are equal.”", "Count the side from (1, 1) to (3, 1): 2.",
          GM([(1, 1, "A"), (3, 1, "B"), (3, 3, "C")])),
        S(["Cut a paper square, 2 squares by 2 squares.", "Put one side on A and B.", "Flip it to the left, then to the right."], ["Draw the square on the left.", "Draw it again on the right."],
          "“There is more than one answer.”", "Ask: “Could it go on the other side?”", GM([(3, 1, "A"), (3, 3, "B")])),
        S(["Turn a paper square so a corner points down.", "Is it still a square? Check the sides and the corners."], ["Measure each side with a strip of paper.", "Check each corner with a square corner of paper."],
          "“Turning a shape does not change it.”", "Turn the page so the sides go along the lines.", GM([(1, 2), (3, 4), (5, 2), (3, 0)])),
    ],
    "exit": [
        S(["Use stickers on a grid.", "Join them with a ruler."], ["Draw a cross at each point.", "Count the vertices."], "“Plot, join, count.”", "Exit ticket: support only after the student tries alone.",
          GM([(1, 1, "A"), (3, 4, "B"), (6, 1, "C")], plot=True)),
        S(["Put a paper square with sides of 2 squares on A and B.", "Flip it up or down."], ["Count the side AB: 2.", "Go 2 up (or 2 down) from A and B."], "“All sides of a square are equal.”",
          "Exit ticket: support only after the student tries alone.", GM([(2, 3, "A"), (4, 3, "B")])),
    ],
}
for _sec, _ss in _SUP.items():
    assert len(_ss) == len(_NOTES[_sec]), _sec
    for _n, _s in zip(_NOTES[_sec], _ss):
        _n["support"] = _s
attach(L, _NOTES)

# Warm-up teacher wording, tools and support for each of the 4 boxes (27 Nov).
L["warm4_guides"] = [
    gd(intro="In this box we multiply by 4.", steps=["Read 8 × 4.", "Double 8: 16. Double 16: 32.", "Write 32."],
       point="× 4 is double, then double again.", ell="Frame: “8 × 4 = ___.”", tier2="Give a multiplication chart, 4s column.",
       watch="Writing 12 (8 + 4). Response: “8 groups of 4.”", tools=[{"k": "multchart", "hit": [8, 4]}, {"k": "array", "rows": 8, "cols": 4, "showTotal": True}],
       support=S(["Make 8 rows of 4 counters.", "Count in 4s: 32."], ["Draw 8 rows of 4 dots.", "Count in 4s."], "“8 × 4 is 8 groups of 4.”", "Double 8, then double again.",
                 [{"k": "array", "rows": 8, "cols": 4, "showTotal": True}])),
    gd(intro="In this box we find an end time.", steps=["Start at 11:40.", "20 minutes to 12:00.", "10 more minutes: 12:10."],
       point="Jump to the next o'clock first: 11:40 + 20 minutes = 12:00, then 10 more.", ell="Frame: “Lunch ends at ___.”", tier2="Give a geared clock.",
       watch="Writing 11:70. Response: “60 minutes make 1 hour.”", tools=[{"k": "clock", "time": "11:40", "to": "12:10"}],
       support=S(["Set a geared clock to 11:40.", "Turn the minute hand 30 minutes: 12:10."], ["Draw a time line: 11:40, 12:00, 12:10.", "Write +20 and +10."],
                 "“Jump to 12:00 first.”", "Count in 5s on the clock.", [{"k": "clock", "time": "11:40", "to": "12:10"}])),
    gd(intro="In this box we find the change.", steps=["Start with QR 5.", "Take away QR 1: QR 4.", "Take away 50 dh: QR 3 and 50 dh."],
       point="QR 1 is 100 dh, so we can break a riyal into dirhams.", ell="Frame: “QR 5 − QR 1 and 50 dh = ___.”", tier2="Give play notes and coins.",
       watch="Writing QR 4 and 50 dh. Response: “Take away the QR 1 too.”", tools=[{"k": "money", "notes": [1, 1, 1, 1, 1], "grade": "Grade 3"}],
       support=S(["Take 5 QR 1 notes.", "Give back QR 1.", "Swap 1 note for 2 coins of 50 dh. Give back 50 dh."], ["Draw 5 notes.", "Cross out 1 note and half of another."],
                 "“QR 1 is 100 dh.”", "Count up from QR 1 and 50 dh to QR 5.", [{"k": "money", "notes": [1, 1, 1, 1, 1], "grade": "Grade 3"}])),
    gd(intro="In this box we round to the nearest 100.", steps=["260 is between 200 and 300.", "Look at the tens digit: 6.", "6 is 5 or more: round up.", "Write 300."],
       point="260 is closer to 300 than to 200.", ell="Frame: “260 rounds to ___.”", tier2="Give a number line 200 to 300.",
       watch="Writing 200. Response: “Which hundred is 260 closer to?”", tools=[{"k": "numberline", "from": 200, "to": 300, "step": 10, "marks": [260]}],
       support=S(["Put a counter on 260 on a 200 to 300 number line.", "Count the steps to 200 and to 300."], ["Draw the number line.", "Mark 250 in the middle.", "260 is past the middle."],
                 "“Past the middle, round up.”", "Round 26 to the nearest 10 first.", [{"k": "numberline", "from": 200, "to": 300, "step": 10, "marks": [250, 260]}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 3 CCSS: Plotting vertices with coordinates (2, 3) is Grade 5 (5.G.A.1)."

# Picture fixes G3 (pattern 7): these pictures are read or counted on paper, so they print large (defs/_pic_size.py).
from defs._pic_size import enlarge as _enlarge  # noqa: E402
_enlarge(L, [('exit', 1), ('ido', 0), ('ido', 1), ('ido', 2), ('prereq', 0), ('youdo', 0), ('youdo', 1), ('youdo', 2), ('youdo', 4), ('youdo', 6), ('youdo', 7)], 46, 150)
