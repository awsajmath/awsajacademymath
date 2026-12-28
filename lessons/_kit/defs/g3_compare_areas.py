"""G3 · Compare areas.
Sources: WRM Y4 Autumn Block 3 (Area) Step 4 teaching slides, worksheet, TA pre-teach and its Guide D teaching guide
(Curriculum Hub). Pictures are redrawn: pairs of shapes made of equal squares (a tall thin shape beside a short wide
one), 3 shapes to order, two school plans with a garden and a playing field. Area is found by counting squares
(no formula yet).
CCSS test type added (MD test Q6, 3.MD.C.6): the area of an irregular shaded shape on a grid by counting squares.
Built by year batch yb42 in the new design (warm4, intros, tools, test formats, work grids)."""
from defs._yb42 import _gd, fr, frs, big, calc, pick, lines, yes_no, tf_rows, warm_guide, big_boxes, finish, W
from defs._yb42_area import gmap, blank, shapes, count
import svg

GR = lambda c, r: {"k": "grid", "cols": c, "rows": r}
AR = lambda r, c: {"k": "array", "rows": r, "cols": c, "showTotal": True}

S_CC = ["..###....", ".#####...", "########.", ".#######.", "..#####..", "...##...."]
HS = ["nnngg", "ggggg", "ggggg", "ggggg", "ggggg"]
MR = ["ggggg", "ggggg", "gggnn", "gggnn", "gggnn"]
assert count(S_CC) == 30
assert sum(r.count("g") for r in HS) == 22 and sum(r.count("g") for r in MR) == 19
S_11 = ["####", "####", "### "]
assert count(S_11) == 11

L = dict(
    id="G3_Compare_areas", warm_h=40, check_h=46,
    tools=["grid", "array", "shapes2d"],
    grade="Grade 3",
    title="Compare areas",
    ican="I can compare areas by counting squares.",
    ccss="3.MD.C.6",
    wrm="WRM Year 4 · Autumn Block 3 · Step 4",
    student_intro="In this lesson we will count squares to compare and order areas.",
    warm4=[
        calc("8 × 4 =", "32", "Multiply", "fluency"),
        calc("40 × 2 =", "80", "Multiply", "last week"),
        calc("56 ÷ 7 =", "8", "Divide", "last month"),
        calc("325 + 487 =", "812", "Add", "last term"),
    ],
    prereq=[
        dict(q=f'Write &lt;, &gt; or =.{big("24 {B} 18")}', a=">", slide="24 ___ 18. Write <, > or =."),
        dict(q=f'Complete.{big("4 × 6 = {B}")}', a="24", slide="4 × 6 = ___"),
        dict(q=f'Order. Start with the smallest.<br>15, 9, 12{big("{B}, {B}, {B}")}', a="9, 12, 15",
             slide="Order 15, 9 and 12. Start with the smallest."),
    ],
    intro=dict(
        vocab=[("area", "the space a flat shape covers"), ("compare", "find which is greater or smaller"),
               ("greater than", "more than (>)")],
        svg=shapes(["#######"], ["###", "###", "###"], cell=36, gap=60),
        rule="Count the squares in each shape. More squares means a greater area. The same number of squares means equal areas. Do not judge by how long or tall a shape looks: A is longer, but B has the greater area (9 &gt; 7).",
        stem="Shape ___ has the greater area. ___ > ___.",
    ),
    ido=[
        dict(prompt="Find each area. Then write &lt;, &gt; or =.", svg=shapes(["###", "###", "#  "], ["###", "###"], cell=40, gap=44),
             work=frs("A = {B}", "B = {B}", "A {B} B"), a="7 and 6. A > B."),
        dict(prompt="Which shape has the greater area?",
             svg=shapes(["#  ", "#  ", "#  ", "#  ", "#  ", "###"], ["##", "##", "##", "##", "##"], cell=30, gap=44),
             work=frs("A = {B}", "B = {B}", "{B} is greater."), a="8 and 10. B has the greater area."),
    ],
    wedo=[
        dict(prompt="Find each area. Then write &lt;, &gt; or =.", svg=shapes(["###", "###", "###"], ["####", "####"], cell=36),
             work=frs("A = {B}", "B = {B}", "A {B} B"), a="9 and 8. A > B."),
        dict(prompt="Find each area. Then write &lt;, &gt; or =.", svg=shapes(["####", "####", "####"], ["######", "######"], cell=32),
             work=frs("A = {B}", "B = {B}", "A {B} B"), a="12 and 12. A = B."),
        dict(prompt="Order the shapes by area. Start with the smallest.",
             svg=shapes(["#####", "#####"], ["####", "####", "####"], ["####", "#  #", "#  #"], cell=30, gap=36),
             work=fr("{B}, {B}, {B}"), a="C (8), A (10), B (12)"),
        dict(prompt="Rashid says: “A is longer, so A has the greater area.” Is Rashid right? Explain.",
             svg=shapes(["#######"], ["###", "###", "###"], cell=30, gap=40), work=yes_no() + lines(1),
             a="No. A covers 7 squares. B covers 9 squares. B has the greater area."),
    ],
    youdo=[
        dict(stars=1, prompt="Circle the shape with the greater area.", svg=shapes(["###", "###"], ["####", "####"], cell=40),
             work=f'<p class="frame">{pick("A", "B")}</p>', a="B (8 squares; A has 6)"),
        dict(stars=1, prompt="Circle the shape with the smaller area.", svg=shapes(["####", "### "], ["###", "## "], cell=40),
             work=f'<p class="frame">{pick("A", "B")}</p>', a="B (5 squares; A has 7)"),
        dict(stars=1, prompt="Find each area. Then write &lt;, &gt; or =.", svg=shapes(["#####", "#####"], ["####", "####", "####"], cell=32),
             work=frs("A = {B}", "B = {B}", "A {B} B"), a="10 and 12. A < B."),
        dict(stars=2, wide=True, prompt="This is 1 square unit. Find the area of the shaded shape.", svg=gmap(S_CC, cell=40, key=True),
             work=fr("The area is {B} square units."), a="30 square units"),
        dict(stars=2, wide=True, prompt="Which shape has the greatest area? Circle.",
             svg=shapes(["######", "######"], ["###", "###", "###"], ["#####", "#####", "###  "], ["####", "####", "####"],
                        labels=["a", "b", "c", "d"], cell=28, gap=34),
             work=f'<p class="frame">{pick("a", "b", "c", "d")}</p>', a="c (13; a and d are 12, b is 9)"),
        dict(stars=2, wide=True, prompt="Look at shapes A and B. Circle True or False for each one.",
             svg=shapes(["######"], ["###", "## "], cell=40, gap=60),
             work=tf_rows("A has an area of 6 square units.", "A &gt; B", "B has an area of 6 square units."),
             a="True. True (6 > 5). False (B is 5)."),
        dict(stars=3, wide=True, multistep=True, work=True,
             prompt="Each school is 5 by 5 squares. Brown is the garden. Green is the playing field. 1. Find each playing field. 2. Find the difference.",
             svg=shapes(HS, MR, labels=["Main Street", "Main Road"], cell=28, gap=40, fs=22),
             a="Main Street 22 square units. Main Road 19 square units. 22 − 19 = 3 square units."),
        dict(stars=3, wide=True, prompt="Draw a shape with an area 2 squares greater than A.",
             svg=svg.stack(gmap(S_11, cell=30, lab="A", fs=24), blank(14, 4, 30), gap=10),
             work=frs("A = {B} square units", "My shape = {B} square units"), a="A is 11. Any shape of 13 squares joined side to side."),
    ],
    exit=[
        dict(prompt="Find each area. Then write &lt;, &gt; or =.", svg=shapes(["###", "###", "###"], ["####", "### "], cell=30),
             work=frs("A = {B}", "B = {B}", "A {B} B"), a="9 and 7. A > B."),
        dict(prompt="Circle the shape with the greater area.", svg=shapes(["########"], ["###", "###", "###"], cell=22),
             work=f'<p class="frame">{pick("A", "B")}</p>', a="B (9 squares; A has 8)"),
    ],
)

# ---------- Guide D (Y4 Aut B3 Step 4), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y4 · Autumn · Block 3 · Step 4 · Compare areas"
L["guide_url"] = ""
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>The shape that covers more squares has the greater area. Count, then compare: “___ has the greater area. ___ &gt; ___.”</p>
<div class="dnm"><b>Do not miss:</b> count, do not judge by looks: a tall or long shape can have a smaller area. Same number of squares = equal area. Equal rows: count in rows (4 rows of 6 = 24).</div>
<h4>Key model</h4><p>Two shapes of equal squares side by side; the count written under each.</p>
<h4>Avoid</h4><p>Length × width as a rule (not taught yet; rows of squares are fine). “Bigger” without saying area.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: multiply facts (fluency), multiply tens (last week), division facts (last month), column addition (last term).</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>24 &gt; 18.</li><li>4 × 6 = 24.</li><li>9, 12, 15.</li></ul>
<div class="dnm"><b>Gate:</b> if &lt; and &gt; are not secure, compare numbers on a number line before comparing shapes.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>area</b> = the space a flat shape covers</li><li><b>compare</b> = find which is greater or smaller</li><li><b>greater than</b> = more than (&gt;)</li></ul>
<h4>Teacher words</h4><ul><li>“Which shape looks bigger? Now count. Were we right?”</li><li>“More squares, greater area.”</li></ul>
<h4>Routine</h4><p>Count A → write the number under it → count B → write it → compare the numbers → say the sentence.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>7 squares and 6 squares: A &gt; B.</li><li>A tall thin shape (8) and a short wide shape (10): B is greater.</li></ol>
<h4>Watch for</h4><ul><li><b>Choosing the taller shape:</b> “Count first. Then decide.”</li><li><b>Wrong symbol:</b> “The open side faces the greater area.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>A counts shape A, B counts shape B. Both say the stem “___ has the greater area.” Swap.</p>
<h4>Watch for</h4><ul><li><b>Equal areas called different:</b> “12 and 12. What symbol?”</li></ul>
<h4>If stuck</h4><p>Build both shapes with tiles; line the tiles up in rows to compare.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Square tiles and squared paper on every desk.</p>
<h4>Skip if overloaded</h4><p>Protect: compare 2 areas and the shaded shape on the grid (★★). Leave the school plans (★★★) until counting is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>9 &gt; 7: counts and compares with a symbol.</li><li>B (9) beats a long shape (8): compares by counting, not by looks.</li></ul>
<h4>Show call</h4><p>Show Rashid's long shape. “True or false? How do you know?” (False: 7 &lt; 9.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: the 4 warm-up boxes and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“Shape ___ has the greater area. ___ &gt; ___.” “The areas are equal: ___ = ___.”</p><h4>Support</h4><p>Square tiles, squared paper, a pencil to dot each square.</p>""",
}
L["warm_guide"] = warm_guide("Multiplication chart for boxes 1 and 3; base ten blocks for box 2; grid paper for box 4.")
L["learn_guide"] = _gd(intro="In this part we learn 3 words: area, compare and greater than.",
                       point="Area is a count of squares, so the shape with more squares has the greater area, even if it looks smaller.",
                       ell="Gesture “greater”: hands apart wide. Read “&gt;” as “is greater than”.",
                       student="“B has the greater area. 9 is greater than 7.” Choral, partner, alone.",
                       tier2="Build A and B with tiles, then line both up in a row to see which is longer.",
                       watch="Picking the taller shape. Response: “Count. Which number is greater?”")
for p, g in zip(L["prereq"], [
    _gd(intro="In this problem we compare 2 numbers.", point="24 is more than 18: 24 &gt; 18.", say="“Which is greater?”",
        ell="Frame: “24 is greater than 18.”", tier2="Show both on a number line.", watch="Writing &lt;. Response: “The open side faces the greater number.”",
        tools=[{"k": "numberline", "from": 0, "to": 30, "step": 1, "labels": [0, 10, 18, 20, 24, 30], "marks": [18, 24]}]),
    _gd(intro="In this problem we multiply.", point="4 rows of 6 = 24. Rows of squares count the same way.", say="“4 rows of 6. Count in sixes.”",
        ell="Frame: “4 times 6 is 24.”", tier2="Build 4 rows of 6 tiles.", watch="Writing 10 (4 + 6). Response: “4 groups of 6, not 4 and 6.”", tools=[AR(4, 6)]),
    _gd(intro="In this problem we order 3 numbers.", point="9 &lt; 12 &lt; 15: smallest first.", say="“Which is the smallest? Then the next?”",
        ell="Teach “smallest” and “greatest”.", tier2="Mark the numbers on a number line.", watch="Writing them in the order given. Response: “Find the smallest first.”",
        stuck="Gate: compare 2 numbers at a time.", tools=[{"k": "numberline", "from": 0, "to": 20, "step": 1, "labels": "all", "marks": [9, 12, 15]}]),
]): p["guide"] = g
for p, g in zip(L["ido"], [
    _gd(intro="In this problem we compare 2 areas.", point="A covers 7 squares and B covers 6. 7 &gt; 6, so A has the greater area.",
        steps="1. Count A. 2. Count B. 3. Write the symbol.", say="“Count each square once. Which number is greater?”",
        student="“A has the greater area. 7 is greater than 6.”", ell="Point to each shape: “A has 7. B has 6.”", tier2="Tiles on each shape.",
        watch="Writing &lt;. Response: “The open side faces the greater area.”", tools=[GR(8, 3)]),
    _gd(intro="In this problem we compare a tall shape and a wide shape.", point="A is taller but covers 8 squares; B covers 10 (5 rows of 2). Count, do not judge by height.",
        steps="1. Guess. 2. Count A. 3. Count B in rows. 4. Check the guess.", say="“Which looks bigger? Now count.”",
        student="“B has the greater area. 10 is greater than 8.”", ell="Teach “tall” and “wide” with gestures.",
        tier2="Move A's tiles into rows of 2 beside B.", watch="Saying A because it is tall. Response: “How many squares does A cover?”", tools=[GR(7, 6)]),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="In this problem we compare 2 areas.", point="3 rows of 3 = 9 and 2 rows of 4 = 8. 9 &gt; 8.", say="“Count in rows.”",
        ell="Frame: “A is greater than B.”", tier2="Dot each square.", watch="Writing =. Response: “9 and 8. Are they the same?”", tools=[AR(3, 3)]),
    _gd(intro="In this problem we find equal areas.", point="3 rows of 4 = 12 and 2 rows of 6 = 12. Different shapes, equal areas: A = B.",
        say="“Same number of squares. What symbol?”", ell="Frame: “The areas are equal.”", tier2="Move B's tiles to make A.",
        watch="Writing &gt; because A is taller. Response: “Count both. 12 and 12.”", tools=[AR(3, 4)]),
    _gd(intro="In this problem we order 3 areas.", point="C 8, A 10, B 12. Write the counts, then order the numbers.",
        say="“Write the count under each shape first.”", ell="Frame: “___ is the smallest.”", tier2="Order the numbers on a number line.",
        watch="Ordering by width. Response: “Use the counts, not the looks.”", tools=[GR(15, 3)]),
    _gd(intro="In this problem we check Rashid and explain.", point="A is longer but covers 7 squares; B covers 9. B has the greater area.",
        say="“Is longer the same as more area?”", student="“Rashid is not right. 7 is less than 9.”", ell="Frame: “Rashid is not right because ___.”",
        tier2="Tiles for both shapes.", watch="Agreeing with Rashid. Response: “Count A. Count B. Which is more?”", tools=[GR(7, 7)]),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem we find the greater area.", point="★ A covers 6 squares, B covers 8. B is greater.",
        steps="1. Count A. 2. Count B. 3. Circle the greater.", tell="“Count every square once.”", ell="Frame: “B has the greater area.”",
        tier2="Write the count under each shape.", watch="Circling A. Response: “Which number is greater: 6 or 8?”", tools=[GR(8, 2)]),
    _gd(intro="In this problem we find the smaller area.", point="★ A covers 7 squares, B covers 5. B is smaller.",
        steps="1. Count A. 2. Count B. 3. Circle the smaller.", tell="“Read the word: smaller.”", ell="Teach “smaller” (less).",
        tier2="Write the counts first.", watch="Circling the greater one. Response: “Read again: smaller.”", tools=[GR(8, 2)]),
    _gd(intro="In this problem we compare with a symbol.", point="★ 2 rows of 5 = 10 and 3 rows of 4 = 12. 10 &lt; 12.",
        steps="1. Count A. 2. Count B. 3. Write &lt;, &gt; or =.", tell="“The open side faces the greater area.”", ell="Frame: “A is less than B.”",
        tier2="Count in rows: 5, 10. 4, 8, 12.", watch="Writing &gt;. Response: “Which is greater, 10 or 12?”", tools=[AR(3, 4)]),
    _gd(intro="In this problem we find the area of a shaded shape.", point="★★ Count row by row: 3 + 5 + 8 + 7 + 5 + 2 = 30 square units.",
        steps="1. Count the shaded squares in row 1. 2. Write the number at the side. 3. Do every row. 4. Add the row numbers.",
        tell="“Count only the shaded squares. Write each row's number at the side.”", ell="Frame: “The area of the shaded shape is ___ square units.”",
        tier2="Cover all rows but one; count, then slide down.", watch="Missing a row. Response: “Does every row have a number?”", tools=[GR(9, 6)]),
    _gd(intro="In this problem we find the greatest area.", point="★★ a 12, b 9, c 13, d 12. c is the greatest.",
        steps="1. Count each shape. 2. Write the count under it. 3. Circle the greatest.", tell="“Two shapes are 12. Look for one more.”",
        ell="Teach “greatest” (the most).", tier2="Count in rows.", watch="Circling a (the longest). Response: “Compare the counts.”", tools=[GR(6, 3)]),
    _gd(intro="In this problem we check if each sentence is true.", point="★★ A is 6 and B is 5. So A &gt; B is true; B is 6 is false.",
        steps="1. Count A and B. 2. Read a line. 3. Circle True or False.", tell="“Count first. Then read each line.”",
        ell="Teach True = right, False = not right.", tier2="Write the counts on the shapes.", watch="Calling line 3 true. Response: “Count B again.”", tools=[GR(6, 2)]),
    _gd(intro="In this problem we find 2 playing fields and the difference.", point="★★★ Each plan is 25 squares. Main Street: 25 − 3 = 22. Main Road: 25 − 6 = 19. 22 − 19 = 3.",
        steps="1. Count the green squares at Main Street. 2. Count the green squares at Main Road. 3. Subtract: greater − smaller.",
        tell="“Count only green. Then find the difference.”", ell="Teach “difference” = how many more.", tier2="Count the brown squares, then take them from 25.",
        watch="Comparing the gardens instead. Response: “Which color is the playing field?”", reveals="Multi-step area comparison.", tools=[GR(5, 5)]),
    _gd(intro="In this problem we draw a shape 2 squares greater.", point="★★★ A covers 11 squares. 11 + 2 = 13, so draw any 13 joined squares.",
        steps="1. Count A. 2. Add 2. 3. Draw that many squares side to side. 4. Count to check.", tell="“2 squares greater means 2 more squares.”",
        ell="Frame: “A is 11. My shape is 13.”", tier2="Build A with tiles, then add 2 tiles.", watch="Drawing 11 again. Response: “Did you add 2 more?”",
        reveals="Makes a shape for a given area.", tools=[GR(14, 4)]),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="In this problem we compare 2 areas.", point="A 9, B 7. 9 &gt; 7.", reveals="Counts and compares with a symbol.",
        ell="Read it aloud.", tier2="Allow dots.", watch="Writing &lt;. Note it; reteach the symbol.", tools=[GR(7, 3)]),
    _gd(intro="In this problem we find the greater area.", point="A is long but covers 8; B covers 9. B is greater.", reveals="Compares by counting, not by looks.",
        ell="Read it aloud.", tier2="Allow counts under the shapes.", watch="Circling A. Note it; reteach counting.", tools=[GR(11, 3)]),
]): p["guide"] = g

# Visual / concrete support card for every problem (27 Nov), appended to each problem's note.
S = lambda c, v, say, ideas, tools: dict(concrete=c, visual=v, say=say, ideas=ideas, tools=tools)
TL = lambda n: {"k": "counters", "n": n, "color": "red"}
_SUP = {
    "prereq": [
        S(["Make a tower of 24 cubes and a tower of 18 cubes.", "Stand them side by side.", "The taller tower is the greater number."],
          ["Find 18 and 24 on a number line.", "24 is further along, so it is greater."], "“24 is greater than 18. The open side faces 24.”",
          "Make the &gt; sign with 2 pencils, open side to the tower of 24.", [{"k": "compare", "a": 24, "b": 18}]),
        S(["Make 4 rows of 6 tiles.", "Count in 6s: 6, 12, 18, 24."], ["Draw 4 rows of 6 squares.", "Count each row in 6s."],
          "“4 rows of 6 squares is 4 × 6.”", "Count in 2s and say every third number to count in 6s.", [AR(4, 6)]),
        S(["Make towers of 15, 9 and 12 cubes.", "Put them in a line from shortest to tallest."], ["Mark 9, 12 and 15 on a number line.", "Read them left to right."],
          "“The smallest is first. On a number line it is furthest left.”", "Compare 2 numbers at a time.", [{"k": "numberline", "from": 0, "to": 20, "step": 1, "labels": "all", "marks": [9, 12, 15]}]),
    ],
    "ido": [
        S(["Cover A with square tiles: 7.", "Cover B with square tiles: 6.", "Line up the tiles in 2 rows. A is longer."], ["Dot each square as you count.", "Write 7 under A and 6 under B."],
          "“More squares means a greater area. 7 is greater than 6.”", "Count in rows of 3 first.", [GR(8, 3), TL(7)]),
        S(["Cover A with tiles: 8. Cover B with tiles: 10.", "Move A's tiles into rows of 2 next to B."], ["Draw both shapes on squared paper.", "Count B in rows of 2: 2, 4, 6, 8, 10."],
          "“A looks taller, but B covers more squares.”", "Guess first, then count and check.", [GR(7, 6), AR(5, 2)]),
    ],
    "wedo": [
        S(["Build A: 3 rows of 3 tiles: 9.", "Build B: 2 rows of 4 tiles: 8.", "Put 1 tile of A on each tile of B. 1 tile is left."],
          ["Write the count of each row at the side.", "Add the rows."], "“9 is greater than 8, so A has the greater area.”", "Count in 3s for A, in 4s for B.", [AR(3, 3), AR(2, 4)]),
        S(["Build A: 3 rows of 4 tiles.", "Use the same tiles to build B: 2 rows of 6.", "No tiles are left or missing."],
          ["Count in rows: 4, 8, 12 and 6, 12."], "“Different shapes, same number of squares: equal areas.”", "Move tiles from A to make B.", [AR(3, 4), AR(2, 6)]),
        S(["Build each shape with tiles.", "Count each one: A 10, B 12, C 8.", "Line the shapes up from fewest to most tiles."],
          ["Write the count inside each shape.", "Order the 3 numbers."], "“Order the counts, not how big the shapes look.”", "Find the smallest first, then the greatest.", [GR(15, 3), AR(2, 5), AR(3, 4)]),
        S(["Build A: 7 tiles in a line.", "Build B: 3 rows of 3 tiles.", "Count both: 7 and 9."],
          ["Write 7 under A and 9 under B.", "Circle the greater number."], "“Longer is not the same as more area. Count.”", "Lay B's tiles in a line next to A: B is longer now.", [GR(7, 7), AR(3, 3)]),
    ],
    "youdo": [
        S(["Cover A with tiles: 6. Cover B with tiles: 8."], ["Dot each square. Write the counts.", "Circle the shape with the greater number."],
          "“8 is greater than 6, so B has the greater area.”", "Count in rows: 3, 6 and 4, 8.", [AR(2, 3), AR(2, 4)]),
        S(["Cover A with tiles: 7. Cover B with tiles: 5."], ["Dot each square. Write the counts.", "Circle the smaller number."],
          "“Smaller area means fewer squares.”", "Point to the word smaller before you count.", [GR(8, 2), TL(7)]),
        S(["Build A: 2 rows of 5 tiles. Build B: 3 rows of 4 tiles.", "Count: 10 and 12."], ["Write the count of each row at the side.", "Write &lt; between 10 and 12."],
          "“10 is less than 12. The open side faces B.”", "Count in 5s and in 4s.", [AR(2, 5), AR(3, 4)]),
        S(["Put a tile on each shaded square, row by row.", "Count the tiles in each row.", "Add the rows."],
          ["Write each row's count at the side: 3, 5, 8, 7, 5, 2.", "Add: 30."], "“1 square is 1 square unit. Count each square once.”",
          "Cover the other rows with paper; count 1 row at a time.", [GR(9, 6)]),
        S(["Build each shape with tiles.", "Count each one: 12, 9, 13, 12."], ["Write the count under each shape.", "Circle the greatest number."],
          "“2 shapes have 12. The greatest has 1 more.”", "Compare 2 shapes at a time.", [GR(6, 3), AR(2, 6), AR(3, 3)]),
        S(["Build A: 6 tiles in a line. Build B: 5 tiles.", "Check each line with the tiles."], ["Write 6 on A and 5 on B.", "Read each line. Look at the numbers."],
          "“Count first. Then each line is true or false.”", "Do line 1 together.", [GR(6, 2), TL(6)]),
        S(["Make each school with 25 tiles: 5 rows of 5.", "Take away the garden tiles: 3 and 6.", "Count what is left: 22 and 19."],
          ["Count the green squares row by row.", "Draw a bar: 22 and 19. Find the difference."], "“Each plan is 25 squares. Green squares are the playing field.”",
          "Count the brown squares first, then subtract from 25.", [AR(5, 5), {"k": "barmodel", "mode": "compare", "bars": [{"label": "Main Street", "value": 22}, {"label": "Main Road", "value": 19}], "diff": "?", "answer": 3}]),
        S(["Build A with 11 tiles.", "Add 2 more tiles, touching side to side: 13.", "Copy your shape on the grid."], ["Draw 13 squares joined side to side.", "Count to check."],
          "“2 squares greater means 2 more squares.”", "Make a rectangle first, then add squares.", [GR(14, 4), TL(13)]),
    ],
    "exit": [
        S(["Cover A with tiles: 9. Cover B with tiles: 7."], ["Write the counts under the shapes."], "“9 is greater than 7.”",
          "Exit ticket: support only after the student tries alone.", [AR(3, 3)]),
        S(["Cover A with tiles: 8. Cover B with tiles: 9."], ["Write the counts under the shapes."], "“A is long, but B covers more squares.”",
          "Exit ticket: support only after the student tries alone.", [GR(11, 3), AR(3, 3)]),
    ],
}
for _sec, _ss in _SUP.items():
    assert len(_ss) == len(L[_sec]), _sec
    for _p, _s in zip(L[_sec], _ss):
        _p["guide"] += _gd(support=_s)

# Warm-up teacher wording, tools and support for each of the 4 boxes (27 Nov).
L["warm4_guides"] = [
    _gd(intro="In this box we multiply by 4.", steps=["Read 8 × 4.", "Double 8: 16.", "Double 16: 32."],
        point="× 4 is double, then double again.", ell="Frame: “8 × 4 = ___.”", tier2="Give a multiplication chart, 4s column.",
        watch="Writing 12 (8 + 4). Response: “8 groups of 4.”", tools=[{"k": "multchart", "col": 4, "hit": [8, 4]}, AR(8, 4)],
        support=S(["Make 8 groups of 4 counters.", "Count in 4s: 4, 8 ... 32."], ["Draw 8 rows of 4 dots.", "Count in 4s."],
                  "“8 × 4 is 8 groups of 4.”", "Use 8 × 2 = 16, then double.", [{"k": "equalgroups", "groups": 8, "each": 4}])),
    _gd(intro="In this box we multiply a multiple of 10.", steps=["40 is 4 tens.", "4 tens × 2 = 8 tens.", "8 tens is 80."],
        point="4 × 2 = 8, so 4 tens × 2 = 8 tens.", ell="Frame: “4 tens × 2 = ___ tens.”", tier2="Give 4 ten rods, twice.",
        watch="Writing 8 or 800. Response: “4 tens times 2 is 8 tens. How much is 8 tens?”", tools=[{"k": "bundles", "tens": 4, "ones": 0}, {"k": "barmodel", "mode": "equal", "groups": 2, "each": 40, "total": "?", "answer": 80}],
        support=S(["Make 40 with 4 ten rods.", "Make 40 again.", "Count the rods in 10s: 80."], ["Draw 2 groups of 4 tens.", "Count in 10s."],
                  "“4 × 2 = 8, so 40 × 2 = 8 tens: 80.”", "Do 4 × 2 first.", [{"k": "equalgroups", "groups": 2, "each": 40}])),
    _gd(intro="In this box we divide by 7.", steps=["Read 56 ÷ 7.", "Think: 7 × ? = 56.", "7 × 8 = 56: write 8."],
        point="Division is the inverse of multiplication.", ell="Frame: “56 ÷ 7 = ___.”", tier2="Give a multiplication chart, 7s column.",
        watch="Writing 9 or 7. Response: “Count in 7s to 56. How many 7s?”", tools=[{"k": "multchart", "col": 7, "hit": [8, 7]}, {"k": "barmodel", "mode": "group", "total": 56, "each": 7, "groups": "?", "answer": 8}],
        support=S(["Take 56 counters.", "Make groups of 7.", "Count the groups: 8."], ["Draw a number line from 0 to 56.", "Jump in 7s. Count the jumps."],
                  "“How many 7s make 56?”", "Start from 5 × 7 = 35, then count on 3 more 7s.", [{"k": "equalgroups", "groups": 8, "each": 7, "total": 56}])),
    _gd(intro="In this box we add 2 numbers.", steps=["Write 325 + 487 in columns.", "Ones: 5 + 7 = 12. Exchange 10 ones.", "Tens: 2 + 8 + 1 = 11. Exchange 10 tens.", "Hundreds: 3 + 4 + 1 = 8: 812."],
        point="When a place has 10 or more, we exchange for 1 of the next place.", ell="Frame: “325 + 487 = ___.”", tier2="Give base 10 blocks.",
        watch="Writing 7112 (no exchange). Response: “12 ones: exchange 10 ones for 1 ten.”", tools=[{"k": "column", "op": "+", "a": 325, "b": 487}, {"k": "pvchart", "digits": 325}],
        support=S(["Make 325 and 487 with base 10 blocks.", "Put the ones together: 12. Exchange 10 ones.", "Put the tens together: 11. Exchange 10 tens.", "Count: 812."],
                  ["Draw a number line from 325.", "Jump + 400, + 80, + 7."], "“10 ones make 1 ten. 10 tens make 1 hundred.”", "Add the ones and tens first. Then the hundreds.",
                  [{"k": "column", "op": "+", "a": 325, "b": 487}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g
big_boxes(L)
finish(L)

# ---------- best tools (G3 best-tools wave, 27 Nov; handoff/team/BESTTOOLS.md) ----------
# Each problem's 2-3 best tools, best first, pre-loaded with its own numbers (rank 1 = the model that shows the
# problem's structure; planned tools show as coming soon, at least one built tool in every row), then the Visual /
# concrete support card's (concrete_tool, visual_tool). Called last, after any no_slash / post-processing.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "array", "rows": 8, "cols": 4, "showTotal": True}, {"k": "countingstick", "step": 4, "ask": [8]}, {"k": "multchart", "col": 4, "hit": [8, 4]}],
        [{"k": "base10", "a": 40, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 4, "ones": 0}, {"k": "equalgroups", "groups": 2, "each": 40}],
        [{"k": "barmodel", "mode": "group", "total": 56, "each": 7, "groups": "?", "answer": 8}, {"k": "array", "rows": 8, "cols": 7, "showTotal": True}, {"k": "sharemat", "total": 56, "each": 7, "mode": "group", "answer": 8}],
        [{"k": "base10", "a": 325, "b": 487, "op": "+", "cols": ["H", "T", "O"]}, {"k": "column", "op": "+", "a": 325, "b": 487}, {"k": "pvchart", "digits": 325}],
    ],
    "prereq": [
        [{"k": "numberline", "from": 0, "to": 30, "step": 1, "labels": [0, 10, 18, 20, 24, 30], "marks": [18, 24]}, {"k": "compare", "a": 18, "b": 24, "towers": True}, {"k": "pvchart", "cols": ["T", "O"], "digits": 18}],
        [{"k": "grid", "cols": 6, "rows": 4}, {"k": "areatiles", "cols": 6, "rows": 4}, {"k": "geoboard", "size": 7, "shapes": [[[0, 0], [6, 0], [6, 4], [0, 4]]], "show": ["area", "perimeter"]}],
        [{"k": "numberline", "from": 0, "to": 20, "step": 1, "labels": "all", "marks": [9, 12, 15]}, {"k": "compare", "a": 9, "b": 12, "towers": True}],
    ],
    "ido": [
        [{"k": "grid", "cols": 8, "rows": 3}, {"k": "areatiles", "cols": 8, "rows": 3}, {"k": "geoboard", "size": 9, "shapes": [[[0, 0], [8, 0], [8, 3], [0, 3]]], "show": ["area", "perimeter"]}],
        [{"k": "grid", "cols": 7, "rows": 6}, {"k": "areatiles", "cols": 7, "rows": 6}, {"k": "geoboard", "size": 8, "shapes": [[[0, 0], [7, 0], [7, 6], [0, 6]]], "show": ["area", "perimeter"]}],
    ],
    "wedo": [
        [{"k": "grid", "cols": 3, "rows": 3}, {"k": "areatiles", "cols": 3, "rows": 3}, {"k": "geoboard", "size": 4, "shapes": [[[0, 0], [3, 0], [3, 3], [0, 3]]], "show": ["area", "perimeter"]}],
        [{"k": "grid", "cols": 4, "rows": 3}, {"k": "areatiles", "cols": 4, "rows": 3}, {"k": "geoboard", "size": 5, "shapes": [[[0, 0], [4, 0], [4, 3], [0, 3]]], "show": ["area", "perimeter"]}],
        [{"k": "grid", "cols": 15, "rows": 3}, {"k": "areatiles", "cols": 5, "rows": 2}, {"k": "geoboard", "size": 6, "shapes": [[[0, 0], [5, 0], [5, 2], [0, 2]]], "show": ["area", "perimeter"]}],
        [{"k": "grid", "cols": 7, "rows": 7}, {"k": "areatiles", "cols": 7, "rows": 7}, {"k": "geoboard", "size": 8, "shapes": [[[0, 0], [7, 0], [7, 7], [0, 7]]], "show": ["area", "perimeter"]}],
    ],
    "youdo": [
        [{"k": "grid", "cols": 8, "rows": 2}, {"k": "areatiles", "cols": 8, "rows": 2}, {"k": "geoboard", "size": 9, "shapes": [[[0, 0], [8, 0], [8, 2], [0, 2]]], "show": ["area", "perimeter"]}],
        [{"k": "grid", "cols": 8, "rows": 2}, {"k": "areatiles", "cols": 8, "rows": 2}, {"k": "geoboard", "size": 9, "shapes": [[[0, 0], [8, 0], [8, 2], [0, 2]]], "show": ["area", "perimeter"]}],
        [{"k": "grid", "cols": 4, "rows": 3}, {"k": "areatiles", "cols": 4, "rows": 3}, {"k": "geoboard", "size": 5, "shapes": [[[0, 0], [4, 0], [4, 3], [0, 3]]], "show": ["area", "perimeter"]}],
        [{"k": "grid", "cols": 9, "rows": 6}, {"k": "areatiles", "cols": 9, "rows": 6}, {"k": "geoboard", "size": 10, "shapes": [[[0, 0], [9, 0], [9, 6], [0, 6]]], "show": ["area", "perimeter"]}],
        [{"k": "grid", "cols": 6, "rows": 3}, {"k": "areatiles", "cols": 6, "rows": 3}, {"k": "geoboard", "size": 7, "shapes": [[[0, 0], [6, 0], [6, 3], [0, 3]]], "show": ["area", "perimeter"]}],
        [{"k": "grid", "cols": 6, "rows": 2}, {"k": "areatiles", "cols": 6, "rows": 2}, {"k": "geoboard", "size": 7, "shapes": [[[0, 0], [6, 0], [6, 2], [0, 2]]], "show": ["area", "perimeter"]}],
        [{"k": "grid", "cols": 5, "rows": 5}, {"k": "areatiles", "cols": 5, "rows": 5}, {"k": "geoboard", "size": 6, "shapes": [[[0, 0], [5, 0], [5, 5], [0, 5]]], "show": ["area", "perimeter"]}],
        [{"k": "grid", "cols": 14, "rows": 4}, {"k": "array", "rows": 4, "cols": 14, "showTotal": True}, {"k": "perimeter", "sides": [14, 4, 14, 4], "show": "perimeter", "units": "cm"}],
    ],
    "exit": [
        [{"k": "grid", "cols": 7, "rows": 3}, {"k": "areatiles", "cols": 7, "rows": 3}, {"k": "geoboard", "size": 8, "shapes": [[[0, 0], [7, 0], [7, 3], [0, 3]]], "show": ["area", "perimeter"]}],
        [{"k": "grid", "cols": 11, "rows": 3}, {"k": "areatiles", "cols": 11, "rows": 3}, {"k": "geoboard", "size": 4, "shapes": [[[0, 0], [3, 0], [3, 3], [0, 3]]], "show": ["area", "perimeter"]}],
    ],
})
set_support_tools(L, {
    "warm": [
        ({"k": "equalgroups", "groups": 8, "each": 4}, {"k": "array", "rows": 8, "cols": 4, "showTotal": True}),
        ({"k": "base10", "a": 40, "op": "show", "cols": ["T", "O"]}, {"k": "equalgroups", "groups": 2, "each": 40}),
        ({"k": "equalgroups", "groups": 8, "each": 7, "total": 56}, {"k": "barmodel", "mode": "group", "total": 56, "each": 7, "groups": "?", "answer": 8}),
        ({"k": "base10", "a": 325, "b": 487, "op": "+", "cols": ["H", "T", "O"]}, {"k": "column", "op": "+", "a": 325, "b": 487}),
    ],
    "prereq": [
        ({"k": "compare", "a": 24, "b": 18}, {"k": "numberline", "from": 0, "to": 30, "step": 1, "labels": [0, 10, 18, 20, 24, 30], "marks": [18, 24]}),
        ({"k": "areatiles", "cols": 6, "rows": 4}, {"k": "grid", "cols": 6, "rows": 4}),
        ({"k": "numberline", "from": 0, "to": 20, "step": 1, "labels": "all", "marks": [9, 12, 15]}, {"k": "numberline", "from": 0, "to": 20, "step": 1, "labels": "all", "marks": [9, 12, 15]}),
    ],
    "ido": [
        ({"k": "areatiles", "cols": 8, "rows": 3}, {"k": "grid", "cols": 8, "rows": 3}),
        ({"k": "areatiles", "cols": 7, "rows": 6}, {"k": "grid", "cols": 7, "rows": 6}),
    ],
    "wedo": [
        ({"k": "areatiles", "cols": 3, "rows": 3}, {"k": "grid", "cols": 3, "rows": 3}),
        ({"k": "areatiles", "cols": 4, "rows": 3}, {"k": "grid", "cols": 4, "rows": 3}),
        ({"k": "areatiles", "cols": 5, "rows": 2}, {"k": "grid", "cols": 15, "rows": 3}),
        ({"k": "areatiles", "cols": 7, "rows": 7}, {"k": "grid", "cols": 7, "rows": 7}),
    ],
    "youdo": [
        ({"k": "areatiles", "cols": 8, "rows": 2}, {"k": "grid", "cols": 8, "rows": 2}),
        ({"k": "areatiles", "cols": 8, "rows": 2}, {"k": "grid", "cols": 8, "rows": 2}),
        ({"k": "areatiles", "cols": 4, "rows": 3}, {"k": "grid", "cols": 4, "rows": 3}),
        ({"k": "areatiles", "cols": 9, "rows": 6}, {"k": "grid", "cols": 9, "rows": 6}),
        ({"k": "areatiles", "cols": 6, "rows": 3}, {"k": "grid", "cols": 6, "rows": 3}),
        ({"k": "areatiles", "cols": 6, "rows": 2}, {"k": "grid", "cols": 6, "rows": 2}),
        ({"k": "areatiles", "cols": 5, "rows": 5}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "Main Street", "value": 22}, {"label": "Main Road", "value": 19}], "diff": "?", "answer": 3}),
        ({"k": "grid", "cols": 14, "rows": 4}, {"k": "grid", "cols": 14, "rows": 4}),
    ],
    "exit": [
        ({"k": "areatiles", "cols": 7, "rows": 3}, {"k": "grid", "cols": 7, "rows": 3}),
        ({"k": "areatiles", "cols": 11, "rows": 3}, {"k": "grid", "cols": 11, "rows": 3}),
    ],
})

# Picture fixes G3 (pattern 7, also the assessment items made from these problems): print large on paper.
from defs._pic_size import enlarge as _enlarge2  # noqa: E402
_enlarge2(L, [('youdo', 0), ('youdo', 1)], 46, 150)
