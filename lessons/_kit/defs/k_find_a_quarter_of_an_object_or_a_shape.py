"""Kindergarten · Find a quarter of an object or a shape.
Sources: WRM Y1 Summer Block 2 (Fractions) Step 6 teaching slides, worksheet (color a quarter of each shape; split a
pizza, a dice and a book into quarters; show a quarter in 4 ways; draw the whole from a quarter), TA pre-teach, answers
and its Guide D teaching guide (Curriculum Hub). Support-block lesson: a quarter is 1 of 4 equal parts; split the whole
into 4 equal parts and color 1. No ¼ symbol and no quarter of a quantity yet. Pictures are our own: big plain shapes
and foods to split, shapes in 4 equal (and unequal) parts. Year build yb33."""
import svg
from lessons import _gd
from defs._yb01 import w4, wcount, wtrack, vis, big, fr, choices, TF
from defs._yb18 import rect_parts, square_grid, square_x, circle_parts, tri4, blank, labeled
from defs._yb33 import food, gurl, W
from defs.k_number_bonds_to_10 import wlines

YN = choices(["Yes", "No"])
EQ = choices(["equal", "not equal"])
SHP = lambda name: {"k": "shapes2d", "shape": name, "show": ["symmetry"]}


def two(a, b, gap=50):
    return svg.side_by_side(a, b, gap=gap)


W4, WARM = w4([
    dict(q='<p class="big">4 + 4 =</p>', a="8", slide="4 + 4 = ___", strand="Doubles", when="fluency", calc=True),
    dict(q=f'Circle the <b>longer</b> line.{vis(wlines(210, 130))}', a="the top line", slide="Circle the longer line.", strand="Length", when="last term"),
    dict(q=f'Is it split in half?{vis(rect_parts([1, 1], shaded=(0,), w=170, h=90))}{YN}', a="Yes", slide="Is the rectangle split in half?",
         strand="Halves", when="last week"),
    wtrack("Count back.", [18, 17, 16, None], 15, strand="Counting", when="last month"),
])

L = dict(
    id="K_Find_a_quarter_of_an_object_or_a_shape", warm_h=30, check_h=46,
    tools=["shapes2d", "grid", "counters", "dots"],
    grade="Kindergarten",
    title="Find a quarter of an object or a shape",
    ican="I can find a quarter: 1 of 4 equal parts.",
    ccss="1.G.A.3",
    wrm="WRM Year 1 · Summer Block 2 · Step 6",
    warm_domains=["Doubles", "Length", "Halves", "Counting"],
    warm4=W4, warm=WARM,
    student_intro="In this lesson we will split a whole into 4 equal parts. 1 part is a quarter.",
    prereq=[
        dict(q=f'How many equal parts?{vis(square_grid(2, 2, s=100))}{big("{B}")}', a="4", slide="How many equal parts?"),
        dict(q=f'Are the parts equal?{vis(rect_parts([1, 2, 1], w=170, h=80))}{YN}', a="No", slide="Are the parts equal?"),
        dict(q=f'Is a quarter colored?{vis(circle_parts([90, 90, 90, 90], shaded=(0,), r=50))}{YN}', a="Yes", slide="Is a quarter colored?"),
    ],
    intro=dict(
        vocab=[("quarter", "1 of 4 equal parts"), ("equal parts", "parts that are the same size"), ("whole", "all of it")],
        svg=two(square_grid(2, 2, shaded=(0,), s=170), circle_parts([90, 90, 90, 90], shaded=(0,), r=85)),
        rule="To find a quarter, split the whole into 4 equal parts. Color 1 part. That part is a quarter.",
        stem="To show a quarter, I color 1 of the 4 equal parts.",
    ),
    ido=[
        dict(prompt="Draw 2 lines. Split the circle into 4 equal parts.", svg=blank("circle", s=170), a="2 lines through the middle: up and down, and across",
             notes="Fold a paper circle in half, then in half again. Open it: 4 equal parts. Draw on the folds."),
        dict(prompt="Color a quarter of the rectangle.", svg=W(rect_parts([1, 1, 1, 1], w=240, h=110)), a="color any 1 of the 4 parts",
             notes="Count the parts: 4. Are they equal? Yes. Color 1 part: a quarter."),
    ],
    wedo=[
        dict(prompt="Draw lines. Split the pizza into quarters.", svg=food("pizza"), a="2 lines through the middle: 4 equal parts",
             notes="Partners: 1 line up and down, 1 line across, both through the middle. Count 4 equal parts."),
        dict(prompt="Color a quarter of the square.", svg=W(square_x(s=150)), a="color any 1 of the 4 triangles",
             notes="The parts are triangles, but they are 4 equal parts. Color 1: a quarter."),
        dict(prompt="Tiny colors all 4 parts. Tiny says: “This is a quarter.” Circle True or False.",
             svg=square_grid(2, 2, shaded=(0, 1, 2, 3), s=140), work=TF, a="False. A quarter is 1 part. Tiny colored the whole."),
        dict(prompt="Is a quarter colored?", svg=rect_parts([1, 2, 1, 3], shaded=(0,), w=240, h=100), work=YN + EQ,
             a="No. The parts are not equal."),
    ],
    youdo=[
        dict(stars=1, prompt="Color a quarter of the circle.", svg=W(circle_parts([90, 90, 90, 90], r=75)), a="color 1 of the 4 parts"),
        dict(stars=1, prompt="Color a quarter of the square.", svg=W(square_grid(2, 2, s=150)), a="color 1 of the 4 parts"),
        dict(stars=1, prompt="Draw lines. Split the sandwich into quarters.", svg=food("sandwich"), a="2 lines: 4 equal parts"),
        dict(stars=2, prompt="Circle the shape that shows a quarter.", svg=labeled([rect_parts([1, 2, 1], shaded=(0,), w=110, h=80),
             square_grid(2, 2, shaded=(3,), s=90), circle_parts([180, 180], shaded=(0,), r=45)]), a="B"),
        dict(stars=2, prompt="Draw lines. Split the chocolate bar into quarters.", svg=food("chocolate", s=110), a="3 lines: 4 equal strips (or 2 lines: 4 equal parts)"),
        dict(stars=2, prompt="Color a quarter of the triangle.", svg=W(tri4(s=170)), a="color 1 of the 4 triangles"),
        dict(stars=3, prompt="Show a quarter in 2 different ways.", svg=two(blank("square", s=120), blank("square", s=120)),
             a="for example: 4 squares and 4 triangles, 1 part colored in each"),
        dict(stars=3, prompt="Max says: “I colored a quarter.” Circle True or False.", svg=circle_parts([60, 120, 90, 90], shaded=(0,), r=75),
             work=TF + EQ, a="False. The parts are not equal."),
    ],
    exit=[
        dict(prompt="Split the rectangle into 4 equal parts. Color a quarter.", svg=blank("rect", s=100), a="4 equal parts, 1 colored"),
        dict(prompt="Is a quarter colored?", svg=square_grid(2, 2, shaded=(1,), s=130), work=YN, a="Yes. 1 of 4 equal parts."),
    ],
)

L["guide_src"] = "Guide D · WRM Y1 · Summer · Block 2 · Step 6 · Find a quarter of an object or a shape"
L["guide_url"] = gurl("K", 10, 6)
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>A quarter is 1 of 4 equal parts: split the whole into 4 equal parts and color 1: “To show a quarter, I color 1 of the 4 equal parts.”</p>
<div class="dnm"><b>Do not miss:</b> the 4 parts must be equal. Color only 1 part. A quarter can look different (squares, strips, triangles) and still be 1 of 4 equal parts.</div>
<h4>Key model</h4><p>Fold paper twice to make 4 equal parts; draw on the folds; color 1 part.</p>
<h4>Avoid</h4><p>The ¼ symbol. A quarter of a group of objects (next step). Coloring more than 1 part.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: doubles (fluency), length (last term), halves (last week), counting back (last month).</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Count the equal parts: 4.</li><li>Equal or not equal parts.</li><li>Recognize a quarter (yesterday).</li></ul>
<div class="dnm"><b>Gate:</b> if a child cannot tell equal from unequal parts, stay here. Run the TA pre-teach: fold and cut paper into 4 equal parts and lay them on top of each other.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>quarter</b> = 1 of 4 equal parts</li><li><b>equal parts</b> = parts that are the same size</li><li><b>whole</b> = all of it</li></ul>
<h4>Teacher words</h4><ul><li>“How many equal parts do we need for quarters?”</li><li>“Are all 4 parts equal? How do you know?”</li><li>“Color just 1 part. That is a quarter.”</li></ul>
<h4>Routine</h4><p>Fold it twice, open it, count 4 equal parts, color 1, say the stem. Choral, partner, on your own.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Name the whole: the circle.</li><li>Fold twice; draw on the folds: 4 equal parts.</li><li>Color 1 part: a quarter.</li><li>A rectangle in 4 strips: color 1.</li></ol>
<h4>Watch for</h4><ul><li><b>Lines not through the middle:</b> “Are the 4 parts equal? Fold and check.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>A draws the lines; B checks: “Are the 4 parts equal?” Then B colors 1 part and says the stem. Swap.</p>
<h4>Watch for</h4><ul><li><b>Agreeing with Tiny:</b> “How many parts is a quarter? 1.”</li><li><b>Saying yes to unequal parts:</b> “Is one part bigger?”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Paper shapes to fold and a ruler on the tables. Read each question aloud.</p>
<h4>Skip if overloaded</h4><p>Protect: color 1 of 4 equal parts; split 1 food. Leave “2 different ways” and Max (★★★) until 1 clean quarter is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>Split a rectangle into 4 equal parts and color 1. Shows: makes a quarter.</li><li>Is a quarter colored? Yes. Shows: knows 1 of 4 equal parts.</li></ul>
<h4>Show call</h4><p>Show Tiny's square with all 4 parts colored: “Is this a quarter? How do you know?” (No: a quarter is 1 of the 4 parts. This is the whole.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: the 4 warm-up boxes and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“To show a quarter, I color 1 of the 4 equal parts.” “The parts are equal / not equal.”</p><h4>Support</h4><p>Paper shapes to fold, colored pencils, a ruler.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    ell="Point to each picture as you read. Frames: “4 + 4 = ___.” “The ___ line is longer.”",
    tier2="Use counters for 4 + 4; put a finger at the start of each line; fold a paper rectangle; count back on a number track.",
    watch="Students who stop at box 1. Response: “Do box 2 next. Then try box 3.”")
L["learn_guide"] = _gd(intro="In this part we learn 3 words: quarter, equal parts, whole.",
    point="A quarter is 1 of 4 EQUAL parts. Folding twice makes 4 parts that fit on top of each other, so they are equal.",
    ell="Pre-teach quarter, equal parts, whole. Fold a paper square twice as you say “4 equal parts”.",
    student="“To show a quarter, I color 1 of the 4 equal parts.” Choral, partner, on your own.",
    tier2="Fold a paper square twice, open it, color 1 part. Cut the parts out and stack them: they match.",
    watch="Students who color 4 parts. Response: “A quarter is 1 part. Color 1.”")


def N(intro, steps, point, ell, tier2, watch, tools, you=False, tell=None, **kw):
    if you:
        steps = [f"{i + 1}. {s}" for i, s in enumerate(steps)]
    d = dict(intro=intro, steps=steps, point=point, ell=ell, tier2=tier2, watch=watch, tools=tools)
    if tell:
        d["tell"] = tell
    d.update(kw)
    return _gd(**d)


notes = {
    "prereq": [
        N("In this problem we count the equal parts.", ["Touch each part.", "Count: 4.", "Write 4."], "The square is split into 4 equal parts.",
          "Frame: “There are 4 equal parts.”", "Fold a paper square twice and count.", "Counting the lines. Response: “Count the parts.”", [SHP("square")]),
        N("In this problem we check if the parts are equal.", ["Look at the middle part.", "Is it bigger? Yes.", "Circle No."], "Equal parts are the same size.",
          "Show equal with level hands.", "Cut the parts out and stack them.", "Saying yes because there are parts. Response: “Is one part bigger?”",
          [SHP("rectangle")], stuck="Gate: if equal parts is shaky, run the TA pre-teach (fold and cut paper) first."),
        N("In this problem we check if a quarter is colored.", ["Count the parts: 4.", "Are they equal? Yes.", "1 is colored: circle Yes."],
          "1 of 4 equal parts is a quarter.", "Frame: “1 of 4 equal parts is colored.”", "Fold a paper circle twice.", "Saying no. Response: “How many parts are colored?”",
          [SHP("circle")]),
    ],
    "ido": [
        N("In this problem we split a circle into 4 equal parts.", ["Draw 1 line up and down through the middle.", "Draw 1 line across through the middle.", "Count 4 equal parts."],
          "2 lines through the middle make 4 equal parts. Fold to check.", "Frame: “I split the circle into 4 equal parts.”", "Fold a paper circle twice; draw on the folds.",
          "Lines away from the middle. Response: “Fold it. Do the parts match?”", [SHP("circle")], say="“Up and down, then across. Through the middle.”"),
        N("In this problem we color a quarter of the rectangle.", ["Count the parts: 4.", "Check: equal? Yes.", "Color 1 part."],
          "The 4 strips are equal, so 1 strip is a quarter.", "Frame: “I color 1 of the 4 equal parts.”", "Fold a paper strip in 4.",
          "Coloring 2 parts. Response: “How many parts is a quarter?”", [SHP("rectangle")], say="“4 equal parts. Color just 1.”"),
    ],
    "wedo": [
        N("In this problem we split a pizza into quarters.", ["Line up and down through the middle.", "Line across through the middle.", "Count 4 equal parts."],
          "A pizza is a circle: 2 lines through the middle make quarters.", "Frame: “4 equal pieces. Each piece is a quarter.”", "A paper plate to fold.",
          "3 or 5 pieces. Response: “How many parts for quarters?”", [SHP("circle")]),
        N("In this problem we color a quarter of the square.", ["Count the triangles: 4.", "Are they equal? Yes.", "Color 1 triangle."],
          "Triangles can be quarters too: 4 equal parts.", "Frame: “1 of 4 equal parts.”", "Fold a paper square corner to corner twice.",
          "Saying triangles cannot be quarters. Response: “Are the 4 parts equal?”", [SHP("square")]),
        N("In this problem Tiny colors all 4 parts.", ["Count the colored parts: 4.", "A quarter is 1 part.", "Circle False."],
          "Tiny colored the whole. A quarter is only 1 of the 4 parts.", "Thumbs down for false. Frame: “A quarter is 1 part.”", "Show 1 paper piece next to the whole.",
          "Agreeing with Tiny. Response: “How many parts is a quarter?”", [SHP("square")]),
        N("In this problem we check if a quarter is colored.", ["Count the parts: 4.", "Are they equal? No.", "Circle No and not equal."],
          "4 parts, but not equal, so 1 part is not a quarter.", "Frame: “The parts are not equal.”", "Lay the parts on top of each other.",
          "Saying yes because there are 4 parts. Response: “Are they the same size?”", [SHP("rectangle")]),
    ],
    "youdo": [
        N("In this problem we color a quarter of the circle.", ["Count 4 equal parts.", "Color 1."], "1 of 4 equal parts is a quarter.",
          "Frame: “I color 1 of the 4 equal parts.”", "Fold a paper circle twice.", "Coloring 2. Response: “Just 1 part.”", [SHP("circle")], you=True,
          tell="“Color just 1 part.”"),
        N("In this problem we color a quarter of the square.", ["Count 4 equal parts.", "Color 1."], "1 small square is a quarter of the big square.",
          "Frame: “1 of 4 equal parts.”", "Fold a paper square twice.", "Coloring a row (2 parts). Response: “Count: is it 1 part?”", [SHP("square")], you=True,
          tell="“Count the parts first.”"),
        N("In this problem we split a sandwich into quarters.", ["Draw a line up and down.", "Draw a line across.", "Count 4 equal parts."],
          "2 lines through the middle make 4 equal parts.", "Frame: “4 equal parts.”", "Fold a paper square twice.", "Lines off the middle. Response: “Fold to check.”",
          [SHP("square")], you=True, tell="“Draw through the middle.”"),
        N("In this problem we find the shape that shows a quarter.", ["Look at A: not equal.", "Look at B: 4 equal parts, 1 colored.", "Look at C: 2 parts.", "Circle B."],
          "★★ Only B has 4 equal parts with 1 colored. C shows a half.", "Frame: “B has 4 equal parts.”", "Forced choice: “A, B or C?”",
          "Circling C (a half). Response: “How many parts for a quarter?”", [SHP("square")], you=True, tell="“Look for 4 equal parts.”"),
        N("In this problem we split a chocolate bar into quarters.", ["Draw 3 lines across the bar.", "Make 4 equal strips.", "Check: all the same size."],
          "★★ 4 equal strips make quarters (or 1 line each way).", "Frame: “4 equal parts.”", "Fold a paper strip in half, then half again.",
          "Unequal strips. Response: “Fold to check.”", [SHP("rectangle")], you=True, tell="“Fold it in your head: half, then half again.”"),
        N("In this problem we color a quarter of the triangle.", ["Count the triangles: 4.", "Are they equal? Yes.", "Color 1."],
          "★★ The middle triangle is upside down but the same size: 4 equal parts.", "Frame: “1 of 4 equal parts.”", "Cut out the 4 triangles and stack them.",
          "Thinking the middle one is different. Response: “Turn it. Does it fit?”", [SHP("triangle")], you=True, tell="“Turn a part in your head.”"),
        N("In this problem we show a quarter 2 ways.", ["Square 1: 2 lines up and across.", "Square 2: 2 lines corner to corner.", "Color 1 part in each."],
          "★★★ A quarter can look different and still be 1 of 4 equal parts.", "Frame: “This is a quarter too.”", "Fold 2 paper squares 2 ways.",
          "The same way twice. Response: “Try corner to corner.”", [SHP("square")], you=True, tell="“Try a different way for square 2.”",
          reveals="Shows quarters in different ways. Skip if overloaded."),
        N("In this problem Max says he colored a quarter.", ["Count the parts: 4.", "Are they equal? No.", "Circle False and not equal."],
          "★★★ 4 parts, but not equal: it is not a quarter.", "Frame: “The parts are not equal.”", "Lay a paper quarter on each part.",
          "Circling True. Response: “Are the 4 parts the same size?”", [SHP("circle")], you=True, tell="“Check the parts are equal.”",
          reveals="Checks equal parts. Skip if overloaded."),
    ],
    "exit": [
        N("In this problem we split a rectangle and color a quarter.", ["Draw lines: 4 equal parts.", "Color 1."], "Make 4 equal parts and color 1.",
          "Read it aloud.", "Read aloud; allow a paper rectangle to fold.", "Unequal parts or 2 colored. Note it for tomorrow.", [SHP("rectangle")],
          reveals="Makes a quarter."),
        N("In this problem we check if a quarter is colored.", ["Count: 4 equal parts.", "1 is colored.", "Circle Yes."], "1 of 4 equal parts.",
          "Read it aloud.", "Read aloud.", "Circling No. Note it for tomorrow.", [SHP("square")], reveals="Knows a quarter is 1 of 4 equal parts."),
    ],
}
for sec, lst in notes.items():
    for p, g in zip(L[sec], lst):
        p["guide"] = g
