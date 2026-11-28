"""G3 · Make shapes.
Sources: WRM Y4 Autumn Block 3 (Area) Step 3 teaching slides, worksheet, TA pre-teach and its Guide D teaching guide
(Curriculum Hub). Pictures are redrawn: shapes of whole squares joined side to side on squared paper, a shape to
finish by shading, blank squared paper to draw on. Area is found by counting squares (no formula yet).
Built by year batch yb42 in the new design (warm4, intros, tools, test formats)."""
from defs._yb42 import _gd, fr, frs, big, calc, Wm, vis, pick, lines, yes_no, sf, warm_guide, big_boxes, finish, W
from defs._yb42_area import gmap, blank, shapes, count
import svg

GR = lambda c, r: {"k": "grid", "cols": c, "rows": r}
AR = lambda r, c: {"k": "array", "rows": r, "cols": c, "showTotal": True}

S_I1 = [".......", ".###...", "...##..", "......."]
S_W2 = [".......", ".ppppp.", "...p...", ".......", "......."]   # 6: shade 5 more to make 11
S_Y2 = ["......", ".##...", ".##...", "......"]
S_Y3 = ["ooo ", "oooo", " o  "]
S_Y5 = [".....", "..o..", ".ooo.", "..o..", "....."]
S_EX = ["........", ".###....", "........", "........"]
DORA = ["####", "#   ", "#   "]
TOMMY = ["###", "  #", "  #", "  #"]
assert count(S_I1) == 5 and count(S_W2) == 6 and count(S_Y2) == 4 and count(S_Y3) == 8 and count(S_Y5) == 5
assert count(DORA) == count(TOMMY) == 6 and count(S_EX) == 3


def _diag():
    """4 squares that touch only at their corners (not one shape)."""
    c, b = 48, ""
    for k in range(4):
        b += f'<rect x="{4 + k * c}" y="{4 + k * c}" width="{c}" height="{c}" fill="#9ecbe8" stroke="#222" stroke-width="2.4"/>'
    return svg._svg(4 * c + 8, 4 * c + 8, b)


L = dict(
    id="G3_Make_shapes", warm_h=40, check_h=46,
    tools=["grid", "array", "patternblocks", "shapes2d"],
    grade="Grade 3",
    title="Make shapes",
    ican="I can make shapes with a given area.",
    ccss="3.MD.C.5, 3.MD.C.6",
    wrm="WRM Year 4 · Autumn Block 3 · Step 3",
    student_intro="In this lesson we will join squares to make shapes with a given area.",
    warm4=[
        calc("9 × 3 =", "27", "Multiply", "fluency"),
        calc("34 × 2 =", "68", "Multiply", "last week"),
        calc("40 ÷ 5 =", "8", "Divide", "last month"),
        calc("406 − 158 =", "248", "Subtract", "last term"),
    ],
    prereq=[
        dict(q=f'Complete.{big("4 + 4 + 4 = {B}")}', a="12", slide="4 + 4 + 4 = ___"),
        dict(q=f'Count the squares.{vis(gmap(["####", "####", "####"], cell=30))}{big("3 rows of 4 = {B}")}', a="12",
             slide="3 rows of 4 = ___"),
        dict(q=f'Complete.{big("2 × 6 = {B}")}', a="12", slide="2 × 6 = ___"),
    ],
    intro=dict(
        vocab=[("area", "the space a flat shape covers"), ("unit square", "1 square: we count area in these"),
               ("side", "a straight edge of a square")],
        svg=shapes(["######"], ["###", "###"], ["####", "##  "], cell=40, gap=44),
        rule="Join whole squares side to side to make a shape. The area is the number of squares. 6 squares make many shapes. Every one has an area of 6 square units.",
        stem="There are ___ squares inside the shape. The area of the shape is ___ square units.",
    ),
    ido=[
        dict(prompt="Make a shape with an area of 5 square units.", svg=gmap(S_I1, cell=42),
             work=frs("There are {B} squares.", "The area is {B} square units."), a="5 squares. 5 square units."),
        dict(prompt="Look at the 2 shapes. Find each area.", svg=shapes(["####", "##  "], ["###", "###"], cell=40, gap=40),
             work=frs("A = {B} square units", "B = {B} square units"), a="6 and 6: different shapes, the same area."),
    ],
    wedo=[
        dict(prompt="Draw a shape with an area of 7 square units.", svg=blank(9, 3, 32), work="",
             a="Any 7 whole squares joined side to side, for example a row of 4 and a row of 3."),
        dict(prompt="Shade more squares. Make the area 11 square units.", svg=W(gmap(S_W2, cell=40)),
             work=fr("Shade {B} more squares."), a="5 more squares (6 + 5 = 11)"),
        dict(prompt="Tiny says: “My 4 squares make 1 shape.” Is Tiny right? Explain.", svg=_diag(),
             work=yes_no() + lines(1), a="No. The squares only touch at the corners. Squares must join on a full side."),
        dict(wide=True, prompt="Circle all the shapes with an area of 10 square units.",
             svg=shapes(["#####", "#####"], ["##", "##", "##", "##"], ["####", "##  ", "####"], ["###", "###", "###"],
                        labels=["a", "b", "c", "d"], cell=34, gap=40),
             work=f'<p class="frame">{pick("a", "b", "c", "d")}</p>', a="a and c (b is 8, d is 9)"),
    ],
    youdo=[
        dict(stars=1, prompt="Draw a shape with an area of 6 square units.", svg=blank(9, 3, 32), work="",
             a="Any 6 whole squares joined side to side."),
        dict(stars=1, prompt="Shade more squares. Make the area 9 square units.", svg=W(gmap(S_Y2, cell=42)),
             work=fr("Shade {B} more squares."), a="5 more squares (4 + 5 = 9)"),
        dict(stars=1, prompt="Find the area of the shape.", svg=gmap(S_Y3, cell=46),
             work=fr("The area is {B} square units."), a="8 square units"),
        dict(stars=2, wide=True, prompt="Draw 2 different rectangles. Each has an area of 12 square units.", svg=blank(16, 4, 30), work="",
             a="Two of: 2 rows of 6, 3 rows of 4, 1 row of 12 (or turned: 6 rows of 2, 4 rows of 3)."),
        dict(stars=2, prompt="Shade more squares to make a square. Then find its area.", svg=W(gmap(S_Y5, cell=44)),
             work=frs("Shade {B} more squares.", "The area is {B} square units."), a="4 more squares. The 3 by 3 square has an area of 9 square units."),
        dict(stars=2, wide=True, prompt="Which shape does NOT have an area of 8 square units? Circle.",
             svg=shapes(["####", "####"], ["########"], ["###", "###", "#  "], ["##  ", "####", "##  "], labels=["a", "b", "c", "d"],
                        cell=30, gap=36),
             work=f'<p class="frame">{pick("a", "b", "c", "d")}</p>', a="c (it has 7 squares)"),
        dict(stars=3, prompt="Tommy says: “My shape is different from Dora's. It has the same area.” Is Tommy right? Explain.",
             svg=shapes(DORA, TOMMY, labels=["Dora", "Tommy"], cell=34, gap=50), work=yes_no() + lines(1),
             a="No. Both have an area of 6 square units, but Tommy's shape is Dora's shape turned. It is the same shape."),
        dict(stars=3, prompt="Whitney says: “I cannot make a square with an odd number of squares.” Is Whitney right? Explain.",
             svg=blank(8, 3, 34), work=yes_no() + lines(1),
             a="No. 9 squares make a 3 by 3 square (also 1 and 25)."),
    ],
    exit=[
        dict(wide=True, prompt="Shade more squares. Make the area 8 square units.", svg=W(gmap(S_EX, cell=40)),
             work=fr("Shade {B} more squares."), a="5 more squares (3 + 5 = 8), joined side to side"),
        dict(wide=True, prompt="Draw a shape with an area of 5 square units.", svg=blank(10, 3, 32), work="",
             a="Any 5 whole squares joined side to side."),
    ],
)

# ---------- Guide D (Y4 Aut B3 Step 3), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y4 · Autumn · Block 3 · Step 3 · Make shapes"
L["guide_url"] = ""
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>A shape with a given area is made by joining that many whole squares side to side: “There are ___ squares inside the shape. The area of the shape is ___ square units.”</p>
<div class="dnm"><b>Do not miss:</b> squares join on a full side (not only at corners). The same area makes many different shapes. A shape turned around is the same shape.</div>
<h4>Key model</h4><p>Square tiles and squared paper: build it, then shade it, then count to check.</p>
<h4>Avoid</h4><p>Length × width (not taught yet). Half squares (whole squares only today).</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: multiply facts (fluency), 2-digit × 1-digit (last week), divide (last month), column subtraction (last term).</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>4 + 4 + 4 = 12.</li><li>3 rows of 4 = 12.</li><li>2 × 6 = 12.</li></ul>
<div class="dnm"><b>Gate:</b> if counting squares is not secure, start with tiles: build, count, then draw.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>area</b> = the space a flat shape covers</li><li><b>unit square</b> = 1 square we count with</li><li><b>side</b> = a straight edge of a square</li></ul>
<h4>Teacher words</h4><ul><li>“Do the squares touch on a full side?”</li><li>“Did we add a square? So did the area change?”</li></ul>
<h4>Routine</h4><p>Say the area → shade 1 square → shade the next square side to side → count after each one → stop at the number.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Make a shape with an area of 5: shade, count, stop.</li><li>Two different shapes, each 6 square units.</li></ol>
<h4>Watch for</h4><ul><li><b>Squares joined at a corner:</b> “Run your finger along the side. Do they share it?”</li><li><b>One more or one less:</b> “Count after every square.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>A shades one square at a time. B counts out loud and says “stop” at the area. Swap.</p>
<h4>Watch for</h4><ul><li><b>Shading 11 more squares:</b> “Some squares are shaded already. Count them first.”</li></ul>
<h4>If stuck</h4><p>Build it with real square tiles first, then copy it onto the grid.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Square tiles and squared paper on every desk.</p>
<h4>Skip if overloaded</h4><p>Protect: draw and finish shapes with a given area. Leave Tommy and Whitney (★★★) until making shapes is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>3 shaded, shade 5 more to make 8: counts on from what is there.</li><li>Draw an area of 5: makes a shape of whole squares.</li></ul>
<h4>Show call</h4><p>Show Tiny's corner squares. “Is this 1 shape? How do you know?” (No: they must share a side.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: the 4 warm-up boxes and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“There are ___ squares inside the shape. The area of the shape is ___ square units.” “The shapes are different, but the area is the same.”</p><h4>Support</h4><p>Square tiles, squared paper, colored pencils.</p>""",
}
L["warm_guide"] = warm_guide("Multiplication chart for box 1; base ten blocks for box 2; counters for box 3; grid paper for box 4.")
L["learn_guide"] = _gd(intro="In this part we learn 3 words: area, unit square and side.",
                       point="The area is how many squares a shape covers. The same number of squares can make many shapes, so many shapes have the same area.",
                       ell="Point to a side of a tile: “side”. Join 2 tiles: “side to side”. Students copy with tiles.",
                       student="“The shapes are different. The area is the same: 6 square units.” Choral, partner, alone.",
                       tier2="6 real tiles: build a row, then 2 rows of 3. Count each time.",
                       watch="Thinking a long shape has more area. Response: “Count. Did we add any squares?”")
for p, g in zip(L["prereq"], [
    _gd(intro="In this problem we add equal groups.", point="3 groups of 4: 4, 8, 12. Equal rows of squares add the same way.",
        say="“Count on in fours.”", ell="Frame: “4 and 4 and 4 is 12.”", tier2="3 rows of 4 counters.",
        watch="Writing 8 (stopped early). Response: “How many fours? Touch each one.”", tools=[AR(3, 4)]),
    _gd(intro="In this problem we count squares in rows.", point="3 rows of 4 is 4 + 4 + 4 = 12.", say="“Count the first row. How many rows?”",
        ell="Frame: “3 rows of 4 is 12.”", tier2="Skip count 4, 8, 12 with a finger on each row.",
        watch="Writing 7 (3 + 4). Response: “3 rows, each with 4. Count them all.”", tools=[AR(3, 4)]),
    _gd(intro="In this problem we multiply.", point="2 groups of 6 = 12.", say="“2 rows of 6. How many?”", ell="Frame: “2 times 6 is 12.”",
        tier2="Build 2 rows of 6 tiles.", watch="Writing 8 (2 + 6). Response: “Times means groups of. Show 2 rows of 6.”",
        stuck="Gate: if × facts are slow, count tiles instead.", tools=[AR(2, 6)]),
]): p["guide"] = g
for p, g in zip(L["ido"], [
    _gd(intro="In this problem we make a shape with an area of 5.", point="5 whole squares joined side to side cover 5 square units.",
        steps="1. Shade 1 square. 2. Shade the next square side to side. 3. Count after each one. 4. Stop at 5.",
        say="“Each new square shares a full side with the shape.”", student="“There are 5 squares inside the shape. The area is 5 square units.”",
        ell="Say “side to side” and join 2 tiles.", tier2="Build with 5 tiles first.", watch="Squares that touch only at a corner. Response: “Do they share a whole side?”",
        tools=[GR(7, 4)]),
    _gd(intro="In this problem we see 2 shapes with the same area.", point="A and B both cover 6 squares, so both have an area of 6 square units. The shape changes; the area does not.",
        steps="1. Count A. 2. Count B. 3. Compare.", say="“The shapes look different. Is the area different?”",
        student="“The shapes are different, but the area is the same.”", ell="Teach “different” and “the same” with tiles.",
        tier2="Move 6 tiles from shape A into shape B.", watch="Saying B is bigger because it is wider. Response: “Count. 6 and 6.”", tools=[GR(9, 3)]),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="In this problem we draw a shape with an area of 7.", point="Any 7 whole squares joined side to side have an area of 7 square units.",
        say="“Shade 1. Count. Shade the next side to side.”", ell="Frame: “My shape has an area of 7 square units.”",
        tier2="Build with 7 tiles, then copy it.", watch="Stopping at 6 or 8. Response: “Count all your squares again.”", tools=[GR(9, 5)]),
    _gd(intro="In this problem we shade more squares to make 11.", point="6 squares are shaded. 6 + 5 = 11, so shade 5 more.",
        say="“How many are shaded now? How many more to make 11?”", ell="Frame: “6 and ___ more make 11.”",
        tier2="Count on from 6 as you shade: 7, 8, 9, 10, 11.", watch="Shading 11 more. Response: “Count the shaded squares first.”", tools=[GR(7, 5)]),
    _gd(intro="In this problem we check Tiny's shape.", point="Squares that touch only at a corner do not make 1 shape. Squares must share a full side.",
        say="“Put your finger on a side. Is it shared?”", student="“Tiny is not right. The squares only touch at the corners.”",
        ell="Teach “corner” and “side”: point to each on a tile.", tier2="Try to slide 2 tiles that touch at a corner: they come apart.",
        watch="Agreeing with Tiny. Response: “Can you trace the outline without lifting your pencil from a side?”", tools=[GR(4, 4)]),
    _gd(intro="In this problem we find all the shapes with an area of 10.", point="a covers 10 and c covers 10. b covers 8, d covers 9.",
        say="“Count each shape. Circle every 10.”", ell="Teach “all”: there can be more than 1.", tier2="Write the count under each shape.",
        watch="Circling only a. Response: “Check every shape. Is there another 10?”", tools=[GR(5, 3)]),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem we draw a shape with an area of 6.", point="★ Any 6 whole squares joined side to side: 6 square units.",
        steps="1. Shade 1 square. 2. Shade the next one side to side. 3. Count after each. 4. Stop at 6.", tell="“Squares join on a full side. Count to check.”",
        ell="Frame: “My shape has an area of 6 square units.”", tier2="Build with 6 tiles first.",
        watch="Corners only. Response: “Do the squares share a side?”", tools=[GR(9, 4)]),
    _gd(intro="In this problem we shade more squares to make 9.", point="★ 4 are shaded. 4 + 5 = 9, so shade 5 more.",
        steps="1. Count the shaded squares. 2. Count on as you shade. 3. Stop at 9.", tell="“Start counting from the squares already shaded.”",
        ell="Frame: “4 and 5 more make 9.”", tier2="Count on with a finger: 5, 6, 7, 8, 9.",
        watch="Shading 9 more. Response: “How many are there already?”", tools=[GR(6, 4)]),
    _gd(intro="In this problem we find the area of a shape.", point="★ 3 + 4 + 1 = 8 squares: 8 square units.",
        steps="1. Count row 1. 2. Count row 2. 3. Count row 3. 4. Add.", tell="“Count each square once.”",
        ell="Frame: “The area is 8 square units.”", tier2="Dot each square.", watch="Writing 7. Response: “Did every square get a dot?”", tools=[GR(4, 3)]),
    _gd(intro="In this problem we draw 2 rectangles with an area of 12.", point="★★ 2 rows of 6, 3 rows of 4 and 1 row of 12 all cover 12 squares.",
        steps="1. Pick a number of rows. 2. Fill each row with the same number. 3. Count to 12. 4. Draw a different one.",
        tell="“A rectangle has equal rows. Count to check 12.”", ell="Frame: “My rectangle has ___ rows of ___.”",
        tier2="Build with 12 tiles; move them into equal rows.", watch="Drawing a non-rectangle shape. Response: “Are all the rows the same length?”",
        tools=[AR(3, 4)]),
    _gd(intro="In this problem we finish a square.", point="★★ The shape fits in a 3 by 3 square. 5 squares + 4 corners = 9 square units.",
        steps="1. Find the 3 by 3 box around the shape. 2. Shade the empty corners. 3. Count all the squares.",
        tell="“A square has the same number of rows and columns.”", ell="Frame: “I shaded ___ more. The area is ___ square units.”",
        tier2="Tiles: fill the gaps to make a 3 by 3 square.", watch="Making a 4 by 4 square. Response: “What is the smallest square around the shape?”",
        tools=[GR(5, 5)]),
    _gd(intro="In this problem we find the shape that is NOT 8.", point="★★ a, b and d cover 8 squares; c covers 7.",
        steps="1. Count each shape. 2. Write the number under it. 3. Circle the one that is not 8.", tell="“Read NOT: find the odd one.”",
        ell="Teach “NOT”: point to the word and shake your head.", tier2="Write counts first.",
        watch="Circling an 8. Response: “Read the question again: NOT 8.”", tools=[GR(8, 3)]),
    _gd(intro="In this problem we check Tommy and explain.", point="★★★ Both shapes cover 6 squares. Tommy's shape is Dora's shape turned, so it is the same shape.",
        steps="1. Count both shapes. 2. Turn Dora's shape. 3. Compare. 4. Write why.", tell="“Turn the paper. Do the shapes match?”",
        ell="Frame: “Tommy is not right because ___.”", tier2="Cut out Dora's shape and turn it on Tommy's.",
        watch="Saying yes because it looks different. Response: “Turn it. Does it fit on top?”", reveals="Same area versus same shape."),
    _gd(intro="In this problem we check Whitney and explain.", point="★★★ 9 squares make a 3 by 3 square. 9 is odd, so Whitney is not right.",
        steps="1. Try 9 squares. 2. Make 3 rows of 3. 3. Write why.", tell="“Try 9 squares. Try 1 square.”",
        ell="Frame: “Whitney is not right because ___ squares make a square.”", tier2="9 tiles to build a square.",
        watch="Agreeing with Whitney. Response: “Build 3 rows of 3. How many tiles?”", reveals="Square numbers as areas."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="In this problem we shade more squares to make 8.", point="3 are shaded. 3 + 5 = 8, so shade 5 more.", reveals="Counts on to a given area.",
        ell="Read it aloud.", tier2="Allow tiles.", watch="Shading 8 more. Note it; reteach counting on.", tools=[GR(8, 4)]),
    _gd(intro="In this problem we draw a shape with an area of 5.", point="Any 5 whole squares joined side to side.", reveals="Makes a shape with a given area.",
        ell="Read it aloud.", tier2="Allow tiles first.", watch="Corner joins or 4 or 6 squares. Note it; reteach side to side.", tools=[GR(10, 3)]),
]): p["guide"] = g
L["wedo"] = [L["wedo"][i] for i in (1, 2, 3, 0)]          # the drawing problem is the one that may move to Extra Practice
L["youdo"] = [L["youdo"][i] for i in (0, 1, 2, 5, 3, 4, 6, 7)]
big_boxes(L)
finish(L)

# R7 (page cap: the last I Do is taught on the slides only)
L["ido"][-1]["sheet"] = False

# ---------- 27 Nov gap fix: warm-up box notes, a support card and tools on every problem (defs/_g3gap.py)
from defs._g3gap import done, S, W, wmul, wdiv, wsub, ARR, GRID, COL, PV  # noqa: E402


def make(n, cols, rows, start=0, extra=None):
    """support card: make (or finish) a shape with an area of n square units."""
    con = [f"Take {n - start} square tiles" + (f" to add to the {start} shaded squares." if start else "."), "Join each tile to another along a full side, not only at a corner.", f"Count all the squares: {n}."]
    vis = ["Shade squares on grid paper" + (f": {n - start} more next to the {start} already shaded." if start else "."), "Write 1, 2, 3 … in each square as you shade it."]
    return S(con, vis, f"“Area is how many squares. {n} squares is {n} square units.”", [GRID(cols, rows)], extra)


done(L, warm=[
    wmul(9, 3),
    W("In this box we multiply 34 × 2.", ["Partition 34 into 30 and 4.", "30 × 2 = 60. 4 × 2 = 8.", "60 + 8 = 68."],
      "Multiply the tens and the ones, then add.", "Frame: “34 × 2 is 2 groups of 34.”", "Build 2 groups of 34 with base 10 blocks.",
      "Writing 38 or 608. Response: “Multiply both parts. Then add 60 and 8.”", [COL("x", 34, 2)],
      S(["Build 34 twice with base 10 blocks.", "Push the tens together: 6 tens. Push the ones together: 8 ones. 68."], ["Draw 2 rows: 3 tens and 4 ones in each.", "Count: 60 + 8 = 68."],
        "“2 groups of 34. Tens, then ones.”", [COL("x", 34, 2), PV(68, ["T", "O"])])),
    wdiv(40, 5),
    wsub(406, 158),
], sup={
    "prereq": [
        S(["Make 3 towers of 4 cubes.", "Count in 4s: 4, 8, 12."], ["Draw 3 rows of 4 dots.", "Write 4 by each row. Add."], "“3 lots of 4 is 12.”", [ARR(3, 4, showTotal=True)]),
        S(["Make 3 rows of 4 counters.", "Count in 4s: 4, 8, 12."], ["Draw a 3 by 4 array.", "Count row by row."], "“3 rows of 4 is 12.”", [ARR(3, 4, showTotal=True)]),
        S(["Make 2 rows of 6 counters.", "Count in 6s: 6, 12."], ["Draw a 2 by 6 array.", "Count row by row."], "“2 rows of 6 is 12.”", [ARR(2, 6, showTotal=True)]),
    ],
    "ido": [
        make(5, 7, 4),
        S(["Build both shapes with 6 tiles each.", "Move the tiles of one shape to make the other. Still 6 tiles."], ["Number the squares in each shape: 6 and 6.", "Different shape, same area."], "“Moving squares changes the shape, not the area.”", [GRID(9, 3)]),
    ],
    "wedo": [
        make(11, 7, 5, start=6),
        S(["Put 4 tiles corner to corner.", "Try to pick them up as one piece: they fall apart."], ["Draw 4 squares that touch only at corners.", "Draw 4 squares that share full sides."], "“Squares must join along a full side.”", [GRID(4, 4)]),
        S(["Build each shape with tiles. Count the tiles in each.", "a 10, b 8, c 10, d 9."], ["Number the squares in each shape.", "Circle the shapes whose last number is 10."], "“Count every square once.”", [GRID(5, 3)]),
        make(7, 9, 5),
    ],
    "youdo": [
        make(6, 9, 4), make(9, 6, 4, start=4),
        S(["Cover the shape with tiles.", "Count the tiles: 8."], ["Number each square on the grid.", "The last number is the area: 8."], "“Area is how many squares cover the shape.”", [GRID(4, 3)]),
        S(["Build each shape with tiles. Count the tiles.", "a, b and d have 8. c has 7."], ["Number the squares in each shape.", "Circle the one that is not 8."], "“Count every square once.”", [GRID(8, 3)]),
        S(["Take 12 tiles. Make a rectangle: 3 rows of 4.", "Make another: 2 rows of 6, or 1 row of 12."], ["Draw 2 rectangles on grid paper.", "Count rows × squares in a row: 12."], "“Different rectangles, the same area.”", [ARR(3, 4, showTotal=True), ARR(2, 6, showTotal=True)]),
        S(["Put tiles on the shaded squares. Add tiles to make 3 rows of 3.", "You add 4 tiles. Count all: 9."], ["Draw a 3 by 3 square on the grid. Shade the missing squares.", "3 × 3 = 9."], "“A square has the same number of rows and columns.”", [GRID(5, 5), ARR(3, 3, showTotal=True)]),
        S(["Build Dora's shape with 6 tiles. Pick it up and turn it.", "It now looks like Tommy's shape: the same shape."], ["Trace Dora's shape on paper. Turn the paper.", "It fits on Tommy's shape."], "“Turning a shape does not make a new shape.”", [GRID(6, 4)]),
        S(["Take 9 tiles. Make 3 rows of 3.", "9 is odd. It makes a square."], ["Draw a 3 by 3 square. Count: 9.", "Try 1 and 25 too."], "“An odd number of squares can make a square.”", [ARR(3, 3, showTotal=True), GRID(5, 5)]),
    ],
    "exit": [make(8, 8, 4, start=3), make(5, 10, 3)],
})

# ---------- best tools (G3 best-tools wave, 27 Nov; handoff/team/BESTTOOLS.md) ----------
# Each problem's 2-3 best tools, best first, pre-loaded with its own numbers (rank 1 = the model that shows the
# problem's structure; planned tools show as coming soon, at least one built tool in every row), then the Visual /
# concrete support card's (concrete_tool, visual_tool). Called last, after any no_slash / post-processing.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "array", "rows": 9, "cols": 3, "showTotal": True}, {"k": "countingstick", "step": 3, "ask": [9]}, {"k": "multchart", "col": 3, "hit": [9, 3]}],
        [{"k": "equalgroups", "groups": 2, "each": 34, "total": "?", "answer": 68}, {"k": "column", "op": "x", "a": 34, "b": 2, "mode": "steps"}, {"k": "areamodel", "a": 34, "b": 2, "split": "place"}],
        [{"k": "barmodel", "mode": "group", "total": 40, "groups": 5, "each": 8}, {"k": "array", "rows": 8, "cols": 5, "showTotal": True}, {"k": "multchart", "col": 5, "hit": [8, 5]}],
        [{"k": "base10", "a": 406, "b": 158, "op": "-", "cols": ["H", "T", "O"]}, {"k": "column", "op": "-", "a": 406, "b": 158, "mode": "steps"}, {"k": "pvchart", "digits": 406}],
    ],
    "prereq": [
        [{"k": "grid", "cols": 4, "rows": 3}, {"k": "areatiles", "cols": 4, "rows": 3}, {"k": "geoboard", "size": 5, "shapes": [[[0, 0], [4, 0], [4, 3], [0, 3]]], "show": ["area", "perimeter"]}],
        [{"k": "grid", "cols": 4, "rows": 3}, {"k": "areatiles", "cols": 4, "rows": 3}, {"k": "geoboard", "size": 5, "shapes": [[[0, 0], [4, 0], [4, 3], [0, 3]]], "show": ["area", "perimeter"]}],
        [{"k": "grid", "cols": 6, "rows": 2}, {"k": "areatiles", "cols": 6, "rows": 2}, {"k": "geoboard", "size": 7, "shapes": [[[0, 0], [6, 0], [6, 2], [0, 2]]], "show": ["area", "perimeter"]}],
    ],
    "ido": [
        [{"k": "grid", "cols": 7, "rows": 4}, {"k": "areatiles", "cols": 7, "rows": 4}, {"k": "geoboard", "size": 8, "shapes": [[[0, 0], [7, 0], [7, 4], [0, 4]]], "show": ["area", "perimeter"]}],
        [{"k": "grid", "cols": 9, "rows": 3}, {"k": "areatiles", "cols": 9, "rows": 3}, {"k": "geoboard", "size": 10, "shapes": [[[0, 0], [9, 0], [9, 3], [0, 3]]], "show": ["area", "perimeter"]}],
    ],
    "wedo": [
        [{"k": "grid", "cols": 7, "rows": 5}, {"k": "areatiles", "cols": 7, "rows": 5}, {"k": "geoboard", "size": 8, "shapes": [[[0, 0], [7, 0], [7, 5], [0, 5]]], "show": ["area", "perimeter"]}],
        [{"k": "grid", "cols": 4, "rows": 4}, {"k": "areatiles", "cols": 4, "rows": 4}, {"k": "geoboard", "size": 5, "shapes": [[[0, 0], [4, 0], [4, 4], [0, 4]]], "show": ["area", "perimeter"]}],
        [{"k": "grid", "cols": 5, "rows": 3}, {"k": "areatiles", "cols": 5, "rows": 3}, {"k": "geoboard", "size": 6, "shapes": [[[0, 0], [5, 0], [5, 3], [0, 3]]], "show": ["area", "perimeter"]}],
        [{"k": "grid", "cols": 9, "rows": 5}, {"k": "areatiles", "cols": 9, "rows": 5}, {"k": "geoboard", "size": 10, "shapes": [[[0, 0], [9, 0], [9, 5], [0, 5]]], "show": ["area", "perimeter"]}],
    ],
    "youdo": [
        [{"k": "grid", "cols": 9, "rows": 4}, {"k": "areatiles", "cols": 9, "rows": 4}, {"k": "geoboard", "size": 10, "shapes": [[[0, 0], [9, 0], [9, 4], [0, 4]]], "show": ["area", "perimeter"]}],
        [{"k": "grid", "cols": 6, "rows": 4}, {"k": "areatiles", "cols": 6, "rows": 4}, {"k": "geoboard", "size": 7, "shapes": [[[0, 0], [6, 0], [6, 4], [0, 4]]], "show": ["area", "perimeter"]}],
        [{"k": "grid", "cols": 4, "rows": 3}, {"k": "areatiles", "cols": 4, "rows": 3}, {"k": "geoboard", "size": 5, "shapes": [[[0, 0], [4, 0], [4, 3], [0, 3]]], "show": ["area", "perimeter"]}],
        [{"k": "grid", "cols": 8, "rows": 3}, {"k": "areatiles", "cols": 8, "rows": 3}, {"k": "geoboard", "size": 9, "shapes": [[[0, 0], [8, 0], [8, 3], [0, 3]]], "show": ["area", "perimeter"]}],
        [{"k": "grid", "cols": 4, "rows": 3}, {"k": "areatiles", "cols": 4, "rows": 3}, {"k": "geoboard", "size": 5, "shapes": [[[0, 0], [4, 0], [4, 3], [0, 3]]], "show": ["area", "perimeter"]}],
        [{"k": "grid", "cols": 5, "rows": 5}, {"k": "areatiles", "cols": 5, "rows": 5}, {"k": "geoboard", "size": 6, "shapes": [[[0, 0], [5, 0], [5, 5], [0, 5]]], "show": ["area", "perimeter"]}],
        [{"k": "grid", "cols": 6, "rows": 4}, {"k": "areatiles", "cols": 6, "rows": 4}, {"k": "geoboard", "size": 7, "shapes": [[[0, 0], [6, 0], [6, 4], [0, 4]]], "show": ["area", "perimeter"]}],
        [{"k": "grid", "cols": 5, "rows": 5}, {"k": "areatiles", "cols": 3, "rows": 3}, {"k": "geoboard", "size": 4, "shapes": [[[0, 0], [3, 0], [3, 3], [0, 3]]], "show": ["area", "perimeter"]}],
    ],
    "exit": [
        [{"k": "grid", "cols": 8, "rows": 4}, {"k": "areatiles", "cols": 8, "rows": 4}, {"k": "geoboard", "size": 9, "shapes": [[[0, 0], [8, 0], [8, 4], [0, 4]]], "show": ["area", "perimeter"]}],
        [{"k": "grid", "cols": 10, "rows": 3}, {"k": "areatiles", "cols": 10, "rows": 3}, {"k": "geoboard", "size": 11, "shapes": [[[0, 0], [10, 0], [10, 3], [0, 3]]], "show": ["area", "perimeter"]}],
    ],
})
set_support_tools(L, {
    "warm": [
        ({"k": "array", "rows": 9, "cols": 3, "showTotal": True}, {"k": "array", "rows": 9, "cols": 3, "showTotal": True}),
        ({"k": "base10", "a": 68, "op": "show", "cols": ["T", "O"]}, {"k": "equalgroups", "groups": 2, "each": 34, "total": "?", "answer": 68}),
        ({"k": "equalgroups", "groups": 5, "each": 8, "total": 40}, {"k": "equalgroups", "groups": 5, "each": 8, "total": 40}),
        ({"k": "base10", "a": 406, "b": 158, "op": "-", "cols": ["H", "T", "O"]}, {"k": "pvchart", "digits": 406}),
    ],
    "prereq": [
        ({"k": "array", "rows": 3, "cols": 4, "showTotal": True}, {"k": "array", "rows": 3, "cols": 4, "showTotal": True}),
        ({"k": "array", "rows": 3, "cols": 4, "showTotal": True}, {"k": "array", "rows": 3, "cols": 4, "showTotal": True}),
        ({"k": "array", "rows": 2, "cols": 6, "showTotal": True}, {"k": "array", "rows": 2, "cols": 6, "showTotal": True}),
    ],
    "ido": [
        ({"k": "areatiles", "cols": 7, "rows": 4}, {"k": "grid", "cols": 7, "rows": 4}),
        ({"k": "areatiles", "cols": 9, "rows": 3}, {"k": "grid", "cols": 9, "rows": 3}),
    ],
    "wedo": [
        ({"k": "areatiles", "cols": 7, "rows": 5}, {"k": "grid", "cols": 7, "rows": 5}),
        ({"k": "areatiles", "cols": 4, "rows": 4}, {"k": "grid", "cols": 4, "rows": 4}),
        ({"k": "areatiles", "cols": 5, "rows": 3}, {"k": "grid", "cols": 5, "rows": 3}),
        ({"k": "areatiles", "cols": 9, "rows": 5}, {"k": "grid", "cols": 9, "rows": 5}),
    ],
    "youdo": [
        ({"k": "areatiles", "cols": 9, "rows": 4}, {"k": "grid", "cols": 9, "rows": 4}),
        ({"k": "areatiles", "cols": 6, "rows": 4}, {"k": "grid", "cols": 6, "rows": 4}),
        ({"k": "areatiles", "cols": 4, "rows": 3}, {"k": "grid", "cols": 4, "rows": 3}),
        ({"k": "areatiles", "cols": 8, "rows": 3}, {"k": "grid", "cols": 8, "rows": 3}),
        ({"k": "areatiles", "cols": 4, "rows": 3}, {"k": "grid", "cols": 4, "rows": 3}),
        ({"k": "areatiles", "cols": 5, "rows": 5}, {"k": "grid", "cols": 5, "rows": 5}),
        ({"k": "areatiles", "cols": 6, "rows": 4}, {"k": "grid", "cols": 6, "rows": 4}),
        ({"k": "areatiles", "cols": 3, "rows": 3}, {"k": "grid", "cols": 5, "rows": 5}),
    ],
    "exit": [
        ({"k": "areatiles", "cols": 8, "rows": 4}, {"k": "grid", "cols": 8, "rows": 4}),
        ({"k": "areatiles", "cols": 10, "rows": 3}, {"k": "grid", "cols": 10, "rows": 3}),
    ],
})
