"""Kindergarten · Find a half of an object or a shape.
Sources: WRM Year 1 Summer Block 2 (Fractions) Step 2 teaching slides, worksheet, TA pre-teach, answers, true or false,
and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn: big objects and flat shapes to split with one
line, rectangles to color half of (on a dashed line), and half shapes on squared paper to finish."""
import math
from lessons import _gd
from defs._cc_b1 import choices, vis, w4
from defs._k_w09 import trk
from defs._g1_shapes import paper
from defs.k_number_bonds_to_10 import wlines
from defs.k_recognise_a_half_of_an_object_or_a_shape import one, row, tool, YN, TF, EQ, V, H, D

DIAG = math.degrees(math.atan2(1.8, 3.4))      # corner to corner of the rectangle


def three(shape, size=120):
    """the same shape 3 times, to split in 3 different ways."""
    return row([dict(shape=shape), dict(shape=shape), dict(shape=shape)], size=size, letters=False, gap=40, per=2)


def other(half, cols, rows, vline, cell=34):
    """a half shape on squared paper with the fold line, to draw the other half."""
    return paper(cols=cols, rows=rows, cell=cell, draw=[dict(p=half, fill="blue")], vline=vline)


TRI_H = [(4, 1), (4, 6), (2, 6)]                           # half of a triangle (left of the line x = 4); base 2 squares (picture fixes: corner on a grid point)
HOUSE_H = [(4, 1), (4, 6), (1, 6), (1, 3)]                 # half of a house shape
RECT_H = [(1, 2), (4, 2), (4, 5), (1, 5)]                  # half of a rectangle
ARROW_H = [(4, 1), (4, 6), (3, 6), (3, 3.5), (1, 3.5)]     # half of an arrow

W4, WARM = w4([
    dict(q='<p class="big">6 + 4 =</p>', a="10", slide="6 + 4 = ___", strand="Add", when="fluency", calc=True),
    dict(q=f'Circle the <b>longer</b> line.{vis(wlines(200, 120))}', a="the top line", slide="Circle the longer line.", strand="Length", when="last month"),
    dict(q=f'Count backwards.{vis(trk([20, 19, 18, None], cell=62, h=58, fs=27))}', a="17", slide="Count backwards: 20, 19, 18, ___", strand="Counting", when="last term"),
    dict(q=f'Circle the <b>bigger</b> number.{choices([6, 9])}', a="9", slide="Circle the bigger number: 6 or 9.", strand="Compare", when="last week"),   # qw7: within 10 (was 23 or 32)
])

L = dict(
    id="K_Find_a_half_of_an_object_or_a_shape", warm_h=30, check_h=46,
    tools=["shapes2d", "grid", "dots", "counters"],
    grade="Kindergarten",
    title="Find a half of an object or a shape",
    ican="I can split an object or a shape in half: 2 equal parts.",
    ccss="1.G.A.3",
    wrm="WRM Year 1 · Summer Block 2 · Step 2",
    warm_domains=["Add", "Length", "Counting", "Compare"],
    warm4=W4, warm=WARM,
    prereq=[
        dict(q=f'Circle Yes or No. Is the circle cut in half?{vis(one("circle", size=120, cut=(V, 0), fill="#fff0a8"))}{YN}', a="Yes", slide="Is the circle cut in half?"),
        dict(q=f'Circle Yes or No. Are the 2 parts equal?{vis(one("rect", size=140, cut=(V, 0.8), fill="#cdeac0"))}{YN}', a="No", slide="Are the 2 parts equal?"),
        dict(q=f'Circle the square that shows a half.{vis(row([dict(shape="square", cut=(H, 0.5), shade=1), dict(shape="square", cut=(H, 0), shade=1)], size=90, gap=34))}',
             a="B", slide="Circle the square that shows a half."),
    ],
    intro=dict(
        vocab=[("half", "1 of 2 equal parts"), ("equal parts", "parts that are the same size"), ("fold", "bend it so one part is on top of the other")],
        svg=one("house", size=200, cut=(V, 0), fill="#cfe3f7", labels=True),
        rule="To find a half, split the whole into 2 equal parts. Fold to check: the 2 parts match.",
        stem="To find a half, I split the whole into 2 equal parts.",
    ),
    ido=[
        dict(prompt="Draw a line to split the shape in half.", svg=one("house", size=170, fill="#cfe3f7", write=True), a="a line from the top corner straight down to the middle of the bottom",
             notes="DO: Fold a paper copy top to bottom. SAY: “The parts match. I draw the line on the fold.” Draw it. Point: “half, half.”"),
        dict(prompt="Show a half in 3 different ways.", svg=three("circle", size=130), a="any 3 lines through the middle: up and down, across, on a slant",
             notes="THINK ALOUD: “Up and down through the middle: 2 equal parts. Across through the middle: 2 equal parts. On a slant through the middle: 2 equal parts too.”"),
    ],
    wedo=[
        dict(prompt="Draw a line to split the book in half.", svg=one("book", size=170, write=True), a="a line across the middle (or up and down the middle)",
             notes="ASK: “Where is the middle?” Partners fold a paper rectangle to find it, then draw the line. ASK: “Are the 2 parts equal?”"),
        dict(prompt="Color half of the rectangle.", svg=one("rect", size=200, cut=(V, 0), dash=True, write=True), a="color one of the 2 parts",
             notes="SAY: “The dashed line splits it into 2 equal parts.” ASK: “How many parts do we color for a half?” (1.) Partners color 1 part."),
        dict(prompt="Draw a line to split the shape in half.", svg=one("cross", size=170, fill="#cdeac0", write=True), a="a line across the middle or up and down the middle",
             notes="ASK: “Fold it in your head. Do the parts match?” Try 2 lines: up and down and across. Both work."),
        dict(prompt="Draw the other half of the triangle.", svg=other(TRI_H, 8, 7, 4), a="a matching half on the right: the corner at (6, 6)",
             notes="SAY: “The red line is the fold. The other half is the same, on the other side.” Count squares from the line together: 2 and a half across."),
    ],
    youdo=[
        dict(stars=1, prompt="Draw a line to split the ball in half.", svg=one("ball", size=170, write=True), a="any line through the middle"),
        dict(stars=1, prompt="Draw a line to split the square in half.", svg=one("square", size=160, fill="#fff0a8", write=True), a="a line through the middle: up and down, across or corner to corner"),
        dict(stars=1, prompt="Color half of the rectangle.", svg=one("rect", size=200, cut=(H, 0), dash=True, write=True), a="color one of the 2 parts"),
        dict(stars=2, prompt="Color half of the rectangle.", svg=one("rect", size=200, cut=(DIAG, 0), dash=True, write=True), a="color one of the 2 triangles"),
        dict(stars=2, prompt="Draw a line to split the shape in half.", svg=one("heart", size=170, fill="#f9cfe0", write=True), a="a line from the top dip straight down to the point"),
        dict(stars=2, prompt="Draw the other half of the shape.", svg=other(HOUSE_H, 8, 7, 4), a="a matching half on the right"),
        dict(stars=3, prompt="Show a half in 3 different ways.", svg=three("square", size=110), a="for example: up and down, across, corner to corner"),
        dict(stars=3, prompt="Majid says: “I split the rectangle in half.” Circle True or False. Circle equal or not equal.", svg=one("rect", size=180, cut=(V, -0.9), fill="#ddd0f0"), work=TF + EQ,
             a="False. The parts are not equal."),
    ],
    exit=[
        dict(wide=True, prompt="Draw a line to split the rectangle in half.", svg=one("rect", size=200, fill="#cfe3f7", write=True), a="a line through the middle"),
        dict(wide=True, prompt="Is the shape split in half? Circle Yes or No. Circle equal or not equal.", svg=one("square", size=140, cut=(H, 0.5), fill="#cdeac0"), work=YN + EQ, a="No. The parts are not equal."),
    ],
)
L["student_intro"] = "In this lesson we will split a whole into 2 equal parts. Each part is a half."

# ---------- Guide D (Y1 Sum B2 Step 2), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y1 · Summer · Block 2 · Step 2 · Find a half of an object or a shape"
L["guide_url"] = "https://drive.google.com/file/d/1gbBnnFgO3IAenbDOXEfjpp6roLr91NMS/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>To find a half, split the whole into 2 equal parts; a shape can be split in different ways if the parts are equal: “To find a half, I split the whole into 2 equal parts.”</p>
<div class="dnm"><b>Do not miss:</b> fold to check. If the 2 parts match, each part is a half. 2 parts that are not equal are not halves.</div>
<h4>Key model</h4><p>Paper shapes to fold, then draw one line on the fold (up and down, across or on a slant).</p>
<h4>Avoid</h4><p>The fraction symbol ½. Half of a group of objects (a later step). “The biggest piece.”</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: add, length, counting, compare.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Recognize a half (yesterday).</li><li>Equal or not equal parts.</li><li>Pick the shape that shows a half.</li></ul>
<div class="dnm"><b>Gate:</b> if “equal parts” is not secure, stay here. Run the instructional assistant pre-teach: fold and cut paper shapes and lay the parts on top of each other.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>half</b> = 1 of 2 equal parts</li><li><b>equal parts</b> = parts that are the same size</li><li><b>fold</b> = bend it so one part is on top of the other</li></ul>
<h4>Teacher words</h4><ul><li>“What is the whole? Now split it into 2 equal parts.”</li><li>“Fold it. Do the parts sit on top of each other?”</li><li>“Can you split it in half a different way?”</li></ul>
<h4>Routine</h4><p>Fold it, open it, say it (“2 equal parts”), draw the line. Choral, partner, on your own.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Name the whole.</li><li>Fold the shape; the parts match.</li><li>Draw one line on the fold.</li><li>Split a circle 3 ways: each is a half.</li></ol>
<h4>Watch for</h4><ul><li><b>Line not in the middle:</b> “Are the 2 parts equal? Fold and check.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>A draws a line. B folds a paper copy to check: “The parts match” or “The parts do not match.” Swap.</p>
<h4>Watch for</h4><ul><li><b>Colors both parts:</b> “A half is 1 part. Color 1 of the 2 parts.”</li><li><b>Only one right line:</b> “Show me another way. Is it still 2 equal parts?”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep paper shapes, scissors and a ruler on the tables. Read each question aloud.</p>
<h4>Skip if overloaded</h4><p>Protect: split one shape into 2 equal parts and check. Leave “3 different ways” and Majid (★★★) until one clean half is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>A line through the middle of the rectangle. Shows: makes a half.</li><li>No, not equal. Shows: judges by equal parts, not by 2 pieces.</li></ul>
<h4>Show call</h4><p>Show Majid's rectangle. Majid says: “I split it in half.” “True or false? How can we fix it?” (False. Draw the line in the middle so the parts are equal.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“To find a half, I split the whole into 2 equal parts.” “Each part is a half.” “It is split in half because the parts are equal.”</p><h4>Support</h4><p>Paper shapes to fold and a ruler for straight lines.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    tier2="Read every box aloud. Let students point first. Help: count on fingers; put a finger at the start of each line; count backwards on a number track.")
for p, g in zip(L["prereq"], [
    _gd(intro="In this problem we check if the circle is cut in half.",
        steps=["Look at the 2 parts.", "Are they the same size?", "Circle yes or no."], tools=[tool("circle")],
        point="A half is 1 of 2 equal parts.", say="“Are the 2 parts the same size?”", ell="Frame: “Yes. The parts are equal.”",
        tier2="Fold a paper circle on the line.", watch="Saying no because the line is up and down. Response: “Fold it. Do the parts match?”"),
    _gd(intro="In this problem we check if the 2 parts are equal.",
        steps=["Look at the big part.", "Look at the small part.", "Are they the same size? No."], tools=[tool("rectangle")],
        point="Equal means the same size.", say="“Is one part bigger?”", ell="Show “equal” with level hands.", tier2="Lay the 2 paper parts on top of each other.",
        watch="Saying yes because there are 2 parts. Response: “Is one part bigger?”",
        stuck="Gate: if equal parts is shaky, run the instructional assistant pre-teach (fold and cut paper shapes) first."),
    _gd(intro="In this problem we find the square that shows a half.",
        steps=["Look at square A.", "Look at square B.", "Circle the square with equal parts."], tools=[tool("square")],
        point="The shaded part and the white part must be equal.", say="“Is the shaded part the same size as the white part?”",
        ell="Point: “shaded”, “white”.", tier2="Forced choice: “A or B?”", watch="Circling A. Response: “Is the white part bigger?”"),
]): p["guide"] = g
L["learn_guide"] = _gd(intro="In this part we learn 3 words: half, equal parts, fold.",
                       point="To find a half, we make 2 equal parts. Folding proves the parts are equal: they sit on top of each other.",
                       ell="Pre-teach 3 words: half, equal parts, fold. Fold a paper shape as you say “fold”.",
                       student="“To find a half, I split the whole into 2 equal parts.” Rehearse: choral, partner, on your own.",
                       tier2="Model first: fold a paper shape before drawing any line. Keep the folded shape on show.")
for p, g in zip(L["ido"], [
    _gd(intro="In this problem we draw a line to split the shape in half.",
        steps=["Name the whole: a house shape.", "Fold it top to bottom: the parts match.", "Draw the line on the fold.", "Say: “2 equal parts. Each part is a half.”"],
        tools=[tool("pentagon")],
        point="A line through the middle makes 2 equal parts. The fold shows they match.", say="“To find a half, I split the whole into 2 equal parts.”",
        student="“Each part is a half.”", ell="Gesture: fold your hands together for “fold”.",
        tier2="Give a paper copy to fold, then draw on the fold.", watch="Drawing the line off the middle. Response: “Fold it. Do the parts match?”"),
    _gd(intro="In this problem we show a half in 3 different ways.",
        steps=["Draw a line up and down through the middle.", "Draw a line across through the middle.", "Draw a line on a slant through the middle.", "Each line makes 2 equal parts."],
        tools=[tool("circle")],
        point="There is more than 1 way to split a circle in half. Every line through the middle makes 2 equal parts.", say="“Can you split it in half a different way?”",
        student="“This is a half too.”", ell="Gesture: “up and down”, “across”, “slant”.", tier2="Fold 3 paper circles in 3 ways.",
        watch="Thinking only up and down is right. Response: “Fold it across. Do the parts match?”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="In this problem we split the book in half.",
        steps=["Find the middle of the book.", "Draw a line through the middle.", "Check: are the 2 parts equal?"], tools=[tool("rectangle")],
        point="Split through the middle to make 2 equal parts.", say="“Where is the middle?”", student="“I split the book into 2 equal parts.”",
        ell="Point and say “middle”.", tier2="Fold a paper rectangle first; draw on the fold.", watch="Drawing near the edge. Response: “Is one part bigger?”"),
    _gd(intro="In this problem we color half of the rectangle.",
        steps=["The dashed line makes 2 equal parts.", "A half is 1 part.", "Color 1 part."], tools=[tool("rectangle")],
        point="A half is 1 of the 2 equal parts.", say="“How many parts do we color for a half?”", student="“I colored 1 of 2 equal parts.”",
        ell="Hold up 1 finger: “1 part.”", tier2="Put a counter on the part to color first.", watch="Coloring both parts. Response: “A half is 1 part.”"),
    _gd(intro="In this problem we split the plus shape in half.",
        steps=["Fold it in your head up and down.", "Do the parts match? Yes.", "Draw the line on the fold."], tools=[tool("square")],
        point="Fold to find the line that makes 2 equal parts.", say="“Fold it. Do the parts match?”", student="“The parts match, so each part is a half.”",
        ell="Say “match” with 2 hands together.", tier2="Give a paper copy to fold.", watch="Line through one arm only. Response: “Are the 2 parts the same size?”"),
    _gd(intro="In this problem we draw the other half of the triangle.",
        steps=["The red line is the fold.", "Count the squares from the line to the corner.", "Count the same on the other side.", "Draw the matching half."],
        tools=[{"k": "grid", "cols": 8, "rows": 7}],
        point="2 halves make the whole. The other half is the same, on the other side of the fold.", say="“The other half is the same on the other side.”",
        student="“Now it is a whole triangle.”", ell="Frame: “I count ___ squares.”", tier2="Fold the paper on the red line and trace through.",
        watch="Drawing a different size. Response: “Count the squares from the line.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem we split the ball in half.",
        steps=["1. Find the middle.", "2. Draw 1 line through the middle.", "3. Check: 2 equal parts."], tools=[tool("circle")],
        point="Any line through the middle splits a circle in half.", ell="Frame: “I split the ball into 2 equal parts.”", tier2="Fold a paper circle first.",
        tell="“Go through the middle.”", watch="Line near the edge. Response: “Is one part bigger?”"),
    _gd(intro="In this problem we split the square in half.",
        steps=["1. Fold the square in your head.", "2. Draw the line on the fold.", "3. Check: 2 equal parts."], tools=[tool("square")],
        point="A square can be halved up and down, across or corner to corner.", ell="Point and say “middle”.", tier2="Give a paper square to fold.",
        tell="“Your line must make 2 equal parts.”", watch="Line not through the middle. Response: “Fold and check.”"),
    _gd(intro="In this problem we color half of the rectangle.",
        steps=["1. Look at the dashed line.", "2. Count the parts: 2.", "3. Color 1 part."], tools=[tool("rectangle")],
        point="A half is 1 of 2 equal parts.", ell="Hold up 1 finger: “color 1 part.”", tier2="Put a counter on 1 part first.",
        tell="“Color only 1 part.”", watch="Coloring both parts. Response: “How many parts make a half?”"),
    _gd(intro="In this problem we color half of the rectangle. The line is on a slant.",
        steps=["1. The slant line makes 2 equal parts.", "2. Color 1 part.", "3. Check: 1 part is colored, 1 part is white."], tools=[tool("rectangle")],
        point="★★ A slant line through the middle also makes 2 equal parts.", ell="Gesture “slant” with a flat hand.", tier2="Cut a paper copy on the line; lay one part on the other.",
        tell="“A slant line can make a half too.”", watch="Saying the parts are not equal. Response: “Turn one part around. Does it match?”"),
    _gd(intro="In this problem we split the heart in half.",
        steps=["1. Fold the heart in your head, top to bottom.", "2. The parts match.", "3. Draw the line down the middle."], tools=[tool("circle")],
        point="★★ Only some lines make 2 equal parts. Fold to find one.", ell="Frame: “The parts match.”", tier2="Give a paper heart to fold.",
        tell="“Fold it in your head first.”", watch="Line across the heart. Response: “Are the top and the bottom the same?”"),
    _gd(intro="In this problem we draw the other half of the shape.",
        steps=["1. The red line is the fold.", "2. Count the squares from the line to each corner.", "3. Mark the same corners on the other side.", "4. Join them with straight lines."],
        tools=[{"k": "grid", "cols": 8, "rows": 7}],
        point="★★ 2 halves make a whole. The other half matches on the other side.", ell="Frame: “I count ___ squares.”", tier2="Fold on the red line and trace through.",
        tell="“Count the squares. Both halves are the same.”", watch="Drawing the half too wide. Response: “Count the squares from the line.”"),
    _gd(intro="In this problem we show a half in 3 different ways.",
        steps=["1. Draw a line up and down.", "2. Draw a line across.", "3. Draw a line corner to corner.", "4. Check: each makes 2 equal parts."], tools=[tool("square")],
        point="★★★ A square can be split in half in many ways.", ell="Gesture: “up and down”, “across”, “corner to corner”.", tier2="Fold 3 paper squares in 3 ways.",
        tell="“Each square needs a different line.”", watch="The same line 3 times. Response: “Show me another way.”",
        reveals="Knows a half can look different. Skip if overloaded."),
    _gd(intro="In this problem we check Majid. Majid says the rectangle is split in half.",
        steps=["1. Look at the 2 parts.", "2. Are they the same size? No.", "3. Circle false. Circle not equal."], tools=[tool("rectangle")],
        point="★★★ 2 parts are halves only if they are equal.", ell="Teach “true” (thumbs up) and “false” (thumbs down).", tier2="Cut a paper rectangle like Majid did; lay one part on the other.",
        tell="“Check the parts are equal.”", watch="Circling true because there are 2 parts. Response: “Is one part bigger?”",
        reveals="Judges by equal parts, not by 2 pieces. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="In this problem we split the rectangle in half.",
        steps=["Find the middle.", "Draw 1 line through the middle."], tools=[tool("rectangle")],
        point="Make a half: 2 equal parts.", reveals="A line through the middle (any way). Makes a half.", ell="Read the task aloud once.", tier2="Read aloud; no other help.",
        watch="Line near the edge. Note it; do not correct during the exit ticket."),
    _gd(intro="In this problem we check if the shape is split in half.",
        steps=["Compare the 2 parts.", "Circle yes or no.", "Circle equal or not equal."], tools=[tool("square")],
        point="2 parts are halves only if they are equal.", reveals="No, not equal. Judges by equal parts.", ell="Read the task aloud once.",
        tier2="Read aloud; no other help.", watch="Circling yes because there are 2 parts. Note it for tomorrow."),
]): p["guide"] = g


# ---- 26 Nov (qw7): Visual / concrete support card on every problem, warm-up teacher wording and tools
def S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def add_support(L, cards):
    for sec, lst in cards.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            p["guide"] = str(p["guide"]) + _gd(support=s)


HALF = {"k": "fractionbar", "den": 2, "shaded": 1, "labelParts": False}
GRID = {"k": "grid", "cols": 8, "rows": 7}
FOLD = ["Cut out a paper copy.", "Fold it so the 2 parts sit on top of each other.", "Open it. Draw the line on the fold."]
add_support(L, {
    "prereq": [
        S(["Cut a paper circle on the line.", "Lay one part on top of the other.", "They match: yes, a half."], ["Color one part red, one part blue.", "Point: the same size."],
          "“The 2 parts match, so each part is a half.”", [tool("circle"), HALF]),
        S(["Cut a paper rectangle like the picture.", "Lay the small part on the big part.", "They do not match: not equal."], ["Draw the rectangle.", "Ring the bigger part."],
          "“One part is bigger, so the parts are not equal.”", [tool("rectangle"), {"k": "fractionbar", "den": 2}]),
        S(["Cut 2 paper squares like A and B.", "Fold each on its line.", "Only B matches: B shows a half."], ["Draw A and B.", "Ring the one where shaded and white are the same size."],
          "“A half has the shaded part and the white part the same size.”", [tool("square"), HALF]),
    ],
    "ido": [
        S(["Cut out a paper house shape.", "Fold it from the top corner down: the parts match.", "Open it. Draw the line on the fold."], ["Draw the house.", "Draw the line top to bottom. Color one half."],
          "“The fold makes 2 equal parts. Each part is a half.”", [tool("pentagon")]),
        S(["Cut out 3 paper circles.", "Fold one up and down, one across, one on a slant.", "Each fold goes through the middle."], ["Draw 3 circles.", "Draw a different line through the middle of each."],
          "“Every line through the middle makes 2 equal parts.”", [tool("circle"), HALF]),
    ],
    "wedo": [
        S(["Use a real book or a paper rectangle.", "Fold it in the middle.", "Open it. Draw the line on the fold."], ["Draw the book.", "Draw a line across the middle. Color one half."],
          "“Through the middle makes 2 equal parts.”", [tool("rectangle"), HALF]),
        S(["Cut a paper rectangle on the dashed line.", "Lay one part on the other: they match.", "Color just 1 part."], ["Draw the rectangle and its line.", "Color 1 part. Leave 1 part white."],
          "“A half is 1 of the 2 equal parts.”", [tool("rectangle"), HALF]),
        S(["Cut out a paper plus shape.", "Fold it up and down: the arms match.", "Open it. Draw the line on the fold."], ["Draw the plus shape.", "Draw the line down the middle. Color one half."],
          "“The fold makes 2 parts that match.”", [tool("square")]),
        S(["Fold the paper on the red line.", "Hold it to the window and trace the half.", "Open it: the whole triangle."], ["Count the squares from the line to the corner: 2 and a half.", "Count the same on the other side. Join the lines."],
          "“The other half is the same, on the other side of the line.”", [GRID, {"k": "shapes2d", "shape": "isosceles triangle", "show": ["symmetry"]}]),
    ],
    "youdo": [
        S(["Use a paper circle for the ball.", "Fold it through the middle.", "Open it. Draw the line on the fold."], ["Draw the ball.", "Draw a line through the middle. Color one half."],
          "“Any line through the middle makes 2 equal parts.”", [tool("circle"), HALF]),
        S(FOLD, ["Draw the square.", "Draw a line up and down the middle. Color one half."], "“The fold makes 2 equal parts.”", [tool("square"), HALF]),
        S(["Cut a paper rectangle on the dashed line.", "Lay one part on the other: they match.", "Color just 1 part."], ["Draw the rectangle and its line.", "Color 1 part."],
          "“A half is 1 of the 2 equal parts.”", [tool("rectangle"), HALF]),
        S(["Cut a paper rectangle corner to corner.", "Turn one triangle round. Lay it on the other: they match.", "Color 1 triangle."], ["Draw the rectangle and the slant line.", "Color 1 triangle."],
          "“A slant line through the middle also makes 2 equal parts.”", [tool("rectangle"), HALF]),
        S(["Cut out a paper heart.", "Fold it from the top dip to the point.", "Open it. Draw the line on the fold."], ["Draw the heart.", "Draw the line down the middle. Color one half."],
          "“Top to bottom the 2 parts match.”", [HALF]),
        S(["Fold the paper on the red line.", "Hold it to the window and trace the half.", "Open it: the whole shape."], ["Count the squares from the line to each corner.", "Count the same on the other side. Join the lines."],
          "“Both halves are the same. Count the squares.”", [GRID]),
        S(["Cut out 3 paper squares.", "Fold one up and down, one across, one corner to corner.", "Each fold makes 2 equal parts."], ["Draw 3 squares.", "Draw a different line in each. Color one half."],
          "“A square has many ways to make a half.”", [tool("square"), HALF]),
        S(["Cut a paper rectangle like Majid did.", "Lay one part on the other.", "They do not match: not a half."], ["Draw the rectangle.", "Ring the bigger part."],
          "“The parts are not equal, so Majid is wrong.”", [tool("rectangle"), {"k": "fractionbar", "den": 2}]),
    ],
    "exit": [
        S(FOLD, ["Draw the rectangle.", "Draw a line through the middle."], "“The fold makes 2 equal parts.”", [tool("rectangle"), HALF]),
        S(["Cut a paper square like the picture.", "Lay one part on the other.", "They do not match: not equal."], ["Draw the square.", "Ring the bigger part."],
          "“2 parts are halves only if they are equal.”", [tool("square"), {"k": "fractionbar", "den": 2}]),
    ],
})

L["warm4_guides"] = [
    _gd(intro="In this box we add 6 and 4.", steps=["Show 6 fingers.", "Put up 4 more.", "Count all: 10."],
        point="Adding puts 2 parts together: 6 and 4 make 10, a full ten frame.", ell="Frame: “6 plus 4 is equal to 10.”", tier2="Put 6 and 4 counters on a ten frame.",
        watch="Writing 2 (takes away). Response: “Plus means put together.”", tools=[{"k": "tenframe", "count": 10}, {"k": "fingers", "n": 10}],
        support=S(["Put 6 red counters on a ten frame.", "Add 4 yellow counters.", "The frame is full: 10."], ["Draw 6 dots and 4 dots.", "Count all: 10."],
                  "“6 and 4 fill the ten frame: 10.”", [{"k": "tenframe", "count": 10}, {"k": "partwhole", "whole": 10, "parts": [6, 4]}])),
    _gd(intro="In this box we find the longer line.", steps=["Look at the left ends: they line up.", "Look at the right ends.", "Circle the one that goes further."],
        point="When the ends line up, the longer line goes further at the other end.", ell="Frame: “The top line is longer.”",
        tier2="Lay 2 strips of paper side by side. Line up the ends.", watch="Choosing the lower one. Response: “Look at the ends.”",
        tools=[{"k": "unitmeasure", "mode": "length", "items": [{"name": "top line", "len": 10, "color": "red"}, {"name": "bottom line", "len": 6, "color": "blue"}], "unit": "cubes"}],
        support=S(["Cut 2 paper strips like the lines.", "Line up the left ends.", "Touch the end that sticks out: longer."], ["Draw 2 lines from one start line.", "Ring the one that goes further."],
                  "“Line up the ends. The longer one goes further.”", [{"k": "unitmeasure", "mode": "length", "items": [{"name": "top line", "len": 10, "color": "red"}, {"name": "bottom line", "len": 6, "color": "blue"}], "unit": "cubes", "units": True}])),
    _gd(intro="In this box we count backwards from 20.", steps=["Say 20, 19, 18.", "Say the next number back.", "Write 17."],
        point="Counting back, each number is 1 less: after 18 comes 17.", ell="Frame: “20, 19, 18, 17.”", tier2="Point back along a number track.",
        watch="Writing 19 or 81. Response: “Back means 1 less each time.”", tools=[{"k": "numbertrack", "from": 20, "to": 15, "hide": [17]}],
        support=S(["Build towers of 20, 19 and 18 cubes, or use a bead string.", "Take 1 off each time.", "18, then 1 less: 17."], ["Draw the track 20 to 15.", "Hop back 1 box each time."],
                  "“Counting back is 1 less each time.”", [{"k": "numbertrack", "from": 20, "to": 15, "hide": [17]}, {"k": "rekenrek", "beads": 20, "show": 18}])),
    _gd(intro="In this box we find the bigger number.", steps=["Read 6 and 9.", "Find them on a number track.", "9 comes later: circle 9."],
        point="On a number track the bigger number comes later. 9 is more than 6.", ell="Frame: “9 is bigger than 6.”", tier2="Build towers of 6 and 9. Which is taller?",
        watch="Circling 6. Response: “Bigger means more. Which tower is taller?”", tools=[{"k": "compare", "a": 6, "b": 9}],
        support=S(["Build a tower of 6 cubes and a tower of 9.", "Stand them side by side.", "The taller tower is 9: bigger."], ["Draw a track 0 to 10.", "Ring 6 and 9. 9 comes later."],
                  "“The bigger number has more: 9.”", [{"k": "compare", "a": 6, "b": 9}, {"k": "numbertrack", "from": 0, "to": 10}])),
]

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Kindergarten CCSS: Halves of shapes are Grade 1 (1.G.A.3)."

# ---------- best tools (27 Nov, handoff/team/BESTTOOLS.md, PK/K wave): the lesson's own model first (pre-loaded with ----------
# this problem's numbers), then the concrete or picture bridge, then another view. Planned keys show as "coming soon".
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "tenframe", "count": 10}, {"k": "dotcards", "n": 10, "layout": "frame"}, {"k": "rekenrek", "beads": 20, "show": 10}],
        [{"k": "unitmeasure", "mode": "length", "items": [{"name": "top line", "len": 10, "color": "red"}, {"name": "bottom line", "len": 6, "color": "blue"}], "unit": "cubes"}, {"k": "matchline", "a": 10, "b": 6, "kind_a": "apple", "kind_b": "apple", "mode": "lengths"}, {"k": "cube", "towers": [10, 6]}],
        [{"k": "numbertrack", "from": 20, "to": 15, "hide": [17]}, {"k": "numberline", "from": 15, "to": 20, "labels": "all", "marks": [{"at": 17, "show": "?", "answer": 17}]}, {"k": "numcards", "from": 15, "to": 20, "hide": [17]}],
        [{"k": "cube", "towers": [6, 9, 6]}, {"k": "numberline", "from": 0, "to": 10, "labels": "all", "marks": [6, 9, 6]}, {"k": "compare", "a": 6, "b": 9}],
    ],
    "prereq": [
        [{"k": "partition", "shape": "circle", "parts": 2}, {"k": "shapes2d", "shape": "circle", "show": ["symmetry"]}, {"k": "fractioncircles", "den": 2, "shaded": 1}],
        [{"k": "partition", "shape": "rectangle", "parts": 2, "unequal": True}, {"k": "shapes2d", "shape": "rectangle", "show": ["symmetry"]}, {"k": "paperfold", "shape": "strip", "parts": 2, "shade": 1}],
        [{"k": "partition", "shape": "square", "parts": 2}, {"k": "shapes2d", "shape": "square", "show": ["symmetry"]}, {"k": "paperfold", "shape": "square", "parts": 2, "shade": 1}],
    ],
    "ido": [
        [{"k": "partition", "shape": "pentagon", "parts": 2}, {"k": "shapes2d", "shape": "pentagon", "show": ["symmetry"]}, {"k": "fractionbar", "den": 2, "shaded": 1}],
        [{"k": "partition", "shape": "circle", "parts": 2, "ways": 3}, {"k": "shapes2d", "shape": "circle", "show": ["symmetry"]}, {"k": "fractioncircles", "den": 2, "shaded": 1}],
    ],
    "wedo": [
        [{"k": "partition", "shape": "rectangle", "parts": 2}, {"k": "shapes2d", "shape": "rectangle", "show": ["symmetry"]}, {"k": "paperfold", "shape": "strip", "parts": 2, "shade": 1}],
        [{"k": "partition", "shape": "rectangle", "parts": 2, "shade": 1}, {"k": "shapes2d", "shape": "rectangle", "show": ["symmetry"]}, {"k": "paperfold", "shape": "strip", "parts": 2, "shade": 1}],
        [{"k": "partition", "shape": "square", "parts": 2}, {"k": "shapes2d", "shape": "square", "show": ["symmetry"]}, {"k": "paperfold", "shape": "square", "parts": 2, "shade": 1}],
        [{"k": "symmetry", "line": "vertical", "complete": True}, {"k": "grid", "cols": 8, "rows": 7}, {"k": "paperfold", "shape": "square", "parts": 2}],
    ],
    "youdo": [
        [{"k": "partition", "shape": "circle", "parts": 2}, {"k": "shapes2d", "shape": "circle", "show": ["symmetry"]}, {"k": "fractioncircles", "den": 2, "shaded": 1}],
        [{"k": "partition", "shape": "square", "parts": 2}, {"k": "shapes2d", "shape": "square", "show": ["symmetry"]}, {"k": "paperfold", "shape": "square", "parts": 2, "shade": 1}],
        [{"k": "partition", "shape": "rectangle", "parts": 2, "shade": 1}, {"k": "shapes2d", "shape": "rectangle", "show": ["symmetry"]}, {"k": "paperfold", "shape": "strip", "parts": 2, "shade": 1}],
        [{"k": "partition", "shape": "rectangle", "parts": 2, "shade": 1}, {"k": "shapes2d", "shape": "rectangle", "show": ["symmetry"]}, {"k": "paperfold", "shape": "strip", "parts": 2, "shade": 1}],
        [{"k": "partition", "shape": "circle", "parts": 2}, {"k": "shapes2d", "shape": "circle", "show": ["symmetry"]}, {"k": "fractioncircles", "den": 2, "shaded": 1}],
        [{"k": "symmetry", "line": "vertical", "complete": True}, {"k": "grid", "cols": 8, "rows": 7}, {"k": "paperfold", "shape": "square", "parts": 2}],
        [{"k": "partition", "shape": "square", "parts": 2, "ways": 3}, {"k": "shapes2d", "shape": "square", "show": ["symmetry"]}, {"k": "paperfold", "shape": "square", "parts": 2, "shade": 1}],
        [{"k": "partition", "shape": "rectangle", "parts": 2, "unequal": True}, {"k": "shapes2d", "shape": "rectangle", "show": ["symmetry"]}, {"k": "paperfold", "shape": "strip", "parts": 2, "shade": 1}],
    ],
    "exit": [
        [{"k": "partition", "shape": "rectangle", "parts": 2}, {"k": "shapes2d", "shape": "rectangle", "show": ["symmetry"]}, {"k": "paperfold", "shape": "strip", "parts": 2, "shade": 1}],
        [{"k": "partition", "shape": "square", "parts": 2, "unequal": True}, {"k": "shapes2d", "shape": "square", "show": ["symmetry"]}, {"k": "paperfold", "shape": "square", "parts": 2, "shade": 1}],
    ],
})
# support card: (concrete_tool = the virtual twin of the hands-on materials, visual_tool = the picture way)
set_support_tools(L, {
    "warm": [
        ({"k": "tenframe", "count": 6}, {"k": "dotcards", "n": 6, "layout": "line", "parts": [6, 4]}),
        ({"k": "bundles", "tens": 0, "ones": 2}, {"k": "unitmeasure", "mode": "length", "items": [{"name": "top line", "len": 10, "color": "red"}, {"name": "bottom line", "len": 6, "color": "blue"}], "unit": "cubes"}),
        ({"k": "rekenrek", "beads": 20, "show": 18}, {"k": "numbertrack", "from": 20, "to": 15}),
        ({"k": "cube", "n": 6}, {"k": "numbertrack", "from": 0, "to": 10, "marker": 6}),
    ],
    "prereq": [
        ({"k": "partition", "shape": "circle", "parts": 2}, {"k": "shapes2d", "shape": "circle", "show": ["symmetry"]}),
        ({"k": "partition", "shape": "rectangle", "parts": 2, "unequal": True}, {"k": "shapes2d", "shape": "rectangle", "show": ["symmetry"]}),
        ({"k": "partition", "shape": "square", "parts": 2}, {"k": "shapes2d", "shape": "square", "show": ["symmetry"]}),
    ],
    "ido": [
        ({"k": "partition", "shape": "pentagon", "parts": 2}, {"k": "shapes2d", "shape": "pentagon", "show": ["symmetry"]}),
        ({"k": "partition", "shape": "circle", "parts": 2, "ways": 3}, {"k": "shapes2d", "shape": "circle", "show": ["symmetry"]}),
    ],
    "wedo": [
        ({"k": "partition", "shape": "rectangle", "parts": 2}, {"k": "shapes2d", "shape": "rectangle", "show": ["symmetry"]}),
        ({"k": "partition", "shape": "rectangle", "parts": 2, "shade": 1}, {"k": "shapes2d", "shape": "rectangle", "show": ["symmetry"]}),
        ({"k": "partition", "shape": "square", "parts": 2}, {"k": "shapes2d", "shape": "square", "show": ["symmetry"]}),
        ({"k": "paperfold", "shape": "square", "parts": 2}, {"k": "symmetry", "line": "vertical", "complete": True}),
    ],
    "youdo": [
        ({"k": "partition", "shape": "circle", "parts": 2}, {"k": "shapes2d", "shape": "circle", "show": ["symmetry"]}),
        ({"k": "partition", "shape": "square", "parts": 2}, {"k": "shapes2d", "shape": "square", "show": ["symmetry"]}),
        ({"k": "partition", "shape": "rectangle", "parts": 2, "shade": 1}, {"k": "shapes2d", "shape": "rectangle", "show": ["symmetry"]}),
        ({"k": "turns", "start": "up", "turn": "quarter", "dir": "clockwise"}, {"k": "shapes2d", "shape": "rectangle", "show": ["symmetry"]}),
        ({"k": "partition", "shape": "circle", "parts": 2}, {"k": "shapes2d", "shape": "circle", "show": ["symmetry"]}),
        ({"k": "paperfold", "shape": "square", "parts": 2}, {"k": "symmetry", "line": "vertical", "complete": True}),
        ({"k": "partition", "shape": "square", "parts": 2, "ways": 3}, {"k": "shapes2d", "shape": "square", "show": ["symmetry"]}),
        ({"k": "partition", "shape": "rectangle", "parts": 2, "unequal": True}, {"k": "shapes2d", "shape": "rectangle", "show": ["symmetry"]}),
    ],
    "exit": [
        ({"k": "partition", "shape": "rectangle", "parts": 2}, {"k": "shapes2d", "shape": "rectangle", "show": ["symmetry"]}),
        ({"k": "partition", "shape": "square", "parts": 2, "unequal": True}, {"k": "shapes2d", "shape": "square", "show": ["symmetry"]}),
    ],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 (fingers or the 10 card): 10', tool={'k': 'tenframe', 'count': 10}),
        dict(mode='point', prompt='Point to the longer line.', at='top', correct_when='Points to the top line', tool={'k': 'unitmeasure', 'mode': 'length', 'items': [{'name': 'top line', 'len': 10, 'color': 'red'}, {'name': 'bottom line', 'len': 6, 'color': 'blue'}], 'unit': 'cubes'}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[16, 17, 18], answer=17, correct_when='Shows the 17 card: 17', tool={'k': 'numbertrack', 'from': 20, 'to': 15, 'hide': [17]}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[6, 9], answer=9, correct_when='Points to or taps 9: 9', tool={'k': 'cube', 'towers': [6, 9, 6]}),
    ],
    "prereq": [
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is the circle cut in half?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes (card or thumb up): Yes', tool={'k': 'partition', 'shape': 'circle', 'parts': 2}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: are the 2 parts equal?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): No', tool={'k': 'partition', 'shape': 'rectangle', 'parts': 2, 'unequal': True}),
        dict(mode='point', prompt='Point to the square that shows a half.', at=2, correct_when='Points to B', tool={'k': 'partition', 'shape': 'square', 'parts': 2}),
    ],
    "ido": [
        dict(mode='build', prompt='Use paper to show a line to split the shape in half.', correct_when='Builds it: a line from the top corner straight down to the middle of the bottom', tool={'k': 'partition', 'shape': 'pentagon', 'parts': 2}),
        dict(mode='build', prompt='Use paper to show a half in 3 different ways.', correct_when='Builds it: any 3 lines through the middle: up and down, across, on a slant', tool={'k': 'partition', 'shape': 'circle', 'parts': 2, 'ways': 3}),
    ],
    "wedo": [
        dict(mode='build', prompt='Use paper to show a line to split the book in half.', correct_when='Builds it: a line across the middle (or up and down the middle)', tool={'k': 'partition', 'shape': 'rectangle', 'parts': 2}),
        dict(mode='build', prompt='Use paper to show half of the rectangle.', correct_when='Builds it: color one of the 2 parts', tool={'k': 'partition', 'shape': 'rectangle', 'parts': 2, 'shade': 1}),
        dict(mode='build', prompt='Use paper to show a line to split the shape in half.', correct_when='Builds it: a line across the middle or up and down the middle', tool={'k': 'partition', 'shape': 'square', 'parts': 2}),
        dict(mode='build', prompt='Use counters to show the other half of the triangle.', correct_when='Builds it: a matching half on the right: the corner at (6, 6)', tool={'k': 'grid', 'cols': 8, 'rows': 7}),
    ],
    "youdo": [
        dict(mode='build', prompt='Use paper to show a line to split the ball in half.', correct_when='Builds it: any line through the middle', tool={'k': 'partition', 'shape': 'circle', 'parts': 2}),
        dict(mode='build', prompt='Use paper to show a line to split the square in half.', correct_when='Builds it: a line through the middle: up and down, across or corner to corner', tool={'k': 'partition', 'shape': 'square', 'parts': 2}),
        dict(mode='build', prompt='Use paper to show half of the rectangle.', correct_when='Builds it: color one of the 2 parts', tool={'k': 'partition', 'shape': 'rectangle', 'parts': 2, 'shade': 1}),
        dict(mode='build', prompt='Use paper to show half of the rectangle.', correct_when='Builds it: color one of the 2 triangles', tool={'k': 'partition', 'shape': 'rectangle', 'parts': 2, 'shade': 1}),
        dict(mode='build', prompt='Use paper to show a line to split the shape in half.', correct_when='Builds it: a line from the top dip straight down to the point', tool={'k': 'partition', 'shape': 'circle', 'parts': 2}),
        dict(mode='build', prompt='Use counters to show the other half of the shape.', correct_when='Builds it: a matching half on the right', tool={'k': 'grid', 'cols': 8, 'rows': 7}),
        dict(mode='build', prompt='Use paper to show a half in 3 different ways.', correct_when='Builds it: for example: up and down, across, corner to corner', tool={'k': 'partition', 'shape': 'square', 'parts': 2, 'ways': 3}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Majid right?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): False. The parts are not equal.', tool={'k': 'partition', 'shape': 'rectangle', 'parts': 2, 'unequal': True}),
    ],
    "exit": [
        dict(mode='build', prompt='Use paper to show a line to split the rectangle in half.', correct_when='Builds it: a line through the middle', tool={'k': 'partition', 'shape': 'rectangle', 'parts': 2}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is the shape split in half?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): No. The parts are not equal.', tool={'k': 'partition', 'shape': 'square', 'parts': 2, 'unequal': True}),
    ],
})
