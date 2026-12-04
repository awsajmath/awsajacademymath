"""PK4 · Identify and name circles and triangles (Block 4 Step 1).
Sources: WRM Reception Autumn Block 4 (Light and dark) Step 1: the teaching slides ("This shape is a circle. I know
this shape is a circle because it is round."; "This shape is a triangle ... because it has 3 straight sides and 3
corners."; "Where can you see a circle? a triangle?" in a mouse picture and a sun picture; a class shape picture), the
step page (notes and guidance, key questions, sentence stems, adult-led activities: sorting circles and triangles, art
with circles and triangles, a feely bag, shape pictures) and its Guide D teaching guide. All pictures are redrawn."""
from defs._pk_b2 import (_gd, V, side, stack, one, choose, line_of, numcards, shp, corners, mouse, sun, boxshapes, trace,
                         drawbox, guide, WARM_GUIDE, attach, A)

PALE = "#fffdf7"

L = dict(
    id="PK_Identify_and_name_circles_and_triangles", warm_h=30, check_h=46,
    tools=["shapes2d", "counters"],
    grade="PK4",
    title="Identify and name circles and triangles",
    ican="I can find and name circles and triangles.",
    ccss="K.G.A.2",
    wrm="WRM Reception · Autumn Block 4 · Step 1",
    student_intro="In this lesson we will find and name circles and triangles.",
    warm4=[
        dict(q=f'<p>Count the ducks. Circle the number.</p>{V(stack(line_of("duck", 2, s=80, gap=30), numcards([1, 2, 3], w=60, h=70, fs=48, gap=20), gap=18))}',
             a="2", slide="Count the ducks. Circle the number.", strand="Numbers to 3", when="last week"),
        dict(q=f'<p>Circle the full bottle.</p>{V(side(A.container("bottle", 0.2, s=130), A.container("bottle", 0.95, s=130), A.container("bottle", 0.5, s=130), gap=40))}',
             a="the middle bottle", slide="Circle the full bottle.", strand="Capacity", when="last term"),
    ],
    prereq=[
        dict(q=f'Circle the 2 that are the same.{V(choose(["star", "ball", "star"], s=90, write=False))}', a="the 2 stars", slide="Circle the 2 that are the same."),
        dict(q=f'Touch and count the dots.{V(line_of("dot", 3, s=60, gap=40))}', a="3", slide="Touch and count the dots."),
    ],
    intro=dict(
        vocab=[("circle", "round, no corners"), ("triangle", "3 straight sides, 3 corners"), ("corner", "where 2 sides meet")],
        svg=side(shp("circle", 150), corners(150), gap=60),
        rule="A circle is round. A triangle has 3 straight sides and 3 corners.",
        stem="This shape is a ___. I know because ___.",
    ),
    ido=[
        dict(prompt="This shape is a circle.", svg=shp("circle", 240, "#7cc45a"),
             a="“This shape is a circle. I know because it is round.”",
             notes="Hold up a real circle. Run your finger around the edge: 'It is round. It has no corners.' Children draw a circle in the air. "
                   "All say: 'This shape is a circle. I know because it is round.'"),
        dict(prompt="This shape is a triangle.", svg=corners(240, "#8e5cc0"),
             a="“This shape is a triangle. I know because it has 3 straight sides and 3 corners.”",
             notes="Hold up a real triangle. Touch and count the corners: 1, 2, 3. Trace the straight sides: 1, 2, 3. "
                   "All say: 'This shape is a triangle. I know because it has 3 straight sides and 3 corners.'"),
    ],
    wedo=[
        dict(prompt="Find a circle in the mouse.", svg=mouse(),
             a="the ears and the nose are circles (and the eyes)",
             notes="ASK: 'Where can you see a circle?' A child points. Trace the round edge: 'It is round. It is a circle.' Count the circles together."),
        dict(prompt="Find a triangle in the mouse.", svg=mouse("#e8a317"),
             a="the face is a triangle (point down)",
             notes="ASK: 'Where can you see a triangle?' A child traces the face: '3 straight sides, 3 corners.' "
                   "SAY: 'The point is down. It is still a triangle.'"),
        dict(prompt="Find the circle in the sun.", svg=sun(),
             a="the middle of the sun is a circle; the rays are triangles",
             notes="ASK: 'Where can you see a circle?' Then 'Where can you see triangles?' Children count the triangles with you. "
                   "Then make a class shape picture with paper circles and triangles."),
        dict(prompt="Feel in the bag. Find a triangle.", svg=side(A.feely(200), shp("triangle", 140), shp("circle", 120), gap=40),
             a="a triangle: “I can feel 3 corners.”",
             notes="Put circles and triangles in a feely bag. A child feels without looking. ASK: 'Is it a circle or a triangle? How do you know?' "
                   "Student: 'It has 3 corners. It is a triangle.'"),
    ],
    youdo=[
        dict(stars=1, wide=True, prompt="Circle the triangles.", svg=boxshapes([("triangle", None, 0), ("circle", None, 0), ("triangle", "#9ecbe8", 180), ("circle", "#f6b8d0", 0)], s=100, gap=24),
             a="the 1st and 3rd shapes (the triangles)"),
        dict(stars=1, prompt="Trace the circle.", svg=trace("circle", 220),
             a="the circle traced"),
        dict(stars=2, wide=True, prompt="Color the circles.", svg=side(shp("circle", 110, PALE), shp("triangle", 120, PALE), shp("circle", 80, PALE), shp("tri_right", 110, PALE), shp("circle", 130, PALE), gap=28),
             a="the 3 circles colored (1st, 3rd, 5th)"),
        dict(stars=3, prompt="Draw a triangle.", svg=drawbox(320, 220),
             a="a triangle with 3 straight sides and 3 corners"),
    ],
    exit=[
        dict(wide=True, prompt="Find the triangle. Say how you know.", svg=side(shp("circle", 160), shp("triangle", 170, "#7cc45a", 180), shp("circle", 120, "#ffd84a"), gap=50), work="",
             a="the middle shape: “It has 3 straight sides and 3 corners.”"),
    ],
)
L["sheet_skip"] = ["learn", "ido", "wedo"]

L["guide_src"] = "White Rose Teaching Guide (Guide D) · Reception · Autumn · Block 4 · Step 1 · Identify and name circles and triangles"
L["guide_url"] = "https://drive.google.com/file/d/1sZv1yFDUUHGdzTMh1BsFhV5STnhE4EoL/view"
L["guide"] = guide(
    one_line="A circle is a flat shape that is round. A triangle is a flat shape with 3 straight sides and 3 corners. Children say: “This shape is a ___. I know because ___.”",
    dnm="name the shape by what it has (round; 3 straight sides and 3 corners), not by its color or size.",
    model="Real flat shape tiles to hold, trace and count; then shapes hidden in pictures (a mouse, a sun).",
    avoid="Squares and other shapes as names to learn (accept them as “not a triangle”). 3D shapes.",
    rotate="numbers to 3, capacity",
    check=["Find 2 that are the same.", "Touch and count to 3."],
    gate="if a child cannot touch and count to 3, they cannot count corners: count 3 objects first.",
    words=["<b>circle</b> = round, no corners", "<b>triangle</b> = 3 straight sides, 3 corners", "<b>corner</b> = where 2 sides meet"],
    tw=["“What do you notice about this shape?”", "“Is it round, or does it have corners?”", "“How do you know?”"],
    routine="Hold it, trace it, count the corners, name it, say why.",
    ido_route=["Circle: trace the round edge.", "Triangle: count 3 corners and 3 straight sides."],
    ido_watch=["<b>Names by color or size:</b> “Feel the edge. Is it round, or does it have corners?”"],
    wedo="Find circles and a triangle in a mouse picture and a sun picture, then a feely bag.",
    wedo_watch=["<b>Any pointy shape is a triangle:</b> “Touch and count the sides. A triangle has just 3.”"],
    youdo="Read each prompt aloud. Shape tiles on the tables to hold and match. Check every child's first ★ problem.",
    skip="Protect: circle the triangles. Leave the drawing (★★★) until naming is secure.",
    exit_items=["Child finds the triangle (also from a feely bag) and says: “It has 3 straight sides and 3 corners.”", "Child points to a circle: “It is round. No corners.”"],
    showcall="Show a triangle with the point down. “Is this a triangle? How do you know?”",
    sheet="Page 1: warm-up and check. Page 2: You Do and the exit ticket with the teacher. Learn, I Do and We Do are on the slides only.",
    stems="“This shape is a ___.” “I know this shape is a ___ because ___.”",
    support="Hold a real tile and run a finger around its edge before naming it.",
    resources="WRM Reception Autumn Block 4 Step 1 slides and adult-led ideas (sorting, Kandinsky-style art, a feely bag, shape pictures). "
              "Get ready: circle and triangle tiles in different sizes and colors, a feely bag, paper shapes for a class picture.",
)
L["warm_guide"] = WARM_GUIDE
L["learn_guide"] = _gd(intro="In this lesson we will find and name circles and triangles.",
                       point="A circle is round. A triangle has 3 straight sides and 3 corners.",
                       ell="Pre-teach 3 words: circle (draw it in the air), triangle (3 fingers), corner (touch the point).",
                       student="“This shape is a ___. I know because ___.” Rehearse: choral, partner, on your own.",
                       tier2="Real tiles to hold and trace.")
S = lambda *names: [{"k": "shapes2d", "shapes": list(names), "show": ["sides", "vertices"]}]
attach(L, {
    "prereq": [
        _gd(intro="Look at the pictures. Find 2 that are the same.", steps=["Look at each picture.", "Find 2 that match.", "Circle them."],
            point="Same means they look alike in every way: same shape. The 2 stars match.", ell="Frame: “These are the same.”", tier2="Match real objects first.",
            watch="Circling the ball. Response: “Is it the same shape as the star? Does it have points?”", say="“Which 2 are the same? How do you know?”"),
        _gd(intro="Here are some dots. Touch and count.", steps=["Touch each dot.", "Count: 1, 2, 3.", "Say: “3.”"],
            tools=[{"k": "counters", "n": 3, "color": "red"}], point="Count to 3, one touch each. We will count corners the same way.", ell="Count together: 1, 2, 3.",
            tier2="Touch each dot with a finger.", watch="Counting a dot twice. Response: “One touch, one number.”",
            stuck="Gate: if a child cannot count to 3, count 3 objects before counting corners.", say="“How many dots? How do you know?”"),
    ],
    "ido": [
        _gd(intro="Look at this shape. It is a circle.", steps=["Trace the edge with a finger.", "Say: “It is round.”", "Say: “This shape is a circle.”"],
            tools=S("circle"), point="A circle is flat and round all the way, with no corners.", say="“What do you notice? How do you know it is a circle?”",
            student="“This shape is a circle. I know because it is round.”", ell="Draw a circle in the air as you say “round”.",
            tier2="Hold a real circle and trace it.", watch="Saying “ball”. Response: “A ball is round too, but solid. This is flat. It is a circle.”"),
        _gd(intro="Look at this shape. It is a triangle.", steps=["Touch the corners: 1, 2, 3.", "Trace the sides: 1, 2, 3.", "Say: “This shape is a triangle.”"],
            tools=S("triangle"), point="A triangle has 3 straight sides and 3 corners. That is how we know it.", say="“How many corners? How many sides? So what shape is it?”",
            student="“I know because it has 3 straight sides and 3 corners.”", ell="Accept “pointy”, then recast: “Yes, the points are corners.”",
            tier2="Put a sticker on each corner.", watch="Counting a corner twice. Response: “Start at the top. Touch each corner once.”"),
    ],
    "wedo": [
        _gd(intro="Look at the mouse. Where is a circle?", steps=["Look at the mouse.", "Find a round shape.", "Say: “This shape is a circle.”"],
            tools=S("circle", "triangle"), point="Find circles in a picture: look for parts that are round with no corners.", say="“Where can you see a circle? How do you know?”",
            student="“The ear is a circle.”", ell="Point and say: “circle.”", tier2="Lay a real circle on the picture.",
            watch="Pointing to the face. Response: “Does it have corners? A circle has none.”"),
        _gd(intro="Look at the mouse. Where is a triangle?", steps=["Find a shape with corners.", "Count the corners: 3.", "Say: “This shape is a triangle.”"],
            tools=S("triangle"), point="A triangle can point down. It still has 3 sides and 3 corners, so it is still a triangle.", say="“Is it still a triangle? How do you know?”",
            student="“It has 3 corners. It is a triangle.”", ell="Frame: “This shape is a ___.”", tier2="Turn a real triangle upside down.",
            watch="Saying it is not a triangle (point down). Response: “Count the corners. Still 3. Turning does not change it.”"),
        _gd(intro="Look at the sun. Where is the circle?", steps=["Find the round shape.", "Find the shapes with 3 corners.", "Say what each shape is."],
            tools=S("circle", "triangle"), point="Circles and triangles together: the middle is round (a circle); the rays have 3 corners (triangles).", say="“Where can you see triangles? How do you know?”",
            student="“The middle is a circle. These are triangles.”", ell="Point and name each one.", tier2="Cover all but one shape.",
            watch="Calling the rays circles. Response: “Is it round? Count the corners: 3. A triangle.”"),
        _gd(intro="Feel in the bag. Find a triangle.", steps=["Feel a shape. Do not look.", "Feel for corners.", "Say: “It has 3 corners. It is a triangle.”"],
            tools=S("circle", "triangle"), point="We can know a shape by touch: 3 corners means a triangle; round means a circle.", say="“What can you feel? How do you know?”",
            student="“I can feel 3 corners. It is a triangle.”", ell="Frame: “I can feel ___.”", tier2="Only 2 shapes in the bag.",
            watch="Guessing. Response: “Feel the edge. Corners or round? Count the corners.”"),
    ],
    "youdo": [
        _gd(intro="Look at the shapes. Which ones are triangles?", steps=["Look at each shape.", "Count the corners.", "Circle the shapes with 3 corners."],
            tools=S("triangle", "circle"), point="A triangle has 3 corners, whatever its color or turn.", ell="Frame: “This shape is a triangle.”", tier2="Match real tiles to the pictures.",
            tell="“A triangle can point up or down.”", watch="Missing the upside-down triangle. Response: “Count its corners: 3. It is a triangle, turned.”"),
        _gd(intro="Trace the circle.", steps=["Start at the green dot.", "Go around and around.", "Stop at the dot."],
            tools=S("circle"), point="A circle is round all the way: trace it with no corners.", ell="Say “round” as you trace.", tier2="Trace in the air first.",
            tell="“Stay on the dots.”", watch="Making corners. Response: “A circle has no corners. Go slowly around.”"),
        _gd(intro="Look at the shapes. Which ones are circles?", steps=["Look at each shape.", "Is it round?", "Color the circles."],
            tools=S("circle", "triangle"), point="★★ A circle can be any size: big or small, round is a circle.", ell="Frame: “This shape is a circle.”", tier2="Match real circles first.",
            tell="“Big or small, round is a circle.”", watch="Coloring only the big circle. Response: “Is the small one round too? Then it is a circle.”"),
        _gd(intro="Draw a triangle.", steps=["Draw 1 straight side.", "Draw 2 more straight sides.", "Check: 3 corners."],
            tools=S("triangle"), point="★★★ A triangle needs 3 straight sides that join at 3 corners.", ell="Frame: “My triangle has 3 corners.”", tier2="Join 3 dots drawn for the child.",
            tell="“3 straight sides.”", watch="Drawing curved sides. Response: “Make the sides straight, so it has corners.”", reveals="Knows a triangle has 3 sides. Skip if overloaded."),
    ],
    "exit": [
        _gd(intro="Look at the shapes. Find the triangle.", steps=["Point to the triangle.", "Say: “It has 3 straight sides and 3 corners.”", "Point to a circle: “It is round.”"],
            tools=S("triangle", "circle"), point="Name a shape and say why, from its sides and corners.", reveals="Finds the triangle and names a property. Note who names by color.",
            ell="Frame: “I know because ___.”", tier2="Allow a real tile.",
            watch="Saying “the green one”. Note it; do not correct during the exit ticket."),
    ],
})

# ---------- 4-box warm-up, 2x2, easy to hard (Tim, 24 Nov: PK uses 4 boxes like other grades) ----------
from defs import _pk_w4 as w
_E = L["warm4"]
w.w4(L, [w.nextnum([1, 2]), _E[1], _E[0], w.heavy("dog", "feather", "left", when="last month")])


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


_SH = lambda *names: {"k": "shapes2d", "shapes": list(names), "show": ["sides", "vertices"]}
_add26(L, {
    "prereq": [
        _S(["Put 2 real stars and 1 ball on the table.", "Hold each one next to a star.", "Put the 2 that look the same together."], ["Point to each picture.", "Find the 2 with points. Circle them."],
           "“These 2 are the same. They are both stars.”", [{"k": "objects", "items": [{"kind": "star", "n": 2}, {"kind": "ball", "n": 1}]}]),
        _S(["Put 3 counters in a line.", "Touch and move each one: 1, 2, 3."], ["Put a counter on each dot.", "Count the counters: 1, 2, 3."],
           "“One touch, one number. The last number is 3.”", [{"k": "counters", "n": 3, "color": "red"}, {"k": "dotcards", "n": 3, "layout": "line"}]),
    ],
    "ido": [
        _S(["Hold a real circle tile.", "Run a finger all the way around.", "Feel: no corners."], ["Trace the circle in the picture.", "Draw a circle in the air."],
           "“It is round. It has no corners. It is a circle.”", [_SH("circle")]),
        _S(["Hold a real triangle tile.", "Touch each corner: 1, 2, 3.", "Run a finger along each side: 1, 2, 3."], ["Put a dot on each corner in the picture.", "Count the dots: 3."],
           "“3 straight sides, 3 corners. It is a triangle.”", [_SH("triangle")]),
    ],
    "wedo": [
        _S(["Lay a paper circle on the mouse's ear.", "Does it fit? Trace the round edge."], ["Point to each round part of the mouse.", "Say “circle” each time."],
           "“The ear is round. It is a circle.”", [_SH("circle")]),
        _S(["Lay a paper triangle on the mouse's face.", "Turn it so the point is down.", "Count its corners: 3."], ["Put a dot on each corner of the face.", "Count the dots: 3."],
           "“3 corners, point down. It is still a triangle.”", [{"k": "shapes2d", "shapes": [{"name": "triangle", "rotate": 180}], "show": ["sides", "vertices"]}]),
        _S(["Put a paper circle and paper triangles on the sun.", "Name each one as you place it."], ["Trace the middle of the sun: round.", "Count the corners of 1 ray: 3."],
           "“The middle is a circle. Each ray is a triangle.”", [_SH("circle", "triangle")]),
        _S(["Put 1 circle and 1 triangle in a bag.", "Feel one. Feel for corners.", "Take it out and check."], ["Show a circle and a triangle.", "Point: round, or 3 corners?"],
           "“I can feel 3 corners. It is a triangle.”", [_SH("circle", "triangle")]),
    ],
    "youdo": [
        _S(["Match a triangle tile to each picture.", "Turn the tile to fit the upside-down one.", "Count its corners: 3."], ["Put a dot on each corner.", "Circle the shapes with 3 dots."],
           "“3 corners: a triangle, even upside down.”", [_SH("triangle", "circle"), {"k": "shapes2d", "shapes": [{"name": "triangle", "rotate": 180}], "show": ["sides", "vertices"]}]),
        _S(["Trace around a real circle tile on paper.", "Go slowly, no corners."], ["Trace the dotted circle with a finger first.", "Then trace it with a crayon."],
           "“Round and round. No corners.”", [_SH("circle")]),
        _S(["Put circle tiles of 3 sizes on the pictures.", "Round ones fit. Triangles do not."], ["Point to each shape: round or corners?", "Color the round ones."],
           "“Big or small, round is a circle.”", [_SH("circle", "triangle")]),
        _S(["Make a triangle with 3 straws.", "Join the ends: 3 corners."], ["Draw 3 dots.", "Join the dots with 3 straight lines."],
           "“3 straight sides join at 3 corners.”", [_SH("triangle")]),
    ],
    "exit": [
        _S(["Hold a triangle tile.", "Touch and count the corners: 3."], ["Point to each shape.", "Count the corners. Find 3."],
           "“It has 3 straight sides and 3 corners.”", [_SH("triangle", "circle")]),
    ],
})

L["warm4_guides"] = [
    _gd26(intro="In this box we find the next number.", steps=["Read the cards: 1, 2.", "Say the next number.", "Say: “3.”"],
          point="Counting goes up by 1 each time: after 2 comes 3.", ell="Frame: “After 2 comes 3.”", tier2="Step along a floor number track.",
          watch="Saying 2 again. Response: “Say it with me: 1, 2 ... what comes next?”",
          tools=[{"k": "numcards", "from": 1, "to": 3, "hide": [3]}],
          support=_S(["Lay number cards 1 and 2 in a line.", "Step on each one. Step to the next: 3."], ["Point to 1, then 2.", "Say the next number."],
                     "“1, 2, 3. The next number is 3.”", [{"k": "numbertrack", "from": 1, "to": 5, "hide": [3]}])),
    _gd26(intro="In this box we find the full bottle.", steps=["Look at the 3 bottles.", "Find the one filled to the top.", "Circle it."],
          point="Full means filled to the top. No more water fits.", ell="Frame: “This bottle is full.”", tier2="Fill a real bottle with water.",
          watch="Circling the half-full bottle. Response: “Is the water at the top?”",
          tools=[{"k": "jug", "scale": False, "jugs": [0.2, 0.95, 0.5]}],
          support=_S(["Pour water into a real bottle up to the top.", "Can more fit? No. It is full."], ["Point to the water in each bottle.", "Circle the one with water at the top."],
                     "“The water is at the top. It is full.”", [{"k": "jug", "scale": False, "jugs": [0.2, 0.95, 0.5]}])),
    _gd26(intro="In this box we count the ducks.", steps=["Touch each duck: 1, 2.", "Say the last number: 2.", "Circle 2."],
          point="The last number we say tells how many.", ell="Frame: “There are 2 ducks.”", tier2="Put a counter on each duck.",
          watch="Circling 3. Response: “Touch and count again. What did you say last?”",
          tools=[{"k": "counters", "n": 2, "color": "yellow"}, {"k": "numcards", "from": 1, "to": 3}],
          support=_S(["Put a counter on each duck.", "Move them and count: 1, 2."], ["Point to each duck and count.", "Circle the number you said last."],
                     "“1, 2. There are 2 ducks.”", [{"k": "counters", "n": 2, "color": "yellow"}])),
    _gd26(intro="In this box we find the heavier one.", steps=["Look at the balance.", "Find the side that is down.", "Circle the dog."],
          point="The heavier thing pushes its side of the balance down.", ell="Frame: “The dog is heavier.”", tier2="Hold a toy and a feather in your hands.",
          watch="Circling the feather because it is up. Response: “Which side went down? Down is heavier.”",
          tools=[{"k": "scale", "mode": "balance", "left": ["teddy"], "right": ["leaf"]}],
          support=_S(["Hold a toy dog in one hand and a feather in the other.", "Which hand goes down?"], ["Point to the low side of the balance.", "Circle what is on it."],
                     "“The dog side is down. The dog is heavier.”", [{"k": "scale", "mode": "balance", "left": ["teddy"], "right": ["leaf"]}])),
]


# ---- best tools (Tim, 27 Nov; handoff/team/BESTTOOLS.md): 2-3 ranked tools per problem, then the support card's
# concrete and visual tools. Circles and triangles: shapes2d with sides and corners to tap (built), pattern-block
# triangles to fit and turn, and geoboard (planned: stretch a band round 3 pegs, 3 sides and 3 corners).
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
import defs._bestpkb as bt  # noqa: E402
o = lambda s, i, j=0, **k: bt.own(L, s, i, j, **k)
c = lambda s, i, j=0, **k: bt.card(L, s, i, j, **k)
TRI = bt.GB([[[0, 0], [4, 0], [2, 3]]], show=["sides"])
PBT = bt.PB(["triangle", "triangle"])
CIR = bt.S3("cylinder", show=["faces2d"])
_sb(L, {
    "warm": [[o("warm", 0), bt.NT(1, 5, hide=[3])], [o("warm", 1), bt.JG(1, 0)],
             [bt.CM(2, "duck", "line"), o("warm", 2, 0), o("warm", 2, 1)], [o("warm", 3), bt.BAL(["leaf"], ["leaf"])]],
    "prereq": [[c("prereq", 0), bt.VE(["has points"], ["star", "star", "ball"])], [bt.CM(3, "counter", "line"), bt.DC(3, "line"), bt.CT(3)]],
    "ido": [[o("ido", 0), CIR], [o("ido", 1), PBT, TRI]],
    "wedo": [[o("wedo", 0), CIR], [bt.S2({"name": "triangle", "rotate": 180}, show=["sides", "vertices"]), PBT, TRI],
             [o("wedo", 2), PBT], [o("wedo", 3), PBT, TRI]],
    "youdo": [[o("youdo", 0), PBT, TRI], [o("youdo", 1), CIR], [o("youdo", 2), CIR], [o("youdo", 3), TRI, PBT]],
    "exit": [[o("exit", 0), PBT, TRI]],
})
_sst(L, {
    "warm": [(o("warm", 0), bt.NT(1, 5, hide=[3])), (o("warm", 1), o("warm", 1)), (bt.CT(2, color="yellow"), bt.CM(2, "duck", "line")), (o("warm", 3), o("warm", 3))],
    "prereq": [(c("prereq", 0), bt.VE(["has points"], ["star", "star", "ball"])), (bt.CT(3), bt.DC(3, "line"))],
    "ido": [(CIR, o("ido", 0)), (PBT, o("ido", 1))],
    "wedo": [(CIR, o("wedo", 0)), (PBT, bt.S2({"name": "triangle", "rotate": 180}, show=["sides", "vertices"])), (PBT, o("wedo", 2)), (PBT, o("wedo", 3))],
    "youdo": [(PBT, o("youdo", 0)), (CIR, o("youdo", 1)), (CIR, o("youdo", 2)), (TRI, o("youdo", 3))],
    "exit": [(PBT, o("exit", 0))],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='tap', card='number', prompt='Point to the number that comes next.', choices=[2, 3, 4], answer=3, correct_when='Points to or taps 3: 3', tool={'k': 'numcards', 'from': 1, 'to': 3, 'hide': [3]}),
        dict(mode='point', prompt='Point to the full bottle.', choices=['left', 'middle', 'right'], answer='middle', at='middle', correct_when='Points to the middle bottle', tool={'k': 'jug', 'scale': False, 'jugs': [0.2, 0.95, 0.5]}),
        dict(mode='tap', card='number', prompt='Point to the number that shows how many ducks.', choices=[1, 2, 3], answer=2, correct_when='Points to or taps 2: 2', tool={'k': 'countmat', 'n': 2, 'kind': 'duck', 'layout': 'line'}),
        dict(mode='point', prompt='Point to the heavier one.', correct_when='Points to the dog (its side is down)', tool={'k': 'scale', 'mode': 'balance', 'left': ['teddy'], 'right': ['leaf']}),
    ],
    "prereq": [
        dict(mode='point', prompt='Point to the 2 that are the same.', correct_when='Points to the 2 stars', tool={'k': 'objects', 'items': [{'kind': 'star', 'n': 2}, {'kind': 'ball', 'n': 1}]}),
        dict(mode='point', prompt='Point to and count the dots.', correct_when='Points to 3', tool={'k': 'countmat', 'n': 3, 'kind': 'counter', 'layout': 'line'}),
    ],
    "ido": [
        dict(mode='say', prompt='This shape is a circle.', frame='This shape is a circle. I know because it is ___.', correct_when='Points to it and says it (or points while the adult says it): “This shape is a circle. I know because it is round.”', tool={'k': 'shapes2d', 'shapes': ['circle'], 'show': ['sides', 'vertices']}),
        dict(mode='say', prompt='This shape is a triangle.', frame='This shape is a triangle. I know because it has 3 straight sides and ___ corners.', correct_when='Points to it and says it (or points while the adult says it): “This shape is a triangle. I know because it has 3 straight sides and 3 corners.”', tool={'k': 'shapes2d', 'shapes': ['triangle'], 'show': ['sides', 'vertices']}),
    ],
    "wedo": [
        dict(mode='point', prompt='Point to a circle in the mouse.', correct_when='Points to the ears and the nose are circles (and the eyes)', tool={'k': 'shapes2d', 'shapes': ['circle', 'triangle'], 'show': ['sides', 'vertices']}),
        dict(mode='point', prompt='Point to a triangle in the mouse.', correct_when='Points to the face is a triangle (point down)', tool={'k': 'shapes2d', 'shapes': [{'name': 'triangle', 'rotate': 180}], 'show': ['sides', 'vertices']}),
        dict(mode='point', prompt='Point to the circle in the sun.', choices=['left', 'middle', 'right'], answer='middle', at='middle', correct_when='Points to the middle of the sun is a circle; the rays are triangles', tool={'k': 'shapes2d', 'shapes': ['circle', 'triangle'], 'show': ['sides', 'vertices']}),
        dict(mode='point', prompt='Point to a triangle.', correct_when='Points to a triangle: “I can feel 3 corners.”', tool={'k': 'shapes2d', 'shapes': ['circle', 'triangle'], 'show': ['sides', 'vertices']}),
    ],
    "youdo": [
        dict(mode='point', prompt='Point to the triangles.', answer=3, at=3, correct_when='Points to the 1st and 3rd shapes (the triangles)', tool={'k': 'shapes2d', 'shapes': ['triangle', 'circle'], 'show': ['sides', 'vertices']}),
        dict(mode='point', prompt='Point to show your answer.', correct_when='Points to the circle traced', tool={'k': 'shapes2d', 'shapes': ['circle'], 'show': ['sides', 'vertices']}),
        dict(mode='point', prompt='Point to the circles.', correct_when='Points to the 3 circles colored (1st, 3rd, 5th)', tool={'k': 'shapes2d', 'shapes': ['circle', 'triangle'], 'show': ['sides', 'vertices']}),
        dict(mode='build', prompt='Put a counter.', correct_when='Builds it: a triangle with 3 straight sides and 3 corners', tool={'k': 'shapes2d', 'shapes': ['triangle'], 'show': ['sides', 'vertices']}),
    ],
    "exit": [
        dict(mode='point', prompt='Point to the triangle.', choices=['left', 'middle', 'right'], answer='middle', at='middle', correct_when='Points to the middle shape: “It has 3 straight sides and 3 corners.”', tool={'k': 'shapes2d', 'shapes': ['triangle', 'circle'], 'show': ['sides', 'vertices']}),
    ],
})
