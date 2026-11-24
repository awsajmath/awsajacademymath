"""PK4 · Select shapes for a purpose (WRM Reception Summer Block 3 Step 1).
Sources: the teaching slides (Which shape doesn't belong? a small square, a big orange square and a turned square;
a small blue circle, a big green circle and a green triangle: many right answers, each with a reason; Your turn: a
red square, a blue square, a blue turned square and a blue rectangle), the step page (choose shapes to finish a
picture, sandwich shapes, a car outside) and its Guide D teaching guide. All pictures are redrawn."""
from lessons import _gd
from defs._pk_a import frame, side, stack
from defs._pk_b8 import (V, P, C, draw, shp, opts, grid2, thumbs, pic, house, car, boat, rect, tri_up, H3, W4, attach, guide,
                         WARM_GUIDE, crossed, arrow, ribbon, numcards, C_SQ, C_TRI, C_RHO, C_CIR, RED, BLU, GRN, ORG, YEL)

SQ_B, SQ_O = "#8fb8e8", "#f4b183"
S = lambda **k: [{"k": "shapes2d", **k}]


def wodb(*svgs, gap=30):
    """Which one does not belong? shapes side by side on one line (no cards: the shapes are the choices)."""
    return side(*svgs, gap=gap)


def gap_car():
    """a car with dashed spaces where the wheels go."""
    return pic(car(wheels=False) + [C(0.7, 1.85, 0.36, kind="gap"), C(2.3, 1.85, 0.36, kind="gap")], u=70)


def gap_house():
    return pic(house(roof_kind="gap"), u=62)


def gap_bike(u=70):
    """a scooter: a board, a pole and a handle, with a dashed space for each wheel."""
    return pic([P(rect(0.3, 1.5, 2.6, 0.22), BLU), P(rect(2.55, 0.1, 0.18, 1.45), "#777"), P(rect(2.25, 0.0, 0.8, 0.16), "#777"),
                C(0.5, 2.05, 0.38, kind="gap"), C(2.65, 2.05, 0.38, kind="gap")], u=u)


def gap_tent():
    """a tent: a dashed space where the triangle goes, a flag on top."""
    return pic([P(tri_up(0, H3 * 1.0), kind="gap"), P(rect(0.48, -0.5, 0.05, 0.5), "#777"), P([(0.53, -0.5), (0.85, -0.38), (0.53, -0.26)], RED)], u=150)


L = dict(
    id="PK_Select_shapes_for_a_purpose", warm_h=30, check_h=46,
    tools=["shapes2d", "counters", "numbertrack"],
    grade="PK4",
    title="Select shapes for a purpose",
    ican="I can choose a shape and say why.",
    ccss="K.G.B.4",
    wrm="WRM Reception · Summer Block 3 · Step 1",
    warm_domains=["Addition", "Length"],
    prereq=[
        dict(q=f'Circle the triangle.{V(opts(shp("square", 90), shp("circle", 90), shp("tri", 96)))}', a="the triangle (on the right)", slide="Circle the triangle."),
        dict(q=f'Circle the <b>big</b> circle.{V(opts(shp("circle", 60, BLU), shp("circle", 110, BLU), shp("circle", 60, BLU)))}', a="the big circle (in the middle)", slide="Circle the big circle."),
    ],
    intro=dict(
        vocab=[("belong", "goes with the others"), ("different", "not the same"), ("because", "the reason why")],
        svg=wodb(shp("circle", 90, RED), shp("circle", 90, RED), shp("circle", 90, BLU)),
        rule="We choose a shape because of how it looks: its color, its size or its sides.",
        stem="This one does not belong because ___.",
    ),
    ido=[
        dict(prompt="Which shape does not belong?", svg=wodb(shp("square", 70, SQ_B), shp("square", 140, SQ_O), shp("square", 120, SQ_B, rot=45)),
             a="Any one, with a reason: the small square (the only small one), the orange square (the only orange one), the turned square (the only turned one).",
             notes="SAY: 'Look at the 3 shapes. Which one does not belong?' Point to each one. Take an answer. ASK: 'Why?' "
                   "Model: 'This one does not belong because it is the only small square.' ASK: 'Is there another?' Take 2 more answers. "
                   "Turn a real square tile: 'It is still a square. I only turned it.'"),
        dict(prompt="Which shape does not belong? Is there another?", svg=wodb(shp("circle", 70, "#8fb8e8"), shp("circle", 150, "#9bd17c"), shp("tri", 90, "#9bd17c")),
             a="the blue circle (the only blue one), the big circle (the only big one), the triangle (the only one with 3 sides)",
             notes="ASK: 'Which one does not belong?' Children point. Model each reason: color first, then size, then sides. "
                   "All say: 'This one does not belong because it is the only ___.' Accept every answer with a reason."),
    ],
    wedo=[
        dict(prompt="Which one does not belong? Tell your partner why.",
             svg=wodb(shp("square", 90, RED), shp("square", 90, "#29a8e0"), shp("square", 90, "#29a8e0", rot=45), shp("long", 80, "#29a8e0")),
             a="the red square (the only red one), the turned square (the only turned one), the rectangle (the only long one)",
             notes="Put out the 4 real tiles. Partners point and say: 'This one does not belong because ___.' Take 3 reasons. "
                   "If a child only says color, ASK: 'Can you find one that is different in another way?'"),
        dict(prompt="The car needs wheels. Which shape will we choose?", svg=side(gap_car(), opts(shp("square", 70), shp("circle", 70, "#555"), shp("tri", 74), write=False), gap=40),
             a="the circle. “I chose a circle because it can roll.”",
             notes="Point to the dashed spaces. ASK: 'Which shape will fit? Which shape will roll?' Try each real tile in the space. "
                   "SAY: 'A square cannot roll. A circle can roll.' All say: 'I chose a circle because it can roll.'"),
        dict(prompt="The house needs a roof. Which shape will we choose?", svg=side(gap_house(), opts(shp("circle", 70), shp("tri", 80, RED), shp("square", 70), write=False), gap=40),
             a="the triangle. “I chose a triangle because it fits the roof.”",
             notes="ASK: 'Which shape fits the roof?' A child holds each tile up to the space. ASK: 'Does it fit?' "
                   "All say: 'I chose a triangle because it fits.'"),
        dict(prompt="Build a boat. Which shapes do we need?", svg=side(pic(boat(), u=70), opts(shp("trap", 120), shp("tri", 80, YEL), shp("circle", 70), write=False), gap=40),
             a="the red shape for the bottom and the triangle for the sail (not the circle)",
             notes="Show the boat. ASK: 'Which shape makes the bottom? Which shape makes the sail?' Children choose from a tray of pattern blocks. "
                   "ASK: 'Why did you choose it?' Then children build their own picture with pattern blocks."),
    ],
    youdo=[
        dict(stars=1, prompt="Circle the shape that does not belong.", svg=opts(shp("circle", 80, RED), shp("circle", 80, RED), shp("circle", 80, BLU), shp("circle", 80, RED), gap=18),
             a="the blue circle (the only blue one)"),
        dict(stars=1, prompt="Circle the shape that does not belong.", svg=grid2([shp("tri", 90), shp("tri", 90), shp("tri", 90), shp("tri", 46)]),
             a="the small triangle (the only small one)"),
        dict(stars=2, prompt="Circle the shape for the wheels.", svg=stack(gap_bike(110), opts(shp("tri", 84), shp("circle", 80, "#555"), shp("square", 76)), gap=26),
             a="the circle"),
        dict(stars=3, prompt="Draw a shape for the tent.", svg=gap_tent(), a="a triangle drawn in the space"),
    ],
    exit=[
        dict(wide=True, prompt="Are these the same shape? Circle yes or no.", svg=side(shp("square", 110, SQ_O), shp("square", 110, SQ_O, rot=45), thumbs(), gap=50), work="",
             a="yes: both are squares; one is turned. Then the child chooses a circle for a wheel and says why."),
    ],
)
L["sheet_skip"] = ["learn", "ido", "wedo"]
L["student_intro"] = "In this lesson we will find the shape that does not belong. We will choose shapes for a job."
L["warm4"] = [
    W4("3 cars are parked. 2 more come. Count the cars.", side(crossed("car", 2, 0, s=70), arrow(), frame(crossed("car", 3, 0, s=70), pad=12), gap=26),
       "5 cars (3 and 2 more)", "3 cars are parked. 2 more come. Count the cars.", "Addition", "last week"),
    W4("Circle the <b>longer</b> ribbon.", stack(ribbon(150, BLU), ribbon(260, RED), gap=40), "the red ribbon (at the bottom)",
       "Circle the longer ribbon.", "Length", "last term"),
]
L["warm"] = [dict(low=L["warm4"][0], high=L["warm4"][1])]

L["guide_src"] = "White Rose Teaching Guide (Guide D) · Reception · Summer · Block 3 · Step 1 · Select shapes for a purpose"
L["guide_url"] = "https://drive.google.com/file/d/1LITzGGFTZHFPoxHhl1CGlSPoRCL_8fi2/view"
L["guide"] = guide(
    one_line="Every shape has a color, a size and sides. Children choose a shape for a job and say why: “I chose a ___ because ___.”",
    dnm="a turned square is still a square. Turn a real tile: “Same shape. I only turned it.”",
    model="Real shape tiles and pattern blocks that children pick up, turn and place.",
    avoid="One “right” answer in Which one does not belong? Every answer with a reason is right. Do not call a turned square a “diamond”.",
    warm="2 boxes, 3 minutes. Read each box aloud; children point first, then circle. Review: 2 more (last week), longer (last term).",
    check=["Point to the triangle.", "Point to the big circle."],
    gate="if a child only notices color, sort tiles by size, then by sides, before Which one does not belong?",
    words=["<b>belong</b> = goes with the others", "<b>different</b> = not the same", "<b>because</b> = the reason why"],
    tw=["“Which shape does not belong? How do you know?”", "“Is there another?”", "“Which shape will you need?”", "“Why did you choose a ___?”"],
    resources="Shape tiles (squares, circles, triangles, rectangles in 2 sizes and colors), pattern blocks, outline picture templates (car, house, boat), a tray per table.",
    ido_route=["3 squares: find the odd one by size, by color, then the turned one.", "Circles and a triangle: by color, size, sides.", "End every answer with “because”."],
    ido_watch=["<b>Only says color:</b> “Now find one that is different in another way.”"],
    wedo="The 4-tile game from the slides, then choose a shape for a job: wheels for the car, a roof for the house, a boat from pattern blocks.",
    wedo_watch=["<b>Chooses at random:</b> “What do you need here: a wheel or a roof?” Hold the tile to the space: “Does it fit?”"],
    youdo="Read each prompt aloud. Shape tiles on the tables to hold and compare. Check every child's first ★ within 2 minutes.",
    skip="Protect: find the odd one and say why; choose a circle for wheels. Leave the drawing (★★★) for later.",
    exit_items=["Show a square and a turned square: “Are these the same shape?” (yes, one is turned)", "“Choose a shape for a wheel. Why did you choose it?” (a circle, it rolls)"],
    show_call="Put out the 4 tiles (red square, blue square, blue turned square, blue rectangle): “Which one does not belong? Why? Is there another?”",
    stems="“This one does not belong because ___.” “I chose a ___ because ___.”",
    support="Real tiles to hold. Compare by one thing at a time: color, then size, then sides. Forced choice: “Is it different by color or by size?”")
L["warm_guide"] = _gd(**WARM_GUIDE, tier2="Read every box aloud. Count with real toy cars: 3, then 2 more. Lay 2 real ribbons side by side, ends together.")
L["learn_guide"] = _gd(intro="In this part we learn 3 words: belong, different, because.",
                       point="We choose a shape because of its color, size or sides.",
                       ell="Pre-teach with actions: belong (hug the group), different (point away), because (open hands: the reason).",
                       student="“This one does not belong because ___.” Rehearse: choral, partner, on your own.",
                       tier2="Hold 3 real tiles; 2 are the same, 1 is different.")
attach(L,
    prereq=[
        _gd(intro="We find the triangle.", steps=["Look at each shape.", "Find 3 sides and 3 corners.", "Circle the triangle."], tools=S(shapes=["square", "circle", "triangle"]),
            point="Names a triangle.", say="“Point to the triangle.”", ell="Frame: “This is a triangle.”", tier2="Match a real triangle tile to the picture.",
            watch="Circling the square. Response: “Count the corners with me: 1, 2, 3.”"),
        _gd(intro="We find the big circle.", steps=["Look at the 3 circles.", "Find the big one.", "Circle it."], tools=S(shapes=["circle", "circle", "circle"]),
            point="Notices size: big and small.", say="“Which circle is big?”", ell="Show big and small with your hands.", tier2="Put a small tile on top of each circle.",
            watch="Circling a small circle. Response: “Show me big with your hands. Which one is big?”",
            stuck="Gate: if a child notices only color, sort tiles by size first."),
    ],
    ido=[
        _gd(intro="We find the shape that does not belong. There are 3 squares.",
            steps=["Name the shapes: 3 squares.", "Find the small one: it does not belong.", "Find the orange one.", "Find the turned one."],
            tools=S(shapes=["square", {"name": "square", "rotate": 45}, "square"]),
            point="Many right answers; each needs a reason.", say="“Is there another?”", student="“This one does not belong because it is the only small square.”",
            ell="Point first, then say the stem.", tier2="Turn a real square tile to make the turned square.",
            watch="Saying the turned square is a new shape. Response: “Same shape. I only turned it.”"),
        _gd(intro="We find the shape that does not belong. Look at color, size and sides.",
            steps=["Find the blue one.", "Find the big one.", "Find the one with 3 sides.", "Say “because” each time."],
            tools=S(shapes=["circle", "circle", "triangle"]),
            point="Compare by color, then size, then sides.", say="“Why does it not belong?”", student="“It is the only blue shape.”",
            ell="Frame: “It is the only ___ shape.”", tier2="Compare 2 tiles at a time.",
            watch="Only saying color. Response: “Find one that is different in another way.”"),
    ],
    wedo=[
        _gd(intro="We play Which one does not belong? with 4 tiles.",
            steps=["Partners look at the 4 tiles.", "Point to one.", "Say: “It does not belong because ___.”", "Find another one."],
            tools=S(shapes=["square", "square", {"name": "square", "rotate": 45}, "rectangle"]),
            point="Every reason counts.", say="“Is there another?”", student="“The rectangle does not belong because it is long.”",
            ell="Frame: “It does not belong because ___.”", tier2="Give 2 tiles that differ in one way only.",
            watch="Thinking there is one right answer. Response: “Yes. Can you find a different one?”"),
        _gd(intro="We choose a shape for the wheels.", steps=["Point to the spaces.", "Try each shape.", "Choose the circle.", "Say why."],
            tools=S(shapes=["square", "circle", "triangle"]),
            point="Choose a shape for a job.", say="“Which shape can roll?”", student="“I chose a circle because it can roll.”",
            ell="Act it out: roll your hands for a wheel.", tier2="Hold a real circle tile in the space.",
            watch="Choosing the square. Response: “Can a square roll? Try it.”"),
        _gd(intro="We choose a shape for the roof.", steps=["Look at the space.", "Hold each shape to it.", "Choose the one that fits.", "Say why."],
            tools=S(shapes=["circle", "triangle", "square"]),
            point="Choose the shape that fits a space.", say="“Does it fit?”", student="“I chose a triangle because it fits.”",
            ell="Frame: “I chose a ___ because it fits.”", tier2="Lay the real triangle on the space.",
            watch="Choosing a square. Response: “Put it on. Does it fit the roof?”"),
        _gd(intro="We choose shapes to build a boat.", steps=["Find the bottom of the boat.", "Choose a shape for it.", "Find the sail.", "Choose a triangle."],
            tools=S(shapes=["trapezoid", "triangle", "circle"]),
            point="Choose shapes for a picture.", say="“Which shapes will you need?”", student="“I need a triangle for the sail.”",
            ell="Frame: “I need a ___ for the ___.”", tier2="Build on top of the picture first.",
            watch="Using the circle. Response: “Which part of the boat is round?”"),
    ],
    youdo=[
        _gd(intro="In this problem we find the shape that does not belong.", steps=["Look at the 4 circles.", "Find the different color.", "Circle it."],
            tools=S(shapes=["circle", "circle", "circle", "circle"]),
            point="Odd one out by color.", ell="Frame: “It does not belong because it is blue.”", tier2="Give 4 real tiles to sort.",
            tell="“Look at the colors.”", watch="Circling a red circle. Response: “Is it the same as the others?”"),
        _gd(intro="In this problem we find the shape that does not belong.", steps=["Look at the 4 triangles.", "Find the small one.", "Circle it."],
            tools=S(shapes=["triangle", "triangle", "triangle", "triangle"]),
            point="Odd one out by size.", ell="Frame: “It does not belong because it is small.”", tier2="Put the triangles on top of each other.",
            tell="“Look at the size.”", watch="Saying they are all the same. Response: “They are all triangles. Look at the size.”"),
        _gd(intro="In this problem we choose a shape for the wheels.", steps=["Look at the spaces.", "Think: which shape can roll?", "Circle the circle."],
            tools=S(shapes=["triangle", "circle", "square"]),
            point="★★ Choose a shape for a job.", ell="Frame: “I chose a circle because it can roll.”", tier2="Roll a real circle and push a square.",
            tell="“Wheels go round.”", watch="Circling the square. Response: “Can it roll?”"),
        _gd(intro="In this problem we draw a shape for the tent.", steps=["Look at the space.", "Choose the shape: a triangle.", "Draw it in the space."],
            tools=S(shape="triangle"),
            point="★★★ Choose and draw a shape that fits.", ell="Frame: “I drew a triangle because it fits.”", tier2="Trace a real triangle tile in the space.",
            tell="“Draw on the dashed lines.”", watch="Drawing a circle. Response: “Does it fit the space? Count the corners.”",
            reveals="Chooses a shape by its sides to fit a space."),
    ],
    exit=[
        _gd(intro="Look at the 2 squares. Are they the same shape?",
            steps=["Look at both shapes.", "Turn a real square tile.", "Circle yes or no.", "Then choose a shape for a wheel."],
            tools=S(shapes=["square", {"name": "square", "rotate": 45}]),
            point="A turned square is still a square; choose a shape for a purpose.", reveals="Says yes, one is turned; picks a circle for a wheel and gives a reason.",
            ell="Frame: “It is a square. It is turned.”", tier2="Let the child turn a real tile.",
            watch="Saying no (a diamond). Note it; do not correct during the exit ticket."),
    ])
