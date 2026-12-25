"""G3 · Plot coordinates.
Sources: WRM Y4 Summer Block 6 (Position and direction) Step 2 teaching slides, worksheet, TA pre-teach, answers,
true or false and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn: first-quadrant grids to plot on
(x numbers blue, y numbers red), an orange across arrow and a green up arrow, crosses for plotted points, and big
landscape ( □ , □ ) boxes colored to match the axes."""
from lessons import choices
from defs._yb13 import (given, grid_plus, plotgrid, pbox, pboxes, wline, bubble, eqs, hstack, vstack, finish, sheet_guide,
                        warm_guide, _gd)

GR = lambda n=8: {"k": "grid", "cols": n, "rows": n}
RED = "#c0392b"

L = dict(
    id="G3_Plot_coordinates", warm_h=30, check_h=48,
    tools=["gridmap", "grid", "numberline", "counters"],
    grade="Grade 3",
    title="Plot coordinates",
    ican="I can plot a point on a grid from its coordinates.",
    ccss="5.G.A.1, 5.G.A.2",
    wrm="WRM Year 4 · Summer Block 6 · Step 2",
    student_intro="In this lesson we will plot points on a grid.",
    warm4=[
        dict(q='<p class="big">7 × 6 =</p>', a="42", slide="7 × 6 = ___", strand="Multiply", when="fluency", calc=True),
        dict(q=f'Write the x-coordinate of (3, 5).<div class="vis">{eqs("x = {B}", fs=40)}</div>', a="3", slide="What is the x-coordinate of (3, 5)?",
             strand="Position", when="last week"),
        dict(q='<p class="big">83 − 27 =</p>', a="56", slide="83 − 27 = ___", strand="Subtract", when="last month", calc=True),
        dict(q=f'Round 682 to the nearest 100.<div class="vis">{eqs("682 is about {B}", fs=40)}</div>', a="700", slide="Round 682 to the nearest 100.",
             strand="Place value", when="last term"),
    ],
    prereq=[
        dict(q=f'Where is the x-axis?{choices(["across the bottom", "up the side"])}', a="across the bottom", slide="Where is the x-axis: across the bottom or up the side?"),
        dict(q=f'Write the coordinates. A is 1 across and 2 up.<div class="vis">{pbox("A", bh=60, fs=30)}</div>', a="(1, 2)",
             slide="Write the coordinates of A (1 across, 2 up)."),
        dict(q=f'Write the coordinates. B is 3 across and 1 up.<div class="vis">{pbox("B", bh=60, fs=30)}</div>', a="(3, 1)",
             slide="Write the coordinates of B (3 across, 1 up)."),
    ],
    intro=dict(
        vocab=[("plot", "mark a point on a grid"), ("coordinates", "2 numbers that tell where a point is: (3, 4)"),
               ("origin", "the point (0, 0), where the axes meet")],
        svg=hstack(grid_plus(6, 6, cell=40, trace=(3, 4), shapes=[(3, 4, "cross", RED)]), pbox("", x=3, y=4), gap=30),
        rule="To plot (3, 4): start at 0. Go across 3. Go up 4. Draw a small cross. Label it.",
        stem="To plot (___, ___), I go across ___ and up ___.",
    ),
    ido=[
        dict(prompt="Plot (3, 7). Label it A.", svg=hstack(plotgrid(8, 8), given([("A", 3, 7)]), gap=30), a="A cross at 3 across, 7 up, labeled A."),
        dict(prompt="Rania plots (4, 3). Is Rania right?", svg=hstack(grid_plus(6, 6, cell=40, shapes=[(3, 4, "cross", RED)]),
                                                                 vstack(bubble("Rania", "This is (4, 3)."), wline(["Yes or No:", None]), gap=20), gap=30),
             a="No. Rania went up 4 first. (4, 3) is 4 across, 3 up."),
        dict(prompt="Plot (1, 8), (3, 6) and (5, 4). Join them.", svg=hstack(plotgrid(8, 8), given([("D", 1, 8), ("E", 3, 6), ("F", 5, 4)]), gap=24),
             a="The points make a straight line going down. Next: (7, 2)."),
    ],
    wedo=[
        dict(prompt="Plot (0, 5) and (5, 0). Label them G and H.", svg=hstack(plotgrid(6, 6, cell=40), given([("G", 0, 5), ("H", 5, 0)]), gap=30),
             a="G on the y-axis at 5. H on the x-axis at 5."),
        dict(prompt="Plot (1, 3), (2, 3), (3, 3) and (4, 3). Join them.", svg=hstack(plotgrid(6, 6, cell=40), given([("", 1, 3), ("", 2, 3), ("", 3, 3), ("", 4, 3)]), gap=30), a="A horizontal line. The y-coordinate is 3 every time."),
        dict(prompt="Sara and Omar talk about point P. Who is right?", svg=hstack(grid_plus(6, 6, cell=40, pts=[(1, 4, "P")]),
                                                                              vstack(bubble("Sara", "The x-coordinate is 4."), bubble("Omar", "The x-coordinate is 1."), wline([None, "is right."]), gap=10), gap=30),
             a="Omar. P is (1, 4): 1 across."),
        dict(prompt="Plot (3, 4) and (4, 3). Are they the same point?", svg=hstack(plotgrid(6, 6, cell=40), vstack(given([("", 3, 4), ("", 4, 3)]), wline(["Same?", None]), gap=20), gap=30),
             a="No. The order matters: (3, 4) and (4, 3) are different points."),
    ],
    youdo=[
        dict(stars=1, prompt="Plot (4, 2). Label it A.", svg=hstack(plotgrid(6, 6, cell=40), given([("A", 4, 2)]), gap=30), a="A at 4 across, 2 up."),
        dict(stars=1, prompt="Plot (3, 1) and (1, 3). Label them B and C.", svg=hstack(plotgrid(6, 6, cell=40), given([("B", 3, 1), ("C", 1, 3)]), gap=30),
             a="B at 3 across, 1 up. C at 1 across, 3 up."),
        dict(stars=1, prompt="Plot the 3 points. Label them.", svg=hstack(plotgrid(8, 8), given([("D", 4, 4), ("E", 2, 3), ("F", 6, 5)]), gap=30),
             a="D (4, 4), E (2, 3), F (6, 5) plotted and labeled."),
        dict(stars=2, prompt="Plot the 3 points. Label them.", svg=hstack(plotgrid(10, 10, cell=30), given([("G", 0, 5), ("H", 9, 0), ("J", 7, 8)]), gap=30),
             a="G on the y-axis at 5, H on the x-axis at 9, J (7, 8)."),
        dict(stars=2, prompt="Plot X, Y and Z. Join them.", svg=hstack(plotgrid(8, 8), given([("X", 1, 3), ("Y", 2, 5), ("Z", 3, 7)]), gap=30),
             a="A straight line. Each point is 1 across and 2 up from the last."),
        dict(stars=2, prompt="Tariq plots (4, 3). Find the mistake. Plot it the right way.", svg=hstack(plotgrid(6, 6, cell=40, shapes=[(3, 4, "cross", RED)]),
                                                                                                   bubble("Tariq", "This is (4, 3)."), gap=30),
             a="Tariq went up 4 first. The right point is 4 across, 3 up."),
        dict(stars=3, prompt="Plot (1, 1) and (1, 5). Join them. Draw a line next to it, the same way. Write 2 points on your line.",
             svg=hstack(plotgrid(6, 6, cell=40), pboxes(["", ""]), gap=30), a="For example (3, 1) and (3, 5): the x-coordinate stays the same."),
        dict(stars=3, prompt="Plot 3 points with x-coordinate 2. Write them.", svg=hstack(plotgrid(6, 6, cell=40), pboxes(["", "", ""], bh=70, fs=34), gap=30),
             a="For example (2, 1), (2, 3), (2, 5): they make a vertical line."),
    ],
    exit=[
        dict(prompt="Plot (5, 2). Label it P.", svg=hstack(plotgrid(6, 6, cell=40), given([("P", 5, 2)]), gap=30), a="P at 5 across, 2 up."),
        dict(prompt="Plot (0, 3). Label it Q.", svg=hstack(plotgrid(6, 6, cell=40), given([("Q", 0, 3)]), gap=30), a="Q on the y-axis at 3."),
    ],
)
# Extra Practice (Tim, 16 Dec): new problems that always go on the Extra Practice sheet
L["youdo"] += [
    dict(stars=1, extra=True, prompt="Plot (2, 5). Label it A.", svg=hstack(plotgrid(6, 6, cell=40), given([("A", 2, 5)]), gap=30), a="A at 2 across, 5 up."),
    dict(stars=1, extra=True, prompt="Plot (1, 4) and (5, 3). Label them B and C.", svg=hstack(plotgrid(6, 6, cell=40), given([("B", 1, 4), ("C", 5, 3)]), gap=30),
         a="B at 1 across, 4 up. C at 5 across, 3 up."),
    dict(stars=2, extra=True, prompt="Plot the 3 points. Label them.", svg=hstack(plotgrid(8, 8), given([("G", 0, 6), ("H", 7, 0), ("J", 5, 3)]), gap=30),
         a="G on the y-axis at 6, H on the x-axis at 7, J (5, 3)."),
    dict(stars=2, extra=True, prompt="Plot X, Y and Z. Join them.", svg=hstack(plotgrid(8, 8), given([("X", 1, 1), ("Y", 3, 2), ("Z", 5, 3)]), gap=30),
         a="A straight line. Each point is 2 across and 1 up from the last."),
    dict(stars=3, extra=True, prompt="Plot 3 points with y-coordinate 4. Write them.", svg=hstack(plotgrid(6, 6, cell=40), pboxes(["", "", ""], bh=70, fs=34), gap=30),
         a="For example (1, 4), (3, 4), (5, 4): they make a horizontal line."),
]

L["guide_src"] = "Guide D · WRM Y4 · Summer · Block 6 · Step 2 · Plot coordinates"
L["guide_url"] = "https://drive.google.com/file/d/1qdbCzSPre9nk0YyYVup102NlqExa3Jz6/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>To plot a point, start at 0, go across the x-axis, then up the y-axis, and mark a cross: “To plot (___, ___), I go across ___ and up ___.”</p>
<div class="dnm"><b>Do not miss:</b> plot on the lines where they cross, not in the squares. (3, 4) and (4, 3) are different points.</div>
<h4>Key model</h4><p>A grid with blue x numbers and red y numbers, an orange arrow across, then a green arrow up.</p>
<h4>Avoid</h4><p>Negative numbers and other quadrants.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes, easy to hard. 4 minutes. Rotate: multiply facts, coordinates, subtract, rounding.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>The x-axis goes across the bottom.</li><li>Read (1, 2).</li><li>Read (3, 1).</li></ul>
<div class="dnm"><b>Gate:</b> if reading coordinates is not secure, go back to yesterday's routine: finger on 0, across, then up.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>plot</b> = mark a point on a grid</li><li><b>coordinates</b> = 2 numbers that tell where a point is</li><li><b>origin</b> = the point (0, 0)</li></ul>
<h4>Teacher words</h4><ul><li>“Start at the origin. Across first. Then up.”</li><li>“Put the cross where the lines meet.”</li></ul>
<h4>Routine</h4><p>Read the first number, move across, read the second number, move up, draw the cross, label it.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Plot (3, 7).</li><li>Rania swaps the order.</li><li>3 points in a line: what do you notice?</li></ol>
<h4>Watch for</h4><ul><li><b>Up first:</b> “Across first, then up.”</li><li><b>Plotting in a square:</b> “On the lines.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>A reads the coordinates aloud, B moves a finger and plots; then swap.</p>
<h4>Watch for</h4><ul><li><b>Points on an axis:</b> “0 across means stay on the y-axis.”</li></ul>
<h4>If stuck</h4><p>Lay a ruler across, then up; plot where the ruler meets the line.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Grids and rulers on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: ★ plotting and Tariq's mistake. Leave the ★★★ pattern problems for later.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>P (5, 2). Shows: plots across, then up.</li><li>Q (0, 3). Shows: plots on an axis.</li></ul>
<h4>Show call</h4><p>Show a cross at (2, 5) for (5, 2). “What went wrong?”</p>""",
    "Sheet": sheet_guide("“To plot (___, ___), I go across ___ and up ___.” “The cross goes where the lines meet.”", "Grids with colored axes, rulers, a sharp pencil."),
}
L["warm_guide"] = warm_guide(["multiply facts", "coordinates", "subtract", "rounding"], "Give a multiplication chart for box 1 and a number line to 1,000 for box 4.")
L["learn_guide"] = _gd(
    intro="In this lesson we will plot points on a grid.",
    point="The first number tells how far across, the second how far up. The cross goes where those 2 lines meet, so each pair of numbers has exactly one place.",
    ell="Pre-teach plot, coordinates, origin. Gesture: hand across, then up, then a cross with 2 fingers. Frame: “To plot (___, ___), I go across ___ and up ___.”",
    student="“To plot (3, 4), I go across 3 and up 4.” Choral, partner, alone.",
    tier2="Use a ruler or 2 strips of paper: one along the x number, one along the y number; the cross goes where they meet.",
    watch="Going up first. Response: “Across first: along the hallway, then up the stairs.”")

finish(L, {
    "prereq": [
        dict(intro="We find the x-axis.", point="The x-axis is the number line across the bottom.", ell="Gesture: hand flat across.", tier2="Trace the bottom line with a finger.",
             watch="Choosing “up the side”. Response: “That is the y-axis. x goes across.”"),
        dict(intro="We read the coordinates of A.", point="1 across, 2 up: (1, 2).", ell="Frame: “A is at (___, ___).”", tier2="Finger on 0, across, then up.",
             watch="Writing (2, 1). Response: “Across first.”", tools=[GR(4)]),
        dict(intro="We read the coordinates of B.", point="3 across, 1 up: (3, 1).", ell="Frame: “B is at (___, ___).”", tier2="Slide a ruler across, then up.",
             watch="Writing (1, 3). Response: “Which number did you find first?”", tools=[GR(4)],
             stuck="Gate: if reading is not secure, practice reading 3 more points before plotting."),
    ],
    "ido": [
        dict(intro="We plot (3, 7).", point="3 across, 7 up. The cross goes where the 2 lines meet.", steps=["Start at 0.", "Go across to 3.", "Go up to 7.", "Draw a cross. Label it A."],
             say="“Across first: 3. Now up: 7.”", student="“To plot (3, 7), I go across 3 and up 7.”", ell="Trace across, then up, as you say each number.",
             tier2="2 rulers: one at x = 3, one at y = 7.", watch="Plotting (7, 3). Response: “Which number tells across?”", tools=[{"k": "gridmap", "coords": True, "cols": 8, "rows": 8, "toPlot": [[3, 7, "A"]], "char": "none"}]),
        dict(intro="We check Rania's point.", point="The cross is at 3 across, 4 up: (3, 4), not (4, 3). Rania went up first.", steps=["Read the cross: 3 across, 4 up.", "Compare with (4, 3).", "Write No."],
             say="“Is the cross 4 across?”", student="“No. Rania went up 4 first.”", ell="Frame: “Rania is not right because ___.”",
             tier2="Plot (4, 3) next to Rania's cross and compare.", watch="Saying Yes. Response: “Read the cross: across first.”", tools=[{"k": "gridmap", "coords": True, "cols": 6, "rows": 6, "items": [[3, 4, "cross"]], "start": [0, 0]}]),
        dict(intro="We plot 3 points and join them.", point="The points make a straight line: each one is 2 across and 2 down from the last. Next is (7, 2).",
             steps=["Plot D (1, 8).", "Plot E (3, 6).", "Plot F (5, 4).", "Join them with a ruler."],
             say="“What do you notice?”", student="“x goes up by 2. y goes down by 2.”", ell="Frame: “I notice ___.”",
             tier2="Plot one point at a time; check off each pair.", watch="Joining in the wrong order. Response: “Join D to E, then E to F.”", tools=[{"k": "gridmap", "coords": True, "cols": 8, "rows": 8, "toPlot": [[1, 8, "D"], [3, 6, "E"], [5, 4, "F"]], "char": "none"}]),
    ],
    "wedo": [
        dict(intro="We plot points on the axes.", point="G (0, 5) is on the y-axis. H (5, 0) is on the x-axis.", steps=["G: 0 across, so stay on the y-axis. Go up 5.", "H: across 5, 0 up: stay on the x-axis."],
             ell="Partners: A reads, B plots.", tier2="Point to the axis first.",
             watch="Plotting G at (5, 0). Response: “0 across. Do not move across.”", tools=[{"k": "gridmap", "coords": True, "cols": 6, "rows": 6, "toPlot": [[0, 5, "G"], [5, 0, "H"]], "char": "none"}]),
        dict(intro="We plot 4 points and join them.", point="All have y = 3: they make a horizontal line.", steps=["Plot each point.", "Join them.", "What stays the same? y = 3."],
             say="“What changes? What stays the same?”", ell="Frame: “The ___-coordinate stays the same.”", tier2="Slide a ruler along y = 3.",
             watch="A diagonal line. Response: “Check each point: is it 3 up?”", tools=[{"k": "gridmap", "coords": True, "cols": 6, "rows": 6, "toPlot": [[1, 3, ""], [2, 3, ""], [3, 3, ""], [4, 3, ""]], "char": "none"}]),
        dict(intro="We check who is right.", point="P is 1 across, 4 up: (1, 4). The x-coordinate is 1. Omar is right.", steps=["Follow P down to the x-axis: 1.", "The x-coordinate is 1.", "Write Omar."],
             ell="Frame: “___ is right because ___.”", tier2="Trace down from P to the x-axis.",
             watch="Choosing Sara. Response: “4 is how far up. x is across.”", tools=[{"k": "gridmap", "coords": True, "cols": 6, "rows": 6, "items": [[1, 4, "P"]], "start": [0, 0]}]),
        dict(intro="We plot (3, 4) and (4, 3).", point="They are different points: the order matters.", steps=["Plot (3, 4).", "Plot (4, 3).", "Compare: 2 crosses. Write No."],
             ell="Frame: “They are not the same because ___.”", tier2="Use 2 colors.",
             watch="Plotting both at one cross. Response: “Across first for each one.”", tools=[{"k": "gridmap", "coords": True, "cols": 6, "rows": 6, "toPlot": [[3, 4, ""], [4, 3, ""]], "char": "none"}]),
    ],
    "youdo": [
        dict(intro="Plot (4, 2). Label it A.", point="4 across, 2 up.", steps=["1. Start at 0.", "2. Go across 4.", "3. Go up 2.", "4. Draw a cross. Write A."],
             tell="“Across first. The cross goes on the lines.”", ell="Frame: “I go across ___ and up ___.”", tier2="Use a ruler.",
             watch="Plotting (2, 4). Response: “Which number is across?”", tools=[{"k": "gridmap", "coords": True, "cols": 6, "rows": 6, "toPlot": [[4, 2, "A"]], "char": "none"}]),
        dict(intro="Plot B and C.", point="B (3, 1) and C (1, 3) are different points.", steps=["1. Plot B: across 3, up 1.", "2. Plot C: across 1, up 3.", "3. Label both."],
             tell="“Same numbers, different order: 2 different places.”", ell="Frame: “B is ___ across and ___ up.”", tier2="Use 2 colors.",
             watch="One cross for both. Response: “Do B, then C.”", tools=[{"k": "gridmap", "coords": True, "cols": 6, "rows": 6, "toPlot": [[3, 1, "B"], [1, 3, "C"]], "char": "none"}]),
        dict(intro="Plot D, E and F.", point="D (4, 4), E (2, 3), F (6, 5).", steps=["1. One point at a time.", "2. Across, then up.", "3. Label each cross."],
             tell="“Check off each pair when you plot it.”", ell="Frame: “To plot ___, I go across ___ and up ___.”", tier2="Cover the other pairs.",
             watch="Labels in the wrong place. Response: “Write the letter next to its cross.”", tools=[{"k": "gridmap", "coords": True, "cols": 8, "rows": 8, "toPlot": [[4, 4, "D"], [2, 3, "E"], [6, 5, "F"]], "char": "none"}]),
        dict(intro="Plot G, H and J.", point="G (0, 5) on the y-axis, H (9, 0) on the x-axis, J (7, 8).", steps=["1. G: 0 across, up 5.", "2. H: across 9, 0 up.", "3. J: across 7, up 8."],
             tell="“A 0 means do not move that way.”", ell="Frame: “G is on the ___-axis.”", tier2="Point to the axis first.",
             watch="Plotting H on the y-axis. Response: “0 up. Stay on the x-axis.”", tools=[{"k": "gridmap", "coords": True, "cols": 10, "rows": 10, "toPlot": [[0, 5, "G"], [9, 0, "H"], [7, 8, "J"]], "char": "none"}]),
        dict(intro="Plot X, Y and Z. Join them.", point="A straight line: each point is 1 across and 2 up from the last.", steps=["1. Plot X, Y, Z.", "2. Join them with a ruler.", "3. Say what you notice."],
             tell="“Use a ruler to join.”", ell="Frame: “x goes up by ___. y goes up by ___.”", tier2="Plot one point at a time.",
             watch="Not joining in order. Response: “X to Y, then Y to Z.”", tools=[{"k": "gridmap", "coords": True, "cols": 8, "rows": 8, "toPlot": [[1, 3, "X"], [2, 5, "Y"], [3, 7, "Z"]], "char": "none"}]),
        dict(intro="Find Tariq's mistake.", point="Tariq plotted (3, 4): up 4 first. (4, 3) is 4 across, 3 up.", steps=["1. Read Tariq's cross: (3, 4).", "2. Plot (4, 3): across 4, up 3.", "3. Say the mistake."],
             tell="“Look out: across comes first.”", ell="Frame: “Tariq went ___ first.”", tier2="Forced choice: “Is 4 across or up?”",
             watch="Copying Tariq's cross. Response: “Across 4 first.”", tools=[{"k": "gridmap", "coords": True, "cols": 6, "rows": 6, "items": [[3, 4, "cross"]], "char": "none"}], reveals="Explains the order of coordinates."),
        dict(intro="Draw a line next to the first line.", point="(1, 1) to (1, 5) is a vertical line. A line next to it keeps one x: for example (3, 1) and (3, 5).",
             steps=["1. Plot (1, 1) and (1, 5). Join them.", "2. Draw a line the same way, next to it.", "3. Write 2 points on your line."],
             tell="“On a vertical line, the x-coordinate stays the same.”", ell="Frame: “The x-coordinate is always ___.”", tier2="Count across 2 from each point first.",
             watch="A slanted line. Response: “Same way: straight up.”", tools=[{"k": "gridmap", "coords": True, "cols": 6, "rows": 6, "char": "none"}], reveals="Sees that a vertical line keeps the x-coordinate."),
        dict(intro="Plot 3 points with x-coordinate 2.", point="(2, 1), (2, 3), (2, 5): they make a vertical line.", steps=["1. Go across 2 each time.", "2. Choose 3 numbers for up.", "3. Plot and write each pair."],
             tell="“The first number is always 2.”", ell="Frame: “(2, ___).”", tier2="Draw a ruler line at x = 2 first.",
             watch="Writing (1, 2), (3, 2). Response: “x is the first number.”", tools=[{"k": "gridmap", "coords": True, "cols": 6, "rows": 6, "char": "none"}], reveals="Uses the x-coordinate to make a pattern."),
        dict(intro="Plot (2, 5). Label it A.", point="2 across, 5 up.", steps=["1. Start at 0.", "2. Go across 2.", "3. Go up 5.", "4. Draw a cross. Write A."],
             tell="“Across first. The cross goes on the lines.”", ell="Frame: “I go across ___ and up ___.”", tier2="Use a ruler.",
             watch="Plotting (5, 2). Response: “Which number is across?”", tools=[{"k": "gridmap", "coords": True, "cols": 6, "rows": 6, "toPlot": [[2, 5, "A"]], "char": "none"}]),
        dict(intro="Plot B and C.", point="B (1, 4) and C (5, 3).", steps=["1. Plot B: across 1, up 4.", "2. Plot C: across 5, up 3.", "3. Label both."],
             tell="“One point at a time. Across first.”", ell="Frame: “B is ___ across and ___ up.”", tier2="Use 2 colors.",
             watch="Plotting B at (4, 1). Response: “Across 1 first.”", tools=[{"k": "gridmap", "coords": True, "cols": 6, "rows": 6, "toPlot": [[1, 4, "B"], [5, 3, "C"]], "char": "none"}]),
        dict(intro="Plot G, H and J.", point="★★ G (0, 6) on the y-axis, H (7, 0) on the x-axis, J (5, 3).", steps=["1. G: 0 across, up 6.", "2. H: across 7, 0 up.", "3. J: across 5, up 3."],
             tell="“A 0 means do not move that way.”", ell="Frame: “G is on the ___-axis.”", tier2="Point to the axis first.",
             watch="Plotting G on the x-axis. Response: “0 across. Stay on the y-axis.”", tools=[{"k": "gridmap", "coords": True, "cols": 8, "rows": 8, "toPlot": [[0, 6, "G"], [7, 0, "H"], [5, 3, "J"]], "char": "none"}]),
        dict(intro="Plot X, Y and Z. Join them.", point="★★ A straight line: each point is 2 across and 1 up from the last.", steps=["1. Plot X, Y, Z.", "2. Join them with a ruler.", "3. Say what you notice."],
             tell="“Use a ruler to join.”", ell="Frame: “x goes up by ___. y goes up by ___.”", tier2="Plot one point at a time.",
             watch="Plotting Y at (2, 3). Response: “Across 3 first.”", tools=[{"k": "gridmap", "coords": True, "cols": 8, "rows": 8, "toPlot": [[1, 1, "X"], [3, 2, "Y"], [5, 3, "Z"]], "char": "none"}]),
        dict(intro="Plot 3 points with y-coordinate 4.", point="★★★ (1, 4), (3, 4), (5, 4): they make a horizontal line.", steps=["1. Go up 4 each time.", "2. Choose 3 numbers for across.", "3. Plot and write each pair."],
             tell="“The second number is always 4.”", ell="Frame: “(___, 4).”", tier2="Draw a ruler line at y = 4 first.",
             watch="Writing (4, 1), (4, 3). Response: “y is the second number.”", tools=[{"k": "gridmap", "coords": True, "cols": 6, "rows": 6, "char": "none"}], reveals="Uses the y-coordinate to make a pattern."),
    ],
    "exit": [
        dict(intro="Plot (5, 2).", point="5 across, 2 up.", ell="Read aloud. Frame: “I go across ___ and up ___.”", tier2="Allow a ruler.",
             watch="Plotting (2, 5). Response: “Across first.”", reveals="Plots across, then up.", tools=[{"k": "gridmap", "coords": True, "cols": 6, "rows": 6, "toPlot": [[5, 2, "P"]], "char": "none"}]),
        dict(intro="Plot (0, 3).", point="On the y-axis at 3.", ell="Frame: “0 across. Up ___.”", tier2="Point to the y-axis.",
             watch="Plotting (3, 0). Response: “0 across.”", reveals="Plots on an axis.", tools=[{"k": "gridmap", "coords": True, "cols": 6, "rows": 6, "toPlot": [[0, 3, "Q"]], "char": "none"}]),
    ],
})

# Visual / concrete support card for every problem (26 Nov), added to each problem's guide.
S = lambda concrete, visual, say, ideas, tools: _gd(support=dict(concrete=concrete, visual=visual, say=say, ideas=ideas, tools=tools))
GM = lambda n, pts, **k: dict({"k": "gridmap", "coords": True, "cols": n, "rows": n, "toPlot": [list(p) for p in pts], "char": "none"}, **k)
WALK = lambda x, y: [f"Make a floor grid with tape. Start at 0.", f"Walk across {x} lines, then up {y} lines.", "Put a counter where you stop."]
_SUP = {
    "prereq": [
        S(["Lay a ruler across the bottom of a grid: the x-axis.", "Stand a ruler up the side: the y-axis."], ["Color the x-axis blue and the y-axis red."], "“x goes across. y goes up.”", "x is a cross: x goes across.", [GR(4)]),
        S(WALK(1, 2), ["Draw an arrow across 1, then up 2.", "Write (1, 2)."], "“Across first, then up.”", "Say “hallway, then stairs”.", [GM(4, [(1, 2, "A")])]),
        S(WALK(3, 1), ["Draw an arrow across 3, then up 1.", "Write (3, 1)."], "“The across number is first.”", "Compare with (1, 3).", [GM(4, [(3, 1, "B")])]),
    ],
    "ido": [
        S(WALK(3, 7), ["Lay a ruler up from 3 and a ruler across from 7.", "The cross goes where they meet."], "“3 across, 7 up. The cross is on the lines.”", "Use a toy car: drive across, then up.", [GM(8, [(3, 7, "A")])]),
        S(["Put a counter on Rania's cross.", "Count across from 0: 3. Count up: 4.", "So it is (3, 4), not (4, 3)."], ["Draw the across arrow and the up arrow to the cross.", "Write the 2 numbers."], "“Rania went up first. Across comes first.”", "Plot (4, 3) next to it in another color.", [GM(6, [(3, 4, "T"), (4, 3, "")])]),
        S(["Put counters on (1, 8), (3, 6) and (5, 4).", "Lay a ruler on the counters: a straight line."], ["Plot the points.", "Join them with a ruler.", "Write the next point: (7, 2)."], "“Each time: 2 across and 2 down.”", "Plot D, then check E is 2 across and 2 down.", [GM(8, [(1, 8, "D"), (3, 6, "E"), (5, 4, "F")])]),
    ],
    "wedo": [
        S(["Floor grid: for G walk 0 across, then up 5.", "For H walk across 5, then 0 up."], ["Color the y-axis red. G sits on it.", "Color the x-axis blue. H sits on it."], "“0 means do not move that way.”", "Plot (0, 1) and (1, 0) first.", [GM(6, [(0, 5, "G"), (5, 0, "H")])]),
        S(["Put counters on the 4 points.", "Lay a ruler on them: it is flat."], ["Plot the 4 points.", "Join them.", "Circle the y-coordinates: all 3."], "“The up number stays 3, so the line is flat.”", "Plot (5, 3) too.", [GM(6, [(1, 3, ""), (2, 3, ""), (3, 3, ""), (4, 3, "")])]),
        S(["Put a counter on P.", "Slide it down to the x-axis: 1.", "Slide it across to the y-axis: 4."], ["Draw a line down from P to the x-axis.", "Read the number: 1."], "“The x-coordinate is how far across.”", "Say P as (1, 4).", [GM(6, [(1, 4, "P")])]),
        S(["Plot (3, 4) with a red counter.", "Plot (4, 3) with a blue counter.", "2 counters: 2 different points."], ["Plot both in 2 colors.", "Draw the arrows for each."], "“The order matters.”", "Walk both on a floor grid.", [GM(6, [(3, 4, ""), (4, 3, "")])]),
    ],
    "youdo": [
        S(WALK(4, 2), ["Draw an arrow across 4, then up 2.", "Draw the cross."], "“4 across, 2 up.”", "Use a ruler from 4 and from 2.", [GM(6, [(4, 2, "A")])]),
        S(["Plot B with a red counter: across 3, up 1.", "Plot C with a blue counter: across 1, up 3."], ["Draw the arrows for each point.", "Label B and C."], "“Same numbers, different order: 2 places.”", "Do B, check it, then C.", [GM(6, [(3, 1, "B"), (1, 3, "C")])]),
        S(["Put a counter on each point, one at a time.", "Check off each pair when it is plotted."], ["Draw the arrows for D, E and F."], "“Across first, every time.”", "Cover the other pairs with paper.", [GM(8, [(4, 4, "D"), (2, 3, "E"), (6, 5, "F")])]),
        S(["Floor grid: G walk 0 across, up 5.", "H: across 9, 0 up.", "J: across 7, up 8."], ["Color the axes.", "G is on the y-axis, H on the x-axis."], "“0 means do not move that way.”", "Plot J first: it is not on an axis.", [GM(10, [(0, 5, "G"), (9, 0, "H"), (7, 8, "J")])]),
        S(["Put counters on X, Y and Z.", "Lay a ruler on them."], ["Plot the points and join them.", "Draw the steps: 1 across, 2 up."], "“Each point is 1 across and 2 up from the last.”", "Plot the next point: (4, 9) is off the grid.", [GM(8, [(1, 3, "X"), (2, 5, "Y"), (3, 7, "Z")])]),
        S(["Put a counter on Tariq's cross: it is (3, 4).", "Walk the right way: across 4, up 3.", "Put a new counter there."], ["Draw the across arrow first, then up.", "Draw the right cross."], "“Across comes first.”", "Read Tariq's cross aloud: across ___, up ___.", [GM(6, [(4, 3, "")], items=[[3, 4, "cross"]])]),
        S(["Put counters on (1, 1) and (1, 5). Lay a ruler: a line straight up.", "Move the ruler across 2 squares.", "Read 2 points on it."], ["Draw the first line.", "Draw a line the same way next to it.", "Write 2 points."], "“A line straight up keeps the same x-coordinate.”", "Try x = 3: (3, 1) and (3, 5).", [GM(6, [(1, 1, ""), (1, 5, "")])]),
        S(["Lay a ruler straight up from 2 on the x-axis.", "Put 3 counters on the ruler line.", "Read each one: (2, ___)."], ["Draw a line up from x = 2.", "Mark 3 points on it.", "Write each pair."], "“The first number is always 2.”", "Choose the up numbers 1, 3, 5.", [GM(6, [(2, 1, ""), (2, 3, ""), (2, 5, "")])]),
        S(WALK(2, 5), ["Draw an arrow across 2, then up 5.", "Draw the cross."], "“2 across, 5 up.”", "Use a ruler from 2 and from 5.", [GM(6, [(2, 5, "A")])]),
        S(["Plot B with a red counter: across 1, up 4.", "Plot C with a blue counter: across 5, up 3."], ["Draw the arrows for each point.", "Label B and C."], "“Across first, then up.”", "Do B, check it, then C.", [GM(6, [(1, 4, "B"), (5, 3, "C")])]),
        S(["Floor grid: G walk 0 across, up 6.", "H: across 7, 0 up.", "J: across 5, up 3."], ["Color the axes.", "G is on the y-axis, H on the x-axis."], "“0 means do not move that way.”", "Plot J first: it is not on an axis.", [GM(8, [(0, 6, "G"), (7, 0, "H"), (5, 3, "J")])]),
        S(["Put counters on X, Y and Z.", "Lay a ruler on them."], ["Plot the points and join them.", "Draw the steps: 2 across, 1 up."], "“Each point is 2 across and 1 up from the last.”", "Plot the next point: (7, 4).", [GM(8, [(1, 1, "X"), (3, 2, "Y"), (5, 3, "Z")])]),
        S(["Lay a ruler across from 4 on the y-axis.", "Put 3 counters on the ruler line.", "Read each one: (___, 4)."], ["Draw a line across from y = 4.", "Mark 3 points on it.", "Write each pair."], "“The second number is always 4.”", "Choose the across numbers 1, 3, 5.", [GM(6, [(1, 4, ""), (3, 4, ""), (5, 4, "")])]),
    ],
    "exit": [
        S(WALK(5, 2), ["Draw the arrows: across 5, up 2."], "“Across first, then up.”", "Exit ticket: support only after the student tries alone.", [GM(6, [(5, 2, "P")])]),
        S(WALK(0, 3), ["Color the y-axis. Q is on it."], "“0 across: stay on the y-axis.”", "Exit ticket: support only after the student tries alone.", [GM(6, [(0, 3, "Q")])]),
    ],
}
for _sec, _ss in _SUP.items():
    assert len(_ss) == len(L[_sec]), _sec
    for _p, _s in zip(L[_sec], _ss):
        _p["guide"] = str(_p.get("guide", "")) + _s

# Warm-up teacher wording, tools and support for each of the 4 boxes (26 Nov).
L["warm4_guides"] = [
    _gd(intro="In this box we multiply 7 by 6.", steps=["Read 7 × 6.", "Use 5 × 6 = 30.", "Add 2 more 6s: 42."], point="7 × 6 is 7 groups of 6: 5 sixes and 2 more sixes.",
        ell="Frame: “7 × 6 = ___.”", tier2="Multiplication chart.", watch="Writing 13 (adds). Response: “7 groups of 6.”", tools=[{"k": "multchart", "hit": [7, 6]}, {"k": "array", "rows": 7, "cols": 6, "showTotal": True}],
        support=dict(concrete=["Make 7 rows of 6 counters.", "Count in 6s."], visual=["Draw 7 rows of 6 dots.", "Ring 5 rows: 30. 2 rows: 12."], say="“30 and 12 make 42.”", ideas="Double 7 × 3 = 21.", tools=[{"k": "array", "rows": 7, "cols": 6, "split": 3, "showTotal": True}])),
    _gd(intro="In this box we read the x-coordinate.", steps=["(3, 5): the first number is x.", "Write 3."], point="The first number tells how far across: that is the x-coordinate.",
        ell="Frame: “The x-coordinate is ___.”", tier2="A grid with the x-axis colored blue.", watch="Writing 5. Response: “x is the first number: across.”", tools=[{"k": "gridmap", "coords": True, "cols": 6, "rows": 6, "toPlot": [[3, 5, ""]], "char": "none"}],
        support=dict(concrete=["Walk (3, 5) on a floor grid: across 3, up 5.", "The across number is x."], visual=["Color the 3 blue and the 5 red.", "Blue goes with the x-axis."], say="“x is first: across.”", ideas="Ask for the y-coordinate too: 5.",
                     tools=[{"k": "gridmap", "coords": True, "cols": 6, "rows": 6, "toPlot": [[3, 5, ""]], "char": "none"}])),
    _gd(intro="In this box we subtract 27 from 83.", steps=["Ones: 3 − 7? Exchange 1 ten.", "13 − 7 = 6.", "7 tens − 2 tens = 5 tens: 56."], point="Not enough ones, so we exchange 1 ten for 10 ones.",
        ell="Frame: “83 − 27 = ___.”", tier2="Base 10 blocks.", watch="Writing 64 (7 − 3). Response: “Top number first: 3 − 7. Exchange.”", tools=[{"k": "column", "op": "-", "a": 83, "b": 27}],
        support=dict(concrete=["Make 83 with 8 tens and 3 ones.", "Exchange 1 ten for 10 ones.", "Take away 2 tens and 7 ones: 56."], visual=["Draw a number line.", "Jump back 20 from 83 to 63, then 7 to 56."], say="“We exchange a ten when we need more ones.”",
                     ideas="Check: 56 + 27 = 83.", tools=[{"k": "numberline", "from": 50, "to": 85, "step": 1, "labels": [50, 56, 63, 83], "jumps": [[83, 63, "−20"], [63, 56, "−7"]]}])),
    _gd(intro="In this box we round 682 to the nearest 100.", steps=["682 is between 600 and 700.", "Halfway is 650.", "682 is past 650: round up to 700."], point="682 is closer to 700 than to 600, so it rounds to 700.",
        ell="Frame: “682 is about ___.”", tier2="A number line 600 to 700.", watch="Writing 680 (nearest 10). Response: “Nearest 100: 600 or 700?”", tools=[{"k": "numberline", "from": 600, "to": 700, "step": 10, "marks": [650, 682]}],
        support=dict(concrete=["Make 682 with blocks: 6 hundreds, 8 tens, 2 ones.", "8 tens is more than 5 tens: round up."], visual=["Draw a number line 600 to 700.", "Mark 650 and 682."], say="“Look at the tens digit: 8 is 5 or more, so round up.”",
                     ideas="Round 618 too: 600.", tools=[{"k": "numberline", "from": 600, "to": 700, "step": 10, "marks": [650, 682]}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 3 CCSS: Plotting coordinates is Grade 5 (5.G.A.1-2)."

# Picture fixes G3 (pattern 7): these pictures are read or counted on paper, so they print large (defs/_pic_size.py).
from defs._pic_size import enlarge as _enlarge  # noqa: E402
_enlarge(L, [('ido', 0), ('ido', 1), ('ido', 2), ('wedo', 0), ('wedo', 1), ('wedo', 2), ('wedo', 3), ('youdo', 0), ('youdo', 1), ('youdo', 2), ('youdo', 3), ('youdo', 4), ('youdo', 5), ('youdo', 6), ('youdo', 7), ('youdo', 8), ('youdo', 9), ('youdo', 10), ('youdo', 11), ('youdo', 12), ('exit', 0), ('exit', 1)], 46, 150)
