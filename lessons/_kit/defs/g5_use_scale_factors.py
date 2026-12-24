"""G5 · Use scale factors.
Sources: WRM Y6 Spring Block 1 (Ratio) Step 6 teaching slides, worksheet, TA pre-teach and its Guide D teaching guide
(Curriculum Hub). Pictures are redrawn: shapes on squared paper with room to draw the enlargement, rectangles labeled
in cm, a ratio table (original × scale factor = new). Enlargement only (no reduction, no area scaling), as the guide says.
CCSS 5.NF.B.5 link: a scale factor of 1 1/2 still makes every side longer.
Built by year batch yb42 in the new design (warm4, intros, tools, calc cells, test formats, work grids)."""
from defs._yb42 import (_gd, fr, frs, big, calc, Wm, vis, lines, yes_no, mc, tf_rows, sf, warm_guide, big_boxes,
                        finish)
from defs._yb42_g5 import gshape, rect_cells, rtable, two_rects, lrect, SHAPE, SHAPE2
import svg
from defs._yb13 import sized

GRID = lambda c, r: {"k": "grid", "cols": c, "rows": r}
RT = lambda rule, ins: {"k": "ruletable", "rule": rule, "inputs": ins}

L_SHAPE = [(0, 0), (0, 1), (1, 1)]

L = dict(
    id="G5_Use_scale_factors", warm_h=30, check_h=46,
    tools=["grid", "ruletable", "multchart", "barmodel"],
    grade="Grade 5",
    title="Use scale factors",
    ican="I can enlarge a shape by a scale factor and find a scale factor.",
    ccss="5.NF.B.5, 6.RP.A.3",
    wrm="WRM Year 6 · Spring Block 1 · Step 6",
    student_intro="In this lesson we will make shapes bigger by multiplying every side by the same number.",
    warm4=[
        calc("7 × 6 =", "42", "Multiply", "fluency"),
        Wm(f'Write as a decimal.{big(sf(2, 5) + " = {B}")}', "0.4", "2 fifths = ___", "Decimals", "last week"),
        Wm(f'A rectangle is 6 cm by 4 cm.<br>Find its area.{big("{B} square cm")}', "24 square cm", "Area of a 6 cm by 4 cm rectangle", "Measure", "last month"),
        calc("324 × 6 =", "1,944", "Multiply", "last term"),
    ],
    prereq=[
        dict(q=f'What is 3 times<br>as big as 5?{big("{B}")}', a="15", slide="What is 3 times as big as 5?"),
        dict(q=big("24 ÷ 4 = {B}"), a="6", slide="24 ÷ 4 = ___"),
        dict(q=f'Count the sides.{vis(gshape(rect_cells(3, 2), 5, 4, cell=22, at=(1, 1)))}{big("{B} by {B} squares")}',
             a="3 by 2", slide="How many squares long is the rectangle? How many squares wide?"),
    ],
    intro=dict(
        vocab=[("enlarge", "make bigger, the same shape"), ("scale factor", "the number we multiply every side by"),
               ("original", "the shape we start with")],
        svg=gshape(rect_cells(3, 2), 12, 6, cell=30, at=(1, 2), extra=[(rect_cells(6, 4), SHAPE2, (5, 1))]),
        rule="To enlarge by scale factor 2, multiply every side by 2. 3 × 2 = 6 and 2 × 2 = 4. The shape stays the same. Only the size changes.",
        stem="Each side is ___ times as long, so the scale factor is ___.",
    ),
    ido=[
        dict(wide=True, prompt="Enlarge the rectangle by scale factor 3. Multiply every side by 3.",
             svg=gshape(rect_cells(2, 1), 13, 5, cell=30, at=(1, 2), extra=[(rect_cells(6, 3), SHAPE2, (5, 1))]),
             work=frs("2 × 3 = {B} squares", "1 × 3 = {B} squares"), a="6 squares. 3 squares."),
        dict(prompt="Shape P is enlarged to make shape Q. Find the scale factor.",
             svg=gshape([(0, 0)], 9, 6, cell=30, at=(1, 3), extra=[(rect_cells(4, 4), SHAPE2, (4, 1))],
                        labels=[(1.5, 2.4, "P"), (6, 0.5, "Q")]),
             work=fr("The scale factor is {B}"), a="4 (1 × 4 = 4)"),
        dict(prompt="A rectangle is 6 cm by 5 cm. Enlarge it by scale factor 4. Complete the table.",
             svg=rtable(["length", "width"], ["6 cm", "5 cm"], [None, None], sf=4), work="", a="24 cm. 20 cm."),
    ],
    wedo=[
        dict(wide=True, multistep=False, prompt="Enlarge the shape by scale factor 2. Draw it on the grid.",
             svg=sized(gshape(L_SHAPE, 9, 5, cell=30, at=(1, 0)), 4.5), work="", a="An L shape: each side × 2 (2, 4, 4, 2, 2, 2 squares)."),
        dict(wide=True, prompt="Rectangle A is enlarged to make rectangle B. Find the scale factor.",
             svg=two_rects(("3 cm", "2 cm", 60, 40, "A", SHAPE), ("9 cm", "6 cm", 180, 120, "B", SHAPE2)),
             work=fr("The scale factor is {B}"), a="3 (3 × 3 = 9, 2 × 3 = 6)"),
        dict(prompt="Wafa says: “Scale factor 3 means add 3 to every side.” Is Wafa right? Explain.", work=yes_no() + lines(1),
             a="No. Multiply every side by 3. A 4 cm side becomes 12 cm, not 7 cm."),
        dict(prompt="A side is 12 cm. Enlarge it by scale factor 1 1/2.", work=fr("12 × 1 1/2 = {B} cm"),
             a="18 cm (12 + half of 12)"),
    ],
    youdo=[
        dict(stars=1, wide=True, multistep=False, prompt="Enlarge the rectangle by scale factor 2. Draw it on the grid.",
             svg=sized(gshape(rect_cells(3, 1), 11, 4, cell=30, at=(1, 1)), 3.5), work="", a="A rectangle 6 by 2 squares."),
        dict(stars=1, prompt="A rectangle is 7 cm by 2 cm. Enlarge it by scale factor 3. Complete the table.",
             svg=rtable(["length", "width"], ["7 cm", "2 cm"], [None, None], sf=3), work="", a="21 cm. 6 cm."),
        dict(stars=1, wide=True, prompt="Complete each sentence.",
             work=frs("Each side is 3 times as long. The scale factor is {B}", "Each side is 2 times as long. The scale factor is {B}"),
             a="3. 2."),
        dict(stars=2, wide=True, prompt="Rectangle A is enlarged to make rectangle B. Find the scale factor.",
             svg=two_rects(("5 cm", "2 cm", 80, 32, "A", SHAPE), ("20 cm", "8 cm", 320, 128, "B", SHAPE2)),
             work=fr("The scale factor is {B}"), a="4 (5 × 4 = 20, 2 × 4 = 8)"),
        dict(stars=2, prompt="A side is 4 cm. It is enlarged by scale factor 3. How long is it now? Circle one.",
             work=mc(["7 cm", "12 cm", "43 cm", "1 cm"]), a="b) 12 cm"),
        dict(stars=2, prompt="Which are enlargements of a 2 cm by 1 cm rectangle? Circle all that apply.", wide=True,
             work=mc(["4 cm by 2 cm", "6 cm by 3 cm", "4 cm by 3 cm", "10 cm by 5 cm"]), a="a), b) and d)"),
        dict(stars=3, wide=True, work=True, multistep=True,
             prompt="A rectangle is enlarged by scale factor 5. The new rectangle is 30 cm by 15 cm. Find the sides of the original rectangle.",
             a="30 ÷ 5 = 6 cm. 15 ÷ 5 = 3 cm. The original is 6 cm by 3 cm."),
        dict(stars=3, wide=True, work=True, multistep=True,
             prompt="Rectangle A is 4 cm by 2 cm. It is enlarged by scale factor 3 to make B. 1. Find the perimeter of A and of B. 2. Explain what you notice.",
             a="A: 4 + 2 + 4 + 2 = 12 cm. B is 12 cm by 6 cm: 36 cm. The perimeter is 3 times as long too."),
    ],
    exit=[
        dict(wide=True, prompt="A rectangle is 5 cm by 3 cm. Enlarge it by scale factor 4. Find the new sides.",
             work=fr("{B} cm by {B} cm"), a="20 cm by 12 cm"),
        dict(wide=True, prompt="Shape J was enlarged by scale factor 3. One side of J is 9 cm. How long was the original side?",
             work=fr("{B} cm"), a="3 cm (9 ÷ 3)"),
    ],
)

L["guide_src"] = "Guide D · WRM Y6 · Spring · Block 1 · Step 6 · Use scale factors"
L["guide_url"] = ""
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>A shape is enlarged when every side is multiplied by the same number, the scale factor: “Each side is 3 times as long, so the scale factor is 3.”</p>
<div class="dnm"><b>Do not miss:</b> multiply EVERY side by the scale factor; never add it. Find the scale factor with new ÷ original. Find the original with ÷.</div>
<h4>Key model</h4><p>The shape on squared paper beside a ratio table: original × scale factor = new.</p>
<h4>Avoid</h4><p>Scaling only one side. Counting slanted lines. Area scaling and reductions (later).</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: multiplication facts (fluency), fractions as decimals (last week), area (last month), 3-digit × 1-digit (last term).</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>3 times as big as 5 is 15.</li><li>24 ÷ 4 = 6.</li><li>Counting the sides of a rectangle on squared paper: 3 by 2.</li></ul>
<div class="dnm"><b>Gate:</b> if “3 times as big = × 3” is not secure, build a tower of cubes and one 3 times as tall before enlarging.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>enlarge</b> = make bigger, the same shape</li><li><b>scale factor</b> = the number we multiply every side by</li><li><b>original</b> = the shape we start with</li></ul>
<h4>Teacher words</h4><ul><li>“Did you multiply EVERY side by the same number?”</li><li>“How many times as long is this side?”</li></ul>
<h4>Routine</h4><p>Count each side of the original → multiply each by the scale factor → draw or write the new sides → check every side → say the stem.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Rectangle 2 by 1, scale factor 3: 6 by 3.</li><li>P to Q: 1 square becomes 4 squares long: scale factor 4.</li><li>6 cm by 5 cm × 4 in a ratio table: 24 cm by 20 cm.</li></ol>
<h4>Watch for</h4><ul><li><b>Adding 3:</b> “3 times as long means × 3.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>A points to an original side and its new side. B says the stem “Each side is ___ times as long, so the scale factor is ___.” Swap.</p>
<h4>Watch for</h4><ul><li><b>Only one side doubled:</b> “Check every side. Did each one get × 2?”</li><li><b>Scale factor 1 1/2:</b> “12 × 1 is 12. Half of 12 is 6. 12 + 6 = 18.”</li></ul>
<h4>If stuck</h4><p>Give the scale factor and one side done in the table; ask for the next side.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Squared paper and a multiplication chart on every desk. The ★★★ problems have grid paper: write each step.</p>
<h4>Skip if overloaded</h4><p>Protect: enlarge by a whole number scale factor and find the scale factor. Leave the original-side and perimeter problems (★★★) until enlarging is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>5 cm by 3 cm × 4 = 20 cm by 12 cm: multiplies every side.</li><li>9 cm after scale factor 3: original 3 cm: uses the inverse.</li></ul>
<h4>Show call</h4><p>Show Wafa's “add 3”. “Draw a 4 cm side 3 times as long. Is it 7 cm?” (No: 12 cm.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: the 4 warm-up boxes and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“Each side is ___ times as long, so the scale factor is ___.” “___ × ___ = ___.” “It was enlarged by ___, so I divide by ___.”</p><h4>Support</h4><p>1 cm squared paper, a ruler, a multiplication chart, cubes.</p>""",
}
L["warm_guide"] = warm_guide("Multiplication chart for boxes 1 and 4; a hundred square for box 2; squared paper for box 3.")
L["learn_guide"] = _gd(intro="In this part we learn 3 words: enlarge, scale factor and original.",
                       point="An enlargement keeps the shape: every side is multiplied by the same number. 3 by 2 becomes 6 by 4 with scale factor 2.",
                       ell="Point to an original side, then the matching new side: “2 times as long.” Students echo. Frame: “Each side is ___ times as long.”",
                       student="“Each side is 2 times as long, so the scale factor is 2.” Choral, partner, alone.",
                       tier2="Build the rectangle with square tiles, then build it again with every side doubled.",
                       watch="Adding the scale factor. Response: “Scale factor 2 means 2 times as long: × 2, not + 2.”")
for p, g in zip(L["prereq"], [
    _gd(intro="In this problem we find 3 times as big.", point="3 times as big as 5 is 5 × 3 = 15.", say="“3 times as big: multiply by 3.”",
        ell="Frame: “3 times as big as 5 is ___.”", tier2="3 towers of 5 cubes.", watch="Writing 8 (5 + 3). Response: “3 times means 3 groups of 5.”",
        tools=[{"k": "barmodel", "mode": "equal", "groups": 3, "each": 5, "total": "?"}],
        stuck="Gate: if “times as big” is not secure, build cube towers first."),
    _gd(intro="In this problem we divide.", point="24 ÷ 4 = 6 because 6 × 4 = 24.", say="“4 times what is 24?”", ell="Frame: “24 ÷ 4 = 6.”",
        tier2="Multiplication chart, column 4.", watch="Writing 20. Response: “Check: 6 × 4 = 24.”", tools=[{"k": "multchart", "col": 4}]),
    _gd(intro="In this problem we count the sides of a rectangle.", point="Count the squares along each side: 3 long, 2 wide.",
        say="“Count the squares along the top. Now down the side.”", ell="Frame: “It is ___ squares long and ___ squares wide.”",
        tier2="Touch and count each square along the edge.", watch="Counting all 6 squares. Response: “Count along one side only.”", tools=[GRID(5, 4)]),
]): p["guide"] = g
for p, g in zip(L["ido"], [
    _gd(intro="In this problem we enlarge a rectangle by scale factor 3.", point="Every side × 3: 2 becomes 6, 1 becomes 3. The shape stays a rectangle with the same angles.",
        steps="1. Count each side: 2 and 1. 2. Multiply each by 3: 6 and 3. 3. Draw 6 by 3. 4. Check every side.",
        say="“Did every side get 3 times as long?”", student="“Each side is 3 times as long, so the scale factor is 3.”",
        ell="Teach “enlarge” with hands moving apart.", tier2="Square tiles: build 2 by 1, then 6 by 3.",
        watch="Drawing 6 by 1. Response: “Check every side.”", tools=[GRID(13, 5)]),
    _gd(intro="In this problem we find the scale factor.", point="P's side is 1 square. Q's side is 4 squares. 1 × 4 = 4, so the scale factor is 4 (new ÷ original).",
        steps="1. Count a side of P: 1. 2. Count the matching side of Q: 4. 3. 4 ÷ 1 = 4.",
        say="“How many times as long is Q's side?”", student="“Each side is 4 times as long, so the scale factor is 4.”",
        ell="Point to P, then Q. Frame: “Q is ___ times as long.”", tier2="Lay P along Q's side: how many fit?",
        watch="Writing 3 (4 − 1). Response: “How many P sides fit along Q? That is times.”", tools=[GRID(9, 6)]),
    _gd(intro="In this problem we multiply cm sides in a table.", point="Every length × 4: 6 × 4 = 24 cm, 5 × 4 = 20 cm. The table shows the same × for each side.",
        steps="1. Write the original sides. 2. × 4 each one. 3. Write the new sides.",
        say="“Same scale factor for every side.”", student="“6 × 4 = 24. 5 × 4 = 20.”", ell="Frame: “___ × ___ = ___.”",
        tier2="Multiplication chart, column 4.", watch="Writing 10 and 9 (+ 4). Response: “Scale factor means multiply.”",
        tools=[RT("× 4", [6, 5])]),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="In this problem we draw an enlargement.", point="Every side of the L × 2: 1-square sides become 2, 2-square sides become 4.",
        steps="1. Count each side. 2. Double each one. 3. Draw side by side, going around the shape. 4. Check every side.",
        say="“Go around the shape. Double each side.”", ell="Frame: “This side is ___, so the new side is ___.”",
        tier2="Build the L with tiles, then with 2 × 2 blocks for each tile.", watch="Doubling only the long sides. Response: “Check every side.”",
        tools=[GRID(9, 5)]),
    _gd(intro="In this problem we find a scale factor from cm sides.", point="3 × 3 = 9 and 2 × 3 = 6: both sides × 3, so the scale factor is 3.",
        say="“3 times what is 9? Check: 2 times that is 6?”", ell="Frame: “Each side is 3 times as long.”",
        tier2="Multiplication chart: find 9 in the 3 row.", watch="Writing 6 (9 − 3). Response: “Times or add? 3 + 6 is 9, but 2 + 6 is not 6.”",
        tools=[RT("× 3", [3, 2])]),
    _gd(intro="In this problem we check Wafa's idea.", point="Scale factor 3 means × 3. Adding 3 changes the shape: 2 by 1 becomes 5 by 4, not a match.",
        say="“Draw a 4 cm side 3 times as long. Is it 7 cm?”", student="“Wafa is not right because we multiply, not add.”",
        ell="Frame: “Wafa is not right because ___.”", tier2="Cube towers: 4 cubes, 3 times as tall.", watch="Agreeing with Wafa. Response: “3 times as long means × 3.”",
        tools=[{"k": "barmodel", "mode": "equal", "groups": 3, "each": 4, "total": "?"}]),
    _gd(intro="In this problem we use scale factor 1 1/2.", point="× 1 1/2 is 1 whole group plus half a group: 12 + 6 = 18 cm. Still bigger.",
        say="“12 × 1 is 12. Half of 12 is 6. Add them.”", ell="Frame: “12 and half of 12 is ___.”", tier2="A 12-part bar and half of it again.",
        watch="Writing 13 1/2 (adding). Response: “× 1 1/2 means 1 and a half lots of 12.”",
        tools=[{"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [12, 6]}]),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem we draw an enlargement.", point="★ 3 by 1 × 2 = 6 by 2.",
        steps="1. Count the sides: 3 and 1. 2. × 2 each: 6 and 2. 3. Draw 6 by 2 on the grid. 4. Check every side.",
        tell="“Every side must double, not only one.”", ell="Frame: “It is ___ by ___. The new one is ___ by ___.”",
        tier2="Tiles: build 3 by 1, then 6 by 2.", watch="Drawing 6 by 1. Response: “Check the short side too.”", tools=[GRID(11, 4)]),
    _gd(intro="In this problem we complete a ratio table.", point="★ 7 × 3 = 21 cm, 2 × 3 = 6 cm.",
        steps="1. Read the scale factor: × 3. 2. Multiply each original side. 3. Write each new side.",
        tell="“Use the same × for every side.”", ell="Frame: “___ × 3 = ___.”", tier2="Multiplication chart, column 3.",
        watch="Writing 10 and 5 (+ 3). Response: “Scale factor means multiply.”", tools=[RT("× 3", [7, 2])]),
    _gd(intro="In this problem we name the scale factor.", point="★ 3 times as long: scale factor 3. 2 times as long: scale factor 2.",
        steps="1. Read how many times as long. 2. That number is the scale factor.", tell="“Times as long tells the scale factor.”",
        ell="Choral read each sentence.", tier2="Show the sentence stem card.", watch="Writing 6 or 4. Response: “Read the number before ‘times’.”",
        tools=[GRID(10, 4)]),
    _gd(intro="In this problem we find the scale factor.", point="★★ 5 × 4 = 20 and 2 × 4 = 8: scale factor 4.",
        steps="1. Match the sides: 5 and 20. 2. 20 ÷ 5 = 4. 3. Check: 2 × 4 = 8.", tell="“Check the other side with the same number.”",
        ell="Frame: “Each side is ___ times as long.”", tier2="Multiplication chart: find 20 in the 5 row.",
        watch="Writing 15 (20 − 5). Response: “Times or add? Check the other side.”", tools=[RT("× 4", [5, 2])]),
    _gd(intro="In this problem we choose the new length.", point="★★ 4 × 3 = 12 cm.",
        steps="1. Multiply the side by 3. 2. Find it in the choices. 3. Circle it.", tell="“Scale factor means multiply.”",
        ell="Read each choice aloud.", tier2="4 cubes, 3 times.", watch="Circling 7 cm. Response: “That is 4 + 3. We multiply.”",
        tools=[{"k": "barmodel", "mode": "equal", "groups": 3, "each": 4, "total": "?"}]),
    _gd(intro="In this problem we find all the enlargements.", point="★★ An enlargement has both sides × the same number: × 2 (4 by 2), × 3 (6 by 3), × 5 (10 by 5). 4 by 3 is not.",
        steps="1. For each choice, find length ÷ 2. 2. Find width ÷ 1. 3. Same number? Circle it.", tell="“Both sides need the same scale factor.”",
        ell="Read each choice aloud.", tier2="Draw each choice on squared paper.", watch="Circling 4 by 3. Response: “Length × 2 but width × 3. Not the same.”",
        tools=[GRID(12, 6)]),
    _gd(intro="In this problem we find the original sides.", point="★★★ To go back, divide by the scale factor: 30 ÷ 5 = 6 cm, 15 ÷ 5 = 3 cm.",
        steps="1. The new sides are 30 cm and 15 cm. 2. Divide each by 5. 3. Write the original sides. 4. Check: × 5.",
        tell="“We go back, so we divide.”", ell="Frame: “It was enlarged by 5, so I divide by 5.”", tier2="Ratio table with the new row filled.",
        watch="Writing 150 cm (× 5). Response: “Is the original bigger or smaller?”", tools=[RT("× 5", [6, 3])],
        reveals="Uses the inverse. Skip if overloaded."),
    _gd(intro="In this problem we compare perimeters.", point="★★★ A: 12 cm. B is 12 cm by 6 cm: 36 cm. 36 = 12 × 3: the perimeter is × 3 too.",
        steps="1. Add A's sides. 2. × 3 each side to get B. 3. Add B's sides. 4. Compare the two perimeters.",
        tell="“Find B's sides first.”", ell="Frame: “The perimeter of B is ___ times the perimeter of A.”", tier2="Draw A and B on squared paper.",
        watch="Adding only 2 sides. Response: “Perimeter goes all the way around: 4 sides.”", tools=[GRID(14, 8)],
        reveals="Sees that perimeter scales by the same factor. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="In this problem we enlarge a rectangle.", point="5 × 4 = 20 cm, 3 × 4 = 12 cm.", reveals="Multiplies every side by the scale factor.",
        ell="Read it aloud.", tier2="Allow a multiplication chart.", watch="Writing 9 and 7 (+ 4). Note it; reteach × not +."),
    _gd(intro="In this problem we find the original side.", point="9 ÷ 3 = 3 cm.", reveals="Uses the inverse to find the original.",
        ell="Read it aloud.", tier2="Allow cubes.", watch="Writing 27 cm. Note it; reteach dividing to go back."),
]): p["guide"] = g
big_boxes(L)
finish(L)


# ---------- 26 Nov: Visual / concrete support card on every problem + warm-up guides (QA qw6 part 4)
def _S(c, v, s, t, i=None):
    return dict(concrete=c, visual=v, say=s, tools=t, **({"ideas": i} if i else {}))
def _EN(l, w, k, unit="squares"):
    return _S([f"Build a {l} by {w} rectangle with square tiles.", f"Build it again with every side {k} times as long: {l * k} by {w * k}.", "Lay the 2 shapes side by side: same shape, bigger."],
              [f"Draw {l} by {w} on squared paper.", f"Count each new side: {l} × {k} = {l * k}, {w} × {k} = {w * k}. Draw it."],
              f"“Every side × {k}: the same shape, {k} times as long.”", [GRID(l * k + 3, w * k + 2), RT(f"× {k}", [l, w])])
def _SF(a, b, a2, b2, unit="cm"):
    k = a2 // a
    return _S([f"Cut paper strips {a} and {a2} long (1 square = 1 {unit}). How many short strips fit along the long one? {k}.", f"Check the other side: {b} × {k} = {b2}."],
              [f"Bar model: {a2} split into parts of {a}: {k} parts.", f"Write {a} × ? = {a2}."], "“How many times as long? That is the scale factor.”",
              [{"k": "barmodel", "mode": "group", "total": a2, "each": a, "groups": k}, RT(f"× {k}", [a, b])])
_SUP = {
    "prereq": [
        _S(["Build a tower of 5 cubes. Build 3 towers of 5 and stack them: 15."], ["Bar model: 3 parts of 5."], "“3 times as big: 3 lots of 5.”", [{"k": "barmodel", "mode": "equal", "groups": 3, "each": 5, "total": 15}]),
        _S(["Share 24 counters into 4 groups: 6 each."], ["Multiplication chart: read down column 4 to 24."], "“4 times what is 24?”", [{"k": "equalgroups", "groups": 4, "each": 6, "total": 24}]),
        _S(["Trace the top of the rectangle with a finger, counting squares: 3.", "Trace down the side: 2."], ["Number the squares along each side."], "“Count along one side only.”", [GRID(5, 4)]),
    ],
    "ido": [
        _EN(2, 1, 3),
        _SF(1, 1, 4, 4, "square"),
        _S(["Cut strips 6 cm and 5 cm. Make each 4 times as long by laying 4 strips end to end.", "Measure: 24 cm and 20 cm."], ["Ratio table: original row × 4 = new row."],
           "“Same × for every side.”", [RT("× 4", [6, 5]), {"k": "barmodel", "mode": "equal", "groups": 4, "each": 6, "total": 24}]),
    ],
    "wedo": [
        _S(["Build the L with 3 tiles.", "Replace each tile with a 2 by 2 block of tiles: the new L.", "Count each side: 2, 4, 4, 2, 2, 2."], ["Go around the L on squared paper. Double each side as you draw."],
           "“Go around the shape. Double each side.”", [GRID(9, 5)]),
        _SF(3, 2, 9, 6),
        _S(["Make a 4-cube tower. Make it 3 times as tall: 12 cubes.", "Now add 3 cubes to a 4-cube tower: 7. Not 3 times as tall."], ["Bar model: 3 parts of 4 = 12. Compare with 4 + 3 = 7."],
           "“Times as long means multiply.”", [{"k": "barmodel", "mode": "equal", "groups": 3, "each": 4, "total": 12}]),
        _S(["Cut a 12 cm strip. Lay 1 whole strip, then fold another in half and add it: 18 cm."], ["Bar model: 12 and half of 12 (6). 12 + 6 = 18."], "“1 and a half lots of 12.”",
           [{"k": "barmodel", "mode": "partwhole", "whole": 18, "parts": [12, 6]}]),
    ],
    "youdo": [
        _EN(3, 1, 2),
        _S(["Cut strips 7 cm and 2 cm. Make each 3 times as long (3 strips end to end).", "Measure: 21 cm and 6 cm."], ["Ratio table: 7 × 3, 2 × 3."], "“Same × for every side.”", [RT("× 3", [7, 2])]),
        _S(["Show a strip and a strip 3 times as long. Say: “3 times as long: scale factor 3.”"], ["Draw 1 bar and a bar of 3 copies."], "“The times number is the scale factor.”",
           [{"k": "barmodel", "mode": "equal", "groups": 3, "each": 1, "total": 3}]),
        _SF(5, 2, 20, 8),
        _S(["Make a 4-cube tower 3 times as tall: 12 cubes."], ["Bar model: 3 parts of 4."], "“× 3, not + 3.”", [{"k": "barmodel", "mode": "equal", "groups": 3, "each": 4, "total": 12}]),
        _S(["Build 2 by 1 with tiles. Build each choice. Can you make it by copying 2 by 1 the same number of times both ways?"], ["For each choice: length ÷ 2 and width ÷ 1. Same number?"],
           "“Both sides need the same scale factor.”", [GRID(12, 6), RT("× 2", [2, 1])]),
        _S(["Cut a 30 cm strip into 5 equal parts: 6 cm. Cut a 15 cm strip into 5: 3 cm."], ["Ratio table: new row ÷ 5 = original row."], "“Go back: divide.”",
           [{"k": "barmodel", "mode": "share", "total": 30, "groups": 5, "each": 6}, RT("× 5", [6, 3])]),
        _S(["Lay string around a 4 by 2 tile rectangle: 12. Around 12 by 6: 36.", "36 is 3 times 12."], ["Draw A and B. Add the 4 sides of each."], "“Every side × 3, so the perimeter × 3.”",
           [GRID(14, 8), RT("× 3", [4, 2, 12])]),
    ],
    "exit": [
        _S(["Cut strips 5 cm and 3 cm. Lay 4 of each end to end: 20 cm and 12 cm."], ["Ratio table: 5 × 4, 3 × 4."], "“Every side × 4.”", [RT("× 4", [5, 3])]),
        _S(["Cut a 9 cm strip into 3 equal parts: 3 cm."], ["Bar of 9 in 3 parts."], "“Go back: divide by 3.”", [{"k": "barmodel", "mode": "share", "total": 9, "groups": 3, "each": 3}]),
    ],
}
for _k, _rows in _SUP.items():
    assert len(_rows) == len(L[_k]), (_k, len(_rows), len(L[_k]))
    for _p, _s in zip(L[_k], _rows):
        _p["guide"] = _p["guide"] + _gd(support=_s)
L["warm4_guides"] = [
    _gd(intro="In this box we multiply 7 by 6.", steps=["Think 7 × 5 = 35.", "Add one more 7: 42."], point="6 sevens is 5 sevens and 1 more seven.",
        ell="Frame: “7 times 6 is ___.”", tier2="Multiplication chart, column 6.", watch="Writing 36 or 48. Response: “5 sevens and 1 more seven.”", tools=[{"k": "multchart", "col": 6, "hit": [7, 6]}],
        support=_S(["Make 7 rows of 6 counters.", "Count 5 columns of 7 (35), then 1 more column (7): 42."], ["Draw a 7 by 6 array split after 5 columns."], "“5 sevens and 1 seven.”",
                   [{"k": "array", "rows": 7, "cols": 6, "split": 5}])),
    _gd(intro="In this box we write 2 fifths as a decimal.", steps=["1 fifth = 2 tenths.", "2 fifths = 4 tenths.", "0.4."], point="A fifth is 2 tenths, so 2 fifths is 4 tenths: 0.4.",
        ell="Frame: “2 fifths is ___.”", tier2="Fraction strips: fifths under tenths.", watch="Writing 0.25 or 2.5. Response: “How many tenths make 2 fifths?”",
        tools=[{"k": "fractionlines", "dens": [5, 10], "marks": ["2/5"]}],
        support=_S(["Lay 2 fifth strips under tenth strips.", "They match 4 tenths: 0.4."], ["Draw a bar in 5 parts and one in 10 parts. Shade 2 fifths and 4 tenths."], "“2 fifths = 4 tenths.”",
                   [{"k": "fractionlines", "dens": [5, 10], "marks": ["2/5", "4/10"]}, {"k": "decimalgrid", "grid": 10, "shaded": 4}])),
    _gd(intro="In this box we find the area of a 6 cm by 4 cm rectangle.", steps=["4 rows of 6 squares.", "6 × 4 = 24.", "24 square cm."], point="Area counts the squares inside: 4 rows of 6.",
        ell="Frame: “The area is ___ square cm.”", tier2="Square tiles.", watch="Writing 20 (the perimeter). Response: “Inside or around?”", tools=[{"k": "array", "rows": 4, "cols": 6, "showTotal": True}],
        support=_S(["Lay square tiles in 4 rows of 6.", "Count: 24."], ["Draw 6 by 4 on squared paper. 6 × 4 = 24."], "“Area is inside: count the squares.”", [{"k": "array", "rows": 4, "cols": 6}])),
    _gd(intro="In this box we multiply 324 by 6.", steps=["4 × 6 = 24: write 4, exchange 2 tens.", "2 tens × 6 = 12, + 2 = 14: write 4, exchange 1.", "3 hundreds × 6 = 18, + 1 = 19: 1,944."],
        point="We multiply each place by 6 and exchange 10 of a place for 1 of the next.", ell="Frame: “324 times 6 is ___.”", tier2="Place value counters: 6 rows of 324.",
        watch="Writing 1,824 (lost exchanged digits). Response: “Add the exchanged tens.”", tools=[{"k": "column", "op": "x", "a": 324, "b": 6}],
        support=_S(["Make 324 with place value counters 6 times.", "Put each place together and exchange: 1,944."], ["Area model: 300, 20, 4 across, 6 down.", "1,800 + 120 + 24 = 1,944."],
                   "“Multiply each place, then add.”", [{"k": "pvchart", "digits": 324, "cols": ["Th", "H", "T", "O"]}, {"k": "column", "op": "x", "a": 324, "b": 6}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]):
    _w["guide"] = _g

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 5 CCSS: Enlarging shapes by a scale factor is Grade 7 (7.G.A.1); Grade 5 scaling (5.NF.B.5) is about the size of a product, not enlarging shapes."
