"""Kindergarten · Sort 2D shapes.
Sources: WRM Year 1 Autumn Block 3 Step 4 teaching slides, worksheet, TA pre-teach, answers, true or false and its
Guide D teaching guide (Curriculum Hub). Pictures are redrawn as clean svg: lettered shapes above two labeled
sorting hoops (students write the letters in the hoops), and hoops already filled to read or check."""
import svg
from lessons import _gd
from defs._cc_b1 import w4, fr, big, vis, choices, dotgrid
from defs._k_w09 import trk
from defs.k_number_bonds_to_10 import wlines
from defs._g1_shapes import pics, hoops, pic, SQUARE, TRI, RECT, THIN, HOUSE, TRI_R, SCALENE
from defs.k_recognise_and_name_2d_shapes import mh, row, one, sh, DIA, TRI_D, SQ_T, RECT_T, TF, YN

RED, BLUE, YEL = "#e23b3b", "#2f74d6", "#f5c518"   # picture fixes (4 Dec): clearly red, blue and yellow when the rule is color


def sortpic(items, labels, mm=56, wide=False, stacked=False):
    """lettered shapes on top, two labeled hoops under them; students write the letters in the hoops.
    Half-width cells: 3 shapes a row and narrow hoops, so the picture stays big; wide: 1 row of shapes."""
    n = len(items)
    if stacked:   # exit ticket (it grows into its half page): 1 row of shapes above wide hoops
        top = pics(items, size=96, per=n, letters=True, box=None, write=False, gap=60)
        s = svg.stack(top, hoops(labels, w=300, h=170, gap=60, write=False), gap=10)
        return mh(s, mm).replace('<svg ', '<svg data-write="1" ', 1)
    if wide:   # shapes on the left (3 a row), hoops on the right: big shapes in a full-width cell
        top = pics(items, size=100, per=3 if n > 3 else 2, letters=True, box=None, write=False, gap=46)
        hp_ = hoops(labels, w=230, h=250, gap=26, write=False)
        s = svg.side_by_side(top, hp_, gap=30)
        return mh(s, mm).replace('<svg ', '<svg data-write="1" ', 1)
    else:
        top = pics(items, size=78, per=3 if n > 3 else n, letters=True, box=None, write=False, gap=44)
        hp_ = hoops(labels, w=196, h=150, gap=18, write=False)
    s = svg.stack(top, hp_, gap=10)
    return mh(s, mm).replace('<svg ', '<svg data-write="1" ', 1)


def hp(labels, groups, mm=34, write=False):
    """sorting hoops with shapes already in them."""
    return mh(hoops(labels, groups, w=230, h=160, size=58, write=write), mm)


W4, WARM = w4([
    dict(q=big("5 − 1 ="), a="4", slide="5 − 1 = ___", strand="Subtract", when="fluency", calc=True),
    dict(q=f'Circle the <b>shorter</b> line.{vis(wlines(200, 110))}', a="the bottom line", slide="Circle the shorter line.", strand="Length", when="last term"),
    dict(q=f'Write the number <b>after</b> 29.{vis(trk([28, 29, None], cell=62, h=58, fs=27))}', a="30", slide="Write the number after 29: 28, 29, ___", strand="Number", when="last month"),
    dict(q=f'Count backwards.{vis(trk([50, 49, 48, None], cell=62, h=58, fs=27))}', a="47", slide="Count backwards: 50, 49, 48, ___", strand="Counting", when="last week"),
])

L = dict(
    id="K_Sort_2D_shapes", warm_h=30, check_h=46,
    tools=["shapes2d", "counters", "grid"],
    grade="Kindergarten",
    title="Sort 2D shapes",
    ican="I can sort 2D shapes into groups and say my rule.",
    ccss="K.G.A.2, K.G.B.4",
    wrm="WRM Year 1 · Autumn Block 3 · Step 4",
    warm_domains=["Subtract", "Length", "Number", "Counting"],
    warm4=W4, warm=WARM,
    prereq=[
        dict(q=f'Circle the <b>triangle</b>.{vis(pics([(SQUARE, "blue"), (TRI, "pink"), ("circle", "yellow")], size=84, per=3, letters=False, write=False, gap=26))}',
             a="the triangle (middle)", slide="Circle the triangle."),
        dict(q=f'Count the sides.{vis(pic((RECT, "green"), 90, write=False))}{big("{B}")}', a="4", slide="How many sides does this shape have?"),
        dict(q=f'Circle Yes or No. Is it still a square?{vis(pic((DIA, "yellow"), 66, write=False))}{YN}', a="Yes", slide="This square is turned. Is it still a square?"),
    ],
    intro=dict(
        vocab=[("sort", "put things into groups"), ("side", "a straight edge of a shape"), ("rule", "how we choose the group")],
        svg=hp(["3 sides", "4 sides"], [[(TRI, "pink"), (TRI_R, "yellow")], [(SQUARE, "green"), (RECT, "blue")]]),
        rule="Choose 1 rule. Check every shape. Put it in the group that fits.",
        stem="I sorted the shapes by ___.",
    ),
    ido=[
        dict(wide=True, prompt="Sort the shapes by color. Write the letters.", svg=sortpic([(SQUARE, RED), (TRI, BLUE), ("circle", RED), (RECT, BLUE)], ["red", "blue"], wide=True),
             a="red: A, C · blue: B, D",
             notes="SAY: “Our rule is color.” Point to A. ASK: “Red or blue?” Write A in the red hoop. SAY: “I sorted the shapes by color.”"),
        dict(wide=True, prompt="Sort the shapes. Write the letters.", svg=sortpic([("circle", "green"), (SQ_T, "purple"), (SQUARE, "orange"), ("circle", "pink"), (TRI, "yellow")], ["circles", "squares"], wide=True),
             a="circles: A, D · squares: B, C · E is in no group",
             notes="THINK ALOUD: “B is turned. 4 sides, all the same. It is still a square.” ASK: “Where does E go?” (Nowhere: it is a triangle.)"),
    ],
    wedo=[
        dict(prompt="Circle how the shapes are sorted.", svg=hp([None, None], [[(TRI, "orange"), (TRI_R, "blue"), (TRI_D, "green")], [(SQUARE, "pink"), (DIA, "yellow"), (SQ_T, "blue")]]),
             work=choices(["by color", "by shape"]), a="by shape (triangles and squares)",
             notes="ASK: “What is the same in this group?” Count the sides: 3, 3, 3. Then 4, 4, 4. SAY: “I sorted the shapes by shape.”"),
        dict(wide=True, prompt="Sort by sides. Write the letters.", svg=sortpic([(TRI, "pink"), (RECT, "blue"), (DIA, "yellow"), (SCALENE, "green"), (SQUARE, "purple")], ["3 sides", "4 sides"], wide=True),
             a="3 sides: A, D · 4 sides: B, C, E",
             notes="Partners: A counts the sides, B writes the letter. ASK: “Do squares and rectangles go together now?” (Yes: all have 4 sides.)"),
        dict(prompt="Ahmed sorted these. Circle the mistake.", svg=hp(["triangles", "squares"], [[(TRI, "yellow"), (TRI_R, "yellow")], [(SQUARE, "yellow"), (RECT, "yellow"), (SQ_T, "yellow")]], write=True),
             a="the rectangle in the squares group",
             notes="ASK: “Are all 4 sides the same?” Check each shape in the squares hoop. The long shape has 2 long and 2 short sides: a rectangle."),
        dict(prompt="These shapes are sorted a new way. Circle how.", svg=hp([None, None], [[(TRI, RED), (SQUARE, RED), ("circle", RED)], [(TRI, BLUE), (RECT, BLUE), ("circle", BLUE)]]),
             work=choices(["by color", "by shape"]), a="by color (red and blue)",
             notes="ASK: “Is every shape in this group the same shape?” (No.) “The same color?” (Yes.) SAY: “We can sort in more than 1 way.”"),
    ],
    youdo=[
        dict(stars=1, prompt="Circle the label for this group.", svg=hp(["?"], [[(TRI, "pink"), (TRI_R, "blue"), (TRI_D, "yellow"), (SCALENE, "green")]], mm=30),
             work=choices(["triangles", "circles"]), a="triangles"),
        dict(stars=1, prompt="Circle the label for this group.", svg=hp(["?"], [[("circle", "pink"), ("circle", "blue"), ("circle", "yellow"), ("circle", "green")]], mm=30),
             work=choices(["squares", "circles"]), a="circles"),
        dict(wide=True, stars=1, prompt="Sort the shapes. Write the letters.", svg=sortpic([(TRI, "blue"), ("circle", "pink"), ("circle", "yellow"), (TRI_R, "green")], ["triangles", "circles"], wide=True),
             a="triangles: A, D · circles: B, C"),
        dict(stars=2, prompt="Circle how the shapes are sorted.", svg=hp([None, None], [[(SQUARE, YEL), (TRI, YEL), ("circle", YEL)], [(RECT, RED), (TRI_R, RED), (SQ_T, RED)]]),
             work=choices(["by color", "by shape"]), a="by color (yellow and red)"),
        dict(wide=True, stars=2, prompt="Sort by sides. Write the letters.", svg=sortpic([(SQ_T, "blue"), (TRI, "yellow"), (THIN, "pink"), (TRI_D, "green"), (RECT, "purple")], ["3 sides", "4 sides"], wide=True),
             a="3 sides: B, D · 4 sides: A, C, E"),
        dict(wide=True, stars=2, prompt="Sort the shapes. Write the letters.", svg=sortpic([(TRI, "pink"), (HOUSE, "green"), (SQUARE, "blue"), (TRI_R, "yellow")], ["triangles", "not triangles"], wide=True),
             a="triangles: A, D · not triangles: B, C"),
        dict(stars=3, prompt="Majid sorted these. Is Majid correct? Circle Yes or No.", svg=hp(["triangles", "not triangles"], [[(TRI, "blue"), (TRI_D, "pink")], [(TRI_R, "green"), (SCALENE, "yellow")]]),
             work=YN + fr("The shapes in both groups have {S} sides."), a="No. All the shapes have 3 sides. They are all triangles."),
        dict(stars=3, prompt="Draw a shape that is not a triangle.", svg=dotgrid(6, 4, 40), a="any shape without 3 sides, for example a square"),
    ],
    exit=[
        dict(wide=True, prompt="Sort the shapes. Write the letters.", svg=sortpic([(TRI, "blue"), (DIA, "pink"), (SQUARE, "yellow"), (TRI_R, "green"), (SQ_T, "orange")], ["triangles", "squares"], stacked=True),
             a="triangles: A, D · squares: B, C, E"),
        dict(wide=True, prompt="Circle the label for this group.", svg=hp(["?"], [[(DIA, "green"), (SQUARE, "pink"), (SQ_T, "yellow")]], mm=30), work=choices(["squares", "triangles"]),
             a="squares (some are turned: 4 sides, all the same)"),
    ],
)
L["student_intro"] = "In this lesson we will sort 2D shapes into groups. We will say our rule."

# ---------- Guide D (Y1 Aut B3 Step 4), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y1 · Autumn · Block 3 · Step 4 · Sort 2-D shapes"
L["guide_url"] = "https://drive.google.com/file/d/1jG6etGB0u88a0YW9m1gPh1VsK_FR6OlU/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>We sort shapes into groups by 1 rule (color, shape or number of sides), then say the rule: “I sorted the shapes by ___.”</p>
<div class="dnm"><b>Do not miss:</b> a turned square still goes with the squares. The same shapes can be sorted in more than 1 right way.</div>
<h4>Key model</h4><p>Real shape tiles dropped into 2 hoops with a label card on each. The rule stays visible.</p>
<h4>Avoid</h4><p>Saying color sorting is wrong: it is a real rule. The words vertex and polygon (later).</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: subtract, length, number, counting.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Name a triangle.</li><li>Count the sides of a rectangle: 4.</li><li>A turned square is still a square.</li></ul>
<div class="dnm"><b>Gate:</b> if a student cannot name and count the sides of a triangle and a square, run the instructional assistant pre-teach (odd one out) first.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>sort</b> = put things into groups</li><li><b>side</b> = a straight edge of a shape</li><li><b>rule</b> = how we choose the group</li></ul>
<h4>Teacher words</h4><ul><li>“How have these shapes been sorted?”</li><li>“What is the same about this group?”</li><li>“Can you sort them a different way?”</li></ul>
<h4>Routine</h4><p>See it, touch it, say it, sort it. Choral, partner, alone.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Sort by color: an easy first rule.</li><li>Sort the same kind of task by shape: circles and squares. A turned square is a square. One shape fits no group.</li></ol>
<h4>Watch for</h4><ul><li><b>Puts the triangle in a hoop anyway:</b> “Is it a circle? Is it a square? Then it stays out.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>A sorts 4 tiles into 2 hoops. B guesses the rule: “You sorted by ___.” Swap.</p>
<h4>Watch for</h4><ul><li><b>Sorts by color when the rule is shape:</b> “What is our rule this time? Count the sides.”</li><li><b>A rectangle in the squares group:</b> “Are all 4 sides the same?”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep shape tiles and 2 paper hoops on the tables. Read each question aloud.</p>
<h4>Skip if overloaded</h4><p>Protect: sort by 1 rule and say it. Leave Majid and the drawing until single-rule sorting is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>Triangles A, D; squares B, C, E. Shows: sorts by shape in any turn.</li><li>Squares (some turned). Shows: turning does not change a shape.</li></ul>
<h4>Show call</h4><p>Two hoops: squares (2 squares) and triangles (a turned square and a triangle). “Sorted right? True or false? How do you know?” (False: the turned shape has 4 sides, all the same.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stem</h4><p>“I sorted the shapes by ___.” “These shapes go together because ___.”</p><h4>Support</h4><p>Shape tiles, 2 hoops and label cards, a feely bag.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    tier2="Read every box aloud. Help: fingers for 5 − 1; lay cubes along each line; find 29 on a number track; count back on a track.")
for p, g in zip(L["prereq"], [
    _gd(intro="In this problem we find the triangle.", steps=["Look at each shape.", "Count the sides: 3 is a triangle.", "Circle it."], tools=[sh("square", "triangle", "circle")],
        point="Name a triangle by its 3 sides.", say="“Which one has 3 sides?”", ell="Point and name: square, triangle, circle.", tier2="Hold a real triangle tile next to the picture.",
        watch="Circling the square. Response: “Count the sides. A triangle has 3.”",
        stuck="Gate: if naming is shaky, run the instructional assistant pre-teach first."),
    _gd(intro="In this problem we count the sides of a rectangle.", steps=["Trace each side with a finger.", "Count: 1, 2, 3, 4.", "Write 4."], tools=[sh("rectangle")],
        point="Count sides.", say="“Go around once.”", ell="Gesture: slide a finger along a side for “side”.", tier2="Put a counter on each side.",
        watch="Writing 2 (only the long sides). Response: “Count the short sides too.”"),
    _gd(intro="In this problem we look at a turned square.", steps=["Count the sides: 4.", "Are they all the same? Yes.", "Circle Yes."], tools=[{"k": "shapes2d", "shapes": [{"name": "square", "rotate": 45}], "show": ["sides"]}],
        point="Turning does not change a shape.", say="“Is it still a square if I turn it?”", ell="Gesture: turn your hand for “turned”.", tier2="Turn a real square tile on its corner and back.",
        watch="Saying “a diamond”. Response: “Turn it back. 4 sides, all the same: a square.”"),
]): p["guide"] = g
L["learn_guide"] = _gd(intro="In this part we learn 3 words: sort, side and rule.", point="Shapes in a group are the same in one way: the rule. We choose the rule.",
                       ell="Pre-teach 3 words: sort, side, rule. Say “group” for the shapes in 1 hoop. Drop real tiles into 2 hoops as you say them.",
                       student="“I sorted the shapes by ___.” Rehearse: choral, partner, on your own.",
                       tier2="Real tiles and 2 hoops first. Keep the label card on each hoop.")
for p, g in zip(L["ido"], [
    _gd(intro="In this problem we sort shapes by color.", steps=["Our rule is color.", "Look at A: red. Write A in the red hoop.", "Do B, C and D.", "Say: “I sorted the shapes by color.”"],
        tools=[sh("square", "triangle", "circle", "rectangle", show=())],
        point="A rule tells us where each shape goes. Color is a real rule.", say="“Red or blue?”", student="“I sorted the shapes by color.”",
        ell="Point to each hoop label; read red, blue.", tier2="Sort real colored tiles into 2 hoops first.", watch="Writing a letter in both hoops. Response: “Each shape goes in 1 group.”"),
    _gd(intro="In this problem we sort shapes into circles and squares.", steps=["Look at each shape. Name it.", "Circles: A, D. Squares: B, C.", "E is a triangle: no group."],
        tools=[sh("circle", "square", "triangle")],
        point="We sort by shape name. A turned square is still a square because it has 4 sides, all the same.", say="“B is turned. Count the sides.”", student="“B is a square. It is turned.”",
        ell="Frame: “A is a ___. It goes in ___.”", tier2="Turn a square tile to match B.", watch="Leaving B out. Response: “Turn it back. Still a square?”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="In this problem we find the rule for the groups.", steps=["Look at group 1. Count the sides: 3, 3, 3.", "Look at group 2: 4, 4, 4.", "The colors are mixed. Circle by shape."],
        tools=[sh("triangle", "square")],
        point="Find the rule: what is the same in each group.", say="“What is the same about this group?”", student="“They are sorted by shape.”",
        ell="Frame: “These shapes are all ___.”", tier2="Forced choice: “Same color or same shape?”", watch="Circling by color. Response: “Is every shape in this group the same color?”"),
    _gd(intro="In this problem we sort by the number of sides.", steps=["Count the sides of each shape.", "3 sides: A, D. 4 sides: B, C, E.", "Write each letter in its hoop."],
        tools=[sh("triangle", "square", "rectangle")],
        point="Sides can be the rule. Squares and rectangles go together: both have 4 sides.", say="“Count the sides. Which group?”", student="“B has 4 sides. It goes here.”",
        ell="Partners count aloud together.", tier2="Put a counter on each side.", watch="Keeping the rectangle out of “4 sides”. Response: “Count. How many sides?”"),
    _gd(intro="In this problem we check Ahmed's groups.", steps=["Check each shape in the squares group.", "Are all 4 sides the same?", "The long shape: no. Circle it."],
        tools=[sh("square", "rectangle")],
        point="Check every shape against the rule.", say="“Are all 4 sides the same?”", student="“The rectangle is not a square.”",
        ell="Frame: “This is not a ___. It is a ___.”", tier2="Lay 4 equal sticks on each shape.", watch="Circling the turned square. Response: “Turn it. 4 sides, all the same?”"),
    _gd(intro="In this problem we see a new way to sort.", steps=["Look at group 1. Same shape? No.", "Same color? Yes: red.", "Circle by color."],
        tools=[sh("triangle", "square", "circle", show=())],
        point="The same shapes can be sorted in more than 1 right way.", say="“Is every shape the same shape? The same color?”", student="“They are sorted by color.”",
        ell="Frame: “I sorted the shapes by ___.”", tier2="Sort the same 6 tiles 2 ways with real hoops.", watch="Saying it is wrong. Response: “Color is a rule too.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem we name a group of shapes.", steps=["Count the sides of each shape: 3.", "They are all triangles.", "Circle triangles."], tools=[sh("triangle")],
        point="A label names the rule.", ell="Read both labels with the class.", tier2="Count the sides of 1 shape with a finger.", tell="“Some are turned. Count the sides.”",
        watch="Circling circles. Response: “Are they round?”"),
    _gd(intro="In this problem we name a group of shapes.", steps=["Look at each shape.", "Round all the way: circles.", "Circle circles."], tools=[sh("circle")],
        point="A label names the rule.", ell="Read both labels with the class.", tier2="Trace one shape with a finger.", tell="“Do they have corners?”",
        watch="Circling squares. Response: “Count the corners. 0.”"),
    _gd(intro="In this problem we sort triangles and circles.", steps=["Name each shape.", "Write A and D in triangles.", "Write B and C in circles."], tools=[sh("triangle", "circle")],
        point="Sort by shape name.", ell="Frame: “A is a ___.”", tier2="Sort real tiles first.", tell="“Each letter goes in 1 hoop.”",
        watch="Putting D with the circles. Response: “Count its sides.”"),
    _gd(intro="In this problem we find the rule for the groups.", steps=["Look at group 1: different shapes.", "Look at the color: all yellow.", "Circle by color."], tools=[sh("square", "triangle", "circle", show=())],
        point="★★ Find a color rule.", ell="Frame: “They are all ___.”", tier2="Forced choice: “Same color or same shape?”", tell="“Look for what is the same in a group.”",
        watch="Circling by shape. Response: “Is every shape in this group the same shape?”"),
    _gd(intro="In this problem we sort by the number of sides.", steps=["Count the sides of each shape.", "3 sides: B, D.", "4 sides: A, C, E."], tools=[sh("triangle", "square", "rectangle")],
        point="★★ Sort by sides; turned shapes too.", ell="Count aloud with a partner.", tier2="Put a counter on each side.", tell="“Long or thin, turned or not: count the sides.”",
        watch="Putting the thin rectangle with 3 sides. Response: “Count again: 4.”"),
    _gd(intro="In this problem we sort triangles and not triangles.", steps=["Count the sides of each shape.", "3 sides: A, D.", "Not 3 sides: B, C."], tools=[sh("triangle", "pentagon", "square")],
        point="★★ Count, do not guess.", ell="Teach “not” with a head shake.", tier2="Put a counter on each side.", tell="“Look out for the house. Count its sides.”",
        watch="Putting the house with triangles. Response: “Count: 5 sides.”"),
    _gd(intro="In this problem we check Majid's groups.", steps=["Count the sides of each shape.", "All have 3 sides.", "Circle No. Write 3."], tools=[sh("triangle")],
        point="★★★ Every shape is a triangle, so the not triangles group is wrong.", ell="Frame: “No. They all have 3 sides.”", tier2="Count the sides of each shape with counters.",
        tell="“Check every shape against the label.”", watch="Saying yes because the shapes look different. Response: “Count the sides.”", reveals="Checks a sort against its rule. Skip if overloaded."),
    _gd(intro="In this problem we draw a shape that is not a triangle.", steps=["Choose a shape: a square.", "Join the dots: 4 straight sides.", "Check: not 3 sides."], tools=[{"k": "dots"}, sh("square", "rectangle")],
        point="★★★ Any shape without 3 sides is not a triangle.", ell="Frame: “My shape has ___ sides.”", tier2="Give dashed lines to draw over.",
        tell="“Count your sides. Not 3.”", watch="Drawing a triangle. Response: “How many sides? A triangle has 3.”", reveals="Uses the rule to make a shape. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="In this problem we sort triangles and squares.", steps=["Count the sides of each shape.", "Triangles: A, D.", "Squares: B, C, E."], tools=[sh("triangle", "square")],
        point="Sort by shape in any turn.", reveals="Triangles A, D; squares B, C, E. Students who leave out B or E think turning changes a shape.", ell="Read the task aloud once.",
        tier2="Read aloud; no other help.", watch="Leaving out the turned squares. Note it; do not correct during the exit ticket."),
    _gd(intro="In this problem we name a group of squares. Some are turned.", steps=["Count the sides of each shape: 4.", "Are all 4 sides the same? Yes.", "Circle squares."], tools=[{"k": "shapes2d", "shapes": [{"name": "square", "rotate": 45}], "show": ["sides"]}],
        point="Turning does not change a shape, so the turned squares belong in the squares group.", reveals="squares. Knows a turned square is still a square.", ell="Read the task aloud once.",
        tier2="Read aloud; no other help.", watch="Circling triangles (a turned square looks pointy). Note it for tomorrow's warm-up."),
]): p["guide"] = g

# ---- 26 Nov: Visual / concrete support card on every problem, warm-up teacher wording and tools (QA qw7)
def S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def add_support(L, cards):
    for sec, lst in cards.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            p["guide"] = str(p["guide"]) + _gd(support=s)


T = lambda name, deg: {"name": name, "rotate": deg}
SH = lambda *names, show=("sides",): {"k": "shapes2d", "shapes": list(names), "show": list(show)}
HOOPS = lambda *items: {"k": "objects", "items": [dict(kind="cube", n=n, color=c) for c, n in items]}
add_support(L, {
    "prereq": [
        S(["Hold a square, a triangle and a circle tile.", "Run a finger along each side. Count.", "Hold up the one with 3 sides."], ["Draw the 3 shapes.", "Number the sides of each. Ring the one with 3."],
          "“A triangle has 3 sides.”", [SH("square", "triangle", "circle")]),
        S(["Hold a rectangle tile.", "Put a counter on each side. Count the counters: 4."], ["Draw a rectangle.", "Number each side 1, 2, 3, 4."], "“2 long sides and 2 short sides: 4 sides.”", [SH("rectangle")]),
        S(["Hold a square tile flat. Count the sides: 4.", "Turn it on its corner. Count again: still 4, all the same."], ["Draw a square. Draw it again turned.", "Number the sides of both: 4 and 4."],
          "“Turning does not change the shape. It is still a square.”", [SH("square", T("square", 45))]),
    ],
    "ido": [
        S(["Put 2 paper hoops: red and blue.", "Pick up each tile. Red or blue? Drop it in.", "Red: A, C. Blue: B, D."], ["Draw 2 rings. Color one red, one blue.", "Write each letter in the ring of its color."],
          "“Our rule is color. Each shape goes in 1 group.”", [SH("square", "triangle", "circle", "rectangle", show=()), HOOPS(("red", 2), ("blue", 2))]),
        S(["Put 2 hoops: circles and squares.", "Name each tile. Drop it in its hoop.", "The triangle fits no hoop: it stays out."], ["Draw 2 rings with labels.", "Write A, D in circles and B, C in squares. Write E outside."],
          "“B is turned. 4 sides, all the same: still a square.”", [SH("circle", T("square", 20), "square", "circle", "triangle")]),
    ],
    "wedo": [
        S(["Copy the 2 groups with tiles.", "Count the sides in group 1: 3, 3, 3. Group 2: 4, 4, 4.", "Colors are mixed. The rule is shape."], ["Draw the groups.", "Write the number of sides on each shape."],
          "“Same shape in each group: triangles and squares.”", [SH("triangle", "right triangle", T("triangle", 180), "square", T("square", 45), T("square", 20))]),
        S(["Put 2 hoops: 3 sides and 4 sides.", "Count the sides of each tile with counters.", "Drop it in the hoop with that number."], ["Write the number of sides under each letter.", "3: A, D. 4: B, C, E."],
          "“Squares and rectangles go together: both have 4 sides.”", [SH("triangle", "rectangle", T("square", 45), {"name": "triangle", "regular": False}, "square")]),
        S(["Copy Ahmed's squares hoop with tiles.", "Lay 4 same sticks on each shape.", "The long shape does not fit: it is a rectangle."], ["Draw the shapes in the squares ring.", "Mark long sides and short sides."],
          "“A square has 4 sides, all the same. The rectangle has 2 long and 2 short.”", [SH("square", "rectangle", T("square", 20))]),
        S(["Copy the groups with colored tiles.", "Group 1: different shapes, all red. Group 2: all blue.", "The rule is color."], ["Draw the groups.", "Color each shape. Ring what is the same."],
          "“We can sort the same shapes in more than 1 way.”", [SH("triangle", "square", "circle", "triangle", "rectangle", "circle", show=())]),
    ],
    "youdo": [
        S(["Copy the group with tiles.", "Count the sides of each: 3."], ["Write 3 on each shape.", "All 3: triangles."], "“Turned or not, 3 sides is a triangle.”",
          [SH("triangle", "right triangle", T("triangle", 180), {"name": "triangle", "regular": False})]),
        S(["Hold 4 circle tiles.", "Run a finger round: no sides, no corners."], ["Draw the 4 shapes.", "Mark the corners: there are none."], "“Round, no corners: circles.”", [SH("circle", "circle", "circle", "circle", show=("vertices",))]),
        S(["Put 2 hoops: triangles and circles.", "Drop each tile in its hoop."], ["Draw 2 rings.", "Write A, D in triangles, B, C in circles."], "“Each shape goes in 1 group.”", [SH("triangle", "circle", "circle", "right triangle")]),
        S(["Copy the groups with colored tiles.", "Group 1: all yellow. Group 2: all red."], ["Draw the groups.", "Color each shape. Ring the color that is the same."], "“The shapes are mixed. The colors are the same: sorted by color.”",
          [SH("square", "triangle", "circle", "rectangle", "right triangle", T("square", 20), show=())]),
        S(["Put 2 hoops: 3 sides and 4 sides.", "Count each tile's sides with counters.", "3: B, D. 4: A, C, E."], ["Write the number of sides under each letter.", "Copy the letters into the rings."],
          "“Long or thin, turned or not: count the sides.”", [SH(T("square", 20), "triangle", "rectangle", T("triangle", 180), "rectangle")]),
        S(["Put 2 hoops: triangles and not triangles.", "Count the sides of each tile.", "The house has 5 sides: not a triangle."], ["Write the number of sides under each letter.", "3 sides: A, D. Not 3: B, C."],
          "“Not triangles means any shape without 3 sides.”", [SH("triangle", "pentagon", "square", "right triangle")]),
        S(["Copy both of Majid's groups with tiles.", "Count the sides of every tile: 3, 3, 3, 3."], ["Write 3 on each shape.", "They are all triangles."], "“Every shape has 3 sides, so none is a not triangle. Majid is wrong.”",
          [SH("triangle", T("triangle", 180), "right triangle", {"name": "triangle", "regular": False})]),
        S(["Make a shape with 4 straws or sticks.", "Count the sides: 4, not 3."], ["Join 4 dots to make a square.", "Number the sides: 4."], "“A triangle has 3 sides. Mine has 4, so it is not a triangle.”",
          [{"k": "dots"}, SH("square", "rectangle")]),
    ],
    "exit": [
        S(["Put 2 hoops: triangles and squares.", "Count the sides of each tile. Drop it in."], ["Write the number of sides under each letter.", "Triangles: A, D. Squares: B, C, E."], "“A turned square is still a square.”",
          [SH("triangle", T("square", 45), "square", "right triangle", T("square", 20))]),
        S(["Hold 3 square tiles, 2 turned.", "Turn them back. All 4 sides the same."], ["Draw the 3 shapes.", "Mark 4 same sides on each."], "“Turned squares are still squares.”",
          [SH(T("square", 45), "square", T("square", 20))]),
    ],
})

NT = lambda a, b, **k: {"k": "numbertrack", "from": a, "to": b, **k}
L["warm4_guides"] = [
    _gd(intro="In this box we take away 1 from 5.", steps=["Show 5 fingers.", "Put 1 finger down.", "Count: 4. Write 4."],
        point="5 take away 1 leaves 4: 1 less than 5.", ell="Frame: “5 take away 1 is 4.”", tier2="Use 5 cubes. Take 1 off.",
        watch="Writing 6. Response: “Take away makes fewer.”", tools=[{"k": "fingers", "n": 5}, NT(0, 5, marker=5)],
        support=S(["Put 5 cubes in a tower.", "Take 1 off. Count: 4."], ["Draw 5 dots.", "Cross out 1. Count the rest: 4."], "“Take away 1: 1 fewer, 4.”", [{"k": "fingers", "n": 5}])),
    _gd(intro="In this box we find the shorter line.", steps=["Look at the 2 lines.", "Line up the ends.", "Circle the shorter one."],
        point="The shorter line ends first when the starts line up.", ell="Frame: “This line is shorter.”", tier2="Lay cubes along each line. Fewer cubes is shorter.",
        watch="Circling the longer line. Response: “Shorter ends first.”", tools=[{"k": "unitmeasure", "mode": "length", "items": [{"name": "top", "len": 8, "color": "red"}, {"name": "bottom", "len": 5, "color": "blue"}]}],
        support=S(["Lay 2 strings like the lines.", "Line up the ends. Which ends first?"], ["Draw the 2 lines from the same start.", "Ring the one that ends first."],
                  "“Line up the start. The shorter one ends first.”", [{"k": "unitmeasure", "mode": "length", "items": [{"name": "top", "len": 8, "color": "red"}, {"name": "bottom", "len": 5, "color": "blue"}], "units": True}])),
    _gd(intro="In this box we find the number after 29.", steps=["Read 28, 29.", "After 29 comes the next ten: 30.", "Write 30."],
        point="After 9 ones we make a new ten: 29, then 30.", ell="Frame: “After 29 comes 30.”", tier2="Point along a number track.",
        watch="Writing 20 or 210. Response: “2 tens and 9, then 3 tens.”", tools=[NT(26, 30, hide=[30], marker=29)],
        support=S(["Show 2 ten frames full and 9 counters.", "Add 1: a new full ten. 3 tens: 30."], ["Draw the track 28, 29, ___.", "Hop on 1: 30."], "“1 more than 29 is 30.”",
                  [NT(26, 30, hide=[30], marker=29), {"k": "bundles", "tens": 2, "ones": 9}])),
    _gd(intro="In this box we count backwards from 50.", steps=["Say 50, 49, 48.", "1 less each time.", "Write 47."],
        point="Counting back, each number is 1 less.", ell="Frame: “50, 49, 48, 47.”", tier2="Point back along a number track.",
        watch="Writing 49 or 57. Response: “Back is 1 less.”", tools=[NT(50, 45, hide=[47], marker=48)],
        support=S(["Show 5 tens.", "Break 1 ten into 10 ones and take 1 away each time: 49, 48, 47."], ["Draw the track 50, 49, 48, ___.", "Hop back 1 box: 47."], "“Back 1 box is 1 less.”",
                  [NT(50, 45, hide=[47], marker=48)])),
]

# ---------- best tools (27 Nov; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# Sorting 2D shapes by a rule (shape, number of sides, colour) and saying the rule: the sorter with the problem's shapes
# and labelled hoops first; the 2D shapes tool with the same shapes (count the sides to decide, turned shapes too)
# second; pattern-block tiles or the geoboard to make a shape that fits (or breaks) the rule third.
from lessons import set_best, set_support_tools  # noqa: E402
SO = lambda items, groups: {"k": "sorter", "items": items, "groups": groups}
S2 = lambda *s, show=("sides",): {"k": "shapes2d", "shapes": list(s), "show": list(show)}
R = lambda d: {"name": "square", "rotate": d}
T180 = {"name": "triangle", "rotate": 180}
TIRR = {"name": "triangle", "regular": False}
PB = lambda *p: {"k": "patternblocks", "pieces": list(p)}
GB = {"k": "geoboard", "size": 5, "shapes": [], "show": ["sides"]}
set_best(L, {
    "warm": [
        [{"k": "fingers", "n": 5}, {"k": "numbertrack", "from": 0, "to": 5, "marker": 5, "hide": [4]}, {"k": "cube", "n": 5}],
        [{"k": "unitmeasure", "mode": "length", "items": [{"name": "top", "len": 8, "color": "red"}, {"name": "bottom", "len": 5, "color": "blue"}]}, {"k": "matchline", "a": 8, "b": 5, "mode": "lengths"}],
        [{"k": "numbertrack", "from": 26, "to": 31, "hide": [30], "marker": 29}, {"k": "bundles", "tens": 2, "ones": 9}, {"k": "hundred", "window": [21, 40], "shade": [29], "hide": [30]}],
        [{"k": "numbertrack", "from": 50, "to": 45, "hide": [47], "marker": 48}, {"k": "bundles", "tens": 4, "ones": 8}, {"k": "hundred", "window": [41, 50], "hide": [47]}],
    ],
    "prereq": [
        [S2("square", "triangle", "circle"), PB("square", "triangle")],
        [S2("rectangle", show=["sides", "vertices"]), {"k": "geoboard", "size": 5, "shapes": [[[0, 0], [4, 0], [4, 2], [0, 2]]], "show": ["sides"]}],
        [S2("square", R(45)), {"k": "geoboard", "size": 5, "shapes": [[[2, 0], [4, 2], [2, 4], [0, 2]]], "show": ["sides"]}, PB("square")],
    ],
    "ido": [
        [SO(["A red square", "B blue triangle", "C red circle", "D blue rectangle"], ["red", "blue"]), S2("square", "triangle", "circle", "rectangle", show=()), {"k": "objects", "items": [{"kind": "cube", "n": 2, "color": "red"}, {"kind": "cube", "n": 2, "color": "blue"}]}],
        [SO(["A circle", "B square", "C square", "D circle", "E triangle"], ["circles", "squares"]), S2("circle", R(20), "square", "circle", "triangle"), PB("square", "triangle")],
    ],
    "wedo": [
        [SO(["triangle", "triangle", "triangle", "square", "square", "square"], ["triangles", "squares"]), S2("triangle", "right triangle", T180, "square", R(45), R(20))],
        [SO(["A triangle", "B rectangle", "C square", "D triangle", "E square"], ["3 sides", "4 sides"]), S2("triangle", "rectangle", R(45), TIRR, "square"), GB],
        [S2("square", "rectangle", R(20)), SO(["square", "rectangle", "square"], ["squares", "not squares"]), {"k": "geoboard", "size": 5, "shapes": [[[0, 0], [3, 0], [3, 3], [0, 3]], [[0, 0], [4, 0], [4, 2], [0, 2]]], "show": ["sides"]}],
        [SO(["red triangle", "red square", "red circle", "blue triangle", "blue rectangle", "blue circle"], ["red", "blue"]), S2("triangle", "square", "circle", "triangle", "rectangle", "circle", show=())],
    ],
    "youdo": [
        [S2("triangle", "right triangle", T180, TIRR), SO(["triangle", "right triangle", "upside-down triangle", "long triangle"], ["triangles", "circles"])],
        [S2("circle", "circle", "circle", "circle", show=["vertices"]), SO(["circle", "circle", "circle", "circle"], ["squares", "circles"])],
        [SO(["A triangle", "B circle", "C circle", "D triangle"], ["triangles", "circles"]), S2("triangle", "circle", "circle", "right triangle"), PB("triangle")],
        [SO(["yellow square", "yellow triangle", "yellow circle", "red rectangle", "red triangle", "red square"], ["yellow", "red"]), S2("square", "triangle", "circle", "rectangle", "right triangle", R(20), show=())],
        [SO(["A square", "B triangle", "C rectangle", "D triangle", "E rectangle"], ["3 sides", "4 sides"]), S2(R(20), "triangle", "rectangle", T180, "rectangle"), GB],
        [SO(["A triangle", "B house", "C square", "D triangle"], ["triangles", "not triangles"]), S2("triangle", "pentagon", "square", "right triangle"), GB],
        [S2("triangle", T180, "right triangle", TIRR), SO(["triangle", "upside-down triangle", "right triangle", "long triangle"], ["triangles", "not triangles"])],
        [GB, S2("square", "rectangle", show=["sides", "vertices"]), {"k": "dots"}],
    ],
    "exit": [
        [SO(["A triangle", "B square", "C square", "D triangle", "E square"], ["triangles", "squares"]), S2("triangle", R(45), "square", "right triangle", R(20)), PB("square", "triangle")],
        [S2(R(45), "square", R(20)), SO(["turned square", "square", "turned square"], ["squares", "rectangles"]), PB("square")],
    ],
})
set_support_tools(L, {
    "warm": [
        ({"k": "cube", "n": 5}, {"k": "dotcards", "n": 5, "layout": "line"}),
        ({"k": "matchline", "a": 8, "b": 5, "mode": "lengths"}, {"k": "unitmeasure", "mode": "length", "items": [{"name": "top", "len": 8, "color": "red"}, {"name": "bottom", "len": 5, "color": "blue"}], "units": True}),
        ({"k": "bundles", "tens": 2, "ones": 9}, {"k": "numbertrack", "from": 28, "to": 30, "hide": [30]}),
        ({"k": "bundles", "tens": 5, "ones": 0}, {"k": "numbertrack", "from": 50, "to": 47, "hide": [47]}),
    ],
    "prereq": [(PB("square", "triangle"), S2("square", "triangle", "circle")), (PB("square", "square"), S2("rectangle")), (PB("square"), S2("square", R(45)))],
    "ido": [(SO(["A red square", "B blue triangle", "C red circle", "D blue rectangle"], ["red", "blue"]), S2("square", "triangle", "circle", "rectangle", show=())),
            (SO(["A circle", "B square", "C square", "D circle", "E triangle"], ["circles", "squares"]), S2("circle", R(20), "square", "circle", "triangle"))],
    "wedo": [(PB("triangle", "square"), S2("triangle", "right triangle", T180, "square", R(45), R(20))), (SO(["A triangle", "B rectangle", "C square", "D triangle", "E square"], ["3 sides", "4 sides"]), S2("triangle", "rectangle", R(45), TIRR, "square")),
             ({"k": "geoboard", "size": 5, "shapes": [[[0, 0], [3, 0], [3, 3], [0, 3]], [[0, 0], [4, 0], [4, 2], [0, 2]]], "show": ["sides"]}, S2("square", "rectangle", R(20))),
             (SO(["red triangle", "red square", "red circle", "blue triangle", "blue rectangle", "blue circle"], ["red", "blue"]), S2("triangle", "square", "circle", "triangle", "rectangle", "circle", show=()))],
    "youdo": [(PB("triangle"), S2("triangle", "right triangle", T180, TIRR)), (S2("circle", show=["vertices"]), S2("circle", "circle", "circle", "circle", show=["vertices"])),
              (SO(["A triangle", "B circle", "C circle", "D triangle"], ["triangles", "circles"]), S2("triangle", "circle", "circle", "right triangle")),
              (SO(["yellow square", "yellow triangle", "yellow circle", "red rectangle", "red triangle", "red square"], ["yellow", "red"]), S2("square", "triangle", "circle", "rectangle", "right triangle", R(20), show=())),
              (SO(["A square", "B triangle", "C rectangle", "D triangle", "E rectangle"], ["3 sides", "4 sides"]), S2(R(20), "triangle", "rectangle", T180, "rectangle")),
              (SO(["A triangle", "B house", "C square", "D triangle"], ["triangles", "not triangles"]), S2("triangle", "pentagon", "square", "right triangle")),
              (PB("triangle"), S2("triangle", T180, "right triangle", TIRR)), (GB, {"k": "dots"})],
    "exit": [(SO(["A triangle", "B square", "C square", "D triangle", "E square"], ["triangles", "squares"]), S2("triangle", R(45), "square", "right triangle", R(20))), (PB("square"), S2(R(45), "square", R(20)))],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'fingers', 'n': 5}),
        dict(mode='point', prompt='Point to the shorter line.', at='bottom', correct_when='Points to the bottom line', tool={'k': 'unitmeasure', 'mode': 'length', 'items': [{'name': 'top', 'len': 8, 'color': 'red'}, {'name': 'bottom', 'len': 5, 'color': 'blue'}]}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[29, 30, 31], answer=30, correct_when='Points to or taps 30: 30', tool={'k': 'numbertrack', 'from': 26, 'to': 31, 'hide': [30], 'marker': 29}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[46, 47, 48], answer=47, correct_when='Shows the 47 card: 47', tool={'k': 'numbertrack', 'from': 50, 'to': 45, 'hide': [47], 'marker': 48}),
    ],
    "prereq": [
        dict(mode='point', prompt='Point to the triangle.', at='middle', correct_when='Points to the triangle (middle)', tool={'k': 'shapes2d', 'shapes': ['square', 'triangle', 'circle'], 'show': ['sides']}),
        dict(mode='hold_up', card='fingers', prompt='Show how many sides with your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'shapes2d', 'shapes': ['rectangle'], 'show': ['sides', 'vertices']}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is it still a square?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes (card or thumb up): Yes', tool={'k': 'shapes2d', 'shapes': ['square', {'name': 'square', 'rotate': 45}], 'show': ['sides']}),
    ],
    "ido": [
        dict(mode='sort', prompt='Move each one to its group.', groups={'red': ['A', 'C'], 'blue': ['B', 'D']}, correct_when='Sorts them: red: A, C · blue: B, D', tool={'k': 'sorter', 'items': ['A red square', 'B blue triangle', 'C red circle', 'D blue rectangle'], 'groups': ['red', 'blue']}),
        dict(mode='sort', prompt='Move each one to its group.', groups={'circles': ['A', 'D'], 'squares': ['B', 'C']}, correct_when='Sorts them: circles: A, D · squares: B, C · E is in no group', tool={'k': 'sorter', 'items': ['A circle', 'B square', 'C square', 'D circle', 'E triangle'], 'groups': ['circles', 'squares']}),
    ],
    "wedo": [
        dict(mode='point', prompt='Point to how the shapes are sorted.', correct_when='Points to by shape (triangles and squares)', tool={'k': 'sorter', 'items': ['triangle', 'triangle', 'triangle', 'square', 'square', 'square'], 'groups': ['triangles', 'squares']}),
        dict(mode='sort', prompt='Move each one to its group.', groups={'3 sides': ['A', 'D'], '4 sides': ['B', 'C', 'E']}, correct_when='Sorts them: 3 sides: A, D · 4 sides: B, C, E', tool={'k': 'sorter', 'items': ['A triangle', 'B rectangle', 'C square', 'D triangle', 'E square'], 'groups': ['3 sides', '4 sides']}),
        dict(mode='point', prompt='Point to the mistake.', correct_when='Points to the rectangle in the squares group', tool={'k': 'shapes2d', 'shapes': ['square', 'rectangle', {'name': 'square', 'rotate': 20}], 'show': ['sides']}),
        dict(mode='point', prompt='Point to how.', correct_when='Points to by color (red and blue)', tool={'k': 'sorter', 'items': ['red triangle', 'red square', 'red circle', 'blue triangle', 'blue rectangle', 'blue circle'], 'groups': ['red', 'blue']}),
    ],
    "youdo": [
        dict(mode='point', prompt='Point to the label for this group.', correct_when='Points to triangles', tool={'k': 'shapes2d', 'shapes': ['triangle', 'right triangle', {'name': 'triangle', 'rotate': 180}, {'name': 'triangle', 'regular': False}], 'show': ['sides']}),
        dict(mode='point', prompt='Point to the label for this group.', correct_when='Points to circles', tool={'k': 'shapes2d', 'shapes': ['circle', 'circle', 'circle', 'circle'], 'show': ['vertices']}),
        dict(mode='sort', prompt='Move each one to its group.', groups={'triangles': ['A', 'D'], 'circles': ['B', 'C']}, correct_when='Sorts them: triangles: A, D · circles: B, C', tool={'k': 'sorter', 'items': ['A triangle', 'B circle', 'C circle', 'D triangle'], 'groups': ['triangles', 'circles']}),
        dict(mode='point', prompt='Point to how the shapes are sorted.', correct_when='Points to by color (yellow and red)', tool={'k': 'sorter', 'items': ['yellow square', 'yellow triangle', 'yellow circle', 'red rectangle', 'red triangle', 'red square'], 'groups': ['yellow', 'red']}),
        dict(mode='sort', prompt='Move each one to its group.', groups={'3 sides': ['B', 'D'], '4 sides': ['A', 'C', 'E']}, correct_when='Sorts them: 3 sides: B, D · 4 sides: A, C, E', tool={'k': 'sorter', 'items': ['A square', 'B triangle', 'C rectangle', 'D triangle', 'E rectangle'], 'groups': ['3 sides', '4 sides']}),
        dict(mode='sort', prompt='Move each one to its group.', groups={'triangles': ['A', 'D'], 'not triangles': ['B', 'C']}, correct_when='Sorts them: triangles: A, D · not triangles: B, C', tool={'k': 'sorter', 'items': ['A triangle', 'B house', 'C square', 'D triangle'], 'groups': ['triangles', 'not triangles']}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Majid correct?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): No. All the shapes have 3 sides. They are all triangles.', tool={'k': 'shapes2d', 'shapes': ['triangle', {'name': 'triangle', 'rotate': 180}, 'right triangle', {'name': 'triangle', 'regular': False}], 'show': ['sides']}),
        dict(mode='build', prompt='Use the geoboard bands to show a shape that is not a triangle.', correct_when='Builds it: any shape without 3 sides, for example a square', tool={'k': 'geoboard', 'size': 5, 'shapes': [], 'show': ['sides']}),
    ],
    "exit": [
        dict(mode='sort', prompt='Move each one to its group.', groups={'triangles': ['A', 'D'], 'squares': ['B', 'C', 'E']}, correct_when='Sorts them: triangles: A, D · squares: B, C, E', tool={'k': 'sorter', 'items': ['A triangle', 'B square', 'C square', 'D triangle', 'E square'], 'groups': ['triangles', 'squares']}),
        dict(mode='point', prompt='Point to the label for this group.', correct_when='Points to squares (some are turned: 4 sides, all the same)', tool={'k': 'shapes2d', 'shapes': [{'name': 'square', 'rotate': 45}, 'square', {'name': 'square', 'rotate': 20}], 'show': ['sides']}),
    ],
})
