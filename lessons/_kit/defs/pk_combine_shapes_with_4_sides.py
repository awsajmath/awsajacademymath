"""PK4 · Combine shapes with 4 sides (WRM Reception Autumn Block 6 Step 2).
Sources: the teaching slides (squares are the same because they all have 4 equal sides; rectangles have 2 short and
2 long sides; fold a square to make a rectangle, fold a rectangle to make a square; fold twice to see 4 shapes inside),
the step page (notes and guidance, key questions, sentence stems, adult-led learning: combine paper squares and
rectangles to make new shapes, fill an outline with no gaps, fold and predict, print with bricks) and its Guide D
teaching guide. All pictures are redrawn."""
from lessons import _gd
from defs._pk_a import frame, side, stack, caption, balance, pos, INK
from defs._pk_b3 import V, opts, shape, joined, outline, arrow, plus, RC, SQ, ORG, PUR

F = lambda s: frame(s, pad=10)
TWO_RECT = joined([(0, 0, 1, 2), (1, 0, 1, 2)], u=60)                 # 2 tall rectangles make a square
TWO_SQ = joined([(0, 0, 1, 1), (1, 0, 1, 1)], u=70, cols=[SQ, ORG])   # 2 squares make a rectangle
FOUR_SQ = joined([(0, 0, 1, 1), (1, 0, 1, 1), (0, 1, 1, 1), (1, 1, 1, 1)], u=60, cols=[SQ, ORG, RC, PUR])

L = dict(
    id="PK_Combine_shapes_with_4_sides", warm_h=30, check_h=46,
    tools=["shapes2d", "grid", "counters"],
    grade="PK4",
    title="Combine shapes with 4 sides",
    ican="I can join and fold shapes to make new shapes.",
    ccss="K.G.B.6",
    wrm="WRM Reception · Autumn Block 6 · Step 2",
    warm_domains=["Position", "Mass"],
    prereq=[
        dict(q=f'Circle the square.{V(opts(shape("rect", 90), shape("square", 90), shape("circle", 90)))}', a="the square (in the middle)", slide="Circle the square."),
        dict(q=f'Circle the rectangle.{V(opts(shape("tri", 90), shape("circle", 72), shape("rect", 90)))}', a="the rectangle (on the right)", slide="Circle the rectangle."),
    ],
    intro=dict(
        vocab=[("join", "push shapes together"), ("fold", "bend paper so the edges meet"), ("make", "build a new shape")],
        svg=side(shape("tall", 110), plus(), shape("tall", 110, col=SQ), arrow(), TWO_RECT, gap=20),
        rule="We can join shapes to make a new shape. We can fold a shape to see shapes inside.",
        stem="The shapes make a ___.",
    ),
    ido=[
        dict(prompt="Join 2 rectangles. What shape do they make?", svg=side(shape("tall", 120), plus(), shape("tall", 120, col=SQ), arrow(), TWO_RECT, gap=24),
             a="a square. “The shapes make a square.”",
             notes="SHOW 2 paper rectangles. SAY: 'I join them. I push the long sides together.' No gaps. Count the sides of the new shape: 4, all the same. "
                   "All say: 'The shapes make a square.'"),
        dict(prompt="Fold the square. What shape do you see?", svg=side(shape("bigsq", 120, col="#f4b183"), arrow(), shape("tall", 120, col="#f4b183"), gap=30),
             a="a rectangle. “I can fold this shape to make a rectangle.”",
             notes="SHOW a paper square. SAY: 'I fold it. The edges meet.' Fold it in front of the class. Open it: 'Look at the fold line.' "
                   "Fold again and hold up the folded shape: 'It is a rectangle.' All say: 'I can fold this shape to make a rectangle.'"),
    ],
    wedo=[
        dict(prompt="Join 2 squares. What shape do they make?", svg=side(shape("square", 100), plus(), shape("square", 100, col=ORG), arrow(), TWO_SQ, gap=22),
             a="a rectangle (2 long sides, 2 short sides)",
             notes="Give pairs 2 paper squares. ASK: 'What shape can you make?' Children join them. Count the sides: 4. "
                   "Point to the long and short sides. All say: 'The shapes make a rectangle.'"),
        dict(prompt="Fold the rectangle. What shape do you see?", svg=side(shape("tall", 130, col="#f4b183", dash="h"), arrow(), shape("square", 90, col="#f4b183"), gap=30),
             a="a square",
             notes="Children fold a paper rectangle along the dashed line. ASK: 'What shape is it now?' Count the sides: 4, all the same. "
                   "All say: 'I can fold this shape to make a square.'"),
        dict(prompt="Fold the square 2 times. Count the small shapes.", svg=side(shape("bigsq", 120, col="#e8524a", dash="x"), arrow(), FOUR_SQ, gap=30),
             a="4 small squares inside",
             notes="Fold a paper square in half, then in half again. Open it. ASK: 'How many small shapes can you see?' Count: 4. "
                   "SAY: 'A shape can have shapes inside it.'"),
        dict(prompt="Fill the big square with shapes. No gaps.", svg=side(outline(2, 2, u=70, write=False), arrow(), joined([(0, 0, 2, 1), (0, 1, 1, 1), (1, 1, 1, 1)], u=70), gap=30),
             a="for example 1 rectangle and 2 squares",
             notes="Draw a big square outline on the floor. Children fill it with paper squares and rectangles. ASK: 'Any gaps? Any overlaps?' "
                   "Talk about a different way to fill it."),
    ],
    youdo=[
        dict(stars=1, prompt="Circle the shape they make.", svg=stack(side(shape("tall", 100), shape("tall", 100, col=SQ), gap=30),
                                                                         opts(shape("square", 90), shape("circle", 90), shape("tri", 90)), gap=26, write=True),
             a="the square"),
        dict(stars=1, prompt="Fold the square. Circle the shape you make.", svg=side(shape("bigsq", 110, col="#f4b183", dash="h"), arrow(),
                                                                                         opts(shape("circle", 80), shape("rect", 90, col="#f4b183"), shape("tri", 80)), gap=26, write=True),
             a="the rectangle (in the middle)"),
        dict(stars=2, prompt="Circle the shape 2 squares make.", svg=stack(side(shape("square", 80), shape("square", 80, col=ORG), gap=30),
                                                                              opts(shape("tri", 80), shape("rect", 90), shape("circle", 80)), gap=26, write=True),
             a="the rectangle (in the middle)"),
        dict(stars=3, prompt="Draw lines. Make 4 small squares.", svg=outline(3, 3, u=60), a="2 lines (1 down, 1 across) make 4 small squares"),
    ],
    exit=[
        dict(wide=True, prompt="Fold the square. Circle the shape you make.", svg=side(shape("bigsq", 120, col="#f4b183", dash="v"), arrow(),
                                                                                       opts(shape("tall", 90, col="#f4b183"), shape("circle", 90), shape("tri", 90)), gap=30, write=True), work="",
             a="the rectangle (on the left)"),
    ],
)
L["sheet_skip"] = ["learn", "ido", "wedo"]
L["warm4"] = [
    dict(q=f'Circle the ball <b>under</b> the table.{V(side(F(pos("ball", "on", "table", W=170, H=140)), F(pos("ball", "under", "table", W=170, H=140)), gap=24))}',
         a="the second picture (the ball is under the table)", slide="Circle the ball under the table.", strand="Position", when="last month", calc=False),
    dict(q=f'Circle the <b>heavier</b> one.{V(balance("feather", "brick", heavy="right"))}', a="the brick (its side is down)",
         slide="Circle the heavier one.", strand="Mass", when="last term", calc=False),
]
L["warm"] = [dict(low=L["warm4"][0], high=L["warm4"][1])]
L["student_intro"] = "In this lesson we will join shapes. We will fold shapes to make new shapes."

L["guide_src"] = "White Rose Teaching Guide (Guide D) · Reception · Autumn · Block 6 · Step 2 · Combine shapes with 4 sides"
L["guide_url"] = "https://drive.google.com/file/d/1VDNKivjTfrLDLy3wpzPZBMrOo5nccBG5/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>We join shapes with 4 sides to make new shapes, and fold them to see shapes inside: “The shapes make a ___.” “I can fold this shape to make a ___.”</p>
<div class="dnm"><b>Do not miss:</b> shapes join edge to edge: no gaps, no overlaps.</div>
<h4>Key model</h4><p>Flat paper squares and rectangles that children can push together and fold.</p>
<h4>Avoid</h4><p>The word “half” and fractions. 3-D words (cube, rectangular prism).</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>2 boxes, 3 minutes. Read each question aloud; children point first, then circle. Review: position, heavier.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Point to the square.</li><li>Point to the rectangle.</li></ul>
<div class="dnm"><b>Gate:</b> if a child cannot name a square and a rectangle, trace and count 4 sides on real tiles first (Step 1).</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>join</b> = push shapes together</li><li><b>fold</b> = bend paper so the edges meet</li><li><b>make</b> = build a new shape</li></ul>
<h4>Teacher words</h4><ul><li>“Which shape could these 2 make?”</li><li>“What shape do you see when you fold it?”</li><li>“Any gaps?”</li></ul>
<h4>Resources</h4><p>Paper squares and rectangles in different sizes, a big square outline, small bricks and paint for printing, the book Square (Mac Barnett).</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Join 2 rectangles: a square.</li><li>Fold a square: a rectangle.</li><li>Say the stem each time.</li></ol>
<h4>Watch for</h4><ul><li><b>Leaves a gap:</b> “Push the sides together. They touch.”</li></ul>""",
    "We Do": """<h4>Whole-class activities</h4><p>Join 2 squares, fold a rectangle, fold a square 2 times, fill a big outline with shapes.</p>
<h4>Watch for</h4><ul><li><b>Thinks the folded shape is a new, unrelated shape:</b> open it again: “It was the square. Now we see 2 rectangles inside.”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Read each prompt aloud. Paper shapes on the tables to try first. Check every child's first ★ within 2 minutes.</p>
<h4>Skip if overloaded</h4><p>Protect: join 2 rectangles, fold a square. Leave the lines (★★★) for later.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes, paper shapes in hand)</h4><ul><li>Child folds a square and circles the rectangle.</li><li>If time: “Use 2 shapes to make a bigger square.” (2 rectangles)</li></ul>
<h4>Show call</h4><p>Hold up 2 rectangles. “Which shapes could these make? Show me.”</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and check. Page 2: You Do and the exit ticket. Learn, I Do and We Do are on the slides only.</p>
<h4>Sentence stems</h4><p>“The shapes make a ___.” “I can fold this shape to make a ___.”</p><h4>Support</h4><p>Paper shapes to join and fold before circling.</p>""",
}
L["warm_guide"] = _gd(point="Warm-up is review, not new learning.",
                      tier2="Read every question aloud. Let children point first. Help: act out under with a real ball and table; hold a brick and a feather.")
for p, g in zip(L["prereq"], [
    _gd(intro="We find the square.", steps=["Count the sides of each shape.", "Find 4 sides, all the same.", "Circle the square."],
        tools=[{"k": "shapes2d", "shape": "square"}],
        point="A square has 4 sides, all the same length. That is how we know it from a rectangle.", say="“Which one is the square? How do you know?”", ell="Frame: “This shape is a square.”",
        tier2="Give a square tile to match.", watch="Circling the rectangle. Response: “Run your finger on each side. Are all the sides the same?”"),
    _gd(intro="We find the rectangle.", steps=["Count the sides of each shape.", "Find 2 long sides and 2 short sides.", "Circle the rectangle."],
        tools=[{"k": "shapes2d", "shape": "rectangle"}],
        point="A rectangle has 4 sides: 2 long and 2 short. The long sides make it look stretched.", say="“Which one is the rectangle? How do you know?”", ell="Gesture long and short with your hands.",
        tier2="Give a rectangle tile to match.", watch="Circling the triangle. Response: “Count the sides. A triangle has 3. A rectangle has 4.”",
        stuck="Gate: if a child cannot name both shapes, go back to Step 1 tiles: trace, count, name."),
]): p["guide"] = g
L["learn_guide"] = _gd(point="Shapes can join to make new shapes. A fold shows shapes inside.",
                       ell="Pre-teach 3 words with actions: join (push 2 hands together), fold (fold a paper), make (build).",
                       student="“The shapes make a ___.” Rehearse: choral, partner, on your own.",
                       tier2="Use real paper shapes for every example.")
for p, g in zip(L["ido"], [
    _gd(intro="We join 2 rectangles.",
        steps=["Hold 2 rectangles.", "Push the long sides together.", "Count the sides of the new shape: 4.", "Say: “The shapes make a square.”"],
        tools=[{"k": "shapes2d", "shape": "rectangle"}],
        point="2 rectangles can make a square. Together the sides are all the same length, so it is a square.", say="“What shape do they make? How do you know?”", student="“The shapes make a square.”",
        ell="Act it out: push 2 hands together.", tier2="Join real paper rectangles on a square outline.",
        watch="Overlapping the shapes. Response: “Edges touch. No overlap. Then we can see the new shape.”"),
    _gd(intro="We fold a square.",
        steps=["Hold the square.", "Fold it so the edges meet.", "Count the sides: 4.", "Say: “I can fold this shape to make a rectangle.”"],
        tools=[{"k": "shapes2d", "shape": "square"}],
        point="A folded square makes a rectangle. The fold halves one side, so we get 2 long and 2 short sides.", say="“What shape do you see? How do you know?”", student="“A rectangle.”",
        ell="Say “fold” as you fold.", tier2="Pre-mark the fold line.",
        watch="Calling it a square. Response: “Find the long sides. Long and short sides: a rectangle.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="We join 2 squares.",
        steps=["Push 2 squares together.", "Count the sides: 4.", "Find the long sides.", "Say: “The shapes make a rectangle.”"],
        tools=[{"k": "shapes2d", "shape": "square"}],
        point="2 squares side by side make a rectangle: 2 long sides and 2 short sides.", say="“Which shape do they make? How do you know?”", student="“The shapes make a rectangle.”",
        ell="Frame: “The shapes make a ___.”", tier2="Join real squares on a rectangle outline.",
        watch="Saying “2 squares”. Response: “Yes, and together they make 1 new shape. Trace around the outside.”"),
    _gd(intro="We fold a rectangle.",
        steps=["Fold on the dashed line.", "Count the sides: 4, all the same.", "Say: “I can fold this shape to make a square.”"],
        tools=[{"k": "shapes2d", "shape": "rectangle"}],
        point="A folded rectangle can make a square. Now all 4 sides are the same length.", say="“What shape is it now? How do you know?”", student="“A square.”",
        ell="Fold with the children, saying “fold”.", tier2="Pre-fold the paper.",
        watch="Folding the wrong way. Response: “Fold on the line, so the 2 halves match. Then check the sides.”"),
    _gd(intro="We fold a square 2 times.",
        steps=["Fold the square.", "Fold it again.", "Open it.", "Count the small squares: 4."],
        tools=[{"k": "shapes2d", "shape": "square"}],
        point="A shape can have shapes inside it. 2 folds cut the square into 4 small squares.", say="“How many small shapes? What shape is each one? How do you know?”", student="“4 small squares.”",
        ell="Point and count with the class.", tier2="Color each small square a new color.",
        watch="Counting the lines, not the shapes. Response: “Touch each small square. Count the shapes, not the lines.”"),
    _gd(intro="We fill the big square with shapes.",
        steps=["Put a shape in a corner.", "Add shapes edge to edge.", "Check: no gaps."],
        tools=[{"k": "shapes2d", "shapes": ["square", "square", "rectangle"]}, {"k": "grid", "cols": 2, "rows": 2}],
        point="Fill a space with no gaps and no overlaps. The shapes fit when their sides match.", say="“Any gaps? Which shape fits the gap? Why?”", student="“No gaps.”",
        ell="Frame: “I used ___.”", tier2="Give the exact shapes needed.",
        watch="Leaving gaps. Response: “What shape is the gap? Find a shape with the same sides.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem we join 2 rectangles.",
        steps=["Look at the 2 rectangles.", "Think: push them together.", "Circle the shape they make."],
        tools=[{"k": "shapes2d", "shape": "rectangle"}],
        point="2 rectangles make a square: the new shape has 4 sides, all the same.", ell="Frame: “The shapes make a square.”", tier2="Join 2 paper rectangles first.",
        tell="“Push them together in your head.”", watch="Circling the triangle. Response: “Count its sides. 3. Our new shape has 4.”"),
    _gd(intro="In this problem we fold the square.",
        steps=["Look at the fold line: it goes across.", "Fold a paper square the same way.", "Circle the shape you make."],
        tools=[{"k": "shapes2d", "shape": "square"}],
        point="A square folded across makes a long, flat rectangle: 2 long and 2 short sides, because the fold halves 2 of the sides.", ell="Frame: “I can fold this shape to make a rectangle.”", tier2="Fold a real paper square.",
        tell="“Fold on the line.”", watch="Circling the circle. Response: “Does a circle have sides? Our paper has straight sides.”"),
    _gd(intro="In this problem we join 2 squares.",
        steps=["Look at the 2 squares.", "Push them together.", "Circle the rectangle."],
        tools=[{"k": "shapes2d", "shape": "square"}],
        point="★★ 2 squares make a rectangle: it is long, with 2 long and 2 short sides.", ell="Frame: “The shapes make a rectangle.”", tier2="Join 2 paper squares.",
        tell="“The new shape is long.”", watch="Circling a square. Response: “Put 2 squares together. Is it long? Count the sides.”"),
    _gd(intro="In this problem we draw lines in the square.",
        steps=["Draw 1 line down the middle.", "Draw 1 line across the middle.", "Count the small squares: 4."],
        tools=[{"k": "grid", "cols": 6, "rows": 6}, {"k": "shapes2d", "shape": "square", "show": ["sides"]}],
        point="★★★ 1 line down and 1 line across make 4 small squares inside the big square.", ell="Frame: “I see 4 squares.”", tier2="Fold a paper square 2 times first.",
        tell="“Go from side to side.”", watch="Lines that stop in the middle. Response: “Go all the way to the side, so each small shape is closed.”",
        reveals="Sees shapes inside a shape."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="Fold the square. Which shape do you make?",
        steps=["Fold a paper square on the line.", "Look at the sides: 2 long, 2 short.", "Circle the shape you make."],
        tools=[{"k": "shapes2d", "shape": "square"}],
        point="Fold and join shapes with 4 sides; say which new shape and why, from its sides.", reveals="Folds evenly, names the rectangle, joins edge to edge with no gaps.",
        ell="Frame: “I can fold this shape to make a ___.”", tier2="Let the child fold real paper.",
        watch="Overlapping when joining. Note it; do not correct during the exit ticket."),
]): p["guide"] = g

# ---------- 4-box warm-up, 2x2, easy to hard (Tim, 24 Nov: PK uses 4 boxes like other grades) ----------
from defs import _pk_w4 as w
_E = L["warm4"]
w.w4(L, [w.dots(5), w.count("duck", 4, [3, 4, 5], when="last week"), _E[0], _E[1]])


# ---- qw7 (26 Nov additions): intro + pre-loaded tools + Visual / concrete support card on every problem; warm4_guides
from lessons import _gd as _gd26


def _S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _add26(L, cards):
    """cards: {section: [(intro, tools, support), ...]}; adds an intro and tools at the top (if the note has none) and the card."""
    for sec, lst in cards.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, (intro, tools, sup) in zip(L[sec], lst):
            g = str(p.get("guide", ""))
            head = _gd26(intro=intro if "<h4>Introduce</h4>" not in g else None,
                         tools=tools if "gtools" not in g.split("gsupport")[0] else None)
            p["guide"] = head + g + _gd26(support=sup)


SH = lambda *n, **k: {"k": "shapes2d", "shapes": list(n), **k}
JOIN_RR = _S(["Cut 2 paper rectangles, long and thin.", "Push the long sides together. No gap.", "Count the sides of the new shape: 4, all the same."],
             ["Draw 2 rectangles side by side.", "Trace around the outside: a square."], "“2 rectangles joined make a square.”", [SH("rectangle", "rectangle", "square", show=["sides"])])
FOLD_SR = _S(["Take a paper square.", "Fold it so the edges meet.", "Look at the folded shape: 2 long and 2 short sides."],
             ["Draw the square and its fold line.", "Color one half: a rectangle."], "“Half of a square is a rectangle.”", [SH("square", "rectangle", show=["sides"])])
JOIN_SS = _S(["Take 2 paper squares.", "Push 2 sides together. No gap.", "Count the sides: 2 long, 2 short."],
             ["Draw 2 squares side by side.", "Trace around the outside: a rectangle."], "“2 squares joined make a long rectangle.”", [SH("square", "square", "rectangle", show=["sides"])])
_add26(L, {
    "prereq": [
        (None, None, _S(["Hold a rectangle, a square and a circle.", "Run a finger along each side. Find 4 sides, all the same."], ["Number the 4 sides of the square.", "Point to each corner."],
                        "“4 sides, all the same: a square.”", [SH("rectangle", "square", "circle", show=["sides"])])),
        (None, None, _S(["Hold a triangle, a circle and a rectangle.", "Find 4 sides: 2 long, 2 short."], ["Trace the long sides in red, the short sides in blue."],
                        "“2 long sides and 2 short sides: a rectangle.”", [SH("triangle", "circle", "rectangle", show=["sides"])])),
    ],
    "ido": [(None, None, JOIN_RR), (None, None, FOLD_SR)],
    "wedo": [
        (None, None, JOIN_SS),
        (None, None, _S(["Take a paper rectangle.", "Fold it on the dashed line.", "Count the sides: 4, all the same."], ["Draw the rectangle and the fold line.", "Color one half: a square."],
                        "“Half of this rectangle is a square.”", [SH("rectangle", "square", show=["sides"])])),
        (None, None, _S(["Fold a paper square in half, then in half again.", "Open it. Trace the fold lines.", "Count the small squares: 4."],
                        ["Draw a square. Draw 1 line down and 1 line across.", "Number the small squares 1 to 4."], "“2 folds make 4 small squares inside.”",
                        [{"k": "grid", "cols": 2, "rows": 2}, SH("square", show=["sides"])])),
        (None, None, _S(["Put a big square outline on the table.", "Fill it with 1 paper rectangle and 2 paper squares.", "Check: no gaps, no shapes on top of each other."],
                        ["Draw the big square on squared paper.", "Color 1 rectangle and 2 squares inside it."], "“The sides match, so the shapes fit with no gaps.”",
                        [{"k": "grid", "cols": 2, "rows": 2}, SH("square", "square", "rectangle")])),
    ],
    "youdo": [
        (None, None, JOIN_RR),
        (None, None, FOLD_SR),
        (None, None, JOIN_SS),
        (None, None, _S(["Fold a paper square 2 times.", "Open it. Draw on the fold lines."], ["Draw 1 line from top to bottom in the middle.", "Draw 1 line from side to side. Count: 4."],
                        "“Each line goes all the way across. Now there are 4 small squares.”", [{"k": "grid", "cols": 6, "rows": 6}])),
    ],
    "exit": [(None, None, FOLD_SR)],
})

L["warm4_guides"] = [
    _gd26(intro="In this box we count the dots.", steps=["Touch each dot.", "Say one number for each dot.", "The last number is how many: 5."],
          point="We see 5 dots like a die: 4 corners and 1 in the middle.", ell="Frame: “There are 5 dots.”", tier2="Put a counter on each dot.",
          watch="Counting the middle dot twice. Response: “Touch each dot once.”", tools=[{"k": "dice", "n": 1, "value": 5}],
          support=_S(["Put 5 counters on the dots.", "Move each one as you count: 1 to 5."], ["Draw the 5 dots.", "Check off each one as you count."],
                     "“The last number tells how many: 5.”", [{"k": "dotcards", "n": 5}, {"k": "fingers", "n": 5}])),
    _gd26(intro="In this box we count the ducks.", steps=["Touch each duck.", "Count: 1, 2, 3, 4.", "Circle 4."],
          point="One number for each duck. The last number tells how many: 4.", ell="Frame: “There are 4 ducks.”", tier2="Put a counter on each duck.",
          watch="Circling 5. Response: “Touch each duck once. Say the last number.”", tools=[{"k": "counters", "n": 4, "color": "yellow"}, {"k": "numcards", "from": 3, "to": 5}],
          support=_S(["Put a counter on each duck.", "Move each one as you count: 1 to 4."], ["Point to each duck.", "Find the card 4."],
                     "“The last number is how many: 4.”", [{"k": "counters", "n": 4, "color": "yellow"}, {"k": "fingers", "n": 4}])),
    _gd26(intro="In this box we find the ball under the table.", steps=["Look at each picture.", "Find the ball below the table top.", "Circle that picture."],
          point="Under means below something: the table top is over the ball.", ell="Frame: “The ball is under the table.” Point down for “under”.",
          tier2="Put a real ball on, then under, a table.", watch="Circling the ball on the table. Response: “On is on top. Under is below.”",
          tools=[{"k": "position", "obj": "ball", "hide": True}],
          support=_S(["Put a ball on a table. Say “on”.", "Put it under the table. Say “under”."], ["Point to the table top in each picture.", "Is the ball above or below it?"],
                     "“Under means below.”", [{"k": "position", "obj": "ball", "hide": True}])),
    _gd26(intro="In this box we find the heavier one.", steps=["Look at the balance.", "Find the side that is down.", "Circle the brick."],
          point="The heavier one pushes its side of the balance down.", ell="Frame: “The brick is heavier.”", tier2="Hold a brick in one hand and a feather in the other.",
          watch="Circling the side that is up. Response: “Heavy goes down.”", tools=[{"k": "scale", "mode": "balance", "left": ["leaf"], "right": ["cube", "cube", "cube"]}],
          support=_S(["Put a feather and a brick on a balance.", "The brick side goes down."], ["Point to the low side.", "Circle what is on it."],
                     "“The heavier side goes down.”", [{"k": "scale", "mode": "balance", "left": ["leaf"], "right": ["cube", "cube", "cube"]}])),
]


# ---------- best tools (handoff/team/BESTTOOLS.md, Tim 27 Nov): each problem's 2-3 best tools, ranked, pre-loaded with its
# values (rank 1 = the lesson's own model, then the bridge, then another view), and the support card's concrete / visual tools
from lessons import set_best, set_support_tools  # noqa: E402
from defs import _bpka as b  # noqa: E402
_SQ2 = lambda *s: b.S2(*s, show=["sides"])
_GSQ = [[[0, 0], [2, 0], [2, 2], [0, 2]]]
set_best(L, {
    "warm": [
        [b.DI(5), b.DC(5, "dice"), b.FD(5, "dice")],
        [b.CM(4, "duck", "line"), b.CN(4, color="yellow"), b.NC(3, 5)],
        [b.POS("ball"), b.PS("table", [["ball", "under", "table"]], ask="under")],
        [b.BAL(["leaf"], ["cube", "cube", "cube"]), b.BAL(["leaf"], ["cube"])],
    ],
    "prereq": [
        [b.S2("rectangle", "square", "circle", show=["sides"], hide=True), b.GB([[[0, 0], [2, 0], [2, 2], [0, 2]]], show=["sides"]), b.PB(["square"])],
        [b.S2("triangle", "circle", "rectangle", show=["sides"], hide=True), b.GB([[[0, 0], [4, 0], [4, 2], [0, 2]]], show=["sides"]), b.HUNT(["door", "book", "window"], ["rectangle"], mode="2d")],
    ],
    "ido": [
        [b.PF("square", folds=["half"]), _SQ2("rectangle", "rectangle", "square"), b.GB([[[0, 0], [1, 0], [1, 2], [0, 2]], [[1, 0], [2, 0], [2, 2], [1, 2]]], show=["sides"])],
        [b.PF("square", folds=["half"]), _SQ2("square", "rectangle"), b.PART("square", 2)],
    ],
    "wedo": [
        [b.PB(["square", "square"], outline="rectangle"), _SQ2("square", "square", "rectangle"), b.GB([[[0, 0], [2, 0], [2, 2], [0, 2]], [[2, 0], [4, 0], [4, 2], [2, 2]]], show=["sides"])],
        [b.PF("strip", folds=["half"]), _SQ2("rectangle", "square"), b.PART("rectangle", 2)],
        [b.PF("square", folds=["half", "half"]), b.PART("square", 4), {"k": "grid", "cols": 2, "rows": 2}],
        [b.PB(["square", "square"], outline="square", big=True), {"k": "grid", "cols": 2, "rows": 2}, _SQ2("square", "square", "rectangle")],
    ],
    "youdo": [
        [_SQ2("rectangle", "rectangle", "square"), b.PF("square", folds=["half"]), b.GB([[[0, 0], [1, 0], [1, 2], [0, 2]], [[1, 0], [2, 0], [2, 2], [1, 2]]], show=["sides"])],
        [b.PF("square", folds=["half"]), _SQ2("square", "rectangle"), b.PART("square", 2)],
        [b.PB(["square", "square"], outline="rectangle"), _SQ2("square", "square", "rectangle")],
        [b.PF("square", folds=["half", "half"]), b.PART("square", 4), {"k": "grid", "cols": 2, "rows": 2}],
    ],
    "exit": [
        [b.PF("square", folds=["half"]), _SQ2("square", "rectangle"), b.PART("square", 2)],
    ],
})
set_support_tools(L, {
    "warm": [(b.CN(5, color="red"), b.DC(5, "dice")), (b.CM(4, "duck", "line"), b.NC(3, 5)),
             (b.PS("table", [["ball", "on", "table"], ["ball", "under", "table"]], ask="under"), b.POS("ball")),
             (b.BAL(["leaf"], ["cube", "cube", "cube"]), b.BAL(["leaf"], ["cube", "cube", "cube"]))],
    "prereq": [(b.PB(["square"]), b.S2("rectangle", "square", "circle", show=["sides"])), (b.PB(["square"]), b.S2("triangle", "circle", "rectangle", show=["sides"]))],
    "ido": [(b.PF("square", folds=["half"]), _SQ2("rectangle", "rectangle", "square")), (b.PF("square", folds=["half"]), _SQ2("square", "rectangle"))],
    "wedo": [(b.PB(["square", "square"], outline="rectangle"), _SQ2("square", "square", "rectangle")), (b.PF("strip", folds=["half"]), _SQ2("rectangle", "square")),
             (b.PF("square", folds=["half", "half"]), {"k": "grid", "cols": 2, "rows": 2}), (b.PB(["square", "square"], outline="square", big=True), {"k": "grid", "cols": 2, "rows": 2})],
    "youdo": [(b.PF("square", folds=["half"]), _SQ2("rectangle", "rectangle", "square")), (b.PF("square", folds=["half"]), _SQ2("square", "rectangle")),
              (b.PB(["square", "square"], outline="rectangle"), _SQ2("square", "square", "rectangle")), (b.PF("square", folds=["half", "half"]), {"k": "grid", "cols": 2, "rows": 2})],
    "exit": [(b.PF("square", folds=["half"]), _SQ2("square", "rectangle"))],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
_NPP = {"rectangle": shape("rect", 90, col="#f4b183"), "circle": shape("circle", 90), "triangle": shape("tri", 90)}
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show how many dots on your fingers.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'dice', 'n': 1, 'value': 5}),
        dict(mode='tap', card='number', prompt='Point to the number that shows how many ducks.', choices=[3, 4, 5], answer=4, correct_when='Points to or taps 4: 4', tool={'k': 'countmat', 'n': 4, 'kind': 'duck', 'layout': 'line'}),
        dict(mode='point', prompt='Point to the ball under the table.', answer=2, at=2, correct_when='Points to the second picture (the ball is under the table)', tool={'k': 'position', 'obj': 'ball', 'hide': True}),
        dict(mode='point', prompt='Point to the heavier one.', correct_when='Points to the brick (its side is down)', tool={'k': 'scale', 'mode': 'balance', 'left': ['leaf'], 'right': ['cube', 'cube', 'cube']}),
    ],
    "prereq": [
        dict(mode='point', prompt='Point to the square.', choices=['left', 'middle', 'right'], answer='middle', at='middle', correct_when='Points to the square (in the middle)', tool={'k': 'shapes2d', 'shapes': ['rectangle', 'square', 'circle'], 'show': ['sides'], 'hideNames': True}),
        dict(mode='point', prompt='Point to the rectangle.', choices=['left', 'right'], answer='right', at='right', correct_when='Points to the rectangle (on the right)', tool={'k': 'shapes2d', 'shapes': ['triangle', 'circle', 'rectangle'], 'show': ['sides'], 'hideNames': True}),
    ],
    "ido": [
        dict(mode='say', prompt='What shape do they make?', frame='The shapes make a ___.', correct_when='Says it (or points while the adult says it): a square. “The shapes make a square.”', tool={'k': 'paperfold', 'shape': 'square', 'folds': ['half']}),
        dict(mode='say', prompt='What shape do you see?', frame='I can fold this shape to make a ___.', correct_when='Says it (or points while the adult says it): a rectangle. “I can fold this shape to make a rectangle.”', tool={'k': 'paperfold', 'shape': 'square', 'folds': ['half']}),
    ],
    "wedo": [
        dict(mode='say', prompt='What shape do they make?', frame='It is ___.', correct_when='Says it (or points while the adult says it): a rectangle (2 long sides, 2 short sides)', tool={'k': 'patternblocks', 'pieces': ['square', 'square'], 'outline': 'rectangle'}),
        dict(mode='say', prompt='What shape do you see?', frame='I can see ___.', correct_when='Says it (or points while the adult says it): a square', tool={'k': 'paperfold', 'shape': 'strip', 'folds': ['half']}),
        dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4 small squares inside', tool={'k': 'paperfold', 'shape': 'square', 'folds': ['half', 'half']}),
        dict(mode='build', prompt='Fill the big square with shapes.', correct_when='Builds it: for example 1 rectangle and 2 squares', tool={'k': 'patternblocks', 'pieces': ['square', 'square'], 'outline': 'square', 'big': True}),
    ],
    "youdo": [
        dict(mode='point', prompt='Point to the shape they make.', correct_when='Points to the square', tool={'k': 'shapes2d', 'shapes': ['rectangle', 'rectangle', 'square'], 'show': ['sides']}),
        dict(mode='tap', card='picture', prompt='Point to the shape you make.', choices=['circle', 'rectangle', 'triangle'], answer='rectangle', pics=_NPP, correct_when='Points to the rectangle (in the middle)', tool={'k': 'paperfold', 'shape': 'square', 'folds': ['half']}),
        dict(mode='point', prompt='Point to the shape 2 squares make.', choices=['left', 'middle', 'right'], answer='middle', at='middle', correct_when='Points to the rectangle (in the middle)', tool={'k': 'patternblocks', 'pieces': ['square', 'square'], 'outline': 'rectangle'}),
        dict(mode='build', prompt='Use a paper square to show lines.', correct_when='Builds it: 2 lines (1 down, 1 across) make 4 small squares', tool={'k': 'paperfold', 'shape': 'square', 'folds': ['half', 'half']}),
    ],
    "exit": [
        dict(mode='tap', card='picture', prompt='Point to the shape you make.', choices=['rectangle', 'circle', 'triangle'], answer='rectangle', pics=dict(_NPP, rectangle=shape("tall", 90, col="#f4b183")), correct_when='Points to the rectangle (on the left)', tool={'k': 'paperfold', 'shape': 'square', 'folds': ['half']}),
    ],
})
