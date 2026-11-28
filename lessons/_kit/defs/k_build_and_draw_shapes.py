"""Kindergarten · Build and draw shapes.
Custom CCSS lesson #3 (K.G.B.5: model shapes in the world by building shapes from components, e.g. sticks and clay
balls, and drawing shapes). No White Rose step exists. The site lists no Essential Element for K.G.B.5, so the
Tier 2 access notes use concrete building (real straws and play dough) and tracing before free drawing.
Pictures are our own: shapes built from sticks with clay balls at the corners, piles of sticks and balls, dot paper."""
import svg
from lessons import _gd
from defs._k_w09 import trk
from defs._cc_b1 import w4, sticks, kit, dotgrid, outline, fr, choices, vis, big, TRI, SQ, RECT, HEX, PENT

TF = '<p class="frame"><span class="pick">True</span> <span class="pick">False</span></p>'
TRI2 = [(0, 0), (1.2, 0.5), (0.2, 1.1)]           # a triangle turned a new way
BOXT = [(1, 1), (5, 1), (5, 4), (1, 4)]            # rectangle on dot paper (4 by 3)


def sh(kind):
    return {"tri": {"k": "shapes2d", "shape": "triangle", "show": ["sides", "vertices"]},
            "sq": {"k": "shapes2d", "shape": "square", "show": ["sides", "vertices"]},
            "rect": {"k": "shapes2d", "shape": "rectangle", "show": ["sides", "vertices"]},
            "hex": {"k": "shapes2d", "shape": "hexagon", "show": ["sides", "vertices"]},
            "pent": {"k": "shapes2d", "shape": "pentagon", "show": ["sides", "vertices"]}}[kind]


DOTS = {"k": "dots"}

W4, WARM = w4([
    dict(q=big("4 + 1 = {B}"), a="5", slide="4 + 1 = ___", strand="Add", when="fluency", calc=True),
    dict(q=f'Circle the <b>longer</b> line.{vis(svg.two_lines(True))}', a="the top line", slide="Circle the longer line.", strand="Length", when="last month"),
    dict(q=f'Count backwards.{vis(trk([20, 19, 18, None], cell=56, h=56, fs=30))}', a="17", slide="Count backwards: 20, 19, 18, ___", strand="Counting", when="last term"),
    dict(q=f'Count. How many?{vis(svg.frames(1, 5, cell=20))}{big("{B}")}', a="15", slide="1 full ten frame and 5 more. How many?", strand="Place value", when="last term"),
])

L = dict(
    id="K_Build_and_draw_shapes", warm_h=30, check_h=46,
    tools=["shapes2d", "dots", "grid", "counters"],
    grade="Kindergarten",
    title="Build and draw shapes",
    ican="I can build shapes with sticks and clay, and draw shapes.",
    ccss="K.G.B.5",
    wrm="Custom CCSS lesson · #3",
    warm_domains=["Add", "Length", "Counting", "Place value"],
    warm4=W4, warm=WARM,
    prereq=[
        dict(q=f'Circle the <b>square</b>.{vis(svg.shapes_row())}', a="the square (2nd shape)", slide="Circle the square."),
        dict(q=f'Count the sides.{vis(outline(TRI, 70))}{big("{B}")}', a="3", slide="How many sides does a triangle have?"),
        dict(q=f'Count the corners.{vis(outline(SQ, 60, "green"))}{big("{B}")}', a="4", slide="How many corners does a square have?"),
    ],
    intro=dict(
        vocab=[("side", "a straight edge of a shape"), ("corner", "where 2 sides meet"), ("build", "make a shape with sticks and clay")],
        svg=svg.side_by_side(sticks(TRI, 120), outline(TRI, 120), gap=40),
        rule="Each stick is a side. Each clay ball is a corner.",
        stem="I used ___ sticks and ___ balls. I made a ___.",
    ),
    ido=[
        dict(prompt="1. Count the sides. 2. Circle the shape.", svg=sticks(TRI, 140), work=fr("{S} sides") + choices(["triangle", "square"]),
             a="3 sticks · triangle", notes="DO: Touch each stick: 1, 2, 3. Touch each ball: 1, 2, 3. SAY: “I used 3 sticks and 3 balls. I made a triangle.”"),
        dict(prompt="Complete the square. Draw the last side.", svg=sticks(SQ, 130, missing=(2,)), a="a line along the dashed side",
             notes="THINK ALOUD: “A square has 4 sides. I see 3 sticks. 1 is missing.” Draw it along the dashed line, ball to ball."),
    ],
    wedo=[
        dict(prompt="Count the sticks and balls. Circle the shape you can build.", svg=kit(4, 4), work=choices(["triangle", "square"]), a="square (4 sticks, 4 balls)",
             notes="Partners: A counts the sticks, B counts the balls. ASK: “How many sides does a square have?”"),
        dict(prompt="1. Count the sides. 2. Circle the shape.", svg=sticks(RECT, 160), work=fr("{S} sides") + choices(["rectangle", "triangle"]), a="4 sticks · rectangle",
             notes="ASK: “Are all the sticks the same?” (No: 2 long, 2 short.) It is a rectangle."),
        dict(prompt="Draw a square. Use the dots.", svg=dotgrid(5, 4, 40), a="any square, for example 2 dots by 2 dots",
             notes="Model: start at a dot. Go 2 across, 2 down, 2 back, 2 up. ASK: “Are the 4 sides the same?”"),
        dict(prompt="Count the sides.", svg=sticks(HEX, 130), work=fr("{S} sides"), a="6 sticks (a hexagon)",
             notes="Choral count with a finger on each stick. SAY: “6 sides. It is a hexagon.”"),
    ],
    youdo=[
        dict(stars=1, prompt="Count the sides.", svg=sticks(TRI2, 130), work=fr("{S} sides"), a="3"),
        dict(stars=1, prompt="Complete the triangle. Draw the last side.", svg=sticks(TRI, 130, missing=(1,)), a="a line along the dashed side"),
        dict(stars=1, prompt="Count the sticks and balls. Circle the shape you can build.", svg=kit(3, 3), work=choices(["triangle", "square"]), a="triangle"),
        dict(stars=2, prompt="Draw over the dashed lines. Count the sides.", svg=dotgrid(6, 5, 38, dashed=[BOXT]), work=fr("{S} sides"), a="a rectangle · 4 sides"),
        dict(stars=2, prompt="Count the sides.", svg=sticks(PENT, 130), work=fr("{S} sides"), a="5 sticks (a pentagon)"),
        dict(stars=2, prompt="Draw a triangle. Use the dots.", svg=dotgrid(5, 4, 40), a="any triangle: 3 straight sides, 3 corners"),
        dict(stars=3, prompt="Circle True or False. Tiny says: “I can build a square with 3 sticks.”", svg=kit(3, 4), work=TF + fr("{S} sticks"),
             a="False. A square needs 4 sticks."),
        dict(stars=3, prompt="Draw a shape with 4 sides. It is not a square.", svg=dotgrid(6, 4, 38), a="for example a rectangle 3 dots by 1 dot"),
    ],
    exit=[
        dict(wide=True, prompt="1. Count the sides. 2. Circle the shape.", svg=sticks(SQ, 120), work=fr("{S} sides") + choices(["triangle", "square"]), a="4 sticks · square"),
        dict(wide=True, prompt="Draw a rectangle. Use the dots.", svg=dotgrid(6, 3, 40), a="any rectangle: 2 long sides, 2 short sides"),
    ],
)
L["student_intro"] = "In this lesson we will build shapes with sticks and clay, and draw shapes on dot paper."

L["guide_src"] = "Awsaj custom guide (Guide D format) · K.G.B.5"
L["guide_url"] = ""
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>We build shapes from sticks (sides) and clay balls (corners), then draw them: “I used ___ sticks and ___ balls. I made a ___.”</p>
<div class="dnm"><b>Do not miss:</b> the number of sticks is the number of sides; the sides must meet at the corners (no gaps).</div>
<h4>Key model</h4><p>Real straws or craft sticks and play dough balls; dot paper for drawing.</p>
<h4>Avoid</h4><p>Curved shapes (circles cannot be built from sticks). Naming more than 6 sides.</p>
<h4>Standard</h4><p>K.G.B.5 Model shapes in the world by building shapes from components and drawing shapes. The site lists no EE for this standard.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: add, length, counting, place value.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Name a square.</li><li>Count the sides of a triangle.</li><li>Count the corners of a square.</li></ul>
<div class="dnm"><b>Gate:</b> if a student cannot count sides, trace each side with a finger and count aloud first.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>side</b> = a straight edge of a shape</li><li><b>corner</b> = where 2 sides meet</li><li><b>build</b> = make a shape with sticks and clay</li></ul>
<h4>Teacher words</h4><ul><li>“Each stick is a side.”</li><li>“Each ball is a corner.”</li><li>“Do the sides meet? No gaps.”</li></ul>
<h4>Routine</h4><p>Build it with real sticks, then look at the picture, then draw it. Choral, partner, alone.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Build a triangle; count sticks and balls; name it.</li><li>Finish a square: find the missing side.</li></ol>
<h4>Watch for</h4><ul><li><b>Sides do not meet:</b> “Go from dot to dot. The sides meet at a corner.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>A gives B some sticks. B builds a shape and says the stem. Swap.</p>
<h4>Watch for</h4><ul><li><b>Calls a rectangle a square:</b> “Are all 4 sides the same?”</li><li><b>Counts a stick twice:</b> “Start at the red stick. Go around once.”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep sticks and play dough on the tables. Read each question aloud.</p>
<h4>Skip if overloaded</h4><p>Protect: count the sticks, finish a shape, draw over dashed lines. Leave Tiny and the “not a square” drawing until secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>4 sticks, square. Shows: links sticks to sides and names the shape.</li><li>Draws a rectangle. Shows: draws 4 straight sides that meet.</li></ul>
<h4>Show call</h4><p>Show a drawn triangle with a gap at one corner. “Is it a triangle? How do you know?” (Not yet: the sides must meet.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“I used ___ sticks and ___ balls. I made a ___.”</p><h4>Support</h4><p>Real sticks or straws and play dough; dot paper; a shape card to copy.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    tier2="Read every box aloud. Help: fingers for 4 + 1; put a cube line next to each line; count back on a number track; count the full frame as 10.")
for p, g in zip(L["prereq"], [
    _gd(intro="In this problem we find the square.", steps=["Look at each shape.", "Find 4 sides that are the same.", "Circle the square."], tools=[sh("sq")],
        point="Name a square.", say="“Which one is a square?”", ell="Point and name: circle, square, triangle.", tier2="Hold a real square tile next to the picture.",
        watch="Circling the triangle. Response: “Count the sides. A square has 4.”"),
    _gd(intro="In this problem we count the sides of a triangle.", steps=["Trace each side with a finger.", "Count: 1, 2, 3.", "Write 3."], tools=[sh("tri")],
        point="Count sides.", say="“Trace and count.”", ell="Gesture: slide a finger along a side for “side”.", tier2="Lay 3 sticks on the triangle.",
        watch="Counting the corners too (6). Response: “Count only the straight edges.”", stuck="Gate: trace and count sides on a real shape first."),
    _gd(intro="In this problem we count the corners of a square.", steps=["Touch each corner.", "Count: 1, 2, 3, 4.", "Write 4."], tools=[sh("sq")],
        point="Count corners.", say="“Touch each corner.”", ell="Gesture: pinch the corner for “corner”.", tier2="Put a counter on each corner.",
        watch="Counting a corner twice. Response: “Start at the top. Go around once.”"),
]): p["guide"] = g
L["learn_guide"] = _gd(intro="In this part we learn 3 words: side, corner and build.", point="A stick is a side. A clay ball is a corner.",
                       ell="Pre-teach 3 words: side, corner, build. Show each with real sticks and play dough.",
                       student="“I used ___ sticks and ___ balls. I made a ___.” Rehearse: choral, partner, on your own.",
                       tier2="Build with real sticks first. Then look at the picture. Then draw.")
for p, g in zip(L["ido"], [
    _gd(intro="In this problem we count the sticks in a shape.", steps=["Touch each stick: 1, 2, 3.", "Touch each ball: 1, 2, 3.", "Say: “I made a triangle.”", "Circle triangle."],
        tools=[sh("tri")], point="Sticks are sides: each straight stick is 1 side and each ball is where 2 sides meet, so 3 sticks make a 3-sided shape.", say="“Each stick is a side.”", student="“I used 3 sticks and 3 balls. I made a triangle.”", ell="Point to each stick as the class counts.",
        tier2="Build it with 3 real sticks.", watch="Writing 6 (sticks and balls). Response: “Count only the sticks.”"),
    _gd(intro="In this problem we finish a square.", steps=["Count the sticks: 3.", "A square has 4 sides.", "Draw the missing side, ball to ball."], tools=[sh("sq")],
        point="A shape needs all its sides: a square is closed, so with 3 sticks there is a gap until the 4th side joins the corners.", say="“What is missing?”", student="“A square has 4 sides.”", ell="Frame: “1 side is missing.”", tier2="Give the 4th real stick to place.",
        watch="Drawing a curved line. Response: “A side is straight. Use a ruler edge.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="In this problem we choose a shape to build.", steps=["Count the sticks: 4.", "Count the balls: 4.", "A square has 4 sides.", "Circle square."], tools=[sh("sq")],
        point="Match sticks to a shape: the number of sticks is the number of sides, so 4 sticks can build a 4-sided shape.", say="“How many sides does a square have?”", student="“4 sticks make a square.”", ell="Partners count together.",
        tier2="Build with 4 real sticks.", watch="Circling triangle. Response: “A triangle has 3 sides. Here are 4 sticks.”"),
    _gd(intro="In this problem we build a rectangle.", steps=["Count the sticks: 4.", "Look: 2 long, 2 short.", "Circle rectangle."], tools=[sh("rect")],
        point="A rectangle: 4 sides, 2 long and 2 short; the side lengths, not the number of sides, tell it from a square.", say="“Are all the sticks the same?”", student="“I used 4 sticks. I made a rectangle.”", ell="Gesture: long arms, short arms.",
        tier2="Use 2 long and 2 short real sticks.", watch="Saying square. Response: “Are all 4 sides the same?”"),
    _gd(intro="In this problem we draw a square on dot paper.", steps=["Start at a dot.", "Go 2 across.", "Go 2 down, 2 back, 2 up."], tools=[DOTS, sh("sq")],
        point="Draw a square: the dots let us count, so we can make all 4 sides the same length.", say="“Make the 4 sides the same.”", student="“My square has 4 sides.”", ell="Count the dots aloud: 1, 2.",
        tier2="Give dashed lines to draw over first.", watch="Sides of different lengths. Response: “Count the dots on each side.”"),
    _gd(intro="In this problem we count the sticks in a hexagon.", steps=["Start at the top stick.", "Touch each stick: 1 to 6.", "Write 6."], tools=[sh("hex")],
        point="More sides: a hexagon has 6.", say="“Go around once.”", student="“I used 6 sticks.”", ell="Teach “hexagon”: 6 sides.",
        tier2="Mark the first stick with a counter.", watch="Counting a stick twice. Response: “Start at the counter. Stop when you get back.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem we count the sticks in a turned triangle.", steps=["Touch each stick.", "Count: 1, 2, 3.", "Write 3."], tools=[sh("tri")],
        point="★ Count sticks (sides).", tell="“Turned shapes have the same sides.”", ell="Frame: “I see 3 sticks.”", tier2="Lay real sticks on the picture.", watch="Writing 6. Response: “Count only the sticks.”"),
    _gd(intro="In this problem we finish a triangle.", steps=["Count the sticks: 2.", "A triangle has 3 sides.", "Draw the last side, ball to ball."], tools=[sh("tri")],
        point="★ Finish a shape.", tell="“Draw a straight line from ball to ball.”", ell="Frame: “1 side is missing.”", tier2="Draw over the dashes.", watch="Curved line. Response: “Sides are straight.”"),
    _gd(intro="In this problem we choose the shape we can build.", steps=["Count the sticks: 3.", "Count the balls: 3.", "Circle triangle."], tools=[sh("tri")],
        point="★ Match sticks to a shape.", tell="“How many sticks? How many sides?”", ell="Read the choices aloud.", tier2="Build with 3 real sticks.", watch="Circling square. Response: “A square needs 4 sticks.”"),
    _gd(intro="In this problem we draw a rectangle.", steps=["Draw over the dashed lines.", "Go dot to dot.", "Count the sides: 4."], tools=[DOTS, sh("rect")],
        point="★★ Draw a rectangle.", tell="“Stay on the dashes.”", ell="Say “side” for each line.", tier2="Hand over hand for the first side.", watch="Writing 2 (long sides only). Response: “Count all 4 sides.”"),
    _gd(intro="In this problem we count the sticks in a pentagon.", steps=["Start at the top stick.", "Touch each stick: 1 to 5.", "Write 5."], tools=[sh("pent")],
        point="★★ Count 5 sides.", tell="“Go around once.”", ell="Teach “pentagon”: 5 sides.", tier2="Mark the first stick with a counter.", watch="Writing 6. Response: “Stop when you get back to the start.”"),
    _gd(intro="In this problem we draw a triangle.", steps=["Choose 3 dots.", "Draw a straight line between each pair.", "Check: 3 sides, 3 corners."], tools=[DOTS, sh("tri")],
        point="★★ Draw a triangle.", tell="“3 straight sides. They must meet.”", ell="Frame: “My triangle has 3 sides.”", tier2="Give 3 dots circled to join.", watch="A gap at a corner. Response: “Join the sides at a dot.”"),
    _gd(intro="In this problem Tiny says a square needs 3 sticks. Is Tiny right?", steps=["A square has 4 sides.", "Each side is 1 stick.", "Circle False.", "Write 4: a square needs 4 sticks."], tools=[sh("sq")],
        point="★★★ Sides of a square.", tell="“How many sides does a square have?”", ell="Frame: “Tiny is wrong. A square needs 4 sticks.”", tier2="Try it: build with 3 real sticks.",
        watch="Circling True. Response: “Count the sides of a square.”", reveals="Knows a square has 4 sides. Skip if overloaded."),
    _gd(intro="In this problem we draw 4 sides, not a square.", steps=["Draw 2 long sides.", "Draw 2 short sides.", "Check: 4 sides, not all the same."], tools=[DOTS, sh("rect")],
        point="★★★ Draw a rectangle (or any 4-sided shape).", tell="“Make 2 sides long and 2 sides short.”", ell="Frame: “My shape has 4 sides. It is not a square.”", tier2="Give a rectangle card to copy.",
        watch="Drawing a square. Response: “Are all 4 sides the same? Make 2 longer.”", reveals="Knows a square has 4 equal sides. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="In this problem we count the sticks and name the shape.", steps=["Count the sticks: 4.", "Circle square."], tools=[sh("sq")],
        point="Sticks are sides.", reveals="4, square.", ell="Read the prompt aloud.", tier2="Allow a counter on each stick.", watch="Writing 8 (sticks and balls). Note it for tomorrow."),
    _gd(intro="In this problem we draw a rectangle.", steps=["Draw 2 long sides.", "Draw 2 short sides.", "Join them at the corners."], tools=[DOTS, sh("rect")],
        point="Draw a rectangle: 4 straight sides that meet, 2 long and 2 short.", reveals="4 straight sides that meet at 4 corners.", ell="Read the prompt aloud.", tier2="Allow 4 circled dots.", watch="Gaps, curves or a square. Note it for tomorrow."),
]): p["guide"] = g

# ---- 26 Nov (qw7 b08): Visual / concrete support card on every problem, warm-up teacher wording and tools


def S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def add_support(L, cards):
    for sec, lst in cards.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            p["guide"] = str(p["guide"]) + _gd(support=s)


GRID = lambda c, r: {"k": "grid", "cols": c, "rows": r}
ROW3 = {"k": "shapes2d", "shapes": ["circle", "square", "triangle"], "hideNames": True}


def BUILD(n, name, kind, extra=None):
    return S([f"Give {n} straws and {n} balls of play dough.", "Join the straws with a ball at each corner.", f"Count the straws: {n}. Name it: {name}."],
             [f"Draw the {name}.", "Put a dot on each corner. Number each side."],
             f"“Each straw is 1 side. {n} straws make {n} sides: a {name}.”", [sh(kind)] + (extra or []))


add_support(L, {
    "prereq": [
        S(["Put a circle, a square and a triangle block on the table.", "Run a finger round each. Count the sides.", "Pick the one with 4 sides the same."],
          ["Draw a square.", "Number its 4 sides."], "“A square has 4 straight sides, all the same.”", [ROW3]),
        S(["Lay a straw along each side of a triangle card.", "Count the straws: 3."], ["Draw a triangle.", "Number each side: 1, 2, 3."], "“A side is a straight edge. A triangle has 3.”", [sh("tri")]),
        S(["Put a counter on each corner of a square tile.", "Count the counters: 4."], ["Draw a square.", "Put a dot on each corner. Count: 4."], "“A corner is where 2 sides meet. A square has 4.”", [sh("sq")]),
    ],
    "ido": [
        BUILD(3, "triangle", "tri"),
        S(["Build 3 sides of a square with straws.", "Find the gap.", "Add the 4th straw to close it."], ["Draw 3 sides of a square.", "Draw the 4th side ball to ball. No gap."],
          "“A square needs 4 sides that meet. The 4th side closes the gap.”", [sh("sq"), GRID(4, 4)]),
    ],
    "wedo": [
        S(["Give 4 straws and 4 balls.", "Try to build a triangle: 1 straw is left.", "Build a square: all 4 are used."], ["Draw 4 lines and 4 dots.", "Join them into a square."],
          "“4 sticks make 4 sides. A square has 4 sides.”", [sh("sq")]),
        S(["Give 2 long and 2 short straws.", "Build a shape with a ball at each corner.", "Long faces long, short faces short."], ["Draw the rectangle.", "Color the 2 long sides one color, the 2 short sides another."],
          "“4 sides, 2 long and 2 short: a rectangle.”", [sh("rect")]),
        S(["Make a square on a geoboard with a band, 2 pegs each way.", "Count the pegs along each side."], ["Start at a dot. Go 2 across, 2 down, 2 back, 2 up.", "Count the dots on each side."],
          "“The same number of dots on each side makes the 4 sides the same.”", [{"k": "dots"}, GRID(5, 4), sh("sq")]),
        BUILD(6, "hexagon", "hex"),
    ],
    "youdo": [
        S(["Build a triangle with 3 straws.", "Turn it round.", "Count the straws again: still 3."], ["Draw a triangle a new way.", "Number the sides: 3."],
          "“Turning a shape does not change its sides: 3.”", [{"k": "shapes2d", "shapes": [{"name": "triangle", "rotate": 30}], "show": ["sides"]}]),
        S(["Build 2 sides of a triangle with straws.", "Add the 3rd straw to close it."], ["Draw 2 sides of a triangle.", "Draw the 3rd side ball to ball."],
          "“A triangle needs 3 sides that meet.”", [sh("tri")]),
        BUILD(3, "triangle", "tri"),
        S(["Make a rectangle on a geoboard, 4 pegs across and 3 down.", "Count the sides: 4."], ["Draw over the dashed lines, dot to dot.", "Number the sides: 1, 2, 3, 4."],
          "“The rectangle has 4 straight sides: 2 long, 2 short.”", [GRID(6, 5), sh("rect")]),
        BUILD(5, "pentagon", "pent"),
        S(["Put 3 counters on a geoboard or dot paper.", "Stretch a band round all 3."], ["Choose 3 dots that are not in a line.", "Join them with 3 straight lines."],
          "“3 straight sides that meet at 3 corners make a triangle.”", [{"k": "dots"}, GRID(5, 4), sh("tri")]),
        S(["Give 3 straws. Try to build a square.", "There is a gap: 1 more straw is needed."], ["Draw a square.", "Number its sides: 4."],
          "“A square has 4 sides, so it needs 4 sticks. Tiny is wrong.”", [sh("sq")]),
        S(["Give 2 long and 2 short straws.", "Build a 4-sided shape."], ["Draw 2 long sides and 2 short sides.", "Check: 4 sides, not all the same."],
          "“4 sides that are not all the same is not a square: it is a rectangle.”", [GRID(6, 4), sh("rect")]),
    ],
    "exit": [
        BUILD(4, "square", "sq"),
        S(["Give 2 long and 2 short straws.", "Build a rectangle."], ["Draw 2 long sides and 2 short sides on the dots.", "Join them at the corners."],
          "“A rectangle: 4 straight sides, 2 long and 2 short.”", [GRID(6, 3), sh("rect")]),
    ],
})

L["warm4_guides"] = [
    _gd(intro="In this box we add 4 and 1.", steps=["Show 4 fingers.", "Put up 1 more.", "Count: 5. Write 5."],
        point="Adding 1 is 1 more: the next number after 4.", ell="Frame: “4 add 1 is 5.”",
        tier2="Use 5 cubes: 4 and 1.", watch="Writing 41. Response: “4 and 1 more is 5.”",
        tools=[{"k": "dotcards", "n": 5, "layout": "line", "parts": [4, 1]}],
        support=S(["Put 4 cubes and 1 cube.", "Push them together. Count: 5."], ["Draw 4 dots and 1 dot.", "Count all: 5."], "“4 and 1 more make 5.”",
                  [{"k": "tenframe", "count": 5}, {"k": "numbertrack", "from": 0, "to": 5, "marker": 4, "hide": [5]}])),
    _gd(intro="In this box we compare 2 lines.", steps=["Look at the start of each line.", "Look at the ends.", "Circle the line that goes further: the top one."],
        point="When the starts line up, the longer line goes further.", ell="Frame: “The top line is longer.”",
        tier2="Lay a cube train along each line.", watch="Circling the bottom line. Response: “Which goes further?”",
        tools=[{"k": "unitmeasure", "items": [{"name": "top", "len": 9, "color": "red"}, {"name": "bottom", "len": 5, "color": "blue"}]}],
        support=S(["Make 2 cube trains to match the lines.", "Line up the ends. Compare."], ["Draw 2 lines from the same start.", "Ring the one that goes further."],
                  "“Line up the starts. The one that goes further is longer.”",
                  [{"k": "unitmeasure", "items": [{"name": "top", "len": 9, "color": "red"}, {"name": "bottom", "len": 5, "color": "blue"}], "units": True}])),
    _gd(intro="In this box we count back from 20.", steps=["Say 20, 19, 18.", "Say the next number back: 17.", "Write 17."],
        point="Counting back, each number is 1 less: 18, then 17.", ell="Frame: “20, 19, 18, 17.”",
        tier2="Point along a number track from 20.", watch="Writing 19. Response: “Count back past 18.”",
        tools=[{"k": "numbertrack", "from": 20, "to": 17, "hide": [17]}],
        support=S(["Show 2 full ten frames: 20.", "Take 1 counter off each time: 19, 18, 17."], ["Draw the track 20, 19, 18, ___.", "Hop back 1 box: 17."],
                  "“Back 1 is 1 less: 17.”", [{"k": "numbertrack", "from": 20, "to": 17, "hide": [17]}, {"k": "tenframe", "count": 17, "frames": 2}])),
    _gd(intro="In this box we count a full ten frame and 5 more.", steps=["A full frame is 10.", "Count on the 5: 11, 12, 13, 14, 15.", "Write 15."],
        point="A full ten frame is 10, so we count on from 10.", ell="Frame: “10 and 5 is 15.”",
        tier2="Put counters on 2 real ten frames.", watch="Counting all from 1. Response: “The full frame is 10. Count on.”",
        tools=[{"k": "tenframe", "count": 15, "frames": 2}],
        support=S(["Fill 1 ten frame and put 5 on the next.", "Say 10, then count on: 11 to 15."], ["Draw a full frame and 5 dots.", "Write 10 under the full frame. Count on."],
                  "“1 ten and 5 ones is 15.”", [{"k": "tenframe", "count": 15, "frames": 2}, {"k": "bundles", "tens": 1, "ones": 5}])),
]

# ---------- best tools (27 Nov, handoff/team/BESTTOOLS.md, PK/K wave): the lesson's own model first (pre-loaded with ----------
# this problem's numbers), then the concrete or picture bridge, then another view. Planned keys show as "coming soon".
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "dotcards", "n": 5, "layout": "line", "parts": [4, 1]}, {"k": "flashdots", "n": 5, "style": "tenframe", "seconds": 2, "parts": [4, 1]}, {"k": "tenframe", "count": 5}],
        [{"k": "unitmeasure", "items": [{"name": "top", "len": 9, "color": "red"}, {"name": "bottom", "len": 5, "color": "blue"}]}, {"k": "matchline", "a": 9, "b": 5, "kind_a": "apple", "kind_b": "apple", "mode": "lengths"}, {"k": "cube", "towers": [9, 5]}],
        [{"k": "numbertrack", "from": 20, "to": 17, "hide": [17]}, {"k": "numberline", "from": 17, "to": 20, "labels": "all", "marks": [{"at": 17, "show": "?", "answer": 17}]}, {"k": "numcards", "from": 17, "to": 20, "hide": [17]}],
        [{"k": "tenframe", "count": 15, "frames": 2}, {"k": "rekenrek", "beads": 20, "show": 15}, {"k": "cube", "n": 15}],
    ],
    "prereq": [
        [{"k": "shapes2d", "shape": "square", "show": ["sides", "vertices"]}, {"k": "geoboard", "size": 5, "shapes": [[[0, 0], [3, 0], [3, 3], [0, 3]]], "show": ["sides", "vertices"]}, {"k": "patternblocks", "pieces": ["square"]}],
        [{"k": "shapes2d", "shape": "triangle", "show": ["sides", "vertices"]}, {"k": "geoboard", "size": 5, "shapes": [[[0, 0], [4, 0], [2, 3]]], "show": ["sides", "vertices"]}, {"k": "patternblocks", "pieces": ["triangle"]}],
        [{"k": "shapes2d", "shape": "square", "show": ["sides", "vertices"]}, {"k": "geoboard", "size": 5, "shapes": [[[0, 0], [3, 0], [3, 3], [0, 3]]], "show": ["sides", "vertices"]}, {"k": "patternblocks", "pieces": ["square"]}],
    ],
    "ido": [
        [{"k": "shapes2d", "shape": "triangle", "show": ["sides", "vertices"]}, {"k": "geoboard", "size": 5, "shapes": [[[0, 0], [4, 0], [2, 3]]], "show": ["sides", "vertices"]}, {"k": "patternblocks", "pieces": ["triangle"]}],
        [{"k": "shapes2d", "shape": "square", "show": ["sides", "vertices"]}, {"k": "geoboard", "size": 5, "shapes": [[[0, 0], [3, 0], [3, 3], [0, 3]]], "show": ["sides", "vertices"]}, {"k": "patternblocks", "pieces": ["square"]}],
    ],
    "wedo": [
        [{"k": "shapes2d", "shape": "square", "show": ["sides", "vertices"]}, {"k": "geoboard", "size": 5, "shapes": [[[0, 0], [3, 0], [3, 3], [0, 3]]], "show": ["sides", "vertices"]}, {"k": "patternblocks", "pieces": ["square"]}],
        [{"k": "shapes2d", "shape": "rectangle", "show": ["sides", "vertices"]}, {"k": "geoboard", "size": 5, "shapes": [[[0, 0], [4, 0], [4, 2], [0, 2]]], "show": ["sides", "vertices"]}],
        [{"k": "dots"}, {"k": "geoboard", "size": 5, "shapes": [[[0, 0], [3, 0], [3, 3], [0, 3]]], "show": ["sides", "vertices"]}, {"k": "shapes2d", "shape": "square", "show": ["sides", "vertices"]}],
        [{"k": "shapes2d", "shape": "hexagon", "show": ["sides", "vertices"]}, {"k": "geoboard", "size": 5, "shapes": [[[1, 0], [3, 0], [4, 2], [3, 4], [1, 4], [0, 2]]], "show": ["sides", "vertices"]}, {"k": "patternblocks", "pieces": ["hexagon"]}],
    ],
    "youdo": [
        [{"k": "shapes2d", "shape": "triangle", "show": ["sides", "vertices"]}, {"k": "geoboard", "size": 5, "shapes": [[[0, 0], [4, 0], [2, 3]]], "show": ["sides", "vertices"]}, {"k": "patternblocks", "pieces": ["triangle"]}],
        [{"k": "shapes2d", "shape": "triangle", "show": ["sides", "vertices"]}, {"k": "geoboard", "size": 5, "shapes": [[[0, 0], [4, 0], [2, 3]]], "show": ["sides", "vertices"]}, {"k": "patternblocks", "pieces": ["triangle"]}],
        [{"k": "shapes2d", "shape": "triangle", "show": ["sides", "vertices"]}, {"k": "geoboard", "size": 5, "shapes": [[[0, 0], [4, 0], [2, 3]]], "show": ["sides", "vertices"]}, {"k": "patternblocks", "pieces": ["triangle"]}],
        [{"k": "dots"}, {"k": "geoboard", "size": 5, "shapes": [[[0, 0], [4, 0], [4, 2], [0, 2]]], "show": ["sides", "vertices"]}, {"k": "shapes2d", "shape": "rectangle", "show": ["sides", "vertices"]}],
        [{"k": "shapes2d", "shape": "pentagon", "show": ["sides", "vertices"]}, {"k": "geoboard", "size": 5, "shapes": [[[2, 0], [4, 1], [3, 4], [1, 4], [0, 1]]], "show": ["sides", "vertices"]}],
        [{"k": "dots"}, {"k": "geoboard", "size": 5, "shapes": [[[0, 0], [4, 0], [2, 3]]], "show": ["sides", "vertices"]}, {"k": "shapes2d", "shape": "triangle", "show": ["sides", "vertices"]}],
        [{"k": "shapes2d", "shape": "square", "show": ["sides", "vertices"]}, {"k": "geoboard", "size": 5, "shapes": [[[0, 0], [3, 0], [3, 3], [0, 3]]], "show": ["sides", "vertices"]}, {"k": "patternblocks", "pieces": ["square"]}],
        [{"k": "dots"}, {"k": "geoboard", "size": 5, "shapes": [[[0, 0], [3, 0], [3, 3], [0, 3]]], "show": ["sides", "vertices"]}, {"k": "shapes2d", "shape": "square", "show": ["sides", "vertices"]}],
    ],
    "exit": [
        [{"k": "shapes2d", "shape": "square", "show": ["sides", "vertices"]}, {"k": "geoboard", "size": 5, "shapes": [[[0, 0], [3, 0], [3, 3], [0, 3]]], "show": ["sides", "vertices"]}, {"k": "patternblocks", "pieces": ["square"]}],
        [{"k": "dots"}, {"k": "geoboard", "size": 5, "shapes": [[[0, 0], [4, 0], [4, 2], [0, 2]]], "show": ["sides", "vertices"]}, {"k": "shapes2d", "shape": "rectangle", "show": ["sides", "vertices"]}],
    ],
})
# support card: (concrete_tool = the virtual twin of the hands-on materials, visual_tool = the picture way)
set_support_tools(L, {
    "warm": [
        ({"k": "cube", "n": 4}, {"k": "dotcards", "n": 4, "layout": "line"}),
        ({"k": "cube", "n": 2}, {"k": "unitmeasure", "items": [{"name": "top", "len": 9, "color": "red"}, {"name": "bottom", "len": 5, "color": "blue"}]}),
        ({"k": "tenframe", "count": 20, "frames": 2}, {"k": "numbertrack", "from": 18, "to": 20}),
        ({"k": "tenframe", "count": 1}, {"k": "dotcards", "n": 5, "layout": "line"}),
    ],
    "prereq": [
        ({"k": "shapes2d", "shape": "square", "show": ["sides", "vertices"]}, {"k": "geoboard", "size": 5, "shapes": [[[0, 0], [3, 0], [3, 3], [0, 3]]], "show": ["sides", "vertices"]}),
        ({"k": "geoboard", "size": 5, "shapes": [[[0, 0], [4, 0], [2, 3]]], "show": ["sides", "vertices"]}, {"k": "shapes2d", "shape": "triangle", "show": ["sides", "vertices"]}),
        ({"k": "shapes2d", "shape": "square", "show": ["sides", "vertices"]}, {"k": "geoboard", "size": 5, "shapes": [[[0, 0], [3, 0], [3, 3], [0, 3]]], "show": ["sides", "vertices"]}),
    ],
    "ido": [
        ({"k": "geoboard", "size": 5, "shapes": [[[0, 0], [4, 0], [2, 3]]], "show": ["sides", "vertices"]}, {"k": "shapes2d", "shape": "triangle", "show": ["sides", "vertices"]}),
        ({"k": "geoboard", "size": 5, "shapes": [[[0, 0], [3, 0], [3, 3], [0, 3]]], "show": ["sides", "vertices"]}, {"k": "shapes2d", "shape": "square", "show": ["sides", "vertices"]}),
    ],
    "wedo": [
        ({"k": "geoboard", "size": 5, "shapes": [[[0, 0], [4, 0], [2, 3]]], "show": ["sides", "vertices"]}, {"k": "shapes2d", "shape": "square", "show": ["sides", "vertices"]}),
        ({"k": "geoboard", "size": 5, "shapes": [[[0, 0], [4, 0], [4, 2], [0, 2]]], "show": ["sides", "vertices"]}, {"k": "shapes2d", "shape": "rectangle", "show": ["sides", "vertices"]}),
        ({"k": "geoboard", "size": 5, "shapes": [[[0, 0], [3, 0], [3, 3], [0, 3]]], "show": ["sides", "vertices"]}, {"k": "dotcards", "n": 2, "layout": "line"}),
        ({"k": "geoboard", "size": 5, "shapes": [[[1, 0], [3, 0], [4, 2], [3, 4], [1, 4], [0, 2]]], "show": ["sides", "vertices"]}, {"k": "shapes2d", "shape": "hexagon", "show": ["sides", "vertices"]}),
    ],
    "youdo": [
        ({"k": "geoboard", "size": 5, "shapes": [[[0, 0], [4, 0], [2, 3]]], "show": ["sides", "vertices"]}, {"k": "shapes2d", "shape": "triangle", "show": ["sides", "vertices"]}),
        ({"k": "geoboard", "size": 5, "shapes": [[[0, 0], [4, 0], [2, 3]]], "show": ["sides", "vertices"]}, {"k": "shapes2d", "shape": "triangle", "show": ["sides", "vertices"]}),
        ({"k": "geoboard", "size": 5, "shapes": [[[0, 0], [4, 0], [2, 3]]], "show": ["sides", "vertices"]}, {"k": "shapes2d", "shape": "triangle", "show": ["sides", "vertices"]}),
        ({"k": "geoboard", "size": 5, "shapes": [[[0, 0], [4, 0], [4, 2], [0, 2]]], "show": ["sides", "vertices"]}, {"k": "dots"}),
        ({"k": "geoboard", "size": 5, "shapes": [[[2, 0], [4, 1], [3, 4], [1, 4], [0, 1]]], "show": ["sides", "vertices"]}, {"k": "shapes2d", "shape": "pentagon", "show": ["sides", "vertices"]}),
        ({"k": "geoboard", "size": 5, "shapes": [[[0, 0], [4, 0], [2, 3]]], "show": ["sides", "vertices"]}, {"k": "dotcards", "n": 3, "layout": "line"}),
        ({"k": "geoboard", "size": 5, "shapes": [[[0, 0], [3, 0], [3, 3], [0, 3]]], "show": ["sides", "vertices"]}, {"k": "shapes2d", "shape": "square", "show": ["sides", "vertices"]}),
        ({"k": "geoboard", "size": 5, "shapes": [[[0, 0], [3, 0], [3, 3], [0, 3]]], "show": ["sides", "vertices"]}, {"k": "dots"}),
    ],
    "exit": [
        ({"k": "geoboard", "size": 5, "shapes": [[[0, 0], [3, 0], [3, 3], [0, 3]]], "show": ["sides", "vertices"]}, {"k": "shapes2d", "shape": "square", "show": ["sides", "vertices"]}),
        ({"k": "geoboard", "size": 5, "shapes": [[[0, 0], [4, 0], [4, 2], [0, 2]]], "show": ["sides", "vertices"]}, {"k": "dots"}),
    ],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'dotcards', 'n': 5, 'layout': 'line', 'parts': [4, 1]}),
        dict(mode='point', prompt='Point to the longer line.', at='top', correct_when='Points to the top line', tool={'k': 'unitmeasure', 'items': [{'name': 'top', 'len': 9, 'color': 'red'}, {'name': 'bottom', 'len': 5, 'color': 'blue'}]}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[16, 17, 18], answer=17, correct_when='Shows the 17 card: 17', tool={'k': 'numbertrack', 'from': 20, 'to': 17, 'hide': [17]}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[14, 15, 16], answer=15, correct_when='Shows the 15 card: 15', tool={'k': 'tenframe', 'count': 15, 'frames': 2}),
    ],
    "prereq": [
        dict(mode='point', prompt='Point to the square.', at=2, correct_when='Points to the square (2nd shape)', tool={'k': 'shapes2d', 'shape': 'square', 'show': ['sides', 'vertices']}),
        dict(mode='hold_up', card='fingers', prompt='Show how many sides with your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3', tool={'k': 'shapes2d', 'shape': 'triangle', 'show': ['sides', 'vertices']}),
        dict(mode='hold_up', card='fingers', prompt='Show how many corners with your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'shapes2d', 'shape': 'square', 'show': ['sides', 'vertices']}),
    ],
    "ido": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3 sticks · triangle', tool={'k': 'shapes2d', 'shape': 'triangle', 'show': ['sides', 'vertices']}),
        dict(mode='say', prompt='Say the answer.', frame='a line along the dashed ___.', correct_when='Says it (or points while the adult says it): a line along the dashed side', tool={'k': 'shapes2d', 'shape': 'square', 'show': ['sides', 'vertices']}),
    ],
    "wedo": [
        dict(mode='point', prompt='Point to the shape you can build.', correct_when='Points to square (4 sticks, 4 balls)', tool={'k': 'shapes2d', 'shape': 'square', 'show': ['sides', 'vertices']}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4 sticks · rectangle', tool={'k': 'shapes2d', 'shape': 'rectangle', 'show': ['sides', 'vertices']}),
        dict(mode='build', prompt='Use counters to show a square.', correct_when='Builds it: any square, for example 2 dots by 2 dots', tool={'k': 'dots'}),
        dict(mode='hold_up', card='fingers', prompt='Show how many sides with your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6 sticks (a hexagon)', tool={'k': 'shapes2d', 'shape': 'hexagon', 'show': ['sides', 'vertices']}),
    ],
    "youdo": [
        dict(mode='hold_up', card='fingers', prompt='Show how many sides with your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3', tool={'k': 'shapes2d', 'shape': 'triangle', 'show': ['sides', 'vertices']}),
        dict(mode='say', prompt='Say the answer.', frame='a line along the dashed ___.', correct_when='Says it (or points while the adult says it): a line along the dashed side', tool={'k': 'shapes2d', 'shape': 'triangle', 'show': ['sides', 'vertices']}),
        dict(mode='point', prompt='Point to the shape you can build.', correct_when='Points to triangle', tool={'k': 'shapes2d', 'shape': 'triangle', 'show': ['sides', 'vertices']}),
        dict(mode='say', prompt='Count out loud.', frame='a rectangle · ___ sides', correct_when='Says it (or points while the adult says it): a rectangle · 4 sides', tool={'k': 'dots'}),
        dict(mode='hold_up', card='fingers', prompt='Show how many sides with your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5 sticks (a pentagon)', tool={'k': 'shapes2d', 'shape': 'pentagon', 'show': ['sides', 'vertices']}),
        dict(mode='build', prompt='Use counters to show a triangle.', correct_when='Builds it: any triangle: 3 straight sides, 3 corners', tool={'k': 'dots'}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Tiny right?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): False. A square needs 4 sticks.', tool={'k': 'shapes2d', 'shape': 'square', 'show': ['sides', 'vertices']}),
        dict(mode='build', prompt='Use the geoboard bands to make a shape with 4 sides that is not a square.', correct_when='Builds it: for example a rectangle', tool={'k': 'dots'}),
    ],
    "exit": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4 sticks · square', tool={'k': 'shapes2d', 'shape': 'square', 'show': ['sides', 'vertices']}),
        dict(mode='build', prompt='Use counters to show a rectangle.', correct_when='Builds it: any rectangle: 2 long sides, 2 short sides', tool={'k': 'dots'}),
    ],
})
