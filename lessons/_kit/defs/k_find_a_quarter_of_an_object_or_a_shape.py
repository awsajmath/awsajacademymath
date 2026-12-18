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
    dict(q=f'Circle the <b>bigger</b> number.{choices([12, 15])}', a="15", slide="Circle the bigger number: 12 or 15.",
         strand="Compare", when="last month"),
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
    warm_domains=["Doubles", "Length", "Compare", "Counting"],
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
        dict(prompt="Hamad colors all 4 parts. Hamad says: “This is a quarter.” Circle True or False.",
             svg=square_grid(2, 2, shaded=(0, 1, 2, 3), s=140), work=TF, a="False. A quarter is 1 part. Hamad colored the whole."),
        dict(prompt="Is a quarter colored? Circle Yes or No. Then circle equal or not equal.", svg=rect_parts([1, 2, 1, 3], shaded=(0,), w=240, h=100), work=YN + EQ,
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
        dict(stars=3, prompt="Majid says: “I colored a quarter.” Circle True or False. Then circle equal or not equal.", svg=circle_parts([60, 120, 90, 90], shaded=(0,), r=75),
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
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: doubles (fluency), length (last term), compare (last month), counting back (last month).</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Count the equal parts: 4.</li><li>Equal or not equal parts.</li><li>Recognize a quarter (yesterday).</li></ul>
<div class="dnm"><b>Gate:</b> if a child cannot tell equal from unequal parts, stay here. Run the instructional assistant pre-teach: fold and cut paper into 4 equal parts and lay them on top of each other.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>quarter</b> = 1 of 4 equal parts</li><li><b>equal parts</b> = parts that are the same size</li><li><b>whole</b> = all of it</li></ul>
<h4>Teacher words</h4><ul><li>“How many equal parts do we need for quarters?”</li><li>“Are all 4 parts equal? How do you know?”</li><li>“Color just 1 part. That is a quarter.”</li></ul>
<h4>Routine</h4><p>Fold it twice, open it, count 4 equal parts, color 1, say the stem. Choral, partner, on your own.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Name the whole: the circle.</li><li>Fold twice; draw on the folds: 4 equal parts.</li><li>Color 1 part: a quarter.</li><li>A rectangle in 4 strips: color 1.</li></ol>
<h4>Watch for</h4><ul><li><b>Lines not through the middle:</b> “Are the 4 parts equal? Fold and check.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>A draws the lines; B checks: “Are the 4 parts equal?” Then B colors 1 part and says the stem. Swap.</p>
<h4>Watch for</h4><ul><li><b>Agreeing with Hamad:</b> “How many parts is a quarter? 1.”</li><li><b>Saying yes to unequal parts:</b> “Is one part bigger?”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Paper shapes to fold and a ruler on the tables. Read each question aloud.</p>
<h4>Skip if overloaded</h4><p>Protect: color 1 of 4 equal parts; split 1 food. Leave “2 different ways” and Majid (★★★) until 1 clean quarter is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>Split a rectangle into 4 equal parts and color 1. Shows: makes a quarter.</li><li>Is a quarter colored? Yes. Shows: knows 1 of 4 equal parts.</li></ul>
<h4>Show call</h4><p>Show Hamad's square with all 4 parts colored: “Is this a quarter? How do you know?” (No: a quarter is 1 of the 4 parts. This is the whole.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: the 4 warm-up boxes and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“To show a quarter, I color 1 of the 4 equal parts.” “The parts are equal / not equal.”</p><h4>Support</h4><p>Paper shapes to fold, colored pencils, a ruler.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    ell="Point to each picture as you read. Frames: “4 + 4 = ___.” “The ___ line is longer.”",
    tier2="Use counters for 4 + 4; put a finger at the start of each line; find 12 and 15 on a number track; count back on a number track.",
    watch="Students who stop at box 1. Response: “Do box 2 next. Then try box 3.”")
L["learn_guide"] = _gd(intro="In this part we learn 3 words: quarter, equal parts, whole.",
    point="A quarter is 1 of 4 EQUAL parts. Folding twice makes 4 parts that fit on top of each other, so they are equal.",
    ell="Pre-teach quarter, equal parts, whole. Fold a paper square twice as you say “4 equal parts”.",
    student="“To show a quarter, I color 1 of the 4 equal parts.” Choral, partner, on your own.",
    tier2="Fold a paper square twice, open it, color 1 part. Cut the parts out and stack them: they match.",
    watch="Students who color 4 parts. Response: “A quarter is 1 part. Color 1.”")


def N(intro, steps, point, ell, tier2, watch, tools, you=False, tell=None, **kw):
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
          [SHP("rectangle")], stuck="Gate: if equal parts is shaky, run the instructional assistant pre-teach (fold and cut paper) first."),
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
        N("In this problem Hamad colors all 4 parts.", ["Count the colored parts: 4.", "A quarter is 1 part.", "Circle False."],
          "Hamad colored the whole. A quarter is only 1 of the 4 parts.", "Thumbs down for false. Frame: “A quarter is 1 part.”", "Show 1 paper piece next to the whole.",
          "Agreeing with Hamad. Response: “How many parts is a quarter?”", [SHP("square")]),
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
        N("In this problem Majid says he colored a quarter.", ["Count the parts: 4.", "Are they equal? No.", "Circle False and not equal."],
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


# ---- 26 Nov additions: visual / concrete support card on every problem, warm-up teacher wording and tools
FB = lambda sh=1: {"k": "fractionbar", "den": 4, "shaded": sh, "bars": 1}


def _q(shape, how="fold", ask="color"):
    """support: make / color a quarter of a paper shape."""
    con = [f"Give a paper {shape}.", "Fold it in half, then in half again.", "Open it: 4 equal parts. Lay them on top of each other to check."]
    if ask == "color":
        con.append("Color 1 part: a quarter.")
    elif ask == "split":
        con.append("Draw on the 2 folds.")
    vis = [f"Draw the {shape}.", ("Draw 2 lines through the middle." if how == "fold" else "Count the 4 parts on the picture."),
           ("Color 1 of the 4 equal parts." if ask == "color" else "Count: 4 equal parts. Each is a quarter.")]
    return dict(concrete=con, visual=vis, say="“4 equal parts. 1 part is a quarter.”", ideas="Cut the folded parts out: they stack exactly, so they are equal.",
                tools=[SHP(shape if shape in ("circle", "square", "rectangle", "triangle") else "rectangle"), FB()])


def _eq(shape, ok):
    """support: are the parts equal? is a quarter colored?"""
    return dict(concrete=[f"Cut the {shape} into its parts (paper copy).", "Lay the parts on top of each other.",
                          ("They match: equal parts." if ok else "One part is bigger: not equal.")],
                visual=["Count the parts.", ("Draw a check on each matching part." if ok else "Ring the bigger part."),
                        ("1 of 4 equal parts is colored: a quarter." if ok else "Not equal parts, so 1 part is not a quarter.")],
                say=("“4 equal parts, 1 colored: a quarter.”" if ok else "“The parts are not equal, so it is not a quarter.”"),
                tools=[FB(), {"k": "fractionbar", "den": 4, "shaded": 1, "labelParts": True}])


_SUP = {
    "prereq": [
        dict(concrete=["Fold a paper square in half and in half again.", "Open it. Touch each part and count: 4.", "Stack the parts: same size, equal."],
             visual=["Touch each small square on the picture.", "Count: 4. Write 4."], say="“1, 2, 3, 4 equal parts.”", tools=[SHP("square"), FB(0)]),
        _eq("rectangle", False), _eq("circle", True),
    ],
    "ido": [_q("circle", ask="split"), _q("rectangle")],
    "wedo": [dict(_q("circle", ask="split"), concrete=["Give a paper plate (the pizza).", "Fold it in half, then in half again.", "Open it and draw on the folds: 4 equal pieces."]),
             dict(concrete=["Fold a paper square corner to corner, then the other corners.", "Open it: 4 triangles.", "Stack them: equal. Color 1."],
                  visual=["Count the 4 triangles in the picture.", "Color 1 triangle."], say="“4 equal triangles. 1 triangle is a quarter.”", tools=[SHP("square"), FB()]),
             dict(concrete=["Fold a paper square into 4 and color all 4 parts.", "Fold another and color 1 part.", "Compare: only 1 part is a quarter."],
                  visual=["Count the colored parts: 4.", "A quarter is 1 part. 4 parts is the whole."], say="“Hamad colored the whole. A quarter is just 1 part.”",
                  tools=[FB(4), FB(1)]),
             _eq("rectangle", False)],
    "youdo": [_q("circle"), _q("square"), dict(_q("square", ask="split"), concrete=["Give a square of paper (the sandwich).", "Fold it in half, then in half again.", "Draw on the folds: 4 equal parts."]),
              dict(concrete=["Make paper copies of A, B and C.", "Count the parts on each: 3, 4 and 2.", "Only B has 4 equal parts: circle B."],
                   visual=["Write the number of parts under each shape.", "Ring the one with 4 equal parts and 1 colored."], say="“A quarter needs 4 equal parts. B has 4 equal parts.”",
                   tools=[FB(), SHP("square")]),
              dict(concrete=["Give a paper strip (the chocolate bar).", "Fold it in half, then in half again.", "Open it: 4 equal strips."],
                   visual=["Draw the bar.", "Draw 3 lines to make 4 equal strips."], say="“Half, then half again: 4 equal parts.”", tools=[FB(0), SHP("rectangle")]),
              dict(concrete=["Cut out the 4 triangles (paper copy).", "Turn the middle one: it fits on the others.", "Color 1: a quarter."],
                   visual=["Count the 4 triangles.", "Color 1 triangle."], say="“The middle triangle is upside down, but the same size. 4 equal parts.”",
                   tools=[SHP("triangle"), FB()]),
              dict(concrete=["Fold 1 paper square into 4 squares.", "Fold another corner to corner: 4 triangles.", "Color 1 part in each."],
                   visual=["Square 1: draw a + through the middle.", "Square 2: draw an X corner to corner.", "Color 1 part in each."],
                   say="“Both show a quarter: 1 of 4 equal parts. They look different.”", tools=[SHP("square"), FB()]),
              _eq("circle", False)],
    "exit": [_q("rectangle"), _eq("square", True)],
}
for _sec, _lst in _SUP.items():
    assert len(_lst) == len(L[_sec]), (_sec, len(_lst), len(L[_sec]))
    for _p, _s in zip(L[_sec], _lst):
        _p["guide"] = _p["guide"] + _gd(support=_s)

L["warm4_guides"] = [
    _gd(intro="In this box we add 4 and 4.", steps=["Show 4 fingers on each hand.", "Count them all: 8.", "Write 8."],
        point="4 + 4 is a double: 2 groups of 4 make 8.", ell="Frame: “4 and 4 make 8.”", tier2="Use 4 red and 4 yellow counters.",
        watch="Writing 44 or 7. Response: “Count all the fingers.”", tools=[{"k": "tenframe", "count": 8}],
        support=dict(concrete=["Put 4 counters on the top row and 4 below.", "Count them all: 8."], visual=["Draw 4 dots and 4 dots.", "Count: 8."],
                     say="“Double 4 is 8.”", tools=[{"k": "tenframe", "count": 8}, {"k": "fingers", "n": 8}])),
    _gd(intro="In this box we find the longer line.", steps=["Look where the lines start.", "Look where they end.", "Circle the top line."],
        point="Longer means it goes further when the starts are lined up.", ell="Frame: “The top line is longer.”", tier2="Lay 2 strips of paper side by side.",
        watch="Circling the thicker line. Response: “Which one goes further?”", tools=[{"k": "unitmeasure", "mode": "length", "items": [{"name": "top", "len": 8}, {"name": "bottom", "len": 5}]}],
        support=dict(concrete=["Line up 2 strips of paper at one end.", "Which one sticks out further?"], visual=["Draw a dot at each end.", "The top line ends further."],
                     say="“Line up the start. The top line is longer.”", tools=[{"k": "unitmeasure", "mode": "length", "items": [{"name": "top", "len": 8}, {"name": "bottom", "len": 5}], "units": True}])),
    _gd(intro="In this box we compare 12 and 15.", steps=["Find 12 on a track.", "Find 15.", "15 comes later: circle 15."],
        point="15 comes after 12 when we count, so 15 is bigger.", ell="Frame: “15 is bigger than 12.”", tier2="Build 12 and 15 with ten frames.",
        watch="Circling 12. Response: “Which comes later when we count?”", tools=[{"k": "compare", "a": 12, "b": 15}],
        support=dict(concrete=["Make 12 and 15 with a full ten frame and loose counters.", "Compare the loose counters: 2 and 5.", "15 has more."],
                     visual=["Ring 12 and 15 on a number track.", "15 is further along."], say="“Both have 1 ten. 5 is more than 2, so 15 is bigger.”",
                     tools=[{"k": "compare", "a": 12, "b": 15}, {"k": "numbertrack", "from": 10, "to": 16}])),
    _gd(intro="In this box we count back.", steps=["Read 18, 17, 16.", "Say the next number going back.", "Write 15."],
        point="Counting back: each number is 1 less.", ell="Frame: “After 16 comes 15 when we count back.”", tier2="Step back along a number track.",
        watch="Writing 17. Response: “Going back, the numbers get smaller.”", tools=[{"k": "numbertrack", "from": 18, "to": 15, "hide": [15]}],
        support=dict(concrete=["Stand on 18 on a floor track.", "Step back: 17, 16, 15."], visual=["Point to 18, 17, 16.", "The next box back: 15."],
                     say="“18, 17, 16, 15. 1 less each time.”", tools=[{"k": "numbertrack", "from": 18, "to": 15, "hide": [15]}])),
]

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Kindergarten CCSS: Quarters of shapes are Grade 1 (1.G.A.3)."

# ---------- best tools (27 Nov, handoff/team/BESTTOOLS.md, PK/K wave): the lesson's own model first (pre-loaded with ----------
# this problem's numbers), then the concrete or picture bridge, then another view. Planned keys show as "coming soon".
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "tenframe", "count": 8}, {"k": "dotcards", "n": 8, "layout": "frame"}, {"k": "rekenrek", "beads": 20, "show": 8}],
        [{"k": "unitmeasure", "mode": "length", "items": [{"name": "top", "len": 8}, {"name": "bottom", "len": 5}]}, {"k": "matchline", "a": 8, "b": 5, "kind_a": "apple", "kind_b": "apple", "mode": "lengths"}, {"k": "cube", "towers": [8, 5]}],
        [{"k": "cube", "towers": [12, 15, 12]}, {"k": "numberline", "from": 0, "to": 20, "labels": "all", "marks": [12, 15, 12]}, {"k": "compare", "a": 12, "b": 15}],
        [{"k": "numbertrack", "from": 18, "to": 15, "hide": [15]}, {"k": "numberline", "from": 15, "to": 18, "labels": "all", "marks": [{"at": 15, "show": "?", "answer": 15}]}, {"k": "numcards", "from": 15, "to": 18, "hide": [15]}],
    ],
    "prereq": [
        [{"k": "partition", "shape": "square", "parts": 4}, {"k": "shapes2d", "shape": "square", "show": ["symmetry"]}, {"k": "paperfold", "shape": "square", "parts": 4, "shade": 1}],
        [{"k": "partition", "shape": "rectangle", "parts": 4, "unequal": True}, {"k": "shapes2d", "shape": "rectangle", "show": ["symmetry"]}, {"k": "paperfold", "shape": "strip", "parts": 4, "shade": 1}],
        [{"k": "partition", "shape": "circle", "parts": 4, "shade": 1}, {"k": "shapes2d", "shape": "circle", "show": ["symmetry"]}, {"k": "fractioncircles", "den": 4, "shaded": 1}],
    ],
    "ido": [
        [{"k": "partition", "shape": "circle", "parts": 4}, {"k": "shapes2d", "shape": "circle", "show": ["symmetry"]}, {"k": "fractioncircles", "den": 4, "shaded": 1}],
        [{"k": "partition", "shape": "rectangle", "parts": 4, "shade": 1}, {"k": "shapes2d", "shape": "rectangle", "show": ["symmetry"]}, {"k": "paperfold", "shape": "strip", "parts": 4, "shade": 1}],
    ],
    "wedo": [
        [{"k": "partition", "shape": "circle", "parts": 4}, {"k": "shapes2d", "shape": "circle", "show": ["symmetry"]}, {"k": "fractioncircles", "den": 4, "shaded": 1}],
        [{"k": "partition", "shape": "square", "parts": 4, "shade": 1}, {"k": "shapes2d", "shape": "square", "show": ["symmetry"]}, {"k": "paperfold", "shape": "square", "parts": 4, "shade": 1}],
        [{"k": "partition", "shape": "square", "parts": 4, "unequal": True, "shade": 1}, {"k": "shapes2d", "shape": "square", "show": ["symmetry"]}, {"k": "paperfold", "shape": "square", "parts": 4, "shade": 1}],
        [{"k": "partition", "shape": "rectangle", "parts": 4, "unequal": True, "shade": 1}, {"k": "shapes2d", "shape": "rectangle", "show": ["symmetry"]}, {"k": "paperfold", "shape": "strip", "parts": 4, "shade": 1}],
    ],
    "youdo": [
        [{"k": "partition", "shape": "circle", "parts": 4, "shade": 1}, {"k": "shapes2d", "shape": "circle", "show": ["symmetry"]}, {"k": "fractioncircles", "den": 4, "shaded": 1}],
        [{"k": "partition", "shape": "square", "parts": 4, "shade": 1}, {"k": "shapes2d", "shape": "square", "show": ["symmetry"]}, {"k": "paperfold", "shape": "square", "parts": 4, "shade": 1}],
        [{"k": "partition", "shape": "square", "parts": 4}, {"k": "shapes2d", "shape": "square", "show": ["symmetry"]}, {"k": "paperfold", "shape": "square", "parts": 4, "shade": 1}],
        [{"k": "partition", "shape": "square", "parts": 4}, {"k": "shapes2d", "shape": "square", "show": ["symmetry"]}, {"k": "paperfold", "shape": "square", "parts": 4, "shade": 1}],
        [{"k": "partition", "shape": "rectangle", "parts": 4, "ways": 2}, {"k": "shapes2d", "shape": "rectangle", "show": ["symmetry"]}, {"k": "paperfold", "shape": "strip", "parts": 4, "shade": 1}],
        [{"k": "partition", "shape": "triangle", "parts": 4, "shade": 1}, {"k": "shapes2d", "shape": "triangle", "show": ["symmetry"]}, {"k": "fractionbar", "den": 4, "shaded": 1}],
        [{"k": "partition", "shape": "square", "parts": 4, "ways": 2, "shade": 1}, {"k": "shapes2d", "shape": "square", "show": ["symmetry"]}, {"k": "paperfold", "shape": "square", "parts": 4, "shade": 1}],
        [{"k": "partition", "shape": "circle", "parts": 4, "unequal": True, "shade": 1}, {"k": "shapes2d", "shape": "circle", "show": ["symmetry"]}, {"k": "fractioncircles", "den": 4, "shaded": 1}],
    ],
    "exit": [
        [{"k": "partition", "shape": "rectangle", "parts": 4, "shade": 1}, {"k": "shapes2d", "shape": "rectangle", "show": ["symmetry"]}, {"k": "paperfold", "shape": "strip", "parts": 4, "shade": 1}],
        [{"k": "partition", "shape": "square", "parts": 4, "shade": 1}, {"k": "shapes2d", "shape": "square", "show": ["symmetry"]}, {"k": "paperfold", "shape": "square", "parts": 4, "shade": 1}],
    ],
})
# support card: (concrete_tool = the virtual twin of the hands-on materials, visual_tool = the picture way)
set_support_tools(L, {
    "warm": [
        ({"k": "countmat", "n": 4, "kind": "counter", "layout": "line"}, {"k": "dotcards", "n": 4, "layout": "line", "parts": [4, 4]}),
        ({"k": "bundles", "tens": 0, "ones": 2}, {"k": "unitmeasure", "mode": "length", "items": [{"name": "top", "len": 8}, {"name": "bottom", "len": 5}]}),
        ({"k": "tenframe", "count": 12, "frames": 2}, {"k": "numbertrack", "from": 12, "to": 15, "marker": 12}),
        ({"k": "numbertrack", "from": 18, "to": 15, "hide": [15]}, {"k": "numberline", "from": 15, "to": 18, "labels": "all", "marks": [{"at": 15, "show": "?", "answer": 15}]}),
    ],
    "prereq": [
        ({"k": "partition", "shape": "square", "parts": 4}, {"k": "shapes2d", "shape": "square", "show": ["symmetry"]}),
        ({"k": "partition", "shape": "rectangle", "parts": 4, "unequal": True}, {"k": "shapes2d", "shape": "rectangle", "show": ["symmetry"]}),
        ({"k": "partition", "shape": "circle", "parts": 4, "shade": 1}, {"k": "shapes2d", "shape": "circle", "show": ["symmetry"]}),
    ],
    "ido": [
        ({"k": "partition", "shape": "circle", "parts": 4}, {"k": "shapes2d", "shape": "circle", "show": ["symmetry"]}),
        ({"k": "partition", "shape": "rectangle", "parts": 4, "shade": 1}, {"k": "shapes2d", "shape": "rectangle", "show": ["symmetry"]}),
    ],
    "wedo": [
        ({"k": "partition", "shape": "circle", "parts": 4}, {"k": "shapes2d", "shape": "circle", "show": ["symmetry"]}),
        ({"k": "partition", "shape": "square", "parts": 4, "shade": 1}, {"k": "shapes2d", "shape": "square", "show": ["symmetry"]}),
        ({"k": "partition", "shape": "square", "parts": 4, "unequal": True, "shade": 1}, {"k": "shapes2d", "shape": "square", "show": ["symmetry"]}),
        ({"k": "partition", "shape": "rectangle", "parts": 4, "unequal": True, "shade": 1}, {"k": "shapes2d", "shape": "rectangle", "show": ["symmetry"]}),
    ],
    "youdo": [
        ({"k": "partition", "shape": "circle", "parts": 4, "shade": 1}, {"k": "shapes2d", "shape": "circle", "show": ["symmetry"]}),
        ({"k": "partition", "shape": "square", "parts": 4, "shade": 1}, {"k": "shapes2d", "shape": "square", "show": ["symmetry"]}),
        ({"k": "jug", "scale": False, "jugs": [0.8, 0.3]}, {"k": "partition", "shape": "square", "parts": 4}),
        ({"k": "shapes2d", "shape": "square", "show": ["symmetry"]}, {"k": "partition", "shape": "square", "parts": 4}),
        ({"k": "partition", "shape": "rectangle", "parts": 4, "ways": 2}, {"k": "shapes2d", "shape": "rectangle", "show": ["symmetry"]}),
        ({"k": "turns", "start": "up", "turn": "quarter", "dir": "clockwise"}, {"k": "shapes2d", "shape": "triangle", "show": ["symmetry"]}),
        ({"k": "partition", "shape": "square", "parts": 4, "ways": 2, "shade": 1}, {"k": "shapes2d", "shape": "square", "show": ["symmetry"]}),
        ({"k": "partition", "shape": "circle", "parts": 4, "unequal": True, "shade": 1}, {"k": "shapes2d", "shape": "circle", "show": ["symmetry"]}),
    ],
    "exit": [
        ({"k": "partition", "shape": "rectangle", "parts": 4, "shade": 1}, {"k": "shapes2d", "shape": "rectangle", "show": ["symmetry"]}),
        ({"k": "partition", "shape": "square", "parts": 4, "shade": 1}, {"k": "shapes2d", "shape": "square", "show": ["symmetry"]}),
    ],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8', tool={'k': 'tenframe', 'count': 8}),
        dict(mode='point', prompt='Point to the longer line.', at='top', correct_when='Points to the top line', tool={'k': 'unitmeasure', 'mode': 'length', 'items': [{'name': 'top', 'len': 8}, {'name': 'bottom', 'len': 5}]}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[12, 15], answer=15, correct_when='Points to or taps 15: 15', tool={'k': 'cube', 'towers': [12, 15, 12]}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[14, 15, 16], answer=15, correct_when='Shows the 15 card: 15', tool={'k': 'numbertrack', 'from': 18, 'to': 15, 'hide': [15]}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'partition', 'shape': 'square', 'parts': 4}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: are the parts equal?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): No', tool={'k': 'partition', 'shape': 'rectangle', 'parts': 4, 'unequal': True}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is a quarter colored?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes (card or thumb up): Yes', tool={'k': 'partition', 'shape': 'circle', 'parts': 4, 'shade': 1}),
    ],
    "ido": [
        dict(mode='build', prompt='Use paper to split the circle into 4 equal parts.', correct_when='Builds it: 2 lines through the middle: up and down, and across', tool={'k': 'partition', 'shape': 'circle', 'parts': 4}),
        dict(mode='build', prompt='Use paper to show a quarter of the rectangle.', correct_when='Builds it: color any 1 of the 4 parts', tool={'k': 'partition', 'shape': 'rectangle', 'parts': 4, 'shade': 1}),
    ],
    "wedo": [
        dict(mode='build', prompt='Use paper to split the pizza into quarters.', correct_when='Builds it: 2 lines through the middle: 4 equal parts', tool={'k': 'partition', 'shape': 'circle', 'parts': 4}),
        dict(mode='build', prompt='Use paper to show a quarter of the square.', correct_when='Builds it: color any 1 of the 4 triangles', tool={'k': 'partition', 'shape': 'square', 'parts': 4, 'shade': 1}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Hamad right?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): False. A quarter is 1 part. Hamad colored the whole.', tool={'k': 'partition', 'shape': 'square', 'parts': 4, 'unequal': True, 'shade': 1}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is a quarter colored?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): No. The parts are not equal.', tool={'k': 'partition', 'shape': 'rectangle', 'parts': 4, 'unequal': True, 'shade': 1}),
    ],
    "youdo": [
        dict(mode='build', prompt='Use paper to show a quarter of the circle.', correct_when='Builds it: color 1 of the 4 parts', tool={'k': 'partition', 'shape': 'circle', 'parts': 4, 'shade': 1}),
        dict(mode='build', prompt='Use paper to show a quarter of the square.', correct_when='Builds it: color 1 of the 4 parts', tool={'k': 'partition', 'shape': 'square', 'parts': 4, 'shade': 1}),
        dict(mode='build', prompt='Use paper to split the sandwich into quarters.', correct_when='Builds it: 2 lines: 4 equal parts', tool={'k': 'partition', 'shape': 'square', 'parts': 4}),
        dict(mode='point', prompt='Point to the shape that shows a quarter.', at=2, correct_when='Points to B', tool={'k': 'partition', 'shape': 'square', 'parts': 4}),
        dict(mode='build', prompt='Use paper to split the chocolate bar into quarters.', correct_when='Builds it: 3 lines: 4 equal strips (or 2 lines: 4 equal parts)', tool={'k': 'partition', 'shape': 'rectangle', 'parts': 4, 'ways': 2}),
        dict(mode='build', prompt='Use paper to show a quarter of the triangle.', correct_when='Builds it: color 1 of the 4 triangles', tool={'k': 'partition', 'shape': 'triangle', 'parts': 4, 'shade': 1}),
        dict(mode='build', prompt='Use paper to show a quarter in 2 different ways.', correct_when='Builds it: for example: 4 squares and 4 triangles, 1 part colored in each', tool={'k': 'partition', 'shape': 'square', 'parts': 4, 'ways': 2, 'shade': 1}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Majid right?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): False. The parts are not equal.', tool={'k': 'partition', 'shape': 'circle', 'parts': 4, 'unequal': True, 'shade': 1}),
    ],
    "exit": [
        dict(mode='build', prompt='Use paper to show a quarter.', correct_when='Builds it: 4 equal parts, 1 colored', tool={'k': 'partition', 'shape': 'rectangle', 'parts': 4, 'shade': 1}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is a quarter colored?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes (card or thumb up): Yes. 1 of 4 equal parts.', tool={'k': 'partition', 'shape': 'square', 'parts': 4, 'shade': 1}),
    ],
})
