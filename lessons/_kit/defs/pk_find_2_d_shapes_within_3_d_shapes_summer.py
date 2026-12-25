"""PK4 · Find 2-D shapes within 3-D shapes (WRM Reception Summer Block 3 Step 8).
The same title as Spring Block 1 Step 2 (PK B12 S2, week 24), so this lesson has its own id and slug so both can live
on the site. Sources: the teaching slides (Ahmed has chosen a shape in the feely bag; use her clues: my shape has
square faces: a cube; the faces are all rectangles: a rectangular prism; it has 2 circle faces and a curved surface: a cylinder;
Your turn: a feely bag of 3-D shapes, say what you can feel with 2-D shape words), the step page (print and trace the
faces) and its Guide D teaching guide. All pictures are redrawn."""
from lessons import _gd
from defs._pk_a import frame, side, stack
from defs._pk_b8 import (set_warm, V, P, draw, shp, opts, grid2, solid, feely, speech, paint_print, arrow, drawbox, attach, guide,
                         C_SQ, C_TRI, C_CIR, BLU, RED)

S3 = lambda **k: [{"k": "shapes3d", **k}]
FACE = "#4f97dd"


def clue(lines):
    """the feely bag with a speech bubble clue."""
    return side(feely(170), speech("", w=max(280, 15 * max(len(t) for t in lines)), fs=26, lines=lines), gap=10, valign="bottom")


def printed(kind, face, col="blue"):
    """a 3-D shape, an arrow, then the paint print its face leaves."""
    return side(solid(kind, 140, col), arrow(), paint_print(face, 110, FACE), gap=30)


L = dict(
    id="PK_Find_2_D_shapes_within_3_D_shapes_summer", slug="pk-find-2-d-shapes-within-3-d-shapes-summer", warm_h=30, check_h=46,
    tools=["shapes3d", "shapes2d", "tenframe"],
    grade="PK4",
    title="Find 2-D shapes within 3-D shapes",
    ican="I can find flat shapes on 3-D shapes.",
    ccss="K.G.A.3, K.G.B.4",
    wrm="WRM Reception · Summer Block 3 · Step 8",
    prereq=[
        dict(q=f'Circle the cube.{V(opts(solid("cylinder", 90, "green"), solid("cube", 90), solid("cone", 90, "orange")))}', a="the cube (in the middle)", slide="Circle the cube."),
        dict(q=f'Circle the square.{V(opts(shp("circle", 84), shp("tri", 90), shp("square", 80)))}', a="the square (on the right)", slide="Circle the square."),
    ],
    intro=dict(
        vocab=[("face", "a flat part of a 3-D shape"), ("flat", "not round, not bumpy"), ("3-D shape", "a shape you can hold")],
        svg=printed("cube", "square"),
        rule="The flat faces of a 3-D shape are 2-D shapes.",
        stem="I know it is a ___ because it has ___ faces.",
    ),
    ido=[
        dict(prompt="Ahmed has a shape in the feely bag. Use the clue. What is it?", svg=side(clue(["My shape has", "square faces."]), solid("cube", 150), gap=50),
             a="a cube. “I know it is a cube because it has square faces.”",
             notes="Put a cube in the feely bag. Read the clue. SAY: 'Square faces. Which 3-D shape has square faces?' Take the cube out. "
                   "Run a finger over one face: 'This face is flat. It is a square.' All say: 'I know it is a cube because it has square faces.'"),
        dict(prompt="Here is a new clue. What is the shape?", svg=side(clue(["The faces are", "all rectangles."]), solid("cuboid", 170, "orange"), gap=50),
             a="a rectangular prism. “I know it is a rectangular prism because the faces are rectangles.”",
             notes="Read the clue. Children feel inside the bag. Take out the rectangular prism (a box). Trace one face on paper: a rectangle. "
                   "All say: 'I know it is a rectangular prism because it has rectangle faces.'"),
    ],
    wedo=[
        dict(prompt="Use the clue. What is the shape?", svg=stack(clue(["It has 2 circle faces.", "It has a curved surface."]), opts(solid("cube", 100), solid("cylinder", 100, "green"), solid("pyramid", 110, "orange")), gap=20),
             a="a cylinder (a can)",
             notes="Read the clue. Partners feel a can. ASK: 'Where are the circle faces?' (top and bottom) 'Where is it curved?' "
                   "All say: 'I know it is a cylinder because it has 2 circle faces.'"),
        dict(prompt="Print with the cube. What shape is the print?", svg=printed("cube", "square"),
             a="a square",
             notes="Press a cube face into paint, then onto paper. Lift it. ASK: 'What shape did it print?' (a square) "
                   "SAY: 'The face of the cube is a square.' Children print and trace their own."),
        dict(prompt="Print with the cone. What shape is the print?", svg=printed("cone", "circle", "orange"),
             a="a circle",
             notes="Press the flat end of a cone into paint and print. ASK: 'What shape?' (a circle) ASK: 'Can we print the pointed end?' "
                   "Try it: only a dot. 'The flat face is the circle.'"),
        dict(prompt="Which print goes with each shape?", svg=stack(side(solid("cylinder", 120, "green"), solid("cuboid", 150, "orange"), gap=80), side(paint_print("rect", 100, FACE), paint_print("circle", 80, FACE), gap=80), gap=30),
             a="the can (cylinder) prints a circle; the box (rectangular prism) prints a rectangle",
             notes="Children print with a can and a box. ASK: 'Which print came from the can? From the box?' "
                   "A child draws a line from each 3-D shape to its print. Frame: 'I can see a circle in the can.'"),
    ],
    youdo=[
        dict(stars=1, prompt="Circle the face of the cube.", svg=stack(solid("cube", 130), opts(shp("circle", 74), shp("square", 70, FACE), shp("tri", 80)), gap=24),
             a="the square"),
        dict(stars=1, prompt="Circle the face of the can.", svg=stack(solid("cylinder", 130, "green"), opts(shp("square", 70), shp("tri", 80), shp("circle", 74, FACE)), gap=24),
             a="the circle"),
        dict(stars=2, prompt="Circle the 3-D shape with triangle faces.", svg=grid2([solid("cube", 100), solid("cylinder", 100, "green"), solid("pyramid", 110, "orange")]),
             a="the pyramid"),
        dict(stars=3, prompt="Draw the shape the box prints.", svg=stack(solid("cuboid", 150, "orange"), drawbox(240, 150), gap=20, write=True), a="a rectangle"),
    ],
    exit=[
        dict(wide=True, prompt="Find the flat face of the cone. Circle its shape.", svg=side(solid("cone", 150, "orange"), opts(shp("square", 80), shp("tri", 90), shp("circle", 84, FACE), write=False), gap=50, write=True), work="",
             a="the circle; then “It is a cone because it has a circle face.”"),
    ],
)
L["sheet_skip"] = ["learn", "ido", "wedo"]
L["student_intro"] = "In this lesson we will find flat 2-D shapes on the faces of 3-D shapes."

L["guide_src"] = "White Rose Teaching Guide (Guide D) · Reception · Summer · Block 3 · Step 8 · Find 2-D shapes within 3-D shapes"
L["guide_url"] = "https://drive.google.com/file/d/1jeks-4AFKdcI0oizdEQ3bXy_7mjUD6m5/view"
L["guide"] = guide(
    one_line="A 3-D shape has flat faces, and each face is a 2-D shape. Children name a 3-D shape by its faces: “I know it is a ___ because it has ___ faces.”",
    dnm="a face is a 2-D shape: the cube's face is a square, not a “cube”.",
    model="Real 3-D objects (a box, a can, a cube, a cone) handled, then printed or traced flat onto paper.",
    avoid="Counting faces, edges or vertices. Testing 3-D names. Pictures only: children must feel real objects.",
    warm="",
    check=["Point to the cube.", "Point to the square."],
    gate="if a child cannot name square, circle, rectangle and triangle, sort 2-D tiles first; face names depend on them.",
    words=["<b>face</b> = a flat part of a 3-D shape", "<b>flat</b> = not round, not bumpy", "<b>3-D shape</b> = a shape you can hold"],
    tw=["“Where can you see a circle?”", "“How do you know it is that shape?”", "“Feel inside: what flat faces can you feel?”"],
    resources="A feely bag, real 3-D shapes and objects (cube, box, can, cone, pyramid), paint trays and paper for printing, 2-D shape tiles to match.",
    ido_route=["Feely bag clue: square faces, a cube.", "Clue: rectangle faces, a rectangular prism.", "Feel and trace one face each time."],
    ido_watch=["<b>Calls a face a “cube”:</b> “The 3-D shape is a cube. Its face is flat. What 2-D shape?”"],
    wedo="Clue for a cylinder, print with a cube and a cone, then match a can and a box to their prints.",
    wedo_watch=["<b>Feels round but cannot name the face:</b> trace the flat end on paper: “What shape did you draw?”"],
    youdo="Read each prompt aloud. Real 3-D shapes and 2-D tiles on the tables: children hold the object and match a tile to a face.",
    skip="Protect: find a face and name its 2-D shape. Leave the drawing (★★★) for later.",
    exit_items=["“Feel this object. What flat shape is on its face?” (names the 2-D face, for example a circle)", "“It is a ___ because it has ___ faces.” (links the 3-D shape to its faces)"],
    show_call="Hold up a box and a can: “Which flat shapes can you see on each? How do you know?”",
    stems="“I can see a circle in the can.” “I can see a square on the cube.” “I know it is a ___ because it has ___ faces.”",
    support="Feel it, print it, match a 2-D tile to the print, say it.")
attach(L,
    prereq=[
        _gd(intro="We find the cube.", steps=["Look at each 3-D shape.", "Find square faces.", "Circle the cube."], tools=S3(shapes=["cylinder", "cube", "cone"]),
            point="A cube is solid with flat square faces, so it does not roll.", say="“Point to the cube. How do you know?”", ell="Frame: “This is a cube.”", tier2="Hold a real cube.",
            watch="Circling the cylinder. Response: “Is it round? It rolls. A cube has flat faces.”"),
        _gd(intro="We find the square.", steps=["Look at each shape.", "Find 4 sides, all the same.", "Circle the square."], tools=[{"k": "shapes2d", "shapes": ["circle", "triangle", "square"]}],
            point="A square is flat with 4 sides the same and 4 corners.", say="“Point to the square. How do you know?”", ell="Frame: “This is a square.”", tier2="Match a real tile.",
            watch="Circling the triangle. Response: “Count the corners: 3. A square has 4.”",
            stuck="Gate: if 2-D names are not secure, sort 2-D tiles first."),
    ],
    ido=[
        _gd(intro="We use the clue to find the shape in the bag.", steps=["Read the clue: square faces.", "Feel the shapes in the bag.", "Take out the cube.", "Touch a face: a square."],
            tools=S3(shape="cube", show=["faces2d"]),
            point="A cube has square faces, so the clue “square faces” tells us it is a cube.", say="“Which 3-D shape has square faces? How do you know?”", student="“I know it is a cube because it has square faces.”",
            ell="Touch a face and say “face”.", tier2="Give a cube and a ball to choose from.",
            watch="Saying the face is a cube. Response: “The face is flat, one side of the cube. It is a square.”"),
        _gd(intro="We use a new clue.", steps=["Read the clue: rectangle faces.", "Find the box shape.", "Trace one face.", "Say the stem."],
            tools=S3(shape="cuboid", show=["faces2d"]),
            point="A rectangular prism has rectangle faces: long and short sides.", say="“What shape did you trace? So which 3-D shape is it? Why?”", student="“I know it is a rectangular prism because it has rectangle faces.”",
            ell="Show long and short with your hands.", tier2="Trace around the face with a crayon.",
            watch="Calling it a square. Response: “Find the long sides. Long and short sides make a rectangle.”"),
    ],
    wedo=[
        _gd(intro="We use the clue for a curved shape.", steps=["Read: 2 circle faces.", "Find the top and the bottom.", "Feel the curved side.", "Say: a cylinder."],
            tools=S3(shape="cylinder", show=["faces2d"]),
            point="A cylinder has 2 flat circle faces, one at each end, and a curved side.", say="“Where are the circle faces? How many?”", student="“I can see a circle in the can.”",
            ell="Frame: “I can see a ___ in the ___.”", tier2="Hold a real can.",
            watch="Missing the second face. Response: “Turn it over. Is there another circle at this end?”"),
        _gd(intro="We print with a cube.", steps=["Press a face into the paint.", "Press it on the paper.", "Lift it.", "Name the print: a square."],
            tools=S3(shape="cube", show=["faces2d"]),
            point="The print shows the face that touched the paper: a cube prints a square.", say="“What shape did it print? Why a square?”", student="“The face is a square.”",
            ell="Frame: “The face is a ___.”", tier2="Trace around the face instead of paint.",
            watch="Smudged print. Response: “Press flat, lift straight up, so we see the true face.”"),
        _gd(intro="We print with a cone.", steps=["Press the flat end into the paint.", "Print it.", "Name it: a circle.", "Try the point: a dot."],
            tools=S3(shape="cone", show=["faces2d"]),
            point="A cone has 1 flat circle face. The pointed end is curved, so it does not print.", say="“Can we print the pointed end? Why not?”", student="“The flat face is a circle.”",
            ell="Point to the flat end, then the point.", tier2="Trace the flat end.",
            watch="Saying triangle (the side view). Response: “The print is the flat face. Look at the print. Is it round?”"),
        _gd(intro="We match each 3-D shape to its print.", steps=["Look at the can and the box.", "Look at the prints.", "Match the can to the circle.", "Match the box to the rectangle."],
            tools=S3(shapes=["cylinder", "cuboid"], show=["faces2d"]),
            point="Each 3-D shape prints its flat face: the can prints a circle; the box prints a rectangle.", say="“Which print came from the can? How do you know?”", student="“The can made the circle.”",
            ell="Frame: “The ___ made the ___.”", tier2="Print with the real objects.",
            watch="Matching by color. Response: “Color does not tell us. Look at the shape of the print.”"),
    ],
    youdo=[
        _gd(intro="In this problem we find the face of the cube.", steps=["Look at the cube.", "Find a flat face.", "Circle the square."],
            tools=S3(shape="cube", show=["faces2d"]),
            point="A cube's face is a square: 4 sides the same.", ell="Frame: “The face is a square.”", tier2="Print with a real cube first.",
            tell="“Look at one flat face.”", watch="Circling the triangle. Response: “Count the corners of the face: 4.”"),
        _gd(intro="In this problem we find the face of the can.", steps=["Look at the can.", "Find the flat top.", "Circle the circle."],
            tools=S3(shape="cylinder", show=["faces2d"]),
            point="A can is a cylinder, so its flat face is a circle.", ell="Frame: “I can see a circle in the can.”", tier2="Trace around a real can.",
            tell="“Look at the top.”", watch="Circling the square (the side looks straight). Response: “The side is curved, not a face. Is the top round?”"),
        _gd(intro="In this problem we find the 3-D shape with triangle faces.", steps=["Look at each 3-D shape.", "Find triangle faces.", "Circle the pyramid."],
            tools=S3(shapes=["cube", "cylinder", "square pyramid"], show=["faces2d"]),
            point="★★ A pyramid has triangle faces: each face has 3 sides.", ell="Frame: “It has triangle faces.”", tier2="Hold a real pyramid.",
            tell="“Find 3 sides on a face.”", watch="Circling the cube. Response: “Count the corners of one face: 4. We want 3.”"),
        _gd(intro="In this problem we draw the shape the box prints.", steps=["Look at the box.", "Think: a face is flat.", "Draw a rectangle."],
            tools=S3(shape="cuboid", show=["faces2d"]),
            point="★★★ Picture the flat face: a box is a rectangular prism, so it prints a rectangle.", ell="Frame: “I drew a rectangle.”", tier2="Trace around a real box.",
            tell="“Draw one face.”", watch="Drawing the whole box. Response: “Just the flat face. Press it in paint in your head.”",
            reveals="Sees the 2-D face of a 3-D shape."),
    ],
    exit=[
        _gd(intro="Feel the cone. What shape is its flat face?",
            steps=["Feel the flat end.", "Circle the shape of the face.", "Say: “It is a cone because it has a circle face.”"],
            tools=S3(shape="cone", show=["faces2d"]),
            point="Name a 2-D face and link the 3-D shape to its faces.", reveals="Circles the circle and says the stem.",
            ell="Frame: “It is a ___ because it has ___ faces.”", tier2="Allow a real cone to feel.",
            watch="Circles the triangle (the side view of a cone), or calls the face a cone. Note it; do not correct during the exit ticket."),
    ])
set_warm(L, "find2d")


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


_3 = lambda *k: {"k": "shapes3d", "shapes": list(k), "show": ["faces2d"]}
_2 = lambda *k: {"k": "shapes2d", "shapes": list(k), "show": ["sides"]}
_add26(L, {
    "prereq": [
        _S(["Give a real can, a cube and a cone.", "Feel each one for flat square faces.", "Hold up the cube."], ["Point to each shape.", "Find the one with all square faces. Circle it."],
           "“All its faces are squares: a cube.”", [_3("cylinder", "cube", "cone")]),
        _S(["Give a circle, a triangle and a square card.", "Run a finger along each side and count.", "The square has 4 sides, all the same."], ["Point to each shape.", "Count the sides. Circle the one with 4."],
           "“4 sides, all the same: a square.”", [_2("circle", "triangle", "square")]),
    ],
    "ido": [
        _S(["Put a cube and a can in a feely bag.", "Feel for flat square faces.", "Take out the cube. Press a face in dough: a square."], ["Draw around a cube face on paper.", "Look: a square."],
           "“Square faces, so it is a cube.”", [_3("cube"), _2("square")]),
        _S(["Put a box (rectangular prism) and a cube in the feely bag.", "Feel for long flat faces.", "Take out the box. Draw around a face: a rectangle."], ["Trace the long sides, then the short sides of a face.", "It is a rectangle."],
           "“Rectangle faces, so it is a rectangular prism.”", [_3("cuboid", "cube"), _2("rectangle")]),
    ],
    "wedo": [
        _S(["Give a real can. Touch the top and the bottom: 2 flat circles.", "Roll it: the side is curved."], ["Point to the cube, the can and the pyramid.", "Find 2 circle faces: the can."],
           "“2 circle faces and a curved side: a cylinder.”", [_3("cube", "cylinder", "square pyramid"), _2("circle")]),
        _S(["Press a cube face in paint or dough.", "Lift it and look at the mark."], ["Draw around a cube face.", "Count the sides: 4, all the same."],
           "“The flat face prints a square.”", [_3("cube"), _2("square")]),
        _S(["Press the flat end of a cone in dough: a circle.", "Press the point: just a dot."], ["Draw around the bottom of a cone.", "Look: a circle."],
           "“Only the flat face prints a shape: a circle.”", [_3("cone"), _2("circle")]),
        _S(["Press a can and a box in dough.", "Put each one next to its mark."], ["Point to the can, then the circle print.", "Point to the box, then the rectangle print."],
           "“The can prints a circle. The box prints a rectangle.”", [_3("cylinder", "cuboid"), _2("circle", "rectangle")]),
    ],
    "youdo": [
        _S(["Press a real cube in dough.", "Lay circle, square and triangle cards by the mark. Which is the same?"], ["Count the sides of a cube face: 4.", "Circle the square."],
           "“A cube face is a square.”", [_3("cube"), _2("circle", "square", "triangle")]),
        _S(["Press the top of a real can in dough.", "Lay the shape cards by the mark. Which is the same?"], ["Trace the top of the can: round, no corners.", "Circle the circle."],
           "“The flat top of a can is a circle.”", [_3("cylinder"), _2("square", "triangle", "circle")]),
        _S(["Give a cube, a can and a pyramid.", "Feel each face. Find the pointy triangle faces."], ["Point to each 3-D shape.", "Find the triangle faces. Circle the pyramid."],
           "“The pyramid has triangle faces.”", [_3("cube", "cylinder", "square pyramid"), _2("triangle")]),
        _S(["Press a real box in dough.", "Look at the mark: long and short sides."], ["Draw around a face of a box.", "Then draw a rectangle in the box."],
           "“The box has rectangle faces, so it prints a rectangle.”", [_3("cuboid"), _2("rectangle")]),
    ],
    "exit": [
        _S(["Feel a real cone. Find the flat end.", "Press it in dough: a circle."], ["Point to the bottom of the cone.", "Circle the circle."],
           "“The flat face of a cone is a circle.”", [_3("cone"), _2("square", "triangle", "circle")]),
    ],
})

L["warm4_guides"] = [
    _gd(intro="In this box we count the counters.", steps=["Touch each counter.", "Say one number for each.", "The last number is how many: 9."],
        point="The last number we say tells how many: 9.", ell="Frame: “There are 9 counters.”", tier2="Count the empty box too: 1 more makes 10.",
        watch="Counting the empty box. Response: “Count only the counters.”", tools=[{"k": "tenframe", "count": 9}],
        support=_S(["Put 9 counters in a real ten frame.", "Touch and count: 1 to 9.", "1 box is empty."], ["Cross off each counter as you count.", "Say the last number."],
                   "“9 counters: 1 less than a full ten frame.”", [{"k": "tenframe", "count": 9}, {"k": "fingers", "n": 9}])),
    _gd(intro="In this box we take away and count what is left.", steps=["Count all the apples: 7.", "Cover the 3 crossed apples.", "Count the apples left: 4."],
        point="When some are eaten we take them away. We count only the ones left.", ell="Frame: “4 apples are left.”", tier2="Act it out with 7 real counters.",
        watch="Counting all 7. Response: “The crossed ones are eaten. Count only the ones left.”",
        tools=[{"k": "counters", "n": 7, "color": "red"}, {"k": "numbertrack", "from": 1, "to": 10, "marker": 7}],
        support=_S(["Put out 7 counters.", "Take 3 away.", "Count the ones left: 4."], ["Point to each apple not crossed.", "Count them: 1, 2, 3, 4."],
                   "“7 apples, 3 eaten, 4 left.”", [{"k": "counters", "n": 7, "color": "red"}, {"k": "fingers", "n": 7}])),
    _gd(intro="In this box we find the sock with no partner.", steps=["Match the socks in pairs.", "Find the one left over.", "Circle the orange sock."],
        point="Pairs are 2 the same. The sock left over has no partner.", ell="Frame: “This sock has no partner.”", tier2="Match real socks in pairs.",
        watch="Circling a sock in a pair. Response: “Does it have a partner the same color?”", tools=[{"k": "objects", "items": [{"kind": "sock", "n": 2, "color": "red"}, {"kind": "sock", "n": 2, "color": "blue"}, {"kind": "sock", "n": 2, "color": "green"}, {"kind": "sock", "n": 1, "color": "orange"}]}],
        support=_S(["Lay real socks on the table.", "Put 2 the same together.", "The one left over has no partner."], ["Draw a line between 2 socks the same.", "Circle the sock with no line."],
                   "“2 the same make a pair. This one is left over.”", [{"k": "objects", "items": [{"kind": "sock", "n": 2, "color": "red"}, {"kind": "sock", "n": 2, "color": "blue"}, {"kind": "sock", "n": 2, "color": "green"}, {"kind": "sock", "n": 1, "color": "orange"}]}])),
    _gd(intro="In this box we find the shorter ribbon.", steps=["Look at the 2 ribbons.", "The ends start together.", "Circle the one that stops first: shorter."],
        point="Line up the ends. The one that stops first is shorter.", ell="Frame: “The purple ribbon is shorter.” Hands close together for short.",
        tier2="Lay 2 real ribbons side by side, ends together.", watch="Circling the longer ribbon. Response: “Which one stops first?”",
        tools=[{"k": "unitmeasure", "mode": "length", "items": [{"name": "green", "len": 8, "color": "green"}, {"name": "purple", "len": 4, "color": "purple"}]}],
        support=_S(["Lay 2 real ribbons side by side.", "Line up the ends.", "Point to the one that stops first."], ["Put a finger at the start of both ribbons.", "Slide along. Which ends first?"],
                   "“Ends together. The one that stops first is shorter.”", [{"k": "unitmeasure", "mode": "length", "items": [{"name": "green", "len": 8, "color": "green"}, {"name": "purple", "len": 4, "color": "purple"}]}])),
]


# ---- best tools (Tim, 27 Nov; handoff/team/BESTTOOLS.md): 2-3 ranked tools per problem, then the support card's
# concrete and visual tools. 2-D in 3-D: shapes3d with its flat faces drawn beside it (the print a face makes), the 2-D
# shape to name, and nets (planned: unfold the box, every face laid flat).
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
import defs._bestpkb as bt  # noqa: E402
o = lambda s, i, j=0, **k: bt.own(L, s, i, j, **k)
F = lambda *s: bt.S3(*s, show=["faces2d"])
S = lambda *s: bt.S2(*s, show=["sides"])
_sb(L, {
    "warm": [[bt.TF(9), bt.CM(9, "counter", "line"), bt.FG(9)],
             [bt.SM("plate", "apple", 7, 3, "leave"), bt.CT(7), bt.NT(1, 10, marker=7)],
             [o("warm", 2), bt.CT(7, rows=2)],
             [o("warm", 3), bt.ML(8, 4, "ribbon", mode="lengths")]],
    "prereq": [[F("cylinder", "cube", "cone"), bt.NETS("cube")], [S("circle", "triangle", "square"), bt.PB(["triangle", "square"])]],
    "ido": [[F("cube"), S("square"), bt.NETS("cube")], [F("cuboid", "cube"), S("rectangle"), bt.NETS("cuboid")]],
    "wedo": [[F("cylinder"), S("circle"), F("cube", "cylinder", "square pyramid")], [F("cube"), S("square")],
             [F("cone"), S("circle")], [F("cylinder", "cuboid"), S("circle", "rectangle")]],
    "youdo": [[F("cube"), S("circle", "square", "triangle")], [F("cylinder"), S("square", "triangle", "circle")],
              [F("cube", "cylinder", "square pyramid"), S("triangle"), bt.NETS("square pyramid")], [F("cuboid"), S("rectangle")]],
    "exit": [[F("cone"), S("square", "triangle", "circle")]],
})
_sst(L, {
    "warm": [(bt.TF(9), bt.FG(9)), (bt.CT(7), bt.SM("plate", "apple", 7, 3, "leave")), (o("warm", 2), bt.CT(7, rows=2)), (o("warm", 3), bt.ML(8, 4, "ribbon", mode="lengths"))],
    "prereq": [(F("cylinder", "cube", "cone"), bt.NETS("cube")), (bt.PB(["triangle", "square"]), S("circle", "triangle", "square"))],
    "ido": [(F("cube"), S("square")), (F("cuboid", "cube"), S("rectangle"))],
    "wedo": [(F("cylinder"), S("circle")), (F("cube"), S("square")), (F("cone"), S("circle")), (F("cylinder", "cuboid"), S("circle", "rectangle"))],
    "youdo": [(F("cube"), S("circle", "square", "triangle")), (F("cylinder"), S("square", "triangle", "circle")), (F("cube", "cylinder", "square pyramid"), S("triangle")), (F("cuboid"), S("rectangle"))],
    "exit": [(F("cone"), S("square", "triangle", "circle"))],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show how many counters on your fingers.', choices=[8, 9, 10], answer=9, correct_when='Shows 9 (fingers or the 9 card): 9', tool={'k': 'tenframe', 'count': 9}),
        dict(mode='hold_up', card='fingers', prompt='Show how many apples on your fingers.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4 apples', tool={'k': 'counters', 'n': 7, 'color': 'red'}),
        dict(mode='point', prompt='Point to the sock with no partner.', correct_when='Points to the orange sock', tool={'k': 'objects', 'items': [{'kind': 'sock', 'n': 2, 'color': 'red'}, {'kind': 'sock', 'n': 2, 'color': 'blue'}, {'kind': 'sock', 'n': 2, 'color': 'green'}, {'kind': 'sock', 'n': 1, 'color': 'orange'}]}),
        dict(mode='point', prompt='Point to the shorter ribbon.', choices=['top', 'bottom'], answer='bottom', at='bottom', correct_when='Points to the purple ribbon (at the bottom)', tool={'k': 'unitmeasure', 'mode': 'length', 'items': [{'name': 'green', 'len': 8, 'color': 'green'}, {'name': 'purple', 'len': 4, 'color': 'purple'}]}),
    ],
    "prereq": [
        dict(mode='point', prompt='Point to the cube.', choices=['left', 'middle', 'right'], answer='middle', at='middle', correct_when='Points to the cube (in the middle)', tool={'k': 'shapes3d', 'shapes': ['cylinder', 'cube', 'cone'], 'show': ['faces2d']}),
        dict(mode='point', prompt='Point to the square.', choices=['left', 'right'], answer='right', at='right', correct_when='Points to the square (on the right)', tool={'k': 'shapes2d', 'shapes': ['circle', 'triangle', 'square'], 'show': ['sides']}),
    ],
    "ido": [
        dict(mode='say', prompt='What is it?', frame='I know it is a cube because it has square ___.', correct_when='Says it (or points while the adult says it): a cube. “I know it is a cube because it has square faces.”', tool={'k': 'shapes3d', 'shapes': ['cube'], 'show': ['faces2d']}),
        dict(mode='say', prompt='What is the shape?', frame='I know it is a rectangular prism because the faces are ___.', correct_when='Says it (or points while the adult says it): a rectangular prism. “I know it is a rectangular prism because the faces are rectangles.”', tool={'k': 'shapes3d', 'shapes': ['cuboid', 'cube'], 'show': ['faces2d']}),
    ],
    "wedo": [
        dict(mode='say', prompt='What is the shape?', frame='It is ___.', correct_when='Says it (or points while the adult says it): a cylinder (a can)', tool={'k': 'shapes3d', 'shapes': ['cylinder'], 'show': ['faces2d']}),
        dict(mode='say', prompt='What shape is the print?', frame='It is ___.', correct_when='Says it (or points while the adult says it): a square', tool={'k': 'shapes3d', 'shapes': ['cube'], 'show': ['faces2d']}),
        dict(mode='say', prompt='What shape is the print?', frame='It is ___.', correct_when='Says it (or points while the adult says it): a circle', tool={'k': 'shapes3d', 'shapes': ['cone'], 'show': ['faces2d']}),
        dict(mode='point', prompt='Point to the print that goes with each shape.', correct_when='Points to the can (cylinder) prints a circle; the box (rectangular prism) prints a rectangle', tool={'k': 'shapes3d', 'shapes': ['cylinder', 'cuboid'], 'show': ['faces2d']}),
    ],
    "youdo": [
        dict(mode='point', prompt='Point to the face of the cube.', correct_when='Points to the square', tool={'k': 'shapes3d', 'shapes': ['cube'], 'show': ['faces2d']}),
        dict(mode='point', prompt='Point to the face of the can.', correct_when='Points to the circle', tool={'k': 'shapes3d', 'shapes': ['cylinder'], 'show': ['faces2d']}),
        dict(mode='point', prompt='Point to the 3-D shape with triangle faces.', correct_when='Points to the pyramid', tool={'k': 'shapes3d', 'shapes': ['cube', 'cylinder', 'square pyramid'], 'show': ['faces2d']}),
        dict(mode='build', prompt='Use solid shapes to show the shape the box prints.', correct_when='Builds it: a rectangle', tool={'k': 'shapes3d', 'shapes': ['cuboid'], 'show': ['faces2d']}),
    ],
    "exit": [
        dict(mode='point', prompt='Point to its shape.', correct_when='Points to the circle; then “It is a cone because it has a circle face.”', tool={'k': 'shapes3d', 'shapes': ['cone'], 'show': ['faces2d']}),
    ],
})
