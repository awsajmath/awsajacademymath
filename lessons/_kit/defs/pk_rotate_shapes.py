"""PK4 · Rotate shapes (WRM Reception Summer Block 3 Step 2).
Sources: the teaching slides (complete the picture by matching and rotating the shapes: a big triangle and a dog
made of pattern blocks, "We need to rotate this shape to make it fit"; copy a bird with pattern blocks; Your turn:
match pattern blocks into a colored, then an outline-only, flower template), the step page (Find my shape,
number-shape outlines, visualize a 3-D model) and its Guide D teaching guide. All pictures are redrawn."""
from lessons import _gd
from defs._pk_a import frame, side, stack, balance
from defs._pk_b8 import (set_warm, V, P, C, draw, shp, opts, grid2, pic, house, rocket, boat, rect, tri_up, tri_dn, trap, trap_dn, hexa, H3,
                         W4, attach, guide, WARM_GUIDE, crossed, turn_arrow, arrow, C_TRI, C_SQ, C_TRAP, C_HEX, RED, YEL, BLU, ORG)

S = lambda **k: [{"k": "shapes2d", **k}]
G = C_TRI


def big_tri(gap_mid=True):
    """a big triangle of 4 small triangles; the middle one (pointing down) is a dashed gap."""
    return [P(tri_up(0, 2 * H3), G), P(tri_up(1, 2 * H3), G), P(tri_up(0.5, H3), G), P(tri_dn(0.5, H3), G, kind="gap" if gap_mid else "fill")]


def hex6(gap=3):
    """a hexagon of 6 triangles; one (index gap) is a dashed space."""
    c = (1, H3)
    pts = hexa(1, H3, 1)
    out = []
    for i in range(6):
        out.append(P([c, pts[i], pts[(i + 1) % 6]], C_HEX if i % 2 else "#f6a21a", kind="gap" if i == gap else "fill"))
    return out


def kite(gap=True):
    """a kite: a turned square (a dashed space) with a string and 2 bows."""
    return [P([(1, 0), (2, 1), (1, 2), (0, 1)], C_SQ, kind="gap" if gap else "fill"), P(rect(0.97, 2.0, 0.06, 1.2), "#777"),
            P([(0.7, 2.5), (1.0, 2.65), (0.7, 2.8)], RED), P([(1.3, 2.5), (1.0, 2.65), (1.3, 2.8)], RED),
            P([(0.7, 3.0), (1.0, 3.15), (0.7, 3.3)], BLU), P([(1.3, 3.0), (1.0, 3.15), (1.3, 3.3)], BLU)]


def boat_gap():
    return [P([(0, 2.0), (3.0, 2.0), (2.5, 2.7), (0.5, 2.7)], C_TRAP), P(rect(1.42, 0.0, 0.16, 2.0), "#7a4a24"),
            P([(1.6, 0.1), (1.6, 1.8), (2.7, 1.8)], YEL, kind="gap")]


def hull_gap():
    return [P([(0, 2.0), (3.0, 2.0), (2.5, 2.7), (0.5, 2.7)], C_TRAP, kind="gap"), P(rect(1.42, 0.0, 0.16, 2.0), "#7a4a24"),
            P([(1.6, 0.1), (1.6, 1.8), (2.7, 1.8)], YEL)]


def door_gap():
    """a house with a dashed space for a tall door."""
    return [P(rect(0, 1.2, 2.2, 1.9), "#e6b980"), P([(-0.2, 1.2), (2.4, 1.2), (1.1, 0)], RED), C(0.55, 1.8, 0.28, "#7cc4f0"),
            P(rect(1.2, 1.75, 0.6, 1.35), "#7a4a24", kind="gap")]


def loose(svg_, turn=True):
    """a loose piece with a curved turn arrow over it."""
    return stack(turn_arrow(56), svg_, gap=4) if turn else svg_


L = dict(
    id="PK_Rotate_shapes", warm_h=30, check_h=46,
    tools=["shapes2d", "counters", "numbertrack"],
    grade="PK4",
    title="Rotate shapes",
    ican="I can turn a shape to make it fit.",
    ccss="K.G.A.2",
    wrm="WRM Reception · Summer Block 3 · Step 2",
    prereq=[
        dict(q=f'Circle the square.{V(opts(shp("circle", 90), shp("tri", 96), shp("square", 86)))}', a="the square (on the right)", slide="Circle the square."),
        dict(q=f'Circle the same shape.{V(stack(frame(shp("hex", 100), pad=10, fill="#fff7d6"), opts(shp("square", 80), shp("hex", 90), shp("circle", 84)), gap=24))}',
             a="the hexagon (in the middle)", slide="Circle the same shape."),
    ],
    intro=dict(
        vocab=[("turn", "spin it around"), ("fit", "it goes in the space"), ("match", "the same shape")],
        svg=side(shp("tri", 100), turn_arrow(60), shp("tri", 100, rot=180), gap=26),
        rule="A turned shape is still the same shape. We turn it to make it fit.",
        stem="I need to turn the shape to make it fit.",
    ),
    ido=[
        dict(prompt="Find the shape that fits. Turn it to make it fit.", svg=side(pic(big_tri(), u=120), loose(shp("tri", 100)), gap=50),
             a="the triangle, turned so its point is down. “I need to turn the shape to make it fit.”",
             notes="SAY: 'Look at the space. Which shape will fit?' Hold up a real triangle: 'It is a triangle. Does it fit?' Try it: it does not. "
                   "SAY: 'I turn it.' Turn it slowly until the point is down. 'Now it fits. It is still a triangle.' All say: 'I need to turn the shape to make it fit.'"),
        dict(prompt="The kite needs a square. Turn it to make it fit.", svg=side(pic(kite(), u=90), loose(shp("square", 100)), gap=50),
             a="the square, turned onto its corner. It is still a square.",
             notes="SAY: 'The kite needs a square.' Hold a square tile flat: 'Does it fit?' Turn it a little at a time. ASK: 'Does it fit now?' "
                   "Count the sides: 4. SAY: 'It is still a square. I only turned it.'"),
    ],
    wedo=[
        dict(prompt="The roof is upside down. Turn it to make it fit.", svg=side(pic(house(roof_kind="gap"), u=80), loose(draw([P([(-0.2, 1.2), (2.4, 1.2), (1.1, 0)], RED, 180)], u=80)), gap=50),
             a="turn the triangle so its point is up",
             notes="A child holds a real triangle with the point down. ASK: 'Will it fit? Try it.' The class says: 'Turn it!' The child turns it. "
                   "All say: 'I need to turn the shape to make it fit.'"),
        dict(prompt="Turn the sail to make it fit.", svg=side(pic(boat_gap(), u=80), loose(draw([P([(1.6, 0.1), (1.6, 1.8), (2.7, 1.8)], YEL, 180)], u=80)), gap=50),
             a="turn the triangle so its straight up side is on the mast (a half turn); it fits the sail space",
             notes="Children each hold a paper triangle. ASK: 'Will it fit like this?' Children turn it a little at a time and check. "
                   "ASK: 'How did you make it fit?' Frame: 'I turned it.'"),
        dict(prompt="Find my shape. It is turned.", svg=side(frame(shp("tri", 110, rot=90), pad=12, fill="#fff7d6"), opts(shp("square", 90), shp("tri", 100), shp("circle", 90), write=False), gap=40),
             a="the triangle: “It is a triangle. It is turned.”",
             notes="Hold up a triangle turned on its side. ASK: 'Find the shape that matches mine.' Children point. "
                   "Turn the real tile back: 'Same shape. Only turned.' Play again with a square and a rectangle."),
        dict(prompt="The boat needs its bottom. Turn the shape to make it fit.", svg=side(pic(hull_gap(), u=80), loose(draw([P([(0, 2.0), (3.0, 2.0), (2.5, 2.7), (0.5, 2.7)], C_TRAP, 180)], u=80)), gap=50),
             a="turn the red shape so its long side is at the top",
             notes="Show the red pattern block upside down. ASK: 'Does it fit?' A child turns it. ASK: 'Which side goes at the top?' (the long side) "
                   "Children build the boat with pattern blocks and say how they made each piece fit."),
    ],
    youdo=[
        dict(stars=1, prompt="Circle the shape that fits the space.", svg=stack(pic(hex6(), u=90), opts(shp("square", 76), shp("circle", 76), shp("tri", 84, "#f6a21a")), gap=26),
             a="the triangle (turn it to fit)"),
        dict(stars=1, prompt="Circle the 3 triangles.", svg=grid2([shp("tri", 80, rot=180), shp("square", 70), shp("tri", 80, rot=90), shp("circle", 70), shp("tri", 80), shp("square", 66, rot=45)], per=3),
             a="the 3 triangles (one points down, one points to the side, one points up)"),
        dict(stars=2, prompt="Circle the same shape. It is turned.", svg=stack(frame(shp("long", 140), pad=12, fill="#fff7d6"), opts(shp("square", 80), draw([P(rect(0, 0, 0.6, 2.2), "#3fae5a")], u=56), shp("tri", 86)), gap=26),
             a="the tall rectangle (in the middle)"),
        dict(stars=3, prompt="Draw the turned triangle in the space.", svg=side(pic(rocket(top=False) + [P([(0.5, 1.0), (1.5, 1.0), (1.0, 0.0)], ORG, kind="gap")], u=80), loose(draw([P([(0.5, 1.0), (1.5, 1.0), (1.0, 0.0)], ORG, 180)], u=80)), gap=40, write=True),
             a="a triangle drawn with its point up, in the space at the top of the rocket"),
    ],
    exit=[
        dict(wide=True, prompt="Circle the shape that fits the door.", svg=side(pic(door_gap(), u=80), opts(draw([P(rect(0, 0, 1.35, 0.6), "#7a4a24")], u=80), shp("circle", 80), shp("tri", 86), write=False), gap=40, write=True), work="",
             a="the rectangle (turn it so it stands up)"),
    ],
)
L["sheet_skip"] = ["learn", "ido", "wedo"]
L["student_intro"] = "In this lesson we will turn shapes to make them fit."

L["guide_src"] = "White Rose Teaching Guide (Guide D) · Reception · Summer · Block 3 · Step 2 · Rotate shapes"
L["guide_url"] = "https://drive.google.com/file/d/1Wz325YAwwIyye9E5KxN6VNSBJcEV4lDw/view"
L["guide"] = guide(
    one_line="A shape stays the same shape when we turn it. Children turn a piece to make it fit a space: “I need to turn the shape to make it fit.”",
    dnm="a turned triangle is still a triangle. Turn the real block slowly and say: “Same shape. Only turned.”",
    model="Real pattern blocks that children turn by hand over an outline template.",
    avoid="Teaching from the slide only. No degrees or angle words. Turn is not flip (this step is only turning).",
    warm="2 boxes, 3 minutes. Read each box aloud; children point first, then circle. Review: take away (last week), heavier (last term).",
    check=["Point to the square.", "Find the same shape as mine."],
    gate="if a child cannot pick out a triangle or a square the usual way up, go back to Step 1: name the shape, choose it, then add the turn.",
    words=["<b>turn</b> = spin it around", "<b>fit</b> = it goes in the space", "<b>match</b> = the same shape"],
    tw=["“Which shape will match?”", "“Will it fit? Try it. Now turn it.”", "“How did you make the shape fit?”"],
    resources="Pattern blocks (a tub per table), picture templates (big triangle, kite, house, boat, flower) in color and outline only, a feely bag for Find my shape.",
    ido_route=["Turn one block by hand: same shape.", "Big triangle: turn the triangle point down to fit.", "Kite: turn the square onto its corner.", "Say the stem every time."],
    ido_watch=["<b>“That is not a triangle” (once turned):</b> turn it back and forth: “Same shape. Only turned.”"],
    wedo="Turn the roof, turn the sail, Find my shape (a turned triangle), turn the bottom of the boat. Then children fill colored templates with pattern blocks.",
    wedo_watch=["<b>Gives up (“it won't fit”):</b> “Turn it a little. Does it fit now?” Model the turn hand over hand."],
    youdo="Read each prompt aloud. Pattern blocks on the tables: children try the turn with a real block before they circle.",
    skip="Protect: a turned shape is still the same shape; turn a piece to fit a colored template. Leave the outline-only templates and the drawing (★★★) for later.",
    exit_items=["Give a space and a block that fits only when turned: “Make it fit.” (child turns it)", "Show a turned triangle: “What shape is this?” (“A triangle. It is turned.”)"],
    show_call="Hold up one shape and turn it: “Find the shape that matches mine. Is it still the same shape?”",
    stems="“I need to turn the shape to make it fit.” “It is a ___. It is turned.”",
    support="A real block in the hand for every item. Place the piece almost right and let the child do the last turn.")
L["learn_guide"] = _gd(intro="In this part we learn 3 words: turn, fit, match.",
                       point="A turned shape is still the same shape.",
                       ell="Pre-teach with actions: turn (spin a block), fit (push it into the space), match (hold 2 the same side by side).",
                       student="“I need to turn the shape to make it fit.” Rehearse: choral, partner, on your own, with a turning gesture.",
                       tier2="Every child holds a triangle block and turns it while saying “turn”.")
attach(L,
    prereq=[
        _gd(intro="We find the square.", steps=["Look at each shape.", "Find 4 sides, all the same.", "Circle the square."], tools=S(shapes=["circle", "triangle", "square"]),
            point="A square has 4 sides the same and 4 corners. Count them to know.", say="“Point to the square. How do you know?”", ell="Frame: “This is a square.”", tier2="Match a real square tile.",
            watch="Circling the triangle. Response: “Count the corners: 1, 2, 3, 4?”"),
        _gd(intro="We find the same shape.", steps=["Look at the shape in the yellow box.", "Find one that matches.", "Circle it."], tools=S(shapes=["hexagon", "square", "circle"]),
            point="The same shape has the same number of sides. Count the sides to check.", say="“Which one is the same?”", ell="Frame: “It is the same shape.”", tier2="Lay a real hexagon block on each picture.",
            watch="Circling the circle (round). Response: “Count the sides. Does it match?”",
            stuck="Gate: if a child cannot match the usual way up, go back to Step 1 before turning."),
    ],
    ido=[
        _gd(intro="We find a shape to fit the space in the big triangle.",
            steps=["Look at the space.", "Try the triangle: it does not fit.", "Turn it: point down.", "Say: “I need to turn the shape to make it fit.”"],
            tools=S(shapes=["triangle", {"name": "triangle", "rotate": 180}]),
            point="Turn a piece until its sides line up with the space. Then it fits.", say="“Will it fit? Try it. Turn it.”", student="“I need to turn the shape to make it fit.”",
            ell="Turning gesture with the word “turn”.", tier2="Real pattern blocks on a printed big triangle.",
            watch="Forcing the piece without turning. Response: “Turn it a little. Does it fit now?”"),
        _gd(intro="We turn a square to fit the kite.",
            steps=["Hold the square flat.", "Try it: it does not fit.", "Turn it onto its corner.", "Count the sides: still 4."],
            tools=S(shapes=["square", {"name": "square", "rotate": 45}]),
            point="A turned square is still a square: it still has 4 sides the same. Only its way up changed.", say="“Is it still a square? How do you know?”", student="“It is a square. It is turned.”",
            ell="Frame: “It is a ___. It is turned.”", tier2="Count the sides with a finger before and after the turn.",
            watch="Calling it a diamond. Response: “It is a square. I only turned it.”"),
    ],
    wedo=[
        _gd(intro="We turn the roof to make it fit.", steps=["Look at the triangle: point down.", "Try it on the house.", "Turn it: point up.", "Say the stem."],
            tools=S(shapes=[{"name": "triangle", "rotate": 180}]),
            point="The roof points up, so turn the triangle until its point is at the top.", say="“Which way must it go?”", student="“I need to turn the shape to make it fit.”",
            ell="Point up, point down with your hand.", tier2="Hold the child's hand and turn together.",
            watch="Flipping it over instead of turning. Response: “Keep it flat on the table. Spin it.”"),
        _gd(intro="We turn the sail to make it fit.", steps=["Look at the space for the sail.", "Hold the triangle.", "Turn it a little at a time.", "Stop when it fits."],
            tools=S(shapes=[{"name": "right triangle", "rotate": 180}]),
            point="Some shapes need a bigger turn. Keep turning until its straight up side is on the mast.", say="“How did you make it fit?”", student="“I turned it.”",
            ell="Frame: “I turned it.”", tier2="Mark the straight up side of the sail space and of the piece with the same color.",
            watch="Giving up. Response: “Turn it again. Check.”"),
        _gd(intro="We find my shape. It is turned.", steps=["Look at my shape.", "Find the same shape.", "Turn the tile back to check."],
            tools=S(shapes=[{"name": "triangle", "rotate": 90}, "triangle"]),
            point="A turned shape is the same shape. Count the corners to find the match.", say="“Find the shape that matches mine.”", student="“It is a triangle. It is turned.”",
            ell="Frame: “It is a ___. It is turned.”", tier2="Give the child the same real tile to turn.",
            watch="Choosing the square. Response: “Count the corners on my shape.”"),
        _gd(intro="We turn the red shape to make the bottom of the boat.", steps=["Look at the space: the long side is at the top.", "Look at the red shape.", "Turn it.", "Fit it."],
            tools=S(shapes=["trapezoid", {"name": "trapezoid", "rotate": 180}]),
            point="Look at the space: its edges show which way the shape must turn.", say="“Which side goes at the top?”", student="“The long side.”",
            ell="Show long and short with your hands.", tier2="Put the block on the template; child only turns it.",
            watch="Picking a different shape. Response: “Look at the gap. Which edges match?”"),
    ],
    youdo=[
        _gd(intro="In this problem we find the shape that fits the space.", steps=["Look at the space.", "Count its sides: 3.", "Circle the triangle."],
            tools=S(shapes=["square", "circle", "triangle"]),
            point="The space has 3 sides, so the triangle fits. It needs a turn.", ell="Frame: “The triangle fits. I turn it.”", tier2="Try a real triangle block on the picture.",
            tell="“It may need a turn.”", watch="Circling the square. Response: “Count the sides of the space.”"),
        _gd(intro="In this problem we find the 3 triangles. Some are turned.", steps=["Look at each shape.", "Count the sides.", "Circle each shape with 3 sides."],
            tools=S(shapes=[{"name": "triangle", "rotate": 180}, {"name": "triangle", "rotate": 90}, "triangle"]),
            point="A turned triangle is still a triangle: 3 sides, whichever way it points.", ell="Frame: “It is a triangle. It is turned.”", tier2="Turn a real triangle to match each one.",
            tell="“Count the sides. 3 sides is a triangle, any way up.”", watch="Circling only the triangle that points up. Response: “Count its sides: 3. It is a triangle.”"),
        _gd(intro="In this problem we find the same shape. It is turned.", steps=["Look at the shape in the yellow box.", "Turn it in your head.", "Circle the one that matches."],
            tools=S(shapes=["rectangle", {"name": "rectangle", "rotate": 90}]),
            point="★★ The rectangle is turned to stand up. It is still long with 4 sides.", ell="Frame: “It is a rectangle. It is turned.”", tier2="Turn a paper rectangle.",
            tell="“It stands up now.”", watch="Circling the square. Response: “Is it long? Look at the sides.”"),
        _gd(intro="In this problem we turn the triangle and draw it.", steps=["Look at the space: point up.", "Turn the triangle in your head.", "Draw it in the space."],
            tools=S(shapes=[{"name": "triangle", "rotate": 180}]),
            point="★★★ Picture the turn: look where the point of the space is, then draw it there.", ell="Frame: “I turned it. Point up.”", tier2="Turn a real triangle on the picture, then trace it.",
            tell="“Draw on the dashed lines.”", watch="Drawing the point down. Response: “Look at the space. Where is the point?”",
            reveals="Can picture a turn in the head."),
    ],
    exit=[
        _gd(intro="The door is missing. Which shape fits?",
            steps=["Look at the space: tall.", "Circle the shape that fits.", "Say how it must turn.", "Then name a turned triangle."],
            tools=S(shapes=["rectangle", {"name": "rectangle", "rotate": 90}, "circle", "triangle"]),
            point="Turn a shape to fit; know a turned shape by name.", reveals="Chooses the rectangle and turns it to stand up; says “It is a triangle. It is turned.”",
            ell="Frame: “I need to turn the shape to make it fit.”", tier2="Let the child turn a real block.",
            watch="Choosing by color only. Note it; do not correct during the exit ticket."),
    ])
set_warm(L, "rotate")

# ---- qw7 b18 (26 Nov additions): Visual / concrete support card on every problem; warm4_guides with tools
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


S2 = lambda *sh, **k: {"k": "shapes2d", "shapes": list(sh), **k}
PB = lambda pieces, outline=None: {"k": "patternblocks", "set": "blocks", "pieces": pieces, **({"outline": outline} if outline else {})}
TQ = lambda turn="half", **k: {"k": "turns", "turn": turn, "dir": "clockwise", **k}
_add26(L, {
    "prereq": [
        _S(["Hold a circle, a triangle and a square block.", "Run a finger along each side. Count."], ["Point to each side of the square.", "4 sides, all the same."],
           "“4 sides, all the same: a square.”", [S2("circle", "triangle", "square", show=["sides"])]),
        _S(["Hold a hexagon block.", "Lay it on each shape on the page.", "Find the one it covers exactly."], ["Count the sides of the yellow shape: 6.", "Find another shape with 6 sides."],
           "“Same shape, same number of sides: a hexagon.”", [S2("hexagon", "square", "circle", show=["sides"]), PB(["hexagon"])]),
    ],
    "ido": [
        _S(["Put a triangle block next to the space.", "Try it: it does not fit.", "Turn it until the point is down. It fits."], ["Point to the point of the space: down.", "Point to the triangle's point: up. Turn it."],
           "“I turn the shape. It is still a triangle. Now it fits.”", [PB(["triangle", "triangle", "triangle", "triangle"], "triangle"), TQ("half")]),
        _S(["Hold a square block flat.", "Turn it onto a corner.", "Count the sides: still 4."], ["Point to the kite space: a square on its corner.", "Count the sides: 4."],
           "“Turned onto its corner, it is still a square.”", [S2("square", {"name": "square", "rotate": 45}, show=["sides"])]),
    ],
    "wedo": [
        _S(["Hold the triangle roof point down.", "Turn it a half turn: point up.", "Put it on the house."], ["Point to the roof space: point up.", "Turn the triangle until its point is up."],
           "“A half turn makes the point go up.”", [S2({"name": "triangle", "rotate": 180}), TQ("half")]),
        _S(["Hold a triangle block next to the mast.", "Turn it a little at a time.", "Stop when its straight up side is on the mast."], ["Point to the space for the sail.", "Turn the triangle in small steps."],
           "“Turn a little, check, turn again.”", [S2({"name": "right triangle", "rotate": 180}), TQ("quarter")]),
        _S(["Hold a triangle tile.", "Turn it on its side, like my shape.", "Turn it back: the same triangle."], ["Count the sides of my shape: 3.", "Find the triangle. Turn it in your head."],
           "“It is a triangle. It is turned.”", [S2({"name": "triangle", "rotate": 90}, "triangle", show=["sides"])]),
        _S(["Hold a red trapezoid block, long side down.", "Turn it a half turn: long side up.", "Fit it in the boat."], ["Point to the space: long side at the top.", "Turn the shape so its long side is at the top."],
           "“A half turn puts the long side at the top.”", [PB(["trapezoid"]), TQ("half")]),
    ],
    "youdo": [
        _S(["Hold a square, a circle and a triangle block.", "Try each in the space.", "The triangle fits when you turn it."], ["Count the sides of the space: 3.", "Find the shape with 3 sides."],
           "“The space has 3 sides, so the triangle fits.”", [S2("square", "circle", "triangle", show=["sides"])]),
        _S(["Put 3 triangle blocks on the table: point up, down, to the side.", "Count the sides of each: 3."], ["Point to each shape.", "Count the sides. Circle each one with 3."],
           "“A turned triangle is still a triangle: 3 sides.”", [S2({"name": "triangle", "rotate": 180}, {"name": "triangle", "rotate": 90}, "triangle", show=["sides"])]),
        _S(["Hold a long rectangle block lying down.", "Stand it up: a quarter turn.", "Lay it on the shapes on the page."], ["Point to the long sides of the yellow box shape.", "Find the shape with long sides, standing up."],
           "“It is the same rectangle, turned.”", [S2("rectangle", {"name": "rectangle", "rotate": 90}), TQ("quarter")]),
        _S(["Hold a triangle block point down.", "Turn it point up.", "Trace around it in the rocket space."], ["Point to the space: point up.", "Draw the triangle with its point up."],
           "“Turn it so the point goes up. Then draw.”", [S2({"name": "triangle", "rotate": 180}), TQ("half")]),
    ],
    "exit": [
        _S(["Hold a rectangle block lying down.", "Stand it up: it fits the tall door space."], ["Point to the tall door space.", "Find the rectangle. Turn it to stand up."],
           "“Turn the rectangle to stand up. It fits the door.”", [S2({"name": "rectangle", "rotate": 90}, "circle", "triangle"), TQ("quarter")]),
    ],
})

L["warm4_guides"] = [
    _gd26(intro="In this box we count fingers.", steps=["Touch each finger.", "Count: 1, 2, 3.", "Say 3."],
          point="The last number we say tells how many: 3.", ell="Frame: “There are 3 fingers.”", tier2="Show the same fingers on your hand. Count them.",
          watch="Counting the thumb that is down. Response: “Count only the fingers that are up.”", tools=[{"k": "fingers", "n": 3}],
          support=_S(["Show 3 fingers on your hand.", "Touch each one as you count."], ["Point to each finger in the picture.", "Count: 1, 2, 3."],
                     "“3 fingers are up: 3.”", [{"k": "fingers", "n": 3}, {"k": "counters", "n": 3, "color": "red"}])),
    _gd26(intro="In this box we count the balloons left.", steps=["Count all the balloons: 5.", "1 pops: it is crossed out.", "Count the rest: 4."],
          point="1 balloon went away, so there is 1 less: 4.", ell="Frame: “4 balloons are left.”", tier2="Hold 5 counters. Take 1 away. Count.",
          watch="Saying 5. Response: “Do not count the one that popped.”", tools=[{"k": "tenframe", "count": 5, "frames": 1}, {"k": "fingers", "n": 5}],
          support=_S(["Put 5 counters on a five frame.", "Take 1 off. Count: 4."], ["Point to each balloon.", "Skip the crossed-out one. Count: 4."],
                     "“5 take away 1 leaves 4.”", [{"k": "tenframe", "count": 5, "frames": 1}, {"k": "fingers", "n": 5}])),
    _gd26(intro="In this box we find the missing number.", steps=["Say 11, 12.", "Say the next number: 13.", "Check: then 14, 15."],
          point="Counting goes up by 1: after 12 comes 13.", ell="Frame: “After 12 comes 13.”", tier2="Count along a floor number track.",
          watch="Saying 31. Response: “Say it: thir-teen. 1 ten and 3.”", tools=[{"k": "numbertrack", "from": 11, "to": 15, "hide": [13]}],
          support=_S(["Fill a ten frame. Put 3 more counters next to it.", "Say 10, then 11, 12, 13."], ["Point to 11, 12 on the track.", "Step 1 box along: 13."],
                     "“10 and 3 more is 13.”", [{"k": "numbertrack", "from": 11, "to": 15, "hide": [13], "marker": 12}, {"k": "tenframe", "count": 10, "count2": 3, "frames": 2}])),
    _gd26(intro="In this box we find the heavier one.", steps=["Look at the balance.", "Find the side that is down.", "Circle the brick."],
          point="The heavier thing pushes its side down.", ell="Frame: “The brick is heavier.”", tier2="Hold a brick and a candy, one in each hand.",
          watch="Circling the candy. Response: “Which side is down? Down is heavier.”", tools=[{"k": "scale", "mode": "balance", "left": ["leaf"], "right": ["cube", "cube", "cube"]}],
          support=_S(["Put a candy on one pan and a brick on the other.", "Watch the brick side go down."], ["Point to the low side: heavier.", "Circle what is on it."],
                     "“Down is heavier.”", [{"k": "scale", "mode": "balance", "left": ["leaf"], "right": ["cube", "cube", "cube"]}])),
]


# ---- best tools (Tim, 27 Nov; handoff/team/BESTTOOLS.md): 2-3 ranked tools per problem, then the support card's
# concrete and visual tools. Turn to fit: pattern blocks / tangram (built: Turn the piece until it snaps into the
# space), shapes2d with the turned shape (still the same shape), and turns (built: the quarter / half turn drawn).
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
import defs._bestpkb as bt  # noqa: E402
o = lambda s, i, j=0, **k: bt.own(L, s, i, j, **k)
PB, TU = bt.PB, bt.TU
HALF, QTR, EIGHTH = TU("half", end=True), TU("quarter", end=True), TU("quarter", end=True, hide=True)
_sb(L, {
    "warm": [[bt.FG(3), bt.CM(3, "counter", "line"), bt.DC(3)], [bt.SM("plate", "balloon", 5, 1, "leave"), o("warm", 1, 0), o("warm", 1, 1)],
             [o("warm", 2), bt.NC(11, 15, hide=[13]), bt.HU(100, window=[11, 20], hide=[13])], [o("warm", 3), bt.BAL(["leaf"], ["leaf"])]],
    "prereq": [[o("prereq", 0, show=["sides", "vertices"]), PB(["square", "triangle"])], [o("prereq", 1), PB(["hexagon", "square"])]],
    "ido": [[PB(["triangle"], outline="hexagon"), o("ido", 0), HALF], [PB(["square"]), o("ido", 1), EIGHTH]],
    "wedo": [[PB(["triangle", "square"]), o("wedo", 0), HALF], [bt.TG(), o("wedo", 1), HALF], [o("wedo", 2), PB(["triangle"]), QTR],
             [PB(["trapezoid"], outline="hexagon"), o("wedo", 3), HALF]],
    "youdo": [[PB(["triangle", "square"]), o("youdo", 0)], [o("youdo", 1), PB(["triangle", "triangle", "triangle"]), QTR],
              [o("youdo", 2), bt.GB([[[0, 0], [4, 0], [4, 2], [0, 2]], [[5, 0], [7, 0], [7, 4], [5, 4]]], size=8), QTR], [o("youdo", 3), PB(["triangle"]), HALF]],
    "exit": [[o("exit", 0), bt.GB([[[0, 0], [2, 0], [2, 4], [0, 4]]]), QTR]],
})
_sst(L, {
    "warm": [(bt.FG(3), bt.CM(3, "counter", "line")), (bt.SM("plate", "balloon", 5, 1, "leave"), o("warm", 1, 0)), (o("warm", 2), bt.NC(11, 15, hide=[13])), (o("warm", 3), o("warm", 3))],
    "prereq": [(PB(["square", "triangle"]), o("prereq", 0)), (PB(["hexagon", "square"]), o("prereq", 1))],
    "ido": [(PB(["triangle"], outline="hexagon"), o("ido", 0)), (PB(["square"]), o("ido", 1))],
    "wedo": [(PB(["triangle", "square"]), o("wedo", 0)), (bt.TG(), o("wedo", 1)), (PB(["triangle"]), o("wedo", 2)), (PB(["trapezoid"], outline="hexagon"), o("wedo", 3))],
    "youdo": [(PB(["triangle", "square"]), o("youdo", 0)), (PB(["triangle", "triangle", "triangle"]), o("youdo", 1)), (bt.GB([[[0, 0], [4, 0], [4, 2], [0, 2]]]), o("youdo", 2)), (PB(["triangle"]), o("youdo", 3))],
    "exit": [(bt.GB([[[0, 0], [2, 0], [2, 4], [0, 4]]]), o("exit", 0))],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Hold up the same number of fingers.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3', tool={'k': 'fingers', 'n': 3}),
        dict(mode='hold_up', card='fingers', prompt='Show how many balloons on your fingers.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4 balloons', tool={'k': 'tenframe', 'count': 5, 'frames': 1}),
        dict(mode='tap', card='number', prompt='Point to the number that comes next.', choices=[12, 13, 14], answer=13, correct_when='Points to or taps 13: 13', tool={'k': 'numbertrack', 'from': 11, 'to': 15, 'hide': [13]}),
        dict(mode='point', prompt='Point to the heavier one.', correct_when='Points to the brick (its side is down)', tool={'k': 'scale', 'mode': 'balance', 'left': ['leaf'], 'right': ['cube', 'cube', 'cube']}),
    ],
    "prereq": [
        dict(mode='point', prompt='Point to the square.', choices=['left', 'right'], answer='right', at='right', correct_when='Points to the square (on the right)', tool={'k': 'shapes2d', 'shapes': ['circle', 'triangle', 'square'], 'show': ['sides', 'vertices']}),
        dict(mode='point', prompt='Point to the same shape.', choices=['left', 'middle', 'right'], answer='middle', at='middle', correct_when='Points to the hexagon (in the middle)', tool={'k': 'shapes2d', 'shapes': ['hexagon', 'square', 'circle']}),
    ],
    "ido": [
        dict(mode='point', prompt='Point to the shape that fits.', correct_when='Points to the triangle, turned so its point is down. “I need to turn the shape to make it fit.”', tool={'k': 'patternblocks', 'pieces': ['triangle'], 'outline': 'hexagon'}),
        dict(mode='point', prompt='Point to show your answer.', correct_when='Points to the square, turned onto its corner. It is still a square.', tool={'k': 'patternblocks', 'pieces': ['square']}),
    ],
    "wedo": [
        dict(mode='point', prompt='Point to show your answer.', correct_when='Points to turn the triangle so its point is up', tool={'k': 'patternblocks', 'pieces': ['triangle', 'square']}),
        dict(mode='point', prompt='Point to show your answer.', correct_when='Points to turn the triangle so its straight up side is on the mast (a half turn); it fits the sail space', tool={'k': 'tangram'}),
        dict(mode='point', prompt='Point to my shape.', correct_when='Points to the triangle: “It is a triangle. It is turned.”', tool={'k': 'shapes2d', 'shapes': [{'name': 'triangle', 'rotate': 90}, 'triangle']}),
        dict(mode='point', prompt='Point to show your answer.', correct_when='Points to turn the red shape so its long side is at the top', tool={'k': 'patternblocks', 'pieces': ['trapezoid'], 'outline': 'hexagon'}),
    ],
    "youdo": [
        dict(mode='point', prompt='Point to the shape that fits the space.', correct_when='Points to the triangle (turn it to fit)', tool={'k': 'patternblocks', 'pieces': ['triangle', 'square']}),
        dict(mode='point', prompt='Point to the 3 triangles.', correct_when='Points to the 3 triangles (one points down, one points to the side, one points up)', tool={'k': 'shapes2d', 'shapes': [{'name': 'triangle', 'rotate': 180}, {'name': 'triangle', 'rotate': 90}, 'triangle']}),
        dict(mode='point', prompt='Point to the same shape.', choices=['left', 'middle', 'right'], answer='middle', at='middle', correct_when='Points to the tall rectangle (in the middle)', tool={'k': 'shapes2d', 'shapes': ['rectangle', {'name': 'rectangle', 'rotate': 90}]}),
        dict(mode='build', prompt='Use shape blocks to show the turned triangle in the space.', correct_when='Builds it: a triangle drawn with its point up, in the space at the top of the rocket', tool={'k': 'shapes2d', 'shapes': [{'name': 'triangle', 'rotate': 180}]}),
    ],
    "exit": [
        dict(mode='point', prompt='Point to the shape that fits the door.', correct_when='Points to the rectangle (turn it so it stands up)', tool={'k': 'shapes2d', 'shapes': ['rectangle', {'name': 'rectangle', 'rotate': 90}, 'circle', 'triangle']}),
    ],
})
