"""PK4 · Decompose shapes (WRM Reception Summer Block 3 Step 6).
Sources: the teaching slides (cut a paper rectangle along its diagonal: what new shapes have you made? Can you use these
triangles to make a new shape with 3 sides? Find one more way; Your turn: 2 right triangles cut from a rectangle: how
many new shapes can you make? shapes with 3 sides or 4 sides?), the step page and its Guide D teaching guide
(“I can make a ___ using ___.”). All pictures are redrawn."""
import svg
from lessons import _gd
from defs._pk_a import frame, side, stack, INK
from defs._pk_b8 import (set_warm, V, P, draw, shp, opts, grid2, numcards, pic, cut, pieces, rect, arrow, drawbox, attach, guide,
                         C_TRI, C_SQ, ORG, BLU, PUR, RED)

S = lambda **k: [{"k": "shapes2d", **k}]
PU, PU2 = "#9b6bd6", "#c7a6ee"
T1 = [(0, 0), (1.7, 1), (0, 1)]          # the 2 triangles cut from the 1.7 x 1 rectangle
T2 = [(0, 0), (1.7, 0), (1.7, 1)]


def two(a, b, u=70, gap=14):
    return side(a, b, gap=gap)


def tall_tri(u=100):
    """the 2 triangles joined into a triangle with 3 sides (long sides down the middle)."""
    return pic([P([(0, 1.7), (1, 1.7), (1, 0)], PU), P([(1, 0), (1, 1.7), (2, 1.7)], PU2)], u=u)


def para(u=90):
    """the 2 triangles joined into a shape with 4 sides that leans."""
    return pic([P([(0, 1), (1.7, 1), (1.7, 0)], PU), P([(1.7, 1), (3.4, 0), (1.7, 0)], PU2)], u=u)


def sq_x(u=170, col="#f28c28"):
    """a paper square with 2 dashed cut lines (down and across)."""
    pad = 10
    d = f'stroke="{INK}" stroke-width="3.5" stroke-dasharray="11 8"'
    body = (f'<rect x="{pad}" y="{pad}" width="{u}" height="{u}" fill="{col}" stroke="{INK}" stroke-width="3"/>'
            f'<line x1="{pad+u/2}" y1="{pad}" x2="{pad+u/2}" y2="{pad+u}" {d}/><line x1="{pad}" y1="{pad+u/2}" x2="{pad+u}" y2="{pad+u/2}" {d}/>')
    return svg._svg(u + 2 * pad, u + 2 * pad, body)


def fold_sq(u=170, col="#4f97dd"):
    """a paper square with a dashed fold line corner to corner."""
    return cut("sq_diag", u, col, sc=False)


def opened_sq(u=150, col="#4f97dd", col2="#9cc6ef"):
    """the same paper square opened again after folding corner to corner: still 1 square, the fold line shows the
    2 triangles inside it (picture fixes, 4 Dec: a fold does not make 2 separate pieces)."""
    pad = 10
    a, b = pad, pad + u
    body = (f'<polygon points="{a},{a} {b},{a} {b},{b}" fill="{col}"/>'
            f'<polygon points="{a},{a} {a},{b} {b},{b}" fill="{col2}"/>'
            f'<line x1="{a}" y1="{a}" x2="{b}" y2="{b}" stroke="{INK}" stroke-width="3"/>'
            f'<rect x="{a}" y="{a}" width="{u}" height="{u}" fill="none" stroke="{INK}" stroke-width="3"/>')
    return svg._svg(u + 2 * pad, u + 2 * pad, body)


def sq4(u=80, col="#f28c28"):
    return pic([P(rect(x, y, 1, 1), col) for x in (0, 1.15) for y in (0, 1.15)], u=u)


TWO_TRI = two(draw([P(T1, PU)], u=75), draw([P(T2, PU)], u=75))
TWO_RECT = two(draw([P(rect(0, 0, 0.55, 1), PU)], u=80), draw([P(rect(0, 0, 0.55, 1), PU)], u=80))
TWO_RECT_H = two(draw([P(rect(0, 0, 1, 0.55), PU)], u=80), draw([P(rect(0, 0, 1, 0.55), PU)], u=80))
TWO_CIRC = two(shp("circle", 75, PU), shp("circle", 75, PU))
TWO_SQ = two(shp("square", 75, PU), shp("square", 75, PU))

L = dict(
    id="PK_Decompose_shapes", warm_h=30, check_h=46,
    tools=["shapes2d", "tenframe", "numbertrack"],
    grade="PK4",
    title="Decompose shapes",
    ican="I can cut a shape into smaller shapes.",
    ccss="K.G.B.6",
    wrm="WRM Reception · Summer Block 3 · Step 6",
    prereq=[
        dict(q=f'Circle the shape with 3 sides.{V(opts(shp("square", 80), shp("tri", 88, rot=180), shp("circle", 80)))}', a="the triangle (in the middle)", slide="Circle the shape with 3 sides."),
        dict(q=f'Count the pieces. Circle the number.{V(stack(pic([P([(0, 0), (1, 0), (0, 1)], C_SQ), P([(1, 0), (1, 1), (0, 1)], "#4f97dd")], u=110), numcards([1, 2, 3], w=64, h=76, fs=50, gap=20), gap=20))}',
             a="2", slide="Count the pieces in the square."),
    ],
    intro=dict(
        vocab=[("cut", "split it with scissors"), ("fold", "bend it over"), ("inside", "the small shapes in a big shape")],
        svg=side(cut("rect_diag", 130, PU), arrow(), pieces("2tri", 80, 20, PU), gap=24),
        rule="We can cut a shape into smaller shapes. The small shapes can make a new shape.",
        stem="I can make a ___ using ___.",
    ),
    ido=[
        dict(prompt="Cut the rectangle on the line. What new shapes do you make?", svg=side(cut("rect_diag", 160, PU), arrow(), pieces("2tri", 100, 30, PU), gap=30),
             a="2 triangles. “I cut the rectangle and made 2 triangles.”",
             notes="Hold up a paper rectangle. Run your finger along the line, corner to corner: 'I cut on the line.' Cut it. Hold up the 2 pieces. "
                   "ASK: 'What new shapes have I made?' Count the sides of each: 3. All say: 'I cut the rectangle and made 2 triangles.'"),
        dict(prompt="Use the 2 triangles. Make a new shape with 3 sides.", svg=side(pieces("2tri", 90, 30, PU), arrow(), tall_tri(110), gap=30),
             a="a big triangle. “I can make a triangle using 2 triangles.”",
             notes="Turn one triangle over. Push the long straight sides together. ASK: 'How many sides now?' Count: 1, 2, 3. "
                   "SAY: 'The pieces are not gone. I made a new shape.' All say: 'I can make a triangle using 2 triangles.'"),
    ],
    wedo=[
        dict(prompt="Find one more way. Make a shape with 4 sides.", svg=side(pieces("2tri", 80, 26, PU), arrow(), para(90), gap=30),
             a="a shape with 4 sides that leans (or the rectangle again)",
             notes="Partners have the 2 cut triangles. ASK: 'Can you find one more way?' Children try. Count the sides of each new shape. "
                   "Show the leaning shape: 'It has 4 sides.' Someone may put the rectangle back together: 'Yes! The pieces go back.'"),
        dict(prompt="Fold the square corner to corner. Open it. What shapes do you see?", svg=side(fold_sq(150), arrow(), opened_sq(150), gap=30),
             a="2 triangles",
             notes="Children fold a paper square so the corners meet. Open it. ASK: 'What shapes can you see?' Children trace the fold line. "
                   "All say: 'I can see 2 triangles inside the square.'"),
        dict(prompt="Cut the square on the line. What shapes do you make?", svg=side(cut("sq_v", 150, "#3fae5a"), arrow(), pieces("2rect", 100, 30, "#3fae5a"), gap=30),
             a="2 rectangles",
             notes="Cut a paper square straight down the middle. ASK: 'What shapes are these?' Count the sides: 4. ASK: 'Are they squares?' "
                   "(no: 2 long sides and 2 short sides) All say: 'I cut the square and made 2 rectangles.'"),
        dict(prompt="Cut the square 2 times. How many small squares?", svg=side(sq_x(150), arrow(), sq4(70), gap=30),
             a="4 small squares",
             notes="Cut a paper square down the middle, then across. Spread out the pieces. ASK: 'How many? What shape?' Count: 4 squares. "
                   "Put them back: 'They make the big square again.'"),
    ],
    youdo=[
        dict(stars=1, prompt="Cut on the line. Circle the shapes you make.", svg=stack(cut("tri", 190, "#f2c300"), grid2([TWO_TRI, TWO_SQ, TWO_CIRC], gap=16), gap=20),
             a="the 2 triangles (on the left)"),
        dict(stars=1, prompt="Cut on the line. Circle the shapes you make.", svg=stack(cut("sq_h", 170, "#3fae5a"), grid2([TWO_TRI, TWO_RECT_H, TWO_CIRC], gap=16), gap=20),
             a="the 2 rectangles (in the middle)"),
        dict(stars=2, prompt="Circle the shape the 2 triangles make.", svg=stack(pieces("2tri", 80, 26, PU), grid2([tall_tri(70), shp("circle", 100), shp("hex", 110)]), gap=24),
             a="the big triangle"),
        dict(stars=3, prompt="Draw 1 line. Make 2 triangles.", svg=draw([P(rect(0, 0, 1, 1), kind="line")], u=200, write=True), a="a line from corner to corner"),
    ],
    exit=[
        dict(wide=True, prompt="Cut the rectangle on the line. Circle the shapes you make.", svg=side(cut("rect_diag2", 150, ORG), opts(TWO_RECT, TWO_TRI, TWO_CIRC, gap=14, write=False), gap=40, write=True), work="",
             a="the 2 triangles (in the middle); then the child puts them together to make a new shape"),
    ],
)
L["sheet_skip"] = ["learn", "ido", "wedo"]
L["student_intro"] = "In this lesson we will cut shapes into smaller shapes. We will make new shapes with the pieces."

L["guide_src"] = "White Rose Teaching Guide (Guide D) · Reception · Summer · Block 3 · Step 6 · Decompose shapes"
L["guide_url"] = "https://drive.google.com/file/d/1L5TJlg3KnuA8Txfnd1aivSnwTT3HYkO5/view"
L["guide"] = guide(
    one_line="A bigger shape can be cut or folded into the smaller shapes inside it, and the pieces can make a new shape: “I can make a ___ using ___.”",
    dnm="the pieces are not gone. Put them back together, then make a new shape.",
    model="Cut a paper rectangle corner to corner: 2 triangles. Keep both on the table to rejoin.",
    avoid="“Half” and other fraction words. Angles. Written recording.",
    warm="",
    check=["Point to the shape with 3 sides.", "Count the 2 pieces in the square (Step 5)."],
    gate="if a child cannot count the pieces in a build, go back to Step 5: build, then count each piece.",
    words=["<b>cut</b> = split it with scissors", "<b>fold</b> = bend it over", "<b>inside</b> = the small shapes in a big shape"],
    tw=["“Cut it. What new shapes have you made?”", "“What happens when you fold your shape?”", "“Can you make a new shape with the pieces?”"],
    resources="Paper rectangles and squares (one per child) with lines drawn on, child scissors, 2 cut triangles per pair, glue sticks.",
    ido_route=["Cut the rectangle corner to corner: 2 triangles.", "Join the triangles: a new shape with 3 sides.", "Say the stem."],
    ido_watch=["<b>Thinks the rectangle is gone:</b> put the pieces back: “Look, the rectangle again.”"],
    wedo="One more way with the triangles, fold a square, cut a square into 2 rectangles, cut a square 2 times.",
    wedo_watch=["<b>Calls the 2 rectangles squares:</b> “Find the long sides. Are all the sides the same?”"],
    youdo="Read each prompt aloud. Paper shapes and scissors at the table: children cut first, then circle.",
    skip="Protect: cut on the line, name the new shapes. Leave the drawing (★★★) for later.",
    exit_items=["“Cut this rectangle to make 2 new shapes. What are they?” (2 triangles)", "“Put the 2 triangles together to make a new shape.” (a triangle, or the rectangle again)"],
    show_call="Hold up a rectangle and its 2 triangles side by side: “Which came from which? Show me how they go back together.”",
    stems="“I can make a ___ using ___.” “I cut the ___ and made 2 ___.”",
    support="Draw the cut line thick. Let the child fold before cutting. Keep the pieces on the table.")
attach(L,
    prereq=[
        _gd(intro="We find the shape with 3 sides.", steps=["Count the sides of each shape.", "Find 3 sides.", "Circle it."], tools=S(shapes=["square", {"name": "triangle", "rotate": 180}, "circle"]),
            point="A triangle has 3 sides, even when it is turned.", say="“Which shape has 3 sides? How do you know?”", ell="Frame: “It has 3 sides. It is a triangle.”", tier2="Run a finger along each side.",
            watch="Circling the square. Response: “Count its sides with me: 1, 2, 3, 4. A triangle has 3.”"),
        _gd(intro="We count the pieces in the square.", steps=["Touch each piece.", "Count: 1, 2.", "Circle 2."], tools=S(shapes=["right triangle", "right triangle"]),
            point="Count the pieces: each color is one piece.", say="“How many pieces? How do you know?”", ell="Frame: “There are 2 pieces.”", tier2="Put a counter on each piece.",
            watch="Circling 1 (one square). Response: “Look at the colors. Touch each piece.”",
            stuck="Gate: cannot count pieces? Build and count with pattern blocks first (Step 5)."),
    ],
    ido=[
        _gd(intro="We cut the rectangle on the line.", steps=["Find the line: corner to corner.", "Cut on the line.", "Count the sides of each piece: 3.", "Say: “I made 2 triangles.”"],
            tools=S(shapes=["rectangle", "right triangle"]),
            point="A rectangle cut corner to corner makes 2 triangles: each piece has 3 sides.", say="“What new shapes have I made? How do you know?”", student="“I cut the rectangle and made 2 triangles.”",
            ell="Snip with 2 fingers as you say “cut”.", tier2="Pre-cut pieces that fit back like a puzzle.",
            watch="Calling the pieces “bits”. Response: “Count the sides of one bit. 3 sides: what shape is it?”"),
        _gd(intro="We make a new shape with the 2 triangles.", steps=["Turn one triangle over.", "Push the long sides together.", "Count the sides: 3.", "Say the stem."],
            tools=S(shapes=["right triangle", "triangle"]),
            point="Pieces can join to make a new shape: 2 triangles make a big triangle with 3 sides.", say="“How many sides now? So what shape is it?”", student="“I can make a triangle using 2 triangles.”",
            ell="Frame: “I can make a ___ using ___.”", tier2="Hold the pieces; the child slides them together.",
            watch="Overlapping the pieces. Response: “Edges touch. No pieces on top. Then count the outside sides.”"),
    ],
    wedo=[
        _gd(intro="We find one more way to join the triangles.", steps=["Move one triangle.", "Join 2 sides.", "Count the sides.", "Say the new shape."],
            tools=S(shapes=["right triangle", "parallelogram"]),
            point="The same pieces make different shapes when we join them a new way.", say="“Can you find one more way? How many sides does it have?”", student="“I made a shape with 4 sides.”",
            ell="Frame: “I made a shape with ___ sides.”", tier2="Show the target shape to match.",
            watch="Gaps between pieces. Response: “Push the sides together so the outline is closed.”"),
        _gd(intro="We fold a square corner to corner.", steps=["Fold so the corners meet.", "Open it.", "Trace the fold line.", "Say: “I see 2 triangles.”"],
            tools=S(shapes=["square", "right triangle"]),
            point="A fold shows the shapes inside: corner to corner makes 2 triangles.", say="“What happens when you fold your shape? What shapes do you see? How do you know?”", student="“I can see 2 triangles inside the square.”",
            ell="Gesture: fold your hands together.", tier2="Pre-crease the paper.",
            watch="Folding edge to edge. Response: “Corner to corner. Find the 2 corners.”"),
        _gd(intro="We cut a square straight down.", steps=["Cut on the line.", "Count the sides: 4.", "Find the long sides.", "Say: “2 rectangles.”"],
            tools=S(shapes=["square", "rectangle"]),
            point="A square cut down the middle makes 2 rectangles: each piece has 2 long and 2 short sides.", say="“Are they squares? How do you know?”", student="“I cut the square and made 2 rectangles.”",
            ell="Show long and short with your hands.", tier2="Lay a pencil along the long side.",
            watch="Saying squares. Response: “Are all the sides the same? No: long and short. Rectangles.”"),
        _gd(intro="We cut the square 2 times.", steps=["Cut down the middle.", "Cut across the middle.", "Count the small squares: 4.", "Put them back."],
            tools=S(shapes=["square"]),
            point="2 cuts make 4 small squares inside the big square: each has 4 sides the same.", say="“How many? What shape? How do you know?”", student="“4 small squares.”",
            ell="Frame: “I see ___ small ___.”", tier2="Fold first, then cut on the folds.",
            watch="Counting the lines. Response: “Touch each piece. Count the pieces, not the lines.”"),
    ],
    youdo=[
        _gd(intro="In this problem we cut the triangle on the line.", steps=["Look at the line.", "Think: cut it.", "Circle the 2 shapes you make."],
            tools=S(shapes=["triangle", "right triangle"]),
            point="A triangle cut on the line makes 2 triangles: each piece has 3 sides.", ell="Frame: “I made 2 triangles.”", tier2="Cut a real paper triangle.",
            tell="“Count the sides of the pieces.”", watch="Circling the squares. Response: “Count the sides of one piece: 3.”"),
        _gd(intro="In this problem we cut the square across the middle.", steps=["Look at the line: across the middle.", "Think: cut it.", "Circle the 2 rectangles."],
            tools=S(shapes=["square", "rectangle"]),
            point="A square cut across the middle makes 2 rectangles: each piece has 2 long and 2 short sides.", ell="Frame: “I made 2 rectangles.”", tier2="Cut a real paper square.",
            tell="“The pieces are long.”", watch="Circling the triangles. Response: “Is the line corner to corner? No. So the pieces are long: rectangles.”"),
        _gd(intro="In this problem we join the 2 triangles.", steps=["Look at the 2 triangles.", "Push the long sides together in your head.", "Circle the shape they make."],
            tools=S(shapes=["right triangle", "triangle"]),
            point="★★ 2 triangles join to make a new shape with 3 sides: a big triangle.", ell="Frame: “I can make a triangle using 2 triangles.”", tier2="Join 2 paper triangles.",
            tell="“The new shape has 3 sides.”", watch="Circling the hexagon. Response: “Count its sides: 6. Our new shape has 3.”"),
        _gd(intro="In this problem we draw a line to make 2 triangles.", steps=["Find 2 corners across from each other.", "Draw a line from corner to corner.", "Count the triangles: 2."],
            tools=S(shapes=["square", "right triangle"]),
            point="★★★ A line from corner to corner splits a square into 2 triangles.", ell="Frame: “I made 2 triangles.”", tier2="Fold a paper square corner to corner first.",
            tell="“Start in a corner.”", watch="A line down the middle. Response: “That makes rectangles. Go corner to corner for triangles.”",
            reveals="Can plan a cut to make given shapes."),
    ],
    exit=[
        _gd(intro="Cut the rectangle. What shapes do you make?",
            steps=["Cut a paper rectangle on the line.", "Circle the shapes you make.", "Join the 2 pieces.", "Say the new shape."],
            tools=S(shapes=["rectangle", "right triangle"]),
            point="Cut a shape into named shapes and say how you know; the pieces rejoin to make it again.", reveals="Names 2 triangles; rejoins them into a triangle or the rectangle.",
            ell="Frame: “I cut the rectangle and made 2 ___.”", tier2="Allow real paper and scissors.",
            watch="Calls the pieces “halves”. Note it; do not correct during the exit ticket."),
    ])
L["learn_guide"] = _gd(intro="In this lesson we will cut shapes into smaller shapes. We will make new shapes with the pieces.",
                       point="A big shape has smaller shapes inside it. We cut or fold to find them, and the pieces can join to make a new shape.",
                       ell="Pre-teach 3 words: cut (snip with 2 fingers), fold (bend your hands together), inside (point into a shape).",
                       student="“I can make a ___ using ___.” Rehearse: choral, partner, on your own.",
                       tier2="Real paper shapes and scissors; keep all the pieces on the table.")
set_warm(L, "decompose")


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

_add26(L, {
    "prereq": [
        (None, None, _S(["Hold a square, a triangle and a circle block.", "Run a finger along each side and count.", "The one with 3 sides is the triangle."],
                        ["Point to each shape.", "Count its sides. Circle the one with 3."], "“3 sides, 3 corners: a triangle.”", S(shapes=["square", {"name": "triangle", "rotate": 180}, "circle"], show=["sides"]))),
        (None, None, _S(["Cut a paper square corner to corner.", "Pull the 2 pieces apart. Count them: 1, 2."], ["Point to each piece and count.", "Circle 2."],
                        "“The square is cut into 2 pieces.”", S(shapes=["right triangle", "right triangle"]))),
    ],
    "ido": [
        (None, None, _S(["Cut a paper rectangle corner to corner.", "Hold up the 2 pieces. Count their sides: 3.", "Say: “2 triangles.”"],
                        ["Point to the line on the rectangle.", "Point to each piece: 3 sides, a triangle."], "“A cut from corner to corner makes 2 triangles.”", S(shapes=["rectangle", "right triangle", "right triangle"], show=["sides"]))),
        (None, None, _S(["Use the 2 paper triangles.", "Put 2 short sides together so the pieces make one big shape.", "Count its sides: 3."],
                        ["Draw the big shape.", "Count its sides: 1, 2, 3. A triangle."], "“2 triangles can make a bigger triangle.”", S(shapes=["right triangle", "right triangle", "triangle"], show=["sides"]))),
    ],
    "wedo": [
        (None, None, _S(["Use the 2 paper triangles again.", "Join 2 long sides another way.", "Count the sides of the new shape: 4."],
                        ["Draw the new shape.", "Count its sides: 4."], "“The same 2 pieces can make a new shape with 4 sides.”", S(shapes=["right triangle", "right triangle", "parallelogram"], show=["sides"]))),
        (None, None, _S(["Fold a paper square corner to corner.", "Open it. Run a finger along the fold.", "Count the shapes on each side: 2 triangles."],
                        ["Draw a line corner to corner on a square.", "Color each triangle a different color."], "“Corner to corner splits the square into 2 triangles.”", S(shapes=["square", "right triangle", "right triangle"]))),
        (None, None, _S(["Cut a paper square down the middle, side to side.", "Hold up the 2 pieces: long, with 4 sides."],
                        ["Point to the line on the square.", "Color each piece. Count its sides: 4."], "“A cut down the middle makes 2 rectangles.”", S(shapes=["square", "rectangle", "rectangle"], show=["sides"]))),
        (None, [{"k": "grid", "cols": 2, "rows": 2}], _S(["Fold a paper square in half, then in half again.", "Open it. Cut on the folds.", "Count the small squares: 4."],
                        ["Draw 2 lines across a square: one down, one across.", "Count the small squares: 1, 2, 3, 4."], "“2 cuts make 4 small squares.”", [{"k": "grid", "cols": 2, "rows": 2}])),
    ],
    "youdo": [
        (None, None, _S(["Cut a paper copy on the line, corner to corner.", "Count the sides of each piece: 3."], ["Trace the line with a finger.", "Circle the 2 triangles."],
                        "“Corner to corner makes triangles.”", S(shapes=["rectangle", "right triangle", "right triangle"], show=["sides"]))),
        (None, None, _S(["Cut a paper square on the line down the middle.", "Count the sides of each piece: 4, long."], ["Trace the line with a finger.", "Circle the 2 rectangles."],
                        "“A cut down the middle makes 2 rectangles.”", S(shapes=["square", "rectangle", "rectangle"], show=["sides"]))),
        (None, None, _S(["Join 2 paper triangles to make a big shape.", "Count its sides: 3."], ["Point to each choice.", "Count the sides. Circle the one with 3."],
                        "“2 triangles join to make a bigger triangle.”", S(shapes=["right triangle", "right triangle", "triangle"], show=["sides"]))),
        (None, None, _S(["Fold a paper square corner to corner.", "Open it: the fold is the line.", "Count the triangles: 2."], ["Put your pencil on a corner.", "Draw to the corner across."],
                        "“A line from corner to corner makes 2 triangles.”", S(shapes=["square", "right triangle", "right triangle"]))),
    ],
    "exit": [
        (None, None, _S(["Cut a paper rectangle on the line.", "Count the sides of each piece: 3.", "Join them again to make a new shape."], ["Trace the line.", "Circle the 2 triangles."],
                        "“I cut the rectangle and made 2 triangles.”", S(shapes=["rectangle", "right triangle", "right triangle"], show=["sides"]))),
    ],
})

L["warm4_guides"] = [
    _gd26(intro="In this box we count the dots.", steps=["Touch each dot.", "Say one number for each dot.", "The last number is how many: 3."],
          point="The last number we say tells how many: 3.", ell="Frame: “There are 3 dots.”", tier2="Put a counter on each dot.",
          watch="Counting a dot twice. Response: “Touch each dot once.”", tools=[{"k": "dice", "n": 1, "value": 3}],
          support=_S(["Put a counter on each dot.", "Count: 1, 2, 3."], ["Draw 3 dots.", "Tick each dot as you count."], "“The last number tells how many: 3.”",
                     [{"k": "dotcards", "n": 3}, {"k": "fingers", "n": 3}])),
    _gd26(intro="In this box we find the missing number.", steps=["Count along: 15, 16 ...", "Say the next number: 17.", "Check: 17, 18, 19."],
          point="Counting goes up 1 each time. After 16 comes 17.", ell="Frame: “The missing number is 17.”", tier2="Walk along a floor number track and count aloud.",
          watch="Saying 18. Response: “Count again: 15, 16, ... what comes after 16?”", tools=[{"k": "numbertrack", "from": 15, "to": 19, "hide": [17]}],
          support=_S(["Walk along a floor track: 15, 16 ...", "Stop on the gap. Say the number: 17."], ["Point to each number on the track and say it.", "Say the gap: 17."],
                     "“After 16 comes 17: 1 more.”", [{"k": "numbertrack", "from": 15, "to": 19, "hide": [17]}, {"k": "tenframe", "count": 10, "count2": 7}])),
    _gd26(intro="In this box we count the empty boxes.", steps=["Find the boxes with no counter.", "Touch each empty box and count.", "There are 3 empty boxes."],
          point="7 boxes are full, so 3 are empty: 7 and 3 make 10.", ell="Frame: “There are 3 empty boxes.”", tier2="Put a finger in each empty box.",
          watch="Counting the counters: 7. Response: “Count only the boxes with nothing in them.”", tools=[{"k": "tenframe", "count": 7, "frames": 1}],
          support=_S(["Put 7 counters on a ten frame.", "Put a different counter in each empty box: 1, 2, 3."], ["Point to each empty box.", "Count them: 3."],
                     "“7 full and 3 empty make 10.”", [{"k": "tenframe", "count": 7, "frames": 1}, {"k": "partwhole", "whole": 10, "parts": [7, "?"], "answer": 3}])),
    _gd26(intro="In this box we find the night picture.", steps=["Look at both pictures.", "Find the moon and stars.", "Circle the dark picture."],
          point="At night it is dark and we see the moon and stars.", ell="Frame: “It is night. I see the moon.”", tier2="Talk about day and night: sun, moon.",
          watch="Circling the sunny picture. Response: “Do we see the sun at night?”", tools=[{"k": "clock", "time": "8:00"}],
          support=_S(["Hold up a sun card and a moon card.", "Act: wake up (sun), sleep (moon)."], ["Point to the sun: day.", "Point to the moon: night. Circle it."],
                     "“Night is dark. We see the moon.”", [{"k": "clock", "time": "8:00"}])),
]


# ---------- best tools (handoff/team/BESTTOOLS.md, Tim 27 Nov): each problem's 2-3 best tools, ranked, pre-loaded with its
# values (rank 1 = the lesson's own model, then the bridge, then another view), and the support card's concrete / visual tools
from lessons import set_best, set_support_tools  # noqa: E402
from defs import _bpka as b  # noqa: E402
_SS = lambda *s: b.S2(*s, show=["sides"])
_CUT = lambda shape, folds: b.PF(shape, folds=folds, cut=True)
set_best(L, {
    "warm": [
        [b.DI(3), b.DC(3, "dice"), b.FD(3, "dice")],
        [b.NT(15, 19, hide=[17]), b.NC(15, 19, hide=[17]), b.TF(10, 7, frames=2)],
        [b.TF(7), b.PW(10, [7, "?"], answer=3), b.FG(7)],
        [b.SEQ("day and night", 2, ask="night"), {"k": "clock", "time": "8:00"}],
    ],
    "prereq": [
        [_SS("square", {"name": "triangle", "rotate": 180}, "circle"), b.PB(["triangle", "square"]), b.GB([[[0, 3], [4, 3], [2, 0]]], show=["sides"])],
        [_CUT("square", ["diagonal"]), b.S2("right triangle", "right triangle"), b.TG("square")],
    ],
    "ido": [
        [_CUT("rectangle", ["diagonal"]), _SS("rectangle", "right triangle", "right triangle"), b.PART("rectangle", 2)],
        [_SS("right triangle", "right triangle", "triangle"), _CUT("rectangle", ["diagonal"]), b.TG("triangle")],
    ],
    "wedo": [
        [_SS("right triangle", "right triangle", "parallelogram"), b.TG(), b.GB([[[0, 0], [3, 0], [4, 2], [1, 2]]], show=["sides"])],
        [b.PF("square", folds=["diagonal"]), _SS("square", "right triangle", "right triangle"), b.PART("square", 2)],
        [_CUT("square", ["half"]), _SS("square", "rectangle", "rectangle"), b.PART("square", 2)],
        [_CUT("square", ["half", "half"]), b.PART("square", 4), {"k": "grid", "cols": 2, "rows": 2}],
    ],
    "youdo": [
        [_CUT("rectangle", ["diagonal"]), _SS("rectangle", "right triangle", "right triangle")],
        [_CUT("square", ["half"]), _SS("square", "rectangle", "rectangle")],
        [_SS("right triangle", "right triangle", "triangle"), b.TG("triangle")],
        [b.PF("square", folds=["diagonal"]), _SS("square", "right triangle", "right triangle"), b.GB([[[0, 0], [4, 0], [4, 4], [0, 4]]], show=["sides"])],
    ],
    "exit": [
        [_CUT("rectangle", ["diagonal"]), _SS("rectangle", "right triangle", "right triangle"), b.TG("triangle")],
    ],
})
set_support_tools(L, {
    "warm": [(b.CN(3, color="red"), b.DC(3)), (b.NC(15, 19, hide=[17]), b.NT(15, 19, hide=[17])), (b.TF(7), b.PW(10, [7, "?"], answer=3)),
             (b.SEQ("day and night", 2, ask="night"), {"k": "clock", "time": "8:00"})],
    "prereq": [(b.PB(["triangle", "square"]), _SS("square", {"name": "triangle", "rotate": 180}, "circle")), (_CUT("square", ["diagonal"]), b.S2("right triangle", "right triangle"))],
    "ido": [(_CUT("rectangle", ["diagonal"]), _SS("rectangle", "right triangle", "right triangle")), (_CUT("rectangle", ["diagonal"]), _SS("right triangle", "right triangle", "triangle"))],
    "wedo": [(_CUT("rectangle", ["diagonal"]), _SS("right triangle", "right triangle", "parallelogram")), (b.PF("square", folds=["diagonal"]), _SS("square", "right triangle", "right triangle")),
             (_CUT("square", ["half"]), _SS("square", "rectangle", "rectangle")), (_CUT("square", ["half", "half"]), {"k": "grid", "cols": 2, "rows": 2})],
    "youdo": [(_CUT("rectangle", ["diagonal"]), _SS("rectangle", "right triangle", "right triangle")), (_CUT("square", ["half"]), _SS("square", "rectangle", "rectangle")),
              (_CUT("rectangle", ["diagonal"]), _SS("right triangle", "right triangle", "triangle")), (b.PF("square", folds=["diagonal"]), _SS("square", "right triangle", "right triangle"))],
    "exit": [(_CUT("rectangle", ["diagonal"]), _SS("rectangle", "right triangle", "right triangle"))],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show how many dots on your fingers.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3', tool={'k': 'dice', 'n': 1, 'value': 3}),
        dict(mode='tap', card='number', prompt='Point to the number that comes next.', choices=[16, 17, 18], answer=17, correct_when='Points to or taps 17: 17', tool={'k': 'numbertrack', 'from': 15, 'to': 19, 'hide': [17]}),
        dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3', tool={'k': 'tenframe', 'count': 7}),
        dict(mode='point', prompt='Point to the night picture.', correct_when='Points to the dark picture (moon and stars)', tool={'k': 'clock', 'time': '8:00'}),
    ],
    "prereq": [
        dict(mode='point', prompt='Point to the shape with 3 sides.', choices=['left', 'middle', 'right'], answer='middle', at='middle', correct_when='Points to the triangle (in the middle)', tool={'k': 'shapes2d', 'shapes': ['square', {'name': 'triangle', 'rotate': 180}, 'circle'], 'show': ['sides']}),
        dict(mode='hold_up', card='fingers', prompt='Show how many pieces on your fingers.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 (fingers or the 2 card): 2', tool={'k': 'paperfold', 'shape': 'square', 'folds': ['diagonal'], 'cut': True}),
    ],
    "ido": [
        dict(mode='say', prompt='What new shapes do you make?', frame='I cut the rectangle and made ___ triangles.', correct_when='Says it (or points while the adult says it): 2 triangles. “I cut the rectangle and made 2 triangles.”', tool={'k': 'paperfold', 'shape': 'rectangle', 'folds': ['diagonal'], 'cut': True}),
        dict(mode='build', prompt='Use the 2 triangles, then make a new shape with 3 sides.', correct_when='Builds it: a big triangle. “I can make a triangle using 2 triangles.”', tool={'k': 'shapes2d', 'shapes': ['right triangle', 'right triangle', 'triangle'], 'show': ['sides']}),
    ],
    "wedo": [
        dict(mode='build', prompt='Make a shape with 4 sides.', correct_when='Builds it: a shape with 4 sides that leans (or the rectangle again)', tool={'k': 'shapes2d', 'shapes': ['right triangle', 'right triangle', 'parallelogram'], 'show': ['sides']}),
        dict(mode='say', prompt='What shapes do you see?', frame='I can see ___.', correct_when='Says it (or points while the adult says it): 2 triangles', tool={'k': 'paperfold', 'shape': 'square', 'folds': ['diagonal']}),
        dict(mode='say', prompt='What shapes do you make?', frame='It is ___.', correct_when='Says it (or points while the adult says it): 2 rectangles', tool={'k': 'paperfold', 'shape': 'square', 'folds': ['half'], 'cut': True}),
        dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4 small squares', tool={'k': 'paperfold', 'shape': 'square', 'folds': ['half', 'half'], 'cut': True}),
    ],
    "youdo": [
        dict(mode='point', prompt='Point to the shapes you make.', choices=['left', 'right'], answer='left', at='left', correct_when='Points to the 2 triangles (on the left)', tool={'k': 'paperfold', 'shape': 'rectangle', 'folds': ['diagonal'], 'cut': True}),
        dict(mode='point', prompt='Point to the shapes you make.', choices=['left', 'middle', 'right'], answer='middle', at='middle', correct_when='Points to the 2 rectangles (in the middle)', tool={'k': 'paperfold', 'shape': 'square', 'folds': ['half'], 'cut': True}),
        dict(mode='point', prompt='Point to the shape the 2 triangles make.', correct_when='Points to the big triangle', tool={'k': 'shapes2d', 'shapes': ['right triangle', 'right triangle', 'triangle'], 'show': ['sides']}),
        dict(mode='build', prompt='Put 1 counter.', correct_when='Builds it: a line from corner to corner', tool={'k': 'paperfold', 'shape': 'square', 'folds': ['diagonal']}),
    ],
    "exit": [
        dict(mode='point', prompt='Point to the shapes you make.', choices=['left', 'middle', 'right'], answer='middle', at='middle', correct_when='Points to the 2 triangles (in the middle); then the child puts them together to make a new shape', tool={'k': 'paperfold', 'shape': 'rectangle', 'folds': ['diagonal'], 'cut': True}),
    ],
})
