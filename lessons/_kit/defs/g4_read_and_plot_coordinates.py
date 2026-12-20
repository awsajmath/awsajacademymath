"""G4 · Read and plot coordinates.
Sources: WRM Y5 Summer Block 2 (Position and direction) Step 1 teaching slides, worksheet, TA pre-teach, answers,
true or false and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn: first-quadrant grids 0 to 10
(x numbers blue, y numbers red), labeled points to read, grids to plot on, an orange across arrow and a green up
arrow, dashed read-off lines, and big landscape ( □ , □ ) boxes colored to match the axes."""
from lessons import choices, BOX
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
        dict(q=f'Complete.<p class="frame">1 whole = {BOX} eighths</p>', a="8", slide="1 whole = ___ eighths", strand="Fractions", when="last week"),
        dict(q=f'Find the total.<p class="frame">QR 25 + QR 50 = QR {BOX}</p>', a="QR 75", slide="QR 25 + QR 50 = QR ___",
             strand="Money", when="last month"),
        dict(q=f'Round 567 to the nearest 100.<p class="frame">567 is about {BOX}</p>', a="600", slide="Round 567 to the nearest 100.",
             strand="Place value", when="last term"),
    ],
    prereq=[
        dict(q=f'Circle the origin.{choices(["(0, 0)", "(1, 1)"])}', a="(0, 0)", slide="Circle the origin: (0, 0) or (1, 1)."),
        dict(q=f'Write the y-coordinate of (5, 7).<div class="vis">{eqs("y = {B}", fs=40)}</div>', a="7", slide="Write the y-coordinate of (5, 7)."),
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
        dict(wide=True, prompt="Khawla reads point P. Is Khawla right? Write Yes or No.", svg=hstack(grid_plus(10, 10, cell=30, pts=[(5, 4, "P")], dash=[(5, 4)]),
                                                                     vstack(bubble("Khawla", "P is (4, 5)."), wline(["Yes or No:", None]), gap=20, center=False), gap=30),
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
        dict(stars=3, wide=True, multistep=False, prompt="A rectangle has vertices (2, 3), (9, 3) and (9, 6). Plot them. Find the 4th vertex.", svg=hstack(plotgrid(10, 10, cell=30), pbox(""), gap=30),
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
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes, easy to hard. 4 minutes. Rotate: multiply facts, fractions (eighths in 1 whole), money (QR), rounding to 100.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>The origin is (0, 0).</li><li>The y-coordinate of (5, 7) is 7.</li><li>6 across, 8 up: (6, 8).</li></ul>
<div class="dnm"><b>Gate:</b> if the order of the numbers is not secure, run the instructional assistant pre-teach: walk across, then up, on a floor grid.</div>""",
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
             stuck="Gate: if the order is mixed up, run the instructional assistant pre-teach on a floor grid first."),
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
        dict(intro="We check Khawla's reading.", point="P is 5 across, 4 up: (5, 4). Khawla wrote up first.", steps=["Follow the blue dashed line down: 5.", "Follow the red dashed line across: 4.", "Write No."],
             ell="Frame: “Khawla is not right because ___.”", tier2="Forced choice: “Is 5 across or up?”",
             watch="Agreeing with Khawla. Response: “Which axis first?”", tools=[{"k": "gridmap", "coords": True, "cols": 10, "rows": 10, "items": [[5, 4, "P"]], "start": [0, 0]}]),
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


# ---------- QA qw5 b06 (27 Nov): tools pre-loaded with each problem's numbers, Visual / concrete support cards,
# warm-up teacher notes (Tim's requests 1, 2, 3, 9). Steps written "1. .. 2. .." become a numbered list.
import re as _re
from lessons import _gd as _g26


def _steps_ol(h):
    def fix(m):
        t = m.group(1)
        if not t.startswith("1. "): return m.group(0)
        parts, pos, i = [], 3, 1
        while True:
            j = t.find(f" {i + 1}. ", pos)
            if j < 0: parts.append(t[pos:].strip()); break
            parts.append(t[pos:j].strip()); pos = j + len(f" {i + 1}. "); i += 1
        if len(parts) < 2: return m.group(0)
        return "<h4>How to do it</h4><ol>" + "".join(f"<li>{x}</li>" for x in parts) + "</ol>"
    return _re.sub(r"<h4>How to do it</h4><p>(.*?)</p>", fix, h, flags=_re.S)


def _sup(p, tools, concrete, visual, say, ideas=None):
    """Set this problem's tools (pre-loaded with its numbers; replaces a generic Tools row) and add its Visual /
    concrete support card."""
    g = _re.sub(r'<div class="gtools" data-tools="[^"]*"></div>', "", _steps_ol(p.get("guide", "")))
    ol = lambda v: [_re.sub(r"^\d+\.\s+", "", x) for x in v] if isinstance(v, list) else v    # the card numbers its lists
    p["guide"] = g + _g26(tools=tools, support=dict(concrete=ol(concrete), visual=ol(visual), say=say, ideas=ideas, tools=tools))


def _warm(L, guides):
    """Teacher notes for the 4 warm-up boxes (the sheet view reads each box's own guide)."""
    L["warm4_guides"] = guides
    guides = [_re.sub(r"<li>\d+\.\s+", "<li>", g) for g in guides]          # the lists number themselves
    L["warm4_guides"] = guides
    for w, g in zip(L["warm4"], guides): w["guide"] = g


def CG(pts, plot=False):
    return {"k": "coordgrid", "xmax": 10, "ymax": 10, "points": [list(p) for p in pts], **({"plot": True} if plot else {})}


def READ(p, pts, ask):
    """support for reading coordinates of labelled points."""
    _sup(p, [CG(pts)],
         ["1. Make a floor grid with tape (or use a geoboard).", "2. Start at the origin. Walk across the x-axis, then up.",
          f"3. Say the 2 numbers you walked: {ask}."],
         ["1. Trace with a finger from the point straight down to the x-axis: the first number.",
          "2. Trace straight across to the y-axis: the second number.", "3. Write (x, y)."],
         "“Across first, then up. The order matters: (2, 4) and (4, 2) are different points.”")


def PLOT(p, pts, ask):
    _sup(p, [CG(pts, plot=True)],
         ["1. Put a counter on the origin.", "2. Slide it across the x number, then up the y number.", f"3. Leave it there. Do the next one: {ask}."],
         ["1. Put a ruler standing up at the x number.", "2. Put a ruler lying across at the y number.", "3. Draw the cross where they meet."],
         "“A 0 means we do not move that way, so the point is on an axis.”")


_sup(L["prereq"][0], [CG([[0, 0, "O"], [1, 1, ""]])], ["1. Put your finger where the 2 axes meet.", "2. You have gone 0 across and 0 up: (0, 0)."],
     ["1. Draw an L for the axes.", "2. Dot the corner. Label it (0, 0)."], "“The origin is the start. We have not moved yet.”")
_sup(L["prereq"][1], [CG([[5, 7, ""]])], ["1. Walk 5 across and 7 up on a floor grid.", "2. The up number is the y-coordinate: 7."],
     ["1. Color the first number blue and the second red.", "2. The red number is y."], "“x comes first, y comes second.”")
_sup(L["prereq"][2], [CG([[6, 8, ""]], plot=True)], ["1. Move a counter 6 across, then 8 up.", "2. Write the across number first: (6, 8)."],
     ["1. Draw an orange arrow across 6, then a green arrow up 8.", "2. Write (6, 8)."], "“Across first, then up.”")
READ(L["ido"][0], [[2, 4, "A"]], "(2, 4)")
READ(L["ido"][1], [[4, 9, "A"], [9, 4, "B"]], "A is (4, 9), B is (9, 4)")
PLOT(L["ido"][2], [[2, 4, ""], [4, 2, ""], [5, 7, ""], [0, 6, ""], [9, 0, ""]], "(2, 4), (4, 2), (5, 7), (0, 6), (9, 0)")
_sup(L["wedo"][0], [CG([[2, 4, "A"], [5, 4, "B"], [7, 4, "?"], [9, 4, "?"]])],
     ["1. Lay a ruler across the grid at y = 4.", "2. Put counters on the ruler at any x: 7, 9.", "3. Read each: (7, 4), (9, 4)."],
     ["1. Draw the line through A and B.", "2. Mark 2 more points on it. Write them."], "“On this line every point is 4 up, so y is always 4.”")
READ(L["wedo"][1], [[2, 4, "A"], [2, 8, "B"]], "A (2, 4), B (2, 8)")
_sup(L["wedo"][2], [CG([[2, 3, "A"], [7, 3, "B"], [7, 7, "C"], [2, 7, "D"]], plot=True)],
     ["1. Put 2 rulers on a geoboard: one up from A, one across from C.", "2. The 4th vertex is where they cross: (2, 7)."],
     ["1. Draw the 2 sides you know: A to B, B to C.", "2. D is above A (x = 2) and level with C (y = 7)."], "“A rectangle has opposite sides the same, so D lines up with A and with C.”")
READ(L["wedo"][3], [[5, 4, "P"]], "(5, 4), not (4, 5)")
READ(L["youdo"][0], [[1, 7, "A"], [6, 9, "B"], [8, 2, "C"]], "A (1, 7), B (6, 9), C (8, 2)")
PLOT(L["youdo"][1], [[3, 8, "D"], [6, 2, "E"], [0, 4, "F"]], "D (3, 8), E (6, 2), F (0, 4)")
READ(L["youdo"][2], [[2, 7, "P"], [7, 2, "Q"]], "(7, 2) is Q")
_sup(L["youdo"][3], [CG([[1, 5, "A"], [4, 5, "B"], [6, 5, "?"], [9, 5, "?"]])],
     ["1. Lay a ruler along the line at y = 5.", "2. Put 2 counters on it. Read them: (6, 5), (9, 5)."],
     ["1. Mark 2 more points on the line.", "2. The second number is 5 every time."], "“A horizontal line keeps the same y-coordinate.”")
_sup(L["youdo"][4], [CG([[1, 2, ""], [3, 4, ""], [5, 6, ""], [7, 8, "?"]], plot=True)],
     ["1. Plot the 3 points with counters.", "2. From each one, move 2 across and 2 up to the next.", "3. Do it once more: (7, 8)."],
     ["1. Draw the line through the points.", "2. Make a table: x 1, 3, 5, 7 and y 2, 4, 6, 8."], "“x goes up by 2 and y goes up by 2 each time, so the next point is (7, 8).”")
_sup(L["youdo"][5], [CG([[1, 1, "A"], [5, 1, "B"], [5, 5, "C"], [1, 5, "D"]], plot=True)],
     ["1. Make the 3 vertices with pegs on a geoboard.", "2. Stretch a band to make a square: the 4th peg is (1, 5)."],
     ["1. Draw sides A to B and B to C: each 4 long.", "2. D is 4 up from A: (1, 5)."], "“A square has 4 equal sides, so D is 4 up from A.”")
_sup(L["youdo"][6], [CG([[2, 3, ""], [9, 3, ""], [9, 6, ""], [2, 6, "?"]], plot=True)],
     ["1. Plot the 3 vertices with counters.", "2. Lay a ruler up from (2, 3) and across from (9, 6).", "3. They meet at (2, 6)."],
     ["1. Draw the 2 sides you know.", "2. Same x as (2, 3), same y as (9, 6): (2, 6)."], "“Opposite sides of a rectangle line up.”")
_sup(L["youdo"][7], [CG([[1, 1, ""], [2, 2, ""], [3, 3, ""], [4, 4, ""]], plot=True)],
     ["1. Choose a number. Move a counter that many across and the same up.", "2. Do it for 4 numbers."],
     ["1. Plot (1, 1), (2, 2), (3, 3), (4, 4).", "2. Lay a ruler on them: a straight line from the origin."], "“Same across as up each time makes a straight diagonal line.”")
READ(L["exit"][0], [[6, 3, "A"]], "(6, 3)")
PLOT(L["exit"][1], [[0, 7, "B"]], "(0, 7)")

from lessons import _gd
_warm(L, [
    _gd(intro="In this box we multiply 8 × 7.", point="8 × 7 is 8 groups of 7: 5 × 7 = 35 and 3 × 7 = 21 make 56.",
        steps=["5 × 7 = 35.", "3 × 7 = 21.", "35 + 21 = 56."], ell="Frame: “8 times 7 is ___.”", tier2="Multiplication chart: column 8, down to row 7.",
        watch="Writing 54. Response: “Check 5 × 7 and 3 × 7.”", tools=[{"k": "multchart", "col": 8, "row": 7}],
        support=dict(concrete=["Make 8 rows of 7 counters.", "Split after 5 rows: 35 and 21."], visual=["Draw an 8 by 7 array split after 5 rows."],
                     say="“8 rows of 7 is 56.”", tools=[{"k": "array", "rows": 8, "cols": 7, "split": 5, "showTotal": True}])),
    _gd(intro="In this box we find the eighths in 1 whole.", point="The denominator 8 means 8 equal parts make 1 whole.",
        steps=["Look at a bar split into eighths.", "Count the parts: 8."], ell="Frame: “1 whole is ___ eighths.”", tier2="Fraction strips: lay eighths on the 1 whole strip.",
        watch="Writing 1. Response: “How many eighths fill the bar?”", tools=[{"k": "fractionbar", "den": 8, "shaded": 8}],
        support=dict(concrete=["Lay eighth strips on a 1 whole strip.", "Count them: 8."], visual=["Draw a bar. Split it into 8 equal parts.", "Shade all 8."],
                     say="“8 eighths fill 1 whole.”", tools=[{"k": "fractionbar", "den": 8, "shaded": 8}])),
    _gd(intro="In this box we add QR 25 and QR 50.", point="25 + 50: add the tens, 2 tens + 5 tens = 7 tens, then 5 ones: QR 75.",
        steps=["Add the tens: 20 + 50 = 70.", "Add the ones: 5.", "QR 75."], ell="Frame: “The total is QR ___.”", tier2="Play riyal notes.",
        watch="Writing QR 70. Response: “Did you add the 5?”", tools=[{"k": "coins", "bills": [10, 10, 5, 50], "total": False, "grade": 4}],
        support=dict(concrete=["Put out QR 10, QR 10, QR 5 and QR 50 notes.", "Count on from 50: 60, 70, 75."], visual=["Draw a bar: 25 and 50. The whole is 75."],
                     say="“We count on from the bigger amount.”", tools=[{"k": "coins", "bills": [10, 10, 5, 50], "grade": 4}])),
    _gd(intro="In this box we round 567 to the nearest 100.", point="567 is between 500 and 600. It is past 550, the halfway point, so it rounds to 600.",
        steps=["Find the 2 hundreds: 500 and 600.", "Halfway is 550.", "567 is past 550: 600."], ell="Frame: “567 is closer to ___.”", tier2="A number line from 500 to 600.",
        watch="Writing 500. Response: “Is 567 before or after 550?”", tools=[{"k": "numberline", "from": 500, "to": 600, "step": 10, "labels": [500, 550, 600], "marks": [567]}],
        support=dict(concrete=["Put a counter at 567 on a 500 to 600 number line.", "Is it closer to 500 or 600?"], visual=["Draw a number line 500 to 600 with 550 in the middle.", "Mark 567."],
                     say="“567 is past halfway, so it is nearer 600.”", tools=[{"k": "numberline", "from": 500, "to": 600, "step": 10, "labels": [500, 550, 600], "marks": [567]}])),
])

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 4 CCSS: Coordinates are Grade 5 (5.G.A.1)."
