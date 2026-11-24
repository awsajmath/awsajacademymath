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
        calc("45 × 2 =", "90", "Multiply", "last week"),
        calc("56 ÷ 7 =", "8", "Divide", "last month"),
        calc("325 + 487 =", "812", "Add", "last term"),
    ],
    prereq=[
        dict(q=f'Write &lt;, &gt; or =.{big("24 {B} 18")}', a="&gt;", slide="24 ___ 18. Write <, > or =."),
        dict(q=f'Complete.{big("4 × 6 = {B}")}', a="24", slide="4 × 6 = ___"),
        dict(q=f'Order. Start with the smallest.<br>15, 9, 12{big("{B}, {B}, {B}")}', a="9, 12, 15",
             slide="Order 15, 9 and 12. Start with the smallest."),
    ],
    intro=dict(
        vocab=[("area", "the space a flat shape covers"), ("compare", "find which is greater or smaller"),
               ("greater than", "more than (&gt;)")],
        svg=shapes(["#######"], ["###", "###", "###"], cell=36, gap=60),
        rule="Count the squares in each shape. More squares means a greater area. The same number of squares means equal areas. Do not judge by how long or tall a shape looks: A is longer, but B has the greater area (9 &gt; 7).",
        stem="Shape ___ has the greater area. ___ &gt; ___.",
    ),
    ido=[
        dict(prompt="Find each area. Then write &lt;, &gt; or =.", svg=shapes(["###", "###", "#  "], ["###", "###"], cell=40, gap=44),
             work=frs("A = {B}", "B = {B}", "A {B} B"), a="7 and 6. A &gt; B."),
        dict(prompt="Which shape has the greater area?",
             svg=shapes(["#  ", "#  ", "#  ", "#  ", "#  ", "###"], ["##", "##", "##", "##", "##"], cell=30, gap=44),
             work=frs("A = {B}", "B = {B}", "{B} is greater."), a="8 and 10. B has the greater area."),
    ],
    wedo=[
        dict(prompt="Find each area. Then write &lt;, &gt; or =.", svg=shapes(["###", "###", "###"], ["####", "####"], cell=36),
             work=frs("A = {B}", "B = {B}", "A {B} B"), a="9 and 8. A &gt; B."),
        dict(prompt="Find each area. Then write &lt;, &gt; or =.", svg=shapes(["####", "####", "####"], ["######", "######"], cell=32),
             work=frs("A = {B}", "B = {B}", "A {B} B"), a="12 and 12. A = B."),
        dict(prompt="Order the shapes by area. Start with the smallest.",
             svg=shapes(["#####", "#####"], ["####", "####", "####"], ["####", "#  #", "#  #"], cell=30, gap=36),
             work=fr("{B}, {B}, {B}"), a="C (8), A (10), B (12)"),
        dict(prompt="Tiny says: “A is longer, so A has the greater area.” Is Tiny right? Explain.",
             svg=shapes(["#######"], ["###", "###", "###"], cell=30, gap=40), work=yes_no() + lines(1),
             a="No. A covers 7 squares. B covers 9 squares. B has the greater area."),
    ],
    youdo=[
        dict(stars=1, prompt="Circle the shape with the greater area.", svg=shapes(["###", "###"], ["####", "####"], cell=40),
             work=f'<p class="frame">{pick("A", "B")}</p>', a="B (8 squares; A has 6)"),
        dict(stars=1, prompt="Circle the shape with the smaller area.", svg=shapes(["####", "### "], ["###", "## "], cell=40),
             work=f'<p class="frame">{pick("A", "B")}</p>', a="B (5 squares; A has 7)"),
        dict(stars=1, prompt="Find each area. Then write &lt;, &gt; or =.", svg=shapes(["#####", "#####"], ["####", "####", "####"], cell=32),
             work=frs("A = {B}", "B = {B}", "A {B} B"), a="10 and 12. A &lt; B."),
        dict(stars=2, wide=True, prompt="This is 1 square unit. Find the area of the shaded shape.", svg=gmap(S_CC, cell=40, key=True),
             work=fr("The area is {B} square units."), a="30 square units"),
        dict(stars=2, wide=True, prompt="Which shape has the greatest area? Circle.",
             svg=shapes(["######", "######"], ["###", "###", "###"], ["#####", "#####", "###  "], ["####", "####", "####"],
                        labels=["a", "b", "c", "d"], cell=28, gap=34),
             work=f'<p class="frame">{pick("a", "b", "c", "d")}</p>', a="c (13; a and d are 12, b is 9)"),
        dict(stars=2, wide=True, prompt="Look at shapes A and B. Circle True or False for each one.",
             svg=shapes(["######"], ["###", "## "], cell=40, gap=60),
             work=tf_rows("A has an area of 6 square units.", "A &gt; B", "B has an area of 6 square units."),
             a="True. True (6 &gt; 5). False (B is 5)."),
        dict(stars=3, wide=True, multistep=True, work=True,
             prompt="Each school is 5 by 5 squares. Brown is the garden. Green is the playing field. 1. Find each playing field. 2. Find the difference.",
             svg=shapes(HS, MR, labels=["High Street", "Main Road"], cell=28, gap=40, fs=22),
             a="High Street 22 square units. Main Road 19 square units. 22 − 19 = 3 square units."),
        dict(stars=3, wide=True, prompt="Draw a shape with an area 2 squares greater than A.",
             svg=svg.stack(gmap(S_11, cell=30, lab="A", fs=24), blank(14, 4, 30), gap=10),
             work=frs("A = {B} square units", "My shape = {B} square units"), a="A is 11. Any shape of 13 squares joined side to side."),
    ],
    exit=[
        dict(wide=True, prompt="Find each area. Then write &lt;, &gt; or =.", svg=shapes(["###", "###", "###"], ["####", "### "], cell=30),
             work=frs("A = {B}   B = {B}", "A {B} B"), a="9 and 7. A &gt; B."),
        dict(wide=True, prompt="Circle the shape with the greater area.", svg=shapes(["########"], ["###", "###", "###"], cell=28),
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
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: multiply facts (fluency), 2-digit × 1-digit (last week), division facts (last month), column addition (last term).</p>""",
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
<h4>Show call</h4><p>Show Tiny's long shape. “True or false? How do you know?” (False: 7 &lt; 9.)</p>""",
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
        tools=[{"k": "numberline", "from": 0, "to": 30}]),
    _gd(intro="In this problem we multiply.", point="4 rows of 6 = 24. Rows of squares count the same way.", say="“4 rows of 6. Count in sixes.”",
        ell="Frame: “4 times 6 is 24.”", tier2="Build 4 rows of 6 tiles.", watch="Writing 10 (4 + 6). Response: “4 groups of 6, not 4 and 6.”", tools=[AR(4, 6)]),
    _gd(intro="In this problem we order 3 numbers.", point="9 &lt; 12 &lt; 15: smallest first.", say="“Which is the smallest? Then the next?”",
        ell="Teach “smallest” and “greatest”.", tier2="Mark the numbers on a number line.", watch="Writing them in the order given. Response: “Find the smallest first.”",
        stuck="Gate: compare 2 numbers at a time.", tools=[{"k": "numberline", "from": 0, "to": 20}]),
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
    _gd(intro="In this problem we check Tiny and explain.", point="A is longer but covers 7 squares; B covers 9. B has the greater area.",
        say="“Is longer the same as more area?”", student="“Tiny is not right. 7 is less than 9.”", ell="Frame: “Tiny is not right because ___.”",
        tier2="Tiles for both shapes.", watch="Agreeing with Tiny. Response: “Count A. Count B. Which is more?”", tools=[GR(7, 7)]),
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
    _gd(intro="In this problem we find 2 playing fields and the difference.", point="★★★ Each plan is 25 squares. High Street: 25 − 3 = 22. Main Road: 25 − 6 = 19. 22 − 19 = 3.",
        steps="1. Count the green squares at High Street. 2. Count the green squares at Main Road. 3. Subtract: greater − smaller.",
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
big_boxes(L)
finish(L)
