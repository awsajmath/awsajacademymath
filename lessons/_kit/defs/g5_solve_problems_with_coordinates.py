"""Grade 5 · Solve problems with coordinates.
Sources: WRM Y6 Summer Block 2 (Position and direction) Step 3 teaching slides and its Guide D teaching guide
(Curriculum Hub). Find a missing coordinate from the ones we know and the properties of the line or shape: on a
horizontal line the y-coordinate stays the same; on a vertical line the x-coordinate stays the same. Where 2 lines
cross, take x from the vertical line and y from the horizontal line. A missing corner of a rectangle copies x from one
corner and y from another. Side lengths: count the difference along a line. Reason, do not only count. Test formats:
circle all that apply, True / False, "Explain why", a multi-step problem with its own working grid. Pictures are our
own (a grid from −5 to 5). Year build yb60."""
import re
from defs._yb60 import (N, attach, finish_warm, guide, gd, big, fr, frs, choices, TF, wq, Wm, calc, mc, qgrid, BLU, RED, GRN)

XY = fr("({B}, {B})")
def low(s):
    """the letters of points at y = −1 go under the cross, clear of the numbers of the x axis."""
    return re.sub(r'(<text x="[\d.]+" y=")([\d.]+)("[^>]*>[AB]</text>)', lambda m: f"{m[1]}{float(m[2]) + 52:g}{m[3]}", s)


G = lambda **k: qgrid(5, cell=48, fs=30, write=True, **k)   # write=True: sized like a work grid (as a picture it printed about 25 mm)
GT = {"k": "grid", "cols": 10, "rows": 10}


def CT(pts):
    """x values on an across number line and y values on an up-down number line (the coordinate grid tool has no negative axes)."""
    xs = sorted({x for x, y in pts}); ys = sorted({y for x, y in pts})
    lo = min(-6, min(xs + ys) - 1); hi = max(6, max(xs + ys) + 1)
    f = lambda v: ", ".join(str(t).replace("-", "−") for t in v)
    return [{"k": "numberline", "from": lo, "to": hi, "step": 1, "labels": "all", "marks": xs, "label": "x: " + f(xs)},
            {"k": "numberline", "from": lo, "to": hi, "step": 1, "labels": "all", "marks": ys, "label": "y: " + f(ys)}]

WARM4 = [
    calc("7 × 13 =", "91", "Multiply", "fluency"),
    Wm(wq("Find 1/4 of 36.", None, "{B}"), "9", "Find 1 quarter of 36.", "Fractions", "last week"),
    Wm(wq("An isosceles triangle has base angles of 70°. Find the top angle.", None, "{B}°"), "40", "An isosceles triangle has base angles of 70°. Find the top angle.", "Angles", "last month"),
    Wm(wq("Write 3 and 5 tenths as a decimal.", None, "{B}"), "3.5", "Write 3 and 5 tenths as a decimal.", "Decimals", "last term"),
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
        dict(q=big("From −1 to 4 is {B} steps."), a="5", slide="From −1 to 4 is ___ steps."),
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
        dict(prompt="ABCD is a rectangle. B is (4, 3). D is (−2, −4). A is the top left vertex. Find A and C.", svg=G(pts={"B": (4, 3), "D": (-2, -4)}),
             work=frs("A = ({B}, {B})", "C = ({B}, {B})"), a="A (−2, 3); C (4, −4)",
             notes="A is level with B (y = 3) and above D (x = −2). C is below B (x = 4) and level with D (y = −4)."),
        dict(prompt="Dalal says: “On a horizontal line, the x-coordinate stays the same.” Circle True or False.", work=TF,
             a="False. On a horizontal line the y-coordinate stays the same."),
        dict(prompt="A (−1, 1) and B (3, 1) are the bottom vertices of a square. Find the length of 1 side.", svg=G(pts={"A": (-1, 1), "B": (3, 1)}),
             work=fr("{B} units"), multistep=False, a="4 (3 − (−1) = 4)"),
    ],
    youdo=[
        dict(stars=1, prompt="A point is on the line. Its x-coordinate is 3. Find the point.", svg=G(lines=[((-5, -2), (5, -2), BLU)]),  # picture fixes (G5): no point P (it is not the point asked for)
             work=XY, a="(3, −2)"),
        dict(stars=1, prompt="The 2 lines cross at M. Find M.", svg=G(lines=[((-5, -1), (5, -1), BLU), ((2, -5), (2, 5), RED)]), work=XY, a="(2, −1)"),
        dict(stars=1, prompt="ABCD is a rectangle. Find D.", svg=G(lines=[((-4, 2), (1, 2), BLU), ((1, 2), (1, -3), BLU)], pts={"A": (-4, 2), "B": (1, 2), "C": (1, -3)}),
             work=XY, a="(−4, −3)"),
        dict(stars=2, prompt="ABCD is a rectangle. A is (−6, 5). B is (8, 5). C is (8, −2). Find D.", work=XY, a="(−6, −2)"),
        dict(stars=2, prompt="A line goes through (−3, 4) and (5, 4). Circle all the points on the line.", work=choices(["(0, 4)", "(4, 0)", "(−2, 4)", "(4, −3)"]),
             a="(0, 4) and (−2, 4)"),
        dict(stars=2, prompt="A (−2, −1) and B (3, −1) are the bottom vertices of a square. Find the length of 1 side.", svg=low(G(pts={"A": (-2, -1), "B": (3, -1)})),
             work=fr("{B} units"), multistep=False, a="5"),
        dict(stars=3, prompt="A (−2, −1) and B (3, −1) are the bottom vertices of a square. Find the other 2 vertices.", work=True, multistep=True,
             a="Side = 3 − (−2) = 5. Go up 5: (3, 4) and (−2, 4)."),
        dict(stars=3, prompt="ABCD is a rectangle. A is (−5, 3), B is (2, 3), C is (2, −1). Mo says: “D is (−1, −5).” Explain why Mo is wrong.",
             work=frs("D has the x-coordinate of {B}.", "D = ({B}, {B})"), a="A; (−5, −1)"),
    ],
    exit=[
        dict(prompt="The 2 lines cross at K. Find K.", svg=G(lines=[((-5, 2), (5, 2), BLU), ((-3, -5), (-3, 5), RED)]), work=XY, a="(−3, 2)"),
        dict(prompt="ABCD is a rectangle. A is (−4, 6), B is (5, 6), C is (5, −3). Find D.", work=XY, a="(−4, −3)"),
    ],
)
L["student_intro"] = "In this lesson we will find missing coordinates. We use lines and the sides of shapes."
finish_warm(L, WARM4, "Give a multiplication chart for box 1, 36 counters for box 2, a bar of 180 for box 3 and a place value chart to tenths for box 4.")

L["guide_src"] = "Guide D · WRM Y6 · Summer · Block 2 · Step 3 · Solve problems with coordinates"
L["guide_url"] = "https://drive.google.com/file/d/19d3fkEtKfjUYE8rcsB5iybHyU446hOVA/view"
L["guide"] = guide(
    one="Find a missing coordinate from the coordinates we know and the line or shape: “On a horizontal line the y-coordinate stays the same; on a vertical line the x-coordinate stays the same.”",
    dnm="Decide which coordinate is fixed before writing. Rectangle corner: copy x from the corner above or below, y from the corner beside it.",
    model="A 4-quadrant grid with lines and shapes, used to reason about vertices and side lengths, not only to count.",
    avoid="Translations and reflections (later steps). Swapping which coordinate is fixed. Guessing without using the shape.",
    strands=["multiply (fluency)", "fractions (last week)", "angles (last month)", "decimals (last term)"],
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
    wedo_watch=["<b>Agrees with Dalal:</b> “Walk along a horizontal line. What changes? What stays?”",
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
          "Writing (3, 2). Response: “Left of 0 is negative.”", tools=CT([(-3, 2)])),
        N("In this problem we recall rectangles.", "Opposite sides of a rectangle are equal.", ["Look at a rectangle.", "Facing sides match."], "Frame: “Opposite sides are equal.”",
          "Fold a paper rectangle.", "Writing parallel only. Response: “Are they the same length?”", tools=[{"k": "shapes2d", "shapes": ["rectangle"]}]),
        N("In this problem we count across 0.", "From −1 to 0 is 1, from 0 to 4 is 4: 5 steps.", ["−1 to 0: 1.", "0 to 4: 4.", "1 + 4 = 5."], "Frame: “From −1 to 4 is 5 steps.”",
          "Number line.", "Writing 3. Response: “Count across 0.”", tools=[{"k": "numberline", "from": -5, "to": 5, "step": 1}]),
    ],
    "ido": [
        N("In this problem we use a horizontal line.", "Every point on a horizontal line has the same y (3), so C = (1, 3).", ["The line is horizontal.", "y stays 3.", "x is 1: (1, 3)."],
          "Frame: “On a horizontal line the y-coordinate stays the same, so C is (1, 3).”", "Ruler along the line.", "Writing (1, 1). Response: “Which number stays the same?”",
          say="“Is the line horizontal or vertical?”", tools=CT([(1, 3), (-4, 3), (4, 3)])),
        N("In this problem 2 lines cross.", "The vertical line gives x = 3, the horizontal line gives y = −2: (3, −2).", ["Vertical line: x = 3.", "Horizontal line: y = −2.", "Write (3, −2)."],
          "Frame: “x from the vertical line, y from the horizontal line.”", "Trace each line with a different color.", "Writing (−2, 3). Response: “x first: which line gives x?”", tools=CT([(3, -2)])),
        N("In this problem we find a rectangle vertex.", "D is straight below A (same x, −3) and level with C (same y, −2).", ["D is below A: x = −3.", "D is level with C: y = −2.", "Write (−3, −2)."],
          "Frame: “D is below A, so D has A's x. D is level with C, so D has C's y.”", "Draw the dashed sides with a ruler.", "Writing (4, −2) (C). Response: “Is D below A or below B?”", tools=CT([(-3, -2), (-3, 4), (4, -2)])),
    ],
    "wedo": [
        N("In this problem we use a vertical line.", "On a vertical line x stays 2: G = (2, 1).", ["Vertical: x stays 2.", "y is 1.", "(2, 1)."], "Frame: “G is (2, 1).”",
          "Ruler down the line.", "Writing (1, 2). Response: “Across first.”", tools=CT([(2, 1), (2, 4), (2, -3)])),
        N("In this problem we find 2 vertices.", "A shares B's y (3) and D's x (−2); C shares B's x (4) and D's y (−4).", ["A: level with B, above D.", "C: below B, level with D.", "Write both."],
          "Frame: “A is level with B, so A has B's y.”", "Sketch the rectangle first.", "Swapping A and C. Response: “Which is top left?”", tools=CT([(-2, 3), (4, -4)])),
        N("In this problem we check Dalal.", "Along a horizontal line we move across, so x changes and y stays the same.", ["Read 3 points on a horizontal line.", "y repeats.", "Circle False."],
          "Frame: “False. On a horizontal line the y-coordinate stays the same.”", "Slide a ruler along a line.", "Circling True. Response: “Which number repeats?”", tools=CT([(-2, 3), (0, 3), (4, 3)])),
        N("In this problem we find a side length.", "From −1 to 3 is 1 + 3 = 4 units.", ["−1 to 0: 1.", "0 to 3: 3.", "4 units."], "Frame: “The side is 4 units.”",
          "Count squares on the grid.", "Writing 2 (3 − 1). Response: “Count across 0.”", tools=[{"k": "numberline", "from": -5, "to": 5, "step": 1}]),
    ],
    "youdo": [
        N("In this problem we use a horizontal line.", "y stays −2: (3, −2).", ["y stays −2.", "x is 3."], "Frame: “The point is (3, −2).”", "Ruler along the line.",
          "Writing (−2, 3). Response: “Across first.”", tell="“Which number stays the same?”", tools=CT([(3, -2), (-3, -2)])),
        N("In this problem 2 lines cross.", "x from the vertical (2), y from the horizontal (−1).", ["Vertical: x = 2.", "Horizontal: y = −1."], "Frame: “M is (2, −1).”", "Color the lines.",
          "Writing (−1, 2). Response: “x from the vertical line.”", tell="“x from the up-and-down line.”", tools=CT([(2, -1)])),
        N("In this problem we find a vertex.", "D below A (x = −4), level with C (y = −3).", ["x from A.", "y from C."], "Frame: “D is (−4, −3).”", "Draw dashed sides.",
          "Writing (1, −3). Response: “Below A or below B?”", tell="“Which corner is D below?”", tools=CT([(-4, -3), (-4, 2), (1, -3)])),
        N("In this problem there is no grid.", "D is below A (x = −6) and level with C (y = −2).", ["Sketch the rectangle.", "x from A: −6.", "y from C: −2."], "Frame: “D is (−6, −2).”",
          "Sketch with letters in order.", "Writing (8, −2). Response: “Sketch it: where is D?”", tell="“Sketch the rectangle first.”", tools=CT([(-6, -2), (8, 5)])),
        N("In this problem we circle all points on a line.", "The line is horizontal with y = 4: (0, 4) and (−2, 4).", ["Both points have y = 4.", "Horizontal: y stays 4.", "Circle y = 4 points."],
          "Frame: “Points on the line have y = 4.”", "Plot the points.", "Circling (4, 0). Response: “Which number is y?”", tell="“Look at the second number.”", tools=CT([(0, 4), (-2, 4)])),
        N("In this problem we find a side length.", "From −2 to 3: 2 + 3 = 5.", ["−2 to 0: 2.", "0 to 3: 3.", "5."], "Frame: “The side is 5 units.”", "Count squares.",
          "Writing 1. Response: “Count across 0.”", tell="“Count across 0.”", tools=[{"k": "numberline", "from": -5, "to": 5, "step": 1}]),
        N("In this problem we find 2 square vertices.", "The side is 5, so the top vertices are 5 up: y = −1 + 5 = 4: (3, 4) and (−2, 4).", ["Side: 5.", "Go up 5 from each: y = 4.", "x stays: (3, 4), (−2, 4)."],
          "Frame: “The side is 5, so the top is at y = 4.”", "Sketch on squared paper.", "Writing y = 5. Response: “Start at −1 and go up 5.”",
          tell="“Find the side length first.”", reveals="Uses the side length. Skip if overloaded.", tools=CT([(3, 4), (-2, 4)])),
        N("In this problem Mo is wrong.", "D is below A (x = −5) and level with C (y = −1): (−5, −1). Mo mixed the numbers.", ["D below A: x = −5.", "D level with C: y = −1.", "Write A and (−5, −1)."],
          "Frame: “D has the x-coordinate of A, so D is (−5, −1).”", "Sketch the rectangle.", "Writing C. Response: “Is D below C?”",
          tell="“Sketch it first.”", reveals="Explains the fixed coordinates. Skip if overloaded.", tools=CT([(-5, -1), (2, -1)])),
    ],
    "exit": [
        N("In this problem 2 lines cross.", "(−3, 2).", ["x from vertical, y from horizontal."], "Read the question aloud.", "Read aloud; no prompting.", "Writing (2, −3). Note it.",
          reveals="Uses both lines."),
        N("In this problem we find a vertex.", "(−4, −3).", ["x from A, y from C."], "Read the question aloud.", "Read aloud.", "Writing (−4, 6). Note it.",
          reveals="Reasons without a grid."),
    ],
})


# ---- 26 Nov additions: Visual / concrete support card on every problem + warm-up notes (qw6 part 3) ----
from lessons import _gd


def _S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _p(x, y):
    return f"({x}, {y})".replace("-", "−")


def _hline(y, x):
    return _S([f"Lay a ruler along the horizontal line. Slide a counter along it: it stays at height {y}.".replace("-", "−"), f"Stop the counter at x = {x}: {_p(x, y)}."],
              ["Read 3 points on the line aloud: the y repeats.", f"Write {_p(x, y)}."], "“Horizontal line: same y.”", CT([(x, y)]))


def _vline(x, y):
    return _S([f"Lay a ruler along the vertical line. Slide a counter up and down: it stays at x = {x}.".replace("-", "−"), f"Stop it at y = {y}: {_p(x, y)}."],
              ["Read 3 points on the line aloud: the x repeats.", f"Write {_p(x, y)}."], "“Vertical line: same x.”", CT([(x, y)]))


def _cross(x, y):
    return _S([f"Lay one ruler on the vertical line (x = {x}) and one on the horizontal line (y = {y}).".replace("-", "−"), f"Put a counter where the rulers cross: {_p(x, y)}."],
              ["Color the vertical line red and write x under it; color the horizontal line blue and write y beside it."], "“x from the vertical line, y from the horizontal line.”", CT([(x, y)]))


def _corner(a, c, d, an="A", cn="C"):
    return _S([f"Put counters on the 3 corners. Lay a ruler down from {an} and a ruler across from {cn}.", f"The rulers meet at the 4th corner: {_p(*d)}."],
              [f"Sketch the rectangle. Draw dashed sides from {an} and from {cn}.", f"D copies {an}'s x and {cn}'s y."], "“Below one corner, level with the other.”",
              CT([a, c, d]))


def _len(a, b):
    return _S([f"Walk a floor number line from {a} to {b}: count the steps across 0.".replace("-", "−"), f"{-a} + {b} = {b - a}."],
              ["Draw the jumps: to 0, then from 0."], "“Count across 0.”",
              [{"k": "numberline", "from": -6, "to": 6, "step": 1, "labels": "all", "jumps": [[a, 0, str(-a)], [0, b, str(b)]]}])


SUP = {
    "prereq": [_S(["Walk a floor grid from 0: 3 left, 2 up."], ["Draw the 2 arrows: across, then up."], "“Across first.”", CT([(-3, 2)])),
               _S(["Fold a paper rectangle in half both ways: the opposite sides match."], ["Mark the equal sides with the same tick mark."], "“Opposite sides are equal.”", [{"k": "shapes2d", "shape": "rectangle", "show": ["sides"]}]),
               _len(-1, 4)],
    "ido": [_hline(3, 1), _cross(3, -2), _corner((-3, 4), (4, -2), (-3, -2))],
    "wedo": [_vline(2, 1),
             _S(["Put counters on B (4, 3) and D (−2, −4). Lay rulers across from B and down from D: they meet at A (−2, 3).", "Lay rulers down from B and across from D: they meet at C (4, −4)."],
                ["Sketch the rectangle with the letters in order."], "“Each corner copies one number from each neighbor.”", CT([(-2, 3), (4, -4)])),
             _S(["Slide a counter along a horizontal ruler: (−2, 3), (0, 3), (4, 3). The y stays 3; the x changes."], ["Write 3 points on a horizontal line. Ring the number that repeats."],
                "“Horizontal: same y. So Dalal is wrong.”", CT([(-2, 3), (0, 3), (4, 3)])),
             _len(-1, 3)],
    "youdo": [_hline(-2, 3), _cross(2, -1), _corner((-4, 2), (1, -3), (-4, -3)),
              _S(["Sketch the rectangle: A top left, B top right, C bottom right.", "D is below A (x = −6) and level with C (y = −2)."], ["Draw dashed sides from A and C."],
                 "“Sketch first, then copy.”", CT([(-6, -2), (8, 5)])),
              _S(["Slide a counter along a ruler at height 4.", "Points with y = 4 are on the line: (0, 4) and (−2, 4)."], ["Ring the second number in each choice."], "“Horizontal: same y.”", CT([(0, 4), (-2, 4)])),
              _len(-2, 3),
              _S(["Count the side: from −2 to 3 is 5.", "Move counters up 5 from A and B: to y = 4.", "Top corners: (−2, 4) and (3, 4)."], ["Sketch the square on squared paper."],
                 "“All 4 sides of a square are equal.”", CT([(3, 4), (-2, 4)]) + [{"k": "numberline", "from": -2, "to": 5, "step": 1, "labels": "all", "jumps": [[-1, 4, "+ 5"]]}]),
              _corner((-5, 3), (2, -1), (-5, -1))],
    "exit": [_cross(-3, 2), _corner((-4, 6), (5, -3), (-4, -3))],
}
for _k, _lst in SUP.items():
    assert len(_lst) == len(L[_k]), (_k, len(_lst), len(L[_k]))
    for _p_, _s in zip(L[_k], _lst):
        _p_["guide"] = _p_["guide"] + _gd(support=_s)
L["exit"][0]["guide"] = _gd(tools=CT([(-3, 2)])) + L["exit"][0]["guide"]
L["exit"][1]["guide"] = _gd(tools=CT([(-4, 6), (5, -3), (-4, -3)])) + L["exit"][1]["guide"]

L["warm4_guides"] = [
    _gd(intro="We multiply 7 by 13.", steps=["7 × 10 = 70.", "7 × 3 = 21.", "70 + 21 = 91."], point="13 is 10 and 3.", ell="Frame: “7 times 13 is ___.”",
        tier2="Use an area model.", watch="Writing 81. Response: “70 and 21.”", tools=[{"k": "array", "rows": 7, "cols": 13, "split": 10, "showTotal": True}],
        support=_S(["Build 7 rows of 13 cubes, split at 10: 70 and 21."], ["Draw an area model 7 by 10 and 7 by 3."], "“13 is 10 and 3.”", [{"k": "array", "rows": 7, "cols": 13, "split": 10, "showTotal": True}])),
    _gd(intro="We find a fraction of an amount.", steps=["Share 36 into 4 equal parts.", "9 in each.", "1 part: 9."], point="1/4 means 1 of 4 equal parts.", ell="Frame: “1 fourth of 36 is ___.”",
        tier2="Share 36 counters into 4 groups.", watch="Writing 32 (36 − 4). Response: “Share into 4.”", tools=[{"k": "barmodel", "mode": "share", "total": 36, "groups": 4, "each": "?", "answer": 9}],
        support=_S(["Share 36 counters into 4 cups: 9 each."], ["Draw a bar of 36 in 4 parts."], "“4 equal parts, take 1.”", [{"k": "barmodel", "mode": "share", "total": 36, "groups": 4, "each": "?", "answer": 9}])),
    _gd(intro="We find the top angle of a triangle.", steps=["70 + 70 = 140.", "180 − 140 = 40.", "Write 40°."], point="The 3 angles make 180°, and the 2 base angles are equal.", ell="Frame: “The top angle is ___°.”",
        tier2="Use a bar of 180.", watch="Writing 110 (180 − 70). Response: “2 base angles.”", tools=[{"k": "barmodel", "mode": "partwhole", "whole": 180, "parts": [70, 70, "?"], "answer": 40}],
        support=_S(["Tear the 3 corners off a paper isosceles triangle: they make a straight line."], ["Draw a bar of 180: 70, 70, ?."], "“3 angles make 180°.”",
                   [{"k": "barmodel", "mode": "partwhole", "whole": 180, "parts": [70, 70, "?"], "answer": 40}, {"k": "angle", "deg": 40}])),
    _gd(intro="We write a decimal.", steps=["3 ones.", "5 tenths.", "Write 3.5."], point="The first place after the point is tenths.", ell="Frame: “3 and 5 tenths is 3.5.”",
        tier2="Use a place value chart.", watch="Writing 3.05. Response: “Tenths: first place after the point.”", tools=[{"k": "pvchart", "cols": ["O", "t"], "digits": "3.5"}],
        support=_S(["Put 3 ones counters and 5 tenths counters on a place value chart."], ["Shade 3 whole bars and 5 tenths of another."], "“Ones, point, tenths.”",
                   [{"k": "pvchart", "cols": ["O", "t"], "digits": "3.5"}, {"k": "decimalgrid", "grid": 10, "shaded": 5}])),
]

# the renderer shows a warm-up box note from L["warm4"][i]["guide"]
for w, g in zip(L["warm4"], L["warm4_guides"]): w["guide"] = g

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 5 CCSS: Coordinates in four quadrants, e.g. D (-2, -4), are Grade 6 (6.NS.C.6, 6.G.A.3)."
