"""PK4 · Compose shapes (WRM Reception Summer Block 3 Step 5).
Sources: the teaching slides (pattern blocks: can you fill the triangles in 3 different ways? To make this triangle we
used 2, 3, 4 pieces; can you make a larger triangle? does it look the same or different?; Your turn: build as many
different triangles as you can, the largest triangle, a triangle with 2, 3 or 4 pieces), the step page and its Guide D
teaching guide (put shapes together to make a bigger shape: “I used ___ shapes to make a ___.”). All pictures redrawn."""
from lessons import _gd
from defs._pk_a import frame, side, stack, container, line_of
from defs._pk_b8 import (set_warm, V, P, draw, shp, opts, grid2, numcards, pic, tri_up, tri_dn, trap, trap_dn, hexa, H3, W4, attach, guide,
                         WARM_GUIDE, arrow, C_TRI, C_TRAP, C_RHO, C_HEX, C_SQ, ORG, PUR)

S = lambda **k: [{"k": "shapes2d", **k}]
OUT = lambda pts: P(pts, kind="line")
BIG = [(0, 2 * H3), (2, 2 * H3), (1, 0)]                                  # the big triangle (side 2)
RHO_IN = [(1, 2 * H3), (2, 2 * H3), (1.5, H3), (0.5, H3)]                 # a rhombus inside it


def t2(kind="fill"):
    return [P(trap(0, 2 * H3), C_TRAP, kind=kind), P(tri_up(0.5, H3), C_TRI, kind=kind)]


def t3():
    return [P(tri_up(0, 2 * H3), C_TRI), P(RHO_IN, C_RHO), P(tri_up(0.5, H3), C_TRI)]


def t4():
    return [P(tri_up(0, 2 * H3), C_TRI), P(tri_dn(0.5, H3), C_TRI), P(tri_up(1, 2 * H3), C_TRI), P(tri_up(0.5, H3), C_TRI)]


def t_big():
    """a bigger triangle (side 3): a hexagon and 3 triangles."""
    return [P(hexa(1.5, 2 * H3, 1), C_HEX), P(tri_up(0, 3 * H3), C_TRI), P(tri_up(2, 3 * H3), C_TRI), P(tri_up(1, H3), C_TRI)]


def h2():
    return [P(trap(0, H3), C_TRAP), P(trap_dn(0, H3), C_TRAP)]


def h3():
    c = (1, H3)
    return [P([c, (2, H3), (1.5, 0), (0.5, 0)], C_RHO), P([c, (0.5, 0), (0, H3), (0.5, 2 * H3)], C_RHO), P([c, (0.5, 2 * H3), (1.5, 2 * H3), (2, H3)], C_RHO)]


def h6():
    c, v = (1, H3), hexa(1, H3, 1)
    return [P([c, v[i], v[(i + 1) % 6]], C_TRI) for i in range(6)]


def built(items, u=110):
    """an empty outline, an arrow, then the outline filled."""
    return pic(items, u=u)


def dots_tri(u=170):
    """a big triangle outline with a dot in the middle of each side (to draw lines and make 4 triangles)."""
    import svg
    pad = 14
    X = lambda x: pad + x * u
    Y = lambda y: pad + y * u
    body = f'<polygon points="{" ".join(f"{X(x):.1f},{Y(y):.1f}" for x, y in BIG)}" fill="white" stroke="#222" stroke-width="3.5" stroke-linejoin="round"/>'
    for x, y in ((0.5, H3), (1.5, H3), (1, 2 * H3)):
        body += f'<circle cx="{X(x):.1f}" cy="{Y(y):.1f}" r="8" fill="#e8524a"/>'
    return svg._svg(round(2 * u + 2 * pad), round(2 * H3 * u + 2 * pad), body).replace('<svg ', '<svg data-write="1" ', 1)


L = dict(
    id="PK_Compose_shapes", warm_h=30, check_h=46,
    tools=["shapes2d", "counters", "numbertrack"],
    grade="PK4",
    title="Compose shapes",
    ican="I can put shapes together to make a bigger shape.",
    ccss="K.G.B.6",
    wrm="WRM Reception · Summer Block 3 · Step 5",
    prereq=[
        dict(q=f'Count the triangles.{V(side(shp("tri", 80), shp("tri", 80, ORG), shp("tri", 80, PUR), gap=30))}', a="3", slide="Count the triangles."),
        dict(q=f'Circle the shape that fits the space.{V(stack(pic([P([(0, 0), (1, 0), (0, 1)], C_SQ), P([(1, 0), (1, 1), (0, 1)], kind="gap")], u=110), opts(shp("circle", 70), draw([P([(1, 0), (1, 1), (0, 1)], C_SQ)], u=76), shp("rect", 70), gap=16), gap=20))}',
             a="the triangle (in the middle)", slide="Circle the shape that fits the space."),
    ],
    intro=dict(
        vocab=[("make", "put shapes together"), ("fit", "edges meet: no gaps"), ("piece", "one small shape")],
        svg=side(shp("trap", 150), shp("tri", 75), arrow(), pic(t2(), u=80), gap=24),
        rule="Small shapes fit together to make a bigger shape.",
        stem="I used ___ shapes to make a ___.",
    ),
    ido=[
        dict(prompt="Make the triangle. How many pieces?", svg=side(pic([OUT(BIG)], u=120), arrow(), pic(t2(), u=120), gap=40),
             a="2 pieces. “I used 2 shapes to make a triangle.”",
             notes="Show the big triangle outline and a tray of pattern blocks. SAY: 'I need a shape for the bottom.' Put the red block in. "
                   "'Now the top.' Put the green triangle in. ASK: 'Any gaps?' Count the pieces: 1, 2. All say: 'I used 2 shapes to make a triangle.'"),
        dict(prompt="Make the same triangle a new way. How many pieces?", svg=side(pic([OUT(BIG)], u=120), arrow(), pic(t3(), u=120), gap=40),
             a="3 pieces: 2 green triangles and a blue rhombus",
             notes="SAY: 'Can I make it a different way?' Fill the outline with a green triangle, a blue shape and a green triangle. "
                   "Count: 1, 2, 3. SAY: 'Same triangle. Different pieces.' All say: 'I used 3 shapes to make a triangle.'"),
    ],
    wedo=[
        dict(prompt="Make the triangle with 4 pieces.", svg=side(pic([OUT(BIG)], u=120), arrow(), pic(t4(), u=120), gap=40),
             a="4 green triangles (one points down)",
             notes="Partners fill the outline with green triangles only. ASK: 'How many did you use?' (4) 'Which one is turned?' "
                   "Compare: 2 pieces, 3 pieces, 4 pieces: the same triangle."),
        dict(prompt="Can you make a bigger triangle?", svg=pic(t_big(), u=95),
             a="for example a hexagon and 3 triangles: 4 pieces",
             notes="ASK: 'Can you make a bigger triangle?' Children try with pattern blocks. Show the hexagon and 3 triangles. "
                   "ASK: 'Does it look the same or different?' (the same shape, bigger) Count the pieces together."),
        dict(prompt="Make a hexagon with 2 shapes.", svg=side(shp("hex", 150), arrow(), pic(h2(), u=80), gap=36),
             a="2 red shapes. “I used 2 shapes to make a hexagon.”",
             notes="Show the yellow hexagon. ASK: 'Which shapes can make it?' Put 2 red blocks on top of it. ASK: 'Do they fit? Any gaps?' "
                   "All say: 'I used 2 shapes to make a hexagon.'"),
        dict(prompt="Make the hexagon a new way.", svg=side(pic(h3(), u=80), pic(h6(), u=80), gap=60),
             a="3 blue shapes, or 6 green triangles",
             notes="Partners cover a hexagon with blue blocks (3) or green triangles (6). ASK: 'How many did you use?' "
                   "Take answers: 'I used 3 shapes. I used 6 shapes.' SAY: 'The same hexagon, made a new way.'"),
    ],
    youdo=[
        dict(stars=1, prompt="Count the pieces. Circle the number.", svg=stack(pic(t3(), u=110), numcards([2, 3, 4]), gap=24),
             a="3"),
        dict(stars=1, prompt="Count the pieces. Circle the number.", svg=stack(pic(h6(), u=90), numcards([4, 5, 6]), gap=24),
             a="6"),
        dict(stars=2, prompt="Circle the 2 shapes that make the triangle.", svg=stack(pic([OUT(BIG)], u=100), grid2([shp("trap", 170), shp("circle", 70), shp("tri", 84), shp("square", 70)]), gap=20),
             a="the red shape and the green triangle"),
        dict(stars=3, prompt="Draw 3 lines. Make 4 small triangles.", svg=dots_tri(150), a="3 lines join the dots: 4 small triangles"),
    ],
    exit=[
        dict(wide=True, prompt="Circle the 2 shapes that make the big triangle.", svg=side(pic([OUT(BIG)], u=120), grid2([shp("trap", 150), shp("tri", 74), shp("rho", 110), shp("tri", 74)], per=2, write=False), gap=50, write=True), work="",
             a="the red shape and a green triangle (2 pieces). With real blocks: any build with no gaps, and the child counts the pieces."),
    ],
)
L["sheet_skip"] = ["learn", "ido", "wedo"]
L["student_intro"] = "In this lesson we will put shapes together to make a bigger shape."

L["guide_src"] = "White Rose Teaching Guide (Guide D) · Reception · Summer · Block 3 · Step 5 · Compose shapes"
L["guide_url"] = "https://drive.google.com/file/d/1N07HD0KBDU-JjPHMFoKd8KXkmYTKpcEC/view"
L["guide"] = guide(
    one_line="Small shapes fit together to make a bigger shape, and the same shape can be made in different ways: “I used ___ shapes to make a ___.”",
    dnm="no gaps and no overlaps: the pieces fill the outline, edge to edge.",
    model="Pattern blocks filling a triangle outline with 2, then 3, then 4 pieces.",
    avoid="Angles, area or written recording. The word “add” for putting shapes together: say “put together” or “make”.",
    warm="2 boxes, 3 minutes. Read each box aloud; children point first, then circle. Review: counting to 10 (last term), full (last term).",
    check=["Count the 3 triangles.", "Find the shape that fits the space (Step 3)."],
    gate="if a child cannot fit one piece into a space, go back to Step 3: slide, turn, fit one piece.",
    words=["<b>make</b> = put shapes together", "<b>fit</b> = edges meet, no gaps", "<b>piece</b> = one small shape"],
    tw=["“How many pieces did you use?”", "“Can you make it a different way?”", "“Any gaps?”"],
    resources="Pattern blocks (a tub per pair), big triangle and hexagon outlines, a hexagon block to cover.",
    ido_route=["Triangle with 2 pieces.", "The same triangle with 3 pieces.", "Count the pieces and say the stem each time."],
    ido_watch=["<b>Leaves a gap:</b> “Push the edges together. No gaps.”"],
    wedo="The triangle with 4 pieces, a bigger triangle, a hexagon from 2 shapes, then the hexagon a new way (3 or 6 pieces).",
    wedo_watch=["<b>“There is only one way”:</b> show the 2-piece and the 3-piece triangle side by side: “Same shape, more pieces.”"],
    youdo="Read each prompt aloud. Pattern blocks on the tables: children build it before they count or circle.",
    skip="Protect: fill an outline, count the pieces, say the stem. Leave the drawing (★★★) for later.",
    exit_items=["“Make this triangle with shapes.” (any build with no gaps; child says how many pieces)", "“Make the same triangle a different way.” (a build with a different number of pieces)"],
    show_call="Hold up a 2-piece triangle and a 3-piece triangle: “Same shape. How are the builds different?”",
    stems="“I used ___ shapes to make a ___.” “I made the same shape a new way.”",
    support="Start with the 2-piece triangle. Touch each piece as you count.")
L["learn_guide"] = _gd(intro="In this part we learn 3 words: make, fit, piece.",
                       point="Small shapes fit together to make a bigger shape.",
                       ell="Pre-teach with actions: make (push 2 blocks together), fit (slide a block into a space), piece (hold up 1 block).",
                       student="“I used ___ shapes to make a ___.” Rehearse: choral, partner, on your own.",
                       tier2="Build on top of a printed outline, one piece at a time.")
attach(L,
    prereq=[
        _gd(intro="We count the triangles.", steps=["Touch each triangle.", "Say one number for each.", "Say the last number: 3."], tools=[{"k": "counters", "n": 3, "color": "red"}],
            point="Count the pieces: one number for each triangle.", say="“How many triangles? How do you know?”", ell="Frame: “There are 3 triangles.”", tier2="Put a counter on each triangle.",
            watch="Counting one twice. Response: “One number for each. Touch it as you count.”"),
        _gd(intro="We find the shape that fits the space.", steps=["Look at the space.", "Find the triangle.", "Circle it."], tools=S(shapes=["circle", "right triangle", "rectangle"]),
            point="A piece fits when it has the same sides and corners as the space.", say="“Which shape fits? How do you know?”", ell="Frame: “The triangle fits.”", tier2="Try a real piece on the picture.",
            watch="Circling the rectangle. Response: “Count the sides of the space: 3. Which shape has 3 sides?”",
            stuck="Gate: cannot fit one piece? Go back to Step 3 before composing."),
    ],
    ido=[
        _gd(intro="We make the triangle with 2 pieces.", steps=["Put the red shape at the bottom.", "Put the green triangle on top.", "Check: no gaps.", "Count the pieces: 2."],
            tools=S(shapes=["trapezoid", "triangle"]),
            point="2 shapes can join to make a triangle. The new shape has 3 sides and 3 corners.", say="“Any gaps? How do you know it is a triangle?”", student="“I used 2 shapes to make a triangle.”",
            ell="Touch and count each piece.", tier2="Use a printed outline under the blocks.",
            watch="Overlapping pieces. Response: “Edges meet. No pieces on top. Then we see the real outline.”"),
        _gd(intro="We make the same triangle a new way.", steps=["Put a green triangle in a corner.", "Put the blue shape next to it.", "Put a green triangle on top.", "Count: 3."],
            tools=S(shapes=["triangle", "rhombus", "triangle"]),
            point="The same triangle can be made in different ways. The outline stays the same; only the pieces change.", say="“Can I make it a different way? Is it still a triangle? Why?”", student="“I used 3 shapes to make a triangle.”",
            ell="Frame: “I used ___ shapes.”", tier2="Give exactly the 3 pieces.",
            watch="Thinking it is a new shape. Response: “Look at the outline: the same triangle. More pieces.”"),
    ],
    wedo=[
        _gd(intro="We make the triangle with 4 triangles.", steps=["Put 3 triangles at the bottom.", "Turn the middle one: point down.", "Put 1 on top.", "Count: 4."],
            tools=S(shapes=["triangle", {"name": "triangle", "rotate": 180}]),
            point="4 small triangles make the big one. One is turned to fill the middle gap.", say="“Which one is turned? Why did we turn it?”", student="“I used 4 shapes to make a triangle.”",
            ell="Frame: “I used 4 shapes.”", tier2="Place 3; the child places the last one.",
            watch="Miscounting the pieces. Response: “Point to each piece as you count.”"),
        _gd(intro="We make a bigger triangle.", steps=["Put the hexagon in the middle.", "Put a triangle on each corner.", "Count the pieces: 4."],
            tools=S(shapes=["hexagon", "triangle"]),
            point="Bigger shapes can be made too: more pieces fill a bigger outline. It is still a triangle: 3 sides, 3 corners.", say="“Same or different? How do you know?”", student="“It is the same shape. It is bigger.”",
            ell="Show big and small with your hands.", tier2="Give the hexagon and 3 triangles only.",
            watch="Making a different shape. Response: “Look at the outline. Count its sides: 3. Fill this triangle.”"),
        _gd(intro="We make a hexagon with 2 shapes.", steps=["Look at the hexagon.", "Put 2 red shapes on it.", "Check: no gaps.", "Say the stem."],
            tools=S(shapes=["hexagon", "trapezoid"]),
            point="2 red shapes make a hexagon: their long sides join, and the outside has 6 sides.", say="“Do they fit? How do you know?”", student="“I used 2 shapes to make a hexagon.”",
            ell="Frame: “I used 2 shapes to make a ___.”", tier2="Build on top of a real hexagon block.",
            watch="Putting the red shapes side by side. Response: “Turn one round so the long sides meet. Now count the sides.”"),
        _gd(intro="We make the hexagon a new way.", steps=["Cover the hexagon with blue shapes.", "Count: 3.", "Or cover it with triangles.", "Count: 6."],
            tools=S(shapes=["hexagon", "rhombus", "triangle"]),
            point="There are many ways to make one shape. The hexagon is the same; we used different pieces.", say="“How many did you use? Is it still a hexagon? Why?”", student="“I used 6 shapes to make a hexagon.”",
            ell="Frame: “I used ___ shapes.”", tier2="Count with a finger on each piece.",
            watch="Gaps between triangles. Response: “Push the edges together, so the outline is closed.”"),
    ],
    youdo=[
        _gd(intro="In this problem we count the pieces in the triangle.", steps=["Touch each piece.", "Count: 1, 2, 3.", "Circle 3."],
            tools=S(shapes=["triangle", "rhombus", "triangle"]),
            point="Count the pieces in a build: one number for each piece.", ell="Frame: “I see 3 shapes.”", tier2="Build it with real blocks first.",
            tell="“Touch each piece once.”", watch="Circling 2. Response: “Count again. Touch each one once.”"),
        _gd(intro="In this problem we count the pieces in the hexagon.", steps=["Start at the top.", "Touch and count each triangle.", "Circle 6."],
            tools=S(shapes=["hexagon", "triangle"]),
            point="6 small triangles make the hexagon. Count each one once.", ell="Frame: “I used 6 shapes to make a hexagon.”", tier2="Color each triangle as you count.",
            tell="“Go around the hexagon.”", watch="Counting a piece twice. Response: “Mark where you start, so you know when to stop.”"),
        _gd(intro="In this problem we find the 2 shapes that make the triangle.", steps=["Look at the big triangle.", "Find a shape for the bottom.", "Find a shape for the top.", "Circle both."],
            tools=S(shapes=["trapezoid", "triangle"]),
            point="★★ Choose the pieces whose sides fit the outline together.", ell="Frame: “I need a ___ and a ___.”", tier2="Put real blocks on the outline.",
            tell="“Circle 2 shapes.”", watch="Circling the circle. Response: “Does a circle have straight sides? The triangle has straight sides.”"),
        _gd(intro="In this problem we draw lines to make 4 small triangles.", steps=["Find the 3 red dots.", "Draw a line from dot to dot.", "Count the small triangles: 4."],
            tools=S(shapes=["triangle"]),
            point="★★★ Lines inside a big triangle make small triangles: each one has 3 sides.", ell="Frame: “I made 4 triangles.”", tier2="Put 4 real triangles on the outline first.",
            tell="“Join the dots with straight lines.”", watch="Lines that miss the dots. Response: “Start on a dot. Stop on a dot, so each small shape is closed.”",
            reveals="Sees how 4 pieces make the triangle."),
    ],
    exit=[
        _gd(intro="Which 2 shapes make the big triangle? Then, with real blocks: how many pieces did you use?",
            steps=["Try the red shape and a green triangle in the outline.", "Check: no gaps.", "Circle the 2 shapes.", "With real blocks: make it a different way and count the pieces."],
            tools=S(shapes=["trapezoid", "triangle", "rhombus"]),
            point="Compose a shape and say how many pieces; the same shape can be made another way.", reveals="Fills with no gaps; says “I used ___ shapes”; makes a second build.",
            ell="Frame: “I used ___ shapes to make a triangle.”", tier2="Give the 2-piece set first.",
            watch="Gaps or overlaps. Note it; do not correct during the exit ticket."),
    ])
set_warm(L, "compose")

# QA (g1): the 13-counter box and the 3-cup box were too wide, each took a full row and page 1 ran off the page.
# Keep boxes 1 and 2; boxes 3 and 4 are half-width pictures from earlier blocks.
from defs import _pk_w4 as w
_E = L["warm4"]
w.w4(L, [_E[0], _E[1], w.more("button", 7, 9, when="last term"), w.position("ball", "under", "table", "on", when="last term")])


# ---- qw7 (26 Nov additions): intro + pre-loaded tools + Visual / concrete support card on every problem; warm4_guides
from lessons import _gd as _gd26


def _S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _add26(L, cards):
    """cards: {section: [(tools, support), ...]}; adds tools at the top (if the note has none) and the support card."""
    for sec, lst in cards.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, (tools, sup) in zip(L[sec], lst):
            g = str(p.get("guide", ""))
            head = _gd26(tools=tools) if tools and "gtools" not in g else ""
            p["guide"] = head + g + _gd26(support=sup)


PB = lambda *pieces, outline=None: {"k": "patternblocks", "set": "blocks", "pieces": list(pieces), **({"outline": outline} if outline else {})}
FILL = "Put the pieces on the outline. Push the edges together: no gaps."
_add26(L, {
    "prereq": [
        (None, _S(["Put 3 triangle blocks on the table.", "Touch each one and count: 1, 2, 3."], ["Draw a dot on each triangle.", "Count the dots: 3."],
                  "“One number for each triangle: 3.”", [PB("triangle", "triangle", "triangle"), {"k": "counters", "n": 3, "color": "red"}])),
        (None, _S(["Put a square tile cut into 2 triangles on the table. Take one out.", "Try a circle, a triangle and a rectangle in the space."], ["Count the sides of the space: 3.", "Circle the shape with 3 sides."],
                  "“The space has 3 sides. The triangle fits.”", [{"k": "shapes2d", "shapes": ["circle", "right triangle", "rectangle"], "show": ["sides"]}])),
    ],
    "ido": [
        (None, _S(["Put the red block in the big triangle outline.", "Put the green triangle on top.", "Count the pieces: 2."], ["Draw the outline.", "Draw a line where the 2 pieces meet."],
                  "“2 shapes fit together. I used 2 shapes to make a triangle.”", [PB("trapezoid", "triangle", outline="triangle")])),
        (None, _S([FILL, "Use 2 green triangles and 1 blue rhombus.", "Count: 3."], ["Draw the outline.", "Draw lines to show the 3 pieces."],
                  "“Same triangle, new way. I used 3 shapes.”", [PB("triangle", "rhombus", "triangle", outline="triangle")])),
    ],
    "wedo": [
        (None, _S(["Put 3 green triangles along the bottom of the outline.", "Turn the middle one: point down.", "Put 1 on top. Count: 4."], ["Draw the outline.", "Join the middle of each side: 4 triangles."],
                  "“4 small triangles make the big triangle.”", [PB("triangle", "triangle", "triangle", "triangle", outline="triangle")])),
        (None, _S(["Put the hexagon in the middle.", "Put a green triangle on 3 of its sides.", "Count the pieces: 4."], ["Draw the big triangle.", "Count its sides: 3. Still a triangle."],
                  "“Same shape, bigger. It still has 3 sides.”", [PB("hexagon", "triangle", "triangle", "triangle")])),
        (None, _S(["Put 2 red blocks on top of a hexagon block.", "Turn one so the long sides meet."], ["Draw the hexagon.", "Draw a line across the middle: 2 pieces."],
                  "“I used 2 shapes to make a hexagon.”", [PB("trapezoid", "trapezoid", outline="hexagon")])),
        (None, _S(["Cover a hexagon with 3 blue blocks. Count: 3.", "Cover another with green triangles. Count: 6."], ["Draw 2 hexagons.", "Draw lines: 3 pieces in one, 6 in the other."],
                  "“The same hexagon, made a new way.”", [PB("rhombus", "rhombus", "rhombus", outline="hexagon"), PB(*["triangle"] * 6, outline="hexagon")])),
    ],
    "youdo": [
        (None, _S(["Build the triangle with 2 green triangles and 1 blue block.", "Touch each piece and count: 3."], ["Put a dot on each piece in the picture.", "Count the dots: 3."],
                  "“One number for each piece: 3.”", [PB("triangle", "rhombus", "triangle", outline="triangle")])),
        (None, _S(["Cover a hexagon with green triangles.", "Mark where you start. Count around: 6."], ["Put a dot on each triangle.", "Count the dots: 6."],
                  "“6 triangles make the hexagon.”", [PB(*["triangle"] * 6, outline="hexagon")])),
        (None, _S(["Try each block on the big triangle outline.", "The red block fits the bottom; the green triangle fits the top."], ["Count the sides: the circle has no straight sides.", "Circle the red shape and the green triangle."],
                  "“The red shape and the triangle fit together. No gaps.”", [PB("trapezoid", "triangle", "square", outline="triangle")])),
        (None, _S(["Fill the big triangle with 4 green triangles.", "See the lines between them."], ["Join the 3 red dots with straight lines.", "Count the small triangles: 4."],
                  "“3 lines make 4 small triangles.”", [PB("triangle", "triangle", "triangle", "triangle", outline="triangle")])),
    ],
    "exit": [
        (None, _S(["Give the child the red block, the blue block and green triangles.", FILL, "Count the pieces. Try another way."], ["Draw the outline.", "Draw lines to show the pieces."],
                  "“I used ___ shapes to make a triangle.”", [PB("trapezoid", "triangle", outline="triangle"), PB("triangle", "rhombus", "triangle", outline="triangle")])),
    ],
})

L["warm4_guides"] = [
    _gd26(intro="In this box we count the dots.", steps=["Touch each dot.", "Count: 1 to 6.", "Say 6."],
          point="6 is 3 and 3 on a die. One number for each dot; the last number is how many.", ell="Frame: “There are 6 dots.”", tier2="Put a counter on each dot.",
          watch="Counting a dot twice. Response: “Touch each dot once.”", tools=[{"k": "dice", "n": 1, "value": 6}],
          support=_S(["Put a counter on each dot.", "Count: 1 to 6."], ["Draw 6 dots: 3 and 3.", "Check off each dot as you count."],
                     "“3 and 3 is 6.”", [{"k": "dotcards", "n": 6}, {"k": "fingers", "n": 6}])),
    _gd26(intro="In this box we find 1 more than 4.", steps=["Count the apples: 4.", "1 more comes.", "Count: 5."],
          point="1 more is the next number: after 4 comes 5.", ell="Frame: “4 and 1 more is 5.”", tier2="Put 4 real counters on a five frame and add 1.",
          watch="Saying 4. Response: “Add the new apple. Count again.”", tools=[{"k": "tenframe", "count": 4, "frames": 1}],
          support=_S(["Put 4 counters on a five frame.", "Put 1 more. It is full: 5."], ["Point to 4 on the track.", "Step 1 box along: 5."],
                     "“4 and 1 more is 5.”", [{"k": "tenframe", "count": 4, "frames": 1}, {"k": "numbertrack", "from": 1, "to": 5, "marker": 4, "hide": [5]}])),
    _gd26(intro="In this box we find the set with more.", steps=["Count each set: 7 and 9.", "Match them one to one.", "Circle the set with 9."],
          point="More means a bigger number. Match one to one: the set with some left over has more.", ell="Frame: “9 is more than 7.”", tier2="Line up counters for each set.",
          watch="Circling the 7. Response: “Match them. Which set has some left over?”", tools=[{"k": "compare", "a": 7, "b": 9}],
          support=_S(["Make a row of 7 counters and a row of 9 under it.", "Match one to one: 2 are left over."], ["Draw lines to match the buttons.", "Circle the set with some left over."],
                     "“9 is more than 7.”", [{"k": "compare", "a": 7, "b": 9}, {"k": "tenframe", "count": 7, "frames": 2, "count2": 9}])),
    _gd26(intro="In this box we find the ball under the table.", steps=["Look at each picture.", "Find the ball below the table.", "Circle that picture."],
          point="Under means below something: the table is over the ball.", ell="Frame: “The ball is under the table.”", tier2="Put a real ball under, then on, a table.",
          watch="Circling the ball on the table. Response: “Is the ball below the table?”", tools=[{"k": "position", "obj": "ball", "hide": True}],
          support=_S(["Put a ball under a table. Say “under”.", "Put it on the table. Say “on”."], ["Point to the table in each picture.", "Is the ball below it?"],
                     "“Under means below.”", [{"k": "position", "obj": "ball", "hide": True}])),
]


# ---------- best tools (handoff/team/BESTTOOLS.md, Tim 27 Nov): each problem's 2-3 best tools, ranked, pre-loaded with its
# values (rank 1 = the lesson's own model, then the bridge, then another view), and the support card's concrete / visual tools
from lessons import set_best, set_support_tools  # noqa: E402
from defs import _bpka as b  # noqa: E402
_PT = lambda *p: b.PB(list(p), outline="triangle", big=True)
_PH = lambda *p: b.PB(list(p), outline="hexagon")
_TRI = [[[0, 0], [4, 0], [2, 4]]]
set_best(L, {
    "warm": [
        [b.DI(6), b.DC(6, "dice"), b.FD(6, "dice")],
        [b.FV(4), b.NT(1, 5, marker=4, hide=[5]), b.SM("plate", "apple", 4, 1, "join")],
        [b.ML(7, 9, "button", "button"), b.CMP(7, 9), b.TF(7, 9, frames=2)],
        [b.POS("ball"), b.PS("table", [["ball", "under", "table"]], ask="under")],
    ],
    "prereq": [
        [b.PB(["triangle", "triangle", "triangle"]), b.CM(3, "counter", "line"), b.S2("triangle", "triangle", "triangle")],
        [b.PB(["triangle"], outline="square"), b.S2("circle", "right triangle", "rectangle", show=["sides"])],
    ],
    "ido": [
        [_PT("trapezoid", "triangle"), b.S2("trapezoid", "triangle", show=["sides"]), b.TG("triangle")],
        [_PT("triangle", "rhombus", "triangle"), b.S2("triangle", "rhombus", "triangle", show=["sides"])],
    ],
    "wedo": [
        [_PT("triangle", "triangle", "triangle", "triangle"), b.S2("triangle", {"name": "triangle", "rotate": 180}), b.GB(_TRI, show=["sides"])],
        [b.PB(["hexagon", "triangle", "triangle", "triangle"]), b.S2("hexagon", "triangle", show=["sides"])],
        [_PH("trapezoid", "trapezoid"), b.S2("hexagon", "trapezoid", show=["sides"])],
        [_PH("rhombus", "rhombus", "rhombus"), _PH("triangle", "triangle", "triangle", "triangle", "triangle", "triangle"), b.S2("hexagon", "rhombus", "triangle")],
    ],
    "youdo": [
        [_PT("triangle", "rhombus", "triangle"), b.CM(3, "counter", "line"), b.S2("triangle", "rhombus", "triangle")],
        [_PH("triangle", "triangle", "triangle", "triangle", "triangle", "triangle"), b.CM(6, "counter", "ring"), b.S2("hexagon", "triangle")],
        [_PT("trapezoid", "triangle"), b.S2("trapezoid", "triangle", "square", "circle", show=["sides"])],
        [_PT("triangle", "triangle", "triangle", "triangle"), b.GB(_TRI, show=["sides"]), b.PART("triangle", 4)],
    ],
    "exit": [
        [_PT("trapezoid", "triangle"), _PT("triangle", "rhombus", "triangle"), b.S2("trapezoid", "triangle", "rhombus")],
    ],
})
set_support_tools(L, {
    "warm": [(b.CN(6, rows=3, color="red"), b.DC(6, "dice")), (b.FV(4), b.NT(1, 5, marker=4, hide=[5])), (b.ML(7, 9, "counter", "counter"), b.ML(7, 9, "button", "button")),
             (b.PS("table", [["ball", "under", "table"], ["ball", "on", "table"]], ask="under"), b.POS("ball"))],
    "prereq": [(b.PB(["triangle", "triangle", "triangle"]), b.CN(3, color="red")), (b.PB(["triangle"], outline="square"), b.S2("circle", "right triangle", "rectangle", show=["sides"]))],
    "ido": [(_PT("trapezoid", "triangle"), b.S2("trapezoid", "triangle", show=["sides"])), (_PT("triangle", "rhombus", "triangle"), b.S2("triangle", "rhombus", "triangle", show=["sides"]))],
    "wedo": [(_PT("triangle", "triangle", "triangle", "triangle"), b.GB(_TRI, show=["sides"])), (b.PB(["hexagon", "triangle", "triangle", "triangle"]), b.S2("triangle", show=["sides"])),
             (_PH("trapezoid", "trapezoid"), b.S2("hexagon", "trapezoid")), ([_PH("rhombus", "rhombus", "rhombus"), _PH("triangle", "triangle", "triangle", "triangle", "triangle", "triangle")], b.S2("hexagon", "hexagon"))],
    "youdo": [(_PT("triangle", "rhombus", "triangle"), b.CN(3, color="red")), (_PH("triangle", "triangle", "triangle", "triangle", "triangle", "triangle"), b.CN(6, color="red")),
              (_PT("trapezoid", "triangle", "square"), b.S2("trapezoid", "triangle", "circle", show=["sides"])), (_PT("triangle", "triangle", "triangle", "triangle"), b.GB(_TRI, show=["sides"]))],
    "exit": [([_PT("trapezoid", "triangle"), _PT("triangle", "rhombus", "triangle")], b.S2("triangle", show=["sides"]))],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show how many dots on your fingers.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'dice', 'n': 1, 'value': 6}),
        dict(mode='hold_up', card='fingers', prompt='Show how many apples on your fingers.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5 apples', tool={'k': 'tenframe', 'count': 4, 'five': True}),
        dict(mode='point', prompt='Point to the set with more.', choices=['left', 'right'], answer='right', at='right', correct_when='Points to the set on the right (9 buttons)', tool={'k': 'matchline', 'a': 7, 'b': 9, 'kind_a': 'button', 'kind_b': 'button'}),
        dict(mode='point', prompt='Point to the ball under the table.', answer=2, at=2, correct_when='Points to the second picture (the ball is under the table)', tool={'k': 'position', 'obj': 'ball', 'hide': True}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show how many triangles on your fingers.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3', tool={'k': 'patternblocks', 'pieces': ['triangle', 'triangle', 'triangle']}),
        dict(mode='point', prompt='Point to the shape that fits the space.', choices=['left', 'middle', 'right'], answer='middle', at='middle', correct_when='Points to the triangle (in the middle)', tool={'k': 'patternblocks', 'pieces': ['triangle'], 'outline': 'square'}),
    ],
    "ido": [
        dict(mode='hold_up', card='fingers', prompt='Show how many pieces on your fingers.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 (fingers or the 2 card): 2 pieces. “I used 2 shapes to make a triangle.”', tool={'k': 'patternblocks', 'pieces': ['trapezoid', 'triangle'], 'outline': 'triangle', 'big': True}),
        dict(mode='hold_up', card='fingers', prompt='Show how many pieces on your fingers.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3 pieces: 2 green triangles and a blue rhombus', tool={'k': 'patternblocks', 'pieces': ['triangle', 'rhombus', 'triangle'], 'outline': 'triangle', 'big': True}),
    ],
    "wedo": [
        dict(mode='build', prompt='Make the triangle with 4 pieces.', correct_when='Builds it: 4 green triangles (one points down)', tool={'k': 'patternblocks', 'pieces': ['triangle', 'triangle', 'triangle', 'triangle'], 'outline': 'triangle', 'big': True}),
        dict(mode='point', prompt='Point to show your answer.', correct_when='Points to for example a hexagon and 3 triangles: 4 pieces', tool={'k': 'patternblocks', 'pieces': ['hexagon', 'triangle', 'triangle', 'triangle']}),
        dict(mode='build', prompt='Make a hexagon with 2 shapes.', correct_when='Builds it: 2 red shapes. “I used 2 shapes to make a hexagon.”', tool={'k': 'patternblocks', 'pieces': ['trapezoid', 'trapezoid'], 'outline': 'hexagon'}),
        dict(mode='build', prompt='Make the hexagon a new way.', correct_when='Builds it: 3 blue shapes, or 6 green triangles', tool={'k': 'patternblocks', 'pieces': ['rhombus', 'rhombus', 'rhombus'], 'outline': 'hexagon'}),
    ],
    "youdo": [
        dict(mode='tap', card='number', prompt='Point to the number that shows how many pieces.', choices=[2, 3, 4], answer=3, correct_when='Points to or taps 3: 3', tool={'k': 'patternblocks', 'pieces': ['triangle', 'rhombus', 'triangle'], 'outline': 'triangle', 'big': True}),
        dict(mode='tap', card='number', prompt='Point to the number that shows how many pieces.', choices=[5, 6, 7], answer=6, correct_when='Points to or taps 6: 6', tool={'k': 'patternblocks', 'pieces': ['triangle', 'triangle', 'triangle', 'triangle', 'triangle', 'triangle'], 'outline': 'hexagon'}),
        dict(mode='point', prompt='Point to the 2 shapes that make the triangle.', correct_when='Points to the red shape and the green triangle', tool={'k': 'patternblocks', 'pieces': ['trapezoid', 'triangle'], 'outline': 'triangle', 'big': True}),
        dict(mode='build', prompt='Put 3 counters.', correct_when='Builds it: 3 lines join the dots: 4 small triangles', tool={'k': 'patternblocks', 'pieces': ['triangle', 'triangle', 'triangle', 'triangle'], 'outline': 'triangle', 'big': True}),
    ],
    "exit": [
        dict(mode='tap', card='picture', prompt='Point to the 2 shapes that make the big triangle.', choices=['red shape', 'green triangle', 'blue shape'], answers=['red shape', 'green triangle'],
             pics={'red shape': shp("trap", 150), 'green triangle': shp("tri", 74), 'blue shape': shp("rho", 110)},
             correct_when='Taps the red shape and the green triangle (2 pieces)', tool={'k': 'patternblocks', 'pieces': ['trapezoid', 'triangle'], 'outline': 'triangle', 'big': True}),
    ],
})
