"""PK4 · Rotate shapes (WRM Reception Summer Block 3 Step 2).
Sources: the teaching slides (complete the picture by matching and rotating the shapes: a big triangle and a dog
made of pattern blocks, "We need to rotate this shape to make it fit"; copy a bird with pattern blocks; Your turn:
match pattern blocks into a colored, then an outline-only, flower template), the step page (Find my shape,
number-shape outlines, visualize a 3-D model) and its Guide D teaching guide. All pictures are redrawn."""
from lessons import _gd
from defs._pk_a import frame, side, stack, balance
from defs._pk_b8 import (V, P, C, draw, shp, opts, grid2, pic, house, rocket, boat, rect, tri_up, tri_dn, trap, trap_dn, hexa, H3,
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
    warm_domains=["Subtraction", "Mass"],
    prereq=[
        dict(q=f'Circle the square.{V(opts(shp("circle", 90), shp("tri", 96), shp("square", 86)))}', a="the square (on the right)", slide="Circle the square."),
        dict(q=f'Circle the same shape.{V(stack(frame(shp("hex", 100), pad=10, fill="#fff7d6"), opts(shp("square", 80), shp("hex", 90), shp("circle", 84)), gap=24))}',
             a="the hexagon (in the middle)", slide="Circle the same shape."),
    ],
    intro=dict(
        vocab=[("turn", "spin it round"), ("fit", "it goes in the space"), ("match", "the same shape")],
        svg=side(shp("tri", 100), turn_arrow(60), shp("tri", 100, rot=180), gap=26),
        rule="A turned shape is still the same shape. We turn it to make it fit.",
        stem="I need to turn the shape to make it fit.",
    ),
    ido=[
        dict(prompt="Which shape fits the space? Turn it to make it fit.", svg=side(pic(big_tri(), u=120), loose(shp("tri", 100)), gap=50),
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
        dict(prompt="Which way must the sail go? Turn it to make it fit.", svg=side(pic(boat_gap(), u=80), loose(draw([P([(1.6, 0.1), (1.6, 1.8), (2.7, 1.8)], YEL, 180)], u=80)), gap=50),
             a="turn the triangle until its long side faces the mast; it fits the sail space",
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
        dict(stars=3, prompt="Turn the triangle. Draw it in the space.", svg=side(pic(rocket(top=False) + [P([(0.5, 1.0), (1.5, 1.0), (1.0, 0.0)], ORG, kind="gap")], u=80), loose(draw([P([(0.5, 1.0), (1.5, 1.0), (1.0, 0.0)], ORG, 180)], u=80)), gap=40, write=True),
             a="a triangle drawn with its point up, in the space at the top of the rocket"),
    ],
    exit=[
        dict(wide=True, prompt="Circle the shape that fits the door.", svg=side(pic(door_gap(), u=80), opts(draw([P(rect(0, 0, 1.35, 0.6), "#7a4a24")], u=80), shp("circle", 80), shp("tri", 86), write=False), gap=40, write=True), work="",
             a="the rectangle (turn it so it stands up); then the child names a turned triangle: “It is a triangle. It is turned.”"),
    ],
)
L["sheet_skip"] = ["learn", "ido", "wedo"]
L["student_intro"] = "In this lesson we will turn shapes to make them fit."
L["warm4"] = [
    W4("5 balloons. 1 pops. Count the balloons left.", crossed("balloon", 5, 1, s=80, gap=20, per=3), "4 balloons", "5 balloons. 1 pops. Count the balloons left.", "Subtraction", "last week"),
    W4("Circle the <b>heavier</b> one.", balance("sweet", "brick", heavy="right"), "the brick (its side is down)", "Circle the heavier one.", "Mass", "last term"),
]
L["warm"] = [dict(low=L["warm4"][0], high=L["warm4"][1])]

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
    words=["<b>turn</b> = spin it round", "<b>fit</b> = it goes in the space", "<b>match</b> = the same shape"],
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
L["warm_guide"] = _gd(**WARM_GUIDE, tier2="Read every box aloud. Act out 5 balloons with 5 children; 1 sits down. Hold a sweet and a brick in your hands.")
L["learn_guide"] = _gd(intro="In this part we learn 3 words: turn, fit, match.",
                       point="A turned shape is still the same shape.",
                       ell="Pre-teach with actions: turn (spin a block), fit (push it into the space), match (hold 2 the same side by side).",
                       student="“I need to turn the shape to make it fit.” Rehearse: choral, partner, on your own, with a turning gesture.",
                       tier2="Every child holds a triangle block and turns it while saying “turn”.")
attach(L,
    prereq=[
        _gd(intro="We find the square.", steps=["Look at each shape.", "Find 4 sides, all the same.", "Circle the square."], tools=S(shapes=["circle", "triangle", "square"]),
            point="Names a square the usual way up.", say="“Point to the square.”", ell="Frame: “This is a square.”", tier2="Match a real square tile.",
            watch="Circling the triangle. Response: “Count the corners: 1, 2, 3, 4?”"),
        _gd(intro="We find the same shape.", steps=["Look at the shape in the yellow box.", "Find one that matches.", "Circle it."], tools=S(shapes=["hexagon", "square", "circle"]),
            point="Matches a shape.", say="“Which one is the same?”", ell="Frame: “It is the same shape.”", tier2="Lay a real hexagon block on each picture.",
            watch="Circling the circle (round). Response: “Count the sides. Does it match?”",
            stuck="Gate: if a child cannot match the usual way up, go back to Step 1 before turning."),
    ],
    ido=[
        _gd(intro="We find a shape to fit the space in the big triangle.",
            steps=["Look at the space.", "Try the triangle: it does not fit.", "Turn it: point down.", "Say: “I need to turn the shape to make it fit.”"],
            tools=S(shapes=["triangle", {"name": "triangle", "rotate": 180}]),
            point="Turn a piece to fit a space.", say="“Will it fit? Try it. Turn it.”", student="“I need to turn the shape to make it fit.”",
            ell="Turning gesture with the word “turn”.", tier2="Real pattern blocks on a printed big triangle.",
            watch="Forcing the piece without turning. Response: “Turn it a little. Does it fit now?”"),
        _gd(intro="We turn a square to fit the kite.",
            steps=["Hold the square flat.", "Try it: it does not fit.", "Turn it onto its corner.", "Count the sides: still 4."],
            tools=S(shapes=["square", {"name": "square", "rotate": 45}]),
            point="A turned square is still a square.", say="“Is it still a square?”", student="“It is a square. It is turned.”",
            ell="Frame: “It is a ___. It is turned.”", tier2="Count the sides with a finger before and after the turn.",
            watch="Calling it a diamond. Response: “It is a square. I only turned it.”"),
    ],
    wedo=[
        _gd(intro="We turn the roof to make it fit.", steps=["Look at the triangle: point down.", "Try it on the house.", "Turn it: point up.", "Say the stem."],
            tools=S(shapes=[{"name": "triangle", "rotate": 180}]),
            point="Turn a triangle to fit a roof.", say="“Which way must it go?”", student="“I need to turn the shape to make it fit.”",
            ell="Point up, point down with your hand.", tier2="Hold the child's hand and turn together.",
            watch="Flipping it over instead of turning. Response: “Keep it flat on the table. Spin it.”"),
        _gd(intro="We turn the sail to make it fit.", steps=["Look at the space for the sail.", "Hold the triangle.", "Turn it a little at a time.", "Stop when it fits."],
            tools=S(shapes=[{"name": "right triangle", "rotate": 180}]),
            point="Some shapes need a bigger turn.", say="“How did you make it fit?”", student="“I turned it.”",
            ell="Frame: “I turned it.”", tier2="Mark the long side of the sail and the piece with the same color.",
            watch="Giving up. Response: “Turn it again. Check.”"),
        _gd(intro="We find my shape. It is turned.", steps=["Look at my shape.", "Find the same shape.", "Turn the tile back to check."],
            tools=S(shapes=[{"name": "triangle", "rotate": 90}, "triangle"]),
            point="Match a shape that is turned.", say="“Find the shape that matches mine.”", student="“It is a triangle. It is turned.”",
            ell="Frame: “It is a ___. It is turned.”", tier2="Give the child the same real tile to turn.",
            watch="Choosing the square. Response: “Count the corners on my shape.”"),
        _gd(intro="We turn the red shape to make the bottom of the boat.", steps=["Look at the space: the long side is at the top.", "Look at the red shape.", "Turn it.", "Fit it."],
            tools=S(shapes=["trapezoid", {"name": "trapezoid", "rotate": 180}]),
            point="Look at the space to know which way to turn.", say="“Which side goes at the top?”", student="“The long side.”",
            ell="Show long and short with your hands.", tier2="Put the block on the template; child only turns it.",
            watch="Picking a different shape. Response: “Look at the gap. Which edges match?”"),
    ],
    youdo=[
        _gd(intro="In this problem we find the shape that fits the space.", steps=["Look at the space.", "Count its sides: 3.", "Circle the triangle."],
            tools=S(shapes=["hexagon", "triangle"]),
            point="Choose the shape; it fits when turned.", ell="Frame: “The triangle fits. I turn it.”", tier2="Try a real triangle block on the picture.",
            tell="“It may need a turn.”", watch="Circling the square. Response: “Count the sides of the space.”"),
        _gd(intro="In this problem we find the 3 triangles. Some are turned.", steps=["Look at each shape.", "Count the sides.", "Circle each shape with 3 sides."],
            tools=S(shapes=[{"name": "triangle", "rotate": 180}, {"name": "triangle", "rotate": 90}, "triangle"]),
            point="A turned triangle is still a triangle.", ell="Frame: “It is a triangle. It is turned.”", tier2="Turn a real triangle to match each one.",
            tell="“Turned shapes count too.”", watch="Circling only the triangle that points up. Response: “Count its sides: 3. It is a triangle.”"),
        _gd(intro="In this problem we find the same shape. It is turned.", steps=["Look at the shape in the yellow box.", "Turn it in your head.", "Circle the one that matches."],
            tools=S(shapes=["rectangle", {"name": "rectangle", "rotate": 90}]),
            point="★★ Match a shape that is turned.", ell="Frame: “It is a rectangle. It is turned.”", tier2="Turn a paper rectangle.",
            tell="“It stands up now.”", watch="Circling the square. Response: “Is it long? Look at the sides.”"),
        _gd(intro="In this problem we turn the triangle and draw it.", steps=["Look at the space: point up.", "Turn the triangle in your head.", "Draw it in the space."],
            tools=S(shapes=[{"name": "triangle", "rotate": 180}]),
            point="★★★ Picture the turn and draw it.", ell="Frame: “I turned it. Point up.”", tier2="Turn a real triangle on the picture, then trace it.",
            tell="“Draw on the dashed lines.”", watch="Drawing the point down. Response: “Look at the space. Where is the point?”",
            reveals="Can picture a turn in the head."),
    ],
    exit=[
        _gd(intro="The door is missing. Which shape fits?",
            steps=["Look at the space: tall.", "Circle the shape that fits.", "Say how it must turn.", "Then name a turned triangle."],
            tools=S(shapes=["rectangle", {"name": "rectangle", "rotate": 90}, {"name": "triangle", "rotate": 90}]),
            point="Turn a shape to fit; know a turned shape by name.", reveals="Chooses the rectangle and turns it to stand up; says “It is a triangle. It is turned.”",
            ell="Frame: “I need to turn the shape to make it fit.”", tier2="Let the child turn a real block.",
            watch="Choosing by color only. Note it; do not correct during the exit ticket."),
    ])
