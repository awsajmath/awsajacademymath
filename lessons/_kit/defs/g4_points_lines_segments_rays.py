"""G4 · Points, lines, line segments and rays. Custom CCSS lesson #43 (4.G.A.1, first part).
No White Rose step exists. Sources: the CCSS standard 4.G.A.1 (draw points, lines, line segments and rays; identify
them in two-dimensional figures; angles and parallel and perpendicular lines come in the next lessons) and its Essential
Element M.EE.4.G.1 (recognize parallel lines and intersecting lines) for the Tier 2 notes. Pictures: our own drawings:
black dots for points with capital letters, line segments with 2 endpoints, rays with 1 endpoint and 1 arrow, lines
with 2 arrows; dot paper with labeled points to draw on; shapes made of line segments to count."""
import math
import svg
from lessons import BOX, SBOX, choices, _gd
from defs._cc_b4 import (eqs, figure, lettered, dotpaper, side, frame, finish, sheet_guide, warm_guide, grid100, counters, xeq, T, _arrowhead, INK)
from defs._cc_b2 import poly

GR = {"k": "grid"}
DT = {"k": "dots"}
SH = lambda *n: {"k": "shapes2d", "shapes": list(n), "show": ["sides", "vertices"]}


def dots_shape(pts, segs, W, H):
    """a shape drawn from line segments with a dot at every endpoint."""
    b = "".join(f'<line x1="{pts[a][0]}" y1="{pts[a][1]}" x2="{pts[c][0]}" y2="{pts[c][1]}" stroke="{INK}" stroke-width="4"/>' for a, c in segs)
    b += "".join(f'<circle cx="{x}" cy="{y}" r="7" fill="{INK}"/>' for x, y in pts)
    return svg._svg(W, H, b)


RECT_DIAG = dots_shape([(30, 30), (270, 30), (270, 150), (30, 150)], [(0, 1), (1, 2), (2, 3), (3, 0), (0, 2)], 300, 180)
HOUSE = dots_shape([(50, 110), (210, 110), (210, 240), (50, 240), (130, 20)], [(0, 1), (1, 2), (2, 3), (3, 0), (0, 4), (4, 1)], 260, 260)


def rays_from(angles, R=150):
    cx, cy = 180, 170
    b = ""
    for a in angles:
        t = math.radians(a)
        ex, ey = cx + R * math.cos(t), cy - R * math.sin(t)
        b += f'<line x1="{cx}" y1="{cy}" x2="{ex:.1f}" y2="{ey:.1f}" stroke="{INK}" stroke-width="4"/>' + _arrowhead(ex, ey, -a)
    b += f'<circle cx="{cx}" cy="{cy}" r="8" fill="{INK}"/>' + T(cx - 4, cy + 34, "O", 28)
    return svg._svg(360, 210, b)


def U(kind, x1=40, x2=220):
    """an unlabeled figure for 'Circle the ...' (short and wide)."""
    if kind == "curve":
        return figure("curve", a=(30, 45), b=(250, 45), labs=(None, None), W=280, H=90)
    return figure(kind, a=(x1, 32), b=(x2, 32), labs=(None, None), W=280, H=64)


NAMES = lambda: choices(["line", "line segment", "ray"])

L = dict(
    id="G4_Points_lines_line_segments_and_rays", warm_h=30, check_h=48,
    tools=["grid", "dots", "shapes2d", "ruler"],
    grade="Grade 4",
    title="Points, lines, line segments and rays",
    ican="I can draw and name points, lines, line segments and rays.",
    ccss="4.G.A.1",
    wrm="Custom CCSS lesson · #43",
    student_intro="In this lesson we will draw and name points, lines, line segments and rays.",
    warm4=[
        dict(q='<p class="big">9 × 6 =</p>', a="54", slide="9 × 6 = ___", strand="Multiply", when="fluency", calc=True),
        dict(q=f'Write the decimal shaded.<div class="vis">{grid100(3, 0, cell=20)}</div><p class="frame">{BOX}</p>', a="0.3 (or 0.30)",
             slide="What decimal of the grid is shaded?", strand="Decimals", when="last week"),
        dict(q='<p class="big">702 − 358 =</p>', a="344", slide="702 − 358 = ___", strand="Subtract", when="earlier grade", calc=True),
        dict(q=f'Find 1/4 of 20.<div class="vis">{counters(4, 5, 1, r=19, cols=2, ggap=18)}</div><p class="frame">{BOX}</p>', a="5",
             slide="Find 1/4 of 20.", strand="Fractions", when="last month"),
    ],
    prereq=[
        dict(q=f'Count the vertices.<div class="vis">{poly(6, fill="#fde2c8")}</div><p class="frame">{BOX} vertices</p>', a="6 vertices", slide="How many vertices does a hexagon have?"),
        dict(q=f'Count the sides.<div class="vis">{poly(5)}</div><p class="frame">{BOX} sides</p>', a="5 sides", slide="How many sides does a pentagon have?"),
        dict(q=f'Circle the straight one.<div class="vis">{lettered(U("curve"), U("segment"))}</div>{choices(["A", "B"])}',
             a="B", slide="Which one is straight: A or B?"),
    ],
    intro=dict(
        vocab=[("line segment", "a straight path with 2 endpoints"), ("ray", "1 endpoint and 1 arrow: it goes on forever one way"),
               ("line", "2 arrows: it goes on forever both ways")],
        svg=side(figure("segment", labs=("A", "B")), figure("ray", labs=("C", "D")), figure("line", labs=("E", "F")), gap=40,
                 words=["line segment AB", "ray CD", "line EF"]),
        rule="A point is a dot with a letter. A line segment has 2 endpoints. A ray has 1 endpoint and 1 arrow. A line has 2 arrows.",
        stem="This is a ___. It has ___ endpoints and ___ arrows.",
    ),
    ido=[
        dict(prompt="Circle the name.", svg=figure("segment", labs=("C", "D")), work=NAMES(), a="line segment (line segment CD)"),
        dict(prompt="Name the ray.", svg=figure("ray", labs=("P", "Q")), work=frame(f'ray {BOX}'), a="ray PQ"),
        dict(prompt="Draw a line through A and B.", svg=dotpaper({(1, 2): "A", (5, 1): "B"}), a="A line through A and B with an arrow at each end"),
    ],
    wedo=[
        dict(prompt="Circle the ray.", svg=lettered(U("segment"), U("ray", x2=200), U("line", 60, 200)),
             work=choices(["A", "B", "C"]), a="B"),
        dict(prompt="Draw a ray from C through D.", svg=dotpaper({(1, 1): "C", (5, 2): "D"}), a="A ray that starts at C, goes through D, with an arrow past D"),
        dict(prompt="Count the line segments.", svg=RECT_DIAG, work=frame(f'{BOX}'), a="5 line segments"),
        dict(prompt="Talal says this is a line segment. Circle Yes or No.", svg=figure("ray", labs=("G", "H")),
             work=choices(["Yes", "No"]), a="No. It has 1 endpoint and 1 arrow: it is a ray."),
    ],
    youdo=[
        dict(stars=1, prompt="Circle the line.", svg=lettered(U("ray", x2=200), U("line", 60, 200), U("curve")),
             work=choices(["A", "B", "C"]), a="B"),
        dict(stars=1, prompt="Circle the name.", svg=figure("line", labs=("E", "F"), a=(60, 70), b=(240, 70)), work=NAMES(), a="line (line EF)"),
        dict(stars=1, prompt="Draw a line segment from E to F.", svg=dotpaper({(1, 1): "E", (6, 2): "F"}), a="A straight segment from E to F, no arrows"),
        dict(stars=2, prompt="Name the line segment.", svg=figure("segment", a=(40, 100), b=(260, 40), labs=("G", "H"), H=140, dy=26), work=frame(f'line segment {BOX}'),
             a="line segment GH (or HG)"),
        dict(stars=2, prompt="Draw a line through J and K.", svg=dotpaper({(2, 2): "J", (5, 1): "K"}), a="A line through J and K with an arrow at each end"),
        dict(stars=2, prompt="Count the line segments.", svg=HOUSE, work=frame(f'{BOX}'), a="6 line segments"),
        dict(stars=3, prompt="Count the rays.", svg=rays_from([20, 100, 160]), work=frame(f'{BOX} rays'), a="3 rays"),
        dict(stars=3, prompt="1. Draw a ray from M through N. 2. Draw a line segment from N to P.", svg=dotpaper({(0, 2): "M", (3, 1): "N", (6, 2): "P"}),
             a="Ray MN (arrow past N); line segment NP (no arrows)"),
    ],
    exit=[
        dict(prompt="Circle the ray.", svg=lettered(U("line", 60, 200), U("segment"), U("ray", x2=200)),
             work=choices(["A", "B", "C"]), a="C"),
        dict(prompt="Draw a line segment from R to S.", svg=dotpaper({(1, 2): "R", (5, 1): "S"}, cols=7, rows=3), a="A straight segment from R to S, no arrows"),
    ],
)

L["guide_src"] = "Our custom guide (Guide D format) · 4.G.A.1"
L["guide_url"] = ""
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>Look at the ends: 2 endpoints is a line segment, 1 endpoint and 1 arrow is a ray, 2 arrows is a line: “This is a ___. It has ___ endpoints.”</p>
<div class="dnm"><b>Do not miss:</b> an arrow means it goes on forever; a ray is named from its endpoint first (ray PQ starts at P). Use a ruler for every straight drawing.</div>
<h4>Key model</h4><p>Black dots with capital letters, straight paths, arrows only where the path goes on forever.</p>
<h4>Avoid</h4><p>Angles, parallel and perpendicular lines (next lessons). Symbol notation.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes, easy to hard. 4 minutes. Rotate: multiply facts, decimals, subtract, fractions.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Count vertices.</li><li>Count sides.</li><li>Straight or curved.</li></ul>
<div class="dnm"><b>Gate:</b> if “vertex” is not secure, trace shapes with a finger and touch each corner.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>line segment</b> = a straight path with 2 endpoints</li><li><b>ray</b> = 1 endpoint and 1 arrow</li><li><b>line</b> = 2 arrows: it goes on forever both ways</li></ul>
<h4>Teacher words</h4><ul><li>“Look at the ends. Dot or arrow?”</li><li>“An arrow means it goes on forever.”</li></ul>
<h4>Routine</h4><p>Gesture: two fists (segment), one fist and one pointing hand (ray), two pointing hands (line). Choral, partner, alone.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Name a line segment.</li><li>Name a ray from its endpoint.</li><li>Draw a line through 2 points with a ruler.</li></ol>
<h4>Watch for</h4><ul><li><b>Ray named backward</b> (QP): “Start at the endpoint.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>A points to the ends, B says the name; then swap.</p>
<h4>Watch for</h4><ul><li><b>A line drawn without arrows</b>: “A line goes on forever. Show it with 2 arrows.”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Rulers on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: one name problem and one draw problem. Leave the ★★★ problems for later.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>Circle the ray: C. Shows: 1 endpoint, 1 arrow.</li><li>Draw line segment RS. Shows: 2 endpoints, no arrows, straight.</li></ul>
<h4>Show call</h4><p>Show a line drawn with no arrows. “Is it a line? What is missing?”</p>""",
    "Sheet": sheet_guide("“This is a ___.” “It has ___ endpoints and ___ arrows.” “Ray ___ starts at ___.”", "Rulers, dot paper, sticky dots for points, string for a line."),
}
L["warm_guide"] = warm_guide(["multiply facts", "decimals", "subtract", "fractions"], "Give a multiplication chart for box 1, base 10 for box 3 and counters for box 4.")
L["learn_guide"] = _gd(
    intro="In this lesson we will draw and name points, lines, line segments and rays.",
    point="Look at the ends: 2 endpoints, 1 endpoint and 1 arrow, or 2 arrows.",
    ell="Pre-teach line segment, ray, line with the hand gestures. Frame: “This is a ___. It has ___ endpoints.”",
    student="“This is a ray. It has 1 endpoint and 1 arrow.” Choral, partner, alone.",
    tier2="EE access (M.EE.4.G.1): use string between two sticky dots (segment); hold one end and pull the string past the edge of the table (ray).",
    watch="Students who call every straight path a line. Response: “Look at the ends. Dot or arrow?”")

NOTES = {
    "prereq": [
        dict(intro="We count the vertices.", point="A hexagon has 6 vertices.", steps=["Find a corner.", "Count each corner once.", "6 vertices."],
             ell="Point and say “vertex”. Frame: “It has ___ vertices.”", tier2="Put a counter on each vertex.", watch="Counting sides instead. Response: “Vertices are the corners.”", tools=[SH("hexagon")]),
        dict(intro="We count the sides.", point="A pentagon has 5 sides.", steps=["Touch one side.", "Count each side once.", "5 sides."],
             ell="Frame: “It has ___ sides.”", tier2="Mark each side with a pencil check.", watch="Counting a side twice. Response: “Start with a tick mark.”", tools=[SH("pentagon")]),
        dict(intro="We find the straight one.", point="B is straight; A curves.", steps=["Look at A: it bends.", "Look at B: it does not bend.", "Circle B."],
             ell="Gesture straight and curved. Frame: “___ is straight.”", tier2="Lay a ruler on each.", watch="Circling A. Response: “Does a ruler fit along it?”",
             stuck="Gate: if straight versus curved is unclear, sort straws and pipe cleaners."),
    ],
    "ido": [
        dict(intro="We name a figure with 2 endpoints.", point="2 endpoints: a line segment, CD.", steps=["Look at the ends: 2 dots.", "No arrows.", "It is a line segment."],
             say="“Dot here, dot here. It stops at both ends.”", student="“This is a line segment. It has 2 endpoints.”",
             ell="Gesture two fists. Frame: “This is a ___.”", tier2="Forced choice: “Dots or arrows at the ends?”",
             watch="Calling it a line. Response: “A line has arrows. Look at the ends.”", tools=[GR]),
        dict(intro="We name a ray.", point="1 endpoint at P, arrow past Q: ray PQ.", steps=["Find the endpoint: P.", "Find the arrow: past Q.", "Name it from the endpoint: ray PQ."],
             say="“A ray starts at its endpoint. Say that letter first.”", student="“This is ray PQ.”",
             ell="Frame: “Ray ___ starts at ___.”", tier2="Trace from P with a finger toward the arrow.",
             watch="Writing QP. Response: “Start at the endpoint.”", tools=[GR]),
        dict(intro="We draw a line through A and B.", point="A ruler through both points, then an arrow at each end.", steps=["Put the ruler on A and B.", "Draw past both points.", "Add an arrow at each end."],
             say="“A line goes on forever, so it goes past A and past B.”", student="“I drew line AB. It has 2 arrows.”",
             ell="Model each step with words: ruler, draw, arrows.", tier2="Hold the ruler for the student; they draw.",
             watch="Stopping at A and B. Response: “That is a segment. Draw past and add arrows.”", tools=[DT]),
    ],
    "wedo": [
        dict(intro="We find the ray.", point="B: 1 endpoint and 1 arrow.", steps=["Look at the ends of A, B and C.", "B has 1 dot and 1 arrow.", "Circle B."],
             ell="Partners: A points to the ends, B names it.", tier2="Cover two figures; check one at a time.",
             watch="Circling C (the line). Response: “Count the arrows: 1 or 2?”"),
        dict(intro="We draw a ray from C through D.", point="Start at C, go through D, arrow past D.", steps=["Ruler on C and D.", "Start at C.", "Draw past D. Add 1 arrow."],
             ell="Frame: “Ray CD starts at C.”", tier2="Draw a light guide line first.",
             watch="Arrow at C. Response: “C is the endpoint. The arrow is past D.”", tools=[DT]),
        dict(intro="We count the line segments.", point="4 sides and 1 diagonal: 5 line segments.", steps=["Count the 4 sides.", "Count the line inside.", "5 line segments."],
             ell="Frame: “There are ___ line segments.”", tier2="Color each segment a different color as you count.",
             watch="Forgetting the line inside. Response: “Is the line inside a segment too? Look at its ends.”", tools=[GR]),
        dict(intro="We check what Talal says.", point="It has an arrow, so it is a ray, not a line segment.", steps=["Look at the ends.", "1 endpoint, 1 arrow.", "Circle No: it is a ray."],
             say="“Does it stop at both ends?”", student="“No. It is a ray. It has 1 arrow.”",
             ell="Frame: “I do not agree because ___.”", tier2="Gesture: fist and pointing hand.",
             watch="Agreeing because it has letters. Response: “Look at the ends, not the letters.”"),
    ],
    "youdo": [
        dict(intro="Circle the line.", point="B has 2 arrows.", steps=["1. Look at the ends of each.", "2. Find 2 arrows.", "3. Circle B."],
             tell="“A line has 2 arrows and is straight.”", ell="Frame: “___ is a line.”", tier2="Cover two figures at a time.",
             watch="Circling C (curved). Response: “Is it straight?”"),
        dict(intro="Circle the name of the figure.", point="2 arrows: a line.", steps=["1. Look at the ends.", "2. Count the arrows: 2.", "3. Circle line."],
             tell="“The dots in the middle are points on the line.”", ell="Frame: “This is a ___.”", tier2="Forced choice: “line or ray?”",
             watch="Circling line segment because of the 2 dots. Response: “Look at the ends: arrows.”"),
        dict(intro="Draw a line segment from E to F.", point="Ruler from E to F, stop at both points.", steps=["1. Ruler on E and F.", "2. Draw from E to F.", "3. Stop at F. No arrows."],
             tell="“Stop at the points.”", ell="Frame: “I drew line segment EF.”", tier2="Hold the ruler still with a partner.",
             watch="Adding arrows. Response: “A segment stops at both ends.”", tools=[DT]),
        dict(intro="Name the line segment.", point="Its endpoints are G and H: line segment GH.", steps=["1. Find the 2 endpoints.", "2. Read their letters.", "3. Write GH."],
             tell="“Use the letters at the ends.”", ell="Frame: “This is line segment ___.”", tier2="Point to each endpoint.",
             watch="Writing one letter. Response: “A segment has 2 endpoints, so 2 letters.”"),
        dict(intro="Draw a line through J and K.", point="Ruler through J and K, past both, 2 arrows.", steps=["1. Ruler on J and K.", "2. Draw past both points.", "3. Add 2 arrows."],
             tell="“A line goes on forever both ways.”", ell="Frame: “I drew line JK.”", tier2="Draw a guide with a highlighter first.",
             watch="No arrows. Response: “How do we show forever?”", tools=[DT]),
        dict(intro="Count the line segments in the house.", point="4 in the square and 2 in the roof: 6.", steps=["1. Count the square: 4.", "2. Count the roof: 2.", "3. 6 line segments."],
             tell="“Count each segment once.”", ell="Frame: “There are ___ line segments.”", tier2="Check off each segment as you count.",
             watch="Counting 7 (the top side twice). Response: “The roof sits on the top side. Count it once.”", tools=[GR]),
        dict(intro="Count the rays.", point="3 rays start at point O.", steps=["1. Find the endpoint O.", "2. Follow each path to its arrow.", "3. 3 rays."],
             tell="“Every ray starts at O.”", ell="Frame: “There are ___ rays.”", tier2="Trace each ray from O with a finger.",
             watch="Counting the arrows and O: 4. Response: “Count the paths with arrows.”", reveals="Sees rays that share an endpoint."),
        dict(intro="Draw ray MN, then line segment NP.", point="Ray: start at M, arrow past N. Segment: N to P, no arrows.", steps=["1. Ruler on M and N.", "2. Draw from M past N. Add 1 arrow.", "3. Ruler on N and P. Draw N to P."],
             tell="“Read each part. Do one at a time.”", ell="Frame: “I drew ray ___ and line segment ___.”", tier2="Cover part 2 until part 1 is done.",
             watch="Arrow on the segment. Response: “Which one is the ray?”", tools=[DT], reveals="Draws two figures from words."),
    ],
    "exit": [
        dict(intro="Circle the ray.", point="C: 1 endpoint and 1 arrow.", ell="Read aloud. Frame: “___ is a ray.”", tier2="Cover two figures at a time.",
             watch="Circling A (the line). Response: “Count the arrows.”", reveals="Knows a ray has 1 endpoint."),
        dict(intro="Draw a line segment from R to S.", point="Straight, from R to S, no arrows.", ell="Frame: “I drew line segment RS.”", tier2="Hold the ruler for the student.",
             watch="Arrows at the ends. Response: “A segment stops.”", reveals="Draws a line segment with a ruler.", tools=[DT]),
    ],
}


# ---- 26 Nov (QA qw7): Visual / concrete support card on every problem; tools pre-loaded with each problem's points
def S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def CG(pts, cols=8, rows=4):
    """the coordinate grid tool with the problem's labeled points (dot paper rows count from the top)."""
    return {"k": "coordgrid", "xmax": cols - 1, "ymax": rows - 1, "points": [[c, rows - 1 - r, lab] for (c, r), lab in pts.items()]}


RUL = lambda n=10: {"k": "ruler", "unit": "cm", "length": 15, "start": 0, "end": n, "object": "stick"}
P_AB, P_CD, P_EF = {(1, 2): "A", (5, 1): "B"}, {(1, 1): "C", (5, 2): "D"}, {(1, 1): "E", (6, 2): "F"}
P_JK, P_MNP, P_RS = {(2, 2): "J", (5, 1): "K"}, {(0, 2): "M", (3, 1): "N", (6, 2): "P"}, {(1, 2): "R", (5, 1): "S"}
SUP = {
    "prereq": [
        S(["Hold a hexagon pattern block.", "Put a counter on each corner (vertex).", "Count the counters: 6."], ["Draw the hexagon. Dot and number each vertex."],
          "“A vertex is where 2 sides meet.”", [SH("hexagon")]),
        S(["Hold a pentagon shape.", "Run a finger along each side; count: 5."], ["Draw the pentagon. Check off each side as you count."],
          "“Count each side once.”", [SH("pentagon")]),
        S(["Lay a straw and a pipe cleaner bent in a curve.", "Put a ruler along each. It fits the straw only."], ["Trace B with a ruler. Try A: it bends away."],
          "“Straight: a ruler fits all along it.”", [RUL(8)]),
    ],
    "ido": [
        S(["Put 2 sticky dots on the desk: C and D.", "Lay a straw from C to D. It stops at both dots."], ["Draw the dots C and D. Join them with a ruler. No arrows."],
          "“It stops at both ends: 2 endpoints. A line segment.”", [CG({(1, 1): "C", (5, 1): "D"}, 7, 3), RUL(8)]),
        S(["Put a sticky dot P on the desk edge and a dot Q.", "Lay string from P through Q and off the far edge: it keeps going."],
          ["Draw P and Q. Draw from P through Q. Add 1 arrow past Q."], "“A ray starts at its endpoint and goes on forever one way. Say the endpoint first: ray PQ.”",
          [CG({(1, 1): "P", (5, 1): "Q"}, 7, 3)]),
        S(["Put sticky dots A and B on paper.", "Lay a long straw across both, past each dot.", "Draw along it and add 2 arrows."],
          ["Ruler on A and B. Draw past both. Arrows at both ends."], "“A line goes on forever both ways.”", [CG(P_AB)]),
    ],
    "wedo": [
        S(["Make each figure with a straw: stick a dot where it stops, a paper arrow where it goes on.", "Find the one with 1 dot and 1 arrow: B."],
          ["Circle the ends of A, B and C: dot or arrow?"], "“A ray: 1 endpoint and 1 arrow.”", [RUL(8)]),
        S(["Put sticky dots C and D.", "Lay string from C through D and past it."], ["Ruler on C and D. Start at C, draw past D, 1 arrow."],
          "“The ray starts at C, so C has no arrow.”", [CG(P_CD)]),
        S(["Make the rectangle with 5 straws: 4 sides and 1 inside.", "Count the straws: 5."], ["Color each segment a different color as you count."],
          "“Each straight path between 2 dots is a line segment.”", [{"k": "shapes2d", "shape": "rectangle", "show": ["sides", "vertices"]}]),
        S(["Make it with a straw: a dot at G, a paper arrow past H.", "Does it stop at both ends? No."], ["Circle the ends: 1 dot, 1 arrow."],
          "“It goes on past H, so it is a ray, not a segment.”", [CG({(1, 1): "G", (5, 1): "H"}, 7, 3)]),
    ],
    "youdo": [
        S(["Make A, B and C with straws, dots and paper arrows (C with a pipe cleaner).", "Find the straight one with 2 arrows: B."],
          ["Circle the ends of each figure."], "“A line is straight with 2 arrows.”", [RUL(8)]),
        S(["Make it with a straw and 2 paper arrows.", "The dots E and F are points on it; the ends have arrows."], ["Circle each end: arrow, arrow."],
          "“2 arrows: a line. The dots are points on the line.”", [CG({(1, 1): "E", (5, 1): "F"}, 7, 3)]),
        S(["Put sticky dots E and F.", "Lay a straw from E to F. Stop at F."], ["Ruler on E and F. Draw from E to F. No arrows."],
          "“A segment stops at both points.”", [CG(P_EF), RUL(8)]),
        S(["Put a straw between 2 sticky dots G and H.", "Read the letters at the 2 ends: G and H."], ["Circle the 2 endpoints. Write their letters."],
          "“2 endpoints: 2 letters, GH.”", [CG({(0, 0): "G", (5, 2): "H"}, 7, 3)]),
        S(["Put sticky dots J and K.", "Lay a long straw across both, past each dot."], ["Ruler on J and K. Draw past both. 2 arrows."],
          "“A line goes on forever both ways.”", [CG(P_JK)]),
        S(["Make the house with 6 straws: 4 for the square, 2 for the roof.", "Count the straws: 6."], ["Check off each segment once as you count."],
          "“The roof sits on the top side. Count that side once.”", [{"k": "shapes2d", "shapes": ["square", "triangle"], "show": ["sides"]}]),
        S(["Put a sticky dot O. Lay 3 strings from O, each off the desk edge.", "Count the strings: 3 rays."], ["Trace each path from O to its arrow. Number them 1, 2, 3."],
          "“Every ray starts at O and has 1 arrow.”", [{"k": "angle", "deg": 80}]),
        S(["Put sticky dots M, N, P.", "String from M through N and past it (ray).", "Straw from N to P, stop at P (segment)."],
          ["Ruler: M to past N, 1 arrow.", "Ruler: N to P, no arrows."], "“Do one at a time. Ray: 1 arrow. Segment: no arrows.”", [CG(P_MNP)]),
    ],
    "exit": [
        S(["Make A, B and C with straws, dots and paper arrows.", "Find 1 dot and 1 arrow: C."], ["Circle the ends of each figure."],
          "“A ray: 1 endpoint and 1 arrow.”", [RUL(8)]),
        S(["Put sticky dots R and S.", "Lay a straw from R to S. Stop at S."], ["Ruler on R and S. Draw R to S. No arrows."],
          "“A segment stops at both points.”", [CG(P_RS, 7, 3), RUL(8)]),
    ],
}
for _sec, _l in SUP.items():
    for _d, _s in zip(NOTES[_sec], _l):
        _d["support"] = _s
        if _d.get("tools") in ([GR], [DT]): _d["tools"] = _s["tools"]      # generic grid / dot paper -> this problem's points
        _d.setdefault("tools", _s["tools"])
finish(L, NOTES)

L["warm4_guides"] = [
    _gd(intro="In this box we multiply 9 × 6.", steps=["Find column 9 on the chart.", "Go down to row 6.", "Write 54."],
        point="9 × 6 is 9 groups of 6. 10 groups of 6 are 60; take away 6: 54.", ell="Frame: “9 times 6 is 54.”",
        tier2="Use 10 × 6 = 60, then take away 6.", watch="Writing 56 or 45. Response: “Count 9 groups of 6.”",
        tools=[{"k": "multchart", "col": 9, "hit": [6, 9]}, {"k": "array", "rows": 9, "cols": 6, "showTotal": True}],
        support=S(["Make 10 rows of 6 counters: 60.", "Take 1 row away: 60 − 6 = 54."], ["Draw a 9 by 6 array. Split after 5 rows: 30 + 24."],
                  "“9 sixes is 10 sixes take away 6.”", [{"k": "array", "rows": 9, "cols": 6, "split": 5, "showTotal": True}])),
    _gd(intro="In this box we write the decimal shaded.", steps=["The grid has 100 squares: 10 columns.", "3 columns are shaded: 3 tenths.", "Write 0.3."],
        point="Each column is 1 tenth of the whole grid. 3 columns is 3 tenths: 0.3.", ell="Frame: “3 tenths is 0.3.”",
        tier2="Count the shaded columns with a finger.", watch="Writing 3 or 0.03. Response: “How many tenths? Write it after the decimal point.”",
        tools=[{"k": "decimalgrid", "grid": 100, "shaded": 30, "show": "hidden"}],
        support=S(["Lay 3 tenth strips on a 10-strip whole.", "Count: 3 tenths."], ["Shade 3 columns of a 100 grid. Write 3 tenths = 0.3."],
                  "“3 tenths: the 3 goes in the tenths place.”", [{"k": "decimalgrid", "grid": 100, "shaded": 30, "show": "hidden"}])),
    _gd(intro="In this box we subtract 702 − 358.", steps=["Ones: 2 − 8. Tens are 0: exchange 1 hundred for 10 tens, then 1 ten for 10 ones.", "Ones 12 − 8 = 4. Tens 9 − 5 = 4. Hundreds 6 − 3 = 3.", "Write 344."],
        point="When a place does not have enough, we exchange from the next place. The number stays the same.", ell="Frame: “702 − 358 = 344.”",
        tier2="Build 702 with base 10 and take away 358.", watch="Writing 456 (took 2 from 8). Response: “Start with the top number. Exchange.”",
        tools=[{"k": "column", "op": "-", "a": 702, "b": 358}],
        support=S(["Build 702 with base 10.", "Exchange 1 hundred for 10 tens, 1 ten for 10 ones.", "Take away 358. Count: 344."],
                  ["Number line: 358 to 400 is 42, 400 to 700 is 300, 700 to 702 is 2.", "42 + 300 + 2 = 344."], "“Exchange, then subtract each place.”",
                  [{"k": "column", "op": "-", "a": 702, "b": 358}, {"k": "numberline", "from": 350, "to": 710, "step": 10, "labels": "ends", "open": True, "jumps": [[358, 400, "42"], [400, 700, "300"], [700, 702, "2"]]}])),
    _gd(intro="In this box we find 1 quarter of 20.", steps=["Share 20 into 4 equal groups.", "Each group has 5.", "Write 5."],
        point="1 quarter means 1 of 4 equal groups. 20 shared into 4 groups is 5 in each.", ell="Frame: “1 quarter of 20 is 5.”",
        tier2="Share 20 counters into 4 cups.", watch="Writing 4 or 16. Response: “How many in 1 group?”",
        tools=[{"k": "equalgroups", "groups": 4, "each": 5, "total": 20}],
        support=S(["Share 20 counters into 4 cups, 1 at a time.", "Count 1 cup: 5."], ["Bar model: 20 split into 4 equal parts. 1 part is 5."],
                  "“1 quarter is 1 of 4 equal groups.”", [{"k": "equalgroups", "groups": 4, "each": 5, "total": 20}, {"k": "barmodel", "mode": "share", "total": 20, "groups": 4, "each": "?", "answer": 5}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g


# ---- best tools (BESTTOOLS.md, Tim 27 Nov): 2-3 ranked tools per problem, pre-loaded; support card concrete/visual tools ----
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "col": 9, "hit": [6, 9]}, {"k": "array", "rows": 9, "cols": 6, "showTotal": True}, {"k": "countingstick", "step": 9}],
        [{"k": "decimalgrid", "grid": 100, "shaded": 30, "show": "hidden"}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.3"}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 2, "labels": "ends", "marks": ["0.3"]}],
        [{"k": "column", "op": "-", "a": 702, "b": 358}, {"k": "base10", "a": 702, "b": 358, "op": "-"}, {"k": "pvchart", "digits": "702"}],
        [{"k": "equalgroups", "groups": 4, "each": 5, "total": 20}, {"k": "barmodel", "mode": "share", "total": 20, "groups": 4, "each": "?", "answer": 5}, {"k": "sharemat", "total": 20, "groups": 4, "mode": "share", "answer": 5}],
    ],
    "prereq": [
        [{"k": "shapes2d", "shapes": ["hexagon"], "show": ["sides", "vertices"]}, {"k": "geoboard", "size": 5}],
        [{"k": "shapes2d", "shapes": ["pentagon"], "show": ["sides", "vertices"]}, {"k": "geoboard", "size": 5}],
        [{"k": "ruler", "unit": "cm", "length": 15, "start": 0, "end": 8, "object": "stick"}, {"k": "numberline", "from": 0, "to": 15, "step": 1, "labels": "all", "marks": [8]}],
    ],
    "ido": [
        [{"k": "coordgrid", "xmax": 6, "ymax": 2, "points": [[1, 1, "C"], [5, 1, "D"]]}, {"k": "ruler", "unit": "cm", "length": 15, "start": 0, "end": 8, "object": "stick"}, {"k": "numberline", "from": 0, "to": 15, "step": 1, "labels": "all", "marks": [8]}],
        [{"k": "coordgrid", "xmax": 6, "ymax": 2, "points": [[1, 1, "P"], [5, 1, "Q"]]}, {"k": "ruler", "unit": "cm", "length": 10, "start": 0, "end": 6, "object": "stick"}],
        [{"k": "coordgrid", "xmax": 7, "ymax": 3, "points": [[1, 1, "A"], [5, 2, "B"]]}, {"k": "ruler", "unit": "cm", "length": 10, "start": 0, "end": 6, "object": "stick"}],
    ],
    "wedo": [
        [{"k": "ruler", "unit": "cm", "length": 15, "start": 0, "end": 8, "object": "stick"}, {"k": "numberline", "from": 0, "to": 15, "step": 1, "labels": "all", "marks": [8]}],
        [{"k": "coordgrid", "xmax": 7, "ymax": 3, "points": [[1, 2, "C"], [5, 1, "D"]]}, {"k": "ruler", "unit": "cm", "length": 10, "start": 0, "end": 6, "object": "stick"}],
        [{"k": "shapes2d", "shape": "rectangle", "show": ["sides", "vertices"]}, {"k": "geoboard", "size": 5}],
        [{"k": "coordgrid", "xmax": 6, "ymax": 2, "points": [[1, 1, "G"], [5, 1, "H"]]}, {"k": "ruler", "unit": "cm", "length": 10, "start": 0, "end": 6, "object": "stick"}],
    ],
    "youdo": [
        [{"k": "ruler", "unit": "cm", "length": 15, "start": 0, "end": 8, "object": "stick"}, {"k": "numberline", "from": 0, "to": 15, "step": 1, "labels": "all", "marks": [8]}],
        [{"k": "coordgrid", "xmax": 6, "ymax": 2, "points": [[1, 1, "E"], [5, 1, "F"]]}, {"k": "ruler", "unit": "cm", "length": 10, "start": 0, "end": 6, "object": "stick"}],
        [{"k": "coordgrid", "xmax": 7, "ymax": 3, "points": [[1, 2, "E"], [6, 1, "F"]]}, {"k": "ruler", "unit": "cm", "length": 15, "start": 0, "end": 8, "object": "stick"}, {"k": "numberline", "from": 0, "to": 15, "step": 1, "labels": "all", "marks": [8]}],
        [{"k": "coordgrid", "xmax": 6, "ymax": 2, "points": [[0, 2, "G"], [5, 0, "H"]]}, {"k": "ruler", "unit": "cm", "length": 10, "start": 0, "end": 6, "object": "stick"}],
        [{"k": "coordgrid", "xmax": 7, "ymax": 3, "points": [[2, 1, "J"], [5, 2, "K"]]}, {"k": "ruler", "unit": "cm", "length": 10, "start": 0, "end": 6, "object": "stick"}],
        [{"k": "shapes2d", "shapes": ["square", "triangle"], "show": ["sides"]}, {"k": "geoboard", "size": 5}],
        [{"k": "angle", "deg": 80}, {"k": "protractor", "deg": 80}],
        [{"k": "coordgrid", "xmax": 7, "ymax": 3, "points": [[0, 1, "M"], [3, 2, "N"], [6, 1, "P"]]}, {"k": "ruler", "unit": "cm", "length": 10, "start": 0, "end": 6, "object": "stick"}],
    ],
    "exit": [
        [{"k": "ruler", "unit": "cm", "length": 15, "start": 0, "end": 8, "object": "stick"}, {"k": "numberline", "from": 0, "to": 15, "step": 1, "labels": "all", "marks": [8]}],
        [{"k": "coordgrid", "xmax": 6, "ymax": 2, "points": [[1, 0, "R"], [5, 1, "S"]]}, {"k": "ruler", "unit": "cm", "length": 15, "start": 0, "end": 8, "object": "stick"}, {"k": "numberline", "from": 0, "to": 15, "step": 1, "labels": "all", "marks": [8]}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "array", "rows": 9, "cols": 6, "split": 5, "showTotal": True}, {"k": "array", "rows": 9, "cols": 6, "split": 5, "showTotal": True}),
        ({"k": "decimalgrid", "grid": 100, "shaded": 30, "show": "hidden"}, {"k": "decimalgrid", "grid": 100, "shaded": 30, "show": "hidden"}),
        ([{"k": "base10", "a": 702, "b": 358, "op": "-"}, {"k": "pvchart", "digits": "702"}], {"k": "numberline", "from": 350, "to": 710, "step": 10, "labels": "ends", "open": True, "jumps": [[358, 400, "42"], [400, 700, "300"], [700, 702, "2"]]}),
        ([{"k": "fractionofset", "total": 20, "num": 1, "den": 4}, {"k": "equalgroups", "groups": 4, "each": 5, "total": 20}], {"k": "barmodel", "mode": "share", "total": 20, "groups": 4, "each": "?", "answer": 5}),
    ],
    "prereq": [
        ({"k": "shapes2d", "shapes": ["hexagon"], "show": ["sides", "vertices"]}, {"k": "shapes2d", "shapes": ["hexagon"], "show": ["sides", "vertices"]}),
        ({"k": "shapes2d", "shapes": ["pentagon"], "show": ["sides", "vertices"]}, {"k": "shapes2d", "shapes": ["pentagon"], "show": ["sides", "vertices"]}),
        ({"k": "ruler", "unit": "cm", "length": 15, "start": 0, "end": 8, "object": "stick"}, {"k": "numberline", "from": 0, "to": 15, "step": 1, "labels": "all", "marks": [8]}),
    ],
    "ido": [
        ({"k": "coordgrid", "xmax": 6, "ymax": 2, "points": [[1, 1, "C"], [5, 1, "D"]]}, {"k": "ruler", "unit": "cm", "length": 15, "start": 0, "end": 8, "object": "stick"}),
        ({"k": "coordgrid", "xmax": 6, "ymax": 2, "points": [[1, 1, "P"], [5, 1, "Q"]]}, {"k": "ruler", "unit": "cm", "length": 10, "start": 0, "end": 6, "object": "stick"}),
        ({"k": "coordgrid", "xmax": 7, "ymax": 3, "points": [[1, 1, "A"], [5, 2, "B"]]}, {"k": "ruler", "unit": "cm", "length": 10, "start": 0, "end": 6, "object": "stick"}),
    ],
    "wedo": [
        ({"k": "ruler", "unit": "cm", "length": 15, "start": 0, "end": 8, "object": "stick"}, {"k": "numberline", "from": 0, "to": 15, "step": 1, "labels": "all", "marks": [8]}),
        ({"k": "coordgrid", "xmax": 7, "ymax": 3, "points": [[1, 2, "C"], [5, 1, "D"]]}, {"k": "ruler", "unit": "cm", "length": 10, "start": 0, "end": 6, "object": "stick"}),
        ({"k": "shapes2d", "shape": "rectangle", "show": ["sides", "vertices"]}, [{"k": "symmetry", "shape": "rectangle", "line": "vertical"}, {"k": "shapes2d", "shape": "rectangle", "show": ["sides", "vertices"]}]),
        ({"k": "coordgrid", "xmax": 6, "ymax": 2, "points": [[1, 1, "G"], [5, 1, "H"]]}, {"k": "ruler", "unit": "cm", "length": 10, "start": 0, "end": 6, "object": "stick"}),
    ],
    "youdo": [
        ({"k": "ruler", "unit": "cm", "length": 15, "start": 0, "end": 8, "object": "stick"}, {"k": "numberline", "from": 0, "to": 15, "step": 1, "labels": "all", "marks": [8]}),
        ({"k": "coordgrid", "xmax": 6, "ymax": 2, "points": [[1, 1, "E"], [5, 1, "F"]]}, {"k": "ruler", "unit": "cm", "length": 10, "start": 0, "end": 6, "object": "stick"}),
        ({"k": "coordgrid", "xmax": 7, "ymax": 3, "points": [[1, 2, "E"], [6, 1, "F"]]}, {"k": "ruler", "unit": "cm", "length": 15, "start": 0, "end": 8, "object": "stick"}),
        ({"k": "coordgrid", "xmax": 6, "ymax": 2, "points": [[0, 2, "G"], [5, 0, "H"]]}, {"k": "ruler", "unit": "cm", "length": 10, "start": 0, "end": 6, "object": "stick"}),
        ({"k": "coordgrid", "xmax": 7, "ymax": 3, "points": [[2, 1, "J"], [5, 2, "K"]]}, {"k": "ruler", "unit": "cm", "length": 10, "start": 0, "end": 6, "object": "stick"}),
        ({"k": "shapes2d", "shapes": ["square", "triangle"], "show": ["sides"]}, [{"k": "symmetry", "shape": "square", "line": "vertical"}, {"k": "shapes2d", "shapes": ["square", "triangle"], "show": ["sides"]}]),
        ({"k": "angle", "deg": 80}, {"k": "protractor", "deg": 80}),
        ({"k": "coordgrid", "xmax": 7, "ymax": 3, "points": [[0, 1, "M"], [3, 2, "N"], [6, 1, "P"]]}, {"k": "ruler", "unit": "cm", "length": 10, "start": 0, "end": 6, "object": "stick"}),
    ],
    "exit": [
        ({"k": "ruler", "unit": "cm", "length": 15, "start": 0, "end": 8, "object": "stick"}, {"k": "numberline", "from": 0, "to": 15, "step": 1, "labels": "all", "marks": [8]}),
        ({"k": "coordgrid", "xmax": 6, "ymax": 2, "points": [[1, 0, "R"], [5, 1, "S"]]}, {"k": "ruler", "unit": "cm", "length": 15, "start": 0, "end": 8, "object": "stick"}),
    ],
})
# ---- end best tools ----
