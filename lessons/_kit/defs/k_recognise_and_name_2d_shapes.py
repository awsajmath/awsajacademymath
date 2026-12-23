"""Kindergarten · Recognise and name 2D shapes.
Sources: WRM Year 1 Autumn Block 3 Step 3 teaching slides, worksheet, TA pre-teach, answers, true or false and its
Guide D teaching guide (Curriculum Hub). Pictures are redrawn as clean svg: big flat shapes with thick outlines, in
many sizes and turns, near-shapes (an oval, a 5-sided house, a 4-sided arrow) and simple 3D solids with flat faces.
Helpers here are also used by k_sort_2d_shapes.py."""
import svg
from lessons import _gd
from defs._cc_b1 import w4, fr, big, vis, choices
from defs._k_w09 import tfn, trk
from defs._g1_shapes import (pic, pics, solid, turn, _body, _F, SQUARE, TRI, RECT, THIN, HOUSE, ARROW, SCALENE, TRI_R,
                             PENT, HEX)

TF = '<p class="frame"><span class="pick">True</span> <span class="pick">False</span></p>'
YN = '<p class="frame"><span class="pick">Yes</span> <span class="pick">No</span></p>'
DIA = turn(SQUARE, 45)                       # a square turned on its corner
TRI_D = turn(TRI, 180)                       # a triangle upside down
RECT_T = turn(RECT, 25)                      # a turned rectangle
SQ_T = turn(SQUARE, 20)                      # a square turned a little
WIDE_TRI = [(0, 1.2), (2.6, 0.6), (0.2, 0)]  # a long thin triangle on its side


def mh(s, mm):
    """keep a picture big on the sheet (min-height beats the sheet's picture cap)."""
    return s.replace('<svg ', f'<svg style="min-height:{mm}mm" ', 1)


def one(it, size=150, mm=30):
    """one big shape to name."""
    return mh(pic(it, size, write=False), mm)


def row(items, size=90, mm=30, per=2):
    """lettered shapes, 2 per row (fits a half-width cell); students circle the right ones."""
    return mh(pics(items, size=size, per=per, letters=True, box=None, write=False, gap=40), mm)


def named(items, size=110, gap=40):
    """shapes with their names under them (Learn picture)."""
    cw = size + gap
    body = ""
    for i, (it, name) in enumerate(items):
        x0 = i * cw + gap / 2
        body += _body(it, x0, 8, size, 4)
        body += f'<text x="{x0 + size / 2:.1f}" y="{size + 50}" {_F} font-size="28" font-weight="700" text-anchor="middle">{name}</text>'
    return svg._svg(round(len(items) * cw), size + 64, body)


def solid_pic(kind, color, size=150, mm=40):
    return mh(solid(kind, size=size, color=color), mm)


def flat_or_solid():
    return mh(svg.side_by_side(solid("cube", size=110, color="yellow"), pic((SQUARE, "green"), 110, write=False), gap=70), 34)


def sh(*shapes, show=("sides", "vertices")):
    return {"k": "shapes2d", "shapes": list(shapes), "show": list(show)}


W4, WARM = w4([
    dict(q=big("3 + 2 ="), a="5", slide="3 + 2 = ___", strand="Add", when="fluency", calc=True),
    dict(q=f'Count the counters.{vis(tfn(8, cell=40))}{big("{B}")}', a="8", slide="Count the counters.", strand="Number", when="last month"),
    dict(q=f'Circle the <b>bigger</b> number.{choices([6, 8])}', a="8", slide="Circle the bigger number: 6 or 8.", strand="Compare", when="last term"),   # qw7: within 10 (was 12 or 17)
    dict(q=f'Count in 10s.{vis(trk([10, 20, 30, None], cell=62, h=58, fs=27))}', a="40", slide="Count in 10s: 10, 20, 30, ___", strand="Count in 10s", when="last week"),
])

NAMES = ["circle", "triangle", "square", "rectangle"]

L = dict(
    id="K_Recognise_and_name_2D_shapes", warm_h=30, check_h=46,
    tools=["shapes2d", "shapes3d", "counters", "grid"],
    grade="Kindergarten",
    title="Recognize and name 2D shapes",
    slug="k-recognise-and-name-2d-shapes",  # site title "Recognise ..."; US spelling on the page
    ican="I can name circles, triangles, squares and rectangles.",
    ccss="K.G.A.2, K.G.A.3",
    wrm="WRM Year 1 · Autumn Block 3 · Step 3",
    warm_domains=["Add", "Number", "Compare", "Count in 10s"],
    warm4=W4, warm=WARM,
    prereq=[
        dict(q=f'Circle the <b>flat</b> shape.{vis(flat_or_solid())}', a="the green square (right)", slide="Circle the flat shape: the cube or the square?"),
        dict(q=f'Count the sides.{vis(pic((TRI, "pink"), 80, write=False))}{big("{B}")}', a="3", slide="How many sides does this shape have?"),
        dict(q=f'Count the sides.{vis(pic((SQUARE, "blue"), 70, write=False))}{big("{B}")}', a="4", slide="How many sides does this shape have?"),
    ],
    intro=dict(
        vocab=[("2D shape", "a flat shape"), ("side", "a straight edge of a shape"), ("corner", "where 2 sides meet")],
        svg=named([(("circle", "yellow"), "circle"), ((TRI, "pink"), "triangle"), ((SQUARE, "green"), "square"), ((RECT, "blue"), "rectangle")]),
        rule="Count the sides to name a shape. Size, color and turn do not change the name.",
        stem="This is a ___. It has ___ straight sides.",
    ),
    ido=[
        dict(prompt="1. Count the sides. 2. Circle the name.", svg=one((TRI_D, "purple")), work=fr("{S} sides") + choices(["triangle", "square"]),
             a="3 sides · triangle",
             notes="DO: Trace each side: 1, 2, 3. SAY: “It is upside down. It still has 3 straight sides. It is a triangle.”"),
        dict(prompt="Circle the squares.", svg=row([(SQUARE, "green"), (RECT, "blue"), (DIA, "yellow"), (TRI, "pink")]),
             a="A and C",
             notes="THINK ALOUD: “C is turned. I count the sides: 4, all the same. It is still a square.” ASK: “B has 4 sides too. Same or different?” B has 2 long and 2 short sides: a rectangle."),
    ],
    wedo=[
        dict(prompt="Circle the circles.", svg=row([("circle", "blue"), ("oval", "yellow"), ("semi", "pink"), ("circle", "green")], size=100),
             a="A and D", notes="ASK: “Is it round all the way? Is it stretched?” B is stretched: not a circle. C has a straight side: not a circle."),
        dict(prompt="Circle the triangles.", svg=row([(TRI, "pink"), (HOUSE, "green"), (TRI_D, "blue"), (ARROW, "yellow")], size=100),
             a="A and C", notes="Partners: count the sides of each shape. B has 5 sides. D has 4 sides. Only A and C have 3 sides."),
        dict(prompt="Reem says: “This is a triangle.” Circle True or False. Count the sides.", svg=one((HOUSE, "orange"), 140), work=TF + fr("{S} sides"),
             a="False. It has 5 sides.", notes="ASK: “Count the sides together: 1, 2, 3, 4, 5.” SAY: “A triangle has 3 sides. This has 5. It is not a triangle.”"),
        dict(prompt="Circle the flat shape on the end of the can.", svg=solid_pic("cylinder", "green", 140), work=choices(["circle", "square"]),
             a="circle", notes="DO: Press the end of a real can in play dough. SAY: “The face is flat. It is a circle.”"),
    ],
    youdo=[
        dict(stars=1, prompt="Circle the name.", svg=one(("circle", "pink"), 130), work=choices(["circle", "square"]), a="circle"),
        dict(stars=1, prompt="Circle the name.", svg=one((RECT, "blue"), 150), work=choices(["rectangle", "triangle"]), a="rectangle"),
        dict(stars=1, prompt="Circle the triangles.", svg=row([(TRI, "yellow"), (SQUARE, "blue"), (TRI_R, "pink"), ("circle", "green")], size=100), a="A and C"),
        dict(stars=2, prompt="Circle the squares.", svg=row([(THIN, "pink"), (SQ_T, "purple"), (SQUARE, "yellow"), (RECT_T, "blue")], size=100), a="B and C"),
        dict(stars=2, wide=True, prompt="Color the shapes. Triangles red. Squares blue. Rectangles green. Circles yellow.",
             svg=mh(pics([(TRI, "white"), (SQ_T, "white"), ("circle", "white"), (RECT_T, "white"), (TRI_D, "white"), (SQUARE, "white"),
                          (RECT, "white"), ("circle", "white")], size=80, per=4, letters=False, box=None, write=True, gap=30), 40),
             a="red: the 2 triangles · blue: the 2 squares (one turned) · green: the 2 rectangles (one turned) · yellow: the 2 circles"),
        dict(stars=2, prompt="1. Count the sides. 2. Circle the name.", svg=one((WIDE_TRI, "green"), 150), work=fr("{S} sides") + choices(["triangle", "rectangle"]),
             a="3 sides · triangle"),
        dict(stars=3, prompt="Laith says: “It is turned. It is not a square.” Circle True or False. Count the sides.", svg=one((DIA, "yellow"), 130), work=TF + fr("{S} sides"),
             a="False. It is a square. It has 4 sides, all the same."),
        dict(stars=3, prompt="Circle the flat shape on the cube.", svg=solid_pic("cube", "blue", 130), work=choices(["circle", "triangle", "square"]), a="square"),
    ],
    exit=[
        dict(wide=True, prompt="1. Count the sides. 2. Circle the name.", svg=one((DIA, "green"), 120), work=fr("{S} sides") + choices(["square", "triangle"]),
             a="4 sides · square"),
        dict(wide=True, prompt="Circle the triangles.", svg=row([(HOUSE, "pink"), (TRI, "blue"), (SCALENE, "yellow")], size=90, mm=28, per=3), a="B and C"),
    ],
)
L["student_intro"] = "In this lesson we will name 2D shapes. We will count the sides to know the name."

# ---------- Guide D (Y1 Aut B3 Step 3), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y1 · Autumn · Block 3 · Step 3 · Recognize and name 2-D shapes"
L["guide_url"] = "https://drive.google.com/file/d/1QAwqEpPqCeH-7-Lz-IfhKIPw-96jGkP5/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>Every 2D shape has a name. We name it by its sides, in any size, color or turn: “This is a ___. It has ___ straight sides.”</p>
<div class="dnm"><b>Do not miss:</b> show shapes turned and in many sizes. A turned square is still a square. A 5-sided “house” is not a triangle.</div>
<h4>Key model</h4><p>Real flat shape cards to hold and turn. Faces of 3D shapes pressed in play dough.</p>
<h4>Avoid</h4><p>Showing shapes only “the right way up”. Naming by color or size. A full properties lesson (that is the next step).</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: add, number, compare, count in 10s.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Flat or solid: the square is flat.</li><li>Count the sides of a triangle: 3.</li><li>Count the sides of a square: 4.</li></ul>
<div class="dnm"><b>Gate:</b> if students cannot point to a face of a 3D shape, run the instructional assistant pre-teach first: find flat faces on a can and a box.</div>""",
    "Learn": """<h4>Teach 3 words, show 4 names</h4><ul><li><b>2D shape</b> = a flat shape</li><li><b>side</b> = a straight edge of a shape</li><li><b>corner</b> = where 2 sides meet</li></ul><p>Hold up a real card for each name: circle, triangle, square, rectangle.</p>
<h4>Teacher words</h4><ul><li>“How do you know it is a ___? Count the sides.”</li><li>“It is turned. Is it still a ___?”</li></ul>
<h4>Routine</h4><p>See it, trace the sides, say it, circle it. Choral, partner, alone.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>An upside-down triangle: count 3 sides, name it.</li><li>Find the squares: one is turned. Square and rectangle: both 4 sides; the square's sides are all the same.</li></ol>
<h4>Watch for</h4><ul><li><b>Rejects the turned square:</b> turn the card back. “Still 4 sides, all the same.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>A points to a shape. B counts the sides and says the stem. Swap.</p>
<h4>Watch for</h4><ul><li><b>Oval ticked as a circle:</b> “Is it round all the way, or stretched?”</li><li><b>House called a triangle:</b> “Count the sides: 5.”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep a named shape card of each shape on the tables. Read each question aloud.</p>
<h4>Skip if overloaded</h4><p>Protect: name circle, triangle, square, rectangle. Leave Laith and the cube face until the 4 names are secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>A turned square: 4 sides, square. Shows: names in any turn.</li><li>Triangles B and C, not the house. Shows: counts sides, does not guess.</li></ul>
<h4>Show call</h4><p>Hold up a turned square and the house shape. “Which is a square? Which is not a triangle? How do you know?”</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stem</h4><p>“This is a ___. It has ___ straight sides.”</p><h4>Support</h4><p>Real flat shape cards, a feely bag, a can and a box.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    tier2="Read every box aloud. Help: fingers for 3 + 2; touch each counter; find 6 and 8 on a number track; count in 10s on fingers.")
for p, g in zip(L["prereq"], [
    _gd(intro="In this problem we find the flat shape.", steps=["Look at the cube and the square.", "Can you pick it up and hold it? The cube is solid.", "Circle the square."],
        tools=[{"k": "shapes3d", "shapes": ["cube"]}, sh("square")],
        point="A 2D shape is flat: we can only draw it.", say="“Can you hold it, or only draw it?”", ell="Gesture: flat hand for “flat”, a fist for “solid”.",
        tier2="Hold a real cube and a paper square side by side.", watch="Circling the cube. Response: “The cube is solid. Its face is a flat square.”",
        stuck="Gate: if students cannot point to a face of a 3D shape, run the instructional assistant pre-teach first."),
    _gd(intro="In this problem we count the sides of a triangle.", steps=["Trace each side with a finger.", "Count: 1, 2, 3.", "Write 3."], tools=[sh("triangle")],
        point="Count straight sides.", say="“Trace and count.”", ell="Gesture: slide a finger along a side for “side”.", tier2="Lay 3 sticks on the triangle.",
        watch="Counting a side twice. Response: “Start at the top. Go around once.”"),
    _gd(intro="In this problem we count the sides of a square.", steps=["Put a finger on the top side.", "Go around: 1, 2, 3, 4.", "Write 4."], tools=[sh("square")],
        point="Count straight sides.", say="“Go around once.”", ell="Choral count with a finger on each side.", tier2="Put a counter on each side as you count.",
        watch="Writing 5 (counted the first side again). Response: “Stop where you started.”"),
]): p["guide"] = g
L["learn_guide"] = _gd(intro="In this part we learn 3 words: 2D shape, side and corner. We see 4 shape names.",
                       point="We name a shape by its sides. Size, color and turn do not change the name.",
                       ell="Pre-teach: 2D shape, side, corner. Hold the real card as you say each name: circle, triangle, square, rectangle.",
                       student="“This is a ___. It has ___ straight sides.” Rehearse: choral, partner, on your own.",
                       tier2="Give real shape cards to hold and turn. Keep a named card of each shape on the board.")
for p, g in zip(L["ido"], [
    _gd(intro="In this problem we name an upside-down triangle.", steps=["Trace each side: 1, 2, 3.", "Write 3.", "3 straight sides: a triangle.", "Circle triangle."],
        tools=[{"k": "shapes2d", "shapes": [{"name": "triangle", "rotate": 180}], "show": ["sides"]}],
        point="Upside down is still a triangle, because it still has 3 straight sides.", say="“It is upside down. Count the sides.”", student="“This is a triangle. It has 3 straight sides.”",
        ell="Point to the stem card; students echo.", tier2="Turn a real triangle card upside down and back.", watch="Saying “not a triangle” because it points down. Response: “Count the sides. Still 3?”"),
    _gd(intro="In this problem we find the squares. One square is turned.", steps=["Count the sides of each shape.", "4 sides, all the same: a square.", "B has 4 sides: 2 long, 2 short. A rectangle.", "Circle A and C."],
        tools=[sh("square", "rectangle", "triangle")],
        point="A turned square is still a square: 4 sides, all the same.", say="“C is turned. Count the sides. All the same?”", student="“C is still a square. It is just turned.”",
        ell="Gesture: turn your hand for “turned”.", tier2="Turn a real square card on its corner and back.", watch="Leaving out C. Response: “Turn it back. Is it a square now? Turning does not change it.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="In this problem we find the circles.", steps=["Trace the edge of each shape.", "Round all the way, not stretched: a circle.", "Circle A and D."],
        tools=[sh("circle", "square")],
        point="A circle is round all the way. It has no straight sides and is not stretched.", say="“Is it round all the way? Is it stretched?”", student="“A and D are circles.”",
        ell="Gesture: draw a circle in the air.", tier2="Trace a real circle and an oval with a finger.", watch="Circling the oval. Response: “It is stretched. A circle is not.”"),
    _gd(intro="In this problem we find the triangles.", steps=["Count the sides of each shape.", "3 sides: a triangle.", "Circle A and C."],
        tools=[sh("triangle", "pentagon")],
        point="Count, do not guess: 3 sides makes a triangle.", say="“Count the sides of each one.”", student="“A and C have 3 sides.”",
        ell="Partners count aloud together.", tier2="Put a counter on each side.", watch="Circling the house or the arrow. Response: “Count again: 5 sides, 4 sides.”"),
    _gd(intro="In this problem we check Reem. Reem says the house shape is a triangle.", steps=["Count the sides: 1, 2, 3, 4, 5.", "Write 5.", "A triangle has 3 sides.", "Circle false."],
        tools=[sh("pentagon", "triangle")],
        point="The pointed top looks like a triangle, but it has 5 sides, so it is not a triangle.", say="“Count the sides together.”", student="“False. It has 5 sides.”",
        ell="Teach “true” (thumbs up) and “false” (thumbs down).", tier2="Put a counter on each side and count the counters.", watch="Agreeing with Reem. Response: “How many sides does a triangle have?”"),
    _gd(intro="In this problem we find a flat shape on a can.", steps=["Look at the end of the can.", "It is flat and round.", "Circle circle."],
        tools=[{"k": "shapes3d", "shapes": ["cylinder"]}, sh("circle")],
        point="A face of a 3D shape is a flat 2D shape.", say="“Print the end in play dough. What shape is it?”", student="“On the end of the can I see a circle.”",
        ell="Teach “end” with a real can.", tier2="Press a real can in play dough.", watch="Saying cylinder. Response: “The can is solid. Its flat end is a circle.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem we name a round shape.", steps=["Trace the edge.", "Round all the way: a circle.", "Circle circle."], tools=[sh("circle")],
        point="Name a circle.", ell="Read both words with the class.", tier2="Hold a real circle card.", tell="“Look for straight sides. Are there any?”",
        watch="Circling square. Response: “Does it have corners?”"),
    _gd(intro="In this problem we name a shape with 4 sides.", steps=["Count the sides: 4.", "2 long and 2 short: a rectangle.", "Circle rectangle."], tools=[sh("rectangle")],
        point="Name a rectangle.", ell="Read both words with the class.", tier2="Lay 2 long and 2 short sticks on it.", tell="“Count the sides first.”",
        watch="Circling triangle. Response: “How many sides does a triangle have?”"),
    _gd(intro="In this problem we find the triangles.", steps=["Count the sides of each shape.", "3 sides: a triangle.", "Circle A and C."], tools=[sh("triangle")],
        point="Find triangles in different turns.", ell="Frame: “It has 3 sides. It is a triangle.”", tier2="Put a counter on each side.", tell="“C is turned. Count its sides.”",
        watch="Missing C. Response: “Turning does not change the name.”"),
    _gd(intro="In this problem we find the squares. Some are turned.", steps=["Count the sides of each shape.", "Are all 4 sides the same?", "Circle B and C."],
        tools=[sh("square", "rectangle")], point="★★ Squares in any turn; rectangles are not squares.", ell="Gesture: turn your hand for “turned”.",
        tier2="Turn a real square card to match each picture.", tell="“A square has 4 sides, all the same. Check the long thin one.”",
        watch="Circling a rectangle. Response: “Are all the sides the same length?”"),
    _gd(intro="In this problem we color the shapes by their names.", steps=["Find the triangles: 3 sides. Color them red.", "Find the squares: 4 sides the same. Color them blue.",
        "Find the rectangles: 2 long and 2 short sides. Color them green.", "Find the circles. Color them yellow."], tools=[sh("triangle", "square", "rectangle", "circle")],
        point="★★ Sort by name: the number and length of the sides name a shape, so a turned square is still blue.", ell="Put a red, blue, green and yellow crayon next to each name word.",
        tier2="Do one color at a time: find every triangle first.", tell="“Count the sides first. Then pick the color.”",
        watch="Coloring the turned square green. Response: “Are all 4 sides the same? It is a square: blue.”"),
    _gd(intro="In this problem we name a long thin shape.", steps=["Count the sides: 1, 2, 3.", "Write 3.", "3 sides: a triangle.", "Circle triangle."],
        tools=[{"k": "shapes2d", "shapes": [{"name": "triangle", "regular": False, "rotate": 90}], "show": ["sides"]}],
        point="★★ A long thin triangle on its side is still a triangle.", ell="Frame: “It has 3 sides. It is a triangle.”", tier2="Lay 3 sticks on the sides.",
        tell="“It is long and on its side. Count the sides.”", watch="Circling rectangle because it is long. Response: “How many sides?”"),
    _gd(intro="In this problem we check Laith. Laith says a turned square is not a square.", steps=["Count the sides: 4.", "Are they all the same? Yes.", "Circle false. Write 4."],
        tools=[{"k": "shapes2d", "shapes": [{"name": "square", "rotate": 45}], "show": ["sides"]}],
        point="★★★ Turning does not change the name.", ell="Frame: “False. It is still a square.”", tier2="Turn a real square card on its corner.",
        tell="“Turn your sheet. What do you see?”", watch="Agreeing with Laith. Response: “Turn it back. 4 sides, all the same.”", reveals="Names a square in any turn. Skip if overloaded."),
    _gd(intro="In this problem we find a flat shape on a cube.", steps=["Look at one face of the cube.", "4 sides, all the same.", "Circle square."],
        tools=[{"k": "shapes3d", "shapes": ["cube"]}, sh("square")],
        point="★★★ The faces of a cube are squares.", ell="Teach “face”: the flat part.", tier2="Press a real cube in play dough.",
        tell="“Look at one flat face.”", watch="Saying cube. Response: “The cube is solid. Its face is flat.”", reveals="Links 2D faces to 3D shapes. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="In this problem we name a turned shape.", steps=["Count the sides: 4.", "All the same: a square.", "Circle square."], tools=[sh("square")],
        point="Name a square in any turn.", reveals="4 sides, square. Names a shape in any turn.", ell="Read the task aloud once.",
        tier2="Read aloud; no other help.", watch="Circling triangle because it points up. Note it; do not correct during the exit ticket."),
    _gd(intro="In this problem we find the triangles.", steps=["Count the sides of each shape.", "Circle the shapes with 3 sides."], tools=[sh("triangle", "pentagon")],
        point="Count sides; reject a near-shape.", reveals="B and C. Students who circle A guess from the look; count sides tomorrow.", ell="Read the task aloud once.",
        tier2="Read aloud; no other help.", watch="Circling the house. Note it for tomorrow's warm-up."),
]): p["guide"] = g

# ---------- CCSS test gap (K G test Q2): color by shape, 4 kinds by a key, turned and different sizes (branch tgaps) ----------
from defs._tgaps import shape_mix, color_key
_MIX = [("triangle", 1, 0), ("square", .7, 0), ("circle", .6, 0), ("rectangle", 1, 90), ("triangle", .6, 180),
        ("square", 1, 45), ("rectangle", .8, 0), ("circle", 1, 0), ("triangle", .8, 30), ("square", .6, 20)]
_p = dict(stars=2, prompt="Color the shapes. Use the key.",
          svg=svg.stack(color_key(["triangle", "square", "rectangle", "circle"]), shape_mix(_MIX)),
          work=fr("Triangles red. Squares blue. Rectangles green. Circles yellow."),
          a="Red: 3 triangles. Blue: 3 squares (2 turned). Green: 2 rectangles (1 standing up). Yellow: 2 circles.",
          guide=_gd(intro="In this problem we color 10 shapes by a key. Some shapes are turned. Some are big and some are small.",
              point="★★ This is the assessment format: 4 kinds of shape, one color each. A shape keeps its name when it turns or changes size: "
                    "a turned square still has 4 equal sides; a rectangle standing up still has 2 long and 2 short sides.",
              steps=["Read the key: triangles red, squares blue, rectangles green, circles yellow.",
                     "Color all the triangles red: count 3 sides first.", "Color all the squares blue: 4 equal sides.",
                     "Color all the rectangles green: 2 long sides, 2 short sides.", "Color the circles yellow.",
                     "Check: every shape has a color."],
              tools=[sh("triangle", "square", "rectangle", "circle", show=()), sh({"name": "square", "rotate": 45}, {"name": "rectangle", "rotate": 90})],
              tell="“One shape at a time. Count the sides, then color.”",
              ell="Point to each key shape and say its name and color. Frame: “This is a ___. It has ___ sides.”",
              tier2="Give cut-out shapes. Turn a square: “Is it still a square? Count the sides.”",
              watch="Coloring the turned square as a triangle or a diamond. Response: “Count the sides. Are they all the same length?”"))
L["youdo"].insert(3, _p)   # the first ★★ always stays on the main sheet

# R7 (page cap: the last I Do is taught on the slides only)
L["ido"][-1]["sheet"] = False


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


def STICKS(n, name, extra=""):
    return S([f"Lay {n} straws or sticks on the shape, one on each side.", f"Count the sticks: {n}." + extra, f"{n} sides: a {name}."],
             ["Draw the shape.", "Number each side as you trace it.", f"Write {n} and the name."],
             f"“We count the straight sides to name it. {n} sides: a {name}.”", None)


def FIND(name, rule, letters, tools):
    return S([f"Give paper copies of the shapes.", f"Lay sticks on the sides of each one. {rule}", f"Put the {name}s in a hoop: {letters}."],
             ["Trace each shape with a finger.", "Write the number of sides in each one.", f"Ring the {name}s."],
             f"“{rule} Turning and size do not change the name.”", tools)


add_support(L, {
    "prereq": [
        S(["Hold a real cube and a paper square.", "Lay them on the table. Lift each one.", "The paper square is flat."], ["Draw the square.", "Draw a box for the cube."],
          "“A 2D shape is flat. A cube is solid.”", [{"k": "shapes3d", "shapes": ["cube"], "show": ["faces2d"]}, sh("square")]),
        S(["Lay 3 sticks on a paper triangle, one on each side.", "Count the sticks: 3."], ["Draw the triangle.", "Number each side: 1, 2, 3."], "“3 straight sides.”", [sh("triangle")]),
        S(["Lay 4 sticks on a paper square, one on each side.", "Count the sticks: 4."], ["Draw the square.", "Number each side: 1, 2, 3, 4."], "“4 straight sides.”", [sh("square")]),
    ],
    "ido": [
        S(["Hold a paper triangle upside down.", "Lay 3 sticks on its sides. Count: 3.", "Turn it the other way: still 3 sticks."], ["Draw the upside-down triangle.", "Number its sides: 1, 2, 3."],
          "“Upside down, it still has 3 straight sides: a triangle.”", [{"k": "shapes2d", "shapes": [{"name": "triangle", "rotate": 180}], "show": ["sides"]}]),
        S(["Lay 4 equal sticks round each square card.", "Turn card C back: it is a square.", "B needs 2 long and 2 short sticks: a rectangle."], ["Draw the 4 shapes.", "Mark each side long or short.", "Ring the ones with 4 equal sides: A and C."],
          "“4 sides, all the same: a square, in any turn.”", [sh("square", "rectangle", {"name": "square", "rotate": 45})]),
    ],
    "wedo": [
        FIND("circle", "A circle is round all the way, with no straight sides.", "A and D", [sh("circle", "oval", "semicircle")]),
        FIND("triangle", "3 sticks: a triangle.", "A and C", [sh("triangle", "pentagon", {"name": "triangle", "rotate": 180})]),
        S(["Lay sticks on the sides of the house shape.", "Count the sticks: 5.", "A triangle needs only 3 sticks."], ["Draw the house.", "Number its sides: 1 to 5."],
          "“It has 5 sides, so it is not a triangle. Reem is wrong.”", [sh("pentagon", "triangle")]),
        S(["Press the end of a real can in play dough.", "Look at the print: round and flat."], ["Draw round the end of a can on paper.", "Name it: circle."],
          "“The flat end of the can is a circle.”", [{"k": "shapes3d", "shapes": ["cylinder"], "show": ["faces2d"]}, sh("circle")]),
    ],
    "youdo": [
        S(["Hold a paper circle.", "Run a finger round it: no corners, no straight sides."], ["Draw round a circle card.", "Write circle."], "“Round all the way: a circle.”", [sh("circle")]),
        S(["Lay 2 long and 2 short sticks on the shape.", "Count: 4 sides."], ["Draw the shape.", "Mark the 2 long sides and the 2 short sides."], "“4 sides, 2 long and 2 short: a rectangle.”", [sh("rectangle")]),
        FIND("triangle", "3 sticks: a triangle.", "A and C", [sh("triangle", "square", "right triangle", "circle")]),
        S(["Give cut-out shapes like the picture.", "Lay sticks on each one and count the sides.", "Put each one on its color in the key."], ["Draw the key: 4 shapes, 4 colors.", "Write the number of sides in each shape, then color."],
          "“Count the sides, then color. Turned or small, the name stays the same.”", [sh("triangle", "square", "rectangle", "circle", show=())]),
        FIND("square", "4 equal sticks: a square. 2 long and 2 short: a rectangle.", "B and C", [sh({"name": "square", "rotate": 20}, "square", "rectangle")]),
        S(["Give cut-out copies of the 8 shapes.", "Lay sticks on each one and count the sides.", "Sort them into 4 hoops: triangles, squares, rectangles, circles."], ["Write the number of sides in each shape.", "Color by the number of sides."],
          "“The sides name the shape, so the color follows the name.”", [sh("triangle", "square", "rectangle", "circle")]),
        dict(STICKS(3, "triangle", " It is long and on its side."), tools=[{"k": "shapes2d", "shapes": [{"name": "triangle", "regular": False, "rotate": 90}], "show": ["sides"]}]),
        S(["Hold a square card on its corner.", "Lay 4 equal sticks on it.", "Turn it back: still a square."], ["Draw the turned square.", "Mark each side the same."],
          "“Turning does not change the name. Laith is wrong.”", [{"k": "shapes2d", "shapes": [{"name": "square", "rotate": 45}], "show": ["sides"]}]),
        S(["Press a face of a real cube in play dough.", "Count the sides of the print: 4, all the same."], ["Draw round a face of a cube.", "Write square."],
          "“Each flat face of a cube is a square.”", [{"k": "shapes3d", "shapes": ["cube"], "show": ["faces2d"]}, sh("square")]),
    ],
    "exit": [
        S(["Hold a square card on its corner.", "Lay 4 equal sticks on it. Count: 4."], ["Draw the turned square.", "Number its sides: 1 to 4."],
          "“4 sides, all the same: a square.”", [{"k": "shapes2d", "shapes": [{"name": "square", "rotate": 45}], "show": ["sides"]}]),
        FIND("triangle", "3 sticks: a triangle.", "B and C", [sh("pentagon", "triangle", {"name": "triangle", "regular": False})]),
    ],
})
for sec in ("prereq", "ido", "wedo", "youdo", "exit"):
    for p in L[sec]:
        assert "gsupport" in str(p["guide"])

L["warm4_guides"] = [
    _gd(intro="In this box we add 3 and 2.", steps=["Show 3 fingers.", "Put up 2 more.", "Count all: 5."],
        point="Adding puts 2 parts together: 3 and 2 make 5.", ell="Frame: “3 plus 2 is equal to 5.”", tier2="Use 3 and 2 cubes.",
        watch="Writing 1 (takes away). Response: “Plus means put together.”", tools=[{"k": "fingers", "n": 5}, {"k": "partwhole", "whole": 5, "parts": [3, 2]}],
        support=S(["Put 3 red and 2 yellow counters in a row.", "Count all: 5."], ["Draw 3 dots and 2 dots.", "Count all: 5."],
                  "“3 and 2 more is 5.”", [{"k": "tenframe", "count": 5}, {"k": "partwhole", "whole": 5, "parts": [3, 2]}])),
    _gd(intro="In this box we count counters.", steps=["Touch each counter once.", "Say one number for each.", "Write the last number: 8."],
        point="The last number we say tells how many: 8.", ell="Frame: “There are 8 counters.”", tier2="Put real counters on a ten frame.",
        watch="Counting a counter twice. Response: “Touch each one once.”", tools=[{"k": "tenframe", "count": 8}],
        support=S(["Put 8 counters on a ten frame.", "Move each one as you count: 1 to 8."], ["Draw a ten frame with 8 dots.", "2 squares are empty: 8."],
                  "“The last number tells how many: 8.”", [{"k": "tenframe", "count": 8}])),
    _gd(intro="In this box we find the bigger number.", steps=["Read 6 and 8.", "Find them on a number track.", "8 comes later: circle 8."],
        point="On a number track the bigger number comes later. 8 is more than 6.", ell="Frame: “8 is bigger than 6.”", tier2="Build towers of 6 and 8. Which is taller?",
        watch="Circling 6. Response: “Bigger means more. Which tower is taller?”", tools=[{"k": "compare", "a": 6, "b": 8}],
        support=S(["Build a tower of 6 cubes and a tower of 8.", "Stand them side by side.", "The taller tower is 8: bigger."], ["Draw a track 0 to 10.", "Ring 6 and 8. 8 comes later."],
                  "“The bigger number has more: 8.”", [{"k": "compare", "a": 6, "b": 8}, {"k": "numbertrack", "from": 0, "to": 10}])),
    _gd(intro="In this box we count in 10s.", steps=["Say 10, 20, 30.", "Say the next ten.", "Write 40."],
        point="Counting in 10s adds 1 ten each time: 3 tens, then 4 tens.", ell="Frame: “10, 20, 30, 40.”", tier2="Count bundles of 10 straws.",
        watch="Writing 31. Response: “We count in 10s, not 1s.”", tools=[{"k": "hundred", "multiples": 10, "window": [1, 50]}],
        support=S(["Lay out bundles of 10 straws one at a time: 10, 20, 30.", "Add 1 more bundle: 40."], ["Point down the last column of the hundred square: 10, 20, 30.", "The next one: 40."],
                  "“1 more ten each time: 40.”", [{"k": "bundles", "tens": 4, "ones": 0}, {"k": "hundred", "multiples": 10, "window": [1, 50]}])),
]

# ---------- best tools (27 Nov; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# Naming 2D shapes by their sides and corners (not by how they are turned): the 2D shapes tool with the problem's shapes
# (tap to number sides, turn them) first; the geoboard (planned: stretch a band round the shape, the virtual twin of
# laying sticks on each side) second; sorting the shapes into hoops by name (sorter) or pattern-block pieces third.
# Faces of solids: the 3D shape with its flat faces shown as 2D shapes.
from lessons import set_best, set_support_tools  # noqa: E402
S2 = lambda *s, show=("sides", "vertices"): {"k": "shapes2d", "shapes": list(s), "show": list(show)}
GB = lambda *shapes: {"k": "geoboard", "size": 5, "shapes": [list(map(list, s)) for s in shapes], "show": ["sides"]}
TRI, SQ, REC, PEN = [[0, 0], [4, 0], [2, 3]], [[0, 0], [3, 0], [3, 3], [0, 3]], [[0, 0], [4, 0], [4, 2], [0, 2]], [[0, 0], [4, 0], [4, 2], [2, 4], [0, 2]]
TRI_D = [[0, 3], [4, 3], [2, 0]]
TURN = [[2, 0], [4, 2], [2, 4], [0, 2]]
SO = lambda items, groups: {"k": "sorter", "items": items, "groups": groups}
F3 = lambda s: {"k": "shapes3d", "shapes": [s], "show": ["faces2d"]}
set_best(L, {
    "warm": [
        [{"k": "tenframe", "count": 3, "count2": 2}, {"k": "fingers", "n": 5}, {"k": "partwhole", "whole": "?", "parts": [3, 2], "answer": 5}],
        [{"k": "tenframe", "count": 8}, {"k": "countmat", "n": 8, "kind": "cube", "layout": "array"}, {"k": "fingers", "n": 8}],
        [{"k": "compare", "a": 6, "b": 8}, {"k": "cube", "towers": [6, 8]}, {"k": "numbertrack", "from": 0, "to": 10, "marker": 8}],
        [{"k": "hundred", "multiples": 10, "window": [1, 50]}, {"k": "bundles", "tens": 4, "ones": 0}, {"k": "numberline", "from": 0, "to": 50, "step": 10, "marks": [{"at": 40, "show": "?", "answer": 40}]}],
    ],
    "prereq": [
        [{"k": "shapes3d", "shapes": ["cube"], "show": ["faces2d"]}, S2("square"), SO(["cube", "square", "ball", "circle"], ["flat", "solid"])],
        [S2("triangle"), GB(TRI), {"k": "patternblocks", "pieces": ["triangle"]}],
        [S2("square"), GB(SQ), {"k": "patternblocks", "pieces": ["square"]}],
    ],
    "ido": [
        [S2({"name": "triangle", "rotate": 180}, show=["sides"]), GB(TRI_D), S2("triangle", {"name": "triangle", "rotate": 90}, show=["sides"])],
        [S2("square", "rectangle", {"name": "square", "rotate": 45}), GB(SQ, REC), SO(["square", "rectangle", "turned square"], ["square", "not a square"])],
    ],
    "wedo": [
        [S2("circle", "oval", "semicircle"), SO(["circle", "square", "oval", "circle"], ["circle", "not a circle"]), {"k": "patternblocks", "pieces": ["square", "triangle"]}],
        [S2("triangle", "pentagon", {"name": "triangle", "rotate": 180}), GB(TRI, PEN), SO(["triangle", "pentagon", "upside-down triangle"], ["triangle", "not a triangle"])],
        [S2("pentagon", "triangle"), GB(PEN, TRI)],
        [{"k": "shapes3d", "shapes": ["cylinder"], "show": ["faces2d"]}, S2("circle", "square")],
    ],
    "youdo": [
        [S2("circle"), S2("circle", "square", show=["vertices"])],
        [S2("rectangle"), GB(REC), {"k": "patternblocks", "pieces": ["square", "square"]}],
        [S2("triangle", "square", "right triangle", "circle"), GB(TRI, [[0, 0], [0, 3], [3, 0]]), SO(["triangle", "square", "right triangle", "circle"], ["triangle", "not a triangle"])],
        [S2("triangle", "square", "rectangle", "circle", {"name": "square", "rotate": 45}, {"name": "rectangle", "rotate": 90}), SO(["triangle", "square", "rectangle", "circle"], ["triangle", "square", "rectangle", "circle"]), GB(TURN, REC)],
        [S2({"name": "square", "rotate": 20}, "square", "rectangle"), GB(SQ, REC), SO(["turned square", "square", "rectangle"], ["square", "not a square"])],
        [SO(["triangle", "square", "rectangle", "circle", "triangle", "square", "rectangle", "circle"], ["triangle", "square", "rectangle", "circle"]), S2("triangle", "square", "rectangle", "circle"), GB(TRI, SQ)],
        [S2({"name": "triangle", "regular": False, "rotate": 90}, show=["sides"]), GB([[0, 0], [4, 1], [0, 2]]), S2("triangle", "rectangle")],
        [S2({"name": "square", "rotate": 45}, show=["sides"]), GB(TURN), {"k": "patternblocks", "pieces": ["square"]}],
        [F3("cube"), S2("circle", "triangle", "square")],
    ],
    "exit": [
        [S2({"name": "square", "rotate": 45}, show=["sides"]), GB(TURN), S2("square", "triangle")],
        [S2("pentagon", "triangle", {"name": "triangle", "regular": False}), GB(PEN, TRI), SO(["pentagon", "triangle", "long triangle"], ["triangle", "not a triangle"])],
    ],
})
set_support_tools(L, {
    "warm": [
        ({"k": "counters", "n": 5, "rows": 5}, {"k": "dotcards", "n": 5, "layout": "line", "parts": [3, 2]}),
        ({"k": "tenframe", "count": 8}, {"k": "tenframe", "count": 8}),
        ({"k": "cube", "towers": [6, 8]}, {"k": "numbertrack", "from": 0, "to": 10, "marker": 6}),
        ({"k": "bundles", "tens": 4, "ones": 0}, {"k": "hundred", "multiples": 10, "window": [1, 50]}),
    ],
    "prereq": [({"k": "shapes3d", "shapes": ["cube"], "show": ["faces2d"]}, S2("square")), (GB(TRI), S2("triangle")), (GB(SQ), S2("square"))],
    "ido": [(GB(TRI_D), S2({"name": "triangle", "rotate": 180}, show=["sides"])), (GB(SQ, REC), S2("square", "rectangle", {"name": "square", "rotate": 45}))],
    "wedo": [(SO(["circle", "square", "oval", "circle"], ["circle", "not a circle"]), S2("circle", "oval", "semicircle")), (GB(TRI, PEN), S2("triangle", "pentagon", {"name": "triangle", "rotate": 180})),
             (GB(PEN), S2("pentagon", "triangle")), ({"k": "shapes3d", "shapes": ["cylinder"], "show": ["faces2d"]}, S2("circle"))],
    "youdo": [({"k": "patternblocks", "pieces": ["square", "triangle"]}, S2("circle")), (GB(REC), S2("rectangle")), (GB(TRI, [[0, 0], [0, 3], [3, 0]]), S2("triangle", "square", "right triangle", "circle")),
              (SO(["triangle", "square", "rectangle", "circle"], ["triangle", "square", "rectangle", "circle"]), S2("triangle", "square", "rectangle", "circle")),
              (GB(SQ, REC), S2({"name": "square", "rotate": 20}, "square", "rectangle")),
              (SO(["triangle", "square", "rectangle", "circle", "triangle", "square", "rectangle", "circle"], ["triangle", "square", "rectangle", "circle"]), S2("triangle", "square", "rectangle", "circle")),
              (GB([[0, 0], [4, 1], [0, 2]]), S2({"name": "triangle", "regular": False, "rotate": 90}, show=["sides"])), (GB(TURN), S2({"name": "square", "rotate": 45}, show=["sides"])),
              (F3("cube"), S2("square"))],
    "exit": [(GB(TURN), S2({"name": "square", "rotate": 45}, show=["sides"])), (GB(PEN, TRI), S2("pentagon", "triangle", {"name": "triangle", "regular": False}))],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'tenframe', 'count': 3, 'count2': 2}),
        dict(mode='hold_up', card='fingers', prompt='Show how many counters with your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8', tool={'k': 'tenframe', 'count': 8}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[6, 8], answer=8, correct_when='Points to or taps 8: 8', tool={'k': 'compare', 'a': 6, 'b': 8}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[30, 40, 50], answer=40, correct_when='Shows the 40 card: 40', tool={'k': 'hundred', 'multiples': 10, 'window': [1, 50]}),
    ],
    "prereq": [
        dict(mode='point', prompt='Point to the flat shape.', at='right', correct_when='Points to the green square (right)', tool={'k': 'shapes3d', 'shapes': ['cube'], 'show': ['faces2d']}),
        dict(mode='hold_up', card='fingers', prompt='Show how many sides with your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3', tool={'k': 'shapes2d', 'shapes': ['triangle'], 'show': ['sides', 'vertices']}),
        dict(mode='hold_up', card='fingers', prompt='Show how many sides with your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'shapes2d', 'shapes': ['square'], 'show': ['sides', 'vertices']}),
    ],
    "ido": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3 sides · triangle', tool={'k': 'shapes2d', 'shapes': [{'name': 'triangle', 'rotate': 180}], 'show': ['sides']}),
        dict(mode='point', prompt='Point to the squares.', correct_when='Points to A and C', tool={'k': 'shapes2d', 'shapes': ['square', 'rectangle', {'name': 'square', 'rotate': 45}], 'show': ['sides', 'vertices']}),
    ],
    "wedo": [
        dict(mode='point', prompt='Point to the circles.', correct_when='Points to A and D', tool={'k': 'shapes2d', 'shapes': ['circle', 'oval', 'semicircle'], 'show': ['sides', 'vertices']}),
        dict(mode='point', prompt='Point to the triangles.', correct_when='Points to A and C', tool={'k': 'shapes2d', 'shapes': ['triangle', 'pentagon', {'name': 'triangle', 'rotate': 180}], 'show': ['sides', 'vertices']}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Reem right?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): False. It has 5 sides.', tool={'k': 'shapes2d', 'shapes': ['pentagon', 'triangle'], 'show': ['sides', 'vertices']}),
        dict(mode='point', prompt='Point to the flat shape on the end of the can.', correct_when='Points to circle', tool={'k': 'shapes3d', 'shapes': ['cylinder'], 'show': ['faces2d']}),
    ],
    "youdo": [
        dict(mode='point', prompt='Point to the answer.', correct_when='Points to circle', tool={'k': 'shapes2d', 'shapes': ['circle'], 'show': ['sides', 'vertices']}),
        dict(mode='point', prompt='Point to the answer.', correct_when='Points to rectangle', tool={'k': 'shapes2d', 'shapes': ['rectangle'], 'show': ['sides', 'vertices']}),
        dict(mode='point', prompt='Point to the triangles.', correct_when='Points to A and C', tool={'k': 'shapes2d', 'shapes': ['triangle', 'square', 'right triangle', 'circle'], 'show': ['sides', 'vertices']}),
        dict(mode='point', prompt='Point to the shapes.', correct_when='Points to Red: 3 triangles. Blue: 3 squares (2 turned). Green: 2 rectangles (1 standing up). ...', tool={'k': 'shapes2d', 'shapes': ['triangle', 'square', 'rectangle', 'circle', {'name': 'square', 'rotate': 45}, {'name': 'rectangle', 'rotate': 90}], 'show': ['sides', 'vertices']}),
        dict(mode='tap', card='word', prompt='Point to the squares.', choices=['A', 'B', 'C', 'D'], answers=['B', 'C'], correct_when='Points to B and C', tool={'k': 'shapes2d', 'shapes': [{'name': 'square', 'rotate': 20}, 'square', 'rectangle'], 'show': ['sides', 'vertices']}),
        dict(mode='point', prompt='Point to the shapes.', correct_when='Points to red: the 2 triangles · blue: the 2 squares (one turned) · green: the 2 rectangles (one ...', tool={'k': 'sorter', 'items': ['triangle', 'square', 'rectangle', 'circle', 'triangle', 'square', 'rectangle', 'circle'], 'groups': ['triangle', 'square', 'rectangle', 'circle']}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3 sides · triangle', tool={'k': 'shapes2d', 'shapes': [{'name': 'triangle', 'regular': False, 'rotate': 90}], 'show': ['sides']}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Laith right?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): False. It is a square. It has 4 sides, all the same.', tool={'k': 'shapes2d', 'shapes': [{'name': 'square', 'rotate': 45}], 'show': ['sides']}),
        dict(mode='point', prompt='Point to the flat shape on the cube.', correct_when='Points to square', tool={'k': 'shapes3d', 'shapes': ['cube'], 'show': ['faces2d']}),
    ],
    "exit": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4 sides · square', tool={'k': 'shapes2d', 'shapes': [{'name': 'square', 'rotate': 45}], 'show': ['sides']}),
        dict(mode='tap', card='word', prompt='Point to the triangles.', choices=['A', 'B', 'C'], answers=['B', 'C'], correct_when='Points to B and C', tool={'k': 'shapes2d', 'shapes': ['pentagon', 'triangle', {'name': 'triangle', 'regular': False}], 'show': ['sides', 'vertices']}),
    ],
})
