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
G = lambda **k: qgrid(5, cell=48, fs=30, **k)
CG = lambda pts: {"k": "grid", "cols": 10, "rows": 10}
NL = {"k": "numberline", "from": -6, "to": 6, "step": 1}

WARM4 = [
    calc("8 × 12 =", "96", "Multiply", "fluency"),
    Wm(wq("Line graph: the bike goes 4 km each hour. How far in 3 hours?", None, "{B} km"), "12", "4 km each hour, 3 hours = ___ km", "Statistics", "last week"),
    Wm(wq("A triangle has angles 50° and 60°. Find the 3rd angle.", None, "{B}°"), "70", "180 − 50 − 60 = ___", "Angles", "last month"),
    calc("4.5 × 10 =", "45", "Decimals", "last term"),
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
        dict(q=wq("Write the coordinates of A.", qgrid1(5, cell=40, pts={"A": (4, 2)}, fs=26), "({B}, {B})"), a="(4, 2)", slide="A = (___, ___)"),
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
        dict(prompt="Tiny says: “E is at (−2, 3).” Circle True or False.", svg=G(pts={"E": (3, -2)}), work=TF, a="False. E is at (3, −2). Across first."),
        dict(prompt="The point (−4, 5) is in which quadrant? Circle.", work=Q4, a="b) 2nd (x negative, y positive)"),
    ],
    youdo=[
        dict(stars=1, prompt="Write the coordinates of F.", svg=G(pts={"F": (-1, 3)}), work=XY, a="(−1, 3)"),
        dict(stars=1, prompt="Write the coordinates of H.", svg=G(pts={"H": (2, -5)}), work=XY, a="(2, −5)"),
        dict(stars=1, prompt="The point (−3, −2) is in which quadrant? Circle.", work=Q4, a="c) 3rd"),
        dict(stars=2, prompt="Plot J (−4, −4) and K (0, 3).", svg=G(write=True), work="", a="J: left 4, down 4. K: on the y axis, up 3."),
        dict(stars=2, prompt="Circle all the points in the 4th quadrant.", work=choices(["(3, −2)", "(−3, 2)", "(5, −1)", "(−1, −1)"]), a="(3, −2) and (5, −1)"),
        dict(stars=2, prompt="Write the coordinates of M and N.", svg=G(pts={"M": (-5, -2), "N": (4, 4)}), work=frs("M = ({B}, {B})", "N = ({B}, {B})"), a="M (−5, −2); N (4, 4)"),
        dict(stars=3, prompt="Plot A (−3, 2), B (3, 2), C (3, −2) and D (−3, −2). Join them in order. Name the shape.", svg=G(write=True),
             work=fr("It is a {B}."), a="rectangle"),
        dict(stars=3, prompt="Mo says: “R is at (4, −2).” Explain why Mo is wrong.", svg=G(pts={"R": (-2, 4)}),
             work=frs("x comes {B}. R is at ({B}, {B}).", ), a="first; (−2, 4)"),
    ],
    exit=[
        dict(wide=True, prompt="Write the coordinates of T.", svg=G(pts={"T": (-3, -4)}), work=XY, a="(−3, −4)"),
        dict(wide=True, prompt="The point (2, −6) is in which quadrant? Circle.", work=Q4, a="d) 4th"),
    ],
)
L["student_intro"] = "In this lesson we will read and plot points in all 4 quadrants. We go across first, then up or down."
finish_warm(L, WARM4, "Give a multiplication chart for box 1, a line graph for box 2, a bar of 180 for box 3 and a place value chart for box 4.")

L["guide_src"] = "Guide D · WRM Y6 · Summer · Block 2 · Step 2 · Read and plot points in four quadrants"
L["guide_url"] = "https://drive.google.com/file/d/14tAkx6ira2f66A4J4AFG1Tf2vdQsL20J/view"
L["guide"] = guide(
    one="A coordinate grid goes past 0 into 4 quadrants, so a point (x, y) can have negative numbers: “The x-coordinate is ___, the y-coordinate is ___, so the point is (__, __).”",
    dnm="x first (across), then y (up or down). Keep the minus sign: left of 0 and below 0 are negative.",
    model="A 4-quadrant grid with signed axes from −5 to 5; start at 0 every time.",
    avoid="Translations and reflections (later steps). Dropping the minus sign. Reading y before x.",
    strands=["multiply (fluency)", "statistics (last week)", "angles (last month)", "decimals (last term)"],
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
    wedo_watch=["<b>Agrees with Tiny:</b> “Which do we read first? Across: 3.”",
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
          "Walk a finger from 0.", "Writing (2, 3). Response: “Across first.”", say="“Start at 0. Across first.”", tools=[CG(0)]),
        N("In this problem x is negative.", "B is left of 0, so x is negative: (−4, 2).", ["Across: left 4: −4.", "Up: 2.", "Write (−4, 2)."], "Frame: “The x-coordinate is −4. The y-coordinate is 2.”",
          "Color the left part of the x axis red.", "Writing (4, 2). Response: “Left or right of 0?”", tools=[CG(0)]),
        N("In this problem both are negative.", "Left 2 and down 3: (−2, −3).", ["Left 2: −2.", "Down 3: −3.", "Write (−2, −3)."], "Frame: “The point is (−2, −3).”",
          "Red pen on the negative axes.", "Writing (−3, −2). Response: “Across first.”", tools=[CG(0)]),
    ],
    "wedo": [
        N("In this problem y is negative.", "Right 4, down 1: (4, −1).", ["Across: 4.", "Down: −1."], "Frame: “The point is (4, −1).”", "Walk from 0.",
          "Writing (4, 1). Response: “Up or down?”", tools=[CG(0)]),
        N("In this problem we plot points.", "P: right 2, down 4. Q: left 3, down 1.", ["Start at 0.", "Across first.", "Then up or down. Mark a cross."], "Frame: “For P I go right 2, down 4.”",
          "Plot with the grid tool first.", "Plotting Q at (−1, −3). Response: “x first.”", tools=[CG(0)]),
        N("In this problem we check Tiny.", "E is right 3 and down 2: (3, −2). Tiny read y first.", ["Across: 3.", "Down: 2.", "Circle False."], "Frame: “False. E is at (3, −2).”",
          "Walk from 0.", "Circling True. Response: “Which do we read first?”", tools=[CG(0)]),
        N("In this problem the signs tell the quadrant.", "x negative (left) and y positive (up): the 2nd quadrant.", ["x is −4: left.", "y is 5: up.", "Left and up: 2nd."],
          "Frame: “It is in the 2nd quadrant because x is negative and y is positive.”", "Point to the quadrants in order.", "Circling 4th. Response: “Left and up: which part?”", tools=[CG(0)]),
    ],
    "youdo": [
        N("In this problem we read a point.", "(−1, 3).", ["Left 1.", "Up 3."], "Frame: “F is (−1, 3).”", "Walk from 0.", "Writing (1, 3). Response: “Left of 0?”",
          tell="“Keep the minus sign.”", tools=[CG(0)]),
        N("In this problem we read a point.", "(2, −5).", ["Right 2.", "Down 5."], "Frame: “H is (2, −5).”", "Walk from 0.", "Writing (−5, 2). Response: “Across first.”",
          tell="“Across first.”", tools=[CG(0)]),
        N("In this problem we name a quadrant.", "Both negative: 3rd.", ["Left.", "Down.", "Circle 3rd."], "Frame: “Left and down: the 3rd quadrant.”", "Quadrant card.",
          "Circling 1st. Response: “Look at the signs.”", tell="“Look at both signs.”", tools=[CG(0)]),
        N("In this problem we plot points.", "J: left 4, down 4. K: x = 0, so on the y axis, up 3.", ["J: left 4, down 4.", "K: stay at 0, up 3."], "Frame: “K is on the y axis.”",
          "Grid tool.", "Plotting K at (3, 0). Response: “x is 0: do not move across.”", tell="“0 means do not move.”", tools=[CG(0)]),
        N("In this problem we circle all in the 4th quadrant.", "4th: x positive, y negative: (3, −2) and (5, −1).", ["Check each sign pair.", "+ then −.", "Circle 2."], "Frame: “(3, −2) and (5, −1).”",
          "Quadrant sign card.", "Circling (−1, −1). Response: “Is x positive?”", tell="“4th: right and down.”", tools=[CG(0)]),
        N("In this problem we read 2 points.", "M (−5, −2), N (4, 4).", ["M: left 5, down 2.", "N: right 4, up 4."], "Frame: “M is (−5, −2).”", "Walk from 0 each time.",
          "Swapping M's numbers. Response: “Across first.”", tell="“Start at 0 each time.”", tools=[CG(0)]),
        N("In this problem we plot a shape.", "The 4 points make a shape 6 wide and 4 tall with right angles: a rectangle.", ["Plot A, B, C, D.", "Join in order.", "Name it: rectangle."],
          "Frame: “It is a rectangle.”", "Grid tool first.", "Calling it a square. Response: “Count the sides: 6 and 4.”", tell="“Join in order: A, B, C, D, back to A.”",
          reveals="Plots in all quadrants. Skip if overloaded.", tools=[CG(0)]),
        N("In this problem Mo is wrong.", "Mo read y first; across first gives (−2, 4).", ["Across: left 2.", "Up 4.", "Write first, −2, 4."], "Frame: “x comes first. R is (−2, 4).”",
          "Walk from 0.", "Writing (4, −2). Response: “Which first?”", tell="“Across first.”", reveals="Explains the order. Skip if overloaded.", tools=[CG(0)]),
    ],
    "exit": [
        N("In this problem we read a point.", "(−3, −4).", ["Across, then down."], "Read the question aloud.", "Read aloud; no prompting.", "Missing a sign. Note it.",
          reveals="Reads with signs."),
        N("In this problem we name a quadrant.", "4th.", ["Signs."], "Read the question aloud.", "Read aloud.", "Circling 2nd. Note it.",
          reveals="Uses the signs."),
    ],
})
