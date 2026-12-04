"""PK4 · Select shapes for a purpose (WRM Reception Summer Block 3 Step 1).
Sources: the teaching slides (Which shape doesn't belong? a small square, a big orange square and a turned square;
a small blue circle, a big green circle and a green triangle: many right answers, each with a reason; Your turn: a
red square, a blue square, a blue turned square and a blue rectangle), the step page (choose shapes to finish a
picture, sandwich shapes, a car outside) and its Guide D teaching guide. All pictures are redrawn."""
from lessons import _gd
from defs._pk_a import frame, side, stack
from defs._pk_b8 import (set_warm, V, P, C, draw, shp, opts, grid2, thumbs, pic, house, car, boat, rect, tri_up, H3, W4, attach, guide,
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


def gap_door():
    """a house with a dashed space where the door goes."""
    return pic(house() + [P(rect(1.25, 2.0, 0.6, 1.1), "#7a4a24", 0, "gap")], u=80)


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
        dict(prompt="Find the shape that does not belong.", svg=wodb(shp("square", 70, SQ_B), shp("square", 140, SQ_O), shp("square", 120, SQ_B, rot=45)),
             a="Any one, with a reason: the small square (the only small one), the orange square (the only orange one), the turned square (the only turned one).",
             notes="SAY: 'Look at the 3 shapes. Which one does not belong?' Point to each one. Take an answer. ASK: 'Why?' "
                   "Model: 'This one does not belong because it is the only small square.' ASK: 'Is there another?' Take 2 more answers. "
                   "Turn a real square tile: 'It is still a square. I only turned it.'"),
        dict(prompt="Find the shape that does not belong. Find another.", svg=wodb(shp("circle", 70, "#8fb8e8"), shp("circle", 150, "#9bd17c"), shp("tri", 90, "#9bd17c")),
             a="the blue circle (the only blue one), the big circle (the only big one), the triangle (the only one with 3 sides)",
             notes="ASK: 'Which one does not belong?' Children point. Model each reason: color first, then size, then sides. "
                   "All say: 'This one does not belong because it is the only ___.' Accept every answer with a reason."),
    ],
    wedo=[
        dict(prompt="Find the one that does not belong. Explain why.",
             svg=wodb(shp("square", 90, RED), shp("square", 90, "#29a8e0"), shp("square", 90, "#29a8e0", rot=45), shp("long", 80, "#29a8e0")),
             a="the red square (the only red one), the turned square (the only turned one), the rectangle (the only long one)",
             notes="Put out the 4 real tiles. Partners point and say: 'This one does not belong because ___.' Take 3 reasons. "
                   "If a child only says color, ASK: 'Can you find one that is different in another way?'"),
        dict(prompt="The car needs wheels. Find the shape.", svg=side(gap_car(), opts(shp("square", 70), shp("circle", 70, "#555"), shp("tri", 74), write=False), gap=40),
             a="the circle. “I chose a circle because it can roll.”",
             notes="Point to the dashed spaces. ASK: 'Which shape will fit? Which shape will roll?' Try each real tile in the space. "
                   "SAY: 'A square cannot roll. A circle can roll.' All say: 'I chose a circle because it can roll.'"),
        dict(prompt="The house needs a roof. Find the shape.", svg=side(gap_house(), opts(shp("circle", 70), shp("tri", 80, RED), shp("square", 70), write=False), gap=40),
             a="the triangle. “I chose a triangle because it fits the roof.”",
             notes="ASK: 'Which shape fits the roof?' A child holds each tile up to the space. ASK: 'Does it fit?' "
                   "All say: 'I chose a triangle because it fits.'"),
        dict(prompt="Find the shapes to build the boat.", svg=side(pic(boat(), u=70), opts(shp("trap", 120), shp("tri", 80, YEL), shp("circle", 70), write=False), gap=40),
             a="the red shape for the bottom and the triangle for the sail (not the circle)",
             notes="Show the boat. ASK: 'Which shape makes the bottom? Which shape makes the sail?' Children choose from a tray of pattern blocks. "
                   "ASK: 'Why did you choose it?' Then children build their own picture with pattern blocks."),
    ],
    youdo=[
        dict(stars=1, prompt="Circle the shape that does not belong.", svg=opts(shp("circle", 80, RED), shp("circle", 80, RED), shp("circle", 80, BLU), shp("circle", 80, RED), gap=18),
             a="the blue circle (the only blue one)"),
        dict(stars=1, prompt="Circle the shape that does not belong.", svg=grid2([shp("tri", 90), shp("tri", 90), shp("tri", 90), shp("tri", 46)]),
             a="the small triangle (the only small one)"),
        dict(stars=2, prompt="Circle the shape for the door.", svg=side(gap_door(), opts(shp("tri", 84), shp("circle", 80), draw([P(rect(0, 0, 0.6, 1.1), "#7a4a24")], u=76)), gap=50),
             a="the tall rectangle (on the right)"),
        dict(stars=3, prompt="Draw a shape for the tent.", svg=gap_tent(), a="a triangle drawn in the space"),
    ],
    exit=[
        dict(wide=True, prompt="Compare the 2 shapes. Circle yes if they are the same shape.", svg=side(shp("square", 110, SQ_O), shp("square", 110, SQ_O, rot=45), thumbs(), gap=50), work="",
             a="yes: both are squares; one is turned"),
    ],
)
L["sheet_skip"] = ["learn", "ido", "wedo"]
L["student_intro"] = "In this lesson we will find the shape that does not belong. We will choose shapes for a job."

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
L["learn_guide"] = _gd(intro="In this part we learn 3 words: belong, different, because.",
                       point="We choose a shape because of its color, size or sides.",
                       ell="Pre-teach with actions: belong (hug the group), different (point away), because (open hands: the reason).",
                       student="“This one does not belong because ___.” Rehearse: choral, partner, on your own.",
                       tier2="Hold 3 real tiles; 2 are the same, 1 is different.")
attach(L,
    prereq=[
        _gd(intro="We find the triangle.", steps=["Look at each shape.", "Find 3 sides and 3 corners.", "Circle the triangle."], tools=S(shapes=["square", "circle", "triangle"]),
            point="A triangle has 3 sides and 3 corners. Count them to know.", say="“Point to the triangle. How do you know?”", ell="Frame: “This is a triangle.”", tier2="Match a real triangle tile to the picture.",
            watch="Circling the square. Response: “Count the corners with me: 1, 2, 3.”"),
        _gd(intro="We find the big circle.", steps=["Look at the 3 circles.", "Find the big one.", "Circle it."], tools=S(shapes=["circle", "circle", "circle"]),
            point="Big and small is about size. The shape is the same; one takes up more space.", say="“Which circle is big?”", ell="Show big and small with your hands.", tier2="Put a small tile on top of each circle.",
            watch="Circling a small circle. Response: “Show me big with your hands. Which one is big?”",
            stuck="Gate: if a child notices only color, sort tiles by size first."),
    ],
    ido=[
        _gd(intro="We find the shape that does not belong. There are 3 squares.",
            steps=["Name the shapes: 3 squares.", "Find the small one: it does not belong.", "Find the orange one.", "Find the turned one."],
            tools=S(shapes=["square", {"name": "square", "rotate": 45}, "square"]),
            point="Many answers can be right. The reason tells us why: color, size or sides.", say="“Is there another? Why?”", student="“This one does not belong because it is the only small square.”",
            ell="Point first, then say the stem.", tier2="Turn a real square tile to make the turned square.",
            watch="Saying the turned square is a new shape. Response: “Same shape. I only turned it.”"),
        _gd(intro="We find the shape that does not belong. Look at color, size and sides.",
            steps=["Find the blue one.", "Find the big one.", "Find the one with 3 sides.", "Say “because” each time."],
            tools=S(shapes=["circle", "circle", "triangle"]),
            point="Look at color, then size, then sides. The reason says how it is different.", say="“Why does it not belong?”", student="“It is the only blue shape.”",
            ell="Frame: “It is the only ___ shape.”", tier2="Compare 2 tiles at a time.",
            watch="Only saying color. Response: “Find one that is different in another way.”"),
    ],
    wedo=[
        _gd(intro="We play Which one does not belong? with 4 tiles.",
            steps=["Partners look at the 4 tiles.", "Point to one.", "Say: “It does not belong because ___.”", "Find another one."],
            tools=S(shapes=["square", "square", {"name": "square", "rotate": 45}, "rectangle"]),
            point="Every reason counts, if it says how the shape is different.", say="“Is there another?”", student="“The rectangle does not belong because it is long.”",
            ell="Frame: “It does not belong because ___.”", tier2="Give 2 tiles that differ in one way only.",
            watch="Thinking there is one right answer. Response: “Yes. Can you find a different one?”"),
        _gd(intro="We choose a shape for the wheels.", steps=["Point to the spaces.", "Try each shape.", "Choose the circle.", "Say why."],
            tools=S(shapes=["square", "circle", "triangle"]),
            point="A wheel must roll. A circle is round with no corners, so it rolls.", say="“Which shape can roll?”", student="“I chose a circle because it can roll.”",
            ell="Act it out: roll your hands for a wheel.", tier2="Hold a real circle tile in the space.",
            watch="Choosing the square. Response: “Can a square roll? Try it.”"),
        _gd(intro="We choose a shape for the roof.", steps=["Look at the space.", "Hold each shape to it.", "Choose the one that fits.", "Say why."],
            tools=S(shapes=["circle", "triangle", "square"]),
            point="The roof space has 3 sides and a point, so a triangle fits.", say="“Does it fit? How do you know?”", student="“I chose a triangle because it fits.”",
            ell="Frame: “I chose a ___ because it fits.”", tier2="Lay the real triangle on the space.",
            watch="Choosing a square. Response: “Put it on. Does it fit the roof?”"),
        _gd(intro="We choose shapes to build a boat.", steps=["Find the bottom of the boat.", "Choose a shape for it.", "Find the sail.", "Choose a triangle."],
            tools=S(shapes=["trapezoid", "triangle", "circle"]),
            point="Look at each part of the picture: its sides tell us which shape to use.", say="“Which shapes will you need?”", student="“I need a triangle for the sail.”",
            ell="Frame: “I need a ___ for the ___.”", tier2="Build on top of the picture first.",
            watch="Using the circle. Response: “Which part of the boat is round?”"),
    ],
    youdo=[
        _gd(intro="In this problem we find the shape that does not belong.", steps=["Look at the 4 circles.", "Find the different color.", "Circle it."],
            tools=S(shapes=["circle", "circle", "circle", "circle"]),
            point="The shapes are the same, but one has a different color. That is why it is the odd one out.", ell="Frame: “It does not belong because it is blue.”", tier2="Give 4 real tiles to sort.",
            tell="“Look at the colors.”", watch="Circling a red circle. Response: “Is it the same as the others?”"),
        _gd(intro="In this problem we find the shape that does not belong.", steps=["Look at the 4 triangles.", "Find the small one.", "Circle it."],
            tools=S(shapes=["triangle", "triangle", "triangle", "triangle"]),
            point="They are all triangles, but one is a different size. That is why it is the odd one out.", ell="Frame: “It does not belong because it is small.”", tier2="Put the triangles on top of each other.",
            tell="“Look at the size.”", watch="Saying they are all the same. Response: “They are all triangles. Look at the size.”"),
        _gd(intro="In this problem we choose a shape for the door.", steps=["Look at the space: tall, with 4 sides.", "Look at each shape.", "Circle the tall rectangle."],
            tools=S(shapes=["triangle", "circle", "rectangle"]),
            point="★★ A door is tall with 4 straight sides and square corners, so a tall rectangle fits. A circle has no corners.", ell="Frame: “I chose a rectangle because it fits the door.”", tier2="Hold real tiles on the space.",
            tell="“Look at the sides of the space.”", watch="Circling the triangle. Response: “Does a door have a point? Count the sides.”"),
        _gd(intro="In this problem we draw a shape for the tent.", steps=["Look at the space.", "Choose the shape: a triangle.", "Draw it in the space."],
            tools=S(shape="triangle"),
            point="★★★ The space has 3 sides and 3 corners, so draw a triangle.", ell="Frame: “I drew a triangle because it fits.”", tier2="Trace a real triangle tile in the space.",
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
set_warm(L, "select")


# ---- qw7 (26 Nov additions): Visual / concrete support card on every problem; warm4_guides
def _S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _add26(L, cards):
    for sec, lst in cards.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, sup in zip(L[sec], lst):
            p["guide"] = str(p.get("guide", "")) + _gd(support=sup)


_TS = {"name": "square", "rotate": 45}
_add26(L, {
    "prereq": [
        _S(["Hold a real square, circle and triangle tile.", "Run a finger along each side and count.", "Pick the one with 3 sides."],
           ["Point to each shape in the picture.", "Count its corners: the triangle has 3."], "“3 sides, 3 corners: a triangle.”",
           S(shapes=["square", "circle", "triangle"], show=["sides", "vertices"])),
        _S(["Put 3 circle tiles in a row: small, big, small.", "Lay a small tile on top of each one.", "The one that sticks out is big."],
           ["Point to each circle.", "Show its size with your hands.", "Circle the big one."], "“Same shape. This one takes up more space: big.”",
           S(shapes=["circle", "circle", "circle"])),
    ],
    "ido": [
        _S(["Put out 2 blue squares (small, turned) and 1 big orange square.", "Hold up 2 tiles. Same or different? Size, color, turned?", "Turn a tile: still a square."],
           ["Point to the small square: only small one.", "Point to the orange square: only orange one.", "Point to the turned square: only turned one."],
           "“Every answer can be right. The reason says how it is different.”", S(shapes=["square", "square", _TS])),
        _S(["Put out a small blue circle, a big green circle, a green triangle.", "Sort by color, then by size, then by sides."],
           ["Point to each shape.", "Say: blue or green? big or small? 3 sides or round?"], "“Look at color, then size, then sides.”",
           S(shapes=["circle", "circle", "triangle"], show=["sides"])),
    ],
    "wedo": [
        _S(["Put out the 4 tiles: red square, blue square, blue turned square, blue rectangle.", "Partners pick one and say why it is different."],
           ["Point to each tile.", "Say how it is different: color, turned or long."], "“It does not belong because it is the only ___.”",
           S(shapes=["square", "square", _TS, "rectangle"])),
        _S(["Roll a real circle tile across the table.", "Try to roll a square and a triangle. They stop.", "Put the circle in the wheel space."],
           ["Point to the round dashed space.", "Which shape is round with no corners?"], "“A circle has no corners, so it can roll.”",
           S(shapes=["square", "circle", "triangle"], show=["vertices"])),
        _S(["Hold each real tile on the roof space.", "Which one fits with no gaps?"], ["Look at the roof space: 3 sides and a point.", "Find the shape with 3 sides."],
           "“The roof has 3 sides, so a triangle fits.”", S(shapes=["circle", "triangle", "square"], show=["sides"])),
        _S(["Build the boat on top of the picture with pattern blocks.", "Try the circle: does it fit a part?"], ["Point to the bottom: 4 sides.", "Point to the sail: 3 sides."],
           "“The sail has 3 sides, so I need a triangle.”", [{"k": "patternblocks", "set": "blocks", "pieces": ["trapezoid", "triangle"]}]),
    ],
    "youdo": [
        _S(["Put 3 red and 1 blue circle tile in a row.", "Point to the one that is a different color."], ["Say the color of each circle.", "Circle the blue one."],
           "“They are all circles. One is blue, so it does not belong.”", [{"k": "objects", "items": [{"kind": "ball", "n": 3, "color": "red"}, {"kind": "ball", "n": 1, "color": "blue"}]}]),
        _S(["Stack the 4 triangle tiles on top of each other.", "The small one is covered by the others."], ["Point to each triangle.", "Show its size with your hands. Circle the small one."],
           "“They are all triangles. One is small, so it does not belong.”", S(shapes=["triangle", "triangle", "triangle", "triangle"])),
        _S(["Hold each real tile on the door space.", "Which one is tall with 4 sides?"], ["Trace the door space with a finger: 4 sides, 4 corners.", "Find the shape like that."],
           "“A door is tall with 4 sides, so a tall rectangle fits.”", S(shapes=["triangle", "circle", "rectangle"], show=["sides", "vertices"])),
        _S(["Lay a real triangle tile on the tent space.", "Trace around it."], ["Count the sides of the space: 3.", "Draw 3 straight lines on the dashes."],
           "“The tent has 3 sides and a point, so I draw a triangle.”", S(shape="triangle", show=["sides", "vertices"])),
    ],
    "exit": [
        _S(["Lay a square tile flat. Turn it a little.", "Count its sides and corners: still 4 and 4."], ["Point to both squares.", "Count the sides of each: 4."],
           "“Same shape. I only turned it.”", S(shapes=["square", _TS], show=["sides"])),
    ],
})

L["warm4_guides"] = [
    _gd(intro="In this box we count the dots.", steps=["Touch the first dot: 1.", "Touch each dot once: 2, 3, 4.", "Say: “4.”"],
        point="Each dot gets one number. The last number we say is how many.", ell="Count together: “1, 2, 3, 4.”", tier2="Put a counter on each dot.",
        watch="Touching a dot twice. Response: “One touch, one number.”", tools=[{"k": "dice", "n": 1, "value": 4}, {"k": "dotcards", "n": 4}],
        support=_S(["Put a counter on each dot.", "Move each counter to the side as you count: 1, 2, 3, 4."], ["Point to each dot.", "Say the last number: 4."],
                   "“The last number tells how many: 4.”", [{"k": "dotcards", "n": 4}, {"k": "tenframe", "count": 4}])),
    _gd(intro="In this box 3 cars are parked and 2 more come.", steps=["Count the parked cars: 1, 2, 3.", "Count on as 2 more come: 4, 5.", "Say: “5 cars.”"],
        point="When more come, there are more than before. We count them all.", ell="Frame: “3 and 2 more is 5.”", tier2="Use 5 real toy cars.",
        watch="Saying 2. Response: “Count all the cars now.”", tools=[{"k": "objects", "items": [{"kind": "car", "n": 3}, {"kind": "car", "n": 2, "color": "blue"}]}, {"k": "tenframe", "count": 3, "count2": 2}],
        support=_S(["Park 3 toy cars. Drive 2 more in.", "Count all the cars: 1, 2, 3, 4, 5."], ["Put a counter on each car.", "Count the counters: 5."],
                   "“2 more came, so now there are 5.”", [{"k": "objects", "items": [{"kind": "car", "n": 3}, {"kind": "car", "n": 2, "color": "blue"}]}, {"k": "counters", "n": 5, "color": "red"}])),
    _gd(intro="In this box we find the longer ribbon.", steps=["Look at the 2 ribbons.", "Check the ends line up.", "Circle the one that goes further."],
        point="Line up the ends. The longer one goes further.", ell="Frame: “The red ribbon is longer.”", tier2="Lay 2 real ribbons side by side.",
        watch="Circling the blue one. Response: “Line up the ends. Which goes further?”",
        tools=[{"k": "unitmeasure", "mode": "length", "items": [{"name": "blue", "len": 4, "color": "blue"}, {"name": "red", "len": 7, "color": "red"}]}],
        support=_S(["Lay 2 real ribbons side by side, ends together.", "Run a finger to the end of each."], ["Draw a line where the ends start.", "Point to the one that goes further."],
                   "“Ends together. This one goes further, so it is longer.”", [{"k": "unitmeasure", "mode": "length", "items": [{"name": "blue", "len": 4, "color": "blue"}, {"name": "red", "len": 7, "color": "red"}]}])),
    _gd(intro="In this box we find what comes next.", steps=["Read: red, blue, red, blue, red.", "Say what comes next.", "Circle the blue circle."],
        point="A pattern repeats the same part again and again: after red comes blue.", ell="Frame: “Next is blue.”", tier2="Thread real red and blue beads.",
        watch="Circling red. Response: “Read it with me: red, blue, red, blue, red ... ?”", tools=[{"k": "patternmaker", "pattern": "AB", "items": "colors", "repeats": 2, "blanks": 2}],
        support=_S(["Make the pattern with red and blue cubes.", "Say the colors. Add the next cube."], ["Point and say each color.", "Circle the next one."],
                   "“Red, blue, red, blue, red ... blue comes next.”", [{"k": "patternmaker", "pattern": "AB", "items": "colors", "repeats": 2, "blanks": 2}])),
]


# ---- best tools (Tim, 27 Nov; handoff/team/BESTTOOLS.md): 2-3 ranked tools per problem, then the support card's
# concrete and visual tools. Choose a shape: shapes2d (built: this set of shapes, sides and corners), venn (planned:
# sort by color, size or shape to find the one that does not belong) and pattern blocks / tangram to build the picture.
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
import defs._bestpkb as bt  # noqa: E402
o = lambda s, i, j=0, **k: bt.own(L, s, i, j, **k)
V, PB = bt.VE, bt.PB
_sb(L, {
    "warm": [[o("warm", 0, 0), o("warm", 0, 1), bt.CM(4, "counter", "line")], [bt.SM("bus", "car", 3, 2, "join"), o("warm", 1, 1), o("warm", 1, 0)],
             [o("warm", 2), bt.ML(4, 7, "ribbon", mode="lengths")], [o("warm", 3), bt.AP("AB", 2, 2)]],
    "prereq": [[o("prereq", 0, show=["sides", "vertices"]), PB(["triangle", "square"])], [o("prereq", 1), bt.OBS(("ball", 1, None, "small"), ("ball", 1), ("ball", 1, None, "small"))]],
    "ido": [[o("ido", 0), V(["small", "orange", "turned"], ["big square", "small square", "orange square", "turned square"])],
            [o("ido", 1), V(["blue", "big", "has corners"], ["red circle", "blue circle", "big circle", "triangle"])]],
    "wedo": [[o("wedo", 0), V(["red", "turned", "long sides"], ["square", "red square", "turned square", "rectangle"])],
             [o("wedo", 1, show=["vertices"]), bt.S3("cylinder", "cube"), bt.VE(["rolls"], ["square", "circle", "triangle"])],
             [o("wedo", 2), PB(["square", "triangle"])], [o("wedo", 3), PB(["trapezoid", "triangle"]), bt.TG()]],
    "youdo": [[o("youdo", 0), V(["blue"], ["red circle", "red circle", "blue circle", "red circle"])],
              [o("youdo", 1), V(["small"], ["big triangle", "big triangle", "small triangle", "big triangle"])],
              [o("youdo", 2), bt.GB([[[0, 0], [2, 0], [2, 4], [0, 4]]])], [o("youdo", 3, show=["sides", "vertices"]), PB(["triangle"]), bt.GB([[[0, 0], [4, 0], [2, 3]]])]],
    "exit": [[o("exit", 0, show=["sides"]), PB(["square"])]],
})
_sst(L, {
    "warm": [(bt.CT(4), o("warm", 0, 1)), (o("warm", 1, 0), o("warm", 1, 1)), (o("warm", 2), o("warm", 2)), (bt.PM("AB", "colors", 2, 2), o("warm", 3))],
    "prereq": [(PB(["triangle", "square"]), o("prereq", 0)), (o("prereq", 1), o("prereq", 1))],
    "ido": [(PB(["square", "square"]), o("ido", 0)), (o("ido", 1), V(["blue", "big", "has corners"], ["red circle", "blue circle", "big circle", "triangle"]))],
    "wedo": [(PB(["square", "square"]), o("wedo", 0)), (bt.S3("cylinder", "cube"), o("wedo", 1)), (PB(["square", "triangle"]), o("wedo", 2)), (PB(["trapezoid", "triangle"]), o("wedo", 3))],
    "youdo": [(o("youdo", 0), V(["blue"], ["red circle", "red circle", "blue circle", "red circle"])), (PB(["triangle", "triangle"]), o("youdo", 1)), (bt.GB([[[0, 0], [2, 0], [2, 4], [0, 4]]]), o("youdo", 2)), (PB(["triangle"]), o("youdo", 3))],
    "exit": [(PB(["square"]), o("exit", 0, show=["sides"]))],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show how many dots on your fingers.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'dice', 'n': 1, 'value': 4}),
        dict(mode='hold_up', card='fingers', prompt='Show how many cars on your fingers.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5 cars (3 and 2 more)', tool={'k': 'tenframe', 'count': 3, 'count2': 2}),
        dict(mode='point', prompt='Point to the longer ribbon.', choices=['top', 'bottom'], answer='bottom', at='bottom', correct_when='Points to the red ribbon (at the bottom)', tool={'k': 'unitmeasure', 'mode': 'length', 'items': [{'name': 'blue', 'len': 4, 'color': 'blue'}, {'name': 'red', 'len': 7, 'color': 'red'}]}),
        dict(mode='point', prompt='Point to show your answer.', correct_when='Points to the blue circle', tool={'k': 'patternmaker', 'pattern': 'AB', 'items': 'colors', 'repeats': 2, 'blanks': 2}),
    ],
    "prereq": [
        dict(mode='point', prompt='Point to the triangle.', choices=['left', 'right'], answer='right', at='right', correct_when='Points to the triangle (on the right)', tool={'k': 'shapes2d', 'shapes': ['square', 'circle', 'triangle'], 'show': ['sides', 'vertices']}),
        dict(mode='point', prompt='Point to the big circle.', choices=['left', 'middle', 'right'], answer='middle', at='middle', correct_when='Points to the big circle (in the middle)', tool={'k': 'shapes2d', 'shapes': ['circle', 'circle', 'circle']}),
    ],
    "ido": [
        dict(mode='point', prompt='Point to the shape that does not belong.', correct_when='Points to Any one, with a reason: the small square (the only small one), the orange square (the only orange ...', tool={'k': 'shapes2d', 'shapes': ['square', {'name': 'square', 'rotate': 45}, 'square']}),
        dict(mode='point', prompt='Point to another.', correct_when='Points to the blue circle (the only blue one), the big circle (the only big one), the triangle (the only one ...', tool={'k': 'shapes2d', 'shapes': ['circle', 'circle', 'triangle']}),
    ],
    "wedo": [
        dict(mode='say', prompt='Point to the one that does not belong and tell me why.', frame='It is ___.', correct_when='Says it (or points while the adult says it): the red square (the only red one), the turned square (the only turned one), the rectangle ...', tool={'k': 'shapes2d', 'shapes': ['square', 'square', {'name': 'square', 'rotate': 45}, 'rectangle']}),
        dict(mode='point', prompt='Point to the shape.', correct_when='Points to the circle. “I chose a circle because it can roll.”', tool={'k': 'shapes2d', 'shapes': ['square', 'circle', 'triangle'], 'show': ['vertices']}),
        dict(mode='point', prompt='Point to the shape.', correct_when='Points to the triangle. “I chose a triangle because it fits the roof.”', tool={'k': 'shapes2d', 'shapes': ['circle', 'triangle', 'square']}),
        dict(mode='point', prompt='Point to the shapes to build the boat.', choices=[1, 2, 3, 4], answer=2, answers=[2, 3], at=[2, 3], correct_when='Points to the red shape for the bottom and the triangle for the sail (not the circle)', tool={'k': 'shapes2d', 'shapes': ['trapezoid', 'triangle', 'circle']}),
    ],
    "youdo": [
        dict(mode='point', prompt='Point to the shape that does not belong.', correct_when='Points to the blue circle (the only blue one)', tool={'k': 'shapes2d', 'shapes': ['circle', 'circle', 'circle', 'circle']}),
        dict(mode='point', prompt='Point to the shape that does not belong.', correct_when='Points to the small triangle (the only small one)', tool={'k': 'shapes2d', 'shapes': ['triangle', 'triangle', 'triangle', 'triangle']}),
        dict(mode='point', prompt='Point to the shape for the door.', choices=['left', 'right'], answer='right', at='right', correct_when='Points to the tall rectangle (on the right)', tool={'k': 'shapes2d', 'shapes': ['triangle', 'circle', 'rectangle']}),
        dict(mode='build', prompt='Put a counter for the tent.', correct_when='Builds it: a triangle drawn in the space', tool={'k': 'shapes2d', 'shape': 'triangle', 'show': ['sides', 'vertices']}),
    ],
    "exit": [
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is it right?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes (card or thumb up): yes: both are squares; one is turned', tool={'k': 'shapes2d', 'shapes': ['square', {'name': 'square', 'rotate': 45}], 'show': ['sides']}),
    ],
})
