"""G3 · Describe position using coordinates.
Sources: WRM Y4 Summer Block 6 (Position and direction) Step 1 teaching slides, worksheet, TA pre-teach, answers,
true or false and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn: first-quadrant grids with the
x-axis numbers in blue and the y-axis numbers in red, shapes and labeled points to read, an orange across arrow and a
green up arrow (across first, then up), dashed read-off lines, and ( □ , □ ) boxes colored to match the axes."""
import svg
from lessons import BOX, choices
frac_html = lambda n, d: f'<span class="sfrac"><span class="fn">{n}</span><span style="display:none">/</span><span class="fd">{d}</span></span>'
from defs._yb13 import pbox, pboxes, wline, vstack, grid_plus, pair, coord_boxes, bubble, eqs, hstack, finish, sheet_guide, warm_guide, _gd, T
from defs._g4_fractions_b import col
from defs._cc_b2 import nl_arrow

GR = lambda n=8: {"k": "grid", "cols": n, "rows": n}
ORG, BLU, GRN, PNK = "#f6b26b", "#8fc3ea", "#a8d98b", "#f2a7c3"


def three_lines():
    """3 lines labeled A (horizontal), B (vertical), C (diagonal)."""
    b = ('<line x1="20" y1="70" x2="150" y2="70" stroke="#2a5db0" stroke-width="6"/>' + T(85, 120, "A", 34)
         + '<line x1="230" y1="10" x2="230" y2="120" stroke="#2a5db0" stroke-width="6"/>' + T(262, 120, "B", 34)
         + '<line x1="310" y1="120" x2="410" y2="15" stroke="#2a5db0" stroke-width="6"/>' + T(400, 120, "C", 34))
    return svg._svg(430, 130, b)


SH = [(3, 2, "square", ORG), (5, 4, "hexagon", BLU), (1, 4, "star", GRN), (6, 1, "triangle", PNK)]

L = dict(
    id="G3_Describe_position_using_coordinates", warm_h=30, check_h=48,
    tools=["gridmap", "grid", "numberline", "counters"],
    grade="Grade 3",
    title="Describe position using coordinates",
    ican="I can read the coordinates of a point on a grid.",
    ccss="5.G.A.1",
    wrm="WRM Year 4 · Summer Block 6 · Step 1",
    student_intro="In this lesson we will use 2 numbers to say where a point is on a grid.",
    warm4=[
        dict(q='<p class="big">9 × 3 =</p>', a="27", slide="9 × 3 = ___", strand="Multiply", when="fluency", calc=True),
<<<<<<< HEAD
        dict(q=f'Complete.<div class="vis">{eqs("42 ÷ 6 = {B}", fs=40)}</div>', a="7", slide="42 ÷ 6 = ___", strand="Divide", when="last week"),
        dict(q=f'Write &lt;, &gt; or =.<div class="vis">{eqs("1/3 {B} 1/5", fs=44)}</div>', a="&gt; (1/3 &gt; 1/5)", slide="Write <, > or =: 1/3 ___ 1/5", strand="Fractions", when="last month"),
=======
        dict(q='<p class="big">62 − 28 =</p>', a="34", slide="62 − 28 = ___", strand="Subtract", when="last week", calc=True),
        dict(q=f'Write &lt;, &gt; or =.<p class="big">{frac_html(1, 3)} {BOX} {frac_html(1, 5)}</p>', a="> (1/3 > 1/5: thirds are bigger parts)", slide="Write <, > or =: 1/3 ___ 1/5", strand="Fractions", when="last month"),
>>>>>>> origin/qw4
        dict(q=f'Find the perimeter. The rectangle is 6 cm by 4 cm.<div class="vis">{eqs("{B} cm", fs=40)}</div>', a="20 cm",
             slide="Find the perimeter: a rectangle 6 cm by 4 cm.", strand="Measurement", when="last term"),
    ],
    prereq=[
        dict(q=f'Circle the horizontal line.<div class="vis">{three_lines()}</div>{choices(["A", "B", "C"])}', a="A", slide="Which line is horizontal: A, B or C?"),
        dict(q=f'Circle the vertical line.<div class="vis">{three_lines()}</div>{choices(["A", "B", "C"])}', a="B", slide="Which line is vertical: A, B or C?"),
        dict(q=f'Write the number at the arrow.<div class="vis">{nl_arrow(0, 8, 1, 5, unit=40)}</div><div class="vis">{eqs("{B}", fs=36)}</div>', a="5",
             slide="Which number is at the arrow? (0 to 8)"),
    ],
    intro=dict(
        vocab=[("coordinates", "2 numbers that tell where a point is: (4, 1)"), ("x-axis", "the number line across the bottom"),
               ("y-axis", "the number line up the side")],
        svg=hstack(grid_plus(6, 6, cell=40, shapes=[(4, 1, "triangle", PNK)], trace=(4, 1)), pbox(x=4, y=1), gap=30),
        rule="Go across the x-axis first. Then go up the y-axis. Write (across, up).",
        stem="The coordinates of the ___ are (___, ___).",
    ),
    ido=[
        dict(prompt="Write the coordinates of the triangle.", svg=hstack(grid_plus(6, 6, cell=34, shapes=[(4, 1, "triangle", PNK)], trace=(4, 1)), pbox(), gap=30),
             a="(4, 1)"),
        dict(prompt="Find 2 shapes with the same y-coordinate.", svg=hstack(grid_plus(8, 8, cell=36, shapes=SH, hline=4), vstack(wline(["the", None]), wline(["and the", None]), gap=16, center=False), gap=30), a="The star (1, 4) and the hexagon (5, 4)"),
        dict(prompt="Write the coordinates of the triangle.", svg=hstack(grid_plus(4, 4, cell=56, shapes=[(2, 0, "triangle", PNK)], trace=(2, 0)),
                                                                       vstack(bubble("Tiny", "We cannot write|the y-coordinate."), pbox(), gap=16), gap=24),
             a="(2, 0). The y-coordinate is 0."),
    ],
    wedo=[
        dict(prompt="Sara and Omar talk about the hexagon. Who is right?", svg=hstack(grid_plus(4, 4, cell=56, shapes=[(2, 3, "hexagon", BLU)], dash=[(2, 3)]),
                                                                                 vstack(bubble("Sara", "It is at (2, 3)."), bubble("Omar", "It is at (3, 2)."), wline([None, "is right."]), gap=10), gap=30), a="Sara: 2 across, 3 up."),
        dict(prompt="Write the coordinates of each point.", svg=hstack(grid_plus(8, 8, cell=34, pts=[(1, 6, "A"), (5, 4, "B"), (3, 0, "C")]), pboxes(["A", "B", "C"]), gap=30),
             a="A (1, 6), B (5, 4), C (3, 0)"),
        dict(prompt="Write the coordinates of the cross and the star.", svg=hstack(grid_plus(8, 8, cell=34, shapes=[(2, 6, "cross", "#c0392b"), (5, 4, "star", GRN)], dash=[(2, 6), (5, 4)]),
                                                                               pboxes(["cross", "star"]), gap=26),
             a="cross (2, 6), star (5, 4)"),
        dict(prompt="Write the coordinates of each vertex.", svg=hstack(grid_plus(8, 8, cell=34, polys=[([(4, 1), (2, 4), (4, 7), (6, 4)], BLU)],
                                                                                     pts=[(4, 1, "A"), (2, 4, "B"), (4, 7, "C"), (6, 4, "D")]), pboxes(["A", "B", "C", "D"]), gap=26),
             a="A (4, 1), B (2, 4), C (4, 7), D (6, 4)"),
    ],
    youdo=[
        dict(stars=1, prompt="Write the coordinates of the circle.", svg=hstack(grid_plus(6, 6, cell=42, shapes=[(3, 5, "circle", ORG)]), pbox(), gap=30), a="(3, 5)"),
        dict(stars=1, prompt="Write the coordinates of A and B.", svg=hstack(grid_plus(6, 6, cell=40, pts=[(2, 4, "A"), (5, 1, "B")]), pboxes(["A", "B"]), gap=30),
             a="A (2, 4), B (5, 1)"),
        dict(stars=1, prompt="Circle the right word. In (5, 2) the first number is the …", svg=pair("", 5, 2, fs=40, bw=60), work=choices(["x-coordinate", "y-coordinate"]),
             a="x-coordinate (5 across)"),
        dict(stars=2, prompt="Write the coordinates of each point.", svg=hstack(grid_plus(10, 10, cell=28, pts=[(6, 9, "A"), (2, 7, "B"), (2, 1, "C"), (8, 1, "D")]),
                                                                             pboxes(["A", "B", "C", "D"]), gap=26),
             a="A (6, 9), B (2, 7), C (2, 1), D (8, 1)"),
        dict(stars=2, prompt="Write the coordinates of G and H.", svg=hstack(grid_plus(6, 6, cell=40, pts=[(0, 5, "G"), (4, 0, "H")]), pboxes(["G", "H"]), gap=30),
             a="G (0, 5), H (4, 0)"),
        dict(stars=2, prompt="Write the coordinates of the square and the triangle.",
             svg=hstack(grid_plus(10, 10, cell=28, shapes=[(7, 9, "square", BLU), (3, 4, "triangle", ORG), (8, 1, "circle", GRN), (9, 6, "hexagon", PNK)]),
                        pboxes(["square", "triangle"]), gap=20),
             a="square (7, 9), triangle (3, 4)"),
        dict(stars=3, prompt="Sara and Omar talk about the star. Who is right?", svg=hstack(grid_plus(8, 8, cell=32, shapes=[(0, 8, "star", GRN)]),
                                                                                      vstack(bubble("Sara", "It is at (0, 8)."), bubble("Omar", "It is at (8, 0)."), wline([None, "is right."]), gap=10), gap=30), a="Sara: 0 across, 8 up."),
        dict(stars=3, prompt="Write the coordinates of the 3 vertices of the triangle.",
             svg=hstack(grid_plus(10, 10, cell=28, polys=[([(1, 6), (3, 9), (5, 6)], GRN), ([(4, 1), (8, 1), (8, 4), (4, 4)], "#f4a3a0")]),
                     pboxes(["", "", ""]), gap=30),
             a="(1, 6), (3, 9), (5, 6)"),
    ],
    exit=[
        dict(prompt="Write the coordinates of P.", svg=hstack(grid_plus(6, 6, cell=30, pts=[(5, 3, "P")]), pbox("P"), gap=40), a="(5, 3)"),
        dict(prompt="Find the point at (2, 4). Write its letter.", svg=hstack(grid_plus(6, 6, cell=30, pts=[(4, 2, "A"), (2, 4, "B")]), vstack(pbox(x=2, y=4), wline(["Point", None]), gap=20), gap=40), a="B"),
    ],
)

L["guide_src"] = "Guide D · WRM Y4 · Summer · Block 6 · Step 1 · Describe position using coordinates"
L["guide_url"] = "https://drive.google.com/file/d/14DQAWQZyP-o7jcGj_M3INjiHeZkDAbhL/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>2 numbers tell where a point is: go across the x-axis first, then up the y-axis: “The coordinates of the ___ are (___, ___).”</p>
<div class="dnm"><b>Do not miss:</b> the order matters: (2, 3) and (3, 2) are different points. A point on an axis has a 0: (2, 0).</div>
<h4>Key model</h4><p>A grid with blue x numbers and red y numbers; an orange arrow across, then a green arrow up.</p>
<h4>Avoid</h4><p>Plotting points (next step). Numbers in the spaces: we count the lines.</p>""",
<<<<<<< HEAD
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes, easy to hard. 4 minutes. Rotate: multiply facts, divide facts, fractions, perimeter.</p>""",
=======
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes, easy to hard. 4 minutes. Rotate: multiply facts, subtract, fractions, perimeter.</p>""",
>>>>>>> origin/qw4
    "Check": """<h4>Prerequisite check</h4><ul><li>Horizontal line.</li><li>Vertical line.</li><li>Read a number line.</li></ul>
<div class="dnm"><b>Gate:</b> if horizontal and vertical are not secure, use the TA pre-teach: arms out flat (horizontal), arms up (vertical).</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>coordinates</b> = 2 numbers that tell where a point is</li><li><b>x-axis</b> = the number line across the bottom</li><li><b>y-axis</b> = the number line up the side</li></ul>
<h4>Teacher words</h4><ul><li>“Along the corridor, then up the stairs.”</li><li>“Across first. How many across? Then how many up?”</li></ul>
<h4>Routine</h4><p>Finger on 0, move across, say the x number, move up, say the y number, write (x, y).</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>The triangle at (4, 1): across, then up.</li><li>Same y-coordinate: a horizontal line.</li><li>On the x-axis: (2, 0).</li></ol>
<h4>Watch for</h4><ul><li><b>Up first:</b> “Across first, then up.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>A moves a finger across, B says the numbers; then swap.</p>
<h4>Watch for</h4><ul><li><b>(3, 2) for (2, 3):</b> “Which number did you find first?”</li><li><b>Counting the squares, not the lines:</b> “The numbers are on the lines.”</li></ul>
<h4>If stuck</h4><p>Use the orange and green arrows: trace across, then up.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Rulers and grids on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: ★ problems and one ★★. Leave the ★★★ problems for later.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>P (5, 3). Shows: reads across, then up.</li><li>B is (2, 4). Shows: knows the order matters.</li></ul>
<h4>Show call</h4><p>Show A (4, 2) and B (2, 4). “Same numbers. Why are they different points?”</p>""",
    "Sheet": sheet_guide("“The coordinates of the ___ are (___, ___).” “Across first, then up.”", "Grids with colored axes, a ruler to slide across and up, a finger card with an arrow."),
}
<<<<<<< HEAD
L["warm_guide"] = warm_guide(["multiply facts", "divide facts", "fractions", "perimeter"], "Give a multiplication chart for boxes 1 and 2 and fraction strips for box 3.")
=======
L["warm_guide"] = warm_guide(["multiply facts", "subtract", "fractions", "perimeter"], "Give a multiplication chart for box 1, base 10 for box 2 and fraction strips for box 3.")
>>>>>>> origin/qw4
L["learn_guide"] = _gd(
    intro="In this lesson we will use 2 numbers to say where a point is on a grid.",
    point="Coordinates say across first, then up: (4, 1) is 4 across and 1 up. The order matters because (1, 4) is a different place.",
    ell="Pre-teach coordinates, x-axis, y-axis. Gesture: hand flat moving across, then up. Frame: “The coordinates of the ___ are (___, ___).”",
    student="“4 across, 1 up. The coordinates are (4, 1).” Choral, partner, alone.",
    tier2="Use a big floor grid or a ruler: slide along the x-axis, then up. Say each number as you stop.",
    watch="Going up first. Response: “Along the corridor, then up the stairs. Across first.”")

P = lambda x, y: {"k": "grid", "cols": 10, "rows": 10, "label": f"Grid: ({x}, {y})"}
finish(L, {
    "prereq": [
        dict(intro="In this problem we find the horizontal line.", point="Horizontal goes across, like the floor.", ell="Gesture: arm flat across. Say “horizontal”.",
             steps=["Look at each line.", "Which one goes straight across?", "Circle A."], tools=[{"k": "shapes2d", "shape": "rectangle", "show": ["sides"]}],
             tier2="Lay a pencil flat on the desk.", watch="Choosing C. Response: “Is it flat like the floor?”"),
        dict(intro="In this problem we find the vertical line.", point="Vertical goes straight up and down, like a wall.", ell="Gesture: arm straight up. Say “vertical”.",
             steps=["Look at each line.", "Which one goes straight up?", "Circle B."], tools=[{"k": "grid", "cols": 6, "rows": 6}],
             tier2="Hold a pencil straight up.", watch="Choosing C. Response: “Is it straight up, or slanted?”",
             stuck="Gate: if horizontal and vertical are mixed up, practice with arm gestures first."),
        dict(intro="In this problem we read a number line.", steps=["Put a finger on 0.", "Count the jumps to the arrow.", "Write 5."], point="Count the jumps from 0: the arrow is at 5.", ell="Frame: “The arrow is at ___.”", tier2="Count the jumps with a finger.",
             watch="Counting the tick at 0 as 1. Response: “Start at 0. Count the jumps.”", tools=[{"k": "numberline", "from": 0, "to": 8, "marks": [5]}]),
    ],
    "ido": [
        dict(intro="We find the coordinates of the triangle.", point="4 across, 1 up: (4, 1).", steps=["Finger on 0.", "Go across to 4.", "Go up to 1.", "Write (4, 1)."],
             say="“Across first. How many across? Now how many up?”", student="“4 across, 1 up. (4, 1).”", ell="Trace the orange arrow, then the green arrow.",
             tier2="Slide a ruler across, then up.", watch="Writing (1, 4). Response: “Which arrow did we follow first?”", tools=[{"k": "gridmap", "coords": True, "cols": 6, "rows": 6, "items": [[4, 1, "triangle"]], "start": [0, 0]}]),
        dict(intro="We find 2 shapes with the same y-coordinate.", point="The star (1, 4) and the hexagon (5, 4) are both 4 up, on the same horizontal line.",
             steps=["Read each shape's up number.", "Find 2 that are the same: 4.", "They sit on one horizontal line."],
             say="“Same y-coordinate: same height.”", student="“The star and the hexagon are both 4 up.”", ell="Frame: “The ___ and the ___ are both ___ up.”",
             tier2="Slide a ruler along the dashed line.", watch="Choosing the square and the triangle. Response: “Is the square 4 up?”", tools=[{"k": "gridmap", "coords": True, "cols": 8, "rows": 8, "items": [[3, 2, "square"], [5, 4, "hexagon"], [1, 4, "star"], [6, 1, "triangle"]], "start": [0, 0]}]),
        dict(intro="We find a point on the x-axis.", point="2 across, 0 up: (2, 0). 0 is a number, so we write it.", steps=["Go across to 2.", "Do not go up: 0.", "Write (2, 0)."],
             say="“How many up? 0. We write 0.”", student="“Tiny is not right. It is (2, 0).”", ell="Frame: “It is ___ up.”",
             tier2="Hold the ruler on the x-axis: no moving up.", watch="Writing (2) or (0, 2). Response: “We always write 2 numbers: across, then up.”", tools=[{"k": "gridmap", "coords": True, "cols": 4, "rows": 4, "items": [[2, 0, "triangle"]], "start": [0, 0]}]),
    ],
    "wedo": [
        dict(intro="We check who is right.", point="2 across, 3 up: (2, 3). Sara is right.", steps=["Trace across to 2.", "Trace up to 3.", "Write (2, 3). Circle Sara."],
             ell="Frame: “___ is right because ___.”", tier2="Follow the blue dashed line down to 2 first.",
             watch="Choosing Omar. Response: “Which number is on the x-axis?”", tools=[{"k": "gridmap", "coords": True, "cols": 4, "rows": 4, "items": [[2, 3, "hexagon"]], "start": [0, 0]}]),
        dict(intro="We write the coordinates of 3 points.", point="A (1, 6), B (5, 4), C (3, 0).", steps=["For each point: across, then up.", "C is on the x-axis: 0 up."],
             ell="Partners: A traces, B writes.", tier2="Do one point at a time; cover the others.",
             watch="Writing C (0, 3). Response: “C is 3 across and 0 up.”", tools=[{"k": "gridmap", "coords": True, "cols": 8, "rows": 8, "items": [[1, 6, "A"], [5, 4, "B"], [3, 0, "C"]], "start": [0, 0]}]),
        dict(intro="We read the cross and the star.", point="cross (2, 6), star (5, 4).", steps=["Follow the blue dashed line down: x.", "Follow the red dashed line across: y.", "Write (x, y)."],
             ell="Frame: “The coordinates of the ___ are (___, ___).”", tier2="Color the x box blue, the y box red.",
             watch="Writing (6, 2). Response: “Blue first: the x-axis.”", tools=[{"k": "gridmap", "coords": True, "cols": 8, "rows": 8, "items": [[2, 6, "cross"], [5, 4, "star"]], "start": [0, 0]}]),
        dict(intro="We write the coordinates of each vertex.", point="A (4, 1), B (2, 4), C (4, 7), D (6, 4).", steps=["Start with A.", "Across, then up, for each vertex.", "What do you notice? A and C have the same x; B and D have the same y."],
             say="“What do you notice?”", ell="Frame: “A and C both have x = ___.”", tier2="Tick each vertex when done.",
             watch="Mixing up the order. Response: “Across first every time.”", tools=[{"k": "gridmap", "coords": True, "cols": 8, "rows": 8, "items": [[4, 1, "A"], [2, 4, "B"], [4, 7, "C"], [6, 4, "D"]], "start": [0, 0]}]),
    ],
    "youdo": [
        dict(intro="Write the coordinates of the circle.", point="(3, 5).", steps=["1. Finger on 0.", "2. Go across to 3.", "3. Go up to 5.", "4. Write (3, 5)."],
             tell="“Across first, then up.”", ell="Frame: “The circle is at (___, ___).”", tier2="Slide a ruler across, then up.",
             watch="Writing (5, 3). Response: “Which number did you find first?”", tools=[{"k": "gridmap", "coords": True, "cols": 6, "rows": 6, "items": [[3, 5, "circle"]], "start": [0, 0]}]),
        dict(intro="Write the coordinates of A and B.", point="A (2, 4), B (5, 1).", steps=["1. Do A: across, then up.", "2. Do B: across, then up.", "3. Check the order."],
             tell="“The x box is blue. The y box is red.”", ell="Frame: “A is at (___, ___).”", tier2="Cover B while you do A.",
             watch="Writing A (4, 2). Response: “Go across first.”", tools=[{"k": "gridmap", "coords": True, "cols": 6, "rows": 6, "items": [[2, 4, "A"], [5, 1, "B"]], "start": [0, 0]}]),
        dict(intro="Circle the right word.", point="The first number is the x-coordinate: across.", steps=["1. Read (5, 2).", "2. The first number tells across.", "3. Circle x-coordinate."],
             tell="“x comes first, like in the alphabet: x, then y.”", ell="Point to the blue x box.", tier2="Forced choice: across or up?",
             watch="Circling y. Response: “Which way do we go first?”", tools=[{"k": "coordgrid", "xmax": 6, "ymax": 6, "points": [[5, 2, "(5, 2)"]]}]),
        dict(intro="Write the coordinates of 4 points.", point="A (6, 9), B (2, 7), C (2, 1), D (8, 1).", steps=["1. One point at a time.", "2. Across, then up.", "3. Tick each point when done."],
             tell="“B and C have the same x-coordinate. Check yours.”", ell="Frame: “___ is at (___, ___).”", tier2="Give a ruler to read across and up.",
             watch="Counting squares, not lines. Response: “The numbers are on the lines.”", tools=[{"k": "gridmap", "coords": True, "cols": 10, "rows": 10, "items": [[6, 9, "A"], [2, 7, "B"], [2, 1, "C"], [8, 1, "D"]], "start": [0, 0]}]),
        dict(intro="Write the coordinates of G and H.", point="G (0, 5), H (4, 0).", steps=["1. G is on the y-axis: 0 across.", "2. H is on the x-axis: 0 up.", "3. Write both numbers."],
             tell="“On an axis? One number is 0.”", ell="Frame: “G is 0 across and ___ up.”", tier2="Point to the axis the point sits on.",
             watch="Writing G (5, 0). Response: “Did you go across first?”", tools=[{"k": "gridmap", "coords": True, "cols": 6, "rows": 6, "items": [[0, 5, "G"], [4, 0, "H"]], "start": [0, 0]}]),
        dict(intro="Write the coordinates of the square and the triangle.", point="square (7, 9), triangle (3, 4).", steps=["1. Find the square. Across, then up.", "2. Find the triangle. Across, then up."],
             tell="“Look at the middle of the shape.”", ell="Frame: “The square is at (___, ___).”", tier2="Circle the 2 shapes first.",
             watch="Reading the circle instead. Response: “Find the square first.”", tools=[{"k": "gridmap", "coords": True, "cols": 10, "rows": 10, "items": [[7, 9, "square"], [3, 4, "triangle"], [8, 1, "circle"], [9, 6, "hexagon"]], "start": [0, 0]}]),
        dict(intro="Check who is right.", point="(0, 8): 0 across, 8 up. Sara is right.", steps=["1. The star is on the y-axis.", "2. 0 across, 8 up.", "3. Circle Sara."],
             tell="“Across first. Did you move across at all?”", ell="Frame: “___ is right because ___.”", tier2="Finger on 0: move across 0 steps, then up.",
             watch="Choosing Omar. Response: “(8, 0) is on the x-axis. Is the star there?”", tools=[{"k": "gridmap", "coords": True, "cols": 8, "rows": 8, "items": [[0, 8, "star"]], "start": [0, 0]}], reveals="Knows the order on the axes."),
        dict(intro="Write the coordinates of the triangle's vertices.", point="(1, 6), (3, 9), (5, 6).", steps=["1. Find the 3 corners of the triangle.", "2. Read each one: across, then up.", "3. Write all 3."],
             tell="“A vertex is a corner.”", ell="Frame: “A vertex is at (___, ___).”", tier2="Put a dot on each corner first.",
             watch="Reading the rectangle. Response: “Which shape has 3 vertices?”", tools=[{"k": "gridmap", "coords": True, "cols": 10, "rows": 10, "items": [[1, 6, ""], [3, 9, ""], [5, 6, ""], [4, 1, ""], [8, 1, ""], [8, 4, ""], [4, 4, ""]], "start": [0, 0]}], reveals="Reads vertices of a shape."),
    ],
    "exit": [
        dict(intro="Write the coordinates of P.", point="(5, 3).", ell="Read aloud. Frame: “P is at (___, ___).”", tier2="Allow a ruler.",
             watch="Writing (3, 5). Response: “Across first.”", reveals="Reads across, then up.", tools=[{"k": "gridmap", "coords": True, "cols": 6, "rows": 6, "items": [[5, 3, "P"]], "start": [0, 0]}]),
        dict(intro="Find the point at (2, 4).", point="B: 2 across, 4 up.", ell="Frame: “(2, 4) is point ___.”", tier2="Allow finger tracing.",
             watch="Choosing A. Response: “A is 4 across.”", reveals="Knows the order of coordinates matters.", tools=[{"k": "gridmap", "coords": True, "cols": 6, "rows": 6, "items": [[4, 2, "A"], [2, 4, "B"]], "start": [0, 0]}]),
    ],
})

# ---------- Visual / concrete support card for every problem (QA 27 Nov) ----------
S = lambda concrete, visual, say, ideas, tools: dict(concrete=concrete, visual=visual, say=say, ideas=ideas, tools=tools)
CG = lambda n, *pts: {"k": "coordgrid", "xmax": n, "ymax": n, "points": [list(p) for p in pts]}
RD = lambda x, y, what: S([f"Put a finger on 0.", f"Slide {x} lines across the x-axis.", f"Slide {y} lines up. You are on the {what}."],
                          ["Draw an orange arrow across to " + str(x) + ".", "Draw a green arrow up to " + str(y) + ".", f"Write ({x}, {y})."],
                          "“Across first, then up. Along the corridor, then up the stairs.”", "Use a ruler: slide it across, then up.", None)


def _rd(x, y, what, n, lab=""):
    s = RD(x, y, what)
    s["tools"] = [CG(n, [x, y, lab or what])]
    return s


_SUP = {
    "prereq": [
        S(["Lay a pencil flat on the desk: horizontal.", "Hold it straight up: vertical.", "Match line A to the flat pencil."], ["Draw the floor: a horizontal line.", "Draw a wall: a vertical line."],
          "“Horizontal is flat, like the floor.”", "Arms out flat: horizontal. Arms up: vertical.", [{"k": "grid", "cols": 6, "rows": 6}]),
        S(["Hold a pencil straight up: vertical.", "Match line B to the pencil.", "Line C leans: it is not vertical."], ["Draw a wall: a vertical line.", "Draw a slanted line next to it to compare."],
          "“Vertical goes straight up and down, like a wall.”", "Arms up: vertical.", [{"k": "grid", "cols": 6, "rows": 6}]),
        S(["Walk a floor number line from 0.", "Take 1 step for each jump.", "Stop at the arrow: 5 steps."], ["Draw a line 0 to 8.", "Draw a jump for each step to the arrow.", "Count the jumps: 5."],
          "“Start at 0. Count the jumps, not the marks.”", "Point to each number as you say it.", [{"k": "numberline", "from": 0, "to": 8, "marks": [5]}]),
    ],
    "ido": [
        _rd(4, 1, "triangle", 6),
        S(["Put a counter on each shape on a big grid.", "Lay a ruler across at 4 up.", "The star and the hexagon touch the ruler."], ["Draw a horizontal line at 4 up.", "Ring the shapes on the line."],
          "“Same y-coordinate means the same height.”", "Read the up number for each shape aloud first.", [CG(8, [3, 2, "square"], [5, 4, "hexagon"], [1, 4, "star"], [6, 1, "triangle"])]),
        S(["Put a finger on 0.", "Slide 2 lines across.", "Do not go up: 0 up. Write (2, 0)."], ["Draw an orange arrow across to 2.", "No green arrow: 0 up.", "Write (2, 0)."],
          "“0 is a number. We always write 2 numbers.”", "Ask: how many up? None. That is 0.", [CG(4, [2, 0, "triangle"])]),
    ],
    "wedo": [
        S(["Put a finger on 0.", "Slide 2 across, then 3 up: the hexagon.", "Try (3, 2): 3 across, 2 up. Not the hexagon."], ["Draw both routes: (2, 3) and (3, 2).", "Only one ends on the hexagon."],
          "“The order matters: (2, 3) and (3, 2) are different points.”", "Act it out on a floor grid.", [CG(4, [2, 3, "hexagon"], [3, 2, "?"])]),
        S(["Put a counter on A, B and C.", "For each: slide across, then up.", "C is on the x-axis: 0 up."], ["Draw the across and up arrows for each point.", "Write the pair under each."],
          "“Across, then up, for every point.”", "Do one point at a time. Cover the others.", [CG(8, [1, 6, "A"], [5, 4, "B"], [3, 0, "C"])]),
        S(["Follow the blue dashed line down to the x-axis: that is x.", "Follow the red dashed line across to the y-axis: that is y.", "Do the cross, then the star."], ["Color the x box blue and the y box red.", "Write (x, y) for each shape."],
          "“Blue first: the x-axis. Then red: the y-axis.”", "Say the pair aloud before writing it.", [CG(8, [2, 6, "cross"], [5, 4, "star"])]),
        S(["Put a counter on each vertex.", "Read each one: across, then up.", "Tick each vertex when done."], ["Draw the arrows for A.", "Write A, B, C, D with their pairs.", "Look: A and C have the same x."],
          "“A vertex is a corner. Read each corner the same way.”", "Do A with the student, then B alone.", [CG(8, [4, 1, "A"], [2, 4, "B"], [4, 7, "C"], [6, 4, "D"])]),
    ],
    "youdo": [
        _rd(3, 5, "circle", 6),
        S(["Put a counter on A, then on B.", "For each: slide across, then up.", "A: 2 across, 4 up. B: 5 across, 1 up."], ["Draw the across and up arrows for A, then B.", "Write each pair."],
          "“The x box is blue. The y box is red.”", "Cover B while you do A.", [CG(6, [2, 4, "A"], [5, 1, "B"])]),
        S(["Walk a floor grid: 5 steps across, then 2 steps up.", "The first number was the steps across."], ["Write (5, 2).", "Color the 5 blue: x. Color the 2 red: y."],
          "“x comes first, like in the alphabet: x, then y.”", "Ask: which way did we go first?", [CG(6, [5, 2, "(5, 2)"])]),
        S(["Put a counter on each point.", "Read each one: across, then up.", "Tick each point when done."], ["Draw the arrows for each point.", "Write the 4 pairs."],
          "“Count the lines, not the squares.”", "Do 2 points, then check, then the next 2.", [CG(10, [6, 9, "A"], [2, 7, "B"], [2, 1, "C"], [8, 1, "D"])]),
        S(["Put a counter on G: it is on the y-axis. 0 across.", "Put a counter on H: it is on the x-axis. 0 up."], ["Draw G: no across arrow, 5 up.", "Draw H: 4 across, no up arrow."],
          "“On an axis, one number is 0.”", "Point to the axis each point sits on.", [CG(6, [0, 5, "G"], [4, 0, "H"])]),
        S(["Put a counter on the square and on the triangle.", "Read each: across, then up."], ["Ring the 2 shapes first.", "Draw the arrows for each.", "Write the pairs."],
          "“Read the middle of the shape.”", "Cover the other shapes with paper.", [CG(10, [7, 9, "square"], [3, 4, "triangle"])]),
        S(["Put a finger on 0.", "Move 0 across. Go up 8: the star.", "(8, 0) is 8 across: not the star."], ["Draw both routes: (0, 8) and (8, 0).", "Only one ends on the star."],
          "“Across first. Did you move across at all? No: 0.”", "Act it out on a floor grid.", [CG(8, [0, 8, "star"], [8, 0, "?"])]),
        S(["Put a counter on each corner of the triangle.", "Read each corner: across, then up."], ["Put a dot on the 3 corners.", "Draw the arrows for each corner.", "Write the 3 pairs."],
          "“The triangle has 3 vertices. Read only those.”", "Cover the rectangle with paper.", [CG(10, [1, 6, ""], [3, 9, ""], [5, 6, ""])]),
    ],
    "exit": [
        _rd(5, 3, "point P", 6, "P"),
        S(["Put a finger on 0.", "Slide 2 across, then 4 up.", "Read the letter there: B."], ["Draw an orange arrow across to 2.", "Draw a green arrow up to 4."],
          "“Across first, then up.”", "Exit ticket: support only after the student tries alone.", [CG(6, [4, 2, "A"], [2, 4, "B"])]),
    ],
}
_SUP["exit"][0]["ideas"] = "Exit ticket: support only after the student tries alone."
for _sec, _ss in _SUP.items():
    assert len(_ss) == len(L[_sec]), _sec
    for _p, _s in zip(L[_sec], _ss):
        _p["guide"] = _p.get("guide", "") + _gd(support=_s)

# ---------- Warm-up teacher wording, tools and support for each of the 4 boxes (QA 27 Nov) ----------
L["warm4_guides"] = [
    _gd(intro="In this box we multiply 9 × 3.", steps=["9 × 3 is 9 groups of 3.", "Count in 3s 9 times.", "Write 27."],
        point="9 × 3 is 9 groups of 3. It is also 10 groups of 3 take away 1 group: 30 − 3 = 27.", ell="Frame: “9 × 3 = ___.”", tier2="Give a multiplication chart, 3s column.",
        watch="Writing 12 (9 + 3). Response: “× means groups of.”", tools=[{"k": "multchart", "col": 3, "hit": [9, 3]}, {"k": "equalgroups", "groups": 9, "each": 3, "total": 27}],
        support=dict(concrete=["Make 9 groups of 3 counters.", "Count in 3s: 3, 6 ... 27."], visual=["Draw 9 rows of 3 dots.", "Count in 3s."],
                     say="“10 threes is 30. 9 threes is 1 three less.”", ideas="Count in 3s on fingers.", tools=[{"k": "equalgroups", "groups": 9, "each": 3, "total": 27}])),
    _gd(intro="In this box we subtract 62 − 28.", steps=["Write 62 − 28 in columns.", "Ones: 2 − 8? Exchange 1 ten for 10 ones.", "12 − 8 = 4.", "5 tens − 2 tens = 3 tens: 34."],
        point="There are not enough ones, so we exchange 1 ten for 10 ones.", ell="Frame: “62 − 28 = ___.”", tier2="Give base 10 blocks to make 62.",
        watch="Writing 46 (8 − 2 in the ones). Response: “Top number first: 2 − 8. Exchange a ten.”", tools=[{"k": "column", "op": "−", "a": 62, "b": 28}],
        support=dict(concrete=["Make 62 with 6 tens and 2 ones.", "Exchange 1 ten for 10 ones.", "Take away 2 tens and 8 ones.", "Count what is left: 34."],
                     visual=["Draw a number line.", "Jump back 20 from 62 to 42.", "Jump back 8 from 42 to 34."], say="“We need 8 ones but have 2, so we exchange a ten.”",
                     ideas="Count on from 28 to 62 instead.", tools=[{"k": "numberline", "from": 30, "to": 65, "step": 5, "open": True, "jumps": [[62, 42, "−20"], [42, 34, "−8"]]}])),
    _gd(intro="In this box we compare 1 third and 1 fifth.", steps=["Both have 1 part.", "Thirds are bigger parts than fifths.", "Write >."],
        point="The whole is cut into fewer parts for thirds, so each third is bigger than each fifth.", ell="Frame: “1 third is greater than 1 fifth.”", tier2="Give fraction strips: thirds and fifths.",
        watch="Writing < because 5 > 3. Response: “More parts means smaller parts.”", tools=[{"k": "fractionbar", "den": 3, "shaded": 1}, {"k": "fractionbar", "den": 5, "shaded": 1}],
        support=dict(concrete=["Take a thirds strip and a fifths strip.", "Put 1 third on top of 1 fifth.", "The third is longer."], visual=["Draw 2 bars the same length.", "Cut one in 3 parts, one in 5 parts.", "Shade 1 part of each."],
                     say="“The same whole cut into more parts gives smaller parts.”", ideas="Share 1 cake with 3 friends, then with 5 friends.", tools=[{"k": "fractionbar", "den": 3, "shaded": 1}, {"k": "fractionbar", "den": 5, "shaded": 1}])),
    _gd(intro="In this box we find the perimeter of a rectangle.", steps=["The sides are 6, 4, 6, 4.", "6 + 4 = 10.", "Double it: 20 cm."],
        point="Perimeter is the distance all the way around, so we add all 4 sides.", ell="Frame: “The perimeter is ___ cm.”", tier2="Give grid paper to draw a 6 by 4 rectangle.",
        watch="Writing 10 (only 2 sides) or 24 (area). Response: “Trace all the way around. How many sides?”", tools=[{"k": "grid", "cols": 6, "rows": 4}],
        support=dict(concrete=["Make the rectangle with 2 straws of 6 cm and 2 straws of 4 cm.", "Lay the straws end to end on a ruler: 20 cm."],
                     visual=["Draw the rectangle on grid paper.", "Label all 4 sides.", "Add: 6 + 4 + 6 + 4."], say="“Go all the way around: add every side.”",
                     ideas="Walk around a rectangle on the floor and count steps.", tools=[{"k": "grid", "cols": 6, "rows": 4}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g
