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
        dict(wide=True, prompt="Show the triangle with shapes. Count the pieces.", svg=side(pic([OUT(BIG)], u=120), grid2([shp("trap", 150), shp("tri", 74), shp("rho", 110), shp("tri", 74)], per=2, write=False), gap=50, write=True), work="",
             a="any build with no gaps: 2 pieces (red and green), 3 pieces or 4 triangles; the child counts the pieces"),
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
            tell="“Go round the hexagon.”", watch="Counting a piece twice. Response: “Mark where you start, so you know when to stop.”"),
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
        _gd(intro="Make the triangle with shapes. How many pieces did you use?",
            steps=["Fill the outline with real blocks.", "Check: no gaps.", "Count the pieces.", "Make it a different way."],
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
