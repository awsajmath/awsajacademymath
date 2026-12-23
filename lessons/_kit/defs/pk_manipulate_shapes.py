"""PK4 · Manipulate shapes (WRM Reception Summer Block 3 Step 3).
Sources: the teaching slides (tangram pieces; complete a house and a swan by matching and rotating the shapes; copy a
duck with tangram pieces; Your turn: explore the pieces, then fill picture outlines), the step page (a shape postbox,
build a star, make and describe your own picture, guess a partner's picture) and its Guide D teaching guide
(slide, turn and flip so a shape fits; it is still the same shape). All pictures are redrawn."""
import svg
from lessons import _gd
from defs._pk_a import frame, side, stack, caption, INK
from defs._pk_b8 import (set_warm, V, P, C, draw, shp, opts, grid2, pic, rect, W4, attach, guide, WARM_GUIDE, turn_arrow, arrow, tenframe,
                         C_TRI, C_SQ, C_TEAL, C_PINK, RED, YEL, BLU, ORG, PUR, GRN)

S = lambda **k: [{"k": "shapes2d", **k}]
PINK, TEAL, SQC, GRNT = C_PINK, C_TEAL, C_SQ, C_TRI
PARA = [(0.5, 0), (1.5, 0), (1.0, 0.5), (0.0, 0.5)]      # a tangram parallelogram
PARA_F = [(0, 0), (1.0, 0), (1.5, 0.5), (0.5, 0.5)]      # the same piece flipped over


def flip_arrow(s=70):
    """a curved arrow with 2 heads: flip it over."""
    return svg._svg(s, s * 0.6, f'<path d="M{s*0.12},{s*0.45} Q{s/2},{-s*0.1} {s*0.88},{s*0.45}" fill="none" stroke="{INK}" stroke-width="5"/>'
                                f'<polygon points="{s*0.02},{s*0.36} {s*0.12},{s*0.56} {s*0.24},{s*0.38}" fill="{INK}"/>'
                                f'<polygon points="{s*0.98},{s*0.36} {s*0.88},{s*0.56} {s*0.76},{s*0.38}" fill="{INK}"/>')


def slide_arrow(w=80):
    return arrow(w, 40)


def move(svg_, how):
    """a loose piece with a slide, turn or flip arrow over it."""
    a = {"turn": turn_arrow(54), "flip": flip_arrow(70), "slide": slide_arrow(70)}[how]
    return stack(a, svg_, gap=4)


def house(sq_gap=True, roof_gap=True):
    """a tangram house: a big triangle roof on a square."""
    return [P(rect(0.5, 1, 1, 1), SQC, kind="gap" if sq_gap else "fill"), P([(0, 1), (2, 1), (1, 0)], PINK, kind="gap" if roof_gap else "fill")]


def boat():
    """a tangram boat: a triangle sail on a parallelogram hull (the hull space is the flipped piece)."""
    return [P([(0.9, 0), (0.9, 1.0), (1.9, 1.0)], YEL), P(rect(0.82, 0, 0.08, 1.05), "#7a4a24"),
            P([(p[0] * 1.6, p[1] * 1.6 + 1.05) for p in PARA_F], TEAL, kind="gap")]


def sq2(gap=True, col=GRNT):
    """a square made of 2 big triangles: the top one placed, the bottom one a space."""
    return [P([(0, 0), (1, 0), (0, 1)], col), P([(1, 0), (1, 1), (0, 1)], col, kind="gap" if gap else "fill")]


def rect2(col=PINK):
    """a rectangle of 2 right triangles: the left one placed, the right one a space."""
    return [P([(0, 0), (2, 1), (0, 1)], col), P([(0, 0), (2, 0), (2, 1)], col, kind="gap")]


def postbox(target=None, s=64):
    """a red postbox with 3 slots: a circle, a triangle and a square (target = the shape to post, drawn above)."""
    W, H = 3 * s + 100, 2.2 * s + 40
    body = f'<rect x="4" y="4" width="{W-8}" height="{H-8}" rx="20" fill="{RED}" stroke="{INK}" stroke-width="3"/>'
    xs = [4 + 30 + s / 2 + i * (s + 20) for i in range(3)]
    cy = H / 2
    body += f'<circle cx="{xs[0]}" cy="{cy}" r="{s/2}" fill="#333"/>'
    body += f'<polygon points="{xs[1]-s/2},{cy+s*0.43} {xs[1]+s/2},{cy+s*0.43} {xs[1]},{cy-s*0.43}" fill="#333"/>'
    body += f'<rect x="{xs[2]-s*0.45}" y="{cy-s*0.45}" width="{s*0.9}" height="{s*0.9}" fill="#333"/>'
    box = svg._svg(W, H, body)
    return stack(target, box, gap=20) if target else box


L = dict(
    id="PK_Manipulate_shapes", warm_h=30, check_h=46,
    tools=["shapes2d", "tenframe", "counters"],
    grade="PK4",
    title="Manipulate shapes",
    ican="I can slide, turn and flip a shape to make it fit.",
    ccss="K.G.B.6",
    wrm="WRM Reception · Summer Block 3 · Step 3",
    prereq=[
        dict(q=f'Circle the triangle.{V(opts(shp("circle", 86), shp("square", 80), shp("tri", 92)))}', a="the triangle (on the right)", slide="Circle the triangle."),
        dict(q=f'Circle the 2 triangles.{V(grid2([shp("tri", 80, rot=180), shp("square", 70), shp("circle", 70), shp("tri", 80)]))}',
             a="the 2 triangles (one points down, one points up)", slide="Circle the 2 triangles."),
    ],
    intro=dict(
        vocab=[("slide", "move it along"), ("turn", "spin it around"), ("flip", "turn it over")],
        svg=side(caption(move(shp("tri", 80), "slide"), "slide"), caption(move(shp("tri", 80), "turn"), "turn"), caption(move(draw([P(PARA, TEAL)], u=90), "flip"), "flip"), gap=50),
        rule="We can slide, turn or flip a shape. It is still the same shape.",
        stem="I need to ___ my shape to make it fit.",
    ),
    ido=[
        dict(prompt="Make the house. Slide the square. Turn the triangle.", svg=side(pic(house(), u=110), move(shp("square", 110), "slide"), move(draw([P([(0, 0), (2, 0), (1, 1)], PINK)], u=110), "turn"), gap=40),
             a="slide the square into the bottom space; turn the triangle so its point is up, then slide it onto the roof",
             notes="Show the house outline and 2 tangram pieces. SAY: 'I slide the square.' Push it along the table into the space. "
                   "Pick up the triangle: 'It does not fit. I turn it.' Turn it, then slide it into the roof. All say: 'I need to turn my shape to make it fit.'"),
        dict(prompt="Make the boat. Flip the shape.", svg=side(pic(boat(), u=100), move(draw([P(PARA, TEAL)], u=160), "flip"), gap=50),
             a="flip the shape over; then it fits the bottom of the boat",
             notes="Try the blue-green piece in the boat. Turn it: it still does not fit. SAY: 'I flip it.' Turn it over like a pancake. "
                   "'Now it fits. It is still the same shape.' All say: 'I need to flip my shape to make it fit.'"),
    ],
    wedo=[
        dict(prompt="Make the square. Which way must the triangle go?", svg=side(pic(sq2(), u=150), move(draw([P([(0, 0), (1, 0), (0, 1)], GRNT)], u=110), "turn"), gap=50),
             a="turn the triangle so its square corner is at the bottom right",
             notes="Children hold a big triangle each. ASK: 'Does it fit? What could you do?' Children turn it until it fits. "
                   "ASK: 'How did you move it?' Frame: 'I turned it.'"),
        dict(prompt="Which piece fits the space?", svg=side(pic(rect2(), u=90), opts(shp("square", 80), draw([P([(0, 0), (2, 0), (2, 1)], PINK, 180)], u=90), shp("circle", 80), write=False), gap=40),  # the triangle choice is the gap's size (picture fixes, 4 Dec)
             a="the triangle (turn it to fit)",
             notes="ASK: 'Which piece will fit?' Hold each one to the space. 'Same shape? Choose.' A child turns the triangle into the space. "
                   "All say: 'I need to turn my shape to make it fit.'"),
        dict(prompt="Put the triangle in. Which slot?", svg=postbox(shp("tri", 90, YEL, rot=180)),
             a="the triangle slot (in the middle); turn the triangle so its point is up",
             notes="Use a real shape postbox or a box with 3 slots. A child posts the triangle. ASK: 'It will not go in. What can you do?' "
                   "The child turns it. Post a circle and a square too. ASK: 'How did you move it?'"),
        dict(prompt="Make your own picture. Tell your partner how you moved each shape.", svg=side(draw([P([(0, 0), (1, 0), (0, 1)], GRNT)], u=90), shp("square", 80), draw([P(PARA, TEAL)], u=110), draw([P([(0, 0), (2, 0), (1, 1)], PINK)], u=60), gap=30),
             a="any picture; the child says “I turned it”, “I slid it” or “I flipped it”",
             notes="Partners each get 4 tangram pieces. Each makes a picture. ASK: 'How have you moved the shape?' Partners say slide, turn or flip. "
                   "Then one child hides their picture and describes it; the partner tries to make it."),
    ],
    youdo=[
        dict(stars=1, prompt="Circle the shape that fits the space.", svg=stack(pic(sq2(col=ORG), u=110), opts(shp("circle", 70), draw([P([(0, 0), (1, 0), (0, 1)], ORG)], u=76), shp("long", 66), gap=16), gap=20),
             a="the triangle (turn it to fit)"),
        dict(stars=1, prompt="Circle the slot for the square.", svg=postbox(shp("square", 80, BLU)), a="the square slot (on the right)"),
        dict(stars=2, prompt="Circle the 2 shapes that make the house.", svg=stack(pic(house(), u=80), grid2([shp("circle", 70), shp("square", 66), draw([P([(0, 0), (2, 0), (1, 1)], PINK)], u=46), shp("rect", 66)], gap=16), gap=20),
             a="the square and the triangle"),
        dict(stars=3, prompt="Circle the piece that fits. Flip it.", svg=stack(pic([P([(p[0] * 2, p[1] * 2) for p in PARA_F], TEAL, kind="gap")], u=70), grid2([draw([P(PARA, TEAL)], u=140), shp("square", 80), draw([P([(0, 0), (1, 0), (0, 1)], GRNT)], u=80)]), gap=26),
             a="the blue-green piece (flip it over)"),
    ],
    exit=[
        dict(wide=True, prompt="Circle the shape that fits the space.", svg=side(pic(rect2(PUR), u=90), opts(shp("square", 80), shp("circle", 80), draw([P([(0, 0), (2, 0), (2, 1)], PUR, 180)], u=90), write=False), gap=40, write=True),  # the triangle choice is the gap's size (picture fixes, 4 Dec) work="",
             a="the triangle; the child turns it to fit and says “I turned it.”"),
    ],
)
L["sheet_skip"] = ["learn", "ido", "wedo"]
L["student_intro"] = "In this lesson we will slide, turn and flip shapes to make them fit."

L["guide_src"] = "White Rose Teaching Guide (Guide D) · Reception · Summer · Block 3 · Step 3 · Manipulate shapes"
L["guide_url"] = "https://drive.google.com/file/d/1gZjaRZUHgjtJ-wyzB_jj9R7ELQlF-gfx/view"
L["guide"] = guide(
    one_line="We can slide, turn or flip a shape so it fits a space. The shape stays the same: “I need to ___ my shape to make it fit.”",
    dnm="a turned or flipped shape is still the same shape. Count the sides after each move.",
    model="Real tangram pieces slid, turned and flipped onto a picture outline.",
    avoid="Degrees, angle names, “reflect” or “translate”. Doing the fitting for the child. Skipping the free play: tangrams are new.",
    warm="2 boxes, 3 minutes. Read each box aloud; children point first, then circle. Review: numbers beyond 10 (last month), patterns (last term).",
    check=["Point to the triangle.", "Find the 2 triangles (one is turned)."],
    gate="if a child says a turned shape is a different shape, turn one tile slowly and count the sides each time before any fitting task.",
    words=["<b>slide</b> = move it along", "<b>turn</b> = spin it around", "<b>flip</b> = turn it over"],
    tw=["“Which shapes will you need?”", "“It will not fit. What could you do? Turn it or flip it.”", "“How have you moved the shape?”"],
    resources="Tangram sets (one per pair), picture outlines (house, boat, square, rectangle), a shape postbox or a box with 3 slots, a screen for the partner game.",
    ido_route=["Free play with the pieces.", "House: slide the square, turn the triangle.", "Boat: turn does not work, so flip.", "Say the action word every time."],
    ido_watch=["<b>Only ever slides:</b> model all 3: “slide ... turn ... flip.” Child copies."],
    wedo="Fill a square, choose the piece for a space, the shape postbox, then own pictures and the partner guessing game.",
    wedo_watch=["<b>Forces a piece that is the wrong shape:</b> “Hold it to the space. Same shape? Choose another.”"],
    youdo="Read each prompt aloud. Tangram pieces on the tables: children try the move before they circle.",
    skip="Protect: pick a shape, turn or flip it, make it fit, say the action. Leave the flip (★★★) and the star building for later.",
    exit_items=["“Here is a space. Choose a piece and make it fit.” (turns or flips until it fits)", "“How did you move your shape?” (“I turned it.” / “I flipped it.”)"],
    show_call="A child makes a picture behind a screen and describes it. The partner makes it. Lift the screen: “Is it the same?”",
    stems="“I need to ___ my shape to make it fit.” “It is still a triangle. I just turned it.”",
    support="Start with a 2-piece outline. Forced choice: “Turn it or flip it?” Then let the child try.")
L["learn_guide"] = _gd(intro="In this part we learn 3 words: slide, turn, flip.",
                       point="Slide, turn or flip: the shape stays the same.",
                       ell="Pre-teach 3 action words: slide (push along the table), turn (spin it), flip (turn over like a pancake). My turn, your turn.",
                       student="“I need to ___ my shape to make it fit.” Rehearse: choral, partner, on your own.",
                       tier2="Every child holds one tangram piece and does each action as the class says it.")
attach(L,
    prereq=[
        _gd(intro="We find the triangle.", steps=["Look at each shape.", "Count 3 sides.", "Circle the triangle."], tools=S(shapes=["circle", "square", "triangle"]),
            point="A triangle has 3 sides and 3 corners. Count them to know it is a triangle.", say="“Point to the triangle. How do you know?”", ell="Frame: “This is a triangle.”", tier2="Match a real tile.",
            watch="Circling the square. Response: “Count the corners.”"),
        _gd(intro="We find 2 triangles. One is turned.", steps=["Look at each shape.", "Count the sides.", "Circle both triangles."], tools=S(shapes=[{"name": "triangle", "rotate": 180}, "triangle"]),
            point="A turned triangle is still a triangle: it still has 3 sides (Step 2).", say="“Is it still a triangle? How do you know?”", ell="Frame: “It is a triangle. It is turned.”",
            tier2="Turn a real triangle to match the picture.", watch="Circling one triangle only. Response: “Count the sides of this one too.”",
            stuck="Gate: if the turned shape is “different”, turn a tile slowly and count the sides each time."),
    ],
    ido=[
        _gd(intro="We make the house. We slide and turn.",
            steps=["Slide the square into the space.", "Try the triangle: it does not fit.", "Turn it: point up.", "Slide it onto the roof."],
            tools=S(shapes=["square", {"name": "right triangle", "rotate": 180}]),
            point="Slide moves a shape along; turn spins it. The shape stays the same; only its place changes.", say="“Watch: I slide. I turn. Is it the same shape?”", student="“I need to turn my shape to make it fit.”",
            ell="Do the action, then say the word.", tier2="Use a printed outline the same size as the pieces.",
            watch="Calling the turned triangle a new shape. Response: “Count the sides. Still a triangle.”"),
        _gd(intro="We make the boat. We flip.",
            steps=["Try the piece: it does not fit.", "Turn it: still no.", "Flip it over.", "Now it fits."],
            tools=S(shapes=["parallelogram"]),
            point="Some pieces need a flip: turning over shows the other way around. It is still the same piece.", say="“Turn it or flip it?”", student="“I need to flip my shape to make it fit.”",
            ell="Flip a paper plate like a pancake while saying “flip”.", tier2="Color the 2 sides of the piece differently, so children see the flip turned it over.",
            watch="Turning again and again. Response: “Try a flip: turn it over.”"),
    ],
    wedo=[
        _gd(intro="We make the square with 2 triangles.", steps=["Look at the space.", "Hold the triangle.", "Turn it until it fits.", "Say how you moved it."],
            tools=S(shapes=["right triangle", {"name": "right triangle", "rotate": 180}]),
            point="Turn a triangle until its long side meets the other. 2 triangles fill the square.", say="“How did you move it?”", student="“I turned it.”",
            ell="Frame: “I ___ it.”", tier2="Put the first triangle in for them. Ask: “Where is the space? Which way must it turn?”",
            watch="Leaving a gap. Response: “Look: there is a gap, so it does not fit yet. Turn it until the edges touch.”"),
        _gd(intro="We choose the piece that fits the space.", steps=["Look at the space: 3 sides.", "Choose the triangle.", "Turn it into the space."],
            tools=S(shapes=["square", "right triangle", "circle"]),
            point="Count the sides of the space first: 3 sides needs a triangle. Then move it in.", say="“How many sides does the space have? Which shape is the same?”", student="“The triangle fits.”",
            ell="Frame: “The ___ fits.”", tier2="Lay each piece on the space.",
            watch="Choosing the square. Response: “Count the sides of the space.”"),
        _gd(intro="We put the triangle in its slot.", steps=["Find the triangle slot.", "Try to put it in.", "Turn it.", "Put it in."],
            tools=S(shapes=["circle", "triangle", "square"]),
            point="The triangle fits the slot only when its sides line up, so turn it until they match.", say="“It will not go in. What can you do?”", student="“I turned it.”",
            ell="Gesture: turn your hand.", tier2="Use a big real postbox and big shapes.",
            watch="Pushing hard. Response: “Look at the slot. Turn it a little.”"),
        _gd(intro="We make our own picture with 4 pieces.", steps=["Make a picture.", "Point to each piece.", "Say: slide, turn or flip."],
            tools=S(shapes=["right triangle", "square", "parallelogram"]),
            point="Say how each shape moved: slide, turn or flip. The word tells what happened to the shape.", say="“How have you moved the shape?”", student="“I flipped the blue-green piece.”",
            ell="Frame: “I ___ the ___.”", tier2="Give 2 pieces only.",
            watch="Saying “moved it”. Response: “Did you slide it, turn it or flip it?”"),
    ],
    youdo=[
        _gd(intro="In this problem we find the shape that fits the space.", steps=["Look at the space: 3 sides.", "Circle the triangle.", "Say how it must move."],
            tools=S(shapes=["right triangle", {"name": "right triangle", "rotate": 180}]),
            point="The space has 3 sides, so the triangle fits. It must turn to line up.", ell="Frame: “I need to turn my shape to make it fit.”", tier2="Try a real tangram triangle on the picture.",
            tell="“The space has 3 sides. Find the shape with 3 sides.”", watch="Circling the rectangle. Response: “Count the sides of the space.”"),
        _gd(intro="In this problem we find the slot for the square.", steps=["Look at the square.", "Find the slot with 4 sides.", "Circle it."],
            tools=S(shapes=["circle", "triangle", "square"]),
            point="The square has 4 sides, so it goes in the slot with 4 sides.", ell="Frame: “The square goes here.”", tier2="Lay a real square on each slot.",
            tell="“Look at the sides.”", watch="Circling the triangle slot. Response: “Count the corners.”"),
        _gd(intro="In this problem we find the 2 shapes that make the house.", steps=["Look at the house.", "Find the bottom: a square.", "Find the roof: a triangle.", "Circle both."],
            tools=S(shapes=["square", "triangle"]),
            point="★★ Look at each part of the house: the bottom has 4 sides (square), the roof has 3 (triangle).", ell="Frame: “I need a ___ and a ___.”", tier2="Lay real pieces on the outline.",
            tell="“Circle 2 shapes.”", watch="Circling the rectangle. Response: “Are all the sides the same? Look at the house.”"),
        _gd(intro="In this problem we find the piece that fits. It needs a flip.", steps=["Look at the space.", "Find the same shape.", "Circle it.", "Flip a real piece to check."],
            tools=S(shapes=["parallelogram"]),
            point="★★★ A flipped shape is still the same shape: the same sides, just turned over.", ell="Frame: “I need to flip my shape to make it fit.”", tier2="Give the real tangram piece to flip.",
            tell="“It is the same shape, flipped.”", watch="Circling the triangle. Response: “Count the sides of the space: 4.”",
            reveals="Sees that a flip keeps the shape."),
    ],
    exit=[
        _gd(intro="Here is a space. Choose a shape and make it fit.",
            steps=["Look at the space.", "Circle the shape that fits.", "Move a real piece into it.", "Say how you moved it."],
            tools=S(shapes=["square", "circle", "right triangle"]),
            point="Manipulate a shape to fit and name the move.", reveals="Chooses the triangle, turns it to fit and says “I turned it.”",
            ell="Frame: “I ___ it.”", tier2="Allow a real piece.",
            watch="Says “moved it” only. Note it; do not correct during the exit ticket."),
    ])
set_warm(L, "manipulate")


def _tf12(s=54):
    """a full ten frame and 2 more counters under it (narrow enough for half the row, so the check stays on page 1)."""
    body = tenframe(10, s).split(">", 1)[1].rsplit("</svg>", 1)[0]
    for j in range(2):
        body += f'<circle cx="{4+s/2+j*s}" cy="{4+2*s+20+s/2}" r="{s*0.38}" fill="{RED}" stroke="{INK}" stroke-width="1.6"/>'
    return svg._svg(8 + 5 * s, 8 + 3 * s + 20, body)


L["warm4"][2] = W4("Count the counters.", _tf12(), "12", "Count the counters.", "Number", "last month")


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
_RT180 = {"name": "right triangle", "rotate": 180}
_TG = lambda **k: dict({"k": "tangram", "set": "tangram"}, **k)
_add26(L, {
    "prereq": [
        _S(["Hold a triangle tile.", "Lay it on each shape. Which one fits?"], ["Count the sides of each shape.", "Circle the one with 3."],
           "“3 sides. It is a triangle.”", [_SH("circle", "square", "triangle")]),
        _S(["Hold a triangle tile, point up.", "Turn it, point down.", "Count the sides: still 3."], ["Count the sides of each shape.", "Circle both shapes with 3."],
           "“I turned it. It is still a triangle.”", [_SH({"name": "triangle", "rotate": 180}, "triangle")]),
    ],
    "ido": [
        _S(["Put a square and a triangle tile by a house outline.", "Slide the square into the bottom.", "Turn the triangle point up. Slide it onto the roof."], ["Point to the square space and the roof space.", "Draw an arrow for each move."],
           "“I slide the square. I turn the triangle.”", [{"k": "patternblocks", "set": "blocks", "pieces": ["square", "triangle"]}]),
        _S(["Hold the boat piece over the space.", "Turn it: it still does not fit.", "Flip it over like a pancake: it fits."], ["Point to the slant of the space.", "Point to the slant of the piece: the other way."],
           "“Turning did not work. I flipped it.”", [_TG(pieces=["parallelogram"])]),
    ],
    "wedo": [
        _S(["Put 2 tangram triangles on a square outline.", "Turn one until its square corner fits the corner."], ["Point to the empty corner of the square.", "Point to the square corner of the triangle."],
           "“I turned it so the square corner fits.”", [_TG(outline="square")]),
        _S(["Hold each piece over the space.", "Which shape is the same? Turn it to fit."], ["Count the sides of the space: 3.", "Circle the piece with 3 sides."],
           "“The space has 3 sides. The triangle fits when I turn it.”", [_SH("square", "right triangle", "circle")]),
        _S(["Hold a triangle over a box with 3 slots.", "Turn it point up. Put it in."], ["Look at each slot.", "Circle the slot with 3 sides."],
           "“I turned it point up. Now it fits.”", [_SH("circle", "triangle", "square")]),
        _S(["Give 4 tangram pieces.", "Make a picture.", "Say each move: slide, turn, flip."], ["Draw your picture.", "Draw an arrow for each move."],
           "“I turned it.” “I slid it.” “I flipped it.”", [_TG()]),
    ],
    "youdo": [
        _S(["Hold each piece over the space.", "Turn the triangle until it fits."], ["Count the sides of the space: 3.", "Circle the shape with 3 sides."],
           "“I turn the triangle to make it fit.”", [_SH("right triangle", _RT180)]),
        _S(["Hold a square tile over each slot.", "Which slot is the same shape?"], ["Count the sides of each slot.", "Circle the one with 4 equal sides."],
           "“The square goes in the square slot.”", [_SH("circle", "triangle", "square")]),
        _S(["Lay tiles on the house outline.", "Which 2 tiles fill it?"], ["Point to the bottom: a square.", "Point to the roof: a triangle."],
           "“A square and a triangle make the house.”", [{"k": "patternblocks", "set": "blocks", "pieces": ["square", "triangle"]}]),
        _S(["Hold the blue-green piece over the space.", "Turn it: no. Flip it over: yes."], ["Find the piece with the same shape as the space.", "Circle it."],
           "“I flip it over. Now it fits.”", [_TG(pieces=["parallelogram"])]),
    ],
    "exit": [
        _S(["Hold each piece over the space.", "Turn the triangle until it fits."], ["Count the sides of the space: 3.", "Circle the shape with 3 sides."],
           "“I turned it. Now it fits.”", [_SH("square", "circle", "right triangle")]),
    ],
})

L["warm4_guides"] = [
    _gd26(intro="In this box we count the dots.", steps=["Touch each dot.", "Count: 1 to 5.", "Say: “5.”"],
          point="Touch each dot once. The last number we say is how many.", ell="Frame: “There are 5 dots.”", tier2="Put a counter on each dot.",
          watch="Counting a dot twice. Response: “One touch, one number.”",
          tools=[{"k": "dotcards", "n": 5, "layout": "dice"}],
          support=_S(["Put a counter on each dot.", "Move them and count: 1 to 5."], ["Point to each dot and count.", "Show 5 fingers to match."],
                     "“There are 5 dots.”", [{"k": "dotcards", "n": 5, "layout": "dice"}, {"k": "fingers", "n": 5}])),
    _gd26(intro="In this box we find how many cookies are left.", steps=["Count all the cookies: 6.", "2 are crossed out: eaten.", "Count the ones left: 4."],
          point="Take away: when 2 are eaten, fewer are left. Count only the ones left.", ell="Frame: “There are 4 cookies left.”", tier2="Cover the crossed cookies with your hand.",
          watch="Counting all 6. Response: “The crossed ones are eaten. Count only the ones left.”",
          tools=[{"k": "counters", "n": 6, "color": "red", "rows": 3}],
          support=_S(["Put 6 counters on a plate.", "Take 2 away: “eaten”.", "Count the ones left: 4."], ["Cover the 2 crossed cookies.", "Count the rest: 4."],
                     "“6 cookies. 2 are eaten. 4 are left.”", [{"k": "counters", "n": 6, "color": "red", "rows": 3}])),
    _gd26(intro="In this box we count the counters.", steps=["The ten frame is full: say 10.", "Count on: 11, 12.", "Say: “12.”"],
          point="A full ten frame is 10. Count on from 10 for the 2 more.", ell="Frame: “10 and 2 more is 12.”", tier2="Count real counters in a ten frame.",
          watch="Counting from 1 again. Response: “The frame is full: 10. Count on: 11, 12.”",
          tools=[{"k": "tenframe", "count": 10, "count2": 2, "frames": 2}],
          support=_S(["Fill a ten frame with 10 counters.", "Put 2 more under it.", "Say 10, then count on: 11, 12."], ["Point to the full frame: 10.", "Touch the 2 more: 11, 12."],
                     "“10 and 2 more. 12.”", [{"k": "tenframe", "count": 10, "count2": 2, "frames": 2}])),
    _gd26(intro="In this box we find what comes next.", steps=["Say: red, blue, red, blue, red.", "Red was last.", "Circle the blue circle."],
          point="The part red, blue repeats, so after red comes blue.", ell="Frame: “Blue comes next.”", tier2="Build it with real counters.",
          watch="Circling red. Response: “Say it with me: red, blue, red, blue, red ... ?”",
          tools=[{"k": "patternmaker", "pattern": "AB", "items": "colors", "repeats": 2, "blanks": 2}],
          support=_S(["Lay real counters: red, blue, red, blue, red.", "Say the colors. Add the next one."], ["Point to each circle and say its color.", "Circle what comes next."],
                     "“After red comes blue.”", [{"k": "patternmaker", "pattern": "AB", "items": "colors", "repeats": 2, "blanks": 2}])),
]


# ---- best tools (Tim, 27 Nov; handoff/team/BESTTOOLS.md): 2-3 ranked tools per problem, then the support card's
# concrete and visual tools. Slide, turn, flip: tangram / pattern blocks (built: drag to slide, Turn, Flip, snap into the
# space), shapes2d with the turned shape, and turns (built: the quarter / half turn drawn).
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
import defs._bestpkb as bt  # noqa: E402
o = lambda s, i, j=0, **k: bt.own(L, s, i, j, **k)
TG = bt.TG()
H = bt.TU("half", end=True)
PBH = bt.PB(["square", "triangle"])
_sb(L, {
    "warm": [[o("warm", 0), bt.FD(5, "dice"), bt.CM(5, "counter", "line")], [bt.SM("plate", "cookie", 6, 2, "leave"), o("warm", 1), bt.FG(6)],
             [o("warm", 2), bt.RK(12), bt.CM(12, "counter", "scatter")], [o("warm", 3), bt.AP("AB", 2, 2)]],
    "prereq": [[o("prereq", 0, show=["sides", "vertices"]), bt.PB(["triangle", "square"])], [o("prereq", 0), bt.PB(["triangle", "triangle"]), H]],
    "ido": [[TG, o("ido", 0), H], [TG, o("ido", 1), bt.SYM(line="vertical", shape="parallelogram")]],
    "wedo": [[TG, o("wedo", 0), H], [TG, o("wedo", 1)], [bt.PB(["triangle", "square"]), o("wedo", 2), H], [TG, PBH, o("wedo", 3)]],
    "youdo": [[TG, o("youdo", 0), H], [bt.PB(["square", "triangle"]), o("youdo", 1)], [PBH, o("youdo", 2)], [TG, o("youdo", 3)]],
    "exit": [[TG, o("exit", 0), H]],
})
_sst(L, {
    "warm": [(bt.CT(5), o("warm", 0)), (bt.CT(6, rows=3), bt.SM("plate", "cookie", 6, 2, "leave")), (o("warm", 2), bt.RK(12)), (bt.PM("AB", "colors", 2, 2), o("warm", 3))],
    "prereq": [(bt.PB(["triangle", "square"]), o("prereq", 0)), (bt.PB(["triangle", "triangle"]), o("prereq", 1))],
    "ido": [(TG, o("ido", 0)), (TG, o("ido", 1))],
    "wedo": [(TG, o("wedo", 0)), (TG, o("wedo", 1)), (bt.PB(["triangle", "square"]), o("wedo", 2)), (TG, o("wedo", 3))],
    "youdo": [(TG, o("youdo", 0)), (bt.PB(["square", "triangle"]), o("youdo", 1)), (PBH, o("youdo", 2)), (TG, o("youdo", 3))],
    "exit": [(TG, o("exit", 0))],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show how many dots on your fingers.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'dotcards', 'n': 5, 'layout': 'dice'}),
        dict(mode='hold_up', card='fingers', prompt='Show how many cookies on your fingers.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4 cookies', tool={'k': 'counters', 'n': 6, 'color': 'red', 'rows': 3}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card that shows how many.', choices=[11, 12, 13], answer=12, correct_when='Shows 12 (the 12 card): 12', tool={'k': 'tenframe', 'count': 10, 'count2': 2, 'frames': 2}),
        dict(mode='point', prompt='Point to show your answer.', correct_when='Points to the blue circle', tool={'k': 'patternmaker', 'pattern': 'AB', 'items': 'colors', 'repeats': 2, 'blanks': 2}),
    ],
    "prereq": [
        dict(mode='point', prompt='Point to the triangle.', choices=['left', 'right'], answer='right', at='right', correct_when='Points to the triangle (on the right)', tool={'k': 'shapes2d', 'shapes': ['circle', 'square', 'triangle'], 'show': ['sides', 'vertices']}),
        dict(mode='point', prompt='Point to the 2 triangles.', correct_when='Points to the 2 triangles (one points down, one points up)', tool={'k': 'shapes2d', 'shapes': ['circle', 'square', 'triangle']}),
    ],
    "ido": [
        dict(mode='build', prompt='Make the house.', correct_when='Builds it: slide the square into the bottom space; turn the triangle so its point is up, then slide ...', tool={'k': 'tangram'}),
        dict(mode='build', prompt='Make the boat.', correct_when='Builds it: flip the shape over; then it fits the bottom of the boat', tool={'k': 'tangram'}),
    ],
    "wedo": [
        dict(mode='point', prompt='Point to show your answer.', correct_when='Points to turn the triangle so its square corner is at the bottom right', tool={'k': 'tangram'}),
        dict(mode='point', prompt='Point to show your answer.', correct_when='Points to the triangle (turn it to fit)', tool={'k': 'tangram'}),
        dict(mode='point', prompt='Point to the slot.', choices=['left', 'middle', 'right'], answer='middle', at='middle', correct_when='Points to the triangle slot (in the middle); turn the triangle so its point is up', tool={'k': 'patternblocks', 'pieces': ['triangle', 'square']}),
        dict(mode='say', prompt='Tell me how you moved each shape.', frame='I turned ___', correct_when='Says it (or points while the adult says it): any picture; the child says “I turned it”, “I slid it” or “I flipped it”', tool={'k': 'tangram'}),
    ],
    "youdo": [
        dict(mode='point', prompt='Point to the shape that fits the space.', correct_when='Points to the triangle (turn it to fit)', tool={'k': 'tangram'}),
        dict(mode='point', prompt='Point to the slot for the square.', choices=['left', 'right'], answer='right', at='right', correct_when='Points to the square slot (on the right)', tool={'k': 'patternblocks', 'pieces': ['square', 'triangle']}),
        dict(mode='point', prompt='Point to the 2 shapes that make the house.', correct_when='Points to the square and the triangle', tool={'k': 'patternblocks', 'pieces': ['square', 'triangle']}),
        dict(mode='point', prompt='Point to the piece that fits.', correct_when='Points to the blue-green piece (flip it over)', tool={'k': 'tangram'}),
    ],
    "exit": [
        dict(mode='point', prompt='Point to the shape that fits the space.', correct_when='Points to the triangle; the child turns it to fit and says “I turned it.”', tool={'k': 'tangram'}),
    ],
})
