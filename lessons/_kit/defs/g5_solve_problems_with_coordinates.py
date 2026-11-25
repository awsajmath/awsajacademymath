"""Grade 5 · Solve problems with coordinates.
Sources: WRM Y6 Summer Block 2 (Position and direction) Step 3 teaching slides and its Guide D teaching guide
(Curriculum Hub). Find a missing coordinate from the ones we know and the properties of the line or shape: on a
horizontal line the y-coordinate stays the same; on a vertical line the x-coordinate stays the same. Where 2 lines
cross, take x from the vertical line and y from the horizontal line. A missing corner of a rectangle copies x from one
corner and y from another. Side lengths: count the difference along a line. Reason, do not only count. Test formats:
circle all that apply, True / False, "Explain why", a multi-step problem with its own working grid. Pictures are our
own (a grid from −5 to 5). Year build yb60."""
from defs._yb60 import (N, attach, finish_warm, guide, gd, big, fr, frs, choices, TF, wq, Wm, calc, mc, qgrid, BLU, RED, GRN)

XY = fr("({B}, {B})")
G = lambda **k: qgrid(5, cell=48, fs=30, **k)
GT = {"k": "grid", "cols": 10, "rows": 10}

WARM4 = [
    calc("7 × 13 =", "91", "Multiply", "fluency"),
    Wm(wq("The point (−2, 5) is in which quadrant?", None, "{B}"), "2nd", "(−2, 5) is in the ___ quadrant", "Coordinates", "last week"),
    Wm(wq("An isosceles triangle has base angles of 70°. Find the top angle.", None, "{B}°"), "40", "180 − 70 − 70 = ___", "Angles", "last month"),
    calc("6.4 − 2.8 =", "3.6", "Decimals", "last term"),
]

L = dict(
    id="G5_Solve_problems_with_coordinates", warm_h=30, check_h=46,
    tools=["grid", "numberline", "coordgrid"],
    grade="Grade 5",
    title="Solve problems with coordinates",
    ican="I can find missing coordinates. I use lines and shapes.",
    ccss="5.G.A.2",
    wrm="WRM Year 6 · Summer Block 2 · Step 3",
    prereq=[
        dict(q=wq("Write the coordinates of P.", G(pts={"P": (-3, 2)}), "({B}, {B})"), a="(−3, 2)", slide="P = (___, ___)"),
        dict(q=big("Opposite sides of a rectangle are {B}."), a="equal", slide="Opposite sides of a rectangle are ___"),
        dict(q='<p class="big">4 − (−1) =</p>', a="5", slide="From −1 to 4 is ___ steps", calc=True),
    ],
    intro=dict(
        vocab=[("horizontal line", "a line going across: y stays the same"), ("vertical line", "a line going up and down: x stays the same"), ("vertex", "a corner of a shape (more than 1: vertices)")],
        svg=G(lines=[((-5, 3), (5, 3), BLU), ((-4, -5), (-4, 5), RED)], pts={"A": (-4, 3)}),
        rule="On a horizontal line, y stays the same. On a vertical line, x stays the same. Use what you know first.",
        stem="On a ___ line the ___-coordinate stays the same, so the point is (___, ___).",
    ),
    ido=[
        dict(prompt="A and B are on a horizontal line. C is on the line too. Its x-coordinate is 1. Find C.",
             svg=G(lines=[((-5, 3), (5, 3), BLU)], pts={"A": (-4, 3), "B": (4, 3)}), work=XY, a="(1, 3)",
             notes="The line is horizontal, so every point on it has y = 3. C has x = 1, so C = (1, 3)."),
        dict(prompt="The 2 lines cross at D. Find D.", svg=G(lines=[((-5, -2), (5, -2), BLU), ((3, -5), (3, 5), RED)]), work=XY, a="(3, −2)",
             notes="The vertical line has x = 3 everywhere. The horizontal line has y = −2 everywhere. Where they cross: (3, −2)."),
        dict(prompt="ABCD is a rectangle. Find D.", svg=G(lines=[((-3, 4), (4, 4), BLU), ((4, 4), (4, -2), BLU)], pts={"A": (-3, 4), "B": (4, 4), "C": (4, -2)}),
             work=XY, a="(−3, −2)", notes="D is below A, so D has A's x: −3. D is level with C, so D has C's y: −2. D = (−3, −2)."),
    ],
    wedo=[
        dict(prompt="E and F are on a vertical line. G is on the line too. Its y-coordinate is 1. Find G.",
             svg=G(lines=[((2, -5), (2, 5), RED)], pts={"E": (2, 4), "F": (2, -3)}), work=XY, a="(2, 1)"),
        dict(prompt="ABCD is a rectangle. B is (4, 3). D is (−2, −4). Find A and C.", svg=G(pts={"B": (4, 3), "D": (-2, -4)}),
             work=frs("A = ({B}, {B})", "C = ({B}, {B})"), a="A (−2, 3); C (4, −4)",
             notes="A is level with B (y = 3) and above D (x = −2). C is below B (x = 4) and level with D (y = −4)."),
        dict(prompt="Tiny says: “On a horizontal line, the x-coordinate stays the same.” Circle True or False.", work=TF,
             a="False. On a horizontal line the y-coordinate stays the same."),
        dict(prompt="A (−1, 1) and B (3, 1) are 2 vertices of a square. Find the length of 1 side.", svg=G(pts={"A": (-1, 1), "B": (3, 1)}),
             work=fr("{B} units"), multistep=False, a="4 (3 − (−1) = 4)"),
    ],
    youdo=[
        dict(stars=1, prompt="A point is on the line. Its x-coordinate is 3. Find the point.", svg=G(lines=[((-5, -2), (5, -2), BLU)], pts={"P": (-3, -2)}),
             work=XY, a="(3, −2)"),
        dict(stars=1, prompt="The 2 lines cross at M. Find M.", svg=G(lines=[((-5, -1), (5, -1), BLU), ((2, -5), (2, 5), RED)]), work=XY, a="(2, −1)"),
        dict(stars=1, prompt="ABCD is a rectangle. Find D.", svg=G(lines=[((-4, 2), (1, 2), BLU), ((1, 2), (1, -3), BLU)], pts={"A": (-4, 2), "B": (1, 2), "C": (1, -3)}),
             work=XY, a="(−4, −3)"),
        dict(stars=2, prompt="ABCD is a rectangle. A is (−6, 5). B is (8, 5). C is (8, −2). Find D.", work=XY, a="(−6, −2)"),
        dict(stars=2, prompt="A line goes through (−3, 4) and (5, 4). Circle all the points on the line.", work=choices(["(0, 4)", "(4, 0)", "(−2, 4)", "(4, −3)"]),
             a="(0, 4) and (−2, 4)"),
        dict(stars=2, prompt="A (−2, −1) and B (3, −1) are 2 vertices of a square. Find the length of 1 side.", svg=G(pts={"A": (-2, -1), "B": (3, -1)}),
             work=fr("{B} units"), multistep=False, a="5"),
        dict(stars=3, prompt="A (−2, −1) and B (3, −1) are the bottom vertices of a square. Find the other 2 vertices.", work=True, multistep=True,
             a="Side = 3 − (−2) = 5. Go up 5: (3, 4) and (−2, 4)."),
        dict(stars=3, prompt="ABCD is a rectangle. A is (−5, 3), B is (2, 3), C is (2, −1). Mo says: “D is (−1, −5).” Explain why Mo is wrong.",
             work=frs("D has the x-coordinate of {B}.", "D = ({B}, {B})"), a="A; (−5, −1)"),
    ],
    exit=[
        dict(wide=True, prompt="The 2 lines cross at K. Find K.", svg=G(lines=[((-5, 2), (5, 2), BLU), ((-3, -5), (-3, 5), RED)]), work=XY, a="(−3, 2)"),
        dict(wide=True, prompt="ABCD is a rectangle. A is (−4, 6), B is (5, 6), C is (5, −3). Find D.", work=XY, a="(−4, −3)"),
    ],
)
L["student_intro"] = "In this lesson we will find missing coordinates. We use lines and the sides of shapes."
finish_warm(L, WARM4, "Give a multiplication chart for box 1, a 4-quadrant grid for box 2, a bar of 180 for box 3 and a place value chart for box 4.")

L["guide_src"] = "Guide D · WRM Y6 · Summer · Block 2 · Step 3 · Solve problems with coordinates"
L["guide_url"] = "https://drive.google.com/file/d/19d3fkEtKfjUYE8rcsB5iybHyU446hOVA/view"
L["guide"] = guide(
    one="Find a missing coordinate from the coordinates we know and the line or shape: “On a horizontal line the y-coordinate stays the same; on a vertical line the x-coordinate stays the same.”",
    dnm="Decide which coordinate is fixed before writing. Rectangle corner: copy x from the corner above or below, y from the corner beside it.",
    model="A 4-quadrant grid with lines and shapes, used to reason about vertices and side lengths, not only to count.",
    avoid="Translations and reflections (later steps). Swapping which coordinate is fixed. Guessing without using the shape.",
    strands=["multiply (fluency)", "coordinates (last week)", "angles (last month)", "decimals (last term)"],
    checks=["P = (−3, 2).", "Opposite sides of a rectangle are equal.", "From −1 to 4 is 5 steps."],
    gate="if students cannot read and plot points with signs in all 4 quadrants, go back to that first.",
    vocab=[("horizontal line", "a line going across: y stays the same"), ("vertical line", "a line going up and down: x stays the same"), ("vertex", "a corner of a shape (more than 1: vertices)")],
    words=["“What do you already know?”", "“Is the line horizontal or vertical? Which coordinate stays the same?”", "“Which corner is D above or below? Which is it level with?”",
           "“How far from −1 to 3?”"],
    routine="Name the line or shape, say which coordinate is fixed, copy it, find the other one from what you know, write (x, y), check on the grid.",
    route=["Recap plotting in 4 quadrants.", "A horizontal line: y fixed. A vertical line: x fixed.", "Two lines cross: x from the vertical, y from the horizontal.",
           "Missing rectangle vertex: x from one corner, y from another.", "Side lengths and squares: count the difference across 0.", "Apply without a grid."],
    ido_watch=["<b>Writes (3, 1) for C:</b> “The line is horizontal: which number stays the same?”",
               "<b>Writes D = (4, −2):</b> “D is below A. Whose x does D share?”"],
    talk="Partner A says which coordinate is fixed and why; partner B finds the other and says the point.",
    wedo_watch=["<b>Agrees with Tiny:</b> “Walk along a horizontal line. What changes? What stays?”",
                "<b>Says the side is 2 (3 − 1):</b> “From −1 to 0 is 1, then 0 to 3 is 3.”"],
    stuck="Run a ruler along the line and read each point it passes; use the grid tool; give a card: “across line = same y”.",
    indep="Check every student's first ★ problem within 2 minutes. Read each question aloud. Remind: what stays the same?",
    skip="Protect: lines crossing and the missing rectangle vertex. Leave the square vertices and the explaining ★★★ until the fixed-coordinate idea is secure.",
    exits=["(−3, 2): x from the vertical line, y from the horizontal.", "(−4, −3): x from A, y from C without a grid."],
    show="“A student wrote (−3, 6) for D in the second exit. What happened?” (Copied A's y instead of C's.)",
    stems="“On a horizontal line the y-coordinate stays the same.” “D is below A, so D has A's x.” “The side is ___ units because ___ − ___ = ___.”",
    support="A printed 4-quadrant grid, a ruler, the grid tool, a card with “horizontal: same y, vertical: same x”.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: horizontal line, vertical line, vertex.",
                      point="Every point on a horizontal line is the same height, so it shares one y-coordinate; every point on a vertical line shares one x-coordinate.",
                      ell="Arm flat: “horizontal, same y”. Arm up: “vertical, same x”. Point to a corner: “vertex”. Students copy and say it.",
                      student="“On a vertical line the x-coordinate stays the same.” Rehearse: choral, partner, on your own.",
                      tier2="Slide a ruler along a horizontal line and read 3 points aloud: (−2, 3), (0, 3), (4, 3): the y is always 3.",
                      watch="Students who swap x and y as the fixed one. Response: “Read 3 points on the line. Which number repeats?”")

attach(L, {
    "prereq": [
        N("In this problem we read a point.", "Left 3, up 2: (−3, 2).", ["Across: −3.", "Up: 2."], "Frame: “P is (−3, 2).”", "Walk from 0.",
          "Writing (3, 2). Response: “Left of 0 is negative.”", tools=[GT]),
        N("In this problem we recall rectangles.", "Opposite sides of a rectangle are equal.", ["Look at a rectangle.", "Facing sides match."], "Frame: “Opposite sides are equal.”",
          "Fold a paper rectangle.", "Writing parallel only. Response: “Are they the same length?”", tools=[{"k": "shapes2d", "shapes": ["rectangle"]}]),
        N("In this problem we count across 0.", "From −1 to 0 is 1, from 0 to 4 is 4: 5 steps.", ["−1 to 0: 1.", "0 to 4: 4.", "1 + 4 = 5."], "Frame: “From −1 to 4 is 5 steps.”",
          "Number line.", "Writing 3. Response: “Count across 0.”", tools=[{"k": "numberline", "from": -5, "to": 5, "step": 1}]),
    ],
    "ido": [
        N("In this problem we use a horizontal line.", "Every point on a horizontal line has the same y (3), so C = (1, 3).", ["The line is horizontal.", "y stays 3.", "x is 1: (1, 3)."],
          "Frame: “On a horizontal line the y-coordinate stays the same, so C is (1, 3).”", "Ruler along the line.", "Writing (1, 1). Response: “Which number stays the same?”",
          say="“Is the line horizontal or vertical?”", tools=[GT]),
        N("In this problem 2 lines cross.", "The vertical line gives x = 3, the horizontal line gives y = −2: (3, −2).", ["Vertical line: x = 3.", "Horizontal line: y = −2.", "Write (3, −2)."],
          "Frame: “x from the vertical line, y from the horizontal line.”", "Trace each line with a different color.", "Writing (−2, 3). Response: “x first: which line gives x?”", tools=[GT]),
        N("In this problem we find a rectangle vertex.", "D is straight below A (same x, −3) and level with C (same y, −2).", ["D is below A: x = −3.", "D is level with C: y = −2.", "Write (−3, −2)."],
          "Frame: “D is below A, so D has A's x. D is level with C, so D has C's y.”", "Draw the dashed sides with a ruler.", "Writing (4, −2) (C). Response: “Is D below A or below B?”", tools=[GT]),
    ],
    "wedo": [
        N("In this problem we use a vertical line.", "On a vertical line x stays 2: G = (2, 1).", ["Vertical: x stays 2.", "y is 1.", "(2, 1)."], "Frame: “G is (2, 1).”",
          "Ruler down the line.", "Writing (1, 2). Response: “Across first.”", tools=[GT]),
        N("In this problem we find 2 vertices.", "A shares B's y (3) and D's x (−2); C shares B's x (4) and D's y (−4).", ["A: level with B, above D.", "C: below B, level with D.", "Write both."],
          "Frame: “A is level with B, so A has B's y.”", "Sketch the rectangle first.", "Swapping A and C. Response: “Which is top left?”", tools=[GT]),
        N("In this problem we check Tiny.", "Along a horizontal line we move across, so x changes and y stays the same.", ["Read 3 points on a horizontal line.", "y repeats.", "Circle False."],
          "Frame: “False. On a horizontal line the y-coordinate stays the same.”", "Slide a ruler along a line.", "Circling True. Response: “Which number repeats?”", tools=[GT]),
        N("In this problem we find a side length.", "From −1 to 3 is 1 + 3 = 4 units.", ["−1 to 0: 1.", "0 to 3: 3.", "4 units."], "Frame: “The side is 4 units.”",
          "Count squares on the grid.", "Writing 2 (3 − 1). Response: “Count across 0.”", tools=[{"k": "numberline", "from": -5, "to": 5, "step": 1}]),
    ],
    "youdo": [
        N("In this problem we use a horizontal line.", "y stays −2: (3, −2).", ["y stays −2.", "x is 3."], "Frame: “The point is (3, −2).”", "Ruler along the line.",
          "Writing (−2, 3). Response: “Across first.”", tell="“Which number stays the same?”", tools=[GT]),
        N("In this problem 2 lines cross.", "x from the vertical (2), y from the horizontal (−1).", ["Vertical: x = 2.", "Horizontal: y = −1."], "Frame: “M is (2, −1).”", "Color the lines.",
          "Writing (−1, 2). Response: “x from the vertical line.”", tell="“x from the up-and-down line.”", tools=[GT]),
        N("In this problem we find a vertex.", "D below A (x = −4), level with C (y = −3).", ["x from A.", "y from C."], "Frame: “D is (−4, −3).”", "Draw dashed sides.",
          "Writing (1, −3). Response: “Below A or below B?”", tell="“Which corner is D below?”", tools=[GT]),
        N("In this problem there is no grid.", "D is below A (x = −6) and level with C (y = −2).", ["Sketch the rectangle.", "x from A: −6.", "y from C: −2."], "Frame: “D is (−6, −2).”",
          "Sketch with letters in order.", "Writing (8, −2). Response: “Sketch it: where is D?”", tell="“Sketch the rectangle first.”", tools=[GT]),
        N("In this problem we circle all points on a line.", "The line is horizontal with y = 4: (0, 4) and (−2, 4).", ["Both points have y = 4.", "Horizontal: y stays 4.", "Circle y = 4 points."],
          "Frame: “Points on the line have y = 4.”", "Plot the points.", "Circling (4, 0). Response: “Which number is y?”", tell="“Look at the second number.”", tools=[GT]),
        N("In this problem we find a side length.", "From −2 to 3: 2 + 3 = 5.", ["−2 to 0: 2.", "0 to 3: 3.", "5."], "Frame: “The side is 5 units.”", "Count squares.",
          "Writing 1. Response: “Count across 0.”", tell="“Count across 0.”", tools=[{"k": "numberline", "from": -5, "to": 5, "step": 1}]),
        N("In this problem we find 2 square vertices.", "The side is 5, so the top vertices are 5 up: y = −1 + 5 = 4: (3, 4) and (−2, 4).", ["Side: 5.", "Go up 5 from each: y = 4.", "x stays: (3, 4), (−2, 4)."],
          "Frame: “The side is 5, so the top is at y = 4.”", "Sketch on squared paper.", "Writing y = 5. Response: “Start at −1 and go up 5.”",
          tell="“Find the side length first.”", reveals="Uses the side length. Skip if overloaded.", tools=[GT]),
        N("In this problem Mo is wrong.", "D is below A (x = −5) and level with C (y = −1): (−5, −1). Mo mixed the numbers.", ["D below A: x = −5.", "D level with C: y = −1.", "Write A and (−5, −1)."],
          "Frame: “D has the x-coordinate of A, so D is (−5, −1).”", "Sketch the rectangle.", "Writing C. Response: “Is D below C?”",
          tell="“Sketch it first.”", reveals="Explains the fixed coordinates. Skip if overloaded.", tools=[GT]),
    ],
    "exit": [
        N("In this problem 2 lines cross.", "(−3, 2).", ["x from vertical, y from horizontal."], "Read the question aloud.", "Read aloud; no prompting.", "Writing (2, −3). Note it.",
          reveals="Uses both lines."),
        N("In this problem we find a vertex.", "(−4, −3).", ["x from A, y from C."], "Read the question aloud.", "Read aloud.", "Writing (−4, 6). Note it.",
          reveals="Reasons without a grid."),
    ],
})
