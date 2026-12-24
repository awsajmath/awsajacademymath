"""Grade 5 · Read and plot points in four quadrants.
Sources: WRM Y6 Summer Block 2 (Position and direction) Step 2 teaching slides and its Guide D teaching guide
(Curriculum Hub). The axes go both ways past 0, so the grid has 4 quadrants (named counterclockwise from the top
right). A point is (x, y): x first (across; left of 0 is negative), then y (up or down; below 0 is negative). Keep
the minus sign. The signs tell the quadrant: (+, +) 1st, (−, +) 2nd, (−, −) 3rd, (+, −) 4th. Plot vertices to draw a
shape. Test formats: 4-option multiple choice, circle all that apply, True / False, "Explain why". Pictures are our
own (a grid from −5 to 5). Year build yb60."""
from defs._yb60 import (N, attach, finish_warm, guide, gd, big, fr, frs, choices, TF, wq, Wm, calc, mc, qgrid, qgrid1, nline)

XY = fr("({B}, {B})")
Q4 = mc(["1st", "2nd", "3rd", "4th"])
G = lambda **k: qgrid(5, cell=48, fs=30, **({"write": True} if "pts" in k else {}), **k)   # write=True: sized like the plot grids (a picture-sized grid printed tiny)
# picture fixes (G5): grids print large on paper (they were a quarter of the card with 1 mm numbers)
from defs._yb56 import big_pic  # noqa: E402
from defs._yb17 import coord as _coord  # noqa: E402  the grid and its ( , ) side by side, as on the G5 warm-ups
_G0 = G
G = lambda **k: big_pic(_G0(**k), 5)
CG = lambda pts: {"k": "grid", "cols": 10, "rows": 10}
NL = {"k": "numberline", "from": -6, "to": 6, "step": 1}


def XY_T(pts):
    """the point's x values on an across number line and its y values on a second one (the coordinate grid tool has no negative axes)."""
    xs = sorted({x for x, y in pts}); ys = sorted({y for x, y in pts})
    return [{"k": "numberline", "from": -6, "to": 6, "step": 1, "labels": "all", "marks": xs, "label": "x: across " + ", ".join(str(v) for v in xs)},
            {"k": "numberline", "from": -6, "to": 6, "step": 1, "labels": "all", "marks": ys, "label": "y: up or down " + ", ".join(str(v) for v in ys)}]

WARM4 = [
    calc("8 × 12 =", "96", "Multiply", "fluency"),
    Wm(wq("A bike goes 4 km each hour. Find how far it goes in 3 hours.", None, "{B} km"), "12", "A bike goes 4 km each hour. Find how far it goes in 3 hours.", "Measurement", "last week"),
    Wm(wq("A triangle has angles 50° and 60°. Find the 3rd angle.", None, "{B}°"), "70", "A triangle has angles 50° and 60°. Find the 3rd angle.", "Angles", "last month"),
    Wm(wq("Write 7 tenths as a decimal.", None, "{B}"), "0.7", "Write 7 tenths as a decimal.", "Decimals", "last term"),
]

L = dict(
    id="G5_Read_and_plot_points_in_four_quadrants", warm_h=30, check_h=46,
    tools=["grid", "numberline", "coordgrid"],
    grade="Grade 5",
    title="Read and plot points in four quadrants",
    ican="I can read and plot points in all 4 quadrants.",
    ccss="5.G.A.1",
    wrm="WRM Year 6 · Summer Block 2 · Step 2",
    prereq=[
        dict(q=wq("Write the number at the arrow.", nline(-6, 6, unit=40, fs=24, arrow=-3), "{B}"), a="−3", slide="The arrow points to ___"),
        dict(q=wq("Write the coordinates of A.", _coord(4, 2, "A", xmax=5, ymax=5)), a="(4, 2)", slide="A = (___, ___)"),
        dict(q='<p class="big">3 − 5 =</p>', a="−2", slide="3 − 5 = ___", calc=True),
    ],
    intro=dict(
        vocab=[("quadrant", "one of the 4 parts of the grid"), ("x-coordinate", "how far across: left of 0 is negative"), ("y-coordinate", "how far up or down: below 0 is negative")],
        svg=G(quads=True),
        rule="Start at 0. Go across first: that is x. Then go up or down: that is y. Keep the minus sign.",
        stem="The x-coordinate is ___. The y-coordinate is ___. The point is (___, ___).",
    ),
    ido=[
        dict(prompt="Write the coordinates of A.", svg=G(pts={"A": (3, 2)}), work=XY, a="(3, 2)",
             notes="Start at 0. Go across to 3 (right, so positive). Go up to 2. A = (3, 2). It is in the 1st quadrant."),
        dict(prompt="Write the coordinates of B.", svg=G(pts={"B": (-4, 2)}), work=XY, a="(−4, 2)",
             notes="Go across: left to 4, so x = −4. Then up 2: y = 2. B = (−4, 2): 2nd quadrant."),
        dict(prompt="Write the coordinates of C.", svg=G(pts={"C": (-2, -3)}), work=XY, a="(−2, −3)",
             notes="Left 2: x = −2. Down 3: y = −3. Both negative: 3rd quadrant."),
    ],
    wedo=[
        dict(prompt="Write the coordinates of D.", svg=G(pts={"D": (4, -1)}), work=XY, a="(4, −1)"),
        dict(prompt="Plot P (2, −4) and Q (−3, −1).", svg=G(write=True), work="", a="P: right 2, down 4. Q: left 3, down 1."),
        dict(prompt="Dalal says: “E is at (−2, 3).” Circle True or False.", svg=G(pts={"E": (3, -2)}), work=TF, a="False. E is at (3, −2). Across first."),
        dict(prompt="Circle the quadrant of the point (−4, 5).", work=Q4, a="b) 2nd (x negative, y positive)"),
    ],
    youdo=[
        dict(stars=1, prompt="Write the coordinates of F.", svg=G(pts={"F": (-1, 3)}), work=XY, a="(−1, 3)"),
        dict(stars=1, prompt="Write the coordinates of H.", svg=G(pts={"H": (2, -5)}), work=XY, a="(2, −5)"),
        dict(stars=1, prompt="Circle the quadrant of the point (−3, −2).", work=Q4, a="c) 3rd"),
        dict(stars=2, prompt="Plot J (−4, −4) and K (0, 3).", svg=G(write=True), work="", a="J: left 4, down 4. K: on the y axis, up 3."),
        dict(stars=2, prompt="Circle all the points in the 4th quadrant.", work=choices(["(3, −2)", "(−3, 2)", "(5, −1)", "(−1, −1)"]), a="(3, −2) and (5, −1)"),
        dict(stars=2, prompt="Write the coordinates of M and N.", svg=big_pic(qgrid(6, cell=44, fs=28, write=True, pts={"M": (-5, -2), "N": (4, 4)}), 5), work=frs("M = ({B}, {B})", "N = ({B}, {B})"), a="M (−5, −2); N (4, 4)"),
        dict(stars=3, prompt="Plot A (−3, 2), B (3, 2), C (3, −2) and D (−3, −2). Join them in order. Name the shape.", svg=G(write=True),
             work=fr("It is a {B}."), a="rectangle"),
        dict(stars=3, prompt="Mo says: “R is at (4, −2).” Explain why Mo is wrong.", svg=G(pts={"R": (-2, 4)}),
             work=frs("x comes {B}. R is at ({B}, {B}).", ), a="first; (−2, 4)"),
    ],
    exit=[
        dict(prompt="Write the coordinates of T.", svg=G(pts={"T": (-3, -4)}), work=XY, a="(−3, −4)"),
        dict(prompt="Circle the quadrant of the point (2, −6).", work=Q4, a="d) 4th"),
    ],
)
L["student_intro"] = "In this lesson we will read and plot points in all 4 quadrants. We go across first, then up or down."
finish_warm(L, WARM4, "Give a multiplication chart for box 1, a number line in 4s for box 2, a bar of 180 for box 3 and a place value chart to tenths for box 4.")

L["guide_src"] = "Guide D · WRM Y6 · Summer · Block 2 · Step 2 · Read and plot points in four quadrants"
L["guide_url"] = "https://drive.google.com/file/d/14tAkx6ira2f66A4J4AFG1Tf2vdQsL20J/view"
L["guide"] = guide(
    one="A coordinate grid goes past 0 into 4 quadrants, so a point (x, y) can have negative numbers: “The x-coordinate is ___, the y-coordinate is ___, so the point is (__, __).”",
    dnm="x first (across), then y (up or down). Keep the minus sign: left of 0 and below 0 are negative.",
    model="A 4-quadrant grid with signed axes from −5 to 5; start at 0 every time.",
    avoid="Translations and reflections (later steps). Dropping the minus sign. Reading y before x.",
    strands=["multiply (fluency)", "measurement (last week)", "angles (last month)", "decimals (last term)"],
    checks=["The arrow is at −3.", "A = (4, 2).", "3 − 5 = −2."],
    gate="if students cannot read negative numbers on a number line, practice on a horizontal and a vertical number line to −5 first.",
    vocab=[("quadrant", "one of the 4 parts of the grid"), ("x-coordinate", "how far across: left of 0 is negative"), ("y-coordinate", "how far up or down: below 0 is negative")],
    words=["“Start at 0. Across first.”", "“Left or right? Up or down?”", "“Left of 0 is negative. Below 0 is negative.”",
           "“Which quadrant? Look at the signs.”"],
    routine="Finger on 0, slide across and say x with its sign, slide up or down and say y with its sign, write (x, y).",
    route=["Recap the 1st quadrant: across, then up.", "Extend the axes past 0; name the 4 quadrants.", "Read a point in the 1st, then the 4th quadrant.",
           "Read points with negative x and negative y.", "Plot given points; sort by signs into quadrants.", "Plot vertices to draw a shape and name it."],
    ido_watch=["<b>Writes (4, 2) for B:</b> “Did you go left or right? Left of 0 is negative.”",
               "<b>Writes (−3, −2) for C:</b> “Across first: x. Then down: y.”"],
    talk="Partner A reads x with its sign; partner B reads y with its sign; together they say the point.",
    wedo_watch=["<b>Agrees with Dalal:</b> “Which do we read first? Across: 3.”",
                "<b>Plots Q at (−1, −3):</b> “The first number is across.”"],
    stuck="Use a finger to walk from 0; give a card: “across = x, up/down = y”; color the negative parts of the axes red.",
    indep="Check every student's first ★ problem within 2 minutes. Read each question aloud. Remind: start at 0.",
    skip="Protect: reading points with signs and naming the quadrant. Leave the shape and explaining ★★★ until reading is secure.",
    exits=["(−3, −4): keeps both minus signs.", "4th: x positive, y negative."],
    show="“A student wrote (−4, −3) for T. What happened?” (y before x: across first.)",
    stems="“The x-coordinate is ___. The y-coordinate is ___. The point is (___, ___).” “It is in the ___ quadrant because x is ___ and y is ___.”",
    support="A printed 4-quadrant grid, a red pen for the negative axes, the grid tool, number lines.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: quadrant, x-coordinate, y-coordinate.",
                      point="The x axis and y axis are 2 number lines that cross at 0, so each point needs 2 signed numbers: across, then up or down.",
                      ell="Arm across: “x, across”. Arm up and down: “y, up or down”. Point to each part: “1st, 2nd, 3rd, 4th quadrant”. Students copy and say it.",
                      student="“Left of 0 is negative.” Rehearse: choral, partner, on your own.",
                      tier2="Put a number line on the floor across and one up; students walk from 0: across first, then up or down.",
                      watch="Students who drop the minus sign. Response: “Left or right of 0? Left is negative.”")

attach(L, {
    "prereq": [
        N("In this problem we read a negative number.", "The arrow is 3 steps left of 0: −3.", ["Find 0.", "Count left: 3.", "Write −3."], "Frame: “The arrow is at −3.”",
          "Count from 0 with a finger.", "Writing 3. Response: “Left of 0 is negative.”", tools=[NL]),
        N("In this problem we read coordinates.", "Across 4, up 2: (4, 2).", ["Across: 4.", "Up: 2.", "Write (4, 2)."], "Frame: “A is at (4, 2).”",
          "“Across, then up.”", "Writing (2, 4). Response: “Across first.”", tools=[{"k": "coordgrid", "xmax": 6, "ymax": 6, "points": [[4, 2, "A"]]}]),
        N("In this problem we go below 0.", "From 3, count back 5: 2, 1, 0, −1, −2.", ["Start at 3.", "Back 3 to 0.", "Back 2 more: −2."], "Frame: “3 − 5 = −2.”",
          "Use a number line.", "Writing 2. Response: “Did you go past 0?”", tools=[NL]),
    ],
    "ido": [
        N("In this problem we read a point in the 1st quadrant.", "Right 3 and up 2 are both positive: (3, 2).", ["Start at 0.", "Across: 3.", "Up: 2."], "Frame: “The point is (3, 2).”",
          "Walk a finger from 0.", "Writing (2, 3). Response: “Across first.”", say="“Start at 0. Across first.”", tools=XY_T([(3, 2)])),
        N("In this problem x is negative.", "B is left of 0, so x is negative: (−4, 2).", ["Across: left 4: −4.", "Up: 2.", "Write (−4, 2)."], "Frame: “The x-coordinate is −4. The y-coordinate is 2.”",
          "Color the left part of the x axis red.", "Writing (4, 2). Response: “Left or right of 0?”", tools=XY_T([(-4, 2)])),
        N("In this problem both are negative.", "Left 2 and down 3: (−2, −3).", ["Left 2: −2.", "Down 3: −3.", "Write (−2, −3)."], "Frame: “The point is (−2, −3).”",
          "Red pen on the negative axes.", "Writing (−3, −2). Response: “Across first.”", tools=XY_T([(-2, -3)])),
    ],
    "wedo": [
        N("In this problem y is negative.", "Right 4, down 1: (4, −1).", ["Across: 4.", "Down: −1."], "Frame: “The point is (4, −1).”", "Walk from 0.",
          "Writing (4, 1). Response: “Up or down?”", tools=XY_T([(4, -1)])),
        N("In this problem we plot points.", "P: right 2, down 4. Q: left 3, down 1.", ["Start at 0.", "Across first.", "Then up or down. Mark a cross."], "Frame: “For P I go right 2, down 4.”",
          "Plot with the grid tool first.", "Plotting Q at (−1, −3). Response: “x first.”", tools=XY_T([(2, -4), (-3, -1)])),
        N("In this problem we check Dalal.", "E is right 3 and down 2: (3, −2). Dalal read y first.", ["Across: 3.", "Down: 2.", "Circle False."], "Frame: “False. E is at (3, −2).”",
          "Walk from 0.", "Circling True. Response: “Which do we read first?”", tools=XY_T([(3, -2)])),
        N("In this problem the signs tell the quadrant.", "x negative (left) and y positive (up): the 2nd quadrant.", ["x is −4: left.", "y is 5: up.", "Left and up: 2nd."],
          "Frame: “It is in the 2nd quadrant because x is negative and y is positive.”", "Point to the quadrants in order.", "Circling 4th. Response: “Left and up: which part?”", tools=XY_T([(-4, 5)])),
    ],
    "youdo": [
        N("In this problem we read a point.", "(−1, 3).", ["Left 1.", "Up 3."], "Frame: “F is (−1, 3).”", "Walk from 0.", "Writing (1, 3). Response: “Left of 0?”",
          tell="“Keep the minus sign.”", tools=XY_T([(-1, 3)])),
        N("In this problem we read a point.", "(2, −5).", ["Right 2.", "Down 5."], "Frame: “H is (2, −5).”", "Walk from 0.", "Writing (−5, 2). Response: “Across first.”",
          tell="“Across first.”", tools=XY_T([(2, -5)])),
        N("In this problem we name a quadrant.", "Both negative: 3rd.", ["Left.", "Down.", "Circle 3rd."], "Frame: “Left and down: the 3rd quadrant.”", "Quadrant card.",
          "Circling 1st. Response: “Look at the signs.”", tell="“Look at both signs.”", tools=XY_T([(-3, -2)])),
        N("In this problem we plot points.", "J: left 4, down 4. K: x = 0, so on the y axis, up 3.", ["J: left 4, down 4.", "K: stay at 0, up 3."], "Frame: “K is on the y axis.”",
          "Grid tool.", "Plotting K at (3, 0). Response: “x is 0: do not move across.”", tell="“0 means do not move.”", tools=XY_T([(-4, -4), (0, 3)])),
        N("In this problem we circle all in the 4th quadrant.", "4th: x positive, y negative: (3, −2) and (5, −1).", ["Check each sign pair.", "+ then −.", "Circle 2."], "Frame: “(3, −2) and (5, −1).”",
          "Quadrant sign card.", "Circling (−1, −1). Response: “Is x positive?”", tell="“4th: right and down.”", tools=XY_T([(3, -2), (5, -1)])),
        N("In this problem we read 2 points.", "M (−5, −2), N (4, 4).", ["M: left 5, down 2.", "N: right 4, up 4."], "Frame: “M is (−5, −2).”", "Walk from 0 each time.",
          "Swapping M's numbers. Response: “Across first.”", tell="“Start at 0 each time.”", tools=XY_T([(-5, -2), (4, 4)])),
        N("In this problem we plot a shape.", "The 4 points make a shape 6 wide and 4 tall with right angles: a rectangle.", ["Plot A, B, C, D.", "Join in order.", "Name it: rectangle."],
          "Frame: “It is a rectangle.”", "Grid tool first.", "Calling it a square. Response: “Count the sides: 6 and 4.”", tell="“Join in order: A, B, C, D, back to A.”",
          reveals="Plots in all quadrants. Skip if overloaded.", tools=XY_T([(-3, 2), (3, 2), (3, -2), (-3, -2)])),
        N("In this problem Mo is wrong.", "Mo read y first; across first gives (−2, 4).", ["Across: left 2.", "Up 4.", "Write first, −2, 4."], "Frame: “x comes first. R is (−2, 4).”",
          "Walk from 0.", "Writing (4, −2). Response: “Which first?”", tell="“Across first.”", reveals="Explains the order. Skip if overloaded.", tools=XY_T([(-2, 4)])),
    ],
    "exit": [
        N("In this problem we read a point.", "(−3, −4).", ["Across, then down."], "Read the question aloud.", "Read aloud; no prompting.", "Missing a sign. Note it.",
          reveals="Reads with signs."),
        N("In this problem we name a quadrant.", "4th.", ["Signs."], "Read the question aloud.", "Read aloud.", "Circling 2nd. Note it.",
          reveals="Uses the signs."),
    ],
})

# ---- 26 Nov additions: Visual / concrete support card on every problem + warm-up notes (qw6 part 3) ----
from lessons import _gd


def _S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _wd(n):
    return ("right " + str(n)) if n > 0 else ("left " + str(-n)) if n < 0 else "stay at 0"


def _ud(n):
    return ("up " + str(n)) if n > 0 else ("down " + str(-n)) if n < 0 else "stay on the x axis"


def _read(name, x, y):
    return _S([f"Tape a floor grid (2 number lines crossing at 0). Stand on 0.", f"Walk across: {_wd(x)}. Then {_ud(y)}.", f"You are on {name}: ({x}, {y}).".replace("-", "−")],
              [f"Draw an arrow along the x axis to {x}, then up or down to {name}.".replace("-", "−"), "Color the left part of the x axis and the bottom of the y axis red (negative)."],
              "“Across first, then up or down. Left and down are negative.”", XY_T([(x, y)]))


def _plot(pts):
    names = ", ".join(f"{n} ({x}, {y})" for n, x, y in pts).replace("-", "−")
    return _S([f"Put a counter on 0 of a printed grid.", f"For each point slide the counter across, then up or down: {names}.", "Mark a cross where the counter stops."],
              ["Draw the 2 arrows for each point (across, then up or down)."], "“The first number moves across.”", XY_T([(x, y) for n, x, y in pts]))


def _quad(x, y):
    q = {(1, 1): "1st", (-1, 1): "2nd", (-1, -1): "3rd", (1, -1): "4th"}[(1 if x > 0 else -1, 1 if y > 0 else -1)]
    return _S([f"On a floor grid, walk {_wd(x)} and {_ud(y)}.", f"Which part of the grid are you standing in? The {q} quadrant."],
              ["Label the 4 quadrants with their signs: (+, +) 1st, (−, +) 2nd, (−, −) 3rd, (+, −) 4th.", f"Match the signs of ({x}, {y}).".replace("-", "−")],
              "“The signs tell the quadrant.”", XY_T([(x, y)]))


SUP = {
    "prereq": [
        _S(["Walk on a floor number line from 0: 3 steps left.", "Left of 0 is negative: −3."], ["Draw the arrow from 0 to −3."], "“Left of 0 is negative.”", [dict(NL, marks=[-3])]),
        _read("A", 4, 2),
        _S(["Stand on 3 on a floor number line. Walk back 5 steps: past 0 to −2."], ["Draw jumps back from 3: 3 to 0, then 2 more."], "“Below 0 the numbers are negative.”",
           [dict(NL, marks=[3, -2], jumps=[[3, 0, "− 3"], [0, -2, "− 2"]])]),
    ],
    "ido": [_read("A", 3, 2), _read("B", -4, 2), _read("C", -2, -3)],
    "wedo": [_read("D", 4, -1), _plot([("P", 2, -4), ("Q", -3, -1)]), _read("E", 3, -2), _quad(-4, 5)],
    "youdo": [_read("F", -1, 3), _read("H", 2, -5), _quad(-3, -2), _plot([("J", -4, -4), ("K", 0, 3)]),
              _S(["Walk to each point on a floor grid.", "4th quadrant: right and down: (3, −2) and (5, −1)."], ["Sort the 4 cards by their signs: (+, −) goes in the 4th."],
                 "“4th: x positive, y negative.”", XY_T([(3, -2), (-3, 2), (5, -1), (-1, -1)])),
              _S(["Walk to M: left 5, down 2. Walk to N: right 4, up 4."], ["Draw the arrows from 0 to each point."], "“Start at 0 each time.”", XY_T([(-5, -2), (4, 4)])),
              _S(["Put 4 counters on the grid at A, B, C, D.", "Stretch a band around them: 6 across, 4 up and down, square corners."], ["Join the crosses with a ruler. Count the sides: 6 and 4."],
                 "“Square corners, 2 long and 2 short sides: a rectangle.”", XY_T([(-3, 2), (3, 2), (3, -2), (-3, -2)])),
              _S(["Walk to R: left 2, then up 4.", "Walk to (4, −2): right 4, down 2. A different place."], ["Draw both points. They are not the same."], "“x first: across.”", XY_T([(-2, 4), (4, -2)]))],
    "exit": [_read("T", -3, -4), _quad(2, -6)],
}
for _k, _lst in SUP.items():
    assert len(_lst) == len(L[_k]), (_k, len(_lst), len(L[_k]))
    for _p, _s in zip(L[_k], _lst):
        _p["guide"] = _p["guide"] + _gd(support=_s)
L["exit"][0]["guide"] = _gd(tools=XY_T([(-3, -4)])) + L["exit"][0]["guide"]
L["exit"][1]["guide"] = _gd(tools=XY_T([(2, -6)])) + L["exit"][1]["guide"]

L["warm4_guides"] = [
    _gd(intro="We multiply 8 by 12.", steps=["8 × 10 = 80.", "8 × 2 = 16.", "80 + 16 = 96."], point="12 is 10 and 2.", ell="Frame: “8 times 12 is ___.”",
        tier2="Read down the 12 column of the chart.", watch="Writing 86. Response: “80 and 16.”", tools=[{"k": "multchart", "col": 12, "hit": [8, 12]}],
        support=_S(["Build 8 rows of 12 cubes, split at 10: 80 and 16."], ["Draw an area model 8 by 10 and 8 by 2."], "“12 is 10 and 2.”", [{"k": "array", "rows": 8, "cols": 12, "split": 10, "showTotal": True}])),
    _gd(intro="We find a distance.", steps=["Each hour: 4 km.", "3 hours: 4 + 4 + 4.", "12 km."], point="The same distance each hour, so we multiply: 3 × 4.", ell="Frame: “In 3 hours it goes ___ km.”",
        tier2="Jump in 4s on a number line.", watch="Writing 7 (4 + 3). Response: “4 km each hour, 3 times.”",
        tools=[{"k": "numberline", "from": 0, "to": 12, "step": 1, "labels": [0, 4, 8, 12], "jumps": [[0, 4, "1 h"], [4, 8, "2 h"], [8, 12, "3 h"]]}],
        support=_S(["Lay 3 strips of 4 cubes end to end: 12."], ["Draw 3 jumps of 4 on a number line."], "“3 lots of 4 km.”", [{"k": "barmodel", "mode": "equal", "groups": 3, "each": 4, "total": "?", "answer": 12, "unit": "km"}])),
    _gd(intro="We find the 3rd angle of a triangle.", steps=["50 + 60 = 110.", "180 − 110 = 70.", "Write 70°."], point="The 3 angles of a triangle make a straight line, 180°.",
        ell="Frame: “The 3rd angle is ___°.”", tier2="Use a bar of 180.", watch="Writing 110. Response: “Take it from 180.”",
        tools=[{"k": "barmodel", "mode": "partwhole", "whole": 180, "parts": [50, 60, "?"], "answer": 70}],
        support=_S(["Tear the 3 corners off a paper triangle. They make a straight line."], ["Draw a bar of 180: 50, 60, ?."], "“3 angles make 180°.”",
                   [{"k": "barmodel", "mode": "partwhole", "whole": 180, "parts": [50, 60, "?"], "answer": 70}, {"k": "angle", "deg": 70}])),
    _gd(intro="We write tenths as a decimal.", steps=["7 tenths: 7 in the tenths column.", "No ones: 0.", "Write 0.7."], point="The first place after the point is tenths.",
        ell="Frame: “7 tenths is 0.7.”", tier2="Use a place value chart.", watch="Writing 7.0 or 0.07. Response: “Tenths: first place after the point.”",
        tools=[{"k": "pvchart", "cols": ["O", "t"], "digits": "0.7"}],
        support=_S(["Shade 7 strips of a 10-strip decimal grid."], ["Put 7 counters in the tenths column."], "“Tenths come right after the point.”",
                   [{"k": "decimalgrid", "grid": 10, "shaded": 7}, {"k": "pvchart", "cols": ["O", "t"], "digits": "0.7"}])),
]

# the renderer shows a warm-up box note from L["warm4"][i]["guide"]
for w, g in zip(L["warm4"], L["warm4_guides"]): w["guide"] = g

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 5 CCSS: All four quadrants (negative coordinates) are Grade 6 (6.NS.C.6, 6.G.A.3); Grade 5 is the first quadrant (5.G.A.1)."
