"""Grade 1 · Compose and recompose shapes.
Custom CCSS lesson #7 (1.G.A.2: compose two-dimensional shapes (rectangles, squares, trapezoids, triangles,
half-circles and quarter-circles) or three-dimensional shapes (cubes, right rectangular prisms, cones, cylinders) to
create a composite shape, and compose new shapes from the composite shape). No White Rose step exists.
Sources: the CCSS standard and its Essential Element from the site data, EE.1.G.2 (sort shapes of the same size and
orientation: circles, squares, rectangles, triangles), used for the Tier 2 access notes (match and sort the pieces
first). Pictures are our own: piece + piece = ?, shapes with their pieces dashed, simple cube buildings."""
import math
import svg
from lessons import _gd
from defs._cc_b1 import (w4, tiles, piece, plus, shapes_row, cubes, reg, sq, tri, rect, fr, choices, vis, big, TRI, SQ, RECT)
from defs._g1_shapes import solids

TF = '<p class="frame"><span class="pick">True</span> <span class="pick">False</span></p>'
C = 72
SEMI = [(math.cos(math.pi + math.pi * i / 24), math.sin(math.pi + math.pi * i / 24)) for i in range(25)]          # top half circle
SEMI_D = [(x, -y) for x, y in SEMI]                                                                                  # bottom half
QUART = [(0, 0)] + [(math.cos(math.pi * i / 24), math.sin(math.pi * i / 24)) for i in range(13)]                   # quarter circle
QUART2 = [(0, 0)] + [(-x, y) for x, y in QUART[1:]]
CIRC = [(math.cos(2 * math.pi * i / 48), math.sin(2 * math.pi * i / 48)) for i in range(48)]
H = reg(6, rot=30)
TRAP_T = [H[4], H[5], H[0], H[1]]          # top half of the hexagon (a trapezoid)
TRAP_B = [H[1], H[2], H[3], H[4]]
HEX6 = [([(0, 0), H[i], H[(i + 1) % 6]], "green") for i in range(6)]
QTOP = [(0, 0)] + [(x, -y) for x, y in QUART[1:]]
QTOP2 = [(0, 0)] + [(-x, -y) for x, y in QUART[1:]]
CIRC4 = [(QUART, "white"), (QUART2, "white"), (QTOP, "white"), (QTOP2, "white")]       # circle with dashed quarter lines
PB = lambda *pcs, outline=None: dict({"k": "patternblocks", "set": "blocks", "pieces": list(pcs)}, **({"outline": outline} if outline else {}))
SQ4 = [([(0, 0), (2, 0), (1, 1)], "yellow"), ([(2, 0), (2, 2), (1, 1)], "yellow"), ([(2, 2), (0, 2), (1, 1)], "yellow"), ([(0, 2), (0, 0), (1, 1)], "yellow")]


def P(pts, fill="blue", cell=C):
    return piece(pts, cell=cell, fill=fill)


def plus_eq(a, b, c):
    """a + b = c (plus() draws a + b + c)"""
    import re
    s = plus(a, b, c)
    idx = [m.start() for m in re.finditer(r'>\+</text>', s)]
    if len(idx) == 2:
        s = s[:idx[1]] + '>=</text>' + s[idx[1] + len('>+</text>'):]
    return s


def join(a, b):
    """a + b = ?"""
    import re
    s = plus(a, b, svg._svg(50, 60, '<text x="25" y="46" font-family="Andika, sans-serif" font-size="44" font-weight="700" text-anchor="middle">?</text>'))
    idx = [m.start() for m in re.finditer(r'>\+</text>', s)]
    if len(idx) == 2:
        s = s[:idx[1]] + '>=</text>' + s[idx[1] + len('>+</text>'):]
    return s


SH = lambda *n: {"k": "shapes2d", "shapes": list(n)}
S3 = lambda *n: {"k": "shapes3d", "shapes": list(n)}

W4, WARM = w4([
    dict(q=big("9 + 6 = {B}"), a="15", slide="9 + 6 = ___", strand="Add facts", when="fluency", calc=True),
    dict(q=f'<p>Count in 5s.</p>{fr("10, 15, {B}")}', a="20", slide="Count in 5s: 10, 15, ___", strand="Counting", when="last term"),
    dict(q=f'Count the tens and ones. Write the number.{vis(svg.base10(4, 7, s=11))}{big("{B}")}', a="47", slide="Count 4 tens and 7 ones. Write the number.", strand="Place value", when="last term"),
    dict(q=big("50 + 30 = {B}"), a="80", slide="50 + 30 = ___", strand="Add tens", when="last month", calc=True),
])

L = dict(
    id="G1_Compose_and_recompose_shapes", warm_h=30, check_h=46,
    tools=["patternblocks", "shapes2d", "shapes3d", "grid"],
    grade="Grade 1",
    title="Compose and recompose shapes",
    ican="I can join shapes to make a new shape, and join those to make another shape.",
    ccss="1.G.A.2",
    wrm="Custom CCSS lesson · #7",
    warm_domains=["Add facts", "Counting", "Place value", "Add tens"],
    warm4=W4, warm=WARM,
    prereq=[
        dict(q=f'Circle the <b>rectangle</b>.{vis(shapes_row([TRI, RECT, SQ], size=72, gap=16))}', a="the rectangle (2nd shape)", slide="Circle the rectangle."),
        dict(q=f'A hexagon has {{B}} sides.'.replace("{B}", '<span class="box sm"></span>') + vis(tiles([(H, "green")], cell=40)), a="6", slide="A hexagon has ___ sides."),
        dict(q=f'Circle the <b>cube</b>.{vis(solids(["sphere", "cube", "cone"], size=74, gap=20, letters=False))}', a="the cube (2nd)", slide="Circle the cube."),
    ],
    intro=dict(
        vocab=[("compose", "join shapes to make a new shape"), ("composite shape", "a shape made of smaller shapes"), ("half circle", "1 of 2 equal parts of a circle")],
        svg=plus_eq(P(SEMI, "orange", 50), P(SEMI_D, "orange", 50), tiles([(SEMI, "orange"), (SEMI_D, "orange")], cell=50)),
        rule="Join shapes side to side to compose a new shape. Join composite shapes to make a bigger shape.",
        stem="I joined ___ and ___. I made a ___.",
    ),
    ido=[
        dict(prompt="Circle the shape the 2 half circles make.", svg=join(P(SEMI, "orange", 84), P(SEMI_D, "orange", 84)), work=choices(["circle", "square"]), a="circle",
             notes="DO: Hold 2 paper half circles. Join the straight sides. SAY: “I joined a half circle and a half circle. I made a circle.”"),
        dict(prompt="Count the cubes.", svg=cubes([(0, 0, 0), (1, 0, 0), (2, 0, 0), (0, 0, 1)], s=46), work=fr("{S}"), a="4 cubes",
             notes="DO: Build it with 4 real cubes. Touch each cube: 3 on the bottom, 1 on top. SAY: “I composed a new solid from 4 cubes.”"),
        dict(prompt="2 squares make a rectangle. Circle the shape the 2 rectangles make.", svg=join(tiles([(sq(0, 0), "blue"), (sq(1, 0), "blue")], cell=C), tiles([(sq(0, 0), "pink"), (sq(1, 0), "pink")], cell=C)),
             work=choices(["square", "triangle"]), a="a larger square",
             notes="THINK ALOUD: “Blue squares make a rectangle. Pink squares make a rectangle. I join the 2 rectangles: a big square.” This is recompose: a shape made from composite shapes."),
    ],
    wedo=[
        dict(prompt="Circle the shape the 2 trapezoids make.", svg=join(P(TRAP_T, "red", 84), P(TRAP_B, "red", 84)), work=choices(["hexagon", "triangle"]), a="hexagon",
             notes="Partners join 2 paper trapezoids along the long sides. ASK: “How many sides now?” (6: a hexagon.)"),
        dict(prompt="Draw lines on the dashed lines. Show 2 triangles and 2 rhombuses.", svg=tiles(HEX6, cell=62, mode="dash", out=H),
             a="Trace 4 of the 6 dashed lines. Leave out 2 lines that are not next to each other: each gap joins 2 triangles into a rhombus.",
             notes="ASK: “How many triangles make 1 rhombus?” (2.) So 2 rhombuses use 4 triangles and 2 triangles are left. Leave out 2 lines that are not next to each other."),
        dict(prompt="Count the cubes.", svg=cubes([(0, 0, 0), (1, 0, 0), (1, 0, 1), (1, 0, 2), (2, 0, 0)], s=42), work=fr("{S}"), a="5 cubes",
             notes="Build it with real cubes. Count the bottom row, then up the tower."),
        dict(prompt="Draw 1 line. Make 2 triangles.", svg=tiles([(RECT, "white")], cell=70, mode="outline", out=RECT), a="a line from corner to corner",
             notes="ASK: “Where does the line go?” Corner to corner. The rectangle is now 2 triangles."),
    ],
    youdo=[
        dict(stars=1, prompt="Circle the shape the 2 squares make.", svg=join(P(sq(0, 0), "blue", 96), P(sq(0, 0), "blue", 96)), work=choices(["rectangle", "circle"]), a="rectangle"),
        dict(stars=1, prompt="Count the triangles in the square.", svg=tiles(SQ4, cell=60, mode="dash", out=[(0, 0), (2, 0), (2, 2), (0, 2)]), work=fr("{S}"), a="4"),
        dict(stars=1, prompt="Count the cubes.", svg=cubes([(0, 0, z) for z in range(5)], s=40), work=fr("{S}"), a="5 cubes"),
        dict(stars=2, prompt="Circle the shape the 2 quarter circles make.", svg=join(P(QUART2, "purple", 110), P(QUART, "purple", 110)), work=choices(["half circle", "square"]),
             a="half circle"),
        dict(stars=2, prompt="Draw a line on the dashed lines. Show 2 half circles.", svg=tiles(CIRC4, cell=90, mode="dash", out=CIRC),
             a="1 line across the middle (or 1 line from top to bottom): 2 half circles."),
        dict(stars=2, prompt="Draw lines on the dashed lines. Show 1 trapezoid and 3 triangles.", svg=tiles(HEX6, cell=62, mode="dash", out=H),
             a="1 line across the middle (the trapezoid). 2 lines from the center in the other half (3 triangles)."),
        dict(stars=3, prompt="2 triangles make a square. Circle the shape the 2 squares make.", svg=join(tiles([(tri(0, 0, "bl"), "yellow"), (tri(0, 0, "tr"), "yellow")], cell=C), tiles([(tri(0, 0, "bl"), "orange"), (tri(0, 0, "tr"), "orange")], cell=C)),
             work=choices(["rectangle", "triangle"]), a="rectangle"),
        dict(stars=3, prompt="Circle True or False. Lulwa says: “2 triangles always make a square.” Look at Lulwa's shape.",
             svg=tiles([([(0, 1), (1, 0), (1, 1)], "green"), ([(1, 0), (2, 1), (1, 1)], "green")], cell=70), work=TF, a="False. These 2 triangles make a larger triangle."),
    ],
    exit=[
        dict(wide=True, prompt="Circle the shape the 2 triangles make.", svg=join(P(tri(0, 0, "bl"), "pink"), P(tri(0, 0, "tr"), "pink")), work=choices(["square", "circle"]), a="square"),
        dict(wide=True, prompt="Count the cubes.", svg=cubes([(0, 0, 0), (1, 0, 0), (0, 0, 1), (1, 0, 1)], s=46), work=fr("{S}"), a="4 cubes"),
    ],
)
L["student_intro"] = "In this lesson we will join shapes to make a new shape, then join those shapes to make another shape."

L["guide_src"] = "Awsaj custom guide (Guide D format) · 1.G.A.2"
L["guide_url"] = ""
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>We compose: join shapes side to side to make a composite shape, then join composite shapes to make a new shape: “I joined ___ and ___. I made a ___.”</p>
<div class="dnm"><b>Do not miss:</b> full sides touch, no gaps, no overlaps. The same pieces can make different shapes (2 triangles: a square or a larger triangle).</div>
<h4>Key model</h4><p>Paper or pattern-block pieces (squares, triangles, trapezoids, half and quarter circles) and real cubes.</p>
<h4>Avoid</h4><p>Fraction names for the parts (later this unit). Hidden cubes in buildings.</p>
<h4>Standard and EE</h4><p>1.G.A.2. EE.1.G.2: sort shapes of the same size and orientation, including circles, squares, rectangles and triangles.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: add facts, counting, place value, add tens.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Name a rectangle.</li><li>Sides of a hexagon.</li><li>Name a cube.</li></ul>
<div class="dnm"><b>Gate:</b> if a student cannot name the 2D shapes, sort real shapes by name first (EE.1.G.2).</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>compose</b> = join shapes to make a new shape</li><li><b>composite shape</b> = a shape made of smaller shapes</li><li><b>half circle</b> = 1 of 2 equal parts of a circle</li></ul>
<h4>Teacher words</h4><ul><li>“Join the sides. No gaps.”</li><li>“What new shape did you make?”</li><li>“Now join 2 of those.”</li></ul>
<h4>Routine</h4><p>Hold it, join it, name it, then the picture. Choral, partner, alone.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>2 half circles make a circle.</li><li>Cubes make a new solid: count them.</li><li>Recompose: 2 rectangles (each 2 squares) make a larger square.</li></ol>
<h4>Watch for</h4><ul><li><b>Joins at a corner only:</b> “Full sides touch.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>A joins 2 pieces and says the stem. B joins 2 of A's shapes to make a new shape. Swap.</p>
<h4>Watch for</h4><ul><li><b>Counts a cube twice:</b> “Bottom row first, then up.”</li><li><b>Line not corner to corner:</b> “That makes 2 rectangles. Go corner to corner.”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep paper pieces and cubes on the tables. Read each question aloud.</p>
<h4>Skip if overloaded</h4><p>Protect: join 2 pieces and name the shape; count the pieces. Leave the recompose and Lulwa until secure.</p>""",
    "Exit": """<h4>Exit ticket (about 3 minutes)</h4><ul><li>2 triangles make a square. Shows: composes a 2D shape.</li><li>4 cubes. Shows: composes and counts a 3D shape.</li></ul>
<h4>Show call</h4><p>Show 2 trapezoids joined at the short sides. “Is it a hexagon? How do you know?” (No: join the long sides.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“I joined ___ and ___. I made a ___.”</p><h4>Support</h4><p>Paper pieces, pattern blocks, cubes. EE access: sort and match pieces of the same shape first.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    tier2="Read every box aloud. Help: make 10 (9 + 1 + 5); count in 5s on fingers; count the rods in 10s; 5 tens and 3 tens is 8 tens.")
for p, g in zip(L["prereq"], [
    _gd(intro="In this problem we find the rectangle.", steps=["Count the sides of each shape.", "Find 4 sides: 2 long, 2 short.", "Circle it."], tools=[SH("triangle", "rectangle", "square")],
        point="Name a rectangle.", say="“Which one is a rectangle?”", ell="Name each shape together.", tier2="EE access: match a real rectangle to the picture.",
        watch="Circling the square. Response: “A rectangle has 2 long sides.”", stuck="Gate: sort real shapes by name first."),
    _gd(intro="In this problem we count the sides of a hexagon.", steps=["Touch each side.", "Count: 1 to 6.", "Write 6."], tools=[SH("hexagon")],
        point="Sides of a hexagon.", say="“Go around once.”", ell="Frame: “A hexagon has 6 sides.”", tier2="Put a counter on each side.", watch="Writing 5. Response: “Mark where you start.”"),
    _gd(intro="In this problem we find the cube.", steps=["Look at each solid.", "Find 6 square faces.", "Circle the cube."], tools=[S3("sphere", "cube", "cone")],
        point="Name a cube.", say="“Which one is a cube?”", ell="Name each solid together.", tier2="Hold a real cube.", watch="Circling the sphere. Response: “A cube has flat square faces.”"),
]): p["guide"] = g
L["learn_guide"] = _gd(intro="In this part we learn 3 words: compose, composite shape and half circle.", point="Join shapes to make a composite shape; join composite shapes to make a new shape.",
                       ell="Pre-teach 3 words: compose, composite shape, half circle. Act out “compose” with 2 paper half circles.",
                       student="“I joined ___ and ___. I made a ___.” Rehearse: choral, partner, on your own.",
                       tier2="EE access: sort the pieces by shape first, then join 2 the same.")
for p, g in zip(L["ido"], [
    _gd(intro="In this problem 2 half circles make a new shape.", steps=["Join the straight sides.", "No gaps.", "Circle circle."], tools=[SH("semicircle", "semicircle", "circle")],
        point="The 2 straight sides are the same length, so 2 half circles join with no gap to make a circle.", say="“Join the straight sides.”", student="“I joined a half circle and a half circle. I made a circle.”", ell="Gesture: 2 hands make a ball.",
        tier2="Join 2 real paper half circles.", watch="Joining the curved sides. Response: “The straight sides touch.”"),
    _gd(intro="In this problem we count the cubes.", steps=["Count the bottom row: 3.", "Count up: 1 more.", "Write 4."], tools=[S3("cube"), {"k": "counters", "n": 4, "rows": 3}],
        point="A new solid is made of cubes we can count: every cube counts once, even the ones on top.", say="“Bottom row, then up.”", student="“I made it with 4 cubes.”", ell="Frame: “I see 4 cubes.”", tier2="Build it with real cubes.",
        watch="Counting faces (7). Response: “Count cubes, not faces.”"),
    _gd(intro="In this problem 2 rectangles make a new shape.", steps=["2 blue squares make a rectangle.", "2 pink squares make a rectangle.", "Join the 2 rectangles.", "Circle square."],
        tools=[SH("square", "rectangle")], point="Recompose: each rectangle is already 2 squares. 2 rectangles side by side have 4 equal sides, so they make a larger square.", say="“Now join the 2 rectangles.”", student="“I joined 2 rectangles. I made a square.”",
        ell="Point: blue rectangle, pink rectangle.", tier2="Use 4 paper squares in 2 colors.", watch="Saying rectangle. Response: “Are all 4 sides the same?”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="In this problem 2 trapezoids make a new shape.", steps=["Join the long sides.", "Count the sides: 6.", "Circle hexagon."], tools=[PB("trapezoid", "trapezoid", outline="hexagon"), SH("trapezoid", "hexagon")],
        point="Join the long sides: the 2 trapezoids are the 2 halves of a hexagon, so the new shape has 6 sides.", say="“How many sides now?”", student="“I joined 2 trapezoids. I made a hexagon.”", ell="Teach “trapezoid” with the picture.",
        tier2="Use 2 pattern-block trapezoids.", watch="Circling triangle. Response: “Count the sides.”"),
    _gd(intro="In this problem we draw lines to show the pieces of a hexagon.", steps=["Count the dashed triangles: 6.", "2 triangles make 1 rhombus. 2 rhombuses use 4 triangles.", "Leave out 2 lines that are not next to each other. Trace the other 4.", "Count: 2 triangles, 2 rhombuses."],
        tools=[PB("triangle", "triangle", "blue rhombus", "blue rhombus", outline="hexagon"), SH("hexagon", "rhombus")],
        point="A hexagon can be made of different pieces. 2 triangles join to make 1 rhombus, so 6 triangles can be 2 rhombuses and 2 triangles.",
        say="“Which 2 triangles make a rhombus?”", student="“I see 2 triangles and 2 rhombuses.”", ell="Teach “rhombus” with a pattern block. Frame: “I see ___ triangles and ___ rhombuses.”",
        tier2="Fill the hexagon with pattern blocks first, then draw the lines.", watch="Leaving out 2 lines next to each other (3 triangles join: a trapezoid). Response: “A rhombus is only 2 triangles.”"),
    _gd(intro="In this problem we count the cubes.", steps=["Count the bottom row: 3.", "Count up the tower: 2 more.", "Write 5."], tools=[S3("cube"), {"k": "counters", "n": 5, "rows": 3}],
        point="A new solid is made of cubes we can count: every cube counts once, even the ones on top.", say="“Bottom row, then up.”", student="“I see 5 cubes.”", ell="Partners count together.", tier2="Build it with real cubes.",
        watch="Writing 4 (misses one). Response: “Count the tower again.”"),
    _gd(intro="In this problem we split a rectangle into 2 triangles.", steps=["Find 2 corners across from each other.", "Draw 1 straight line.", "Count: 2 triangles."], tools=[SH("rectangle", "right triangle")],
        point="A line from corner to corner splits the rectangle into 2 equal triangles, because each part has 3 sides.", say="“Corner to corner.”", student="“I made 2 triangles.”", ell="Gesture the line in the air.", tier2="Fold a paper rectangle corner to corner.",
        watch="A line across the middle. Response: “That makes rectangles. Go corner to corner.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem 2 squares make a new shape.", steps=["Join the squares.", "Count the sides: 2 long, 2 short.", "Circle rectangle."], tools=[SH("square", "rectangle")],
        point="★ 2 squares side by side make 2 long sides and 2 short sides: a rectangle.", tell="“Look at the sides: long and short.”", ell="Frame: “I made a rectangle.”", tier2="Join 2 real squares.", watch="Circling circle. Response: “Are the sides straight?”"),
    _gd(intro="In this problem we count the triangles in a square.", steps=["Find the dashed lines.", "Touch each triangle.", "Write 4."], tools=[SH("square", "right triangle")],
        point="★ A composite shape is made of smaller pieces; the dashed lines show 4 triangles.", tell="“Touch each piece once.”", ell="Frame: “I see 4 triangles.”", tier2="Color each piece as you count.", watch="Writing 2. Response: “Look for both dashed lines.”"),
    _gd(intro="In this problem we count the cubes in a tower.", steps=["Start at the bottom.", "Count up: 1 to 5.", "Write 5."], tools=[S3("cube"), {"k": "counters", "n": 5, "rows": 1}],
        point="★ The tower is made of cubes; count each cube once from the bottom up.", tell="“Count from the bottom up.”", ell="Choral count.", tier2="Build a real tower.", watch="Writing 4. Response: “Touch the top cube too.”"),
    _gd(intro="In this problem 2 quarter circles make a new shape.", steps=["Join the straight sides.", "Look at the new shape.", "Circle half circle."], tools=[SH("semicircle")],
        point="★★ 2 quarter circles join along a straight side; the new shape has 1 straight side and 1 curve: a half circle.", tell="“2 quarter circles make a half circle.”", ell="Teach “quarter circle”.", tier2="Join 2 paper quarter circles.", watch="Circling square. Response: “Is one side curved?”"),
    _gd(intro="In this problem we show a circle made of 2 half circles.", steps=["1. Find a dashed line that goes all the way across.", "2. Trace that 1 line through the center.", "3. Count: 2 half circles, the same size."],
        tools=[SH("circle", "semicircle")],
        point="★★ 1 line through the center cuts the circle into 2 equal parts: 2 half circles make a circle.", tell="“Draw only 1 line, all the way across.”",
        ell="Frame: “I see 2 half circles.”", tier2="Fold a paper circle in half and trace the fold.", watch="Tracing both dashed lines (4 quarter circles). Response: “How many pieces do you want? Rub out 1 line.”"),
    _gd(intro="In this problem we show a hexagon made of a trapezoid and 3 triangles.", steps=["1. Trace the line across the middle.", "2. One half is the trapezoid.", "3. In the other half, trace 2 lines from the center.", "4. Count: 1 trapezoid, 3 triangles."],
        tools=[PB("trapezoid", "triangle", "triangle", "triangle", outline="hexagon")],
        point="★★ 3 triangles make 1 trapezoid, so half the hexagon can stay 1 trapezoid and the other half can be 3 triangles.", tell="“Make the trapezoid first.”",
        ell="Frame: “I see 1 trapezoid and 3 triangles.”", tier2="Fill the hexagon with pattern blocks first.", watch="Drawing lines in both halves. Response: “Is one half still 1 trapezoid?”"),
    _gd(intro="In this problem 2 squares (each 2 triangles) make a new shape.", steps=["2 yellow triangles make a square.", "2 orange triangles make a square.", "Join the 2 squares.", "Circle rectangle."],
        tools=[SH("right triangle", "square", "rectangle")], point="★★★ Recompose: each square is already 2 triangles. 2 squares side by side make a rectangle.", tell="“Find the 2 squares first.”", ell="Frame: “I joined 2 squares. I made a rectangle.”", tier2="Use 4 paper triangles.",
        watch="Circling triangle. Response: “Count the sides of the whole shape.”", reveals="Composes from composite shapes. Skip if overloaded."),
    _gd(intro="In this problem Lulwa says 2 triangles always make a square.", steps=["Look at Lulwa's shape.", "Count its sides: 3.", "It is a triangle, not a square.", "Circle False."],
        tools=[SH("right triangle", "triangle")], point="★★★ The same pieces make different shapes.", tell="“Count the sides of Lulwa's shape.”", ell="Frame: “Lulwa is wrong. It is a triangle.”",
        tier2="Join 2 paper triangles 2 ways.", watch="Circling True. Response: “How many sides does a square have?”", reveals="Knows pieces can make different shapes. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="In this problem 2 triangles make a new shape.", steps=["Join the long sides.", "Circle square."], tools=[SH("right triangle", "square")],
        point="2 triangles joined on the long side make a square.", reveals="Square.", ell="Read the prompt aloud.", tier2="Allow paper triangles.", watch="Circling circle. Note it for tomorrow."),
    _gd(intro="In this problem we count the cubes.", steps=["Count the bottom row: 2.", "Count the top row: 2.", "Write 4."], tools=[S3("cube"), {"k": "counters", "n": 4, "rows": 2}],
        point="A new solid is made of cubes we can count: every cube counts once, even the ones on top.", reveals="4.", ell="Read the prompt aloud.", tier2="Allow real cubes.", watch="Counting faces. Note it for tomorrow."),
]): p["guide"] = g

# ---------- CCSS test gap (G1 G test Q4, Q5): DRAW lines inside a big shape to show the given pieces (branch tgaps) ----------
from defs._cc_b1 import W as _Wr
_TRI1 = [(0, 0), H[0], H[1]]
_RHOM = [(0, 0), H[0], H[1], H[2]]


def _with_pieces(big, *pieces, gap=34):
    """the big outline to draw in, then the pieces it is made of (small, colored) beside it, marked "use"."""
    return _Wr(svg.side_by_side(big, svg.stack(*pieces, gap=12), gap=gap))


_HEX_OUT = tiles([(H, "white")], cell=150, mode="outline", out=H)
_CIRC_OUT = tiles([(CIRC, "white")], cell=150, mode="outline", out=CIRC)
L["wedo"].insert(2, dict(prompt="Draw lines in the hexagon. Show 4 triangles and 1 rhombus.",
    svg=_with_pieces(_HEX_OUT, svg.side_by_side(*[P(_TRI1, "green", 40)] * 2, gap=6), svg.side_by_side(*[P(_TRI1, "green", 40)] * 2, gap=6), P(_RHOM, "blue", 40)),
    a="2 lines from the center make the rhombus (2 triangles joined); 3 more lines from the center make 4 triangles",
    notes="A hexagon is 6 triangles. 2 triangles side by side make 1 rhombus. So 4 triangles and 1 rhombus fill it.",
    guide=_gd(intro="In this problem we draw lines inside a hexagon. The lines show 4 triangles and 1 rhombus.",
        point="A big shape can be made of smaller shapes. The hexagon is 6 triangles from the center. "
              "2 of those triangles together make 1 rhombus, so 4 triangles and 1 rhombus fill the hexagon with no gaps.",
        steps=["Find the center of the hexagon. Put a dot.", "Draw a line from the dot to a corner. Do it for 5 corners next to each other.",
               "Count the triangles: 4, and one wide shape with 4 sides: the rhombus.", "Check: 4 triangles and 1 rhombus. No gaps."],
        tools=[PB("triangle", "triangle", "triangle", "triangle", "blue rhombus", outline="hexagon"), SH("hexagon", "equilateral triangle", "rhombus")],
        say="“Where do the pieces fit? Do they cover the hexagon with no gaps?”",
        student="“I see 4 triangles and 1 rhombus. They make the hexagon.”",
        ell="Point and name: hexagon, triangle, rhombus. Frame: “I drew ___ triangles and ___ rhombus.”",
        tier2="Lay real pattern blocks on the hexagon first. Trace round each block. Then draw the lines.",
        watch="Drawing 6 triangles (no rhombus). Response: “Which 2 triangles can join to make the rhombus? Rub out the line between them.”")))
L["youdo"].insert(4, dict(stars=2, prompt="Draw lines in the circle. Show 1 half circle and 2 quarter circles.",
    svg=_with_pieces(_CIRC_OUT, P(SEMI, "orange", 44), svg.side_by_side(P(QUART, "purple", 44), P(QUART2, "purple", 44), gap=8)),
    a="1 line across the middle (2 halves), then 1 line from the center down to the edge (splits one half into 2 quarters)",
    guide=_gd(intro="In this problem we draw lines inside a circle: 1 half circle and 2 quarter circles.",
        point="★★ 2 quarter circles make 1 half circle, and 2 half circles make a whole circle. So 1 half and 2 quarters fill the circle.",
        steps=["Draw a line across the middle of the circle. Now there are 2 halves.", "Leave the top half.",
               "Draw a line from the center down to the edge. The bottom half is now 2 quarters.", "Count: 1 half, 2 quarters."],
        tools=[SH("circle", "semicircle")],
        tell="“Halves first. Then cut one half into 2 quarters.”",
        ell="Frame: “2 quarters make 1 half.” Show it with paper circles.",
        tier2="Fold a paper circle in half, then fold one half again. Open it and trace the folds.",
        watch="Drawing 4 quarters. Response: “Is there still a half circle? Rub out one line.”")))


# ---------- 26 Nov (Tim, HANDOFF 1, 2, 3): visual / concrete support card on every problem, warm-up guides ----------
def _sup(p, concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    if "guide" in p: p["guide"] = p["guide"] + _gd(support=d)
    else: p["guide"] = _gd(support=d)


def _cubes(n, how, rows):
    return dict(concrete=[f"Build the same shape with {n} real cubes.", how, f"Take it apart and count the cubes in a line: {n}."],
                visual=["Put a dot on each cube in the picture as you count.", "Count the bottom row first, then up."],
                say=f"“Each cube counts once. The new solid is made of {n} cubes.”",
                tools=[{"k": "counters", "n": n, "rows": rows}, S3("cube")])


_sup(L["prereq"][0], concrete=["Hold a triangle, a rectangle and a square cut from card.", "Run a finger along the sides: 2 long, 2 short.", "Hold up the rectangle."],
     visual=["Draw a tally for each side of each shape.", "Mark the long sides red: only the rectangle has 2 long and 2 short."],
     say="“A rectangle has 4 sides: 2 long and 2 short.”", tools=[SH("triangle", "rectangle", "square"), PB("square", outline="rectangle")])
_sup(L["prereq"][1], concrete=["Hold a hexagon pattern block.", "Put a counter on each side.", "Count the counters: 6."],
     visual=["Mark the side where you start.", "Draw a tally for each side: 6."],
     say="“Go around once. A hexagon has 6 sides.”", tools=[SH("hexagon"), PB("hexagon")])
_sup(L["prereq"][2], concrete=["Hold a ball, a cube and a cone.", "Feel the faces: the cube has 6 flat square faces.", "Hold up the cube."],
     visual=["Look for flat square faces in the picture.", "Circle the solid with only square faces."],
     say="“A cube has 6 flat faces. Every face is a square.”", tools=[S3("sphere", "cube", "cone"), {"k": "shapes3d", "shape": "cube", "show": ["faces"]}])
_sup(L["ido"][0], concrete=["Cut a paper circle in half along a fold.", "Join the 2 straight sides again.", "No gap: it is a circle."],
     visual=["Draw a half circle.", "Draw the other half under the straight side.", "Trace round the outside: a circle."],
     say="“The straight sides match, so 2 half circles make a circle.”", tools=[SH("semicircle", "semicircle", "circle")])
_sup(L["ido"][1], **_cubes(4, "Put 3 cubes in a row and 1 on top of the end cube.", 3))
_sup(L["ido"][2], concrete=["Join 2 blue squares: a rectangle.", "Join 2 pink squares: a rectangle.", "Push the 2 rectangles together: a big square."],
     visual=["Draw a box round the blue rectangle and the pink rectangle.", "Trace round the outside: 4 equal sides, a square."],
     say="“2 rectangles, each made of 2 squares, make a bigger square.”", tools=[PB("square", "square", "square", "square", outline="square"), SH("square", "rectangle")])
_sup(L["wedo"][0], concrete=["Hold 2 trapezoid pattern blocks.", "Join the 2 long sides.", "Count the sides of the new shape: 6."],
     visual=["Draw the 2 trapezoids touching on the long sides.", "Trace round the outside and tally the sides: 6, a hexagon."],
     say="“2 trapezoids make a hexagon. Count the sides to check.”", tools=[PB("trapezoid", "trapezoid", outline="hexagon"), SH("trapezoid", "hexagon")])
_sup(L["wedo"][1], concrete=["Fill a hexagon outline with 6 triangle blocks.", "Swap 2 triangles side by side for 1 rhombus.", "Swap 2 more for a rhombus: 2 rhombuses, 2 triangles."],
     visual=["Color 2 triangles next to each other blue: a rhombus.", "Color 2 more blue, not touching the first.", "The 2 white ones are triangles."],
     say="“2 triangles make 1 rhombus.”", tools=[PB("triangle", "triangle", "blue rhombus", "blue rhombus", outline="hexagon"), SH("hexagon", "rhombus", "equilateral triangle")])
_sup(L["wedo"][2], concrete=["Lay 4 triangle blocks and 1 rhombus block on the hexagon.", "Push them together: no gaps.", "Trace round each block. Lift the blocks."],
     visual=["Put a dot in the center of the hexagon.", "Draw lines from the dot to 5 corners next to each other.", "Count: 4 triangles and 1 rhombus."],
     say="“The rhombus is 2 triangles with no line between them.”", tools=[PB("triangle", "triangle", "triangle", "triangle", "blue rhombus", outline="hexagon"), SH("hexagon", "rhombus")])
_sup(L["wedo"][3], **_cubes(5, "Put 3 cubes in a row and 2 more on top of the middle cube.", 3))
_sup(L["wedo"][4], concrete=["Fold a paper rectangle corner to corner.", "Open it and trace the fold.", "Cut on the fold: 2 triangles."],
     visual=["Put a dot on 2 corners across from each other.", "Join the dots with 1 straight line.", "Count the 3-sided pieces: 2."],
     say="“Corner to corner makes 2 triangles. Each piece has 3 sides.”", tools=[SH("rectangle", "right triangle"), PB(outline="rectangle")])
_sup(L["youdo"][0], concrete=["Hold 2 square blocks.", "Join them on 1 side.", "Feel the sides: 2 long and 2 short."],
     visual=["Draw 2 squares touching.", "Trace round the outside: a rectangle."],
     say="“2 squares side by side make a rectangle.”", tools=[PB("square", "square", outline="rectangle"), SH("square", "rectangle")])
_sup(L["youdo"][1], concrete=["Fold a paper square corner to corner, then the other way.", "Open it and cut on the folds.", "Count the pieces: 4 triangles."],
     visual=["Color each triangle a different color.", "Count the colors: 4."],
     say="“The 2 dashed lines cut the square into 4 triangles.”", tools=[SH("square", "right triangle"), {"k": "counters", "n": 4, "rows": 4}])
_sup(L["youdo"][2], **_cubes(5, "Stack the cubes into a tower of 5.", 1))
_sup(L["youdo"][3], concrete=["Fold a paper circle in half, then in half again. Cut: 4 quarter circles.", "Join 2 quarter circles on a straight side.", "It makes a half circle."],
     visual=["Draw the 2 quarter circles touching.", "Trace round the outside: 1 straight side and 1 curve."],
     say="“2 quarter circles make 1 half circle.”", tools=[SH("semicircle", "circle")])
_sup(L["youdo"][4], concrete=["Cut a paper circle into 1 half and 2 quarters.", "Lay the pieces on the circle: no gaps.", "Trace round each piece."],
     visual=["Draw 1 line across the middle.", "In the bottom half, draw 1 line from the center down.", "Count: 1 half, 2 quarters."],
     say="“2 quarters make 1 half. 1 half and 2 quarters make a circle.”", tools=[SH("circle", "semicircle")])
_sup(L["youdo"][5], concrete=["Fold a paper circle in half.", "Open it and trace the fold.", "Count the pieces: 2 halves."],
     visual=["Choose 1 dashed line that goes right across.", "Trace it. Color each half a different color."],
     say="“1 line through the center makes 2 half circles.”", tools=[SH("circle", "semicircle")])
_sup(L["youdo"][6], concrete=["Lay 1 trapezoid block on half of the hexagon.", "Fill the other half with 3 triangle blocks.", "Trace round each block."],
     visual=["Trace the dashed line across the middle.", "In the other half, trace 2 lines from the center.", "Count: 1 trapezoid, 3 triangles."],
     say="“3 triangles make 1 trapezoid. Half stays a trapezoid, half is 3 triangles.”", tools=[PB("trapezoid", "triangle", "triangle", "triangle", outline="hexagon"), SH("hexagon", "trapezoid")])
_sup(L["youdo"][7], concrete=["Join 2 yellow triangles: a square.", "Join 2 orange triangles: a square.", "Push the 2 squares together: a rectangle."],
     visual=["Draw a box round each square.", "Trace round the outside: 2 long and 2 short sides."],
     say="“Each square is 2 triangles. 2 squares make a rectangle.”", tools=[PB("square", "square", outline="rectangle"), SH("right triangle", "square", "rectangle")])
_sup(L["youdo"][8], concrete=["Cut a paper square corner to corner: 2 triangles.", "Join them one way: a square.", "Join them the other way: a big triangle."],
     visual=["Trace round Lulwa's shape.", "Tally the sides: 3. It is a triangle."],
     say="“The same 2 pieces can make different shapes.”", tools=[SH("right triangle", "square", "triangle")])
_sup(L["exit"][0], concrete=["Cut a paper square corner to corner.", "Join the 2 long sides again.", "It is a square."],
     visual=["Draw the 2 triangles touching on the long side.", "Trace round the outside: 4 equal sides."],
     say="“2 triangles joined on the long side make a square.”", tools=[SH("right triangle", "square"), PB(outline="square")])
_sup(L["exit"][1], **_cubes(4, "Put 2 cubes in a row and 2 more on top.", 2))

L["warm4_guides"] = [
    _gd(intro="In this box we add 9 and 6.", steps=["Show 9 on a ten frame.", "Move 1 from the 6 to make 10.", "10 and 5 is 15."],
        point="Make 10 first: 6 is 1 and 5, so 9 + 6 = 10 + 5.", ell="Frame: “9 + 6 = ___.”", tier2="Use two ten frames and counters.",
        watch="Answer 14 or 16. Response: “Fill the frame first. How many are left?”",
        tools=[{"k": "tenframe", "count": 9, "count2": 6}],
        support=dict(concrete=["Put 9 counters and 6 counters on two ten frames.", "Move 1 to fill the first frame.", "Count: 10 and 5 is 15."],
                     visual=["Draw a number line 0 to 20.", "Jump from 9 to 10, then 5 more to 15."],
                     say="“Make 10. 10 and 5 is 15.”", tools=[{"k": "tenframe", "count": 9, "count2": 6}, {"k": "numberline", "from": 0, "to": 20, "jumps": [[9, 10, "+1"], [10, 15, "+5"]]}])),
    _gd(intro="In this box we count in 5s.", steps=["Say 10, 15.", "Count 5 more.", "Write 20."],
        point="Each step is 5 more.", ell="Count in 5s together with a clap.", tier2="Show hands of 5 fingers.",
        watch="Writing 16. Response: “We count in 5s, not 1s.”",
        tools=[{"k": "hundred", "multiples": 5, "window": [1, 30], "hide": [20]}],
        support=dict(concrete=["Show 2 hands: 10. Add 1 hand: 15.", "Add 1 more hand: 20."],
                     visual=["Draw a number line 0 to 30 in 5s.", "Jump 10, 15, 20."],
                     say="“5 more each time.”", tools=[{"k": "fingers"}, {"k": "numberline", "from": 0, "to": 30, "step": 5, "labels": "all", "jumps": [[10, 15, "+5"], [15, 20, "+5"]], "marks": [{"at": 20, "show": "?"}]}])),
    _gd(intro="In this box we count tens and ones.", steps=["Count the rods in 10s: 10, 20, 30, 40.", "Count on the cubes: 41 ... 47.", "Write 47."],
        point="A rod is 1 ten. A cube is 1 one. 4 tens and 7 ones is 47.", ell="Frame: “___ tens and ___ ones is ___.”", tier2="Lay real rods and cubes on the picture.",
        watch="Writing 11 (counted all the pieces). Response: “Is a rod 1 or 10?”",
        tools=[{"k": "bundles", "tens": 4, "ones": 7}],
        support=dict(concrete=["Lay 4 rods and 7 cubes.", "Touch each rod: 10, 20, 30, 40.", "Touch each cube: 41 to 47."],
                     visual=["Draw 4 sticks and 7 dots.", "Write 4 tens 7 ones: 47."],
                     say="“Tens first, then ones.”", tools=[{"k": "bundles", "tens": 4, "ones": 7}, {"k": "pvchart", "cols": ["T", "O"], "digits": 47}])),
    _gd(intro="In this box we add 3 tens to 5 tens.", steps=["50 is 5 tens.", "30 is 3 tens.", "5 tens and 3 tens is 8 tens: 80."],
        point="Add the tens like ones: 5 + 3 = 8, so 5 tens + 3 tens = 8 tens.", ell="Frame: “50 + 30 = ___.”", tier2="Use base 10 rods.",
        watch="Answer 8 or 53. Response: “Count the rods in 10s.”",
        tools=[{"k": "bundles", "tens": 5, "ones": 0}],
        support=dict(concrete=["Lay 5 rods: 50.", "Add 3 rods.", "Count in 10s: 60, 70, 80."],
                     visual=["Draw a number line 0 to 100 in 10s.", "Start at 50. Jump 3 tens: 60, 70, 80."],
                     say="“5 tens and 3 tens is 8 tens.”", tools=[{"k": "bundles", "tens": 5, "ones": 0}, {"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": "all", "jumps": [[50, 60, "+10"], [60, 70, "+10"], [70, 80, "+10"]]}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g


# ---- 27 Nov (best tools, G1 wave): every problem's 2-3 best tools, ranked (lesson model first), pre-loaded with its
# values, and each Visual / concrete support card's concrete + visual tool (handoff/team/BESTTOOLS.md). Keep this LAST.
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "tenframe", "count": 9, "count2": 6}, {"k": "numberline", "from": 0, "to": 20, "jumps": [[9, 10, "+1"], [10, 15, "+5"]]}, {"k": "partwhole", "whole": "?", "parts": [9, 6], "answer": 15}],
        [{"k": "hundred", "multiples": 5, "window": [1, 30], "hide": [20]}, {"k": "fingers"}, {"k": "numberline", "from": 0, "to": 30, "step": 5, "labels": "all", "jumps": [[10, 15, "+5"], [15, 20, "+5"]], "marks": [{"at": 20, "show": "?"}]}],
        [{"k": "bundles", "tens": 4, "ones": 7}, {"k": "pvchart", "cols": ["T", "O"], "digits": 47}, {"k": "base10", "a": 47, "op": "show", "cols": ["T", "O"]}],
        [{"k": "bundles", "tens": 5, "ones": 0}, {"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": "all", "jumps": [[50, 60, "+10"], [60, 70, "+10"], [70, 80, "+10"]]}, {"k": "base10", "a": 50, "b": 30, "op": "+", "cols": ["T", "O"], "answer": 80}],
    ],
    "prereq": [
        [{"k": "patternblocks", "set": "blocks", "pieces": ["square"], "outline": "rectangle"}, {"k": "shapes2d", "shapes": ["triangle", "rectangle", "square"]}, {"k": "geoboard", "size": 5, "shapes": [[[0, 4], [4, 4], [2, 0]], [[0, 0], [4, 0], [4, 2], [0, 2]], [[0, 0], [3, 0], [3, 3], [0, 3]]], "show": ["sides"]}],
        [{"k": "patternblocks", "set": "blocks", "pieces": ["hexagon"]}, {"k": "shapes2d", "shapes": ["hexagon"]}, {"k": "geoboard", "size": 5, "shapes": [[[1, 0], [3, 0], [4, 2], [3, 4], [1, 4], [0, 2]]], "show": ["sides"]}],
        [{"k": "shapes2d", "shapes": ["square", "circle", "triangle"], "show": ["sides"]}, {"k": "shapes3d", "shapes": ["sphere", "cube", "cone"]}, {"k": "shapehunt", "mode": "3d", "shapes": ["sphere", "cube", "cone"], "objects": ["ball", "dice", "party hat"]}],
    ],
    "ido": [
        [{"k": "shapes2d", "shapes": ["semicircle", "semicircle", "circle"]}, {"k": "shapehunt", "mode": "2d", "shapes": ["semicircle", "semicircle", "circle"]}],
        [{"k": "shapes3d", "shapes": ["cube"]}, {"k": "counters", "n": 4, "rows": 3}, {"k": "cube", "n": 4}],
        [{"k": "patternblocks", "set": "blocks", "pieces": ["square", "square", "square", "square"], "outline": "square"}, {"k": "shapes2d", "shapes": ["square", "rectangle"]}, {"k": "geoboard", "size": 5, "shapes": [[[0, 0], [3, 0], [3, 3], [0, 3]], [[0, 0], [4, 0], [4, 2], [0, 2]]], "show": ["sides"]}],
    ],
    "wedo": [
        [{"k": "patternblocks", "set": "blocks", "pieces": ["trapezoid", "trapezoid"], "outline": "hexagon"}, {"k": "shapes2d", "shapes": ["trapezoid", "hexagon"]}, {"k": "geoboard", "size": 5, "shapes": [[[1, 0], [3, 0], [4, 2], [0, 2]], [[1, 0], [3, 0], [4, 2], [3, 4], [1, 4], [0, 2]]], "show": ["sides"]}],
        [{"k": "patternblocks", "set": "blocks", "pieces": ["triangle", "triangle", "blue rhombus", "blue rhombus"], "outline": "hexagon"}, {"k": "shapes2d", "shapes": ["hexagon", "rhombus"]}, {"k": "geoboard", "size": 5, "shapes": [[[1, 0], [3, 0], [4, 2], [3, 4], [1, 4], [0, 2]], [[2, 0], [4, 2], [2, 4], [0, 2]]], "show": ["sides"]}],
        [{"k": "patternblocks", "set": "blocks", "pieces": ["triangle", "triangle", "triangle", "triangle", "blue rhombus"], "outline": "hexagon"}, {"k": "shapes2d", "shapes": ["hexagon", "equilateral triangle", "rhombus"]}, {"k": "geoboard", "size": 5, "shapes": [[[1, 0], [3, 0], [4, 2], [3, 4], [1, 4], [0, 2]], [[2, 0], [4, 2], [2, 4], [0, 2]]], "show": ["sides"]}],
        [{"k": "shapes3d", "shapes": ["cube"]}, {"k": "counters", "n": 5, "rows": 3}, {"k": "cube", "n": 5}],
        [{"k": "patternblocks", "set": "blocks", "pieces": [], "outline": "rectangle"}, {"k": "shapes2d", "shapes": ["rectangle", "right triangle"]}, {"k": "geoboard", "size": 5, "shapes": [[[0, 0], [4, 0], [4, 2], [0, 2]], [[0, 0], [0, 3], [3, 3]]], "show": ["sides"]}],
    ],
    "youdo": [
        [{"k": "patternblocks", "set": "blocks", "pieces": ["square", "square"], "outline": "rectangle"}, {"k": "shapes2d", "shapes": ["square", "rectangle"]}, {"k": "geoboard", "size": 5, "shapes": [[[0, 0], [3, 0], [3, 3], [0, 3]], [[0, 0], [4, 0], [4, 2], [0, 2]]], "show": ["sides"]}],
        [{"k": "patternblocks", "pieces": ["square"]}, {"k": "shapes2d", "shapes": ["square", "right triangle"]}, {"k": "geoboard", "size": 5, "shapes": [[[0, 0], [3, 0], [3, 3], [0, 3]], [[0, 0], [0, 3], [3, 3]]], "show": ["sides"]}],
        [{"k": "shapes3d", "shapes": ["cube"]}, {"k": "counters", "n": 5, "rows": 1}, {"k": "cube", "n": 5}],
        [{"k": "shapes2d", "shapes": ["semicircle"]}, {"k": "shapehunt", "mode": "2d", "shapes": ["semicircle"]}],
        [{"k": "shapes2d", "shapes": ["circle", "semicircle"]}, {"k": "shapehunt", "mode": "2d", "shapes": ["circle", "semicircle"]}],
        [{"k": "shapes2d", "shapes": ["circle", "semicircle"]}, {"k": "shapehunt", "mode": "2d", "shapes": ["circle", "semicircle"]}],
        [{"k": "patternblocks", "set": "blocks", "pieces": ["trapezoid", "triangle", "triangle", "triangle"], "outline": "hexagon"}, {"k": "shapes2d", "shapes": ["hexagon", "trapezoid"]}, {"k": "geoboard", "size": 5, "shapes": [[[1, 0], [3, 0], [4, 2], [3, 4], [1, 4], [0, 2]], [[1, 0], [3, 0], [4, 2], [0, 2]]], "show": ["sides"]}],
        [{"k": "patternblocks", "set": "blocks", "pieces": ["square", "square"], "outline": "rectangle"}, {"k": "shapes2d", "shapes": ["right triangle", "square", "rectangle"]}, {"k": "geoboard", "size": 5, "shapes": [[[0, 0], [0, 3], [3, 3]], [[0, 0], [3, 0], [3, 3], [0, 3]], [[0, 0], [4, 0], [4, 2], [0, 2]]], "show": ["sides"]}],
        [{"k": "patternblocks", "pieces": ["triangle"]}, {"k": "shapes2d", "shapes": ["right triangle", "triangle"]}, {"k": "geoboard", "size": 5, "shapes": [[[0, 0], [0, 3], [3, 3]], [[0, 4], [4, 4], [2, 0]]], "show": ["sides"]}],
    ],
    "exit": [
        [{"k": "patternblocks", "set": "blocks", "pieces": [], "outline": "square"}, {"k": "shapes2d", "shapes": ["right triangle", "square"]}, {"k": "geoboard", "size": 5, "shapes": [[[0, 0], [0, 3], [3, 3]], [[0, 0], [3, 0], [3, 3], [0, 3]]], "show": ["sides"]}],
        [{"k": "shapes3d", "shapes": ["cube"]}, {"k": "counters", "n": 4, "rows": 2}, {"k": "cube", "n": 4}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "tenframe", "count": 9, "count2": 6}, {"k": "numberline", "from": 0, "to": 20, "jumps": [[9, 10, "+1"], [10, 15, "+5"]]}),
        ({"k": "fingers"}, {"k": "numberline", "from": 0, "to": 30, "step": 5, "labels": "all", "jumps": [[10, 15, "+5"], [15, 20, "+5"]], "marks": [{"at": 20, "show": "?"}]}),
        ({"k": "base10", "a": 47, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 4, "ones": 7}),
        ({"k": "bundles", "tens": 5, "ones": 0}, {"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": "all", "jumps": [[50, 60, "+10"], [60, 70, "+10"], [70, 80, "+10"]]}),
    ],
    "prereq": [
        ({"k": "patternblocks", "set": "blocks", "pieces": ["square"], "outline": "rectangle"}, {"k": "shapes2d", "shapes": ["triangle", "rectangle", "square"]}),
        ({"k": "patternblocks", "set": "blocks", "pieces": ["hexagon"]}, {"k": "shapes2d", "shapes": ["hexagon"]}),
        ({"k": "shapes3d", "shapes": ["sphere", "cube", "cone"]}, {"k": "shapes2d", "shapes": ["square", "circle", "triangle"], "show": ["sides"]}),
    ],
    "ido": [
        ({"k": "shapes2d", "shapes": ["semicircle", "semicircle", "circle"]}, {"k": "shapehunt", "mode": "2d", "shapes": ["semicircle", "semicircle", "circle"]}),
        ({"k": "cube", "n": 4}, {"k": "dotcards", "n": 4, "layout": "scatter"}),
        ({"k": "patternblocks", "set": "blocks", "pieces": ["square", "square", "square", "square"], "outline": "square"}, {"k": "shapes2d", "shapes": ["square", "rectangle"]}),
    ],
    "wedo": [
        ({"k": "patternblocks", "set": "blocks", "pieces": ["trapezoid", "trapezoid"], "outline": "hexagon"}, {"k": "shapes2d", "shapes": ["trapezoid", "hexagon"]}),
        ({"k": "patternblocks", "set": "blocks", "pieces": ["triangle", "triangle", "blue rhombus", "blue rhombus"], "outline": "hexagon"}, {"k": "shapes2d", "shapes": ["hexagon", "rhombus", "equilateral triangle"]}),
        ({"k": "patternblocks", "set": "blocks", "pieces": ["triangle", "triangle", "triangle", "triangle", "blue rhombus"], "outline": "hexagon"}, {"k": "shapes2d", "shapes": ["hexagon", "rhombus"]}),
        ({"k": "cube", "n": 5}, {"k": "dotcards", "n": 5, "layout": "scatter"}),
        ({"k": "patternblocks", "set": "blocks", "pieces": [], "outline": "rectangle"}, {"k": "shapes2d", "shapes": ["rectangle", "right triangle"]}),
    ],
    "youdo": [
        ({"k": "patternblocks", "set": "blocks", "pieces": ["square", "square"], "outline": "rectangle"}, {"k": "geoboard", "size": 5, "shapes": [[[0, 0], [3, 0], [3, 3], [0, 3]], [[0, 0], [4, 0], [4, 2], [0, 2]]], "show": ["sides"]}),
        ({"k": "patternblocks", "pieces": ["square"]}, {"k": "shapes2d", "shapes": ["square", "right triangle"]}),
        ({"k": "cube", "n": 5}, {"k": "dotcards", "n": 5, "layout": "scatter"}),
        ({"k": "shapes2d", "shapes": ["semicircle", "circle"]}, {"k": "shapes2d", "shapes": ["semicircle"]}),
        ({"k": "shapes2d", "shapes": ["circle", "semicircle"]}, {"k": "shapehunt", "mode": "2d", "shapes": ["circle", "semicircle"]}),
        ({"k": "shapes2d", "shapes": ["circle", "semicircle"]}, {"k": "shapehunt", "mode": "2d", "shapes": ["circle", "semicircle"]}),
        ({"k": "patternblocks", "set": "blocks", "pieces": ["trapezoid", "triangle", "triangle", "triangle"], "outline": "hexagon"}, {"k": "shapes2d", "shapes": ["hexagon", "trapezoid"]}),
        ({"k": "patternblocks", "set": "blocks", "pieces": ["square", "square"], "outline": "rectangle"}, {"k": "shapes2d", "shapes": ["right triangle", "square", "rectangle"]}),
        ({"k": "patternblocks", "pieces": ["triangle"]}, {"k": "shapes2d", "shapes": ["right triangle", "square", "triangle"]}),
    ],
    "exit": [
        ({"k": "patternblocks", "set": "blocks", "pieces": [], "outline": "square"}, {"k": "shapes2d", "shapes": ["right triangle", "square"]}),
        ({"k": "cube", "n": 4}, {"k": "dotcards", "n": 4, "layout": "scatter"}),
    ],
})

# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 9 + 6 with your number cards.', choices=[14, 15, 16], answer=15, correct_when='Shows 15 (the number cards): 15', tool={'k': 'tenframe', 'count': 9, 'count2': 6}),
        dict(mode='hold_up', card='number', prompt='Show the next number with your number cards.', choices=[15, 20, 25], answer=20, correct_when='Shows 20 (the number cards): 20', tool={'k': 'hundred', 'multiples': 5, 'window': [1, 30], 'hide': [20]}),
        dict(mode='hold_up', card='number', prompt='Show the number with your number cards.', choices=[46, 47, 48], answer=47, correct_when='Shows 47 (the number cards): 47', tool={'k': 'bundles', 'tens': 4, 'ones': 7}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 50 + 30 with your number cards.', choices=[79, 80, 81], answer=80, correct_when='Shows 80 (the number cards): 80', tool={'k': 'bundles', 'tens': 5, 'ones': 0}),
    ],
    "prereq": [
        dict(mode='point', prompt='Point to the rectangle.', at=2, correct_when='Points to the rectangle (2nd shape)', tool={'k': 'patternblocks', 'set': 'blocks', 'pieces': ['square'], 'outline': 'rectangle'}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'patternblocks', 'set': 'blocks', 'pieces': ['hexagon']}),
        dict(mode='point', prompt='Point to the cube.', at=2, correct_when='Points to the cube (2nd)', tool={'k': 'shapes2d', 'shapes': ['square', 'circle', 'triangle'], 'show': ['sides']}),
    ],
    "ido": [
        dict(mode='tap', card='word', prompt='Point to the right one.', choices=['circle', 'square'], answer='circle', correct_when='Points to or taps circle: circle', tool={'k': 'shapes2d', 'shapes': ['semicircle', 'semicircle', 'circle']}),
        dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4 cubes', tool={'k': 'shapes3d', 'shapes': ['cube']}),
        dict(mode='point', prompt='Point to the shape the 2 rectangles make.', correct_when='Points to a larger square', tool={'k': 'patternblocks', 'set': 'blocks', 'pieces': ['square', 'square', 'square', 'square'], 'outline': 'square'}),
    ],
    "wedo": [
        dict(mode='tap', card='word', prompt='Point to the right one.', choices=['hexagon', 'triangle'], answer='hexagon', correct_when='Points to or taps hexagon: hexagon', tool={'k': 'patternblocks', 'set': 'blocks', 'pieces': ['trapezoid', 'trapezoid'], 'outline': 'hexagon'}),
        dict(mode='build', prompt='Show 2 triangles and 2 rhombuses, using pattern blocks.', correct_when='Builds it: Trace 4 of the 6 dashed lines. Leave out 2 lines that are not next to each other: each gap joins 2 ...', tool={'k': 'patternblocks', 'set': 'blocks', 'pieces': ['triangle', 'triangle', 'blue rhombus', 'blue rhombus'], 'outline': 'hexagon'}),
        dict(mode='build', prompt='Show 4 triangles and 1 rhombus, using pattern blocks.', correct_when='Builds it: 2 lines from the center make the rhombus (2 triangles joined); 3 more lines from the center make 4 ...', tool={'k': 'patternblocks', 'set': 'blocks', 'pieces': ['triangle', 'triangle', 'triangle', 'triangle', 'blue rhombus'], 'outline': 'hexagon'}),
        dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5 cubes', tool={'k': 'shapes3d', 'shapes': ['cube']}),
        dict(mode='build', prompt='Make 2 triangles, using pattern blocks.', correct_when='Builds it: a line from corner to corner', tool={'k': 'patternblocks', 'set': 'blocks', 'pieces': [], 'outline': 'rectangle'}),
    ],
    "youdo": [
        dict(mode='tap', card='word', prompt='Point to the right one.', choices=['rectangle', 'circle'], answer='rectangle', correct_when='Points to or taps rectangle: rectangle', tool={'k': 'patternblocks', 'set': 'blocks', 'pieces': ['square', 'square'], 'outline': 'rectangle'}),
        dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'patternblocks', 'pieces': ['square']}),
        dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5 cubes', tool={'k': 'shapes3d', 'shapes': ['cube']}),
        dict(mode='tap', card='word', prompt='Point to the right one.', choices=['half circle', 'square'], answer='half circle', correct_when='Points to or taps half circle: half circle', tool={'k': 'shapes2d', 'shapes': ['semicircle']}),
        dict(mode='build', prompt='Show 1 half circle and 2 quarter circles, using shape cards.', correct_when='Builds it: 1 line across the middle (2 halves), then 1 line from the center down to the edge (splits one half ...', tool={'k': 'shapes2d', 'shapes': ['circle', 'semicircle']}),
        dict(mode='build', prompt='Show 2 half circles, using shape cards.', correct_when='Builds it: 1 line across the middle (or 1 line from top to bottom): 2 half circles.', tool={'k': 'shapes2d', 'shapes': ['circle', 'semicircle']}),
        dict(mode='build', prompt='Show 1 trapezoid and 3 triangles, using pattern blocks.', correct_when='Builds it: 1 line across the middle (the trapezoid). 2 lines from the center in the other half (3 triangles).', tool={'k': 'patternblocks', 'set': 'blocks', 'pieces': ['trapezoid', 'triangle', 'triangle', 'triangle'], 'outline': 'hexagon'}),
        dict(mode='tap', card='word', prompt='Point to the right one.', choices=['rectangle', 'triangle'], answer='rectangle', correct_when='Points to or taps rectangle: rectangle', tool={'k': 'patternblocks', 'set': 'blocks', 'pieces': ['square', 'square'], 'outline': 'rectangle'}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='false', correct_when='Shows false: False. These 2 triangles make a larger triangle.', tool={'k': 'patternblocks', 'pieces': ['triangle']}),
    ],
    "exit": [
        dict(mode='tap', card='word', prompt='Point to the right one.', choices=['square', 'circle'], answer='square', correct_when='Points to or taps square: square', tool={'k': 'patternblocks', 'set': 'blocks', 'pieces': [], 'outline': 'square'}),
        dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4 cubes', tool={'k': 'shapes3d', 'shapes': ['cube']}),
    ],
})
