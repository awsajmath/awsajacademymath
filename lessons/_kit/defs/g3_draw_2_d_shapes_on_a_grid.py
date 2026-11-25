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
    calc("QR 5 − QR 1.50 =", "QR 3.50", "Money", "last month"),
    Wm(wq("Round 4,260 to the nearest 100.") + big("{B}"), "4,300", "Round 4,260 to the nearest 100.", "Rounding", "last term"),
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
        dict(q=wq("Plot (3, 5). Label it P.", g()), a="P at (3, 5)", slide="Plot (3, 5): 3 across, then 5 up."),
        dict(q=wq("Write the coordinates of B.", g([(5, 2, "B")], write=False)) + big(PAIR), a="(5, 2)", slide="Write the coordinates of B."),
        dict(q=wq("A triangle has how many vertices?") + choices(["3", "4", "5"]), a="3", slide="How many vertices does a triangle have?"),
    ],
    intro=dict(
        vocab=[("vertex (vertices)", "a corner of a shape"), ("plot", "mark a point with a cross"), ("join", "draw a straight line between 2 vertices")],
        svg=g(lab([(1, 1), (1, 5), (4, 5), (4, 1)]), shapes=[([(1, 1), (1, 5), (4, 5), (4, 1)], BLU)], write=False),
        rule="Plot every vertex. Join them in order with a ruler. Count the vertices to name the shape.",
        stem="It has ___ vertices, so it is a ___.",
    ),
    ido=[
        dict(wide=True, prompt="Plot the 4 points. Join them in order. Name the shape.", svg=plot([(1, 1), (1, 5), (4, 5), (4, 1)]), work=fr("It is a {B}."),
             a="a rectangle (4 vertices)", notes="Across, then up for each point. Join A to B to C to D and back to A with a ruler. 4 vertices, opposite sides equal, square corners: a rectangle."),
        dict(wide=True, prompt="Plot the 3 points. Join them in order. Name the shape.", svg=plot([(2, 1), (6, 1), (4, 5)]), work=fr("It has {B} vertices. It is a {B}."),
             a="3 vertices; a triangle", notes="3 points, 3 straight sides. Count the vertices: 3, so it is a triangle."),
        dict(prompt="A, B and C are 3 vertices of a rectangle. Find D. Plot it.", svg=g(lab([(1, 1), (1, 4), (5, 4)])), work=big("D " + PAIR),
             a="D (5, 1)", notes="Opposite sides of a rectangle are equal. D is under C (x = 5) and level with A (y = 1): (5, 1)."),
    ],
    wedo=[
        dict(wide=True, prompt="Plot the 4 points. Join them in order. Name the shape.", svg=plot([(2, 1), (4, 1), (4, 3), (2, 3)]), work=fr("It is a {B}."), a="a square (4 vertices)"),
        dict(prompt="Count the vertices. Circle the name.", svg=g(shapes=[([(1, 1), (5, 1), (4, 4), (2, 3)], BLU)], write=False),
             work=choices(["triangle", "quadrilateral", "pentagon"]), a="quadrilateral (4 vertices)"),
        dict(prompt="A, B and C are 3 vertices of a square. Find D. Plot it.", svg=g(lab([(2, 1), (5, 1), (5, 4)])), work=big("D " + PAIR), a="D (2, 4)"),
        dict(prompt="Tiny joins (1, 1), (4, 4), (4, 1), (1, 4) in this order. Tiny says: “It is a rectangle.” Circle True or False.",
             svg=g(shapes=[([(1, 1), (4, 4), (4, 1), (1, 4)], BLU)], write=False), work=TF,
             a="False. Join the vertices in order around the shape: (1, 1), (4, 1), (4, 4), (1, 4) makes a square."),
    ],
    youdo=[
        dict(stars=1, wide=True, prompt="Plot the 4 points. Join them in order. Name the shape.", svg=plot([(1, 1), (5, 1), (5, 3), (1, 3)]), work=fr("It is a {B}."), a="a rectangle (4 vertices)"),
        dict(stars=1, wide=True, prompt="Plot the 3 points. Join them in order. Name the shape.", svg=plot([(1, 1), (5, 1), (3, 4)]), work=fr("It is a {B}."), a="a triangle (3 vertices)"),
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
        dict(wide=True, prompt="Plot the 3 points. Join them in order. Name the shape.", svg=plot([(2, 1), (6, 1), (4, 5)]), work=fr("It is a {B}."), a="a triangle (3 vertices)"),
        dict(wide=True, prompt="(3, 1) and (3, 3) are 2 vertices of a square. Write the other 2.", svg=g([(3, 1, "A"), (3, 3, "B")], cell=34),
             work=fr(PAIR + " and " + PAIR), a="(1, 1) and (1, 3), or (5, 1) and (5, 3)"),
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
    exits=["A triangle.", "(1, 1) and (1, 3), or (5, 1) and (5, 3)."],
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

attach(L, {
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
        N("In this problem we test Tiny's idea.", "A turned square is still a square: 4 equal sides and 4 right angles.",
          ["Check the 4 sides are equal.", "Check the corners are square.", "Circle False."], "Frame: “It has 4 equal sides and 4 right angles.”",
          "Turn a paper square on the grid.", "Agreeing with Tiny. Response: “Turn the page. Is it a square now?”",
          tell="“Turning does not change the shape.”", reveals="Shape properties, not position. Skip if overloaded."),
    ],
    "exit": [
        N("In this problem we draw and name.", "3 vertices: a triangle.", ["Plot, join, count."], "Read the question aloud.", "Read aloud; no prompting.",
          "Joining out of order. Note it.", reveals="Plots, joins and names by vertices."),
        N("In this problem we find 2 vertices.", "(1, 1) and (1, 3), or (5, 1) and (5, 3).", ["Use equal sides."], "Read the question aloud.", "Read aloud.",
          "Wrong length side. Note it.", reveals="Uses properties to find vertices."),
    ],
})
