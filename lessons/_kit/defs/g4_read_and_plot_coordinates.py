"""G4 · Read and plot coordinates.
Sources: WRM Y5 Summer Block 2 (Position and direction) Step 1 teaching slides, worksheet, TA pre-teach, answers,
true or false and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn: first-quadrant grids 0 to 10
(x numbers blue, y numbers red), labeled points to read, grids to plot on, an orange across arrow and a green up
arrow, dashed read-off lines, and big landscape ( □ , □ ) boxes colored to match the axes."""
from lessons import choices
from defs._yb13 import (given, grid_plus, plotgrid, pbox, pboxes, wline, eqs, bubble, hstack, vstack, finish,
                        sheet_guide, warm_guide, _gd)

GR = lambda n=10: {"k": "grid", "cols": n, "rows": n}
BLU, ORG, RED = "#8fc3ea", "#f6b26b", "#c0392b"

L = dict(
    id="G4_Read_and_plot_coordinates", warm_h=30, check_h=48,
    tools=["gridmap", "grid", "numberline", "multchart"],
    grade="Grade 4",
    title="Read and plot coordinates",
    ican="I can read and plot coordinates on a grid.",
    ccss="4.G.A.1, 5.G.A.1",
    wrm="WRM Year 5 · Summer Block 2 · Step 1",
    student_intro="In this lesson we will read and plot points on a grid.",
    warm4=[
        dict(q='<p class="big">8 × 7 =</p>', a="56", slide="8 × 7 = ___", strand="Multiply", when="fluency", calc=True),
        dict(q=f'Find the sum.<div class="vis">{eqs("3/8 + 2/8 = {B}", fs=40)}</div>', a="5/8", slide="3/8 + 2/8 = ___", strand="Fractions", when="last week"),
        dict(q=f'Find the total.<div class="vis">{eqs("QR 2.50 + QR 1.25 = QR {B}", fs=34)}</div>', a="QR 3.75", slide="QR 2.50 + QR 1.25 = ___",
             strand="Money", when="last month"),
        dict(q=f'Round 4,567 to the nearest 100.<div class="vis">{eqs("4,567 is about {B}", fs=38)}</div>', a="4,600", slide="Round 4,567 to the nearest 100.",
             strand="Place value", when="last term"),
    ],
    prereq=[
        dict(q=f'Where is the origin?{choices(["(0, 0)", "(1, 1)"])}', a="(0, 0)", slide="Where is the origin: (0, 0) or (1, 1)?"),
        dict(q=f'Write the y-coordinate of (5, 7).<div class="vis">{eqs("y = {B}", fs=40)}</div>', a="7", slide="What is the y-coordinate of (5, 7)?"),
        dict(q=f'Write the coordinates. 6 across, 8 up.<div class="vis">{pbox("", bh=60, fs=30)}</div>', a="(6, 8)", slide="6 across, 8 up: write the coordinates."),
    ],
    intro=dict(
        vocab=[("x-coordinate", "the first number: how far across"), ("y-coordinate", "the second number: how far up"),
               ("origin", "the point (0, 0), where the axes meet")],
        svg=hstack(grid_plus(6, 6, cell=40, trace=(2, 4), pts=[(2, 4, "A")]), pbox("A", x=2, y=4), gap=30),
        rule="Read and plot the same way: start at the origin, go across the x-axis, then up the y-axis. Write (x, y).",
        stem="The x-coordinate is ___. The y-coordinate is ___. The point is (___, ___).",
    ),
    ido=[
        dict(prompt="Write the coordinates of A.", svg=hstack(grid_plus(10, 10, cell=30, trace=(2, 4), pts=[(2, 4, "A")]), pbox("A"), gap=30), a="(2, 4)"),
        dict(prompt="Find the point at (4, 9). Write the coordinates of the other point.", svg=hstack(grid_plus(10, 10, cell=30, pts=[(4, 9, "A"), (9, 4, "B")]),
                                                                                                       vstack(wline(["(4, 9) is", None]), pbox("B"), gap=20, center=False), gap=30),
             a="(4, 9) is A. B is (9, 4)."),
        dict(wide=True, prompt="Plot the 5 points.", svg=hstack(plotgrid(10, 10, cell=30), given([("", 2, 4), ("", 4, 2), ("", 5, 7), ("", 0, 6), ("", 9, 0)], fs=34, gap=10), gap=30),
             a="(2, 4), (4, 2), (5, 7), (0, 6) on the y-axis, (9, 0) on the x-axis."),
    ],
    wedo=[
        dict(prompt="A and B have the same y-coordinate. Write 2 more points on this line.", svg=hstack(grid_plus(10, 10, cell=30, pts=[(2, 4, "A"), (5, 4, "B")], hline=4),
                                                                                                         pboxes(["", ""]), gap=30),
             a="Any (x, 4), for example (7, 4) and (9, 4)."),
        dict(prompt="A and B have the same x-coordinate. Write their coordinates.", svg=hstack(grid_plus(10, 10, cell=30, pts=[(2, 4, "A"), (2, 8, "B")], vline=2),
                                                                                              pboxes(["A", "B"]), gap=30),
             a="A (2, 4), B (2, 8). B is 4 more up."),
        dict(wide=True, prompt="3 points are vertices of a rectangle. Plot the 4th vertex. Write it.", svg=hstack(plotgrid(10, 10, cell=30, pts=[(2, 3, "A"), (7, 3, "B"), (7, 7, "C")]),
                                                                                                      pbox("D"), gap=30),
             a="D (2, 7)"),
        dict(wide=True, prompt="Tiny reads point P. Is Tiny right?", svg=hstack(grid_plus(10, 10, cell=30, pts=[(5, 4, "P")], dash=[(5, 4)]),
                                                                     vstack(bubble("Tiny", "P is (4, 5)."), wline(["Yes or No:", None]), gap=20, center=False), gap=30),
             a="No. P is (5, 4): 5 across, 4 up."),
    ],
    youdo=[
        dict(stars=1, prompt="Write the coordinates of A, B and C.", svg=hstack(grid_plus(10, 10, cell=30, pts=[(1, 7, "A"), (6, 9, "B"), (8, 2, "C")]),
                                                                              pboxes(["A", "B", "C"]), gap=30), a="A (1, 7), B (6, 9), C (8, 2)"),
        dict(stars=1, prompt="Plot the 3 points. Label them.", svg=hstack(plotgrid(10, 10, cell=30), given([("D", 3, 8), ("E", 6, 2), ("F", 0, 4)]), gap=30),
             a="D (3, 8), E (6, 2), F (0, 4) on the y-axis."),
        dict(stars=1, prompt="Find the point at (7, 2). Write its letter.", svg=hstack(grid_plus(10, 10, cell=30, pts=[(2, 7, "P"), (7, 2, "Q")]), wline(["Point", None]), gap=30),
             a="Q"),
        dict(stars=2, prompt="Write 2 more points on the line through A and B.", svg=hstack(grid_plus(10, 10, cell=30, pts=[(1, 5, "A"), (4, 5, "B")], lines=[([(0, 5), (10, 5)], False, "#999")]),
                                                                                         pboxes(["", ""]), gap=30),
             a="Any (x, 5), for example (6, 5) and (9, 5)."),
        dict(stars=2, prompt="Plot the 3 points. Join them. Write the next point.", svg=hstack(plotgrid(10, 10, cell=30), vstack(given([("", 1, 2), ("", 3, 4), ("", 5, 6)]), pbox("", bh=70, fs=34), gap=20, center=False), gap=30),
             a="A straight line. Next: (7, 8)."),
        dict(stars=2, prompt="3 vertices of a square are plotted. Plot the 4th vertex. Write it.", svg=hstack(plotgrid(10, 10, cell=30, pts=[(1, 1, "A"), (5, 1, "B"), (5, 5, "C")]), pbox("D"), gap=30),
             a="D (1, 5)"),
        dict(stars=3, prompt="A rectangle has vertices (2, 3), (9, 3) and (9, 6). Plot them. Find the 4th vertex.", svg=hstack(plotgrid(10, 10, cell=30), pbox(""), gap=30),
             a="(2, 6)"),
        dict(stars=3, prompt="Plot 4 points where x and y are the same. Write what you notice.", svg=hstack(plotgrid(10, 10, cell=30), pboxes(["", "", "", ""]), gap=30),
             a="For example (1, 1), (2, 2), (3, 3), (4, 4): they make a straight diagonal line from the origin."),
    ],
    exit=[
        dict(wide=True, prompt="Write the coordinates of A.", svg=hstack(grid_plus(10, 10, cell=30, pts=[(6, 3, "A")]), pbox("A"), gap=30), a="(6, 3)"),
        dict(wide=True, prompt="Plot (0, 7). Label it B.", svg=hstack(plotgrid(10, 10, cell=30), given([("B", 0, 7)]), gap=30), a="B on the y-axis at 7."),
    ],
)

L["guide_src"] = "Guide D · WRM Y5 · Summer · Block 2 · Step 1 · Read and plot coordinates"
L["guide_url"] = "https://drive.google.com/file/d/1CcyNCH9AWAyHZx4iUtWYexFN_BnbSjO6/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>Read and plot points the same way, across the x-axis first, then up the y-axis: “The x-coordinate is ___. The y-coordinate is ___. The point is (___, ___).”</p>
<div class="dnm"><b>Do not miss:</b> (4, 9) and (9, 4) are different points. Points with the same y-coordinate make a horizontal line; the same x-coordinate, a vertical line.</div>
<h4>Key model</h4><p>A 0 to 10 grid with blue x numbers and red y numbers, an orange arrow across, then a green arrow up.</p>
<h4>Avoid</h4><p>Other quadrants and negative numbers.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes, easy to hard. 4 minutes. Rotate: multiply facts, fractions, money, rounding.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>The origin is (0, 0).</li><li>The y-coordinate of (5, 7) is 7.</li><li>6 across, 8 up: (6, 8).</li></ul>
<div class="dnm"><b>Gate:</b> if the order of the numbers is not secure, run the TA pre-teach: walk across, then up, on a floor grid.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>x-coordinate</b> = the first number: how far across</li><li><b>y-coordinate</b> = the second number: how far up</li><li><b>origin</b> = the point (0, 0)</li></ul>
<h4>Teacher words</h4><ul><li>“Which axis do you look at first?”</li><li>“What is the same? What is different?”</li></ul>
<h4>Routine</h4><p>Finger on the origin, across, up, say the pair, write it (or plot it).</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Read A (2, 4).</li><li>(4, 9) versus (9, 4).</li><li>Plot 5 points, 2 of them on the axes.</li></ol>
<h4>Watch for</h4><ul><li><b>Up first:</b> “Across first.”</li><li><b>Points on an axis:</b> “0 means do not move that way.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>A reads or plots, B checks with a ruler; then swap.</p>
<h4>Watch for</h4><ul><li><b>Missing vertex:</b> “Which vertex has the same x? Which has the same y?”</li></ul>
<h4>If stuck</h4><p>Lay a ruler along the side of the rectangle to find the line the vertex is on.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Grids and rulers on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: read 3 points, plot 3 points, the square vertex. Leave the ★★★ problems for later.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>A (6, 3). Shows: reads across, then up.</li><li>B (0, 7). Shows: plots on an axis.</li></ul>
<h4>Show call</h4><p>Show (3, 6) plotted for (6, 3). “What went wrong?”</p>""",
    "Sheet": sheet_guide("“The x-coordinate is ___. The y-coordinate is ___.” “Points on a horizontal line have the same y-coordinate.”", "Grids with colored axes, rulers, sharp pencils."),
}
L["warm_guide"] = warm_guide(["multiply facts", "fractions", "money", "rounding"], "Give a multiplication chart for box 1 and fraction strips for box 2.")
L["learn_guide"] = _gd(
    intro="In this lesson we will read and plot points on a grid.",
    point="The pair (x, y) says across first, then up, so each pair names exactly one point. Reading and plotting are the same moves in the other direction.",
    ell="Pre-teach x-coordinate, y-coordinate, origin. Gesture across, then up. Frame: “The x-coordinate is ___. The y-coordinate is ___.”",
    student="“A is 2 across and 4 up. A is (2, 4).” Choral, partner, alone.",
    tier2="Use 2 rulers: one standing at the x number, one lying at the y number. The point is where they cross.",
    watch="Writing (y, x). Response: “Which axis did you look at first? x comes first.”")

finish(L, {
    "prereq": [
        dict(intro="We find the origin.", point="The origin is where the axes meet: (0, 0).", ell="Point to the corner. Say “origin”.", tier2="Put a counter on the origin.",
             watch="Choosing (1, 1). Response: “The axes start at 0.”"),
        dict(intro="We find the y-coordinate.", point="The second number is the y-coordinate: 7.", ell="Frame: “The y-coordinate is ___.”", tier2="Color the second number red.",
             watch="Writing 5. Response: “x first, then y.”"),
        dict(intro="We write the coordinates.", point="6 across, 8 up: (6, 8).", ell="Frame: “(___, ___).”", tier2="Write the across number in the blue box.",
             watch="Writing (8, 6). Response: “Across goes first.”", tools=[GR()],
             stuck="Gate: if the order is mixed up, run the TA pre-teach on a floor grid first."),
    ],
    "ido": [
        dict(intro="We read the coordinates of A.", point="2 across, 4 up: (2, 4).", steps=["Finger on the origin.", "Across to 2.", "Up to 4.", "Write (2, 4)."],
             say="“Which axis do you look at first?”", student="“The x-coordinate is 2. The y-coordinate is 4.”", ell="Trace the orange arrow, then the green arrow.",
             tier2="Rulers at x = 2 and y = 4.", watch="Writing (4, 2). Response: “Across first.”", tools=[{"k": "gridmap", "coords": True, "cols": 10, "rows": 10, "items": [[2, 4, "A"]], "start": [0, 0]}]),
        dict(intro="We find (4, 9) and read the other point.", point="A is (4, 9). B is (9, 4). Same numbers, different order, different points.", steps=["Go across 4, up 9: A.", "Read B: across 9, up 4.", "Write B (9, 4)."],
             say="“Same numbers. Why different points?”", student="“The order is different.”", ell="Frame: “(4, 9) is point ___.”",
             tier2="Trace both with 2 colors.", watch="Saying both are the same. Response: “Across 4 or across 9?”", tools=[{"k": "gridmap", "coords": True, "cols": 10, "rows": 10, "items": [[4, 9, "A"], [9, 4, "B"]], "start": [0, 0]}]),
        dict(intro="We plot 5 points.", point="Across, then up, for each point. (0, 6) is on the y-axis; (9, 0) is on the x-axis.", steps=["Read the x number: go across.", "Read the y number: go up.", "Draw a cross.", "Do the next point."],
             say="“0 across: stay on the y-axis.”", student="“(0, 6) is on the y-axis.”", ell="Frame: “I go across ___ and up ___.”",
             tier2="Tick each pair when plotted.", watch="Plotting (0, 6) at (6, 0). Response: “Did you move across?”", tools=[{"k": "gridmap", "coords": True, "cols": 10, "rows": 10, "toPlot": [[2, 4, ""], [4, 2, ""], [5, 7, ""], [0, 6, ""], [9, 0, ""]], "char": "none"}]),
    ],
    "wedo": [
        dict(intro="We find more points on a horizontal line.", point="A (2, 4) and B (5, 4) both have y = 4. Every point on this line is (x, 4).", steps=["Read A and B.", "What is the same? y = 4.", "Choose any x: (7, 4), (9, 4)."],
             say="“What is the same? What is different?”", ell="Frame: “The y-coordinate is always ___.”", tier2="Slide a finger along the dashed line.",
             watch="Writing (4, 7). Response: “y is the second number.”", tools=[{"k": "gridmap", "coords": True, "cols": 10, "rows": 10, "items": [[2, 4, "A"], [5, 4, "B"]], "start": [0, 0]}]),
        dict(intro="We read points on a vertical line.", point="A (2, 4), B (2, 8): the same x-coordinate. B is 4 more up.", steps=["Read A: (2, 4).", "Read B: (2, 8).", "Same x: a vertical line."],
             ell="Partners: A reads, B writes.", tier2="Trace the dashed line down to 2.",
             watch="Writing B (8, 2). Response: “Across first: 2.”", tools=[{"k": "gridmap", "coords": True, "cols": 10, "rows": 10, "items": [[2, 4, "A"], [2, 8, "B"]], "start": [0, 0]}]),
        dict(intro="We find the 4th vertex of a rectangle.", point="D is across from A and below C: x of A (2), y of C (7). D (2, 7).", steps=["D is above A: same x, 2.", "D is level with C: same y, 7.", "Plot and write (2, 7)."],
             say="“Which vertex has the same x? Which has the same y?”", ell="Frame: “D has the same x as ___.”", tier2="Lay rulers along the 2 sides to find where they meet.",
             watch="Writing (7, 2). Response: “Check: is D above A?”", tools=[{"k": "gridmap", "coords": True, "cols": 10, "rows": 10, "items": [[2, 3, "A"], [7, 3, "B"], [7, 7, "C"]], "char": "none"}]),
        dict(intro="We check Tiny's reading.", point="P is 5 across, 4 up: (5, 4). Tiny wrote up first.", steps=["Follow the blue dashed line down: 5.", "Follow the red dashed line across: 4.", "Write No."],
             ell="Frame: “Tiny is not right because ___.”", tier2="Forced choice: “Is 5 across or up?”",
             watch="Agreeing with Tiny. Response: “Which axis first?”", tools=[{"k": "gridmap", "coords": True, "cols": 10, "rows": 10, "items": [[5, 4, "P"]], "start": [0, 0]}]),
    ],
    "youdo": [
        dict(intro="Write the coordinates of A, B and C.", point="A (1, 7), B (6, 9), C (8, 2).", steps=["1. One point at a time.", "2. Across, then up.", "3. Write (x, y)."],
             tell="“Blue box: across. Red box: up.”", ell="Frame: “___ is at (___, ___).”", tier2="Cover the other points.",
             watch="Swapping the order. Response: “Across first.”", tools=[{"k": "gridmap", "coords": True, "cols": 10, "rows": 10, "items": [[1, 7, "A"], [6, 9, "B"], [8, 2, "C"]], "start": [0, 0]}]),
        dict(intro="Plot D, E and F.", point="D (3, 8), E (6, 2), F (0, 4) on the y-axis.", steps=["1. Go across the x number.", "2. Go up the y number.", "3. Cross and label."],
             tell="“A 0 means stay on the axis.”", ell="Frame: “I go across ___ and up ___.”", tier2="Use 2 rulers.",
             watch="Plotting F at (4, 0). Response: “0 across.”", tools=[{"k": "gridmap", "coords": True, "cols": 10, "rows": 10, "toPlot": [[3, 8, "D"], [6, 2, "E"], [0, 4, "F"]], "char": "none"}]),
        dict(intro="Find the point at (7, 2).", point="Q: 7 across, 2 up.", steps=["1. Go across 7.", "2. Go up 2.", "3. Write the letter."],
             tell="“P and Q use the same numbers. Check the order.”", ell="Frame: “(7, 2) is point ___.”", tier2="Trace with a finger.",
             watch="Choosing P. Response: “P is 2 across.”", tools=[{"k": "gridmap", "coords": True, "cols": 10, "rows": 10, "items": [[2, 7, "P"], [7, 2, "Q"]], "start": [0, 0]}]),
        dict(intro="Write 2 more points on the line.", point="A (1, 5) and B (4, 5) are on a horizontal line: every point is (x, 5).", steps=["1. Read A and B.", "2. Find what is the same: y = 5.", "3. Choose 2 more x numbers."],
             tell="“On a horizontal line the y-coordinate stays the same.”", ell="Frame: “(___, 5).”", tier2="Slide a ruler along the line.",
             watch="Writing (5, 6). Response: “Which number stays 5?”", tools=[{"k": "gridmap", "coords": True, "cols": 10, "rows": 10, "items": [[1, 5, "A"], [4, 5, "B"]], "start": [0, 0]}]),
        dict(intro="Plot, join and find the next point.", point="Each point is 2 across and 2 up from the last: next is (7, 8).", steps=["1. Plot (1, 2), (3, 4), (5, 6).", "2. Join them.", "3. Add 2 to x and 2 to y: (7, 8)."],
             tell="“Look at how x changes. Look at how y changes.”", ell="Frame: “x goes up by ___. y goes up by ___.”", tier2="Count the squares between points.",
             watch="Writing (6, 7). Response: “How much does x go up each time?”", tools=[{"k": "gridmap", "coords": True, "cols": 10, "rows": 10, "toPlot": [[1, 2, ""], [3, 4, ""], [5, 6, ""]], "char": "none"}]),
        dict(intro="Find the 4th vertex of the square.", point="D is above A and level with C: (1, 5).", steps=["1. D is above A: x = 1.", "2. D is level with C: y = 5.", "3. Plot and write (1, 5)."],
             tell="“Use the vertices next to the missing one.”", ell="Frame: “D has the same x as ___.”", tier2="Lay rulers along the sides.",
             watch="Writing (5, 1). Response: “Is that a new vertex?”", tools=[{"k": "gridmap", "coords": True, "cols": 10, "rows": 10, "items": [[1, 1, "A"], [5, 1, "B"], [5, 5, "C"]], "char": "none"}]),
        dict(intro="Find the 4th vertex of the rectangle.", point="(2, 3), (9, 3), (9, 6): the 4th is (2, 6).", steps=["1. Plot the 3 vertices.", "2. Same x as (2, 3); same y as (9, 6).", "3. Write (2, 6)."],
             tell="“Plot first. Then look.”", ell="Frame: “The 4th vertex is (___, ___).”", tier2="Draw the 2 sides you know with a ruler.",
             watch="Writing (9, 3) again. Response: “Which corner is empty?”", tools=[{"k": "gridmap", "coords": True, "cols": 10, "rows": 10, "char": "none"}], reveals="Uses same x and same y to find a vertex."),
        dict(intro="Plot points where x and y are the same.", point="(1, 1), (2, 2), (3, 3) ...: a straight diagonal line from the origin.", steps=["1. Choose a number. Use it twice.", "2. Plot 4 points.", "3. Say what you notice."],
             tell="“Both numbers are the same.”", ell="Frame: “I notice the points make a ___ line.”", tier2="Start with (1, 1), then (2, 2).",
             watch="Plotting (1, 2). Response: “x and y must be the same.”", tools=[{"k": "gridmap", "coords": True, "cols": 10, "rows": 10, "char": "none"}], reveals="Sees a pattern in coordinates."),
    ],
    "exit": [
        dict(intro="Write the coordinates of A.", point="(6, 3).", ell="Read aloud. Frame: “A is at (___, ___).”", tier2="Allow a ruler.",
             watch="Writing (3, 6). Response: “Across first.”", reveals="Reads coordinates in order.", tools=[{"k": "gridmap", "coords": True, "cols": 10, "rows": 10, "items": [[6, 3, "A"]], "start": [0, 0]}]),
        dict(intro="Plot (0, 7).", point="On the y-axis at 7.", ell="Frame: “0 across, ___ up.”", tier2="Point to the y-axis.",
             watch="Plotting (7, 0). Response: “0 across: stay on the y-axis.”", reveals="Plots on an axis.", tools=[{"k": "gridmap", "coords": True, "cols": 10, "rows": 10, "toPlot": [[0, 7, "B"]], "char": "none"}]),
    ],
})
