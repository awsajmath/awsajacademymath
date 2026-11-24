"""PK4 · Find 2-D shapes within 3-D shapes (WRM Reception Summer Block 3 Step 8).
The same title as Spring Block 1 Step 2 (PK B12 S2, week 24), so this lesson has its own id and slug so both can live
on the site. Sources: the teaching slides (Alex has chosen a shape in the feely bag; use her clues: my shape has
square faces: a cube; the faces are all rectangles: a cuboid; it has 2 circle faces and a curved surface: a cylinder;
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
        dict(prompt="Alex has a shape in the feely bag. Use the clue. What is it?", svg=side(clue(["My shape has", "square faces."]), solid("cube", 150), gap=50),
             a="a cube. “I know it is a cube because it has square faces.”",
             notes="Put a cube in the feely bag. Read the clue. SAY: 'Square faces. Which 3-D shape has square faces?' Take the cube out. "
                   "Run a finger over one face: 'This face is flat. It is a square.' All say: 'I know it is a cube because it has square faces.'"),
        dict(prompt="Here is a new clue. What is the shape?", svg=side(clue(["The faces are", "all rectangles."]), solid("cuboid", 170, "orange"), gap=50),
             a="a cuboid. “I know it is a cuboid because the faces are rectangles.”",
             notes="Read the clue. Children feel inside the bag. Take out the cuboid (a box). Trace one face on paper: a rectangle. "
                   "All say: 'I know it is a cuboid because it has rectangle faces.'"),
    ],
    wedo=[
        dict(prompt="Use the clue. What is the shape?", svg=stack(clue(["It has 2 circle faces.", "It has a curved surface."]), opts(solid("cube", 100), solid("cylinder", 100, "green"), solid("pyramid", 110, "orange")), gap=20),
             a="a cylinder (a tin)",
             notes="Read the clue. Partners feel a tin. ASK: 'Where are the circle faces?' (top and bottom) 'Where is it curved?' "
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
             a="the tin (cylinder) prints a circle; the box (cuboid) prints a rectangle",
             notes="Children print with a tin and a box. ASK: 'Which print came from the tin? From the box?' "
                   "A child draws a line from each 3-D shape to its print. Frame: 'I can see a circle in the tin.'"),
    ],
    youdo=[
        dict(stars=1, prompt="Circle the face of the cube.", svg=stack(solid("cube", 130), opts(shp("circle", 74), shp("square", 70, FACE), shp("tri", 80)), gap=24),
             a="the square"),
        dict(stars=1, prompt="Circle the face of the tin.", svg=stack(solid("cylinder", 130, "green"), opts(shp("square", 70), shp("tri", 80), shp("circle", 74, FACE)), gap=24),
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
    model="Real 3-D objects (a box, a tin, a cube, a cone) handled, then printed or traced flat onto paper.",
    avoid="Counting faces, edges or vertices. Testing 3-D names. Pictures only: children must feel real objects.",
    warm="",
    check=["Point to the cube.", "Point to the square."],
    gate="if a child cannot name square, circle, rectangle and triangle, sort 2-D tiles first; face names depend on them.",
    words=["<b>face</b> = a flat part of a 3-D shape", "<b>flat</b> = not round, not bumpy", "<b>3-D shape</b> = a shape you can hold"],
    tw=["“Where can you see a circle?”", "“How do you know it is that shape?”", "“Feel inside: what flat faces can you feel?”"],
    resources="A feely bag, real 3-D shapes and objects (cube, box, tin, cone, pyramid), paint trays and paper for printing, 2-D shape tiles to match.",
    ido_route=["Feely bag clue: square faces, a cube.", "Clue: rectangle faces, a cuboid.", "Feel and trace one face each time."],
    ido_watch=["<b>Calls a face a “cube”:</b> “The 3-D shape is a cube. Its face is flat. What 2-D shape?”"],
    wedo="Clue for a cylinder, print with a cube and a cone, then match a tin and a box to their prints.",
    wedo_watch=["<b>Feels round but cannot name the face:</b> trace the flat end on paper: “What shape did you draw?”"],
    youdo="Read each prompt aloud. Real 3-D shapes and 2-D tiles on the tables: children hold the object and match a tile to a face.",
    skip="Protect: find a face and name its 2-D shape. Leave the drawing (★★★) for later.",
    exit_items=["“Feel this object. What flat shape is on its face?” (names the 2-D face, for example a circle)", "“It is a ___ because it has ___ faces.” (links the 3-D shape to its faces)"],
    show_call="Hold up a box and a tin: “Which flat shapes can you see on each? How do you know?”",
    stems="“I can see a circle in the tin.” “I can see a square on the cube.” “I know it is a ___ because it has ___ faces.”",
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
            point="A cuboid has rectangle faces: long and short sides.", say="“What shape did you trace? So which 3-D shape is it? Why?”", student="“I know it is a cuboid because it has rectangle faces.”",
            ell="Show long and short with your hands.", tier2="Trace around the face with a crayon.",
            watch="Calling it a square. Response: “Find the long sides. Long and short sides make a rectangle.”"),
    ],
    wedo=[
        _gd(intro="We use the clue for a curved shape.", steps=["Read: 2 circle faces.", "Find the top and the bottom.", "Feel the curved side.", "Say: a cylinder."],
            tools=S3(shape="cylinder", show=["faces2d"]),
            point="A cylinder has 2 flat circle faces, one at each end, and a curved side.", say="“Where are the circle faces? How many?”", student="“I can see a circle in the tin.”",
            ell="Frame: “I can see a ___ in the ___.”", tier2="Hold a real tin.",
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
        _gd(intro="We match each 3-D shape to its print.", steps=["Look at the tin and the box.", "Look at the prints.", "Match the tin to the circle.", "Match the box to the rectangle."],
            tools=S3(shapes=["cylinder", "cuboid"], show=["faces2d"]),
            point="Each 3-D shape prints its flat face: the tin prints a circle; the box prints a rectangle.", say="“Which print came from the tin? How do you know?”", student="“The tin made the circle.”",
            ell="Frame: “The ___ made the ___.”", tier2="Print with the real objects.",
            watch="Matching by color. Response: “Color does not tell us. Look at the shape of the print.”"),
    ],
    youdo=[
        _gd(intro="In this problem we find the face of the cube.", steps=["Look at the cube.", "Find a flat face.", "Circle the square."],
            tools=S3(shape="cube", show=["faces2d"]),
            point="A cube's face is a square: 4 sides the same.", ell="Frame: “The face is a square.”", tier2="Print with a real cube first.",
            tell="“Look at one flat face.”", watch="Circling the triangle. Response: “Count the corners of the face: 4.”"),
        _gd(intro="In this problem we find the face of the tin.", steps=["Look at the tin.", "Find the flat top.", "Circle the circle."],
            tools=S3(shape="cylinder", show=["faces2d"]),
            point="A tin is a cylinder, so its flat face is a circle.", ell="Frame: “I can see a circle in the tin.”", tier2="Trace around a real tin.",
            tell="“Look at the top.”", watch="Circling the square (the side looks straight). Response: “The side is curved, not a face. Is the top round?”"),
        _gd(intro="In this problem we find the 3-D shape with triangle faces.", steps=["Look at each 3-D shape.", "Find triangle faces.", "Circle the pyramid."],
            tools=S3(shapes=["cube", "cylinder", "square pyramid"], show=["faces2d"]),
            point="★★ A pyramid has triangle faces: each face has 3 sides.", ell="Frame: “It has triangle faces.”", tier2="Hold a real pyramid.",
            tell="“Find 3 sides on a face.”", watch="Circling the cube. Response: “Count the corners of one face: 4. We want 3.”"),
        _gd(intro="In this problem we draw the shape the box prints.", steps=["Look at the box.", "Think: a face is flat.", "Draw a rectangle."],
            tools=S3(shape="cuboid", show=["faces2d"]),
            point="★★★ Picture the flat face: a box is a cuboid, so it prints a rectangle.", ell="Frame: “I drew a rectangle.”", tier2="Trace around a real box.",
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
