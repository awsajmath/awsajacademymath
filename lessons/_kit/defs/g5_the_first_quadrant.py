"""G5 · The first quadrant.
Sources: WRM Y6 Summer Block 2 (Position and direction) Step 1 teaching slides, worksheet, TA pre-teach and TA worksheet,
true or false, and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn: big first-quadrant grids with
x (across) in blue and y (up) in red, an orange "across" arrow and a green "up" arrow from the origin, and
ordered-pair boxes (x box blue, y box red). Positive coordinates only (one quadrant)."""
from lessons import BOX, SBOX, yes_no, choices, _gd
from defs._g5_coordinates import grid, sketch, pair, pair_list, hstack, vstack, text_lines, answer_line, big, axis_line, PT, GREEN, YC


def P(label=""):
    """an ordered pair to write in (HTML frame)."""
    lab = f'<b>{label}</b> ' if label else ''
    return f'<p class="frame">{lab}( {SBOX} , {SBOX} )</p>'


def RG(pts, pairs, write=False, mm=60, **k):
    """a grid with the pair boxes to write under it (one picture, so both scale together)."""
    return big(vstack(grid(pts=pts, cell=30, write=write, **k), pair_list(pairs, cols=min(2, len(pairs)), colgap=22, fs=26, bw=40), gap=10), mm)


def plot_panel(names, extra=None):
    """the points to plot, listed beside a grid (big text)."""
    rows = [f"{n}  ({x}, {y})" for n, x, y in names]
    t = text_lines(rows, fs=30, gap=18)
    return vstack(t, extra, gap=26, center=False) if extra else t


L = dict(
    id="G5_The_first_quadrant", warm_h=30, check_h=48,
    tools=["grid", "numberline", "counters", "timer"],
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
        dict(q=f'In (5, 7), which number comes first?<p class="big">( 5 , 7 )</p><p class="big">{SBOX}</p>',
             a="5", slide="In (5, 7), which number comes first?"),
    ],
    intro=dict(
        vocab=[("axis", "a number line on the grid: x goes across, y goes up"),
               ("coordinates", "a pair of numbers (x, y) that tells where a point is"),
               ("origin", "(0, 0), where the two axes meet")],
        svg=hstack(grid(pts=[(6, 3, "P")], trace=(6, 3), cell=30), vstack(text_lines(["across 6", "up 3"], fs=28), pair("P", 6, 3), gap=20, center=False), gap=40),
        rule="Start at the origin (0, 0). Go across the x-axis first, then up the y-axis. Write (across, up).",
        stem="The x-coordinate is ___, the y-coordinate is ___, so the point is (___, ___).",
    ),
    ido=[
        dict(prompt="Write the coordinates of point A. Go across first, then up.",
             svg=RG([(2, 4, "A")], [("A", None, None)], trace=(2, 4)), work="", a="A (2, 4)",
             notes="SAY: 'Start at the origin. Along the corridor, then up the stairs.' Trace the orange arrow: 'across 2'. Trace the green arrow: 'up 4'. Write (2, 4). SAY: 'The x-coordinate is 2, the y-coordinate is 4, so the point is (2, 4).' Contrast: (4, 2) is a different point; put a finger on it."),
        dict(prompt="Points on an axis. Write the coordinates of B and C.",
             svg=RG([(0, 8, "B"), (9, 0, "C")], [("B", None, None), ("C", None, None)]), work="", a="B (0, 8) · C (9, 0)",
             notes="ASK: 'How far across is B?' (It has not moved across: 0.) 'How far up?' (8). So (0, 8). C: across 9, not up at all: (9, 0). SAY: 'A point on the y-axis has x = 0. A point on the x-axis has y = 0.'"),
        dict(wide=True, prompt="Plot the points. Join them in order. What shape is it?",
             svg=big(hstack(grid(cell=30, write=True), plot_panel([("A", 7, 1), ("B", 7, 4), ("C", 10, 1)], answer_line("Shape:", bw=200)), gap=60), 56),
             work="", a="A right-angled triangle. A (7, 1), B (7, 4), C (10, 1).",
             notes="DO: For each point: finger on the origin, across 7, up 1, mark a dot, label A. Then B (7, 4), C (10, 1). Join A to B to C and back to A with a ruler. ASK: 'What shape? Look at the corner at A.' (A right angle: right-angled triangle.)"),
    ],
    wedo=[
        dict(prompt="Write the coordinates of each point.",
             svg=RG([(6, 8, "A", "#d62828"), (9, 1, "B", "#e07b00"), (3, 4, "C", GREEN), (0, 3, "D", "#1f63c6")],
                    [("A", None, None), ("B", None, None), ("C", None, None), ("D", None, None)]),
             work="", a="A (6, 8) · B (9, 1) · C (3, 4) · D (0, 3)",
             notes="Partner A traces across then up with a finger. Partner B says the stem: 'The x-coordinate is 6, the y-coordinate is 8, so A is (6, 8).' Swap for each point. D is on the y-axis: x is 0."),
        dict(prompt="A and B. What is the same? Write another point on the same line.",
             svg=RG([(1, 4, "A"), (5, 4, "B")], [("A", None, None), ("B", None, None), ("New", None, 4)], hline=4),
             work="", a="A (1, 4), B (5, 4). Both have y = 4. Any point (x, 4), e.g. (8, 4).",
             notes="ASK: 'What is the same? What is different?' Same y (4): both are 4 up. Different x. SAY: 'Every point with y = 4 sits on this orange line.' Students choose another point: (8, 4), (0, 4)…"),
        dict(wide=True, prompt="Plot and label the points E, F, G and H.",
             svg=big(hstack(grid(cell=30, write=True), plot_panel([("E", 7, 6), ("F", 2, 9), ("G", 10, 10), ("H", 5, 0)]), gap=70), 56),
             work="", a="E is 7 across, 6 up. F is 2 across, 9 up. G is the top right corner (10, 10). H is on the x-axis at 5.",
             notes="Partner A reads the pair: 'across 7, up 6'. Partner B moves the finger and marks the dot. Swap. Watch H (5, 0): it sits ON the x-axis. Watch F: students who go up 2 and across 9 plot (9, 2)."),
        dict(wide=True, prompt="Three corners of a rectangle are plotted. Find the fourth corner. Plot it and join the sides.",
             svg=big(hstack(grid(pts=[(3, 5, ""), (9, 5, ""), (3, 1, "")], lines=[([(3, 1), (3, 5), (9, 5)], False, "#888")], cell=30, write=True),
                            vstack(text_lines(["Fourth corner:"], fs=28), pair("", None, None, 30, 48), gap=14, center=False), gap=60), 56),
             work="", a="(9, 1)",
             notes="ASK: 'Which corners are there?' (3, 5), (9, 5), (3, 1). 'The missing corner is below (9, 5), so it has the same x: 9. It is across from (3, 1), so it has the same y: 1.' Plot (9, 1) and join to check."),
    ],
    youdo=[
        dict(stars=1, prompt="Write the coordinates of A, B and C.",
             svg=RG([(4, 7, "A"), (8, 2, "B"), (1, 5, "C")], [("A", None, None), ("B", None, None), ("C", None, None)]), work="", a="A (4, 7) · B (8, 2) · C (1, 5)"),
        dict(stars=1, prompt="Plot and label the points.",
             svg=big(hstack(grid(cell=30, write=True), text_lines(["P (3, 8)", "Q (6, 2)", "R (5, 5)"], fs=30, gap=20), gap=24), 60),
             work="", a="P: across 3, up 8. Q: across 6, up 2. R: across 5, up 5."),
        dict(stars=1, prompt="These points are on an axis. Write their coordinates.",
             svg=RG([(0, 7, "D"), (5, 0, "E")], [("D", None, None), ("E", None, None)]), work="", a="D (0, 7) · E (5, 0)"),
        dict(stars=2, prompt="Tiny says this point is (5, 2). Is Tiny correct?",
             svg=RG([(2, 5, "T")], [("T", None, None)]), work=choices(["Yes", "No"]), a="No. T is (2, 5): across 2, then up 5."),
        dict(stars=2, prompt="(3, 6), (7, 3) and (7, 6) are 3 corners of a rectangle. Plot them. Find the fourth corner.",
             svg=RG([], [("", None, None)], write=True), work="", a="(3, 3)"),
        dict(stars=2, prompt="J and K. What is the same? Write another point on the same line.",
             svg=RG([(4, 2, "J"), (4, 7, "K")], [("J", None, None), ("K", None, None), ("New", 4, None)], vline=4),
             work="", a="J (4, 2), K (4, 7). Both have x = 4. Any (4, y), e.g. (4, 9)."),
        dict(stars=3, prompt="(5, 2) and (5, 6) are two corners of a square. Find the other two corners.",
             svg=RG([(5, 2, ""), (5, 6, "")], [("", None, None), ("", None, None)], lines=[([(5, 2), (5, 6)], False, "#888")], write=True),
             work="", a="(9, 2) and (9, 6), or (1, 2) and (1, 6)"),
        dict(stars=3, prompt="The grid is not drawn. Three corners of a rectangle are shown. Find the red corner.",
             svg=big(sketch([(4, 6, "(4, 6)", PT, False), (12, 10, "(12, 10)", GREEN, False), (12, 6, "", YC, True)],
                        lines=[([(4, 6), (12, 6), (12, 10)], False, "#999")], w=360, h=300, xmax=15, ymax=13), 60),
             work="", a="(12, 6): same x as (12, 10), same y as (4, 6)."),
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
    "Title": """<h4>Lesson in one sentence</h4><p>A point in the first quadrant is named by an ordered pair (x, y): read across the x-axis first, then up the y-axis. “Along the corridor, then up the stairs.”</p>
<div class="dnm"><b>Do not miss:</b> coordinates are ordered: x (across) first, then y (up). (2, 4) and (4, 2) are different points.</div>
<h4>Key model</h4><p>A big labelled grid. Trace from the origin: orange arrow across, green arrow up. x is blue, y is red, on the grid and in the pair boxes.</p>
<h4>Avoid</h4><p>Letting students say y first; skipping the across-then-up trace. No negative coordinates or other quadrants this step.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>Students do one side: ★ Try this or ★★ Challenge. 4 minutes. Rotate: number, add and subtract, times, fractions.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Count across from 0 on a number line (4).</li><li>Count up from 0 (5).</li><li>Order of a pair: in (5, 7) the first number is 5.</li></ul>
<div class="dnm"><b>Gate:</b> if students cannot say which axis comes first, stay here. Run the TA pre-teach: label the axes (“x is a cross, so it goes across”), then plot (5, 1) and (1, 5) so they feel the order matters.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>axis</b> = a number line: x across, y up</li><li><b>coordinates</b> = a pair (x, y)</li><li><b>origin</b> = (0, 0), where the axes meet</li></ul>
<h4>Teacher words</h4><ul><li>“Start at the origin. Which way is x? Which way is y?”</li><li>“Along the corridor first, then up the stairs.”</li><li>“How far across? How far up? Say the pair.”</li><li>“This point is on the y-axis. What is its x-coordinate?”</li></ul>
<h4>Routine</h4><p>Start at 0, across (x), up (y), say (x, y), then write or plot. Rehearse: choral, partner, on your own.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Find the origin; name the axes: x across, y up.</li><li>Read a point: across first, then up; say (x, y).</li><li>Points on an axis have a 0.</li><li>Plot given pairs, then join them to make a shape.</li></ol>
<h4>Watch for</h4><ul><li><b>Reversing x and y:</b> “x first: along the corridor, then up.” Re-trace from 0.</li><li><b>Stuck on (0, 8):</b> “It has not moved across, so x is 0.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A traces across then up; partner B says the stem; swap. Stem: “The x-coordinate is ___, the y-coordinate is ___, so the point is (___, ___).”</p>
<h4>Watch for</h4><ul><li><b>Counting squares, not lines:</b> “Start at 0. Count the lines across.”</li><li><b>“y = 4 is only one point”:</b> “Any point with y = 4 sits on this line.”</li></ul>
<h4>If stuck</h4><p>Forced choice: “Is x 2 or 4?” Then ask them to explain.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Students trace with a finger before writing. Pencil dots, then label.</p>
<h4>Skip if overloaded</h4><p>Protect: read and plot points across then up. Reduce or skip the ★★★ square and the no-grid rectangle until reading and plotting are secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>3 across and 5 up = (3, 5). Shows: order x then y.</li><li>On the y-axis, 6 up = (0, 6). Shows: 0 on an axis.</li></ul>
<h4>Show call</h4><p>“Joining (2, 2), (2, 6), (6, 6), (6, 2) makes a square. True or false? Plot and check.” (True: every side is 4 long.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (one side) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“The x-coordinate is ___, the y-coordinate is ___, so the point is (___, ___).” · “I go across first, then up.”</p><h4>Support</h4><p>Keep a large labelled grid and a counter on every table. x is blue, y is red everywhere.</p>""",
}
L["warm_guide"] = _gd(point="Warm-up is review, not new learning. Students choose one side.", tier2="Read the ★ questions aloud. Allow a number line for rounding and a times table square.")
for p, g in zip(L["prereq"], [
    _gd(point="Count across from 0 on the x-axis.", say="“Start at 0. Count the lines across.”", ell="Teach “across” with a sweeping arm gesture; students copy and say “across 4”.",
        tier2="Put a finger on 0 and hop one line at a time.", watch="Starting the count at 1 and saying 3. Response: “Start at 0. 0 is where we begin, not the first jump.”"),
    _gd(point="Name the axes: x goes across, y goes up.", say="“Which axis goes up? Which goes across?”", ell="Cue: “x is a cross, so it goes across.” Arm across for x, arm up for y; students copy.",
        tier2="Label the axes on a big grid with sticky notes x and y.", watch="Choosing x for up. Response: “x is a cross: across. So up is y.”"),
    _gd(point="An ordered pair has a first number and a second number.", say="“Which number comes first in (5, 7)?”", ell="Point to each number and say “first, second”. Students echo.",
        tier2="Cover the 7 with a finger: “What can you see first?”", watch="Saying 7 (the bigger number). Response: “First means the one on the left, after the bracket.”",
        stuck="Gate: if order of the pair is not secure, run the TA pre-teach: plot (5, 1) and (1, 5) and compare."),
]): p["guide"] = g
L["learn_guide"] = _gd(point="A point is named (x, y): across first, then up, always from the origin.",
                       ell="Pre-teach 3 words only: axis, coordinates, origin. Point to each on the grid. Cue: “x is a cross, so it goes across.”",
                       student="“The x-coordinate is ___, the y-coordinate is ___, so the point is (___, ___).” Rehearse: choral, partner, on your own.",
                       tier2="Model before procedure: walk the trace on a large grid (or the floor) with a finger: across, then up. Keep the finger on the point while saying the pair.")
for p, g in zip(L["ido"], [
    _gd(point="Read a point: across first (x), then up (y).", say="“Along the corridor, then up the stairs. Across 2, up 4: (2, 4).”", student="“The x-coordinate is 2, the y-coordinate is 4, so the point is (2, 4).”",
        ell="Point to the orange arrow and say “across”, the green arrow and say “up”. Students echo each word.", tier2="Students trace the arrows with a finger on their own sheet.",
        watch="Writing (4, 2). Response: “x first. Did we go across 4? No, across 2.” Put a finger on (4, 2) to show it is a different point.",
        steps="1. Finger on the origin. 2. Go across: “across 2”. 3. Go up: “up 4”. 4. Write (2, 4)."),
    _gd(point="A point on an axis has a 0: on the y-axis x = 0, on the x-axis y = 0.", say="“B has not moved across, so x is 0.”", student="“B is (0, 8). C is (9, 0).”",
        ell="Teach “on the axis” by touching the axis line. Frame: “It has not moved ___, so ___ is 0.”", tier2="Ask two questions in order: “How far across? How far up?” and write each answer as it comes.",
        watch="Writing (8) or (8, 0) for B. Response: “Every point needs two numbers. How far across did we go? None: 0.”"),
    _gd(point="Plot pairs, then join them to make a shape.", say="“Read the pair: across 7, up 1. Mark the dot. Label it.”", student="“I go across 7, then up 1.”",
        ell="Students say each pair aloud with “across” and “up” before plotting.", tier2="Tick each pair in the list once it is plotted. Use a counter first, then a dot.",
        watch="Plotting (1, 7) for A. Response: “Say the first number: 7. That is across.”", steps="1. Read the pair. 2. Across, then up. 3. Dot and label. 4. Join with a ruler. 5. Name the shape."),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="Read four points, including one on the y-axis.", say="“Trace across, then up. Say the stem.”", student="“The x-coordinate is 6, the y-coordinate is 8, so A is (6, 8).”",
        ell="Partner A traces, partner B says the stem; swap for each point.", tier2="Cover all points but one with a sticky note; reveal one at a time.",
        watch="D (0, 3) written as (3, 0). Response: “Did D move across? No. So x is 0, and 0 comes first.”"),
    _gd(point="Points with the same y are on one horizontal line (y = 4).", say="“What is the same? What is different?”", student="“They have the same y, so they are on the line y = 4.”",
        ell="Teach “same” and “different” with the two pairs side by side: point to the 4s.", tier2="Slide a ruler along the orange line and read points on it.",
        watch="Thinking y = 4 is only one point. Response: “Any point with y = 4 sits on this line. Find another.”"),
    _gd(point="Plot four points, including one on the x-axis.", say="“Partner A reads: across, up. Partner B plots.”", student="“E is across 7, up 6.”",
        ell="Partners use the words “across” and “up” for every pair.", tier2="Plot with counters first; when correct, replace each counter with a dot.",
        watch="H (5, 0) plotted at (0, 5). Response: “Across 5, up 0: it stays on the x-axis.”"),
    _gd(point="Find a missing corner from shared x and y values.", say="“The missing corner is below (9, 5): same x. It is across from (3, 1): same y.”", student="“The fourth corner is (9, 1).”",
        ell="Teach “corner” (point to one) and “below” and “across from” with gestures.", tier2="Lay two rulers along the grey sides to see where the last corner must be.",
        watch="Guessing (9, 5) again or (1, 9). Response: “Which x is the same as the corner above it? Which y is the same as the corner beside it?”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="Read three points: across, then up.", steps="1. Finger on the origin. 2. Across: “x is ___”. 3. Up: “y is ___”. 4. Write (x, y).",
        tell="“Go across first, then up. Check: is the first number the across number?”", ell="Say the stem quietly for each point before writing.",
        tier2="Trace each point with a finger before writing. Do A with an adult if needed.", watch="Swapping x and y: writing (2, 8) for B. Response: “Did you go across 8 or up 8? Across first.”"),
    _gd(point="Plot three points from their coordinates.", steps="1. Read the first number: go across. 2. Read the second number: go up. 3. Dot and label.",
        tell="“The first number is across. Label every dot with its letter.”", ell="Read each pair aloud: “P is across 3, up 8.”",
        tier2="Use a counter to find the place, then draw the dot.", watch="Plotting Q at (2, 6). Response: “Q is (6, 2). Across 6 first.”"),
    _gd(point="Points on an axis have a 0.", steps="1. How far across? 2. How far up? 3. Write 0 for no move.",
        tell="“If the point is on an axis, one number is 0. Which one?”", ell="Frame: “It has not moved ___, so ___ is 0.”",
        tier2="Ask the two questions one at a time and write each answer.", watch="Writing (7, 0) for D. Response: “D did not move across. So x is 0: (0, 7).”"),
    _gd(point="(5, 2) and (2, 5) are different points.", steps="1. Trace to T: across, then up. 2. Write T. 3. Compare with Tiny's pair.",
        tell="“Look for the mistake: did Tiny go up first?”", student="“Tiny is wrong. T is (2, 5) because I go across 2, then up 5.”",
        ell="Use the stem to explain: “Tiny is ___ because ___.”", tier2="Plot Tiny's (5, 2) with a counter to see it is a different place.",
        watch="Agreeing with Tiny. Response: “Put a finger on (5, 2). Is it the same place as T?”", reveals="Whether the order of the pair is secure (the biggest error in this step)."),
    _gd(point="Plot three corners, then find the fourth from shared x and y.", steps="1. Plot the 3 points. 2. Draw the 2 sides you can. 3. Find the corner that makes a rectangle. 4. Write its pair.",
        tell="“A rectangle has square corners. The new corner shares an x with one point and a y with another.”", ell="Point to “corner” on a real rectangle (a book).",
        tier2="Lay rulers along the sides to find the missing corner.", watch="Writing (7, 3) again (a given point). Response: “That corner is there already. Which one is missing?”"),
    _gd(point="Points with the same x are on one vertical line (x = 4).", steps="1. Write J and K. 2. Find what is the same. 3. Choose another point on the orange line.",
        tell="“Look at both pairs. Which number is the same?”", student="“They have the same x, so they are on the line x = 4.”",
        ell="Teach “same” by pointing to both 4s.", tier2="Slide a finger up the orange line and stop on a new point.",
        watch="Giving a point off the line, like (9, 4). Response: “Is it on the orange line? Its x must be 4.”"),
    _gd(point="A square has 4 equal sides: the side is 4 long, so the other corners are 4 across.", steps="1. Count the side: 2 to 6 is 4. 2. Go 4 across from each corner. 3. Write both pairs.",
        tell="“All sides of a square are the same length. Count the side first.”", ell="Teach “equal sides” by tracing each side and saying “4, 4, 4, 4”.",
        tier2="Count squares with a finger; mark the new corners with counters first.", watch="Making a rectangle, e.g. (7, 2) and (7, 6). Response: “Is every side 4 long?”",
        reveals="Two answers are correct: (9, 2) and (9, 6), or (1, 2) and (1, 6). Skip if overloaded."),
    _gd(point="With no grid, use shared values: the red corner has x from (12, 10) and y from (4, 6).", steps="1. Find the point straight above or below: same x. 2. Find the point straight across: same y. 3. Write (x, y).",
        tell="“Look for the point above it and the point beside it.”", ell="Teach “above” and “beside” with gestures.",
        tier2="Draw two arrows: up from red to green (same x), left from red to blue (same y).", watch="Writing (4, 10). Response: “Which point is directly above the red point? Use its x.”",
        reveals="Reasoning about coordinates without counting. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="Across 3, up 5 is (3, 5).", ell="Underline “across” and “up” in the question.", tier2="Allow a small grid to trace on.",
        watch="Writing (5, 3). Response: “Across comes first.”", reveals="Order x then y."),
    _gd(point="On the y-axis, x = 0: (0, 6).", ell="Point to the y-axis on the wall grid as you read.", tier2="Allow a small grid to trace on.",
        watch="Writing (6, 0) or (6). Response: “It did not move across, so x is 0.”", reveals="0 as a coordinate. Students who miss it need tomorrow's pre-teach."),
]): p["guide"] = g
