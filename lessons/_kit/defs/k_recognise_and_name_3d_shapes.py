"""Kindergarten · Recognise and name 3D shapes.
Sources: WRM Y1 Autumn Block 3 (Shape) Step 1 "Recognise and name 3-D shapes": teaching slides, worksheet, TA pre-teach,
answers, true or false and its Guide D teaching guide (Curriculum Hub). Name 6 solids (sphere, cube, cuboid, cylinder,
cone, pyramid) from real objects first, then from pictures: “This is a ___ because it has ___.” Cube or cuboid: are
all the faces squares? A shape turned or a different color keeps its name. Name only: no counting faces, edges or
vertices. Solids redrawn with defs/_g1_shapes.solid(). Test formats practised (CCSS K.G.A.3 test item): color the
flat (2-D) shapes blue and the solid (3-D) shapes red; Yes / No (Tiny's cube); circle all. Year build yb58."""
from defs._yb58 import (N, attach, finish_warm, guide, gd, big, fr, wq, Wm, calc, choices, row3, mixrow, named, match3, solid)
from defs._yb40 import stack_v
from defs._yb38 import glasses

SH3 = lambda *s: [{"k": "shapes3d", "shapes": list(s)}]
SH2 = lambda *s: [{"k": "shapes2d", "shapes": list(s)}]
YN = choices(["Yes", "No"])
CC = choices(["cube", "cuboid"])
SIX = [("sphere", "red", "sphere"), ("cube", "blue", "cube"), ("cuboid", "orange", "cuboid"),
       ("cylinder", "green", "cylinder"), ("cone", "yellow", "cone"), ("pyramid", "purple", "pyramid")]
FLAT_SOLID = "Color the flat shapes blue. Color the solid shapes red."

WARM4 = [
    calc("3 + 2 =", "5", "Add within 5", "fluency"),
    Wm(wq("Circle the shape above the circle.", stack_v(["star", "circle", "square"], s=70)), "the star", "Which shape is above the circle?",
       "Position", "last week"),
    Wm(wq("Circle the glass that is full.", glasses([0.2, 1.0, 0.0], labels="ABC", s=0.8)), "B", "Which glass is full: A, B or C?",
       "Capacity", "last month"),
    calc("5 − 2 =", "3", "Subtract within 5", "last term"),
]

L = dict(
    id="K_Recognise_and_name_3D_shapes", warm_h=30, check_h=46,
    tools=["shapes3d", "shapes2d", "timer"],
    grade="Kindergarten",
    title="Recognise and name 3D shapes",
    ican="I can name 3D shapes: sphere, cube, cuboid, cylinder, cone and pyramid.",
    ccss="K.G.A.2, K.G.A.3",
    wrm="WRM Year 1 · Autumn Block 3 · Step 1",
    prereq=[
        dict(q=wq("Circle the circle.", mixrow([("flat", "square"), ("flat", "circle"), ("flat", "triangle")], size=70)), a="B",
             slide="Circle the circle: A, B or C."),
        dict(q=wq("Circle the shape you can hold.", mixrow([("flat", "square"), ("cube", "blue")], size=80)), a="B (the cube)",
             slide="Which shape can you hold: the flat square or the cube?"),
        dict(q=wq("Circle the shape that rolls.", row3([("cube", "red"), ("sphere", "green")], size=80)), a="B (the sphere)",
             slide="Which shape rolls: A or B?"),
    ],
    intro=dict(
        vocab=[("3D shape", "a solid shape you can hold"), ("flat face", "a flat side; it does not roll"),
               ("curved surface", "a round side; it can roll")],
        svg=named(SIX, size=84, per=3),
        rule="Hold it. Feel it. Say its name: “This is a ___.”",
        stem="This is a ___ because it has ___.",
    ),
    ido=[
        dict(wide=True, prompt="Circle the cubes.", svg=row3([("cube", "blue"), ("cuboid", "blue"), ("cube", "red", 0.7), ("sphere", "blue")], size=96),
             a="A and C", notes="SAY: “A cube is like a dice. All its faces are squares.” C is small and red: it is still a cube. B is a cuboid: some faces are long."),
        dict(wide=True, prompt="Draw a line to match.", svg=match3([("sphere", "red"), ("cylinder", "green"), ("cuboid", "orange")], ["box", "ball", "can"]),
             a="sphere to ball, cylinder to can, cuboid to box",
             notes="Hold each real solid. SAY: “A sphere is like a ball. A cylinder is like a can. A cuboid is like a box.” Draw each line."),
    ],
    wedo=[
        dict(prompt="Circle the cylinders.", svg=row3([("cylinder", "green"), ("cone", "green"), ("cylinder", "purple", 0.75), ("cube", "green")], per=2, size=86),
             a="A and C"),
        dict(prompt="Is it a cube or a cuboid? Circle.", svg=solid("cuboid", 150, "orange", pad=6), work=CC, a="cuboid"),
        dict(prompt="Circle the sphere.", svg=row3([("cone", "yellow"), ("sphere", "red"), ("cylinder", "teal")], size=90), a="B"),
        dict(wide=True, prompt=FLAT_SOLID, svg=mixrow([("flat", "triangle"), ("solid", "cube"), ("flat", "circle"), ("solid", "cylinder")], size=90),
             a="blue: A, C (flat) · red: B, D (solid)"),
    ],
    youdo=[
        dict(stars=1, prompt="Circle the cubes.", svg=row3([("cube", "yellow"), ("cylinder", "yellow"), ("cube", "blue", 0.75), ("cone", "yellow")], per=2, size=86),
             a="A and C"),
        dict(stars=1, prompt="Circle the cone.", svg=row3([("pyramid", "orange"), ("cone", "orange"), ("sphere", "orange")], size=88), a="B"),
        dict(stars=1, prompt="Is it a cube or a cuboid? Circle.", svg=solid("cube", 140, "teal", pad=6), work=CC, a="cube"),
        dict(stars=2, prompt="Draw a line to match.", svg=match3([("cube", "blue"), ("cone", "purple"), ("sphere", "red")], ["hat", "dice", "ball"], size=80),
             a="cube to dice, cone to hat, sphere to ball"),
        dict(stars=2, prompt="Circle all the pyramids.", svg=row3([("pyramid", "green"), ("cone", "green"), ("pyramid", "red", 0.7), ("cube", "green")], per=2, size=86),
             a="A and C"),
        dict(stars=2, wide=True, prompt=FLAT_SOLID,
             svg=mixrow([("flat", "square"), ("solid", "sphere"), ("flat", "hexagon"), ("solid", "prism"), ("flat", "triangle"), ("solid", "cuboid")], size=78, per=3),
             a="blue: A, C, E (flat) · red: B, D, F (solid)"),
        dict(stars=3, prompt="Tiny says: “This is a cube.” Is Tiny right? Circle.", svg=solid("cuboid", 150, "blue", pad=6), work=YN,
             a="No. It is a cuboid: not all the faces are squares."),
        dict(stars=3, prompt="It rolls. It has 2 flat faces. Circle it.", svg=row3([("sphere", "pink"), ("cylinder", "pink"), ("cube", "pink")], size=90),
             a="B, the cylinder"),
    ],
    exit=[
        dict(wide=True, prompt="Circle the cylinder.", svg=row3([("cube", "green"), ("cylinder", "green"), ("cone", "green")], size=80, gap=44), a="B"),
        dict(wide=True, prompt="Is it a cube or a cuboid? Circle.", svg=solid("cuboid", 120, "yellow", pad=6), work=CC, a="cuboid"),
    ],
)
L["student_intro"] = "In this lesson we will name 3D shapes: sphere, cube, cuboid, cylinder, cone and pyramid."
finish_warm(L, WARM4, "Read every box aloud. Help: fingers for 3 + 2; point to each shape and say “above”; real cups of water; 5 cubes, take 2 away.")

L["guide_src"] = "Guide D · WRM Y1 · Autumn · Block 3 · Step 1 · Recognise and name 3-D shapes"
L["guide_url"] = "https://drive.google.com/file/d/1xvKGlXpujy1NHwjkBp-r5l6--DVTmAKQ/view"
L["guide"] = guide(
    one="3D shapes are solids we can hold, and each has a name: “This is a ___ because it has ___.”",
    dnm="real solids in every hand before any picture. Cube or cuboid: are ALL the faces squares? Turned or recolored, it keeps its name.",
    model="Real solids (sphere, cube, cuboid, cylinder, cone, pyramid) matched to real objects: ball, dice, box, can, party hat, tent.",
    avoid="Counting faces, edges or vertices (later steps); naming from pictures only; 2D names for solids (“circle” for a sphere).",
    strands=["add within 5 (fluency)", "position (last week)", "capacity (last month)", "subtract within 5 (last term)"],
    checks=["Names a circle.", "Knows a solid can be held; a flat shape cannot.", "A sphere rolls."],
    gate="if children cannot tell a solid they can hold from a flat shape, stay on the TA pre-teach: a box and a paper square side by side.",
    vocab=[("3D shape", "a solid shape you can hold"), ("flat face", "a flat side; it does not roll"), ("curved surface", "a round side; it can roll")],
    words=["“What shape is this? How do you know?”", "“Show me a flat face. Show me a curved surface.”", "“Which object is like this shape?”",
           "“Cube or cuboid? Are all the faces squares?”"],
    routine="Feel it, roll or stack it, name it, match it to a real object. Choral, partner, alone.",
    route=["Hold each real solid; teacher names it.", "Say why: “This is a ___ because it has ___.”", "Match to real objects: ball, can, box, dice.",
           "Pick out the cubes from a mixed set (a small red cube is still a cube).", "Cube or cuboid?", "Flat or solid: color the shapes."],
    ido_watch=["<b>Calls a cuboid a cube:</b> “Are all the faces squares? No: it is a cuboid.”", "<b>Says “circle” for a sphere:</b> “The flat one is a circle. The one you hold is a sphere.”"],
    talk="A pulls a shape from a feely bag and names it; B finds the object it is like. Swap.",
    wedo_watch=["<b>Misses the small cylinder:</b> “Same shape, smaller. Same name.”", "<b>Colors the cube blue:</b> “Can you hold it? Then it is solid: red.”"],
    stuck="Match the solid to its real object first (ball = sphere, can = cylinder, box = cuboid, dice = cube), then name it.",
    indep="Real solids on every table. Read each problem aloud. Check every child's first ★ problem within 2 minutes.",
    skip="Protect: name and match sphere, cube, cuboid, cylinder. Leave cone and pyramid and the ★★★ items until those are secure.",
    exits=["The cylinder: B.", "Cuboid."],
    show="Show a cuboid labeled “cube”. “True or false? How do you know?” (False: not all the faces are squares.)",
    stems="“This is a ___.” “It is a ___ because it has ___.” “The ___ is like a ___.”",
    support="A set of real solids, a feely bag, a ball, a can, a box, a dice, a party hat.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: 3D shape, flat face, curved surface.",
                      point="A 3D shape is solid: we can hold it and turn it. Flat faces stack; a curved surface rolls. Its name stays the same when we turn it.",
                      ell="Hold each solid and say its name; children echo. Gesture: flat hand for “flat face”, round hand for “curved surface”.",
                      student="“This is a cube because it has square faces.” Rehearse: choral, partner, on your own.",
                      tier2="Each child holds a real solid and its object (ball and sphere) side by side.",
                      watch="Children who name by color or size. Response: “Same shape, different color. Same name.”")

attach(L, {
    "prereq": [
        N("In this problem we find the circle.", "A circle is a flat round shape.", ["Say each name.", "Circle B."], "Point and say: “This is a circle.”",
          "Give flat paper shapes to hold.", "Circling the square. Response: “Is it round?”", tools=SH2("square", "circle", "triangle")),
        N("In this problem we find the shape we can hold.", "A cube is solid; a flat square is only a picture on paper.", ["Hold a real cube.", "Hold a paper square.", "Circle B."],
          "Frame: “I can hold the cube.”", "Give a real cube and a paper square.", "Circling the square. Response: “Can you pick it up and turn it?”",
          tools=SH3("cube")),
        N("In this problem we find the shape that rolls.", "A sphere has a curved surface, so it rolls.", ["Roll a real ball.", "Push a real cube.", "Circle B."],
          "Gesture: round hand for “rolls”.", "Roll real shapes on the table.", "Circling the cube. Response: “Does it roll?”", tools=SH3("cube", "sphere")),
    ],
    "ido": [
        N("In this problem we find the cubes.", "A cube has only square faces, like a dice. Size and color do not change the name.",
          ["Touch each shape.", "Ask: are all the faces squares?", "Circle A and C."], "Frame: “This is a cube because it has square faces.”",
          "Hold a real dice and a real box.", "Circling the cuboid. Response: “Are all the faces squares?”",
          say="“Is it a cube or a cuboid? Are all the faces squares?”", tools=SH3("cube", "cuboid", "sphere")),
        N("In this problem we match shapes to objects.", "Everyday objects have 3D shapes: a ball is a sphere, a can is a cylinder, a box is a cuboid.",
          ["Hold the sphere. Find the ball.", "Hold the cylinder. Find the can.", "Hold the cuboid. Find the box."], "Frame: “The ___ is like a ___.”",
          "Put the real object beside the real solid.", "Matching the cylinder to the ball. Response: “Does a ball have flat faces?”",
          student="“The cylinder is like a can.”", tools=SH3("sphere", "cylinder", "cuboid")),
    ],
    "wedo": [
        N("In this problem we find the cylinders.", "A cylinder has 2 flat circle faces and a curved surface, like a can. C is smaller: still a cylinder.",
          ["Look for 2 flat circles.", "Circle A and C."], "Frame: “This is a cylinder because it has ___.”",
          "Hold a real can.", "Missing C. Response: “Same shape, smaller. Same name.”", tools=SH3("cylinder", "cone")),
        N("In this problem we choose cube or cuboid.", "Some faces are long rectangles, so it is a cuboid, like a box.", ["Look at the faces.", "Not all squares: cuboid."],
          "Frame: “It is a cuboid because ___.”", "Hold a dice and a box side by side.", "Circling cube. Response: “Are all the faces squares?”",
          tools=SH3("cube", "cuboid")),
        N("In this problem we find the sphere.", "A sphere is round all over, like a ball.", ["Find the round shape.", "Circle B."],
          "Frame: “This is a sphere.”", "Hold a real ball.", "Circling the cone. Response: “Is it round all over?”", tools=SH3("sphere", "cone", "cylinder")),
        N("In this problem we color flat and solid shapes.", "Flat shapes are on paper; solids can be held. Triangle and circle are flat; cube and cylinder are solid.",
          ["Point to each shape.", "Ask: can I hold it?", "Flat: blue. Solid: red."], "Frame: “The ___ is flat. The ___ is solid.”",
          "Give a paper triangle and a real cube.", "Coloring the cube blue. Response: “Can you hold it?”", tools=SH3("cube", "cylinder")),
    ],
    "youdo": [
        N("In this problem we find the cubes.", "Cubes have only square faces; C is small and blue but still a cube.", ["Check the faces.", "Circle A and C."],
          "Frame: “This is a cube.”", "Hold a real dice.", "Missing C. Response: “Same shape, smaller.”",
          tell="“Look at the shape, not the color.”", tools=SH3("cube")),
        N("In this problem we find the cone.", "A cone has a point and a round flat face, like a party hat.", ["Find the point.", "Is the bottom round? Circle B."],
          "Frame: “This is a cone because it has a point and a round face.”", "Hold a real cone and a pyramid.", "Circling the pyramid. Response: “Is the bottom round?”",
          tell="“A cone has a round bottom.”", tools=SH3("cone", "square pyramid")),
        N("In this problem we choose cube or cuboid.", "All the faces are squares, so it is a cube.", ["Look at the faces.", "All squares: cube."],
          "Frame: “It is a cube because ___.”", "Hold a dice.", "Circling cuboid. Response: “Are any faces long?”",
          tell="“Check every face.”", tools=SH3("cube", "cuboid")),
        N("In this problem we match shapes to objects.", "A dice is a cube, a party hat is a cone, a ball is a sphere.", ["Name each shape.", "Find its object.", "Draw a line."],
          "Frame: “The ___ is like a ___.”", "Use real objects.", "Matching the cone to the dice. Response: “Does a dice have a point?”",
          tell="“Name the shape first.”", tools=SH3("cube", "cone", "sphere")),
        N("In this problem we circle all the pyramids.", "A pyramid has a point and flat triangle faces; C is small and red but still a pyramid.",
          ["Look for a point and flat faces.", "Circle A and C."], "Frame: “This is a pyramid.”", "Hold a real pyramid and cone.",
          "Circling the cone. Response: “Is the bottom round or square?”", tell="“There may be more than 1.”", tools=SH3("square pyramid", "cone")),
        N("In this problem we color flat and solid shapes.", "Square, hexagon and triangle are flat; sphere, prism and cuboid are solid.",
          ["Point to each shape.", "Ask: can I hold it?", "Flat: blue. Solid: red."], "Frame: “The ___ is flat.”",
          "Do 2 shapes at a time; cover the rest.", "Coloring the prism blue. Response: “Can you hold it?”",
          tell="“2 colors: blue for flat, red for solid.”", tools=SH3("sphere", "triangular prism", "cuboid")),
        N("In this problem we check Tiny.", "Not all the faces are squares, so it is a cuboid, not a cube.", ["Look at the faces.", "Some are long: No."],
          "Frame: “Tiny is wrong. It is a ___.”", "Hold a box and a dice.", "Circling Yes. Response: “Are all the faces squares?”",
          tell="“Check the faces.”", reveals="Cube or cuboid. Skip if overloaded.", tools=SH3("cuboid", "cube")),
        N("In this problem we use 2 clues.", "It rolls (a curved surface) and has 2 flat faces: a cylinder.", ["Which ones roll? A and B.", "Which has 2 flat faces? B."],
          "Frame: “It is a ___ because ___.”", "Roll real shapes; count flat faces by touch.", "Circling the sphere. Response: “Does a sphere have flat faces?”",
          tell="“Use both clues.”", reveals="Uses properties to name. Skip if overloaded.", tools=SH3("sphere", "cylinder", "cube")),
    ],
    "exit": [
        N("In this problem we find the cylinder.", "The cylinder is like a can: B.", ["Say each name.", "Circle B."], "Read the question aloud.",
          "Read aloud; point to each shape.", "Circling the cone. Note it.", reveals="Names a cylinder."),
        N("In this problem we choose cube or cuboid.", "Not all faces are squares: cuboid.", ["Look at the faces."], "Read the question aloud.",
          "Read aloud.", "Circling cube. Note it.", reveals="Cube or cuboid."),
    ],
})
