"""Kindergarten · Compose shapes from smaller shapes.
Custom CCSS lesson #4 (K.G.B.6: compose simple shapes to form larger shapes, e.g. "Can you join these two
triangles with full sides touching to make a rectangle?"). No White Rose step exists. The site lists no Essential
Element for K.G.B.6, so the Tier 2 access notes use real pattern blocks or paper shapes to join before the pictures.
Pictures are our own: piece + piece = shape, shapes with their pieces shown dashed, outlines to split with a line."""
import svg
from lessons import _gd
from defs._cc_b1 import (w4, tiles, piece, plus, outline, shapes_row, reg, sq, tri, rect, fr, choices, vis, big,
                         TRI, SQ, RECT, FILL)

TF = '<p class="frame"><span class="pick">True</span> <span class="pick">False</span></p>'
C = 60
T1, T2 = tri(0, 0, "bl"), tri(0, 0, "tr")                          # 2 halves of a square
HEXV = reg(6, rot=30)
HEX6 = [([(0, 0), HEXV[i], HEXV[(i + 1) % 6]], "yellow") for i in range(6)]
BIGTRI = [(0, 0), (2, 0), (0, 2)]
BIGTRI4 = [(tri(0, 0, "tl"), "green"), (tri(1, 0, "tl"), "green"), (tri(0, 1, "tl"), "green"), (tri(0, 0, "br"), "green")]
TSHAPE = [(0, 0), (3, 0), (3, 1), (2, 1), (2, 2), (1, 2), (1, 1), (0, 1)]


def P(pts, fill="blue", cell=C):
    return piece(pts, cell=cell, fill=fill)


def join(a, b, sign_eq=True):
    """a + b = ? (the last sign is =)."""
    import re
    s = plus(a, b, svg._svg(50, 60, '<text x="25" y="46" font-family="Andika, sans-serif" font-size="44" font-weight="700" text-anchor="middle">?</text>'))
    # make the second sign an equals sign
    idx = [m.start() for m in re.finditer(r'>\+</text>', s)]
    if len(idx) == 2:
        s = s[:idx[1]] + '>=</text>' + s[idx[1] + len('>+</text>'):]
    return s


def last_eq(s):
    """picture fixes (4 Dec): the last + sign becomes =, so a + b = the joined shape."""
    i = s.rfind('>+</text>')
    return s if i < 0 else s[:i] + '>=</text>' + s[i + len('>+</text>'):]


def stacked_q(a, b):
    """picture fixes (4 Dec): 2 pieces one on top of the other (a small gap between), then = ?"""
    q = svg._svg(50, 60, '<text x="25" y="46" font-family="Andika, sans-serif" font-size="44" font-weight="700" text-anchor="middle">?</text>')
    return last_eq(plus(svg.stack(a, b, gap=10), q))


SH = lambda *n: {"k": "shapes2d", "shapes": list(n)}

W4, WARM = w4([
    dict(q=big("5 − 1 = {B}"), a="4", slide="5 − 1 = ___", strand="Subtract", when="fluency", calc=True),
    dict(q=f'Circle the <b>smaller</b> number.{choices([19, 14])}', a="14", slide="Circle the smaller number: 19 or 14.", strand="Compare", when="last term"),
    dict(q=f'Circle the <b>shorter</b> line.{vis(svg.two_lines(False))}', a="the top line", slide="Circle the shorter line.", strand="Length", when="last month"),
    dict(q=f'Count. How many?{vis(svg.frames(1, 9, cell=20))}{big("{B}")}', a="19", slide="1 full ten frame and 9 more. How many?", strand="Place value", when="last term"),
])

L = dict(
    id="K_Compose_shapes", warm_h=30, check_h=46,
    tools=["shapes2d", "grid", "dots", "counters"],
    grade="Kindergarten",
    title="Compose shapes from smaller shapes",
    ican="I can join small shapes to make a larger shape.",
    ccss="K.G.B.6",
    wrm="Custom CCSS lesson · #4",
    warm_domains=["Subtract", "Compare", "Length", "Place value"],
    warm4=W4, warm=WARM,
    prereq=[
        dict(q=f'Circle the <b>triangle</b>.{vis(shapes_row([SQ, TRI, RECT], size=54, gap=18))}', a="the triangle (2nd shape)", slide="Circle the triangle."),
        dict(q=f'Count the sides.{vis(outline(RECT, 90, "green"))}{big("{B}")}', a="4", slide="How many sides does a rectangle have?"),
        dict(q=f'Circle the 2 shapes that are the same.{vis(shapes_row([TRI, SQ, TRI], size=50, gap=16, fills=["yellow", "blue", "yellow"]))}', a="the 2 triangles", slide="Circle the 2 shapes that are the same."),
    ],
    intro=dict(
        vocab=[("join", "put shapes side by side, sides touching"), ("piece", "one small shape"), ("larger shape", "a big shape made of pieces")],
        svg=last_eq(plus(P(T1, "yellow"), P(T2, "yellow"), tiles([(T1, "yellow"), (T2, "yellow")], cell=C), sign="+")),
        rule="Join small shapes side to side. They make a larger shape.",
        stem="___ and ___ make a ___.",
    ),
    ido=[
        dict(prompt="Circle the shape the 2 triangles make.", svg=join(P(T1, "yellow"), P(T2, "yellow")), work=choices(["square", "circle"]), a="square",
             notes="DO: Hold 2 paper triangles. Turn one. Join the long sides. SAY: “A triangle and a triangle make a square.”"),
        dict(prompt="Count the triangles in the hexagon.", svg=tiles(HEX6, cell=58, mode="dash", out=HEXV), work=fr("{S}"), a="6",
             notes="THINK ALOUD: “I see dashed lines. Each piece is a triangle.” Touch each piece and count: 1 to 6."),
    ],
    wedo=[
        dict(prompt="Circle the shape the 2 squares make.", svg=join(P(sq(0, 0), "blue"), P(sq(0, 0), "blue")), work=choices(["rectangle", "triangle"]), a="rectangle",
             notes="Partners join 2 paper squares. ASK: “How many sides now? Are they all the same?” It is a rectangle."),
        dict(prompt="Count the squares in the rectangle.", svg=tiles([(sq(i, 0), "blue") for i in range(3)], cell=C, mode="dash", out=rect(0, 0, 3, 1)), work=fr("{S}"), a="3",
             notes="Touch each piece. Choral count: 1, 2, 3."),
        dict(prompt="Draw 1 line. Make 2 triangles.", svg=tiles([(T1, "white"), (T2, "white")], cell=150, mode="outline", out=SQ), a="a line from corner to corner",
             notes="Model with a paper square: fold it corner to corner. ASK: “How many pieces? What shape is each piece?”"),
        dict(prompt="Circle the shape the 2 triangles make.", svg=join(P([(0, 1), (1, 0), (1, 1)], "green"), P([(0, 0), (1, 1), (0, 1)], "green")),
             work=choices(["triangle", "circle"]), a="a larger triangle",
             notes="Join the 2 short straight sides. ASK: “How many sides does the new shape have?” (3: a triangle.)"),
    ],
    youdo=[
        dict(stars=1, prompt="Circle the shape the 2 rectangles make.", svg=stacked_q(P(rect(0, 0, 2, 1), "pink"), P(rect(0, 0, 2, 1), "pink")), work=choices(["square", "circle"]), a="square (one rectangle on top of the other)"),
        dict(stars=1, prompt="Count the triangles in the square.", svg=tiles([(T1, "yellow"), (T2, "yellow")], cell=90, mode="dash", out=SQ), work=fr("{S}"), a="2"),
        dict(stars=1, prompt="Count the squares in the big square.", svg=tiles([(sq(i, j), "blue") for i in range(2) for j in range(2)], cell=C, mode="dash", out=rect(0, 0, 2, 2)), work=fr("{S}"), a="4"),
        dict(stars=2, prompt="Count the triangles in the big triangle.", svg=tiles(BIGTRI4, cell=C, mode="dash", out=BIGTRI), work=fr("{S}"), a="4"),
        dict(stars=2, prompt="Draw 1 line. Make 2 rectangles.", svg=tiles([(sq(0, 0), "white")], cell=100, mode="outline", out=SQ), a="a line across the middle (or down the middle)"),
        dict(stars=2, prompt="Count the squares.", svg=tiles([(sq(0, 0), "orange"), (sq(1, 0), "orange"), (sq(2, 0), "orange"), (sq(1, 1), "orange")], cell=C, mode="dash", out=TSHAPE),
             work=fr("{S}"), a="4"),
        dict(stars=3, prompt="Circle True or False. Badr joins 2 squares. Badr says: “It is a triangle.”", svg=tiles([(sq(0, 0), "blue"), (sq(1, 0), "blue")], cell=C),
             work=TF, a="False. 2 squares make a rectangle."),
        dict(stars=3, prompt="Count the triangles in the rectangle.", svg=tiles([(tri(0, 0, "bl"), "green"), (tri(0, 0, "tr"), "green"), (tri(1, 0, "br"), "green"), (tri(1, 0, "tl"), "green")],
             cell=C, mode="dash", out=rect(0, 0, 2, 1)), work=fr("{S}"), a="4"),
    ],
    exit=[
        dict(wide=True, prompt="Circle the shape the 2 triangles make.", svg=join(P([(0, 0), (2, 0), (0, 1)], "pink"), P([(2, 0), (2, 1), (0, 1)], "pink")), work=choices(["rectangle", "square"]), a="rectangle"),
        dict(wide=True, prompt="Count the squares in the rectangle.", svg=tiles([(sq(i, 0), "green") for i in range(4)], cell=C, mode="dash", out=rect(0, 0, 4, 1)), work=fr("{S}"), a="4"),
    ],
)
L["student_intro"] = "In this lesson we will join small shapes to make a larger shape."

L["guide_src"] = "Awsaj custom guide (Guide D format) · K.G.B.6"
L["guide_url"] = ""
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>Small shapes joined side to side make a larger shape: “___ and ___ make a ___.”</p>
<div class="dnm"><b>Do not miss:</b> join full sides, with no gaps and no overlaps. Turning a piece does not change it.</div>
<h4>Key model</h4><p>Paper or pattern-block triangles and squares that students can hold, turn and join; shapes with their pieces shown dashed.</p>
<h4>Avoid</h4><p>Fraction words (half, quarter): that is Grade 1. Shapes with curves.</p>
<h4>Standard</h4><p>K.G.B.6 Compose simple shapes to form larger shapes. The site lists no EE for this standard.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: subtract, compare, length, place value.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Name a triangle.</li><li>Count the sides of a rectangle.</li><li>Find 2 shapes that are the same.</li></ul>
<div class="dnm"><b>Gate:</b> if a student cannot name a triangle and a square, practice naming with real shapes first.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>join</b> = put shapes side by side, sides touching</li><li><b>piece</b> = one small shape</li><li><b>larger shape</b> = a big shape made of pieces</li></ul>
<h4>Teacher words</h4><ul><li>“Join the sides. No gaps.”</li><li>“What shape did you make?”</li><li>“How many pieces?”</li></ul>
<h4>Routine</h4><p>Hold it, join it, name it. Then the picture. Choral, partner, alone.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Join 2 triangles to make a square (turn one).</li><li>Count the triangle pieces in a hexagon.</li></ol>
<h4>Watch for</h4><ul><li><b>Pieces overlap:</b> “Sides touch. Pieces do not go on top.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>A joins 2 pieces. B names the shape: “___ and ___ make a ___.” Swap.</p>
<h4>Watch for</h4><ul><li><b>Calls the rectangle a square:</b> “Are all the sides the same?”</li><li><b>Counts a piece twice:</b> “Touch each piece once.”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep paper triangles and squares on the tables. Read each question aloud.</p>
<h4>Skip if overloaded</h4><p>Protect: join 2 pieces and name the shape; count the pieces. Leave Badr and the 4-triangle rectangle until secure.</p>""",
    "Exit": """<h4>Exit ticket (about 3 minutes)</h4><ul><li>2 triangles make a rectangle. Shows: composes a shape.</li><li>4 squares in a rectangle. Shows: sees the pieces in a larger shape.</li></ul>
<h4>Show call</h4><p>Show 2 triangles joined at a corner only. “Did they make a square? How do you know?” (No: the long sides must touch.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“___ and ___ make a ___.” “I see ___ pieces.”</p><h4>Support</h4><p>Paper shapes or pattern blocks to join on the picture.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    tier2="Read every box aloud. Help: fingers for 5 − 1; find both numbers on a number track; lay cubes along each line; count the full frame as 10.")
for p, g in zip(L["prereq"], [
    _gd(intro="In this problem we find the triangle.", steps=["Look at each shape.", "Find 3 sides.", "Circle the triangle."], tools=[SH("square", "triangle", "rectangle")],
        point="Name a triangle.", say="“Which one has 3 sides?”", ell="Point and name each shape.", tier2="Hold a real triangle next to the picture.",
        watch="Circling the square. Response: “Count the sides. A triangle has 3.”", stuck="Gate: name triangles and squares with real shapes first."),
    _gd(intro="In this problem we count the sides of a rectangle.", steps=["Trace each side.", "Count: 1, 2, 3, 4.", "Write 4."], tools=[SH("rectangle")],
        point="Count sides.", say="“Trace and count.”", ell="Gesture: slide a finger along each side.", tier2="Put a counter on each side.",
        watch="Writing 2 (long sides). Response: “Count all the sides.”"),
    _gd(intro="In this problem we find 2 shapes that are the same.", steps=["Name each shape.", "Find 2 triangles.", "Circle both."], tools=[SH("triangle", "square")],
        point="See the same shape.", say="“Which 2 are the same?”", ell="Frame: “These 2 are the same.”", tier2="Match real shapes on top of the picture.",
        watch="Circling 1 shape. Response: “Find 2.”"),
]): p["guide"] = g
L["learn_guide"] = _gd(intro="In this part we learn 3 words: join, piece and larger shape.", point="Small shapes joined side to side make a larger shape.",
                       ell="Pre-teach 3 words: join, piece, larger shape. Act out “join” with 2 paper triangles.",
                       student="“___ and ___ make a ___.” Rehearse: choral, partner, on your own.",
                       tier2="Give each student 2 paper triangles and 2 paper squares to join before any picture.")
for p, g in zip(L["ido"], [
    _gd(intro="In this problem 2 triangles make a larger shape.", steps=["Turn one triangle.", "Join the long sides.", "Count the sides: 4, all the same.", "Circle square."],
        tools=[SH("right triangle", "right triangle", "square")], point="Compose a square: when the long sides touch with no gap, the 2 triangles fill 4 equal sides and 4 corners.", say="“Join the long sides. No gaps.”", student="“A triangle and a triangle make a square.”",
        ell="Gesture: two hands come together for “join”.", tier2="Join 2 real paper triangles on the picture.", watch="Circling circle. Response: “Does it have straight sides?”"),
    _gd(intro="In this problem we count the pieces in a hexagon.", steps=["Find the dashed lines.", "Touch each piece.", "Count: 1 to 6.", "Write 6."],
        tools=[SH("hexagon", "equilateral triangle")], point="A larger shape is made of pieces: the dashed lines show where the pieces join, so we can count them inside the hexagon.", say="“Each piece is a triangle.”", student="“I see 6 triangles.”",
        ell="Teach “piece”: point to one triangle.", tier2="Put a counter on each piece.", watch="Writing 5. Response: “Start at the top. Go around once.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="In this problem 2 squares make a larger shape.", steps=["Join 2 squares side to side.", "Count the sides: 4.", "2 sides are long.", "Circle rectangle."],
        tools=[SH("square", "square", "rectangle")], point="Compose a rectangle: 2 squares side by side make 2 long sides and 2 short sides, so the new shape is not a square.", say="“Are all the sides the same?”", student="“A square and a square make a rectangle.”",
        ell="Partners say the stem together.", tier2="Join 2 real squares.", watch="Saying square. Response: “2 sides are long, 2 are short.”"),
    _gd(intro="In this problem we count the squares in a rectangle.", steps=["Find the dashed lines.", "Touch each square.", "Count: 1, 2, 3."],
        tools=[{"k": "grid", "cols": 3, "rows": 1}], point="See the pieces: each dashed line splits the rectangle, so 2 lines make 3 squares.", say="“Touch each piece once.”", student="“I see 3 squares.”",
        ell="Choral count.", tier2="Lay 3 real squares on the picture.", watch="Writing 4 (counts lines). Response: “Count the pieces, not the lines.”"),
    _gd(intro="In this problem we split a square into 2 triangles.", steps=["Find 2 corners across from each other.", "Draw 1 straight line between them.", "Count the pieces: 2 triangles."],
        tools=[SH("square", "right triangle")], point="Decompose a square: a line from corner to corner cuts it into 2 pieces with 3 sides each.", say="“Corner to corner.”", student="“I made 2 triangles.”",
        ell="Gesture: draw the line in the air.", tier2="Fold a paper square corner to corner first.", watch="A line across the middle (2 rectangles). Response: “Go corner to corner.”"),
    _gd(intro="In this problem 2 triangles make a larger triangle.", steps=["Join the 2 short straight sides.", "Count the sides of the new shape: 3.", "Circle triangle."],
        tools=[SH("right triangle", "right triangle", "triangle")], point="Compose a larger triangle: the joined sides go inside, so the new shape has only 3 outside sides.", say="“How many sides now?”", student="“2 triangles make a larger triangle.”",
        ell="Frame: “It has 3 sides.”", tier2="Join 2 real triangles.", watch="Saying square. Response: “Count the sides.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem 2 rectangles make a larger shape.", steps=["Put one rectangle on top of the other.", "Join the long sides.", "Count the sides: 4, all the same.", "Circle square."], tools=[SH("rectangle", "square")],
        point="★ Compose a square: 2 long thin rectangles joined on their long sides make 4 sides the same length.", tell="“Join the long sides. Look at the 4 sides.”", ell="Frame: “2 rectangles make a square.”", tier2="Join 2 real paper rectangles.", watch="Circling circle. Response: “Are the sides straight?”"),
    _gd(intro="In this problem we count the triangles in a square.", steps=["Find the dashed line.", "Touch each piece.", "Write 2."], tools=[SH("square", "right triangle")],
        point="★ See 2 pieces.", tell="“Count the pieces.”", ell="Frame: “I see 2 triangles.”", tier2="Lay 2 real triangles on it.", watch="Writing 1. Response: “Find the dashed line.”"),
    _gd(intro="In this problem we count the squares in a big square.", steps=["Find the dashed lines.", "Touch each small square.", "Write 4."], tools=[{"k": "grid", "cols": 2, "rows": 2}],
        point="★ See 4 pieces.", tell="“Touch each square once.”", ell="Choral count: 1, 2, 3, 4.", tier2="Put a counter in each square.", watch="Writing 2. Response: “Count the top and the bottom.”"),
    _gd(intro="In this problem we count the triangles in a big triangle.", steps=["Find the dashed lines.", "Touch each small triangle.", "Count the middle one too.", "Write 4."],
        tools=[SH("triangle", "right triangle")], point="★★ See 4 pieces.", tell="“Do not miss the middle piece.”", ell="Frame: “I see 4 triangles.”", tier2="Color each piece as you count.",
        watch="Writing 3 (misses the middle). Response: “Is there a piece in the middle?”"),
    _gd(intro="In this problem we split a square into 2 rectangles.", steps=["Find the middle of the top side.", "Draw a straight line down.", "Count: 2 rectangles."], tools=[SH("square", "rectangle")],
        point="★★ Decompose a square.", tell="“Go across the middle, not corner to corner.”", ell="Frame: “I made 2 rectangles.”", tier2="Fold a paper square in half.", watch="Corner to corner (triangles). Response: “That makes triangles. Go across.”"),
    _gd(intro="In this problem we count the squares in a new shape.", steps=["Find the dashed lines.", "Touch each square: top row, then bottom.", "Write 4."], tools=[{"k": "grid", "cols": 3, "rows": 2}],
        point="★★ Count pieces in a larger shape.", tell="“Count the top row, then the square under it.”", ell="Choral count.", tier2="Lay real squares on it.", watch="Writing 3. Response: “Look under the top row.”"),
    _gd(intro="In this problem Badr joins 2 squares. Is it a triangle?", steps=["Count the sides of the new shape: 4.", "A triangle has 3 sides.", "Circle False."], tools=[SH("square", "rectangle")],
        point="★★★ Name the larger shape.", tell="“Count the sides first.”", ell="Frame: “Badr is wrong. It is a rectangle.”", tier2="Join 2 real squares.",
        watch="Circling True. Response: “How many sides does a triangle have?”", reveals="Names a composed shape. Skip if overloaded."),
    _gd(intro="In this problem we count the triangles in a rectangle.", steps=["Find the dashed lines.", "Count the triangles in the left square: 2.", "Count the right square: 2.", "Write 4."],
        tools=[SH("rectangle", "right triangle")], point="★★★ See 4 pieces.", tell="“Count one square at a time.”", ell="Frame: “I see 4 triangles.”", tier2="Color each piece as you count.",
        watch="Writing 2. Response: “Each square has 2 triangles.”", reveals="Sees pieces inside pieces. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="In this problem 2 triangles make a larger shape.", steps=["Join the long sides.", "Count the sides: 2 long, 2 short.", "Circle rectangle."], tools=[SH("right triangle", "rectangle")],
        point="Compose a rectangle: the 2 long sides join, and the new shape has 2 long and 2 short sides.", reveals="Rectangle.", ell="Read the prompt aloud.", tier2="Allow 2 paper triangles.", watch="Circling square: 2 triangles do not always make a square. Look for 2 long and 2 short sides. Note it for tomorrow."),
    _gd(intro="In this problem we count the squares in a rectangle.", steps=["Touch each square.", "Write 4."], tools=[{"k": "grid", "cols": 4, "rows": 1}],
        point="See the pieces.", reveals="4.", ell="Read the prompt aloud.", tier2="Allow a counter in each square.", watch="Writing 5 (counts lines). Note it for tomorrow."),
]): p["guide"] = g
# QA (g6): compose before decompose; the last We Do can move off the sheet, so keep the larger-triangle join on it
L["wedo"][2], L["wedo"][3] = L["wedo"][3], L["wedo"][2]

# ---- 26 Nov (qw7 b08): Visual / concrete support card on every problem, warm-up teacher wording and tools


def S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def add_support(L, cards):
    for sec, lst in cards.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            p["guide"] = str(p["guide"]) + _gd(support=s)


PB = lambda pieces, outline=None: dict({"k": "patternblocks", "set": "blocks", "pieces": pieces}, **({"outline": outline} if outline else {}))
TG = lambda outline=None: dict({"k": "tangram", "set": "tangram"}, **({"outline": outline} if outline else {}))
GR = lambda c, r: {"k": "grid", "cols": c, "rows": r}


def CNT(n, piece, big, tools):
    return S([f"Lay {n} paper {piece}s on the picture, one on each piece.", "Lift them off one at a time and count.", f"Count: {n}."],
             [f"Trace the {big}.", f"Color each {piece} a different color. Count the colors: {n}."],
             f"“The dashed lines show where the pieces join. {n} {piece}s make the {big}.”", tools)


add_support(L, {
    "prereq": [
        S(["Hold a square, a triangle and a rectangle block.", "Run a finger around each. Count the sides.", "Pick the one with 3 sides."], ["Draw a triangle.", "Number its 3 sides."],
          "“3 straight sides: a triangle.”", [{"k": "shapes2d", "shapes": ["square", "triangle", "rectangle"], "show": ["sides"]}]),
        S(["Lay a straw along each side of a rectangle card.", "Count the straws: 4."], ["Draw a rectangle.", "Number each side: 1, 2, 3, 4."],
          "“A rectangle has 4 sides: 2 long and 2 short.”", [{"k": "shapes2d", "shape": "rectangle", "show": ["sides"]}]),
        S(["Put a triangle, a square and a triangle block in a row.", "Put the 2 matching blocks together."], ["Draw the 3 shapes.", "Draw a line to join the 2 that are the same."],
          "“Both have 3 sides: they are the same shape, triangles.”", [{"k": "shapes2d", "shapes": ["triangle", "square", "triangle"], "show": ["sides"]}]),
    ],
    "ido": [
        S(["Give 2 paper triangles cut from 1 square.", "Turn one. Join the long sides, no gap.", "Count the new sides: 4, all the same."], ["Draw a square.", "Draw a line corner to corner: 2 triangles."],
          "“The long sides join inside. The outside has 4 equal sides: a square.”", [TG("square"), SH("right triangle", "square")]),
        CNT(6, "triangle", "hexagon", [PB(["triangle"] * 6, "hexagon")]),
    ],
    "wedo": [
        S(["Give 2 paper squares.", "Join them side to side.", "Count the sides: 2 long, 2 short."], ["Draw 2 squares side by side.", "Trace around the outside: a rectangle."],
          "“2 squares make a rectangle: the new shape is longer than it is tall.”", [PB(["square", "square"], "rectangle"), SH("square", "rectangle")]),
        CNT(3, "square", "rectangle", [PB(["square"] * 3, "rectangle"), GR(3, 1)]),
        S(["Give 2 paper triangles.", "Join the 2 short straight sides.", "Count the outside sides: 3."], ["Draw the 2 triangles joined.", "Trace around the outside. Count the sides: 3."],
          "“The joined sides go inside. The outside has 3 sides: a larger triangle.”", [TG("triangle"), SH("right triangle", "triangle")]),
        S(["Fold a paper square corner to corner.", "Cut along the fold.", "Count the pieces: 2 triangles."], ["Draw a square.", "Draw 1 line from corner to corner."],
          "“A line from corner to corner cuts the square into 2 triangles.”", [TG("square"), SH("square", "right triangle")]),
    ],
    "youdo": [
        S(["Give 2 paper rectangles, 2 squares long and 1 square tall.", "Put one on top of the other. Join the long sides."], ["Draw 2 long rectangles, one on top of the other.", "Trace around the outside: 4 equal sides."],
          "“The 2 rectangles together are as tall as they are long: a square.”", [PB(["square"] * 4, "square"), SH("rectangle", "square")]),
        CNT(2, "triangle", "square", [TG("square"), SH("square", "right triangle")]),
        CNT(4, "square", "big square", [PB(["square"] * 4, "square"), GR(2, 2)]),
        CNT(4, "triangle", "big triangle", [PB(["triangle"] * 4, "triangle"), SH("triangle")]),
        S(["Fold a paper square in half, side to side.", "Cut along the fold.", "Count the pieces: 2 rectangles."], ["Draw a square.", "Draw 1 line across the middle."],
          "“A line across the middle makes 2 rectangles, each long and thin.”", [SH("square", "rectangle"), GR(2, 2)]),
        CNT(4, "square", "shape", [PB(["square"] * 4), GR(3, 2)]),
        S(["Give 2 paper squares.", "Join them. Count the sides: 4."], ["Draw 2 squares side by side.", "Trace around the outside. Count the sides: 4."],
          "“A triangle has 3 sides. This shape has 4: a rectangle. Badr is wrong.”", [PB(["square", "square"], "rectangle"), SH("triangle", "rectangle")]),
        CNT(4, "triangle", "rectangle", [GR(2, 1), SH("rectangle", "right triangle")]),
    ],
    "exit": [
        S(["Give 2 paper triangles cut from a rectangle.", "Join the long sides."], ["Draw a rectangle.", "Draw 1 line from corner to corner."],
          "“2 triangles joined on the long side make a rectangle.”", [SH("right triangle", "rectangle")]),
        CNT(4, "square", "rectangle", [PB(["square"] * 4, "rectangle"), GR(4, 1)]),
    ],
})

L["warm4_guides"] = [
    _gd(intro="In this box we take away 1 from 5.", steps=["Show 5 fingers.", "Put 1 finger down.", "Count: 4. Write 4."],
        point="Taking away 1 leaves 1 less: 4.", ell="Frame: “5 take away 1 is 4.”",
        tier2="Use 5 cubes. Take 1 off the table.", watch="Writing 6. Response: “Take away makes fewer.”",
        tools=[{"k": "column", "op": "-", "a": 5, "b": 1}, {"k": "tenframe", "count": 5}],
        support=S(["Put 5 cubes in a row.", "Take 1 off. Count what is left: 4."], ["Draw 5 dots.", "Cross out 1. Count the rest: 4."], "“5 take away 1 leaves 4.”",
                  [{"k": "tenframe", "count": 5}, {"k": "fingers", "n": 4, "hide": True}])),
    _gd(intro="In this box we find the smaller number: 19 or 14.", steps=["Both have 1 ten.", "Compare the ones: 9 and 4.", "4 is less, so circle 14."],
        point="19 and 14 both have 1 ten, so the ones tell which is smaller.", ell="Frame: “14 is smaller than 19.”",
        tier2="Find 14 and 19 on a number track.", watch="Circling 19. Response: “Which comes first when we count?”",
        tools=[{"k": "compare", "a": 19, "b": 14}],
        support=S(["Build 19 and 14 with a ten rod and cubes.", "Line up the rods. Compare the cubes: 9 and 4."], ["Draw a track 10 to 20.", "Ring 14 and 19. 14 comes first."],
                  "“Same tens. 4 ones is fewer than 9 ones, so 14 is smaller.”", [{"k": "compare", "a": 19, "b": 14}, {"k": "numbertrack", "from": 10, "to": 20}])),
    _gd(intro="In this box we compare 2 lines.", steps=["Look at the start of each line.", "Look at the ends.", "Circle the line that stops first: the top one."],
        point="When the starts line up, the shorter line stops first.", ell="Frame: “The top line is shorter.”",
        tier2="Lay a cube train along each line.", watch="Circling the longer line. Response: “Shorter means it stops first.”",
        tools=[{"k": "unitmeasure", "items": [{"name": "top", "len": 5, "color": "red"}, {"name": "bottom", "len": 9, "color": "blue"}]}],
        support=S(["Make 2 cube trains to match the lines.", "Line up the ends. Compare."], ["Draw 2 lines from the same start.", "Ring the one that stops first."],
                  "“Line up the starts. The one that stops first is shorter.”",
                  [{"k": "unitmeasure", "items": [{"name": "top", "len": 5, "color": "red"}, {"name": "bottom", "len": 9, "color": "blue"}], "units": True}])),
    _gd(intro="In this box we count a full ten frame and 9 more.", steps=["A full frame is 10.", "Count on the 9: 11 to 19.", "Write 19."],
        point="A full ten frame is 10, so we count on from 10.", ell="Frame: “10 and 9 is 19.”",
        tier2="Put counters on 2 real ten frames.", watch="Writing 91. Response: “1 ten first, then 9: 19.”",
        tools=[{"k": "tenframe", "count": 19, "frames": 2}],
        support=S(["Fill 1 ten frame and put 9 on the next.", "Say 10, then count on: 11 to 19."], ["Draw a full frame and 9 dots.", "Write 10 under the full frame. Count on."],
                  "“1 ten and 9 ones is 19.”", [{"k": "tenframe", "count": 19, "frames": 2}, {"k": "bundles", "tens": 1, "ones": 9}])),
]

# ---------- best tools (27 Nov, handoff/team/BESTTOOLS.md, PK/K wave): the lesson's own model first (pre-loaded with ----------
# this problem's numbers), then the concrete or picture bridge, then another view. Planned keys show as "coming soon".
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "column", "op": "-", "a": 5, "b": 1}, {"k": "tenframe", "count": 5}, {"k": "numberline", "from": 2, "to": 6, "labels": "all", "marks": [5], "jumps": [[5, 4, "-1"]]}],
        [{"k": "cube", "towers": [19, 14, 19]}, {"k": "numberline", "from": 0, "to": 20, "labels": "all", "marks": [19, 14, 19]}, {"k": "compare", "a": 19, "b": 14}],
        [{"k": "unitmeasure", "items": [{"name": "top", "len": 5, "color": "red"}, {"name": "bottom", "len": 9, "color": "blue"}]}, {"k": "matchline", "a": 5, "b": 9, "kind_a": "apple", "kind_b": "apple", "mode": "lengths"}, {"k": "cube", "towers": [5, 9]}],
        [{"k": "tenframe", "count": 19, "frames": 2}, {"k": "rekenrek", "beads": 20, "show": 19}, {"k": "cube", "n": 19}],
    ],
    "prereq": [
        [{"k": "shapes2d", "shapes": ["square", "triangle", "rectangle"]}, {"k": "geoboard", "size": 5, "shapes": [[[0, 0], [4, 0], [2, 3]]], "show": ["sides", "vertices"]}, {"k": "patternblocks", "pieces": ["triangle"]}],
        [{"k": "shapes2d", "shapes": ["rectangle"]}, {"k": "geoboard", "size": 5, "shapes": [[[0, 0], [4, 0], [4, 2], [0, 2]]], "show": ["sides", "vertices"]}],
        [{"k": "shapes2d", "shapes": ["triangle", "square"]}, {"k": "geoboard", "size": 5, "shapes": [[[0, 0], [4, 0], [2, 3]]], "show": ["sides", "vertices"]}, {"k": "patternblocks", "pieces": ["triangle"]}],
    ],
    "ido": [
        [{"k": "patternblocks", "pieces": ["big triangle", "big triangle 2"], "outline": "square", "set": "tangram"}, {"k": "shapes2d", "shapes": ["right triangle", "right triangle", "square"]}, {"k": "partition", "shape": "square", "parts": 2}],
        [{"k": "patternblocks", "pieces": ["triangle"], "outline": "hexagon"}, {"k": "shapes2d", "shapes": ["hexagon", "equilateral triangle"]}, {"k": "partition", "shape": "hexagon", "parts": 2}],
    ],
    "wedo": [
        [{"k": "patternblocks", "pieces": ["square", "square"], "outline": "rectangle"}, {"k": "shapes2d", "shapes": ["square", "square", "rectangle"]}, {"k": "partition", "shape": "rectangle", "parts": 2}],
        [{"k": "grid", "cols": 3, "rows": 1}, {"k": "areatiles", "cols": 3, "rows": 1}, {"k": "patternblocks", "pieces": ["square"], "outline": "rectangle"}],
        [{"k": "patternblocks", "pieces": ["big triangle", "big triangle 2"], "outline": "triangle", "set": "tangram"}, {"k": "shapes2d", "shapes": ["right triangle", "right triangle", "triangle"]}, {"k": "partition", "shape": "triangle", "parts": 2}],
        [{"k": "partition", "shape": "square", "parts": 2, "cut": "triangle"}, {"k": "shapes2d", "shapes": ["square", "right triangle"]}, {"k": "geoboard", "size": 5, "shapes": [[[0, 0], [3, 0], [3, 3], [0, 3]]], "show": ["sides", "vertices"]}],
    ],
    "youdo": [
        [{"k": "partition", "shape": "square", "parts": 2}, {"k": "shapes2d", "shapes": ["rectangle", "square"]}, {"k": "geoboard", "size": 5, "shapes": [[[0, 0], [3, 0], [3, 3], [0, 3]]], "show": ["sides", "vertices"]}],
        [{"k": "patternblocks", "pieces": ["big triangle", "big triangle 2"], "outline": "square", "set": "tangram"}, {"k": "shapes2d", "shapes": ["square", "right triangle"]}, {"k": "partition", "shape": "square", "parts": 2}],
        [{"k": "grid", "cols": 2, "rows": 2}, {"k": "areatiles", "cols": 2, "rows": 2}, {"k": "patternblocks", "pieces": ["square"], "outline": "square"}],
        [{"k": "patternblocks", "pieces": ["big triangle", "big triangle 2"], "outline": "triangle", "set": "tangram"}, {"k": "shapes2d", "shapes": ["triangle", "right triangle"]}, {"k": "partition", "shape": "triangle", "parts": 2}],
        [{"k": "partition", "shape": "square", "parts": 2, "cut": "line"}, {"k": "shapes2d", "shapes": ["square", "rectangle"]}, {"k": "geoboard", "size": 5, "shapes": [[[0, 0], [3, 0], [3, 3], [0, 3]]], "show": ["sides", "vertices"]}],
        [{"k": "grid", "cols": 3, "rows": 2}, {"k": "areatiles", "cols": 3, "rows": 2}, {"k": "patternblocks", "pieces": ["square"], "outline": "rectangle"}],
        [{"k": "patternblocks", "pieces": ["square"], "outline": "rectangle"}, {"k": "shapes2d", "shapes": ["square", "rectangle"]}, {"k": "partition", "shape": "rectangle", "parts": 2}],
        [{"k": "patternblocks", "pieces": ["big triangle", "big triangle 2"], "outline": "square", "set": "tangram"}, {"k": "shapes2d", "shapes": ["rectangle", "right triangle"]}, {"k": "partition", "shape": "rectangle", "parts": 2}],
    ],
    "exit": [
        [{"k": "geoboard", "size": 6, "shapes": [[[0, 0], [4, 0], [0, 2]], [[4, 0], [4, 2], [0, 2]]], "show": ["sides"]}, {"k": "shapes2d", "shapes": ["right triangle", "rectangle"]}, {"k": "partition", "shape": "rectangle", "parts": 2}],
        [{"k": "grid", "cols": 4, "rows": 1}, {"k": "areatiles", "cols": 4, "rows": 1}, {"k": "patternblocks", "pieces": ["square"], "outline": "rectangle"}],
    ],
})
# support card: (concrete_tool = the virtual twin of the hands-on materials, visual_tool = the picture way)
set_support_tools(L, {
    "warm": [
        ({"k": "cube", "n": 5}, {"k": "dotcards", "n": 5, "layout": "line"}),
        ({"k": "bundles", "tens": 1, "ones": 9}, {"k": "numbertrack", "from": 10, "to": 20, "marker": 14}),
        ({"k": "cube", "n": 2}, {"k": "unitmeasure", "items": [{"name": "top", "len": 5, "color": "red"}, {"name": "bottom", "len": 9, "color": "blue"}]}),
        ({"k": "tenframe", "count": 1}, {"k": "dotcards", "n": 9, "layout": "line"}),
    ],
    "prereq": [
        ({"k": "shapes2d", "shapes": ["square", "triangle", "rectangle"]}, {"k": "geoboard", "size": 5, "shapes": [[[0, 0], [4, 0], [2, 3]]], "show": ["sides", "vertices"]}),
        ({"k": "geoboard", "size": 5, "shapes": [[[0, 0], [4, 0], [4, 2], [0, 2]]], "show": ["sides", "vertices"]}, {"k": "shapes2d", "shapes": ["rectangle"]}),
        ({"k": "shapes2d", "shapes": ["triangle", "square"]}, {"k": "geoboard", "size": 5, "shapes": [[[0, 0], [4, 0], [2, 3]]], "show": ["sides", "vertices"]}),
    ],
    "ido": [
        ({"k": "turns", "start": "up", "turn": "quarter", "dir": "clockwise"}, {"k": "patternblocks", "pieces": ["big triangle", "big triangle 2"], "outline": "square", "set": "tangram"}),
        ({"k": "patternblocks", "pieces": ["triangle"], "outline": "hexagon"}, {"k": "shapes2d", "shapes": ["hexagon", "equilateral triangle"]}),
    ],
    "wedo": [
        ({"k": "patternblocks", "pieces": ["square", "square"], "outline": "rectangle"}, {"k": "shapes2d", "shapes": ["square", "square", "rectangle"]}),
        ({"k": "patternblocks", "pieces": ["square"], "outline": "rectangle"}, {"k": "grid", "cols": 3, "rows": 1}),
        ({"k": "patternblocks", "pieces": ["big triangle", "big triangle 2"], "outline": "triangle", "set": "tangram"}, {"k": "shapes2d", "shapes": ["right triangle", "right triangle", "triangle"]}),
        ({"k": "partition", "shape": "square", "parts": 2, "cut": "triangle"}, {"k": "shapes2d", "shapes": ["square", "right triangle"]}),
    ],
    "youdo": [
        ({"k": "shapes2d", "shapes": ["rectangle", "square"]}, {"k": "partition", "shape": "square", "parts": 2}),
        ({"k": "patternblocks", "pieces": ["big triangle", "big triangle 2"], "outline": "square", "set": "tangram"}, {"k": "shapes2d", "shapes": ["square", "right triangle"]}),
        ({"k": "patternblocks", "pieces": ["square"], "outline": "square"}, {"k": "grid", "cols": 2, "rows": 2}),
        ({"k": "patternblocks", "pieces": ["big triangle", "big triangle 2"], "outline": "triangle", "set": "tangram"}, {"k": "shapes2d", "shapes": ["triangle", "right triangle"]}),
        ({"k": "partition", "shape": "square", "parts": 2, "cut": "line"}, {"k": "shapes2d", "shapes": ["square", "rectangle"]}),
        ({"k": "patternblocks", "pieces": ["square"], "outline": "rectangle"}, {"k": "grid", "cols": 3, "rows": 2}),
        ({"k": "patternblocks", "pieces": ["square"], "outline": "rectangle"}, {"k": "shapes2d", "shapes": ["square", "rectangle"]}),
        ({"k": "patternblocks", "pieces": ["big triangle", "big triangle 2"], "outline": "square", "set": "tangram"}, {"k": "shapes2d", "shapes": ["rectangle", "right triangle"]}),
    ],
    "exit": [
        ({"k": "partition", "shape": "rectangle", "parts": 2}, {"k": "geoboard", "size": 6, "shapes": [[[0, 0], [4, 0], [0, 2]], [[4, 0], [4, 2], [0, 2]]], "show": ["sides"]}),
        ({"k": "patternblocks", "pieces": ["square"], "outline": "rectangle"}, {"k": "grid", "cols": 4, "rows": 1}),
    ],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'column', 'op': '-', 'a': 5, 'b': 1}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[19, 14], answer=14, correct_when='Points to or taps 14: 14', tool={'k': 'cube', 'towers': [19, 14, 19]}),
        dict(mode='point', prompt='Point to the shorter line.', at='top', correct_when='Points to the top line', tool={'k': 'unitmeasure', 'items': [{'name': 'top', 'len': 5, 'color': 'red'}, {'name': 'bottom', 'len': 9, 'color': 'blue'}]}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[18, 19, 20], answer=19, correct_when='Shows the 19 card: 19', tool={'k': 'tenframe', 'count': 19, 'frames': 2}),
    ],
    "prereq": [
        dict(mode='point', prompt='Point to the triangle.', at=2, correct_when='Points to the triangle (2nd shape)', tool={'k': 'shapes2d', 'shapes': ['square', 'triangle', 'rectangle']}),
        dict(mode='hold_up', card='fingers', prompt='Show how many sides with your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'shapes2d', 'shapes': ['rectangle']}),
        dict(mode='point', prompt='Point to the 2 shapes that are the same.', correct_when='Points to the 2 triangles', tool={'k': 'shapes2d', 'shapes': ['triangle', 'square']}),
    ],
    "ido": [
        dict(mode='point', prompt='Point to the shape the 2 triangles make.', correct_when='Points to square', tool={'k': 'patternblocks', 'pieces': ['big triangle', 'big triangle 2'], 'outline': 'square', 'set': 'tangram'}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'patternblocks', 'pieces': ['triangle'], 'outline': 'hexagon'}),
    ],
    "wedo": [
        dict(mode='point', prompt='Point to the shape the 2 squares make.', correct_when='Points to rectangle', tool={'k': 'patternblocks', 'pieces': ['square', 'square'], 'outline': 'rectangle'}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3', tool={'k': 'grid', 'cols': 3, 'rows': 1}),
        dict(mode='point', prompt='Point to the shape the 2 triangles make.', correct_when='Points to a larger triangle', tool={'k': 'patternblocks', 'pieces': ['big triangle', 'big triangle 2'], 'outline': 'triangle', 'set': 'tangram'}),
        dict(mode='build', prompt='Use shape blocks to make 2 triangles from a square.', correct_when='Builds it: a line from corner to corner', tool={'k': 'partition', 'shape': 'square', 'parts': 2, 'cut': 'triangle'}),
    ],
    "youdo": [
        dict(mode='point', prompt='Point to the shape the 2 rectangles make.', at='top', correct_when='Points to square (one rectangle on top of the other)', tool={'k': 'partition', 'shape': 'square', 'parts': 2}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 (fingers or the 2 card): 2', tool={'k': 'patternblocks', 'pieces': ['big triangle', 'big triangle 2'], 'outline': 'square', 'set': 'tangram'}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'grid', 'cols': 2, 'rows': 2}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'patternblocks', 'pieces': ['big triangle', 'big triangle 2'], 'outline': 'triangle', 'set': 'tangram'}),
        dict(mode='build', prompt='Use shape blocks to make 2 rectangles from a square.', correct_when='Builds it: a line across the middle (or down the middle)', tool={'k': 'partition', 'shape': 'square', 'parts': 2, 'cut': 'line'}),
        dict(mode='hold_up', card='fingers', prompt='Show how many squares with your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'grid', 'cols': 3, 'rows': 2}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Badr right?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): False. 2 squares make a rectangle.', tool={'k': 'patternblocks', 'pieces': ['square'], 'outline': 'rectangle'}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'patternblocks', 'pieces': ['big triangle', 'big triangle 2'], 'outline': 'square', 'set': 'tangram'}),
    ],
    "exit": [
        dict(mode='point', prompt='Point to the shape the 2 triangles make.', correct_when='Points to rectangle', tool={'k': 'geoboard', 'size': 6, 'shapes': [[[0, 0], [4, 0], [0, 2]], [[4, 0], [4, 2], [0, 2]]], 'show': ['sides']}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'grid', 'cols': 4, 'rows': 1}),
    ],
})
