"""G3 · What is area?
Sources: WRM Y4 Autumn Block 3 (Area) Step 1 teaching slides, worksheet, TA pre-teach and its Guide D teaching guide
(Curriculum Hub). Pictures are redrawn: shapes made of equal squares on squared paper, a rectangle covered with
counters (gaps), the same 4 squares in different shapes. Area is found by counting squares (no formula yet).
CCSS test type added (MD test Q6, 3.MD.C.6): the area of an irregular shaded shape on a grid by counting squares.
Built by year batch yb42 in the new design (warm4, intros, tools, test formats)."""
from defs._yb42 import _gd, fr, frs, big, calc, Wm, vis, pick, lines, yes_no, mc, tf_rows, choices, sf, warm_guide, \
    big_boxes, finish
from defs._yb42_area import gmap, blank, shapes, circles_cover, unit_key, count
import svg

GR = lambda c, r: {"k": "grid", "cols": c, "rows": r}
AR = lambda r, c: {"k": "array", "rows": r, "cols": c, "showTotal": True}

S_I1 = [".......", ".#.....", ".#.....", ".#####.", "......."]
S_W1 = [".......", ".ooooo.", ".ooooo.", ".ooooo.", "......."]
S_Y1 = [".......", ".###...", ".#####.", ".#.....", "......."]
S_CC = [".##......", ".####....", ".#######.", "..######.", "..####...", "...###..."]
S_EX = [".....", ".###.", ".####", ".#...", "....."]
assert count(S_I1) == 7 and count(S_W1) == 15 and count(S_Y1) == 9 and count(S_CC) == 26 and count(S_EX) == 8


def _square():
    return svg._svg(150, 150, '<rect x="10" y="10" width="130" height="130" fill="#d7e6f7" stroke="#222" stroke-width="4"/>')


L = dict(
    id="G3_What_is_area", warm_h=40, check_h=46,
    tools=["grid", "array", "shapes2d", "counters"],
    grade="Grade 3",
    title="What is area?",
    ican="I can find the area of a shape by counting squares.",
    ccss="3.MD.C.5",
    wrm="WRM Year 4 · Autumn Block 3 · Step 1",
    student_intro="In this lesson we will learn what area is and count squares to find it.",
    warm4=[
        calc("7 × 4 =", "28", "Multiply", "fluency"),
        calc("23 × 3 =", "69", "Multiply", "last week"),
        Wm(f'Compare. Write &lt;, &gt; or =.{big(sf(1, 4) + " {B} " + sf(1, 3))}', "&lt; (1 quarter is less than 1 third)",
           "Compare 1 quarter and 1 third. Write <, > or =.", "Fractions", "last month"),
        calc("562 − 238 =", "324", "Subtract", "last term"),
    ],
    prereq=[
        dict(q=f'Name the shape. Circle.{vis(_square())}{choices(["circle", "square", "triangle"])}', a="square",
             slide="Name the shape: circle, square or triangle?"),
        dict(q=f'Write &lt;, &gt; or =.{big("15 {B} 12")}', a="&gt;", slide="15 ___ 12. Write <, > or =."),
        dict(q=f'Complete.{big("5 × 4 = 4 × {B}")}', a="5", slide="5 × 4 = 4 × ___"),
    ],
    intro=dict(
        vocab=[("area", "the space a flat shape covers"), ("unit square", "1 square: we count area in these"),
               ("shape", "a flat figure, like a square or a rectangle")],
        svg=gmap([".......", ".#####.", ".#####.", ".#####.", "......."], cell=40),
        rule="Area is the space a flat shape covers. Cover the shape with equal squares. No gaps. No overlaps. Count the squares. This shape covers 15 squares: the area is 15 square units.",
        stem="The area of the shape is ___ square units.",
    ),
    ido=[
        dict(prompt="Each square is 1 square unit. Find the area.", svg=gmap(S_I1, cell=40),
             work=frs("The shape covers {B} squares.", "The area is {B} square units."), a="7 squares. 7 square units."),
        dict(wide=True, prompt="Each shape is made of 4 equal squares. Find each area.",
             svg=shapes(["yyyy"], ["yy", "yy"], ["yy ", " yy"], cell=44, gap=50),
             work=fr("Each area is {B} square units."), a="4 square units. The areas are equal (the same)."),
    ],
    wedo=[
        dict(prompt="Find the area of the rectangle.", svg=gmap(S_W1, cell=38),
             work=fr("The area is {B} square units."), a="15 square units"),
        dict(prompt="Khadija covers a rectangle with 20 counters. Is the area exactly 20? Explain.",
             svg=circles_cover(5, 4, 22), work=yes_no() + lines(1),
             a="No. Circles leave gaps. The gaps are not counted. Use squares to measure area."),
        dict(prompt="Find each area. Then write &lt;, &gt; or =.", svg=shapes(["ppp", "ppp"], ["gggg", "gggg"], cell=40),
             work=frs("A = {B} square units", "B = {B} square units", "A {B} B"), a="6 and 8. A &lt; B."),
        dict(prompt="Which shape has an area of 5 square units? Circle.",
             svg=shapes(["###", "## "], ["####"], ["###", "###"], ["## ", " ##"], labels=["a", "b", "c", "d"], cell=34, gap=34),
             work=f'<p class="frame">{pick("a", "b", "c", "d")}</p>', a="a (b is 4, c is 6, d is 4)"),
    ],
    youdo=[
        dict(stars=1, prompt="Each square is 1 square unit. Find the area.", svg=gmap(S_Y1, cell=38),
             work=fr("The area is {B} square units."), a="9 square units"),
        dict(stars=1, prompt="Find the area of the rectangle.", svg=gmap(["oooooo", "oooooo"], cell=44),
             work=fr("The area is {B} square units."), a="12 square units"),
        dict(stars=1, prompt="Circle the shape with the greater area.", svg=shapes(["######"], ["###", "###", "###"], cell=36),
             work=f'<p class="frame">{pick("A", "B")}</p>', a="B (9 squares; A has 6)"),
        dict(stars=2, wide=True, prompt="This is 1 square unit. Find the area of the shaded shape.",
             svg=gmap(S_CC, cell=40, key=True),
             work=fr("The area is {B} square units."), a="26 square units"),
        dict(stars=2, wide=True, prompt="Circle all the shapes with an area of 6 square units.",
             svg=shapes(["###", "###"], ["#####"], ["####", "  ##"], ["###", "###", "#  "], labels=["a", "b", "c", "d"],
                        cell=36, gap=40),
             work=f'<p class="frame">{pick("a", "b", "c", "d")}</p>', a="a and c (b is 5, d is 7)"),
        dict(stars=2, wide=True, prompt="Look at shapes A and B. Circle True or False for each one.",
             svg=shapes(["gggg", "gggg"], ["ggg", "gg "], cell=40, gap=60),
             work=tf_rows("A has an area of 8 square units.", "B has an area of 6 square units.", "A has a greater area than B."),
             a="True. False (B is 5). True."),
        dict(stars=3, wide=True, prompt="Draw a shape with an area of 8 square units.", svg=blank(12, 5, 36), work="",
             a="Any shape of 8 whole squares joined side to side, for example 2 rows of 4."),
        dict(stars=3, prompt="Talal says: “A longer shape always has a greater area.” Is Talal right? Explain.",
             svg=shapes(["#######"], ["###", "###", "###"], cell=30, gap=36), work=yes_no() + lines(1),
             a="No. A is longer but covers 7 squares. B covers 9 squares. B has the greater area."),
    ],
    exit=[
        dict(wide=True, prompt="Each square is 1 square unit. Find the area.", svg=gmap(S_EX, cell=34),
             work=fr("The area is {B} square units."), a="8 square units"),
        dict(wide=True, prompt="Circle the shape with the greater area.", svg=shapes(["#####", "#####"], ["###", "###", "###"], cell=30),
             work=f'<p class="frame">{pick("A", "B")}</p>', a="A (10 squares; B has 9)"),
    ],
)

# ---------- Guide D (Y4 Aut B3 Step 1), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y4 · Autumn · Block 3 · Step 1 · What is area?"
L["guide_url"] = ""
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>Area is the space a flat shape covers. We cover it with equal squares and count them: “The area of the shape is ___ square units.”</p>
<div class="dnm"><b>Do not miss:</b> squares cover with no gaps and no overlaps; circles leave gaps. Moving the same squares into a new shape keeps the same area. A longer shape does not always have a greater area: count.</div>
<h4>Key model</h4><p>Shapes made of equal squares on squared paper; count each square once.</p>
<h4>Avoid</h4><p>Length × width (not taught yet). Saying “the inside” or “the outside”: say “the space it covers”.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: multiply facts (fluency), 2-digit × 1-digit (last week), compare unit fractions (last month), column subtraction (last term).</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Name a square.</li><li>15 &gt; 12.</li><li>5 × 4 = 4 × 5.</li></ul>
<div class="dnm"><b>Gate:</b> if students cannot count a set one by one and keep track, give them squares to move and cross off as they count.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>area</b> = the space a flat shape covers</li><li><b>unit square</b> = 1 square we count with</li><li><b>shape</b> = a flat figure</li></ul>
<h4>Teacher words</h4><ul><li>“Put your hand flat on the shape. That space is its area.”</li><li>“Are there any gaps? Do any squares overlap?”</li></ul>
<h4>Routine</h4><p>Look at the squares → count each square once (tick or dot it) → say “The area is ___ square units.”</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Count the squares in an L shape: 7 square units.</li><li>The same 4 squares in 3 shapes: the area stays 4.</li></ol>
<h4>Watch for</h4><ul><li><b>Counting a square twice:</b> “Put a dot in each square as you count.”</li><li><b>Different shape = different area:</b> “Count them. Is it still 4?”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>A counts the squares and dots each one. B checks and says the stem “The area is ___ square units.” Swap.</p>
<h4>Watch for</h4><ul><li><b>Counters give the area:</b> “Look at the gaps. Are they covered?”</li></ul>
<h4>If stuck</h4><p>Real square tiles on the picture: move each one off as you count.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Squared paper and square tiles on every desk.</p>
<h4>Skip if overloaded</h4><p>Protect: count squares to find an area and the shaded shape on the grid (★★). Leave Talal (★★★) until counting is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>Area 8 square units: counts squares.</li><li>A (10) is greater than B (9): compares by counting, not by looks.</li></ul>
<h4>Show call</h4><p>Show Khadija's counters. “Is 20 the exact area? How do you know?” (No: gaps.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: the 4 warm-up boxes and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“The area of the shape is ___ square units.” “Shape ___ has the greater area because ___.”</p><h4>Support</h4><p>Square tiles, squared paper, a pencil to dot each square.</p>""",
}
L["warm_guide"] = warm_guide("Multiplication chart for box 1; base ten blocks for box 2; fraction bars for box 3; grid paper for box 4.")
L["learn_guide"] = _gd(intro="In this part we learn 3 words: area, unit square and shape.",
                       point="Area is how much flat space a shape covers. Equal squares fit with no gaps, so we can count them.",
                       ell="Gesture: flat hand covers the shape for “area”. Say “square units” together, then point to 1 square.",
                       student="“The area of the shape is 15 square units.” Choral, partner, alone.",
                       tier2="Cover the shape with real square tiles, then count the tiles.",
                       watch="Counting the lines or the edge. Response: “We count the squares inside, not the sides.”")
for p, g in zip(L["prereq"], [
    _gd(intro="In this problem we name a shape.", point="4 equal sides and 4 square corners make a square.",
        say="“Count the sides. Are they the same length?”", ell="Frame: “It is a square.”", tier2="Run a finger round the 4 sides.",
        watch="Calling it a rectangle only. Response: “A square is a special rectangle: all 4 sides are equal.”", tools=[{"k": "shapes2d"}]),
    _gd(intro="In this problem we compare 2 numbers.", point="15 is more than 12, so 15 &gt; 12. The open side faces the greater number.",
        say="“Which number is greater?”", ell="Frame: “15 is greater than 12.”", tier2="Show 15 and 12 on a number line.",
        watch="Writing &lt;. Response: “The wide mouth opens to the greater number.”", tools=[{"k": "numberline", "from": 0, "to": 20}]),
    _gd(intro="In this problem we swap the numbers in a × fact.", point="5 rows of 4 and 4 rows of 5 are the same array: 20.",
        say="“Turn the array. Is the total the same?”", ell="Frame: “5 × 4 is the same as 4 × 5.”", tier2="Build a 5 by 4 array and turn it.",
        watch="Writing 20. Response: “Both sides equal 20. What number makes 4 × ___ = 20?”",
        stuck="Gate: build arrays with counters.", tools=[AR(5, 4)]),
]): p["guide"] = g
for p, g in zip(L["ido"], [
    _gd(intro="In this problem we count squares to find the area.", point="The shape covers 7 equal squares, so the area is 7 square units.",
        steps="1. Start at the top. 2. Dot each square as you count. 3. Say the area with the unit.",
        say="“Each square is 1 square unit. How many squares does the shape cover?”", student="“The area of the shape is 7 square units.”",
        ell="Point and say: “square, square, square ...”. Students echo the count.", tier2="Lay 7 square tiles on the shape.",
        watch="Counting the corner square twice. Response: “Dot it once. Does it already have a dot?”", tools=[GR(7, 5)]),
    _gd(intro="In this problem we see the same area in different shapes.", point="Each shape uses the same 4 squares. Moving squares changes the shape, not the area.",
        steps="1. Count A. 2. Count B. 3. Count C. 4. Compare.", say="“Did we add or take away a square? So is the area the same?”",
        student="“All the shapes have an area of 4 square units.”", ell="Teach “the same”: hold up 4 tiles, move them, count again.",
        tier2="Move 4 real tiles from shape A into shape B and C.", watch="Saying the long shape is bigger. Response: “Count the squares. 4 and 4.”",
        tools=[GR(8, 4)]),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="In this problem we find the area of a rectangle.", point="3 rows of 5 squares: 15 squares, so the area is 15 square units.",
        say="“Count row by row: 5, 10, 15.”", ell="Frame: “There are 3 rows of 5. The area is 15 square units.”",
        tier2="Count each square with a dot, then try counting in rows.", watch="Counting only the edge squares. Response: “The middle squares are covered too.”",
        tools=[AR(3, 5)]),
    _gd(intro="In this problem we check if counters measure area.", point="Circles do not fit together. The gaps are part of the area but are not counted, so 20 is not exact.",
        say="“Look between the counters. Is that space covered?”", student="“No. The counters leave gaps.”",
        ell="Teach “gap” (empty space): point to one gap.", tier2="Lay counters, then square tiles, on the same rectangle.",
        watch="Saying yes, 20. Response: “Point to a gap. Did we count it?”", tools=[{"k": "counters"}]),
    _gd(intro="In this problem we compare 2 areas.", point="A covers 6 squares and B covers 8 squares. 6 &lt; 8, so A has the smaller area.",
        say="“Count A. Count B. Which is more?”", ell="Frame: “A is less than B.”", tier2="Tiles for each shape side by side.",
        watch="Writing &gt;. Response: “The open side faces the greater area: B.”", tools=[GR(9, 3)]),
    _gd(intro="In this problem we find the shape with an area of 5.", point="Only shape a covers 5 squares; b and d cover 4, c covers 6.",
        say="“Count each shape. Which one is 5?”", ell="Read the choices: “a, b, c, d”.", tier2="Write the count under each shape first.",
        watch="Picking the widest shape. Response: “Count, do not guess by looks.”", tools=[GR(10, 3)]),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem we count squares to find the area.", point="★ 3 + 5 + 1 = 9 squares, so the area is 9 square units.",
        steps="1. Dot each square. 2. Count the dots. 3. Write the area.", tell="“Count each square once. Dot it.”",
        ell="Frame: “The area is ___ square units.”", tier2="Count row by row: 3, then 5, then 1.",
        watch="Writing 8 (missed a square). Response: “Count again. Did every square get a dot?”", tools=[GR(7, 5)]),
    _gd(intro="In this problem we find the area of a rectangle.", point="★ 2 rows of 6 squares: 12 squares.",
        steps="1. Count the top row. 2. Count the next row. 3. Add: 6 + 6.", tell="“Count row by row.”",
        ell="Frame: “2 rows of 6 is 12.”", tier2="Dot each square.", watch="Writing 8 (counted the edge). Response: “Count every square, not the sides.”",
        tools=[AR(2, 6)]),
    _gd(intro="In this problem we find the greater area.", point="★ A is longer but covers 6 squares. B covers 9 squares. B has the greater area.",
        steps="1. Count A. 2. Count B. 3. Circle the greater number.", tell="“Do not choose the longest. Count.”",
        ell="Frame: “B has the greater area because ___.”", tier2="Write the count under each shape.",
        watch="Circling A because it is long. Response: “How many squares does A cover?”", tools=[GR(10, 3)]),
    _gd(intro="In this problem we find the area of a shaded shape.", point="★★ Count the shaded squares row by row: 2 + 4 + 7 + 6 + 4 + 3 = 26 square units.",
        steps="1. Count the shaded squares in row 1. 2. Write the number at the side. 3. Do every row. 4. Add the row numbers.",
        tell="“Count only the shaded squares. Write each row's number at the side.”",
        ell="Frame: “The area of the shaded shape is ___ square units.”", tier2="Cover all rows but one with paper; count, then slide down.",
        watch="Counting the white squares too. Response: “Is that square shaded? Only count shaded.”", tools=[GR(9, 6)]),
    _gd(intro="In this problem we find all shapes with an area of 6.", point="★★ a covers 6 and c covers 6. b covers 5 and d covers 7.",
        steps="1. Count each shape. 2. Write the number under it. 3. Circle every 6.", tell="“There can be more than 1 answer.”",
        ell="Teach “all”: circle every one that is 6.", tier2="Tiles to build each shape.",
        watch="Circling only 1 shape. Response: “Check the others. Is there another 6?”", tools=[GR(12, 4)]),
    _gd(intro="In this problem we check if each sentence is true.", point="★★ A covers 8 squares, B covers 5. So line 2 is false.",
        steps="1. Count A and B. 2. Read a line. 3. Circle True or False.", tell="“Count first. Then read.”",
        ell="Teach True = right, False = not right.", tier2="Write the counts on the shapes.",
        watch="Calling line 2 true. Response: “Count B again. 3 and 2.”", tools=[GR(9, 2)]),
    _gd(intro="In this problem we draw a shape with an area of 8.", point="★★★ Any 8 whole squares joined side to side have an area of 8 square units.",
        steps="1. Shade 1 square. 2. Shade a square next to it, side to side. 3. Stop at 8. 4. Count to check.",
        tell="“Squares must touch on a full side.”", ell="Frame: “My shape has an area of 8 square units.”",
        tier2="Build it with 8 tiles first, then shade.", watch="Shading 7 or 9. Response: “Count your squares. Is it 8?”",
        reveals="Understands area as a count of squares. Skip if overloaded.", tools=[GR(12, 5)]),
    _gd(intro="In this problem we check Talal and explain.", point="★★★ A is longer but covers 7 squares; B covers 9. Length does not tell the area.",
        steps="1. Count A. 2. Count B. 3. Compare. 4. Write why Talal is not right.", tell="“Long is not the same as big area. Count.”",
        ell="Frame: “Talal is not right because ___ has ___ squares.”", tier2="Tiles for A and B.",
        watch="Agreeing with Talal. Response: “Which shape covers more squares?”", reveals="Separates length from area.", tools=[GR(10, 3)]),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="In this problem we find an area.", point="3 + 4 + 1 = 8 squares: 8 square units.", reveals="Counts squares for area.",
        ell="Read it aloud.", tier2="Allow dots.", watch="Writing 7 or 9. Note it; reteach dot and count.", tools=[GR(5, 5)]),
    _gd(intro="In this problem we compare 2 areas.", point="A covers 10 squares, B covers 9. A is greater.", reveals="Compares by counting, not by looks.",
        ell="Read it aloud.", tier2="Allow counts under shapes.", watch="Circling B (it looks taller). Note it; reteach counting.", tools=[GR(9, 3)]),
]): p["guide"] = g
L["wedo"] = [L["wedo"][i] for i in (0, 1, 3, 2)]
big_boxes(L)
finish(L)

# ---------- 27 Nov gap fix: warm-up box notes, a support card on every problem (defs/_g3gap.py)
from defs._g3gap import done, S, W, wmul, wsub, ARR, GRID, COL, FB, SH, NL, PV  # noqa: E402


def cover(n, cols, rows, extra=None):
    """support card: area by covering with unit squares."""
    return S(["Cover the shape with square tiles. No gaps, no overlaps.", "Move each tile off as you count it.", f"Count the tiles: {n} square units."],
             ["Draw the shape on grid paper.", "Write 1, 2, 3 … in each square.", f"The last number is the area: {n}."], "“Area is how many squares cover the shape.”", [GRID(cols, rows)], extra)


def cmp2(a, b, cols, rows, extra=None):
    return S([f"Cover each shape with square tiles.", f"Count the tiles: {a} and {b}.", "More tiles means a greater area."],
             ["Number the squares in each shape.", "Compare the last numbers."], "“Count the squares, then compare.”", [GRID(cols, rows)], extra)


done(L, warm=[
    wmul(7, 4),
    W("In this box we multiply 23 × 3.", ["Partition 23 into 20 and 3.", "20 × 3 = 60. 3 × 3 = 9.", "60 + 9 = 69."],
      "Multiply the tens and the ones, then add.", "Frame: “23 × 3 is 3 groups of 23.”", "Build 3 groups of 23 with base 10 blocks.",
      "Writing 29 or 609. Response: “20 × 3 is 60. Then add 9.”", [COL("x", 23, 3)],
      S(["Build 23 three times with base 10 blocks.", "Tens: 6 tens = 60. Ones: 9. 69."], ["Draw 3 rows: 2 tens and 3 ones in each.", "60 + 9 = 69."], "“3 groups of 23. Tens, then ones.”", [COL("x", 23, 3), PV(69, ["T", "O"])])),
    W("In this box we compare 1 quarter and 1 third.", ["Quarters: 4 equal parts. Thirds: 3 equal parts.", "Fewer parts means bigger parts.", "1 quarter < 1 third."],
      "Unit fractions: the bigger the denominator, the smaller the part.", "Frame: “1 quarter is less than 1 third.”", "Fold 2 strips: quarters and thirds. Shade 1 part of each.",
      "Writing > because 4 > 3. Response: “Shade both. Which part is bigger?”", [FB(4, 1), FB(3, 1)],
      S(["Fold one strip into 4 parts and one into 3. Shade 1 part of each.", "Lay them side by side."], ["Draw 2 bars the same length: 4 parts and 3 parts.", "Shade 1 part of each. Which is longer?"], "“Thirds are bigger than quarters.”", [FB(4, 1), FB(3, 1)])),
    wsub(562, 238),
], sup={
    "prereq": [
        S(["Hold up a square tile, a circle and a triangle.", "4 equal sides and 4 square corners: a square."], ["Draw the 3 shapes.", "Count the sides of each."], "“A square has 4 equal sides.”", [SH("square", "circle", "triangle")]),
        S(["Make towers of 15 and 12 cubes.", "Stand them side by side: 15 is taller."], ["Mark 15 and 12 on a number line.", "15 is further right: 15 > 12."], "“15 is greater than 12.”", [NL(0, 20, 1, labels=[0, 5, 10, 12, 15, 20], marks=[12, 15])]),
        S(["Make 5 rows of 4 counters. Turn the tray: 4 rows of 5.", "Both are 20."], ["Draw a 5 by 4 array.", "Count it both ways."], "“Turning the array does not change the total.”", [ARR(5, 4, showTotal=True)]),
    ],
    "ido": [
        cover(7, 7, 5),
        S(["Build both shapes with 4 square tiles each.", "Move the tiles of one to make the other: still 4."], ["Number the squares in each shape: 4 and 4.", "Different shapes, the same area."], "“Same number of squares: same area.”", [GRID(8, 4)]),
    ],
    "wedo": [
        S(["Make 3 rows of 5 square tiles.", "Count in 5s: 5, 10, 15."], ["Draw the rectangle on grid paper.", "Write 5 by each row. 3 rows: 15."], "“3 rows of 5 squares.”", [ARR(3, 5, showTotal=True), GRID(5, 3)]),
        S(["Cover a rectangle with counters, then with square tiles.", "The counters leave gaps. The tiles fit with no gaps."], ["Draw circles in a rectangle: shade the gaps.", "The gaps are not counted."], "“Use squares to measure area.”", [{"k": "counters", "n": 20, "rows": 5}, GRID(5, 4)]),
        S(["Build each shape with tiles.", "Count the tiles: a 5, b 4, c 6, d 4."], ["Number the squares in each shape.", "Circle the shape whose last number is 5."], "“Count every square once.”", [GRID(10, 3)]),
        cmp2(6, 8, 9, 3),
    ],
    "youdo": [
        cover(9, 7, 5),
        S(["Make 2 rows of 6 square tiles.", "Count in 6s: 6, 12."], ["Draw the rectangle. Write 6 by each row.", "2 rows of 6: 12."], "“2 rows of 6 squares.”", [ARR(2, 6, showTotal=True), GRID(6, 2)]),
        cmp2(6, 9, 10, 3),
        cover(26, 9, 6, "Count the full rows first, then the extra squares."),
        S(["Build each shape with tiles.", "Count the tiles: a 6, b 5, c 6, d 7."], ["Number the squares in each shape.", "Circle the shapes whose last number is 6."], "“Count every square once.”", [GRID(12, 4)]),
        S(["Build A and B with tiles. Count each: A 8, B 5.", "Check each sentence against the tiles."], ["Number the squares in A and B.", "Write the area under each shape."], "“Count, then check each sentence.”", [GRID(9, 2)]),
        S(["Take 8 square tiles.", "Join them side to side to make any shape."], ["Shade 8 squares on grid paper.", "For example 2 rows of 4."], "“Any shape of 8 squares has an area of 8.”", [GRID(12, 5)]),
        S(["Build A (long, 7 tiles) and B (9 tiles).", "A is longer, but B has more tiles."], ["Number the squares in each shape.", "Compare the counts, not the lengths."], "“Area is the space covered, not the length.”", [GRID(10, 3)]),
    ],
    "exit": [cover(8, 5, 5), cmp2(10, 9, 9, 3)],
})

# ---------- best tools (G3 best-tools wave, 27 Nov; handoff/team/BESTTOOLS.md) ----------
# Each problem's 2-3 best tools, best first, pre-loaded with its own numbers (rank 1 = the model that shows the
# problem's structure; planned tools show as coming soon, at least one built tool in every row), then the Visual /
# concrete support card's (concrete_tool, visual_tool). Called last, after any no_slash / post-processing.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "array", "rows": 7, "cols": 4, "showTotal": True}, {"k": "countingstick", "step": 4, "ask": [7]}, {"k": "multchart", "col": 4, "hit": [7, 4]}],
        [{"k": "equalgroups", "groups": 3, "each": 23, "total": "?", "answer": 69}, {"k": "column", "op": "x", "a": 23, "b": 3, "mode": "steps"}, {"k": "areamodel", "a": 23, "b": 3, "split": "place"}],
        [{"k": "fractionbar", "den": 4, "shaded": 1}, {"k": "fractionstrips", "dens": [1, 3, 4], "shade": {"4": 1, "3": 1}}, {"k": "numberline", "from": 0, "to": 1, "den": 4, "labels": "ends", "marks": [{"at": "1/4", "show": "?"}]}],
        [{"k": "base10", "a": 562, "b": 238, "op": "-", "cols": ["H", "T", "O"]}, {"k": "column", "op": "-", "a": 562, "b": 238, "mode": "steps"}, {"k": "pvchart", "digits": 562}],
    ],
    "prereq": [
        [{"k": "shapes2d"}, {"k": "geoboard", "size": 9, "shapes": [[[0, 0], [3, 0], [3, 3], [0, 3]], [[4, 0], [8, 0], [6, 3]]], "show": ["sides", "angles"]}],
        [{"k": "numberline", "from": 0, "to": 20}, {"k": "compare", "a": 12, "b": 15, "towers": True}],
        [{"k": "grid", "cols": 4, "rows": 5}, {"k": "areatiles", "cols": 4, "rows": 5}, {"k": "geoboard", "size": 6, "shapes": [[[0, 0], [4, 0], [4, 5], [0, 5]]], "show": ["area", "perimeter"]}],
    ],
    "ido": [
        [{"k": "grid", "cols": 7, "rows": 5}, {"k": "areatiles", "cols": 7, "rows": 5}, {"k": "geoboard", "size": 8, "shapes": [[[0, 0], [7, 0], [7, 5], [0, 5]]], "show": ["area", "perimeter"]}],
        [{"k": "grid", "cols": 8, "rows": 4}, {"k": "areatiles", "cols": 8, "rows": 4}, {"k": "geoboard", "size": 9, "shapes": [[[0, 0], [8, 0], [8, 4], [0, 4]]], "show": ["area", "perimeter"]}],
    ],
    "wedo": [
        [{"k": "grid", "cols": 5, "rows": 3}, {"k": "areatiles", "cols": 5, "rows": 3}, {"k": "geoboard", "size": 6, "shapes": [[[0, 0], [5, 0], [5, 3], [0, 3]]], "show": ["area", "perimeter"]}],
        [{"k": "counters"}, {"k": "array", "rows": 5, "cols": 4, "showTotal": True}, {"k": "areatiles", "cols": 5, "rows": 4}],
        [{"k": "grid", "cols": 10, "rows": 3}, {"k": "areatiles", "cols": 10, "rows": 3}, {"k": "geoboard", "size": 11, "shapes": [[[0, 0], [10, 0], [10, 3], [0, 3]]], "show": ["area", "perimeter"]}],
        [{"k": "grid", "cols": 9, "rows": 3}, {"k": "areatiles", "cols": 9, "rows": 3}, {"k": "geoboard", "size": 10, "shapes": [[[0, 0], [9, 0], [9, 3], [0, 3]]], "show": ["area", "perimeter"]}],
    ],
    "youdo": [
        [{"k": "grid", "cols": 7, "rows": 5}, {"k": "areatiles", "cols": 7, "rows": 5}, {"k": "geoboard", "size": 8, "shapes": [[[0, 0], [7, 0], [7, 5], [0, 5]]], "show": ["area", "perimeter"]}],
        [{"k": "grid", "cols": 6, "rows": 2}, {"k": "areatiles", "cols": 6, "rows": 2}, {"k": "geoboard", "size": 7, "shapes": [[[0, 0], [6, 0], [6, 2], [0, 2]]], "show": ["area", "perimeter"]}],
        [{"k": "grid", "cols": 10, "rows": 3}, {"k": "areatiles", "cols": 10, "rows": 3}, {"k": "geoboard", "size": 11, "shapes": [[[0, 0], [10, 0], [10, 3], [0, 3]]], "show": ["area", "perimeter"]}],
        [{"k": "grid", "cols": 9, "rows": 6}, {"k": "areatiles", "cols": 9, "rows": 6}, {"k": "geoboard", "size": 10, "shapes": [[[0, 0], [9, 0], [9, 6], [0, 6]]], "show": ["area", "perimeter"]}],
        [{"k": "grid", "cols": 12, "rows": 4}, {"k": "areatiles", "cols": 12, "rows": 4}, {"k": "array", "rows": 4, "cols": 12, "showTotal": True}],
        [{"k": "grid", "cols": 9, "rows": 2}, {"k": "areatiles", "cols": 9, "rows": 2}, {"k": "geoboard", "size": 10, "shapes": [[[0, 0], [9, 0], [9, 2], [0, 2]]], "show": ["area", "perimeter"]}],
        [{"k": "grid", "cols": 12, "rows": 5}, {"k": "areatiles", "cols": 12, "rows": 5}, {"k": "array", "rows": 5, "cols": 12, "showTotal": True}],
        [{"k": "grid", "cols": 10, "rows": 3}, {"k": "areatiles", "cols": 10, "rows": 3}, {"k": "geoboard", "size": 11, "shapes": [[[0, 0], [10, 0], [10, 3], [0, 3]]], "show": ["area", "perimeter"]}],
    ],
    "exit": [
        [{"k": "grid", "cols": 5, "rows": 5}, {"k": "areatiles", "cols": 5, "rows": 5}, {"k": "geoboard", "size": 6, "shapes": [[[0, 0], [5, 0], [5, 5], [0, 5]]], "show": ["area", "perimeter"]}],
        [{"k": "grid", "cols": 9, "rows": 3}, {"k": "areatiles", "cols": 9, "rows": 3}, {"k": "geoboard", "size": 10, "shapes": [[[0, 0], [9, 0], [9, 3], [0, 3]]], "show": ["area", "perimeter"]}],
    ],
})
set_support_tools(L, {
    "warm": [
        ({"k": "array", "rows": 7, "cols": 4, "showTotal": True}, {"k": "array", "rows": 7, "cols": 4, "showTotal": True}),
        ({"k": "base10", "a": 69, "op": "show", "cols": ["T", "O"]}, {"k": "equalgroups", "groups": 3, "each": 23, "total": "?", "answer": 69}),
        ({"k": "paperfold", "shape": "strip", "parts": 4, "shade": 1}, {"k": "fractionbar", "den": 4, "shaded": 1}),
        ({"k": "base10", "a": 562, "b": 238, "op": "-", "cols": ["H", "T", "O"]}, {"k": "pvchart", "digits": 562}),
    ],
    "prereq": [
        ({"k": "shapes2d", "shapes": ["square", "circle", "triangle"], "show": ["sides"]}, {"k": "shapes2d"}),
        ({"k": "numberline", "from": 0, "to": 20, "step": 1, "labels": [0, 5, 10, 12, 15, 20], "marks": [12, 15]}, {"k": "numberline", "from": 0, "to": 20}),
        ({"k": "array", "rows": 5, "cols": 4, "showTotal": True}, {"k": "array", "rows": 5, "cols": 4, "showTotal": True}),
    ],
    "ido": [
        ({"k": "areatiles", "cols": 7, "rows": 5}, {"k": "grid", "cols": 7, "rows": 5}),
        ({"k": "areatiles", "cols": 8, "rows": 4}, {"k": "grid", "cols": 8, "rows": 4}),
    ],
    "wedo": [
        ({"k": "areatiles", "cols": 5, "rows": 3}, {"k": "grid", "cols": 5, "rows": 3}),
        ({"k": "areatiles", "cols": 5, "rows": 4}, {"k": "equalgroups", "groups": 5, "each": 4, "total": "?", "answer": 20}),
        ({"k": "areatiles", "cols": 10, "rows": 3}, {"k": "grid", "cols": 10, "rows": 3}),
        ({"k": "areatiles", "cols": 9, "rows": 3}, {"k": "grid", "cols": 9, "rows": 3}),
    ],
    "youdo": [
        ({"k": "areatiles", "cols": 7, "rows": 5}, {"k": "grid", "cols": 7, "rows": 5}),
        ({"k": "areatiles", "cols": 6, "rows": 2}, {"k": "grid", "cols": 6, "rows": 2}),
        ({"k": "areatiles", "cols": 10, "rows": 3}, {"k": "grid", "cols": 10, "rows": 3}),
        ({"k": "areatiles", "cols": 9, "rows": 6}, {"k": "grid", "cols": 9, "rows": 6}),
        ({"k": "areatiles", "cols": 12, "rows": 4}, {"k": "grid", "cols": 12, "rows": 4}),
        ({"k": "areatiles", "cols": 9, "rows": 2}, {"k": "grid", "cols": 9, "rows": 2}),
        ({"k": "areatiles", "cols": 12, "rows": 5}, {"k": "grid", "cols": 12, "rows": 5}),
        ({"k": "areatiles", "cols": 10, "rows": 3}, {"k": "grid", "cols": 10, "rows": 3}),
    ],
    "exit": [
        ({"k": "areatiles", "cols": 5, "rows": 5}, {"k": "grid", "cols": 5, "rows": 5}),
        ({"k": "areatiles", "cols": 9, "rows": 3}, {"k": "grid", "cols": 9, "rows": 3}),
    ],
})
