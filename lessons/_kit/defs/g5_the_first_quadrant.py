"""G5 · The first quadrant.
Sources: WRM Y6 Summer Block 2 (Position and direction) Step 1 teaching slides, worksheet, TA pre-teach and TA worksheet,
true or false, and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn: big first-quadrant grids with
x (across) in blue and y (up) in red, an orange "across" arrow and a green "up" arrow from the origin, and
ordered-pair boxes (x box blue, y box red). Positive coordinates only (one quadrant)."""
from lessons import BOX, SBOX, yes_no, choices, _gd
from defs._yb09 import pairf
from defs._g5_coordinates import grid, sketch, pair, pair_list, hstack, vstack, text_lines, answer_line, big, axis_line, PT, GREEN, YC


def P(label=""):
    """an ordered pair to write in (HTML frame)."""
    lab = f'<b>{label}</b> ' if label else ''
    return f'<p class="frame">{lab}( {SBOX} , {SBOX} )</p>'


def RG(pts, pairs=(), write=False, mm=54, new=None, **k):
    """a big grid; the ordered pairs to write go below it as HTML frames (pairs: labels; new=(x, y) adds a 'New'
    pair with one value printed), so the problem fits half the page and the boxes keep the grade's size."""
    return big(grid(pts=pts, cell=30, write=write, **k), mm)


def RGW(pairs=(), new=None):
    """the frames for RG's pairs."""
    out = "".join(pairf(l) for l in pairs)
    if new:
        x, y = (SBOX if v is None else v for v in new)
        out += f'<p class="frame"><b>New</b> ( {x} , {y} )</p>'
    return out


def PL(*labels):
    """ordered pairs to write: one frame per label."""
    return "".join(pairf(l) for l in labels)


def plot_panel(names, extra=None):
    """the points to plot, listed beside a grid (big text)."""
    rows = [f"{n}  ({x}, {y})" for n, x, y in names]
    t = text_lines(rows, fs=30, gap=18)
    return vstack(t, extra, gap=26, center=False) if extra else t


def CG(pts=(), plot=False):
    """the coordinate-grid tool set up with this problem's points."""
    return {"k": "coordgrid", "xmax": 10, "ymax": 10, "points": [list(p[:3]) for p in pts], "plot": plot}


GRIDT = {"k": "grid", "cols": 10, "rows": 10}


def BLANK(mm=54):
    """a blank grid with axes but no numbers and no x / y labels: students label and number it (G test Q1)."""
    import re as _re
    return big(_re.sub(r'<text[^>]*>.*?</text>', '', grid(cell=30, write=True), flags=_re.S), mm)

L = dict(
    id="G5_The_first_quadrant", warm_h=30, check_h=48,
    tools=["coordgrid", "grid", "numberline", "counters", "timer"],
    grade="Grade 5",
    title="The first quadrant",
    ican="I can read and plot points (x, y) on a coordinate grid: across first, then up.",
    ccss="5.G.A.1, 5.G.A.2",
    wrm="WRM Year 6 · Summer Block 2 · Step 1",
    warm_domains=["Number", "Add", "Times", "Fractions"],
    warm=[
        dict(low=dict(q=f'Round to the nearest 10.<p class="big">3,462 → {BOX}</p>', a="3,460", slide="Round 3,462 to the nearest 10."),
             high=dict(q=f'Round to the nearest tenth.<p class="big">6.73 → {BOX}</p>', a="6.7", slide="Round 6.73 to the nearest tenth.")),
        dict(low=dict(q=f'<p class="big">6,400 + 2,550 = {BOX}</p>', a="8,950", slide="6,400 + 2,550 = ___"),
             high=dict(q=f'<p class="big">7,000 − 2,465 = {BOX}</p>', a="4,535", slide="7,000 − 2,465 = ___")),
        dict(low=dict(q=f'<p class="big">7 × 12 = {BOX}</p>', a="84", slide="7 × 12 = ___"),
             high=dict(q=f'<p class="big">3 × 245 = {BOX}</p>', a="735", slide="3 × 245 = ___")),
        dict(low=dict(q=f'<p class="big">¼ of 24 = {BOX}</p>', a="6", slide="¼ of 24 = ___"),
             high=dict(q=f'<p class="big">⅗ of 35 = {BOX}</p>', a="21", slide="⅗ of 35 = ___")),
    ],
    prereq=[
        dict(q=f'How far across is the dot?<div class="vis">{axis_line(6, 4)}</div><p class="big">{SBOX}</p>',
             a="4", slide="How far across from 0 is the dot?"),
        dict(q=f'Which axis goes up? Circle it.{choices(["x-axis", "y-axis"])}',
             a="the y-axis", slide="Which axis goes up: the x-axis or the y-axis?"),
        dict(q=f'Look at ( 5 , 7 ). Circle the first number.{choices([5, 7])}',
             a="5", slide="In (5, 7), which number comes first?"),
    ],
    intro=dict(
        vocab=[("axis", "a number line on the grid: x goes across, y goes up"),
               ("coordinates", "a pair of numbers (x, y) that tells where a point is"),
               ("origin", "(0, 0), where the two axes meet")],
        svg=hstack(grid(pts=[(6, 3, "P")], trace=(6, 3), cell=30), vstack(text_lines(["across 6", "up 3"], fs=28), pair("P", 6, 3), gap=20, center=False), gap=40),
        rule="Start at the origin (0, 0). Go across the x-axis first. Then go up the y-axis. Write (across, up).",
        stem="The x-coordinate is ___. The y-coordinate is ___. The point is (___, ___).",
    ),
    ido=[
        dict(prompt="Write the coordinates of point A. Go across first, then up.",
             svg=RG([(2, 4, "A")], trace=(2, 4)), work=RGW(("A",)), a="A (2, 4)",
             notes="SAY: 'Start at the origin. Go across, then up.' Trace the orange arrow: 'across 2'. Trace the green arrow: 'up 4'. Write (2, 4). SAY: 'The x-coordinate is 2. The y-coordinate is 4. The point is (2, 4).' Contrast: (4, 2) is a different point; put a finger on it."),
        dict(prompt="Write the coordinates of B and C. They are on an axis.",
             svg=RG([(0, 8, "B"), (9, 0, "C")]), work=RGW(("B", "C",)), a="B (0, 8); C (9, 0)",
             notes="ASK: 'How far across is B?' (It has not moved across: 0.) 'How far up?' (8). So (0, 8). C: across 9, not up at all: (9, 0). SAY: 'A point on the y-axis has x = 0. A point on the x-axis has y = 0.'"),
    ],
    wedo=[
        dict(prompt="Write the coordinates of each point.",
             svg=RG([(6, 8, "A", "#d62828"), (3, 4, "B", GREEN), (0, 3, "C", "#1f63c6")]),
             work=RGW(("A", "B", "C")), a="A (6, 8); B (3, 4); C (0, 3)",
             notes="Partner A traces across then up with a finger. Partner B says the stem: 'The x-coordinate is 6. The y-coordinate is 8. A is (6, 8).' Swap for each point. C is on the y-axis: x is 0."),
        dict(prompt="A is (1, 4). B is (5, 4). Write a new point on the same line.",
             svg=RG([(1, 4, "A"), (5, 4, "B")], hline=4), work=RGW(("New",)),
             a="A (1, 4), B (5, 4). Both have y = 4. Any point (x, 4), e.g. (8, 4).",
             notes="ASK: 'What is the same? What is different?' Same y (4): both are 4 up. Different x. SAY: 'Every point with y = 4 is on this orange line.' Students choose another point: (8, 4), (0, 4) ..."),
        dict(prompt="Label the x-axis, the y-axis and the origin. Number each axis 0 to 10. Plot A (7, 1), B (7, 4) and C (10, 1). Join them in order. Name the shape.",
             svg=BLANK(), work=f'<p class="frame">Shape: {BOX}</p>', a="Axes labeled x and y, origin (0, 0), numbered 0 to 10. A right triangle: A (7, 1), B (7, 4), C (10, 1).",
             notes="Partner A reads each pair. Partner B plots it. DO: For each point: finger on the origin, across 7, up 1, mark a dot, label A. Then B (7, 4), C (10, 1). Join A to B to C and back to A with a ruler. ASK: 'What shape? Look at the corner at A.' (A right angle: a right triangle.)"),
        dict(prompt="3 corners of a rectangle are plotted. Find the 4th corner.",
             svg=RG([(3, 5, ""), (9, 5, ""), (3, 1, "")], lines=[([(3, 1), (3, 5), (9, 5)], False, "#888")], write=True),
             work=RGW(("",)), a="(9, 1)",
             notes="ASK: 'Which corners are there?' (3, 5), (9, 5), (3, 1). 'The missing corner is below (9, 5), so it has the same x: 9. It is across from (3, 1), so it has the same y: 1.' Plot (9, 1) and join to check."),
    ],
    youdo=[
        dict(stars=1, prompt="Write the coordinates of A and B.",
             svg=RG([(4, 7, "A"), (8, 2, "B")]), work=RGW(("A", "B")), a="A (4, 7); B (8, 2)"),
        dict(stars=1, prompt="Plot and label P (3, 8), Q (6, 2) and R (5, 5).",
             svg=RG([], write=True), work="", a="P: across 3, up 8. Q: across 6, up 2. R: across 5, up 5."),
        dict(stars=1, prompt="These points are on an axis. Write their coordinates.",
             svg=RG([(0, 7, "D"), (5, 0, "E")]), work=RGW(("D", "E",)), a="D (0, 7); E (5, 0)"),
        dict(stars=2, prompt="Tariq says this point is (5, 2). Is Tariq correct? Circle.",
             svg=RG([(2, 5, "T")]), work=choices(["Yes", "No"]) + RGW(("T",)), a="No. T is (2, 5): across 2, then up 5."),
        dict(stars=2, prompt="(3, 6), (7, 3) and (7, 6) are 3 corners of a rectangle. Plot them. Find the 4th corner.",
             svg=RG([], write=True), work=RGW(("",)), a="(3, 3)"),
        dict(stars=2, prompt="J is (4, 2). K is (4, 7). Write a new point on the same line.",
             svg=RG([(4, 2, "J"), (4, 7, "K")], vline=4), work=RGW(("New",)),
             a="J (4, 2), K (4, 7). Both have x = 4. Any (4, y), e.g. (4, 9)."),
        dict(stars=3, prompt="(5, 2) and (5, 6) are 2 corners of a square. Find the other 2 corners.",
             svg=RG([(5, 2, ""), (5, 6, "")], lines=[([(5, 2), (5, 6)], False, "#888")], write=True),
             work=RGW(("", "")), a="(9, 2) and (9, 6), or (1, 2) and (1, 6)"),
        dict(stars=3, prompt="The grid is not drawn. 3 corners of a rectangle are shown. Find the red corner.",
             svg=big(sketch([(4, 6, "(4, 6)", PT, False), (12, 10, "(12, 10)", GREEN, False), (12, 6, "", YC, False)],
                        lines=[([(4, 6), (12, 6), (12, 10)], False, "#999")], w=360, h=300, xmax=15, ymax=13), 56),
             work=PL("red"), a="(12, 6): same x as (12, 10), same y as (4, 6)."),
    ],
    exit=[
        dict(wide=True, prompt="Write the coordinates of a point 3 across and 5 up.", work=f'<p class="frame">( {SBOX} , {SBOX} )</p>', a="(3, 5)"),
        dict(wide=True, prompt="A point is on the y-axis, 6 up. Write its coordinates.", work=f'<p class="frame">( {SBOX} , {SBOX} )</p>', a="(0, 6)"),
    ],
)

# ---------- Guide D (Y6 Sum B2 Step 1), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y6 · Summer · Block 2 · Step 1 · The first quadrant"
L["guide_url"] = "https://drive.google.com/file/d/11tLeu_xIDqJjLFUAiCwzIubSI8uh52tc/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>A point in the first quadrant is named by an ordered pair (x, y): read across the x-axis first, then up the y-axis.</p>
<div class="dnm"><b>Do not miss:</b> coordinates are ordered: x (across) first, then y (up). (2, 4) and (4, 2) are different points.</div>
<h4>Key model</h4><p>A big labeled grid. Trace from the origin: orange arrow across, green arrow up. x is blue, y is red.</p>
<h4>Avoid</h4><p>Letting students say y first; skipping the across-then-up trace. No negative coordinates or other quadrants this step.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Rotate: rules of divisibility (last week), multiply 4 digits by 1 digit (last month), place value of decimals (last term), times facts (fluency).</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Count across from 0 on a number line (4).</li><li>Name the axis that goes up (y-axis).</li><li>Order of a pair: in (5, 7) the first number is 5.</li></ul>
<div class="dnm"><b>Gate:</b> if students cannot say which axis comes first, stay here. Run the instructional assistant pre-teach: label the axes (“x is a cross, so it goes across”), then plot (5, 1) and (1, 5) so they see the order matters.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>axis</b> = a number line: x across, y up</li><li><b>coordinates</b> = a pair (x, y)</li><li><b>origin</b> = (0, 0), where the axes meet</li></ul>
<h4>Teacher words</h4><ul><li>“Start at the origin. Which way is x? Which way is y?”</li><li>“Across first, then up.”</li><li>“How far across? How far up? Say the pair.”</li><li>“This point is on the y-axis. What is its x-coordinate?”</li></ul>
<h4>Routine</h4><p>Start at 0, across (x), up (y), say (x, y), then write or plot. Rehearse: choral, partner, on your own.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Find the origin; name the axes: x across, y up.</li><li>Read a point: across first, then up; say (x, y).</li><li>Points on an axis have a 0.</li><li>In We Do, plot pairs and join them to make a shape.</li></ol>
<h4>Watch for</h4><ul><li><b>Reversing x and y:</b> “x first: across, then up.” Re-trace from 0.</li><li><b>Stuck on (0, 8):</b> “It has not moved across, so x is 0.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A traces across then up; partner B says the stem; swap. Stem: “The x-coordinate is ___. The y-coordinate is ___. The point is (___, ___).”</p>
<h4>Watch for</h4><ul><li><b>Counting squares, not lines:</b> “Start at 0. Count the lines across.”</li><li><b>“y = 4 is only one point”:</b> “Every point with y = 4 is on this line.”</li></ul>
<h4>If stuck</h4><p>Forced choice: “Is x 2 or 4?” Then ask “How do you know?”</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Students trace with a finger before writing. Pencil dots, then label.</p>
<h4>Skip if overloaded</h4><p>Protect: read and plot points across then up. Reduce or skip the ★★★ square and the no-grid rectangle until reading and plotting are secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>3 across and 5 up = (3, 5). Shows: order x then y.</li><li>On the y-axis, 6 up = (0, 6). Shows: 0 on an axis.</li></ul>
<h4>Show call</h4><p>“Joining (2, 2), (2, 6), (6, 6), (6, 2) makes a square. True or false? Plot and check.” (True: every side is 4 long.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: the 4 warm-up boxes and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone. More problems are on the Extra Practice sheet.</p>
<h4>Sentence stems</h4><p>“The x-coordinate is ___. The y-coordinate is ___. The point is (___, ___).” · “I go across first, then up.”</p><h4>Support</h4><p>Keep a large labeled grid and a counter on every table. x is blue, y is red everywhere.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    tier2="Read every box aloud. Allow a multiplication chart for box 2, and a place value chart for box 4.")
for p, g in zip(L["prereq"], [
    _gd(intro="In this problem we count across from 0.", tools=[{"k": "numberline", "from": 0, "to": 6, "marks": [4]}],
        point="Count across from 0 on the x-axis.", say="“Start at 0. Count the jumps across.”", ell="Teach “across” with a sweeping arm; students copy and say “across 4”.",
        tier2="Put a finger on 0 and jump one jump at a time.", watch="Starting the count at 1 and saying 3. Response: “Start at 0. 0 is where we begin.”"),
    _gd(intro="In this problem we find the axis that goes up.", tools=[CG()],
        point="Name the axes: x goes across, y goes up.", say="“Which axis goes up? Which goes across?”", ell="Cue: “x is a cross, so it goes across.” Arm across for x, arm up for y; students copy.",
        tier2="Label the axes on a big grid with sticky notes x and y.", watch="Choosing x for up. Response: “x is a cross: across. So up is y.”"),
    _gd(intro="In this problem we find the first number in a pair.",
        point="An ordered pair has a first number and a second number.", say="“Which number comes first in (5, 7)?”", ell="Point to each number and say “first, second”. Students echo.",
        tier2="Cover the 7 with a finger: “What do you see first?”", watch="Circling 7 (the greater number). Response: “First is the one on the left, after the bracket.”",
        stuck="Gate: if the order of the pair is not secure, run the instructional assistant pre-teach: plot (5, 1) and (1, 5) and compare."),
]): p["guide"] = g
L["learn_guide"] = _gd(intro="In this part we learn 3 words: axis, coordinates and origin.",
                       point="A point is named (x, y): across first, then up, always from the origin. The order matters because (2, 4) and (4, 2) are different places.",
                       ell="Pre-teach 3 words only: axis, coordinates, origin. Point to each on the grid. Cue: “x is a cross, so it goes across.”",
                       student="“The x-coordinate is ___. The y-coordinate is ___. The point is (___, ___).” Rehearse: choral, partner, on your own.",
                       tier2="Model before procedure: walk the trace on a large grid (or the floor) with a finger: across, then up. Keep the finger on the point while saying the pair.")
for p, g in zip(L["ido"], [
    _gd(intro="In this problem we read point A. We go across first, then up.", tools=[CG([(2, 4, "A")])],
        steps=["Finger on the origin.", "Go across: “across 2”.", "Go up: “up 4”.", "Write (2, 4)."],
        point="Read a point: across first (x), then up (y). The arrows show the path from (0, 0) to the point.", say="“Across 2, up 4: (2, 4).”", student="“The x-coordinate is 2. The y-coordinate is 4. The point is (2, 4).”",
        ell="Point to the orange arrow and say “across”, the green arrow and say “up”. Students echo each word.", tier2="Students trace the arrows with a finger on their own sheet.",
        watch="Writing (4, 2). Response: “x first. Did we go across 4? No, across 2.” Put a finger on (4, 2) to show it is a different point."),
    _gd(intro="In this problem we read 2 points on the axes.", tools=[CG([(0, 8, "B"), (9, 0, "C")])],
        steps=["Ask: “How far across?”", "Ask: “How far up?”", "No move is 0.", "Write both numbers."],
        point="A point on an axis has a 0: on the y-axis x = 0, on the x-axis y = 0. Every point needs 2 numbers.", say="“B has not moved across, so x is 0.”", student="“B is (0, 8). C is (9, 0).”",
        ell="Teach “on the axis” by touching the axis line. Frame: “It has not moved ___, so ___ is 0.”", tier2="Ask two questions in order: “How far across? How far up?” Write each answer as it comes.",
        watch="Writing (8) or (8, 0) for B. Response: “Every point needs 2 numbers. How far across did we go? None: 0.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="In this problem we read 3 points. One is on the y-axis.", tools=[CG([(6, 8, "A"), (3, 4, "B"), (0, 3, "C")])],
        steps=["Trace across, then up.", "Say the stem.", "Write the pair."],
        point="Read three points, including one on the y-axis.", say="“Trace across, then up. Say the stem.”", student="“The x-coordinate is 6. The y-coordinate is 8. A is (6, 8).”",
        ell="Partner A traces, partner B says the stem; swap for each point.", tier2="Cover all points but one with a sticky note; reveal one at a time.",
        watch="C (0, 3) written as (3, 0). Response: “Did C move across? No. So x is 0, and 0 comes first.”"),
    _gd(intro="In this problem we find what is the same for A and B.", tools=[CG([(1, 4, "A"), (5, 4, "B")])],
        steps=["Read A and B.", "Find the number that is the same: 4.", "Choose a point on the orange line.", "Write it: (___, 4)."],
        point="Points with the same y are on one line across (y = 4). The line shows every point that is 4 up.", say="“What is the same? What is different?”", student="“They have the same y. They are on the line y = 4.”",
        ell="Teach “same” and “different” with the two pairs side by side: point to the 4s.", tier2="Slide a ruler along the orange line and read points on it.",
        watch="Thinking y = 4 is only one point. Response: “Every point with y = 4 is on this line. Find another.”"),
    _gd(intro="In this problem we plot 3 points. Then we join them.", tools=[CG([(7, 1, "A"), (7, 4, "B"), (10, 1, "C")], True)],
        steps=["Read the pair.", "Go across, then up.", "Dot and label.", "Join with a ruler.", "Name the shape."],
        point="Plot pairs, then join them to make a shape.", say="“Partner A reads: across 7, up 1. Partner B marks the dot and labels it.”", student="“I go across 7, then up 1.”",
        ell="Students say each pair aloud with “across” and “up” before plotting.", tier2="Check off each pair in the list once it is plotted. Use a counter first, then a dot.",
        watch="Plotting (1, 7) for A. Response: “Say the first number: 7. That is across.”"),
    _gd(intro="In this problem we find the 4th corner of a rectangle.", tools=[CG([(3, 5, ""), (9, 5, ""), (3, 1, "")])],
        steps=["Name the 3 corners.", "The new corner is below (9, 5): x is 9.", "It is across from (3, 1): y is 1.", "Plot (9, 1) and join."],
        point="Find a missing corner from shared x and y values. A rectangle's sides go straight across and straight up.", say="“The missing corner is below (9, 5): same x. It is across from (3, 1): same y.”", student="“The 4th corner is (9, 1).”",
        ell="Teach “corner” (point to one) and “below” and “across from” with gestures.", tier2="Lay two rulers along the gray sides to see where the last corner must be.",
        watch="Writing (9, 5) again or (1, 9). Response: “Which x is the same as the corner above it? Which y is the same as the corner beside it?”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem we read 2 points.", tools=[CG([(4, 7, "A"), (8, 2, "B")])],
        point="Read two points: across, then up.", steps=["Finger on the origin.", "Across: “x is ___”.", "Up: “y is ___”.", "Write (x, y)."],
        tell="“Go across first, then up. Check: is the first number the across number?”", ell="Say the stem quietly for each point before writing.",
        tier2="Trace each point with a finger before writing. Do A with an adult if needed.", watch="Swapping x and y: writing (2, 8) for B. Response: “Did you go across 8 or up 8? Across first.”"),
    _gd(intro="In this problem we plot 3 points.", tools=[CG([(3, 8, "P"), (6, 2, "Q"), (5, 5, "R")], True)],
        point="Plot three points from their coordinates.", steps=["Read the first number: go across.", "Read the second number: go up.", "Dot and label."],
        tell="“The first number is across. Label every dot with its letter.”", ell="Read each pair aloud: “P is across 3, up 8.”",
        tier2="Use a counter to find the place, then draw the dot.", watch="Plotting Q at (2, 6). Response: “Q is (6, 2). Across 6 first.”"),
    _gd(intro="In this problem we read 2 points on the axes.", tools=[CG([(0, 7, "D"), (5, 0, "E")])],
        point="Points on an axis have a 0.", steps=["How far across?", "How far up?", "Write 0 for no move."],
        tell="“If the point is on an axis, one number is 0. Which one?”", ell="Frame: “It has not moved ___, so ___ is 0.”",
        tier2="Ask the two questions one at a time and write each answer.", watch="Writing (7, 0) for D. Response: “D did not move across. So x is 0: (0, 7).”"),
    _gd(intro="In this problem we check Tariq's pair.", tools=[CG([(2, 5, "T"), (5, 2, "?")])],
        point="(5, 2) and (2, 5) are different points.", steps=["Trace to T: across, then up.", "Write T.", "Compare with Tariq's pair.", "Circle Yes or No."],
        tell="“Look for the mistake: did Tariq go up first?”", student="“Tariq is not correct. T is (2, 5). I go across 2, then up 5.”",
        ell="Frame: “Tariq is not correct because ___.”", tier2="Plot Tariq's (5, 2) with a counter to see it is a different place.",
        watch="Agreeing with Tariq. Response: “Put a finger on (5, 2). Is it the same place as T?”", reveals="Whether the order of the pair is secure (the biggest error in this step)."),
    _gd(intro="In this problem we plot 3 corners. Then we find the 4th corner.", tools=[CG([(3, 6, ""), (7, 3, ""), (7, 6, "")], True)],
        point="Plot three corners, then find the 4th from shared x and y.", steps=["Plot the 3 points.", "Draw the 2 sides you can.", "Find the corner that makes a rectangle.", "Write its pair."],
        tell="“A rectangle has square corners. The new corner shares an x with one point and a y with another.”", ell="Point to “corner” on a real rectangle (a book).",
        tier2="Lay rulers along the sides to find the missing corner.", watch="Writing (7, 3) again (a given point). Response: “That corner is there already. Which one is missing?”"),
    _gd(intro="In this problem we find what is the same for J and K.", tools=[CG([(4, 2, "J"), (4, 7, "K")])],
        point="Points with the same x are on one line going up (x = 4).", steps=["Read J and K.", "Find the number that is the same: 4.", "Choose a point on the orange line.", "Write it: (4, ___)."],
        tell="“Look at both pairs. Which number is the same?”", student="“They have the same x. They are on the line x = 4.”",
        ell="Teach “same” by pointing to both 4s.", tier2="Slide a finger up the orange line and stop on a new point.",
        watch="Giving a point off the line, like (9, 4). Response: “Is it on the orange line? Its x must be 4.”"),
    _gd(intro="In this problem we find 2 corners of a square.", tools=[CG([(5, 2, ""), (5, 6, "")], True)],
        point="A square has 4 equal sides: this side is 4 long, so the other corners are 4 across.", steps=["Count the side: 2 to 6 is 4.", "Go 4 across from each corner.", "Write both pairs."],
        tell="“All sides of a square are the same length. Count the side first.”", ell="Teach “equal sides” by tracing each side and saying “4, 4, 4, 4”.",
        tier2="Count jumps with a finger; mark the new corners with counters first.", watch="Making a rectangle, e.g. (7, 2) and (7, 6). Response: “Is every side 4 long?”",
        reveals="Two answers are correct: (9, 2) and (9, 6), or (1, 2) and (1, 6). Skip if overloaded."),
    _gd(intro="In this problem there is no grid. We find the red corner.",
        point="With no grid, use shared values: the red corner has x from (12, 10) and y from (4, 6).", steps=["Find the point above it: same x.", "Find the point beside it: same y.", "Write (x, y)."],
        tell="“Look for the point above it and the point beside it.”", ell="Teach “above” and “beside” with gestures.",
        tier2="Draw two arrows: up from red to green (same x), left from red to blue (same y).", watch="Writing (4, 10). Response: “Which point is above the red point? Use its x.”",
        reveals="Reasoning about coordinates without counting. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="In this problem we write a pair: 3 across, 5 up.", point="Across 3, up 5 is (3, 5).", ell="Underline “across” and “up” in the question.", tier2="Allow a small grid to trace on.",
        watch="Writing (5, 3). Response: “Across comes first.”", reveals="Order x then y."),
    _gd(intro="In this problem we write a point on the y-axis.", point="On the y-axis, x = 0: (0, 6).", ell="Point to the y-axis on the wall grid as you read.", tier2="Allow a small grid to trace on.",
        watch="Writing (6, 0) or (6). Response: “It did not move across, so x is 0.”", reveals="0 as a coordinate. Students who miss it need tomorrow's pre-teach."),
]): p["guide"] = g

# ---------- Spaced warm-up: 4 large boxes in a 2x2 grid, boxes 1-2 easier, 3-4 harder (Tim, 24 Nov, Q1, Q2, Q11).
L["warm4"] = [
    dict(q=f'<p class="big">8 × 7 = {BOX}</p>', a="56", slide="8 × 7 = ___", strand="Times facts", when="fluency", calc=True),
    dict(q=f'Circle the numbers that divide by 3.{choices([42, 58, 75, 91])}', a="42 and 75", slide="Which numbers divide by 3: 42, 58, 75, 91?", strand="Rules of divisibility", when="last week", calc=False),
    dict(q=f'<p class="big">1,245 × 3 = {BOX}</p>', a="3,735", slide="1,245 × 3 = ___", strand="Multiply", when="last month", calc=True),
    dict(q=f'What is the 6 worth in <b>3.164</b>? Circle.{choices(["6 tenths", "6 hundredths", "6 ones"])}', a="6 hundredths (0.06)", slide="What is the value of the 6 in 3.164?", strand="Place value of decimals", when="last term", calc=False),
]
L["student_intro"] = "In this lesson we will read and plot points on a grid. We go across first, then up."

# CCSS G test Q1 (gaps_by_lesson.md): label and number a blank grid, then plot points incl. one on an axis (You Do; We Do 3 too)
L["youdo"].insert(3, dict(stars=2, prompt="Label the x-axis, the y-axis and the origin. Number each axis 0 to 10. Plot A (8, 9) and E (0, 5).",
                          svg=BLANK(), work="", a="x across, y up, origin (0, 0), each axis 0 to 10. A: across 8, up 9. E: on the y-axis, up 5.",
                          guide=_gd(intro="In this problem we label a blank grid, then plot 2 points.", tools=[CG([(8, 9, "A"), (0, 5, "E")], True)],
                                    point="★★ A grid only works when the axes are labeled and numbered from the origin: x across, y up, 0 where they meet.",
                                    steps=["Write x at the end of the across axis, y at the top.", "Write 0 at the origin.", "Number each line 1 to 10.", "Plot A: across 8, up 9.", "Plot E: across 0, up 5."],
                                    tell="“Number the lines, not the squares. Start at 0.”", ell="Point to each axis and say “x across”, “y up”, “origin”. Frame: “The origin is (0, 0).”",
                                    tier2="Give number cards 0 to 10 to place along each axis first.", watch="Numbering the squares (1 in the first square). Response: “Numbers go on the lines. Start at 0.”",
                                    reveals="Can set up a grid (assessment question).")))

# ---------- 26 Nov: Visual / concrete support card on every problem + warm-up guides (QA qw6 part 4)
def _S(c, v, s, t, i=None):
    return dict(concrete=c, visual=v, say=s, tools=t, **({"ideas": i} if i else {}))
FLOOR = "Make a floor grid with tape (or use a big grid mat); stand at the origin (0, 0)."
def _RD(pts):
    names = ", ".join(f"{n} ({x}, {y})" for x, y, n in pts)
    return _S([FLOOR, "Walk across first (count the steps), then up.", f"Say each pair: {names}."],
              ["Trace from the origin with 2 colors: across (orange), then up (green).", "Write across first, then up."],
              "“Across first, then up.”", [CG([(x, y, n) for x, y, n in pts])])
def _PL(pts, extra=""):
    names = ", ".join(f"{n} ({x}, {y})" for x, y, n in pts)
    return _S([FLOOR, "Read the first number: walk across. Read the second: walk up.", f"Put a counter on each point: {names}." + extra],
              ["Finger on the origin, across, then up. Draw a dot and its letter.", "Check off each pair when it is plotted."],
              "“The first number is across.”", [CG([(x, y, n) for x, y, n in pts], True)])
_SUP = {
    "prereq": [
        _S(["Jump a counter along a number line from 0: 1, 2, 3, 4."], ["Count the jumps from 0 to the dot."], "“Start at 0.”", [{"k": "numberline", "from": 0, "to": 6, "marks": [4]}]),
        _S(["Hold one arm across: “x”. Hold one arm up: “y”."], ["On a grid, color the x-axis blue and the y-axis red."], "“x is a cross: across. y goes up.”", [CG()]),
        _S(["Write 5 and 7 on 2 cards in order. Point to the first one: 5."], ["Underline the first number in (5, 7)."], "“First number: across.”", [CG([(5, 7, "")])]),
    ],
    "ido": [_RD([(2, 4, "A")]), _RD([(0, 8, "B"), (9, 0, "C")])],
    "wedo": [
        _RD([(6, 8, "A"), (3, 4, "B"), (0, 3, "C")]),
        _S([FLOOR, "Stand on A (1, 4) and walk across to B (5, 4): you never go up or down.", "Stop anywhere on the way: y is still 4."], ["Draw the line y = 4. Mark more points on it."],
           "“Same y: same line across.”", [CG([(1, 4, "A"), (5, 4, "B"), (8, 4, "?")])]),
        _PL([(7, 1, "A"), (7, 4, "B"), (10, 1, "C")], " Join them with string: a right triangle."),
        _S(["Put counters on (3, 5), (9, 5) and (3, 1).", "Lay 2 rulers along the sides. Where do they meet? (9, 1)."], ["Below (9, 5): same x. Across from (3, 1): same y."],
           "“The 4th corner shares x with one corner and y with another.”", [CG([(3, 5, ""), (9, 5, ""), (3, 1, ""), (9, 1, "?")])]),
    ],
    "youdo": [
        _RD([(4, 7, "A"), (8, 2, "B")]),
        _PL([(3, 8, "P"), (6, 2, "Q"), (5, 5, "R")]),
        _RD([(0, 7, "D"), (5, 0, "E")]),
        _S(["Tape 2 lines on the floor: x across, y up. Put a 0 card where they meet.", "Lay number cards 1 to 10 on the lines (on the lines, not in the squares).", "Walk to A (8, 9) and E (0, 5)."],
           ["Write x, y and 0 on the grid.", "Number each line 1 to 10.", "Plot A and E."], "“Numbers go on the lines, starting at 0.”", [CG([(8, 9, "A"), (0, 5, "E")], True)]),
        _S([FLOOR, "Walk to (5, 2): across 5, up 2. Walk to T: across 2, up 5.", "They are different places."], ["Plot (5, 2) and (2, 5) in 2 colors."], "“Order matters: across first.”",
           [CG([(2, 5, "T"), (5, 2, "?")])]),
        _PL([(3, 6, ""), (7, 3, ""), (7, 6, "")], " Lay 2 rulers along the sides: the 4th corner is (3, 3)."),
        _S([FLOOR, "Stand on J (4, 2) and walk up to K (4, 7): you never go across.", "Stop anywhere: x is still 4."], ["Draw the line x = 4. Mark more points on it."],
           "“Same x: same line up.”", [CG([(4, 2, "J"), (4, 7, "K"), (4, 9, "?")])]),
        _S(["Put counters on (5, 2) and (5, 6). Count the side: 4.", "Count 4 across from each counter: (9, 2) and (9, 6)."], ["Draw the side. Draw 3 more sides of 4."], "“A square has 4 equal sides.”",
           [CG([(5, 2, ""), (5, 6, ""), (9, 2, "?"), (9, 6, "?")])]),
        _S(["Lay 2 rulers: one up from (12, 10), one across from (4, 6).", "Where they meet is the red corner: (12, 6)."], ["Arrow down from (12, 10): same x. Arrow across from (4, 6): same y."],
           "“Same x as the point above, same y as the point beside.”", [CG([(4, 6, ""), (12, 10, ""), (12, 6, "?")]) | {"xmax": 14, "ymax": 12}]),
    ],
    "exit": [
        _S([FLOOR, "Walk 3 steps across, then 5 up."], ["Trace across 3, up 5. Write (3, 5)."], "“Across first.”", [CG([(3, 5, "")])]),
        _S([FLOOR, "Do not walk across. Walk 6 up the y-axis."], ["Dot on the y-axis at 6. Write (0, 6)."], "“No move across is 0.”", [CG([(0, 6, "")])]),
    ],
}
for _k, _rows in _SUP.items():
    assert len(_rows) == len(L[_k]), (_k, len(_rows), len(L[_k]))
    for _p, _s in zip(L[_k], _rows):
        _p["guide"] = _p["guide"] + _gd(support=_s)
L["warm4_guides"] = [
    _gd(intro="In this box we multiply 8 by 7.", steps=["Think 8 × 5 = 40.", "8 × 2 = 16.", "40 + 16 = 56."], point="7 eights is 5 eights and 2 eights.",
        ell="Frame: “8 times 7 is ___.”", tier2="Multiplication chart, column 7.", watch="Writing 54 or 63. Response: “5 eights and 2 eights.”", tools=[{"k": "multchart", "col": 7, "hit": [8, 7]}],
        support=_S(["Make 7 rows of 8 counters.", "Count 5 rows (40) and 2 rows (16): 56."], ["Draw a 7 by 8 array split after 5 rows."], "“5 eights and 2 eights.”", [{"k": "array", "rows": 7, "cols": 8}])),
    _gd(intro="In this box we find the numbers that divide by 3.", steps=["Add the digits.", "42: 4 + 2 = 6. 75: 7 + 5 = 12. Both are in the 3s.", "58: 13 and 91: 10 are not."],
        point="A number divides by 3 when the sum of its digits is a multiple of 3; we can check: 42 = 3 × 14, 75 = 3 × 25.", ell="Frame: “___ divides by 3 because ___.”",
        tier2="Share counters into 3 groups.", watch="Circling 91 (it looks like a times-table number). Response: “91 ÷ 3: any left over?”",
        tools=[{"k": "hundred", "multiples": 3, "shade": [42, 75]}],
        support=_S(["Take 42 counters. Share into 3 groups: 14 each, none left.", "Try 58: 1 left over."], ["Hundred square: shade the 3s. Are 42, 58, 75, 91 shaded?"], "“None left over means it divides.”",
                   [{"k": "hundred", "multiples": 3}])),
    _gd(intro="In this box we multiply 1,245 by 3.", steps=["5 × 3 = 15: write 5, exchange 1 ten.", "4 tens × 3 = 12, + 1 = 13: write 3, exchange 1.", "2 hundreds × 3 = 6, + 1 = 7; 1 thousand × 3 = 3: 3,735."],
        point="We multiply each place by 3 and exchange 10 of a place for 1 of the next.", ell="Frame: “1,245 times 3 is ___.”", tier2="Place value counters: 3 rows of 1,245.",
        watch="Writing 3,625 (lost the exchanged digits). Response: “Add the exchanged ten.”", tools=[{"k": "column", "op": "x", "a": 1245, "b": 3}],
        support=_S(["Make 1,245 with place value counters 3 times.", "Put each place together and exchange: 3,735."], ["Area model: 1,000, 200, 40, 5 across, 3 down.", "3,000 + 600 + 120 + 15 = 3,735."],
                   "“Multiply each place, then add.”", [{"k": "pvchart", "digits": "1,245", "cols": ["Th", "H", "T", "O"]}])),
    _gd(intro="In this box we find the value of the 6 in 3.164.", steps=["Name the places after the point: tenths, hundredths, thousandths.", "The 6 is in the hundredths.", "6 hundredths = 0.06."],
        point="A digit's value comes from its place: the 2nd place after the point is hundredths.", ell="Frame: “The 6 is worth ___.”", tier2="Place value chart.",
        watch="Circling 6 tenths. Response: “Count the places after the point.”", tools=[{"k": "pvchart", "digits": "3.164", "cols": ["O", "t", "h", "th"]}],
        support=_S(["Put 3.164 on a chart with counters.", "Point to the 6: hundredths."], ["Draw the chart. Write 3.164. Label each column."], "“The column gives the value.”",
                   [{"k": "pvchart", "digits": "3.164", "cols": ["O", "t", "h", "th"]}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]):
    _w["guide"] = _g

# ---------- best tools (G5 wave, 27 Nov; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# coordgrid gridmap datatable numberline (lesson order); word problems: barbuilder (planned) then barmodel. Support: (concrete_tool, visual_tool).
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "col": 7, "hit": [8, 7]}, {"k": "array", "rows": 7, "cols": 8}, {"k": "areamodel", "a": 7, "b": 8, "split": [[7], [5, 3]]}],
        [{"k": "hundred", "multiples": 3, "shade": [42, 75]}, {"k": "multchart", "col": 3}],
        [{"k": "column", "op": "x", "a": 1245, "b": 3}, {"k": "pvchart", "digits": "1,245", "cols": ["Th", "H", "T", "O"]}, {"k": "base10", "a": 1245, "op": "show"}],
        [{"k": "pvchart", "digits": "3.164", "cols": ["O", "t", "h", "th"]}, {"k": "numberline", "from": 3.16, "to": 3.17, "step": 0.001, "decimals": 3, "labels": "ends", "marks": [3.164]}, {"k": "base10", "a": "3.164", "op": "show", "whole": "cube"}],
    ],
    "prereq": [
        [{"k": "coordgrid", "xmax": 6, "ymax": 6, "points": [[4, 0, ""]]}, {"k": "gridmap", "cols": 6, "rows": 6, "start": [0, 0], "goal": [4, 0], "mode": "arrows", "coords": True}, {"k": "numberline", "from": 0, "to": 6, "marks": [4]}],
        [{"k": "coordgrid", "xmax": 10, "ymax": 10, "points": [], "plot": False}, {"k": "gridmap", "cols": 10, "rows": 10, "start": [0, 0], "goal": [0, 5], "mode": "arrows", "coords": True}, {"k": "numberline", "from": 0, "to": 10, "labels": "all"}],
        [{"k": "coordgrid", "xmax": 10, "ymax": 10, "points": [[5, 7, ""]], "plot": False}, {"k": "gridmap", "cols": 10, "rows": 10, "start": [0, 0], "goal": [5, 7], "mode": "arrows", "coords": True}],
    ],
    "ido": [
        [{"k": "coordgrid", "xmax": 10, "ymax": 10, "points": [[2, 4, "A"]], "plot": False}, {"k": "gridmap", "cols": 10, "rows": 10, "start": [0, 0], "goal": [2, 4], "mode": "arrows", "coords": True}],
        [{"k": "coordgrid", "xmax": 10, "ymax": 10, "points": [[0, 8, "B"], [9, 0, "C"]], "plot": False}, {"k": "datatable", "cols": ["B", "C"], "rows": ["x", "y"], "data": [[0, 9], [8, 0]]}, {"k": "linegraph", "xs": [0, 9], "ys": [8, 0]}],
    ],
    "wedo": [
        [{"k": "coordgrid", "xmax": 10, "ymax": 10, "points": [[6, 8, "A"], [3, 4, "B"], [0, 3, "C"]], "plot": False}, {"k": "datatable", "cols": ["A", "B", "C"], "rows": ["x", "y"], "data": [[6, 3, 0], [8, 4, 3]]}, {"k": "linegraph", "xs": [0, 3, 6], "ys": [3, 4, 8]}],
        [{"k": "coordgrid", "xmax": 10, "ymax": 10, "points": [[1, 4, "A"], [5, 4, "B"]], "plot": False}, {"k": "datatable", "cols": ["A", "B"], "rows": ["x", "y"], "data": [[1, 5], [4, 4]]}, {"k": "linegraph", "xs": [1, 5], "ys": [4, 4]}],
        [{"k": "coordgrid", "xmax": 10, "ymax": 10, "points": [[7, 1, "A"], [7, 4, "B"], [10, 1, "C"]], "plot": True}, {"k": "datatable", "cols": ["A", "B", "C"], "rows": ["x", "y"], "data": [[7, 7, 10], [1, 4, 1]]}, {"k": "linegraph", "xs": [7, 7, 10], "ys": [1, 4, 1]}],
        [{"k": "coordgrid", "xmax": 10, "ymax": 10, "points": [[3, 5, ""], [9, 5, ""], [3, 1, ""]], "plot": False}, {"k": "datatable", "cols": ["1", "2", "3"], "rows": ["x", "y"], "data": [[3, 9, 3], [5, 5, 1]]}, {"k": "linegraph", "xs": [3, 3, 9], "ys": [1, 5, 5]}],
    ],
    "youdo": [
        [{"k": "coordgrid", "xmax": 10, "ymax": 10, "points": [[4, 7, "A"], [8, 2, "B"]], "plot": False}, {"k": "datatable", "cols": ["A", "B"], "rows": ["x", "y"], "data": [[4, 8], [7, 2]]}, {"k": "linegraph", "xs": [4, 8], "ys": [7, 2]}],
        [{"k": "coordgrid", "xmax": 10, "ymax": 10, "points": [[3, 8, "P"], [6, 2, "Q"], [5, 5, "R"]], "plot": True}, {"k": "datatable", "cols": ["P", "Q", "R"], "rows": ["x", "y"], "data": [[3, 6, 5], [8, 2, 5]]}, {"k": "linegraph", "xs": [3, 5, 6], "ys": [8, 5, 2]}],
        [{"k": "coordgrid", "xmax": 10, "ymax": 10, "points": [[0, 7, "D"], [5, 0, "E"]], "plot": False}, {"k": "datatable", "cols": ["D", "E"], "rows": ["x", "y"], "data": [[0, 5], [7, 0]]}, {"k": "linegraph", "xs": [0, 5], "ys": [7, 0]}],
        [{"k": "coordgrid", "xmax": 10, "ymax": 10, "points": [[8, 9, "A"], [0, 5, "E"]], "plot": True}, {"k": "datatable", "cols": ["A", "E"], "rows": ["x", "y"], "data": [[8, 0], [9, 5]]}, {"k": "linegraph", "xs": [0, 8], "ys": [5, 9]}],
        [{"k": "coordgrid", "xmax": 10, "ymax": 10, "points": [[2, 5, "T"], [5, 2, "?"]], "plot": False}, {"k": "datatable", "cols": ["T", "?"], "rows": ["x", "y"], "data": [[2, 5], [5, 2]]}, {"k": "linegraph", "xs": [2, 5], "ys": [5, 2]}],
        [{"k": "coordgrid", "xmax": 10, "ymax": 10, "points": [[3, 6, ""], [7, 3, ""], [7, 6, ""]], "plot": True}, {"k": "datatable", "cols": ["1", "2", "3"], "rows": ["x", "y"], "data": [[3, 7, 7], [6, 3, 6]]}, {"k": "linegraph", "xs": [3, 7, 7], "ys": [6, 3, 6]}],
        [{"k": "coordgrid", "xmax": 10, "ymax": 10, "points": [[4, 2, "J"], [4, 7, "K"]], "plot": False}, {"k": "datatable", "cols": ["J", "K"], "rows": ["x", "y"], "data": [[4, 4], [2, 7]]}, {"k": "linegraph", "xs": [4, 4], "ys": [2, 7]}],
        [{"k": "coordgrid", "xmax": 10, "ymax": 10, "points": [[5, 2, ""], [5, 6, ""]], "plot": True}, {"k": "datatable", "cols": ["1", "2"], "rows": ["x", "y"], "data": [[5, 5], [2, 6]]}, {"k": "linegraph", "xs": [5, 5], "ys": [2, 6]}],
        [{"k": "coordgrid", "xmax": 14, "ymax": 12, "points": [[4, 6, ""], [12, 10, ""], [12, 6, "?"]], "plot": False}, {"k": "datatable", "cols": ["1", "2", "?"], "rows": ["x", "y"], "data": [[4, 12, 12], [6, 10, 6]]}, {"k": "linegraph", "xs": [4, 12, 12], "ys": [6, 6, 10]}],
    ],
    "exit": [
        [{"k": "coordgrid", "xmax": 10, "ymax": 10, "points": [[3, 5, ""]], "plot": False}, {"k": "gridmap", "cols": 10, "rows": 10, "start": [0, 0], "goal": [3, 5], "mode": "arrows", "coords": True}],
        [{"k": "coordgrid", "xmax": 10, "ymax": 10, "points": [[0, 6, ""]], "plot": False}, {"k": "gridmap", "cols": 10, "rows": 10, "start": [0, 0], "goal": [0, 6], "mode": "arrows", "coords": True}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "counters", "n": 56, "rows": 8}, {"k": "array", "rows": 7, "cols": 8}),
        ({"k": "hundred", "multiples": 3}, {"k": "multchart", "col": 3}),
        ({"k": "pvchart", "digits": "1,245", "cols": ["Th", "H", "T", "O"]}, {"k": "areamodel", "a": 1245, "b": 3, "split": "place"}),
        ({"k": "pvchart", "digits": "3.164", "cols": ["O", "t", "h", "th"]}, {"k": "numberline", "from": 3.16, "to": 3.17, "step": 0.001, "decimals": 3, "labels": "ends", "marks": [3.164]}),
    ],
    "prereq": [
        ({"k": "numberline", "from": 0, "to": 6, "marks": [4]}, {"k": "coordgrid", "xmax": 6, "ymax": 6, "points": [[4, 0, ""]]}),
        ({"k": "coordgrid", "xmax": 10, "ymax": 10, "points": [], "plot": False}, {"k": "gridmap", "cols": 10, "rows": 10, "start": [0, 0], "goal": [0, 5], "mode": "arrows", "coords": True}),
        ({"k": "coordgrid", "xmax": 10, "ymax": 10, "points": [[5, 7, ""]], "plot": False}, {"k": "gridmap", "cols": 10, "rows": 10, "start": [0, 0], "goal": [5, 7], "mode": "arrows", "coords": True}),
    ],
    "ido": [
        ({"k": "coordgrid", "xmax": 10, "ymax": 10, "points": [[2, 4, "A"]], "plot": False}, {"k": "gridmap", "cols": 10, "rows": 10, "start": [0, 0], "goal": [2, 4], "mode": "arrows", "coords": True}),
        ({"k": "coordgrid", "xmax": 10, "ymax": 10, "points": [[0, 8, "B"], [9, 0, "C"]], "plot": False}, {"k": "datatable", "cols": ["B", "C"], "rows": ["x", "y"], "data": [[0, 9], [8, 0]]}),
    ],
    "wedo": [
        ({"k": "coordgrid", "xmax": 10, "ymax": 10, "points": [[6, 8, "A"], [3, 4, "B"], [0, 3, "C"]], "plot": False}, {"k": "datatable", "cols": ["A", "B", "C"], "rows": ["x", "y"], "data": [[6, 3, 0], [8, 4, 3]]}),
        ({"k": "coordgrid", "xmax": 10, "ymax": 10, "points": [[1, 4, "A"], [5, 4, "B"], [8, 4, "?"]], "plot": False}, {"k": "datatable", "cols": ["A", "B"], "rows": ["x", "y"], "data": [[1, 5], [4, 4]]}),
        ({"k": "coordgrid", "xmax": 10, "ymax": 10, "points": [[7, 1, "A"], [7, 4, "B"], [10, 1, "C"]], "plot": True}, {"k": "datatable", "cols": ["A", "B", "C"], "rows": ["x", "y"], "data": [[7, 7, 10], [1, 4, 1]]}),
        ({"k": "coordgrid", "xmax": 10, "ymax": 10, "points": [[3, 5, ""], [9, 5, ""], [3, 1, ""], [9, 1, "?"]], "plot": False}, {"k": "datatable", "cols": ["1", "2", "3"], "rows": ["x", "y"], "data": [[3, 9, 3], [5, 5, 1]]}),
    ],
    "youdo": [
        ({"k": "coordgrid", "xmax": 10, "ymax": 10, "points": [[4, 7, "A"], [8, 2, "B"]], "plot": False}, {"k": "datatable", "cols": ["A", "B"], "rows": ["x", "y"], "data": [[4, 8], [7, 2]]}),
        ({"k": "coordgrid", "xmax": 10, "ymax": 10, "points": [[3, 8, "P"], [6, 2, "Q"], [5, 5, "R"]], "plot": True}, {"k": "datatable", "cols": ["P", "Q", "R"], "rows": ["x", "y"], "data": [[3, 6, 5], [8, 2, 5]]}),
        ({"k": "coordgrid", "xmax": 10, "ymax": 10, "points": [[0, 7, "D"], [5, 0, "E"]], "plot": False}, {"k": "datatable", "cols": ["D", "E"], "rows": ["x", "y"], "data": [[0, 5], [7, 0]]}),
        ({"k": "coordgrid", "xmax": 10, "ymax": 10, "points": [[8, 9, "A"], [0, 5, "E"]], "plot": True}, {"k": "datatable", "cols": ["A", "E"], "rows": ["x", "y"], "data": [[8, 0], [9, 5]]}),
        ({"k": "coordgrid", "xmax": 10, "ymax": 10, "points": [[2, 5, "T"], [5, 2, "?"]], "plot": False}, {"k": "datatable", "cols": ["T", "?"], "rows": ["x", "y"], "data": [[2, 5], [5, 2]]}),
        ({"k": "coordgrid", "xmax": 10, "ymax": 10, "points": [[3, 6, ""], [7, 3, ""], [7, 6, ""]], "plot": True}, {"k": "datatable", "cols": ["1", "2", "3"], "rows": ["x", "y"], "data": [[3, 7, 7], [6, 3, 6]]}),
        ({"k": "coordgrid", "xmax": 10, "ymax": 10, "points": [[4, 2, "J"], [4, 7, "K"], [4, 9, "?"]], "plot": False}, {"k": "datatable", "cols": ["J", "K"], "rows": ["x", "y"], "data": [[4, 4], [2, 7]]}),
        ({"k": "coordgrid", "xmax": 10, "ymax": 10, "points": [[5, 2, ""], [5, 6, ""], [9, 2, "?"], [9, 6, "?"]], "plot": False}, {"k": "datatable", "cols": ["1", "2"], "rows": ["x", "y"], "data": [[5, 5], [2, 6]]}),
        ({"k": "coordgrid", "xmax": 14, "ymax": 12, "points": [[4, 6, ""], [12, 10, ""], [12, 6, "?"]], "plot": False}, {"k": "datatable", "cols": ["1", "2", "?"], "rows": ["x", "y"], "data": [[4, 12, 12], [6, 10, 6]]}),
    ],
    "exit": [
        ({"k": "coordgrid", "xmax": 10, "ymax": 10, "points": [[3, 5, ""]], "plot": False}, {"k": "gridmap", "cols": 10, "rows": 10, "start": [0, 0], "goal": [3, 5], "mode": "arrows", "coords": True}),
        ({"k": "coordgrid", "xmax": 10, "ymax": 10, "points": [[0, 6, ""]], "plot": False}, {"k": "gridmap", "cols": 10, "rows": 10, "start": [0, 0], "goal": [0, 6], "mode": "arrows", "coords": True}),
    ],
})
