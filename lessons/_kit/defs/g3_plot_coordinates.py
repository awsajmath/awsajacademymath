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
        dict(q=f'Write &lt;, &gt; or =.<div class="vis">{eqs("1/4 {B} 1/8", fs=40)}</div>', a="&gt; (1/4 &gt; 1/8)", slide="Write <, > or =: 1/4 ___ 1/8", strand="Fractions", when="last month"),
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
        dict(prompt="Tiny plots (4, 3). Is Tiny right?", svg=hstack(grid_plus(6, 6, cell=40, shapes=[(3, 4, "cross", RED)]),
                                                                 vstack(bubble("Tiny", "This is (4, 3)."), wline(["Yes or No:", None]), gap=20), gap=30),
             a="No. Tiny went up 4 first. (4, 3) is 4 across, 3 up."),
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
        dict(stars=2, prompt="Tiny plots (4, 3). Find the mistake. Plot it the right way.", svg=hstack(plotgrid(6, 6, cell=40, shapes=[(3, 4, "cross", RED)]),
                                                                                                   bubble("Tiny", "This is (4, 3)."), gap=30),
             a="Tiny went up 4 first. The right point is 4 across, 3 up."),
        dict(stars=3, prompt="Plot (1, 1) and (1, 5). Join them. Draw a line next to it, the same way. Write 2 points on your line.",
             svg=hstack(plotgrid(6, 6, cell=40), pboxes(["", ""]), gap=30), a="For example (3, 1) and (3, 5): the x-coordinate stays the same."),
        dict(stars=3, prompt="Plot 3 points with x-coordinate 2. Write them.", svg=hstack(plotgrid(6, 6, cell=40), pboxes(["", "", ""], bh=70, fs=34), gap=30),
             a="For example (2, 1), (2, 3), (2, 5): they make a vertical line."),
    ],
    exit=[
        dict(wide=True, prompt="Plot (5, 2). Label it P.", svg=hstack(plotgrid(6, 6, cell=40), given([("P", 5, 2)]), gap=30), a="P at 5 across, 2 up."),
        dict(wide=True, prompt="Plot (0, 3). Label it Q.", svg=hstack(plotgrid(6, 6, cell=40), given([("Q", 0, 3)]), gap=30), a="Q on the y-axis at 3."),
    ],
)

L["guide_src"] = "Guide D · WRM Y4 · Summer · Block 6 · Step 2 · Plot coordinates"
L["guide_url"] = "https://drive.google.com/file/d/1qdbCzSPre9nk0YyYVup102NlqExa3Jz6/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>To plot a point, start at 0, go across the x-axis, then up the y-axis, and mark a cross: “To plot (___, ___), I go across ___ and up ___.”</p>
<div class="dnm"><b>Do not miss:</b> plot on the lines where they cross, not in the squares. (3, 4) and (4, 3) are different points.</div>
<h4>Key model</h4><p>A grid with blue x numbers and red y numbers, an orange arrow across, then a green arrow up.</p>
<h4>Avoid</h4><p>Negative numbers and other quadrants.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes, easy to hard. 4 minutes. Rotate: multiply facts, coordinates, fractions, rounding.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>The x-axis goes across the bottom.</li><li>Read (1, 2).</li><li>Read (3, 1).</li></ul>
<div class="dnm"><b>Gate:</b> if reading coordinates is not secure, go back to yesterday's routine: finger on 0, across, then up.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>plot</b> = mark a point on a grid</li><li><b>coordinates</b> = 2 numbers that tell where a point is</li><li><b>origin</b> = the point (0, 0)</li></ul>
<h4>Teacher words</h4><ul><li>“Start at the origin. Across first. Then up.”</li><li>“Put the cross where the lines meet.”</li></ul>
<h4>Routine</h4><p>Read the first number, move across, read the second number, move up, draw the cross, label it.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Plot (3, 7).</li><li>Tiny swaps the order.</li><li>3 points in a line: what do you notice?</li></ol>
<h4>Watch for</h4><ul><li><b>Up first:</b> “Across first, then up.”</li><li><b>Plotting in a square:</b> “On the lines.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>A reads the coordinates aloud, B moves a finger and plots; then swap.</p>
<h4>Watch for</h4><ul><li><b>Points on an axis:</b> “0 across means stay on the y-axis.”</li></ul>
<h4>If stuck</h4><p>Lay a ruler across, then up; plot where the ruler meets the line.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Grids and rulers on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: ★ plotting and Tiny's mistake. Leave the ★★★ pattern problems for later.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>P (5, 2). Shows: plots across, then up.</li><li>Q (0, 3). Shows: plots on an axis.</li></ul>
<h4>Show call</h4><p>Show a cross at (2, 5) for (5, 2). “What went wrong?”</p>""",
    "Sheet": sheet_guide("“To plot (___, ___), I go across ___ and up ___.” “The cross goes where the lines meet.”", "Grids with colored axes, rulers, a sharp pencil."),
}
L["warm_guide"] = warm_guide(["multiply facts", "coordinates", "fractions", "rounding"], "Give a multiplication chart for box 1, fraction strips for box 3 and a number line to 1,000 for box 4.")
L["learn_guide"] = _gd(
    intro="In this lesson we will plot points on a grid.",
    point="The first number tells how far across, the second how far up. The cross goes where those 2 lines meet, so each pair of numbers has exactly one place.",
    ell="Pre-teach plot, coordinates, origin. Gesture: hand across, then up, then a cross with 2 fingers. Frame: “To plot (___, ___), I go across ___ and up ___.”",
    student="“To plot (3, 4), I go across 3 and up 4.” Choral, partner, alone.",
    tier2="Use a ruler or 2 strips of paper: one along the x number, one along the y number; the cross goes where they meet.",
    watch="Going up first. Response: “Across first: along the corridor, then up the stairs.”")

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
        dict(intro="We check Tiny's point.", point="The cross is at 3 across, 4 up: (3, 4), not (4, 3). Tiny went up first.", steps=["Read the cross: 3 across, 4 up.", "Compare with (4, 3).", "Write No."],
             say="“Is the cross 4 across?”", student="“No. Tiny went up 4 first.”", ell="Frame: “Tiny is not right because ___.”",
             tier2="Plot (4, 3) next to Tiny's cross and compare.", watch="Saying Yes. Response: “Read the cross: across first.”", tools=[{"k": "gridmap", "coords": True, "cols": 6, "rows": 6, "items": [[3, 4, "cross"]], "start": [0, 0]}]),
        dict(intro="We plot 3 points and join them.", point="The points make a straight line: each one is 2 across and 2 down from the last. Next is (7, 2).",
             steps=["Plot D (1, 8).", "Plot E (3, 6).", "Plot F (5, 4).", "Join them with a ruler."],
             say="“What do you notice?”", student="“x goes up by 2. y goes down by 2.”", ell="Frame: “I notice ___.”",
             tier2="Plot one point at a time; tick each pair.", watch="Joining in the wrong order. Response: “Join D to E, then E to F.”", tools=[{"k": "gridmap", "coords": True, "cols": 8, "rows": 8, "toPlot": [[1, 8, "D"], [3, 6, "E"], [5, 4, "F"]], "char": "none"}]),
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
             tell="“Tick each pair when you plot it.”", ell="Frame: “To plot ___, I go across ___ and up ___.”", tier2="Cover the other pairs.",
             watch="Labels in the wrong place. Response: “Write the letter next to its cross.”", tools=[{"k": "gridmap", "coords": True, "cols": 8, "rows": 8, "toPlot": [[4, 4, "D"], [2, 3, "E"], [6, 5, "F"]], "char": "none"}]),
        dict(intro="Plot G, H and J.", point="G (0, 5) on the y-axis, H (9, 0) on the x-axis, J (7, 8).", steps=["1. G: 0 across, up 5.", "2. H: across 9, 0 up.", "3. J: across 7, up 8."],
             tell="“A 0 means do not move that way.”", ell="Frame: “G is on the ___-axis.”", tier2="Point to the axis first.",
             watch="Plotting H on the y-axis. Response: “0 up. Stay on the x-axis.”", tools=[{"k": "gridmap", "coords": True, "cols": 10, "rows": 10, "toPlot": [[0, 5, "G"], [9, 0, "H"], [7, 8, "J"]], "char": "none"}]),
        dict(intro="Plot X, Y and Z. Join them.", point="A straight line: each point is 1 across and 2 up from the last.", steps=["1. Plot X, Y, Z.", "2. Join them with a ruler.", "3. Say what you notice."],
             tell="“Use a ruler to join.”", ell="Frame: “x goes up by ___. y goes up by ___.”", tier2="Plot one point at a time.",
             watch="Not joining in order. Response: “X to Y, then Y to Z.”", tools=[{"k": "gridmap", "coords": True, "cols": 8, "rows": 8, "toPlot": [[1, 3, "X"], [2, 5, "Y"], [3, 7, "Z"]], "char": "none"}]),
        dict(intro="Find Tiny's mistake.", point="Tiny plotted (3, 4): up 4 first. (4, 3) is 4 across, 3 up.", steps=["1. Read Tiny's cross: (3, 4).", "2. Plot (4, 3): across 4, up 3.", "3. Say the mistake."],
             tell="“Look out: across comes first.”", ell="Frame: “Tiny went ___ first.”", tier2="Forced choice: “Is 4 across or up?”",
             watch="Copying Tiny's cross. Response: “Across 4 first.”", tools=[{"k": "gridmap", "coords": True, "cols": 6, "rows": 6, "items": [[3, 4, "cross"]], "char": "none"}], reveals="Explains the order of coordinates."),
        dict(intro="Draw a line next to the first line.", point="(1, 1) to (1, 5) is a vertical line. A line next to it keeps one x: for example (3, 1) and (3, 5).",
             steps=["1. Plot (1, 1) and (1, 5). Join them.", "2. Draw a line the same way, next to it.", "3. Write 2 points on your line."],
             tell="“On a vertical line, the x-coordinate stays the same.”", ell="Frame: “The x-coordinate is always ___.”", tier2="Count across 2 from each point first.",
             watch="A slanted line. Response: “Same way: straight up.”", tools=[{"k": "gridmap", "coords": True, "cols": 6, "rows": 6, "char": "none"}], reveals="Sees that a vertical line keeps the x-coordinate."),
        dict(intro="Plot 3 points with x-coordinate 2.", point="(2, 1), (2, 3), (2, 5): they make a vertical line.", steps=["1. Go across 2 each time.", "2. Choose 3 numbers for up.", "3. Plot and write each pair."],
             tell="“The first number is always 2.”", ell="Frame: “(2, ___).”", tier2="Draw a ruler line at x = 2 first.",
             watch="Writing (1, 2), (3, 2). Response: “x is the first number.”", tools=[{"k": "gridmap", "coords": True, "cols": 6, "rows": 6, "char": "none"}], reveals="Uses the x-coordinate to make a pattern."),
    ],
    "exit": [
        dict(intro="Plot (5, 2).", point="5 across, 2 up.", ell="Read aloud. Frame: “I go across ___ and up ___.”", tier2="Allow a ruler.",
             watch="Plotting (2, 5). Response: “Across first.”", reveals="Plots across, then up.", tools=[{"k": "gridmap", "coords": True, "cols": 6, "rows": 6, "toPlot": [[5, 2, "P"]], "char": "none"}]),
        dict(intro="Plot (0, 3).", point="On the y-axis at 3.", ell="Frame: “0 across. Up ___.”", tier2="Point to the y-axis.",
             watch="Plotting (3, 0). Response: “0 across.”", reveals="Plots on an axis.", tools=[{"k": "gridmap", "coords": True, "cols": 6, "rows": 6, "toPlot": [[0, 3, "Q"]], "char": "none"}]),
    ],
})
