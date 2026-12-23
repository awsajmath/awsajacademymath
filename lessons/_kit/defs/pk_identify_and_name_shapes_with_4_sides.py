"""PK4 · Identify and name shapes with 4 sides (WRM Reception Autumn Block 6 Step 1).
Sources: the teaching slides (a square: 4 sides; a rectangle: 4 sides; sort shapes into 4 sides / not 4 sides, a turned
square in the 4 sides hoop), the step page (notes and guidance, key questions, sentence stems, adult-led learning: explore
squares and rectangles in different orientations, Bear in a Square, hide and find shapes and sort them into 2 hoops, build
squares and rectangles with craft sticks) and its Guide D teaching guide. All pictures are redrawn."""
from lessons import _gd
from defs._pk_a import line_of, frame, side, stack, caption, one, hoops2, drawbox, INK
from defs._pk_b3 import V, opts, shape, outline, SQ, RC
import svg

F = lambda s: frame(s, pad=10)


def _sticks(n_sides, s=150):
    """craft sticks laid out as a square (4): each stick drawn on its own, with a small gap at every corner, so the
    children can count 4 separate sticks (picture fixes, 4 Dec: was one solid frame)."""
    t, g = 16, 10                      # stick thickness, corner gap
    a, b = 6, s - 6                    # outer edge
    n = b - a - 2 * t - 2 * g          # stick length between the corner gaps
    o = a + t + g
    st = f'fill="#d9a066" stroke="{INK}" stroke-width="2.2"'
    sticks = [(o, a, n, t), (b - t, o, t, n), (o, b - t, n, t), (a, o, t, n)][:n_sides]
    return svg._svg(s, s, "".join(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{t/2}" {st}/>' for x, y, w, h in sticks))


def _cubes(n, s=64, gap=30):
    """n separate solid cubes in a row, drawn with a front, a lighter top and a darker side so they read as 3-D cubes,
    not flat squares (picture fixes, 4 Dec: in a lesson about squares, flat red squares were called cubes)."""
    d = s * 0.38                                   # depth of the top and side faces
    K = f'stroke="{INK}" stroke-width="2.4" stroke-linejoin="round"'
    body = ""
    for i in range(n):
        x, y = 4 + i * (s + d + gap), 4 + d
        body += (f'<polygon points="{x},{y} {x+d},{y-d} {x+s+d},{y-d} {x+s},{y}" fill="#f07070" {K}/>'
                 f'<polygon points="{x+s},{y} {x+s+d},{y-d} {x+s+d},{y+s-d} {x+s},{y+s}" fill="#a82020" {K}/>'
                 f'<rect x="{x}" y="{y}" width="{s}" height="{s}" fill="#d33" {K}/>')
    return svg._svg(n * (s + d) + (n - 1) * gap + 8, s + d + 8, body)


# the sort pop-up's cards: the rectangle and the turned square get pictures too, like the circle and the triangle
# (picture fixes, 4 Dec: they showed as words only, which pre-K children cannot read)
_PIC = lambda body: f'<svg viewBox="0 0 100 100" xmlns="http://www.w3.org/2000/svg">{body}</svg>'
_NP_PICS = {
    "rectangle": _PIC(f'<rect x="8" y="27" width="84" height="46" fill="{RC}" stroke="#222" stroke-width="2.4"/>'),
    "turned square": _PIC(f'<rect x="24" y="24" width="52" height="52" fill="{SQ}" stroke="#222" stroke-width="2.4" transform="rotate(45 50 50)"/>'),
}


def _lines():
    """a straight line and a curved line (straight or round?)."""
    st = svg._svg(170, 110, f'<line x1="15" y1="55" x2="155" y2="55" stroke="{INK}" stroke-width="7" stroke-linecap="round"/>')
    cu = svg._svg(170, 110, f'<path d="M15,85 Q85,-15 155,85" fill="none" stroke="{INK}" stroke-width="7" stroke-linecap="round"/>')
    return opts(st, cu, gap=30)


def _count_sides(kind, s=150, col=None):
    """a shape with the numbers 1 to 4 beside its sides (counting the sides)."""
    sh = shape(kind, s, col)
    w, h = float(sh.split('width="')[1].split('"')[0]), float(sh.split('height="')[1].split('"')[0])
    m = 40
    body = f'<svg x="{m}" y="{m}" width="{w}" height="{h}" viewBox="0 0 {w} {h}">' + sh.split('>', 1)[1].rsplit('</svg>', 1)[0] + '</svg>'
    t = lambda x, y, n: f'<text x="{x}" y="{y}" font-family="Andika, sans-serif" font-size="32" font-weight="700" fill="#2f6fd1" text-anchor="middle">{n}</text>'
    body += t(m + w / 2, m - 8, 1) + t(m + w + 22, m + h / 2 + 11, 2) + t(m + w / 2, m + h + 34, 3) + t(m - 20, m + h / 2 + 11, 4)
    return svg._svg(w + 2 * m, h + 2 * m, body)


L = dict(
    id="PK_Identify_and_name_shapes_with_4_sides", warm_h=30, check_h=46,
    tools=["shapes2d", "counters", "grid"],
    grade="PK4",
    title="Identify and name shapes with 4 sides",
    ican="I can find and name squares and rectangles.",
    ccss="K.G.A.2",
    wrm="WRM Reception · Autumn Block 6 · Step 1",
    warm_domains=["Number", "Size"],
    prereq=[
        dict(q=f'Count the cubes. Touch each one.{V(_cubes(4))}', a="4", slide="Count the cubes. Touch each one."),
        dict(q=f'Circle the <b>straight</b> line.{V(_lines())}', a="the first line (it is straight)", slide="Circle the straight line."),
    ],
    intro=dict(
        vocab=[("square", "4 sides, all the same length"), ("rectangle", "4 sides: 2 long, 2 short"), ("side", "a straight edge of a shape")],
        svg=side(caption(shape("square", 120), "square"), caption(shape("rect", 120), "rectangle"), gap=60),
        rule="Squares and rectangles have 4 straight sides and 4 corners.",
        stem="This shape is a ___. It has 4 sides.",
    ),
    ido=[
        dict(prompt="Count the sides of the square.", svg=_count_sides("square", 170),
             a="4 sides. “This shape is a square. It has 4 sides.”",
             notes="SHOW a real thin square tile. SAY: 'This is a square.' Trace each side with a finger: 'Side 1, 2, 3, 4.' "
                   "Touch each corner: 'Corner 1, 2, 3, 4.' All say: 'This shape is a square. It has 4 sides.'"),
        dict(prompt="Count the sides of the rectangle.", svg=_count_sides("rect", 170),
             a="4 sides. “This shape is a rectangle. It has 4 sides.”",
             notes="SHOW a rectangle tile. Trace and count: '1, 2, 3, 4. A rectangle has 4 sides too.' Point: '2 long sides, 2 short sides.' "
                   "All say: 'This shape is a rectangle. It has 4 sides.'"),
    ],
    wedo=[
        dict(prompt="Find the shapes with 4 sides.", svg=side(shape("square", 90), shape("circle", 90), shape("tall", 90), shape("tri", 90), shape("rect", 90), gap=30),
             a="the square, the tall rectangle and the wide rectangle",
             notes="Put real shapes on the carpet. A child picks one up and traces it: 'How many sides?' Count together. "
                   "ASK: 'Does it have 4 sides?' Put the 4-sided shapes in a hoop. All say: 'It has 4 sides.'"),
        dict(prompt="Sort the shapes: 4 sides or not 4 sides.", svg=hoops2(labels=(shape("square", 46), shape("circle", 46)), w=240, h=140,
                                                                          inside=((shape("rect", 60), shape("square", 54, rot=45)), (shape("circle", 56), shape("tri", 56)))),
             a="4 sides: the rectangle and the turned square. Not 4 sides: the circle and the triangle.",
             notes="Lay out 2 hoops. Hold up each shape. Count the sides together, then a child puts it in a hoop. "
                   "ASK: 'Why does it go here?' Frame: 'It has 4 sides.' / 'It does not have 4 sides.'"),
        dict(prompt="Count the sides. Is it still a square?", svg=side(shape("square", 120), shape("square", 110, rot=45), gap=60),
             a="Yes. It still has 4 sides. It is still a square.",
             notes="SHOW a square tile. Turn it onto its corner. ASK: 'Is it still a square?' Count the sides: '1, 2, 3, 4.' "
                   "SAY: 'We turned it. It is still a square.' Turn it back and forth."),
        dict(prompt="Count the sticks. Make a square.", svg=side(_sticks(4), shape("square", 120), gap=60),
             a="4 sticks make a square.",
             notes="Give each pair 4 craft sticks. SAY: 'Make a square.' Count the sticks: '4 sticks, 4 sides.' "
                   "ASK: 'Can you make a rectangle?' (use 2 long and 2 short sticks)."),
    ],
    youdo=[
        dict(stars=1, prompt="Circle the square.", svg=opts(shape("circle", 100), shape("square", 100), shape("tri", 100), write=True),
             a="the square (in the middle)"),
        dict(stars=1, prompt="Color the shapes with 4 sides.", svg=opts(shape("rect", 96, fill=False), shape("circle", 96, col="white"), shape("square", 96, fill=False), write=True),
             a="the rectangle and the square"),
        dict(stars=2, prompt="Circle the rectangle.", svg=opts(shape("circle", 80), shape("tri", 100), shape("tall", 100), write=True),
             a="the tall rectangle (on the right)"),
        dict(stars=3, prompt="Draw a shape with 4 sides.", svg=drawbox(320, 200),
             a="a square or a rectangle (4 straight sides)"),
    ],
    exit=[
        dict(wide=True, prompt="Circle the shapes with 4 sides.", svg=side(shape("square", 110), shape("circle", 110), shape("rect", 110), shape("tri", 110), gap=50, write=True), work="",
             a="the square and the rectangle; the child counts 4 sides on the rectangle"),
    ],
)
L["sheet_skip"] = ["learn", "ido", "wedo"]
L["warm4"] = [
    dict(q=f'Count the apples.{V(line_of("apple", 3, s=80, gap=28))}', a="3", slide="Count the apples.", strand="Number", when="last month", calc=False),
    dict(q=f'Circle the <b>big</b> teddy.{V(opts(one("teddy", 60), one("teddy", 120), gap=40))}', a="the big teddy (on the right)",
         slide="Circle the big teddy.", strand="Size", when="last term", calc=False),
]
L["warm"] = [dict(low=L["warm4"][0], high=L["warm4"][1])]
L["student_intro"] = "In this lesson we will find squares and rectangles. We will count 4 sides."

L["guide_src"] = "White Rose Teaching Guide (Guide D) · Reception · Autumn · Block 6 · Step 1 · Identify and name shapes with 4 sides"
L["guide_url"] = "https://drive.google.com/file/d/1fI4okd7tT6ENndtf1GS1moVzY-wo-8tV/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>Squares and rectangles both have 4 straight sides and 4 corners. Children say: “This shape is a ___. It has 4 sides.”</p>
<div class="dnm"><b>Do not miss:</b> show shapes turned different ways. A turned square is still a square.</div>
<h4>Key model</h4><p>Real thin shape tiles: trace each side with a finger and count to 4.</p>
<h4>Avoid</h4><p>The word “vertex”. Defining a square as “not a rectangle”.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>2 boxes, 3 minutes. Read each question aloud; children point first, then circle. Review: counting to 3, big and small.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Touch and count 4 cubes.</li><li>Point to the straight line.</li></ul>
<div class="dnm"><b>Gate:</b> if a child cannot touch-count to 4, give a real square tile and count the 4 sides one by one before any naming.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>square</b> = 4 sides, all the same length</li><li><b>rectangle</b> = 4 sides: 2 long, 2 short</li><li><b>side</b> = a straight edge</li></ul>
<h4>Teacher words</h4><ul><li>“Touch and count the sides.”</li><li>“Is this side straight?”</li><li>“Does it have 4 sides?”</li></ul>
<h4>Resources</h4><p>Thin square and rectangle tiles, circles and triangles, 2 hoops, craft sticks, Bear in a Square (book).</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Trace and count the sides of a square: 4.</li><li>Trace and count the sides of a rectangle: 4.</li><li>Say the stem each time.</li></ol>
<h4>Watch for</h4><ul><li><b>Counts a side twice:</b> “Start at the top. Touch each side once.”</li></ul>""",
    "We Do": """<h4>Whole-class activities</h4><p>Find the 4-sided shapes, sort into 2 hoops, turn a square, make a square with 4 sticks.</p>
<h4>Watch for</h4><ul><li><b>Sorts by color or size:</b> “Count the sides. Sort by that.”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Read each prompt aloud. Shape tiles on the tables. Check every child's first ★ within 2 minutes.</p>
<h4>Skip if overloaded</h4><p>Protect: find the square, find the rectangle. Leave the drawing (★★★) for later.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes, one child at a time)</h4><ul><li>Child circles the square and the rectangle.</li><li>Child touches and counts the sides of the rectangle: 4.</li></ul>
<h4>Show call</h4><p>Hold up a square, a rectangle and a triangle. “Which 2 have 4 sides? How do you know?”</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and check. Page 2: You Do and the exit ticket. Learn, I Do and We Do are on the slides only.</p>
<h4>Sentence stems</h4><p>“This shape is a ___.” “It has 4 sides.”</p><h4>Support</h4><p>A real shape tile to hold and trace.</p>""",
}
L["warm_guide"] = _gd(point="Warm-up is review, not new learning.",
                      tier2="Read every question aloud. Let children point before they circle. Help: touch each apple; hold up a big and a small teddy.")
for p, g in zip(L["prereq"], [
    _gd(intro="We count the cubes.", steps=["Touch each cube once.", "Say one number for each cube.", "Say the last number: 4."],
        tools=[{"k": "counters", "n": 4, "color": "red"}],
        point="Count to 4, touching each once. We count sides the same way.", say="“How many cubes? How do you know?”", ell="Frame: “There are 4 cubes.”",
        tier2="Move each cube as you count it.", watch="Touching a cube twice. Response: “One number for each cube. Move it as you count.”"),
    _gd(intro="We find the straight line.", steps=["Run a finger along each line.", "Say: “straight” or “round”.", "Circle the straight line."],
        tools=[{"k": "shapes2d", "shapes": ["square", "circle"], "show": ["sides"]}],
        point="A straight side does not bend. Round lines bend.", say="“Is it straight or round? How do you know?”", ell="Gesture: flat hand for straight, curved hand for round.",
        tier2="Give a ruler (straight) and a hoop (round) to feel.", watch="Circling the curve. Response: “Run your finger. Does it bend?”",
        stuck="Gate: if a child cannot tell straight from round, trace a square tile and a circle tile first."),
]): p["guide"] = g
L["learn_guide"] = _gd(point="Squares and rectangles have 4 straight sides.",
                       ell="Pre-teach 3 words: square, rectangle, side. Point to each picture and say it; children repeat.",
                       student="“This shape is a ___. It has 4 sides.” Rehearse: choral, partner, on your own.",
                       tier2="Hold a real tile: trace each side, count, say “4 sides”.")
for p, g in zip(L["ido"], [
    _gd(intro="Here is a square. We count its sides.",
        steps=["Trace side 1 with a finger.", "Trace sides 2, 3 and 4.", "Say: “This shape is a square. It has 4 sides.”"],
        tools=[{"k": "shapes2d", "shape": "square"}],
        point="A square has 4 straight sides, all the same length.", say="“Touch and count the sides. How do you know it is a square?”", student="“It has 4 sides.”",
        ell="Point to each side and say “side”.", tier2="Trace a real square tile.",
        watch="Missing a side. Response: “Start here. Go all the way around, back to the start.”"),
    _gd(intro="Here is a rectangle. We count its sides.",
        steps=["Trace each side: 1, 2, 3, 4.", "Point to the 2 long sides and the 2 short sides.", "Say: “This shape is a rectangle. It has 4 sides.”"],
        tools=[{"k": "shapes2d", "shape": "rectangle"}],
        point="A rectangle has 4 sides too: 2 long and 2 short.", say="“How many sides? What is different from the square?”", student="“It has 4 sides.”",
        ell="Gesture long and short with your hands.", tier2="Trace a real rectangle tile.",
        watch="Saying a rectangle is not 4 sides. Response: “Count with me: 1, 2, 3, 4. Long, short, long, short.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="We find the shapes with 4 sides.",
        steps=["Point to one shape.", "Count its sides.", "Say: “4 sides” or “not 4 sides”."],
        tools=[{"k": "shapes2d", "shapes": ["square", "circle", {"name": "rectangle", "rotate": 90}, "triangle", "rectangle"], "show": ["sides"]}],
        point="Count the sides to find squares and rectangles: both have 4 straight sides.", say="“Does it have 4 sides? How do you know?”", student="“It has 4 sides.”",
        ell="Forced choice: “4 sides or not 4 sides?”", tier2="Hold each real shape and trace it.",
        watch="Choosing by color. Response: “Color does not tell us. Count the sides.”"),
    _gd(intro="We sort the shapes into 2 hoops.",
        steps=["Hold up a shape.", "Count the sides.", "Put it in a hoop.", "Say why."],
        tools=[{"k": "shapes2d", "shapes": ["rectangle", {"name": "square", "rotate": 45}, "circle", "triangle"], "show": ["sides"]}],
        point="Sort by the number of sides: count the sides to choose the hoop.", say="“Which hoop? Why?”", student="“It has 4 sides.”",
        ell="Frame: “It has / does not have 4 sides.”", tier2="Start with a square and a circle only.",
        watch="Putting the turned square in the wrong hoop. Response: “Count its sides. 4. Turning does not change the sides.”"),
    _gd(intro="We turn the square. Is it still a square?",
        steps=["Count the sides of the square: 4.", "Turn it.", "Count again: 4.", "Say: “It is still a square.”"],
        tools=[{"k": "shapes2d", "shapes": ["square", {"name": "square", "rotate": 45}], "show": ["sides"]}],
        point="Turning a shape does not change it: it still has 4 sides the same, so it is still a square.", say="“Is it still a square? How do you know?”", student="“It is still a square.”",
        ell="Act it out: turn your hand.", tier2="Turn a real tile slowly.",
        watch="Calling it a diamond. Response: “Count the sides: 4, all the same. It is a square on its corner.”"),
    _gd(intro="We make a square with sticks.",
        steps=["Take 4 sticks.", "Join the ends.", "Count the sides: 4."],
        tools=[{"k": "shapes2d", "shape": "square"}],
        point="4 sticks make 4 sides; the ends join at 4 corners.", say="“How many sticks do we need? Why 4?”", student="“4 sticks.”",
        ell="Count the sticks aloud together.", tier2="Lay sticks on a drawn square outline.",
        watch="Leaving gaps. Response: “The ends touch at the corners, so the shape is closed.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem we find the square.",
        steps=["Look at each shape.", "Count the sides.", "Circle the square."],
        tools=[{"k": "shapes2d", "shapes": ["circle", "square", "triangle"], "show": ["sides"]}],
        point="A square has 4 straight sides, all the same.", ell="Say: “This shape is a square.”", tier2="Give a real square tile to match.",
        tell="“Count the sides.”", watch="Circling the circle. Response: “Does it have sides? A circle is round.”"),
    _gd(intro="In this problem we color the shapes with 4 sides.",
        steps=["Count the sides of each shape.", "Color the shapes with 4 sides."],
        tools=[{"k": "shapes2d", "shapes": ["rectangle", "circle", "square"], "show": ["sides"]}],
        point="Every shape with 4 straight sides gets colored: the square and the rectangle.", ell="Frame: “It has 4 sides.”", tier2="Put a finger on each side and count.",
        tell="“There are 2 shapes with 4 sides.”", watch="Coloring only the square. Response: “Count the rectangle's sides. 4, so color it too.”"),
    _gd(intro="In this problem we find the rectangle.",
        steps=["Count the sides of each shape.", "Find 2 long sides and 2 short sides.", "Circle the rectangle."],
        tools=[{"k": "shapes2d", "shapes": ["circle", "triangle", {"name": "rectangle", "rotate": 90}], "show": ["sides"]}],
        point="★★ A tall rectangle is still a rectangle: 2 long sides and 2 short sides.", ell="Frame: “This shape is a rectangle.”", tier2="Match with a real rectangle tile, turned up.",
        tell="“Look for 2 long sides.”", watch="Circling the triangle. Response: “Count the sides. A triangle has 3. A rectangle has 4.”"),
    _gd(intro="In this problem we draw a shape with 4 sides.",
        steps=["Draw 1 straight side.", "Draw 3 more sides.", "Count the sides: 4."],
        tools=[{"k": "grid", "cols": 10, "rows": 7}, {"k": "shapes2d", "shapes": ["square", "rectangle"], "show": ["sides"]}],
        point="★★★ Draw 4 straight sides that join at 4 corners.", ell="Frame: “I drew a ___.”", tier2="Trace around a tile first.",
        tell="“Use straight lines.”", watch="Drawing a circle. Response: “A circle has no sides. Make 4 straight sides.”", reveals="Draws a closed 4-sided shape."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="Find the shapes with 4 sides.",
        steps=["Point to each shape.", "Count its sides.", "Circle the square and the rectangle.", "Touch and count the rectangle's sides."],
        tools=[{"k": "shapes2d", "shapes": ["square", "circle", "rectangle", "triangle"], "show": ["sides"]}],
        point="Find and name squares and rectangles and say why: 4 straight sides.", reveals="Circles both 4-sided shapes and counts 4 on the rectangle.",
        ell="Frame: “This shape is a ___. It has 4 sides.”", tier2="Let the child hold real tiles.",
        watch="Circling only the square. Note it; do not correct during the exit ticket."),
]): p["guide"] = g

# ---------- 4-box warm-up, 2x2, easy to hard (Tim, 24 Nov: PK uses 4 boxes like other grades) ----------
from defs import _pk_w4 as w
_E = L["warm4"]
w.w4(L, [w.dots(4), _E[0], _E[1], w.position("ball", "under", "table", "on", when="last month")])


# ---- qw7 (26 Nov additions): Visual / concrete support card on every problem; warm4_guides
from lessons import _gd as _gd26


def _S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _add26(L, cards):
    for sec, lst in cards.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, sup in zip(L[sec], lst):
            p["guide"] = str(p.get("guide", "")) + _gd26(support=sup)


_SH = lambda *names: {"k": "shapes2d", "shapes": list(names), "show": ["sides"]}
_TALL = {"name": "rectangle", "rotate": 90}
_add26(L, {
    "prereq": [
        _S(["Put 4 cubes in a line.", "Touch and move each one: 1, 2, 3, 4."], ["Put a counter on each cube in the picture.", "Count the counters: 4."],
           "“One touch, one number. There are 4 cubes.”", [{"k": "counters", "n": 4, "color": "red"}]),
        _S(["Hold a ruler and a hoop.", "Run a finger along each one.", "The ruler does not bend: straight."], ["Run a finger along each line.", "Circle the one that does not bend."],
           "“This line does not bend. It is straight.”", [_SH("square", "circle")]),
    ],
    "ido": [
        _S(["Hold a real square tile.", "Put a sticker on each side as you count: 1, 2, 3, 4."], ["Trace each side in the picture.", "Say the number by each side."],
           "“1, 2, 3, 4. A square has 4 sides.”", [_SH("square")]),
        _S(["Hold a real rectangle tile.", "Count the sides: 1, 2, 3, 4.", "Find the 2 long sides."], ["Trace the long sides red, the short sides blue.", "Count: 4 sides."],
           "“2 long, 2 short: 4 sides. It is a rectangle.”", [_SH("rectangle")]),
    ],
    "wedo": [
        _S(["Put the 5 real shapes on the carpet.", "Trace each one and count the sides.", "Put the 4-sided ones in a hoop."], ["Point to each shape.", "Count the sides. Ring the ones with 4."],
           "“It has 4 sides. It goes in the hoop.”", [_SH("square", "circle", _TALL, "triangle", "rectangle")]),
        _S(["Make 2 hoops: 4 sides and not 4 sides.", "Count the sides of each tile.", "Put it in its hoop."], ["Point to each shape in the hoops.", "Count its sides. Is it in the right hoop?"],
           "“It has 4 sides.” “It does not have 4 sides.”", [_SH("rectangle", {"name": "square", "rotate": 45}, "circle", "triangle")]),
        _S(["Hold a square tile. Count the sides: 4.", "Turn it onto a corner.", "Count again: 4."], ["Point to the sides of each square.", "Count both: 4 and 4."],
           "“We turned it. It still has 4 sides. It is still a square.”", [_SH("square", {"name": "square", "rotate": 45})]),
        _S(["Give 4 craft sticks.", "Join the ends to make a square.", "Count the sticks: 4."], ["Point to each stick in the picture.", "Count: 4 sticks, 4 sides."],
           "“4 sticks make 4 sides.”", [_SH("square")]),
    ],
    "youdo": [
        _S(["Hold a square tile over each picture.", "Which one does it fit?"], ["Count the sides of each shape.", "Circle the one with 4 sides the same."],
           "“4 sides, all the same. It is a square.”", [_SH("circle", "square", "triangle")]),
        _S(["Put a counter on each side of a shape.", "4 counters? Color it."], ["Count the sides of each shape.", "Color the ones with 4."],
           "“The rectangle has 4 sides. The square has 4 sides.”", [_SH("rectangle", "circle", "square")]),
        _S(["Stand a rectangle tile up tall.", "Lay it on each picture to match."], ["Find 2 long sides and 2 short sides.", "Circle that shape."],
           "“2 long sides, 2 short sides. It is a rectangle.”", [_SH("circle", "triangle", _TALL)]),
        _S(["Make the shape with 4 craft sticks first.", "Then draw along the sticks."], ["Draw 4 dots for corners.", "Join them with 4 straight lines."],
           "“4 straight sides join at 4 corners.”", [{"k": "grid", "cols": 10, "rows": 7}]),
    ],
    "exit": [
        _S(["Hold each real tile.", "Trace and count its sides."], ["Point to each shape.", "Count its sides. Circle the ones with 4."],
           "“The square has 4 sides. The rectangle has 4 sides.”", [_SH("square", "circle", "rectangle", "triangle")]),
    ],
})

L["warm4_guides"] = [
    _gd26(intro="In this box we count the dots.", steps=["Touch each dot.", "Count: 1, 2, 3, 4.", "Say: “4.”"],
          point="Touch each dot once. The last number we say is how many.", ell="Frame: “There are 4 dots.”", tier2="Put a counter on each dot.",
          watch="Counting a dot twice. Response: “One touch, one number.”",
          tools=[{"k": "dotcards", "n": 4, "layout": "dice"}],
          support=_S(["Put a counter on each dot.", "Move them and count: 1, 2, 3, 4."], ["Point to each dot and count.", "Say the last number."],
                     "“1, 2, 3, 4. There are 4 dots.”", [{"k": "dotcards", "n": 4, "layout": "dice"}, {"k": "counters", "n": 4, "color": "red"}])),
    _gd26(intro="In this box we count the apples.", steps=["Touch each apple.", "Count: 1, 2, 3.", "Say: “3.”"],
          point="The last number we say tells how many apples.", ell="Frame: “There are 3 apples.”", tier2="Count real apples or counters.",
          watch="Saying 4. Response: “Touch each apple once. What did you say last?”",
          tools=[{"k": "objects", "items": [{"kind": "apple", "n": 3, "color": "red"}]}],
          support=_S(["Put 3 real apples in a line.", "Touch and move each one: 1, 2, 3."], ["Put a counter on each apple.", "Count the counters: 3."],
                     "“1, 2, 3. There are 3 apples.”", [{"k": "objects", "items": [{"kind": "apple", "n": 3, "color": "red"}]}])),
    _gd26(intro="In this box we find the big teddy.", steps=["Look at the 2 teddies.", "Which one takes up more space?", "Circle the big teddy."],
          point="Big means it takes up more space.", ell="Frame: “This teddy is big.”", tier2="Stand a big and a small teddy side by side.",
          watch="Circling the small teddy. Response: “Which one is bigger? Put your hands around it.”",
          tools=[{"k": "objects", "items": [{"kind": "teddy", "n": 1, "size": "small"}, {"kind": "teddy", "n": 1}]}],
          support=_S(["Stand a big and a small teddy side by side.", "Which one is taller and wider?"], ["Point to each teddy.", "Circle the bigger one."],
                     "“This teddy is big. That teddy is small.”", [{"k": "objects", "items": [{"kind": "teddy", "n": 1, "size": "small"}, {"kind": "teddy", "n": 1}]}])),
    _gd26(intro="In this box we find the ball under the table.", steps=["Look at the 2 pictures.", "Find the ball below the table top.", "Circle that picture."],
          point="Under means below something. The ball is below the table.", ell="Gesture: hand under the other hand for “under”.", tier2="Put a real ball on and under a table.",
          watch="Circling the ball on the table. Response: “Is it on top or below? Under is below.”",
          tools=[{"k": "position", "obj": "ball", "hide": True}],
          support=_S(["Put a real ball on a table, then under it.", "Say where it is each time."], ["Point to the ball in each picture.", "Say “on” or “under”."],
                     "“The ball is under the table.”", [{"k": "position", "obj": "ball", "hide": True}])),
]


# ---- best tools (Tim, 27 Nov; handoff/team/BESTTOOLS.md): 2-3 ranked tools per problem, then the support card's
# concrete and visual tools. Shapes with 4 sides: shapes2d with the sides to tap and count (built), geoboard (planned:
# 4 bands = 4 straight sides, like the craft sticks) and pattern-block squares to fit and turn.
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
import defs._bestpkb as bt  # noqa: E402
o = lambda s, i, j=0, **k: bt.own(L, s, i, j, **k)
SQ = bt.GB([[[0, 0], [3, 0], [3, 3], [0, 3]]], show=["sides"])
RE = bt.GB([[[0, 0], [4, 0], [4, 2], [0, 2]]], show=["sides"])
SR = bt.GB([[[0, 0], [2, 0], [2, 2], [0, 2]], [[2, 0], [4, 0], [4, 3], [2, 3]]], size=6, show=["sides"])
PBS = bt.PB(["square", "square"])
_sb(L, {
    "warm": [[o("warm", 0), bt.FD(4, "dice"), bt.CM(4, "counter", "line")], [bt.CM(3, "apple", "line"), o("warm", 1), bt.TF5(3)],
             [o("warm", 2), bt.OBS(("ball", 1, None, "small"), ("ball", 1))], [o("warm", 3), bt.TV([[1, 1, "table"], [1, 0, "ball"]], cols=3, rows=2, view="side", words=True)]],
    "prereq": [[bt.CM(4, "cube", "line"), bt.CU(4), bt.CT(4)], [o("prereq", 0), SQ]],
    "ido": [[bt.S2("square", show=["sides"]), SQ, PBS], [bt.S2("rectangle", show=["sides"]), RE]],
    "wedo": [[o("wedo", 0), SR], [o("wedo", 1), bt.VE(["4 sides"], ["rectangle", "square", "circle", "triangle"])],
             [o("wedo", 2), PBS, SQ], [SQ, bt.S2("square", show=["sides"])]],
    "youdo": [[o("youdo", 0), PBS], [o("youdo", 1), SR], [o("youdo", 2), bt.GB([[[0, 0], [2, 0], [2, 4], [0, 4]]], show=["sides"])], [SR, o("youdo", 3, 1), o("youdo", 3, 0)]],
    "exit": [[o("exit", 0), SR]],
})
_sst(L, {
    "warm": [(bt.CT(4), o("warm", 0)), (o("warm", 1), bt.TF5(3)), (o("warm", 2), o("warm", 2)), (o("warm", 3), o("warm", 3))],
    "prereq": [(bt.CU(4), bt.CM(4, "cube", "line")), (o("prereq", 0), SQ)],
    "ido": [(PBS, bt.S2("square", show=["sides"])), (RE, bt.S2("rectangle", show=["sides"]))],
    "wedo": [(SR, o("wedo", 0)), (o("wedo", 1), bt.VE(["4 sides"], ["rectangle", "square", "circle", "triangle"])), (PBS, o("wedo", 2)), (SQ, bt.S2("square", show=["sides"]))],
    "youdo": [(PBS, o("youdo", 0)), (bt.CT(4), o("youdo", 1)), (bt.PB(["square"]), o("youdo", 2)), (SR, o("youdo", 3, 0))],
    "exit": [(PBS, o("exit", 0))],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show how many dots on your fingers.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'dotcards', 'n': 4, 'layout': 'dice'}),
        dict(mode='hold_up', card='fingers', prompt='Show how many apples on your fingers.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3', tool={'k': 'countmat', 'n': 3, 'kind': 'apple', 'layout': 'line'}),
        dict(mode='point', prompt='Point to the big teddy.', choices=['left', 'right'], answer='right', at='right', correct_when='Points to the big teddy (on the right)', tool={'k': 'objects', 'items': [{'kind': 'teddy', 'n': 1, 'size': 'small'}, {'kind': 'teddy', 'n': 1}]}),
        dict(mode='point', prompt='Point to the ball under the table.', answer=2, at=2, correct_when='Points to the second picture (the ball is under the table)', tool={'k': 'position', 'obj': 'ball', 'hide': True}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show how many cubes on your fingers.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'countmat', 'n': 4, 'kind': 'cube', 'layout': 'line'}),
        dict(mode='point', prompt='Point to the straight line.', choices=['left', 'right'], answer='left', at='left', correct_when='Points to the first line (it is straight)', tool={'k': 'counters', 'n': 4, 'color': 'red'}),
    ],
    "ido": [
        dict(mode='hold_up', card='fingers', prompt='Show how many sides on your fingers.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4 sides. “This shape is a square. It has 4 sides.”', tool={'k': 'shapes2d', 'shapes': ['square'], 'show': ['sides']}),
        dict(mode='hold_up', card='fingers', prompt='Show how many sides on your fingers.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4 sides. “This shape is a rectangle. It has 4 sides.”', tool={'k': 'shapes2d', 'shapes': ['rectangle'], 'show': ['sides']}),
    ],
    "wedo": [
        dict(mode='point', prompt='Point to the shapes with 4 sides.', correct_when='Points to the square, the tall rectangle and the wide rectangle', tool={'k': 'shapes2d', 'shapes': ['square', 'circle', {'name': 'rectangle', 'rotate': 90}, 'triangle', 'rectangle'], 'show': ['sides']}),
        dict(mode='sort', prompt='Put each one in its group.', groups={'4 sides': ['rectangle', 'turned square'], 'Not 4 sides': ['circle', 'triangle']}, pics=_NP_PICS, correct_when='Moves or points each one to its group: 4 sides: rectangle, turned square; Not 4 sides: circle, triangle', tool={'k': 'shapes2d', 'shapes': ['rectangle', {'name': 'square', 'rotate': 45}, 'circle', 'triangle'], 'show': ['sides']}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is it still a square?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes (card or thumb up): Yes. It still has 4 sides. It is still a square.', tool={'k': 'shapes2d', 'shapes': ['square', {'name': 'square', 'rotate': 45}], 'show': ['sides']}),
        dict(mode='build', prompt='Make a square.', correct_when='Builds it: 4 sticks make a square.', tool={'k': 'geoboard', 'size': 5, 'shapes': [[[0, 0], [3, 0], [3, 3], [0, 3]]], 'show': ['sides']}),
    ],
    "youdo": [
        dict(mode='point', prompt='Point to the square.', choices=['left', 'middle', 'right'], answer='middle', at='middle', correct_when='Points to the square (in the middle)', tool={'k': 'shapes2d', 'shapes': ['circle', 'square', 'triangle'], 'show': ['sides']}),
        dict(mode='build', prompt='Use shape blocks to show the shapes with 4 sides.', correct_when='Builds it: the rectangle and the square', tool={'k': 'shapes2d', 'shapes': ['rectangle', 'circle', 'square'], 'show': ['sides']}),
        dict(mode='point', prompt='Point to the rectangle.', choices=['left', 'right'], answer='right', at='right', correct_when='Points to the tall rectangle (on the right)', tool={'k': 'shapes2d', 'shapes': ['circle', 'triangle', {'name': 'rectangle', 'rotate': 90}], 'show': ['sides']}),
        dict(mode='build', prompt='Use bands on the geoboard to show a shape with 4 sides.', correct_when='Builds it: a square or a rectangle (4 straight sides)', tool={'k': 'geoboard', 'size': 6, 'shapes': [[[0, 0], [2, 0], [2, 2], [0, 2]], [[2, 0], [4, 0], [4, 3], [2, 3]]], 'show': ['sides']}),
    ],
    "exit": [
        dict(mode='point', prompt='Point to the shapes with 4 sides.', correct_when='Points to the square and the rectangle; the child counts 4 sides on the rectangle', tool={'k': 'shapes2d', 'shapes': ['square', 'circle', 'rectangle', 'triangle'], 'show': ['sides']}),
    ],
})
