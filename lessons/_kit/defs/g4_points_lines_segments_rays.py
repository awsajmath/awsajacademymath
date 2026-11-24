"""G4 · Points, lines, line segments and rays. Custom CCSS lesson #29 (4.G.A.1, first part).
No White Rose step exists. Sources: the CCSS standard 4.G.A.1 (draw points, lines, line segments and rays; identify
them in two-dimensional figures; angles and parallel and perpendicular lines come in the next lessons) and its Essential
Element M.EE.4.G.1 (recognize parallel lines and intersecting lines) for the Tier 2 notes. Pictures: our own drawings:
black dots for points with capital letters, line segments with 2 endpoints, rays with 1 endpoint and 1 arrow, lines
with 2 arrows; dot paper with labeled points to draw on; shapes made of line segments to count."""
import math
import svg
from lessons import BOX, SBOX, choices, _gd
from defs._cc_b4 import (figure, lettered, dotpaper, side, frame, finish, sheet_guide, warm_guide, grid100, counters, xeq, T, _arrowhead, INK)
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
    wrm="Custom CCSS lesson · #29",
    student_intro="In this lesson we will draw and name points, lines, line segments and rays.",
    warm4=[
        dict(q='<p class="big">9 × 6 =</p>', a="54", slide="9 × 6 = ___", strand="Multiply", when="fluency", calc=True),
        dict(q=f'Find the percent shaded.<div class="vis">{grid100(3, 0, cell=14)}</div><p class="frame">{BOX} %</p>', a="30%",
             slide="What percent of the grid is shaded?", strand="Percents", when="last week"),
        dict(q='<p class="big">2,465 × 3 =</p>', a="7,395", slide="2,465 × 3 = ___", strand="Multiply", when="last term", calc=True),
        dict(q=f'Find 3/4 of 20.<div class="vis">{counters(4, 5, 1, r=15, cols=2, ggap=16)}</div><p class="frame">{BOX}</p>', a="15",
             slide="Find 3/4 of 20.", strand="Fractions", when="last month"),
    ],
    prereq=[
        dict(q=f'Count the sides.<div class="vis">{poly(5)}</div><p class="frame">{BOX} sides</p>', a="5 sides", slide="How many sides does a pentagon have?"),
        dict(q=f'Count the vertices.<div class="vis">{poly(6, fill="#fde2c8")}</div><p class="frame">{BOX} vertices</p>', a="6 vertices", slide="How many vertices does a hexagon have?"),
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
        dict(prompt="Count the line segments.", svg=RECT_DIAG, work=frame(f'{BOX} line segments'), a="5 line segments"),
        dict(prompt="Tiny says this is a line segment. Is Tiny right?", svg=figure("ray", labs=("G", "H")),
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
        dict(stars=2, prompt="Count the line segments.", svg=HOUSE, work=frame(f'{BOX} line segments'), a="6 line segments"),
        dict(stars=3, prompt="Count the rays.", svg=rays_from([20, 100, 160]), work=frame(f'{BOX} rays'), a="3 rays"),
        dict(stars=3, prompt="1. Draw a ray from M through N. 2. Draw a line segment from N to P.", svg=dotpaper({(0, 2): "M", (3, 1): "N", (6, 2): "P"}),
             a="Ray MN (arrow past N); line segment NP (no arrows)"),
    ],
    exit=[
        dict(wide=True, prompt="Circle the ray.", svg=lettered(U("line", 60, 200), U("segment"), U("ray", x2=200)),
             work=choices(["A", "B", "C"]), a="C"),
        dict(wide=True, prompt="Draw a line segment from R to S.", svg=dotpaper({(1, 2): "R", (7, 1): "S"}, cols=10, rows=3), a="A straight segment from R to S, no arrows"),
    ],
)

L["guide_src"] = "Awsaj custom guide (Guide D format) · 4.G.A.1"
L["guide_url"] = ""
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>Look at the ends: 2 endpoints is a line segment, 1 endpoint and 1 arrow is a ray, 2 arrows is a line: “This is a ___. It has ___ endpoints.”</p>
<div class="dnm"><b>Do not miss:</b> an arrow means it goes on forever; a ray is named from its endpoint first (ray PQ starts at P). Use a ruler for every straight drawing.</div>
<h4>Key model</h4><p>Black dots with capital letters, straight paths, arrows only where the path goes on forever.</p>
<h4>Avoid</h4><p>Angles, parallel and perpendicular lines (next lessons). Symbol notation.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes, easy to hard. 4 minutes. Rotate: multiply facts, percents, multiply, fractions.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Count sides.</li><li>Count vertices.</li><li>Straight or curved.</li></ul>
<div class="dnm"><b>Gate:</b> if “vertex” is not secure, trace shapes with a finger and touch each corner.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>line segment</b> = a straight path with 2 endpoints</li><li><b>ray</b> = 1 endpoint and 1 arrow</li><li><b>line</b> = 2 arrows: it goes on forever both ways</li></ul>
<h4>Teacher words</h4><ul><li>“Look at the ends. Dot or arrow?”</li><li>“An arrow means it goes on forever.”</li></ul>
<h4>Routine</h4><p>Gesture: two fists (segment), one fist and one pointing hand (ray), two pointing hands (line). Choral, partner, alone.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Name a line segment.</li><li>Name a ray from its endpoint.</li><li>Draw a line through 2 points with a ruler.</li></ol>
<h4>Watch for</h4><ul><li><b>Ray named backwards</b> (QP): “Start at the endpoint.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>A points to the ends, B says the name; then swap.</p>
<h4>Watch for</h4><ul><li><b>A line drawn without arrows</b>: “A line goes on forever. Show it with 2 arrows.”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Rulers on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: one name problem and one draw problem. Leave the ★★★ problems for later.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>Circle the ray: C. Shows: 1 endpoint, 1 arrow.</li><li>Draw line segment RS. Shows: 2 endpoints, no arrows, straight.</li></ul>
<h4>Show call</h4><p>Show a line drawn with no arrows. “Is it a line? What is missing?”</p>""",
    "Sheet": sheet_guide("“This is a ___.” “It has ___ endpoints and ___ arrows.” “Ray ___ starts at ___.”", "Rulers, dot paper, sticky dots for points, string for a line."),
}
L["warm_guide"] = warm_guide(["multiply facts", "percents", "multiply", "fractions"], "Give a multiplication chart for box 1 and counters for box 4.")
L["learn_guide"] = _gd(
    intro="In this lesson we will draw and name points, lines, line segments and rays.",
    point="Look at the ends: 2 endpoints, 1 endpoint and 1 arrow, or 2 arrows.",
    ell="Pre-teach line segment, ray, line with the hand gestures. Frame: “This is a ___. It has ___ endpoints.”",
    student="“This is a ray. It has 1 endpoint and 1 arrow.” Choral, partner, alone.",
    tier2="EE access (M.EE.4.G.1): use string between two sticky dots (segment); hold one end and pull the string past the edge of the table (ray).",
    watch="Students who call every straight path a line. Response: “Look at the ends. Dot or arrow?”")

finish(L, {
    "prereq": [
        dict(intro="We count the sides.", point="A pentagon has 5 sides.", steps=["Touch one side.", "Count each side once.", "5 sides."],
             ell="Frame: “It has ___ sides.”", tier2="Mark each side with a pencil tick.", watch="Counting a side twice. Response: “Start with a tick.”", tools=[SH("pentagon")]),
        dict(intro="We count the vertices.", point="A hexagon has 6 vertices.", steps=["Find a corner.", "Count each corner once.", "6 vertices."],
             ell="Point and say “vertex”. Frame: “It has ___ vertices.”", tier2="Put a counter on each vertex.", watch="Counting sides instead. Response: “Vertices are the corners.”", tools=[SH("hexagon")]),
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
        dict(intro="We check what Tiny says.", point="It has an arrow, so it is a ray, not a line segment.", steps=["Look at the ends.", "1 endpoint, 1 arrow.", "Circle No: it is a ray."],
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
             tell="“Count each segment once.”", ell="Frame: “There are ___ line segments.”", tier2="Tick each segment as you count.",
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
})
