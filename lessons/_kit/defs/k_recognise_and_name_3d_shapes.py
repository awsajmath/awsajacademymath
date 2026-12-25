"""Kindergarten · Recognise and name 3D shapes.
Sources: WRM Y1 Autumn Block 3 (Shape) Step 1 "Recognise and name 3-D shapes": teaching slides, worksheet, TA pre-teach,
answers, true or false and its Guide D teaching guide (Curriculum Hub). Name 6 solids (sphere, cube, rectangular prism, cylinder,
cone, pyramid) from real objects first, then from pictures: “This is a ___ because it has ___.” Cube or rectangular prism: are
all the faces squares? A shape turned or a different color keeps its name. Name only: no counting faces, edges or
vertices. Solids redrawn with defs/_g1_shapes.solid(). Test formats practised (CCSS K.G.A.3 test item): color the
flat (2-D) shapes blue and the solid (3-D) shapes red; Yes / No (Rania's cube); circle all. Year build yb58."""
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
    title="Recognize and name 3D shapes",
    slug="k-recognise-and-name-3d-shapes",  # old title "Recognise and name 3D shapes" (UK spelling): the slug keeps the live URL
    ican="I can name 3D shapes: sphere, cube, rectangular prism, cylinder, cone and pyramid.",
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
             a="A and C", notes="SAY: “A cube is like a die. All its faces are squares.” C is small and red: it is still a cube. B is a rectangular prism: some faces are long."),
        dict(wide=True, prompt="Draw a line to match.", svg=match3([("sphere", "red"), ("cylinder", "green"), ("cuboid", "orange")], ["box", "ball", "can"]),
             a="sphere to ball, cylinder to can, rectangular prism to box",
             notes="Hold each real solid. SAY: “A sphere is like a ball. A cylinder is like a can. A rectangular prism is like a box.” Draw each line."),
    ],
    wedo=[
        dict(prompt="Circle the cylinders.", svg=row3([("cylinder", "green"), ("cone", "green"), ("cylinder", "purple", 0.75), ("cube", "green")], size=86),
             a="A and C"),
        dict(prompt="Is it a cube or a rectangular prism? Circle.", svg=solid("cuboid", 150, "orange", pad=6), work=CC, a="cuboid"),
        dict(prompt="Circle the sphere.", svg=row3([("cone", "yellow"), ("sphere", "red"), ("cylinder", "teal")], size=90), a="B"),
        dict(wide=True, prompt=FLAT_SOLID, svg=mixrow([("flat", "triangle"), ("solid", "cube"), ("flat", "circle"), ("solid", "cylinder")], size=90),
             a="blue: A, C (flat) · red: B, D (solid)"),
    ],
    youdo=[
        dict(stars=1, prompt="Circle the cubes.", svg=row3([("cube", "yellow"), ("cylinder", "yellow"), ("cube", "blue", 0.75), ("cone", "yellow")], size=86),
             a="A and C"),
        dict(stars=1, prompt="Circle the cone.", svg=row3([("pyramid", "orange"), ("cone", "orange"), ("sphere", "orange")], size=88), a="B"),
        dict(stars=1, prompt="Is it a cube or a rectangular prism? Circle.", svg=solid("cube", 140, "teal", pad=6), work=CC, a="cube"),
        dict(stars=2, wide=True, prompt=FLAT_SOLID,
             svg=mixrow([("flat", "square"), ("solid", "cone"), ("flat", "hexagon"), ("solid", "prism"), ("flat", "triangle"), ("solid", "cuboid")], size=78, per=3),
             a="blue: A, C, E (flat) · red: B, D, F (solid)"),
        dict(stars=2, prompt="Circle all the pyramids.", svg=row3([("pyramid", "green"), ("cone", "green"), ("pyramid", "red", 0.7), ("cube", "green")], size=86),
             a="A and C"),
        dict(stars=2, prompt="Draw a line to match.", svg=match3([("cube", "blue"), ("cone", "purple"), ("sphere", "red")], ["hat", "dice", "ball"], size=80),
             a="cube to dice, cone to hat, sphere to ball"),
        dict(stars=3, prompt="Rania says: “This is a cube.” Is Rania right? Circle.", svg=solid("cuboid", 150, "blue", pad=6), work=YN,
             a="No. It is a rectangular prism: not all the faces are squares."),
        dict(stars=3, prompt="It rolls. It has 2 flat faces. Circle it.", svg=row3([("sphere", "pink"), ("cylinder", "pink"), ("cube", "pink")], size=90),
             a="B, the cylinder"),
    ],
    exit=[
        dict(wide=True, prompt="Circle the cylinder.", svg=row3([("cube", "green"), ("cylinder", "green"), ("cone", "green")], size=80, gap=44), a="B"),
        dict(wide=True, prompt="Is it a cube or a rectangular prism? Circle.", svg=solid("cuboid", 120, "yellow", pad=6), work=CC, a="cuboid"),
    ],
)
L["student_intro"] = "In this lesson we will name 3D shapes: sphere, cube, rectangular prism, cylinder, cone and pyramid."
finish_warm(L, WARM4, "Read every box aloud. Help: fingers for 3 + 2; point to each shape and say “above”; real cups of water; 5 cubes, take 2 away.")

L["guide_src"] = "Guide D · WRM Y1 · Autumn · Block 3 · Step 1 · Recognize and name 3-D shapes"
L["guide_url"] = "https://drive.google.com/file/d/1xvKGlXpujy1NHwjkBp-r5l6--DVTmAKQ/view"
L["guide"] = guide(
    one="3D shapes are solids we can hold, and each has a name: “This is a ___ because it has ___.”",
    dnm="real solids in every hand before any picture. Cube or rectangular prism: are ALL the faces squares? Turned or recolored, it keeps its name.",
    model="Real solids (sphere, cube, rectangular prism, cylinder, cone, pyramid) matched to real objects: ball, dice, box, can, party hat, tent.",
    avoid="Counting faces, edges or vertices (later steps); naming from pictures only; 2D names for solids (“circle” for a sphere).",
    strands=["add within 5 (fluency)", "position (last week)", "capacity (last month)", "subtract within 5 (last term)"],
    checks=["Names a circle.", "Knows a solid can be held; a flat shape cannot.", "A sphere rolls."],
    gate="if children cannot tell a solid they can hold from a flat shape, stay on the instructional assistant pre-teach: a box and a paper square side by side.",
    vocab=[("3D shape", "a solid shape you can hold"), ("flat face", "a flat side; it does not roll"), ("curved surface", "a round side; it can roll")],
    words=["“What shape is this? How do you know?”", "“Show me a flat face. Show me a curved surface.”", "“Which object is like this shape?”",
           "“Cube or rectangular prism? Are all the faces squares?”"],
    routine="Feel it, roll or stack it, name it, match it to a real object. Choral, partner, alone.",
    route=["Hold each real solid; teacher names it.", "Say why: “This is a ___ because it has ___.”", "Match to real objects: ball, can, box, dice.",
           "Pick out the cubes from a mixed set (a small red cube is still a cube).", "Cube or rectangular prism?", "Flat or solid: color the shapes."],
    ido_watch=["<b>Calls a rectangular prism a cube:</b> “Are all the faces squares? No: it is a rectangular prism.”", "<b>Says “circle” for a sphere:</b> “The flat one is a circle. The one you hold is a sphere.”"],
    talk="A pulls a shape from a feely bag and names it; B finds the object it is like. Swap.",
    wedo_watch=["<b>Misses the small cylinder:</b> “Same shape, smaller. Same name.”", "<b>Colors the cube blue:</b> “Can you hold it? Then it is solid: red.”"],
    stuck="Match the solid to its real object first (ball = sphere, can = cylinder, box = rectangular prism, dice = cube), then name it.",
    indep="Real solids on every table. Read each problem aloud. Check every child's first ★ problem within 2 minutes.",
    skip="Protect: name and match sphere, cube, rectangular prism, cylinder. Leave cone and pyramid and the ★★★ items until those are secure.",
    exits=["The cylinder: B.", "Rectangular prism."],
    show="Show a rectangular prism labeled “cube”. “True or false? How do you know?” (False: not all the faces are squares.)",
    stems="“This is a ___.” “It is a ___ because it has ___.” “The ___ is like a ___.”",
    support="A set of real solids, a feely bag, a ball, a can, a box, a die, a party hat.",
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
        N("In this problem we find the cubes.", "A cube has only square faces, like a die. Size and color do not change the name.",
          ["Touch each shape.", "Ask: are all the faces squares?", "Circle A and C."], "Frame: “This is a cube because it has square faces.”",
          "Hold a real dice and a real box.", "Circling the rectangular prism. Response: “Are all the faces squares?”",
          say="“Is it a cube or a rectangular prism? Are all the faces squares?”", tools=SH3("cube", "cuboid", "sphere")),
        N("In this problem we match shapes to objects.", "Everyday objects have 3D shapes: a ball is a sphere, a can is a cylinder, a box is a rectangular prism.",
          ["Hold the sphere. Find the ball.", "Hold the cylinder. Find the can.", "Hold the rectangular prism. Find the box."], "Frame: “The ___ is like a ___.”",
          "Put the real object beside the real solid.", "Matching the cylinder to the ball. Response: “Does a ball have flat faces?”",
          student="“The cylinder is like a can.”", tools=SH3("sphere", "cylinder", "cuboid")),
    ],
    "wedo": [
        N("In this problem we find the cylinders.", "A cylinder has 2 flat circle faces and a curved surface, like a can. C is smaller: still a cylinder.",
          ["Look for 2 flat circles.", "Circle A and C."], "Frame: “This is a cylinder because it has ___.”",
          "Hold a real can.", "Missing C. Response: “Same shape, smaller. Same name.”", tools=SH3("cylinder", "cone")),
        N("In this problem we choose cube or rectangular prism.", "Some faces are long rectangles, so it is a rectangular prism, like a box.", ["Look at the faces.", "Not all squares: rectangular prism."],
          "Frame: “It is a rectangular prism because ___.”", "Hold a die and a box side by side.", "Circling cube. Response: “Are all the faces squares?”",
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
        N("In this problem we choose cube or rectangular prism.", "All the faces are squares, so it is a cube.", ["Look at the faces.", "All squares: cube."],
          "Frame: “It is a cube because ___.”", "Hold a die.", "Circling rectangular prism. Response: “Are any faces long?”",
          tell="“Check every face.”", tools=SH3("cube", "cuboid")),
        N("In this problem we color flat and solid shapes.", "Square, hexagon and triangle are flat; cone, prism and rectangular prism are solid.",
          ["Point to each shape.", "Ask: can I hold it?", "Flat: blue. Solid: red."], "Frame: “The ___ is flat.”",
          "Do 2 shapes at a time; cover the rest.", "Coloring the prism blue. Response: “Can you hold it?”",
          tell="“2 colors: blue for flat, red for solid.”", tools=SH3("sphere", "triangular prism", "cuboid")),
        N("In this problem we circle all the pyramids.", "A pyramid has a point and flat triangle faces; C is small and red but still a pyramid.",
          ["Look for a point and flat faces.", "Circle A and C."], "Frame: “This is a pyramid.”", "Hold a real pyramid and cone.",
          "Circling the cone. Response: “Is the bottom round or square?”", tell="“There may be more than 1.”", tools=SH3("square pyramid", "cone")),
        N("In this problem we match shapes to objects.", "A die is a cube, a party hat is a cone, a ball is a sphere.", ["Name each shape.", "Find its object.", "Draw a line."],
          "Frame: “The ___ is like a ___.”", "Use real objects.", "Matching the cone to the dice. Response: “Does a die have a point?”",
          tell="“Name the shape first.”", tools=SH3("cube", "cone", "sphere")),
        N("In this problem we check Rania.", "Not all the faces are squares, so it is a rectangular prism, not a cube.", ["Look at the faces.", "Some are long: No."],
          "Frame: “Rania is wrong. It is a ___.”", "Hold a box and a die.", "Circling Yes. Response: “Are all the faces squares?”",
          tell="“Check the faces.”", reveals="Cube or rectangular prism. Skip if overloaded.", tools=SH3("cuboid", "cube")),
        N("In this problem we use 2 clues.", "It rolls (a curved surface) and has 2 flat faces: a cylinder.", ["Which ones roll? A and B.", "Which has 2 flat faces? B."],
          "Frame: “It is a ___ because ___.”", "Roll real shapes; count flat faces by touch.", "Circling the sphere. Response: “Does a sphere have flat faces?”",
          tell="“Use both clues.”", reveals="Uses properties to name. Skip if overloaded.", tools=SH3("sphere", "cylinder", "cube")),
    ],
    "exit": [
        N("In this problem we find the cylinder.", "The cylinder is like a can: B.", ["Say each name.", "Circle B."], "Read the question aloud.",
          "Read aloud; point to each shape.", "Circling the cone. Note it.", reveals="Names a cylinder."),
        N("In this problem we choose cube or rectangular prism.", "Not all faces are squares: rectangular prism.", ["Look at the faces."], "Read the question aloud.",
          "Read aloud.", "Circling cube. Note it.", reveals="Cube or rectangular prism."),
    ],
})


# ---------- QA qw1 (27 Nov): tools preloaded, visual / concrete support cards, warm-up teacher notes ----------
from lessons import _gd as _lgd


def _set(p, **upd):
    kw = dict(getattr(p.get("guide"), "kw", None) or {})
    assert kw, p.get("prompt") or p.get("q")
    kw.update(upd); p["guide"] = gd(**kw)


def _S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


FEEL = {"cube": "6 flat faces, all squares (like a die)", "cuboid": "6 flat faces, some long (like a box)", "sphere": "1 curved surface, it rolls (like a ball)",
        "cylinder": "2 flat circle faces and a curved surface (like a can)", "cone": "1 flat circle face and a point (like a party hat)",
        "pyramid": "flat triangle faces that meet at a point", "square pyramid": "flat triangle faces that meet at a point"}
T3 = lambda *s: {"k": "shapes3d", "shapes": [("square pyramid" if x == "pyramid" else x) for x in s]}


def find(target, shapes, many=False):    # circle the target among these solids
    t = "square pyramid" if target == "pyramid" else target
    return _S([f"Put real solids on the table: {', '.join(shapes)}.", f"Hold each one. Feel the faces. Does it match: {FEEL[target]}?",
               f"Put every {target} in a hoop{'' if not many else ' (big or small, any color)'}."],
              [f"Look at each picture. Trace the faces with a finger.", f"Ring each {target}. Color and size do not change the name."],
              f"“A {target} has {FEEL[target]}. Big or small, it is still a {target}.”", [T3(*dict.fromkeys(shapes))])


def cc(name):                            # cube or rectangular prism
    return _S(["Hold a real cube (a die) and a real rectangular prism (a small box).", "Put each face on paper and trace it.", f"All squares: cube. Some long faces: rectangular prism. This one is a {name}."],
              ["Look at the faces in the picture: are they all squares?", f"Some faces are long, so it is a rectangular prism." if name == "cuboid" else "All the faces are squares, so it is a cube."],
              f"“A cube has all square faces. A rectangular prism has some long faces. This is a {name}.”", [T3("cube", "cuboid")])


def flatsolid(flats, solids):
    return _S(["Put paper shapes and real solids on the table.", "Try to pick each one up and stand it: paper shapes lie flat; solids are thick and you can hold them.",
               "Sort into 2 hoops: flat and solid."], ["Color the flat shapes blue and the solid shapes red.", "Solids are drawn with depth: you can see more than 1 face."],
              "“A flat shape is like paper. A solid shape is 3D: you can hold it and it has faces.”",
              [{"k": "shapes2d", "shapes": flats}, T3(*solids)])


def match(pairs):
    return _S([f"Put the real things next to the solids: {', '.join(f'{a} and {b}' for a, b in pairs)}.", "Hold each pair together. Feel: same faces, same shape?"],
              ["Draw a line from each solid to the thing with the same shape."], "“Things around us are 3D shapes: " + ", ".join(f"a {b} is a {a}" for a, b in pairs) + ".”",
              [T3(*[a for a, b in pairs])])


for p, s in zip(L["prereq"], [
    _S(["Hold paper shapes: square, circle, triangle.", "Run a finger around each edge. The circle has no corners."], ["Trace the circle: round, no corners."],
       "“A circle is round with no corners.”", [{"k": "shapes2d", "shapes": ["square", "circle", "triangle"]}]),
    _S(["Hold a paper square and a real cube.", "The paper square is flat; you can hold the cube in your hand."], ["The cube picture shows more than 1 face: it is solid."],
       "“A 3D shape is solid. You can hold it.”", [{"k": "shapes2d", "shape": "square"}, T3("cube")]),
    _S(["Try to roll a cube and a ball on the table.", "The ball rolls: it has a curved surface."], ["Draw an arrow by the shape that rolls."], "“A sphere has a curved surface, so it rolls. A cube has flat faces.”",
       [T3("cube", "sphere")]),
]): _set(p, support=s, tools=s["tools"])
i_tools = [find("cube", ["cube", "cuboid", "sphere"], True), match([("sphere", "ball"), ("cylinder", "can"), ("cuboid", "box")])]
for p, s in zip(L["ido"], i_tools): _set(p, support=s, tools=s["tools"])
w = [find("cylinder", ["cylinder", "cone", "cube"], True), cc("cuboid"), find("sphere", ["cone", "sphere", "cylinder"]),
     flatsolid(["triangle", "circle"], ["cube", "cylinder"])]
for p, s in zip(L["wedo"], w): _set(p, support=s, tools=s["tools"])
y = [find("cube", ["cube", "cylinder", "cone"], True), find("cone", ["pyramid", "cone", "sphere"]), cc("cube"),
     flatsolid(["square", "hexagon", "triangle"], ["cone", "triangular prism", "cuboid"]), find("pyramid", ["pyramid", "cone", "cube"], True),
     match([("cube", "dice"), ("cone", "hat"), ("sphere", "ball")]),
     cc("cuboid"),
     _S(["Roll a sphere, a cylinder and a cube.", "The sphere and the cylinder roll. Which one has 2 flat faces? Stand it up: the cylinder."],
        ["Look for 2 flat circle faces at the ends: the cylinder."], "“A cylinder rolls on its curved surface and stands on its 2 flat faces.”", [T3("sphere", "cylinder", "cube")])]
y[6]["say"] = "“Rania is not right. A cube has all square faces. This one has long faces, so it is a rectangular prism.”"
for p, s in zip(L["youdo"], y): _set(p, support=s, tools=s["tools"])
for p, s in zip(L["exit"], [find("cylinder", ["cube", "cylinder", "cone"]), cc("cuboid")]): _set(p, support=s, tools=s["tools"])

L["warm4_guides"] = [
    _lgd(intro="In this box we add 3 and 2.", steps=["Show 3 fingers.", "Show 2 more.", "Count them all: 5.", "Write 5."], point="Adding puts 2 parts together: 3 and 2 make 5.",
         ell="Frame: “3 and 2 make ___.”", tier2="Use fingers or 5 counters.", watch="Writing 32 or 1. Response: “Put them together. How many?”", tools=[{"k": "fingers", "n": 5}],
         support=_S(["Put 3 red and 2 yellow counters in a line.", "Count all: 5."], ["Draw 3 dots and 2 dots. Count on from 3: 4, 5."], "“3 and 2 more is 5: one full hand.”",
                    [{"k": "fingers", "n": 5}, {"k": "tenframe", "count": 3, "count2": 2}])),
    _lgd(intro="In this box we find the shape above the circle.", steps=["Find the circle.", "Look up: which shape is on top of it?", "Circle the star."], point="Above means higher up.",
         ell="Frame: “The star is above the circle.”", tier2="Stack real shapes and point up.", watch="Circling the square. Response: “Above is up. Point up from the circle.”",
         tools=[{"k": "position", "obj": "ball"}],
         support=_S(["Stack 3 blocks: star, circle, square.", "Put a finger on the circle. Move it up: the star."], ["Draw an arrow up from the circle."], "“Above means higher up.”",
                    [{"k": "position", "obj": "ball"}])),
    _lgd(intro="In this box we find the full glass.", steps=["Look at each glass.", "Full means up to the top.", "Circle B."], point="Full means it holds all it can: up to the top.",
         ell="Frame: “Glass ___ is full.”", tier2="Pour water into real cups: empty, a little, full.", watch="Circling A. Response: “Is the water at the top?”",
         tools=[{"k": "jug", "scale": False, "jugs": [0.2, 1.0, 0.0]}],
         support=_S(["Fill a real cup to the top. Put a little water in another.", "Point to the full one."], ["Draw a line at the top of each glass. Which water reaches the line?"],
                    "“Full means up to the top.”", [{"k": "jug", "scale": False, "jugs": [0.2, 1.0, 0.0]}])),
    _lgd(intro="In this box we take 2 away from 5.", steps=["Show 5 fingers.", "Put 2 down.", "Count what is left: 3.", "Write 3."], point="Take away: 5 take away 2 leaves 3.",
         ell="Frame: “5 take away 2 is ___.”", tier2="Use 5 cubes and move 2 away.", watch="Writing 7 (adding). Response: “Take away makes it smaller.”", tools=[{"k": "fingers", "n": 5}],
         support=_S(["Put 5 counters in a line. Take 2 away.", "Count what is left: 3."], ["Draw 5 dots. Cross out 2. Count the rest."], "“We take 2 away, so 3 are left.”",
                    [{"k": "fingers", "n": 5}, {"k": "tenframe", "count": 5}])),
]

# ---------- best tools (27 Nov; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# Naming solids by their faces (not colour or size): the 3D shapes tool with the problem's solids (turn them, tap the
# faces) first; the same solids with each flat face laid out as a 2D shape (the "trace the face on paper" move) or the
# net unfolded (planned nets) second; sorting into hoops by name, or flat vs solid (sorter) third.
from lessons import set_best, set_support_tools  # noqa: E402
S3 = lambda *s, show=("faces",): {"k": "shapes3d", "shapes": list(s), "show": list(show)}
F2 = lambda *s: {"k": "shapes3d", "shapes": list(s), "show": ["faces2d"]}
NET = lambda s: {"k": "nets", "shape": s}
SO = lambda items, groups: {"k": "sorter", "items": items, "groups": groups}
FIND = lambda name, *s: [S3(*s), F2(*s), SO(list(s), [name, "not a " + name])]
CC = lambda: [S3("cube", "cuboid"), F2("cube", "cuboid"), NET("cuboid")]
set_best(L, {
    "warm": [
        [{"k": "tenframe", "count": 3, "count2": 2}, {"k": "fingers", "n": 5}, {"k": "partwhole", "whole": "?", "parts": [3, 2], "answer": 5}],
        [{"k": "position", "obj": "ball"}, {"k": "gridmap", "size": 3, "start": [1, 1], "goal": [1, 0], "mode": "arrows"}],
        [{"k": "jug", "scale": False, "jugs": [0.2, 1.0, 0.0]}, {"k": "pourfill", "container": "glass", "cups": 1, "unit": "cup"}],
        [{"k": "fingers", "n": 5}, {"k": "tenframe", "count": 5}, {"k": "numberline", "from": 0, "to": 5, "jumps": [[5, 4, "-1"], [4, 3, "-1"]]}],
    ],
    "prereq": [
        [{"k": "shapes2d", "shapes": ["square", "circle", "triangle"], "show": ["vertices"]}, {"k": "patternblocks", "pieces": ["square", "triangle"]}],
        [S3("cube"), {"k": "shapes2d", "shape": "square"}, SO(["square", "cube"], ["flat", "solid"])],
        [S3("cube", "sphere"), SO(["cube", "sphere"], ["rolls", "does not roll"])],
    ],
    "ido": [FIND("cube", "cube", "cuboid", "sphere"),
            [S3("sphere", "cylinder", "cuboid"), {"k": "objects", "items": [{"kind": "ball", "n": 1}, {"kind": "cup", "n": 1}, {"kind": "cube", "n": 1}]}, F2("sphere", "cylinder", "cuboid")]],
    "wedo": [
        FIND("cylinder", "cylinder", "cone", "cube"),
        CC(),
        FIND("sphere", "cone", "sphere", "cylinder"),
        [SO(["triangle", "cube", "circle", "cylinder"], ["flat", "solid"]), S3("cube", "cylinder"), {"k": "shapes2d", "shapes": ["triangle", "circle"]}],
    ],
    "youdo": [
        FIND("cube", "cube", "cylinder", "cone"),
        FIND("cone", "square pyramid", "cone", "sphere"),
        [S3("cube", "cuboid"), F2("cube", "cuboid"), NET("cube")],
        [SO(["square", "cone", "hexagon", "triangular prism", "triangle", "cuboid"], ["flat", "solid"]), S3("cone", "triangular prism", "cuboid"), {"k": "shapes2d", "shapes": ["square", "hexagon", "triangle"]}],
        FIND("pyramid", "square pyramid", "cone", "cube"),
        [S3("cube", "cone", "sphere"), {"k": "dice", "n": 1, "value": 6}, {"k": "objects", "items": [{"kind": "ball", "n": 1}]}],
        CC(),
        [S3("sphere", "cylinder", "cube"), F2("cylinder"), SO(["sphere", "cylinder", "cube"], ["rolls", "does not roll"])],
    ],
    "exit": [FIND("cylinder", "cube", "cylinder", "cone"), CC()],
})
set_support_tools(L, {
    "warm": [
        ({"k": "counters", "n": 5, "rows": 5}, {"k": "tenframe", "count": 3, "count2": 2}),
        ({"k": "position", "obj": "ball"}, {"k": "position", "obj": "ball"}),
        ({"k": "pourfill", "container": "glass", "cups": 1, "unit": "cup"}, {"k": "jug", "scale": False, "jugs": [0.2, 1.0, 0.0]}),
        ({"k": "counters", "n": 5, "rows": 5}, {"k": "tenframe", "count": 5}),
    ],
    "prereq": [({"k": "patternblocks", "pieces": ["square", "triangle"]}, {"k": "shapes2d", "shapes": ["square", "circle", "triangle"]}), (S3("cube"), {"k": "shapes2d", "shape": "square"}), (S3("cube", "sphere"), S3("cube", "sphere"))],
    "ido": [(SO(["cube", "cuboid", "sphere", "cube"], ["cube", "not a cube"]), F2("cube", "cuboid", "sphere")), (S3("sphere", "cylinder", "cuboid"), {"k": "objects", "items": [{"kind": "ball", "n": 1}, {"kind": "cup", "n": 1}, {"kind": "cube", "n": 1}]})],
    "wedo": [(SO(["cylinder", "cone", "cube", "cylinder"], ["cylinder", "not a cylinder"]), F2("cylinder", "cone", "cube")), (F2("cube", "cuboid"), S3("cube", "cuboid")),
             (SO(["cone", "sphere", "cylinder"], ["sphere", "not a sphere"]), S3("cone", "sphere", "cylinder")),
             (SO(["triangle", "cube", "circle", "cylinder"], ["flat", "solid"]), [S3("cube", "cylinder"), {"k": "shapes2d", "shapes": ["triangle", "circle"]}])],
    "youdo": [(SO(["cube", "cylinder", "cone", "cube"], ["cube", "not a cube"]), F2("cube", "cylinder", "cone")), (SO(["square pyramid", "cone", "sphere"], ["cone", "not a cone"]), S3("square pyramid", "cone", "sphere")),
              (F2("cube", "cuboid"), S3("cube", "cuboid")), (SO(["square", "cone", "hexagon", "triangular prism", "triangle", "cuboid"], ["flat", "solid"]), S3("cone", "triangular prism", "cuboid")),
              (SO(["square pyramid", "cone", "cube", "square pyramid"], ["pyramid", "not a pyramid"]), F2("square pyramid", "cone", "cube")),
              (S3("cube", "cone", "sphere"), S3("cube", "cone", "sphere")), (F2("cube", "cuboid"), S3("cube", "cuboid")), (S3("sphere", "cylinder", "cube"), F2("cylinder"))],
    "exit": [(SO(["cube", "cylinder", "cone"], ["cylinder", "not a cylinder"]), F2("cube", "cylinder", "cone")), (F2("cube", "cuboid"), S3("cube", "cuboid"))],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'tenframe', 'count': 3, 'count2': 2}),
        dict(mode='point', prompt='Point to the shape above the circle.', correct_when='Points to the star', tool={'k': 'position', 'obj': 'ball'}),
        dict(mode='point', prompt='Point to the glass that is full.', at=2, correct_when='Points to B', tool={'k': 'jug', 'scale': False, 'jugs': [0.2, 1.0, 0.0]}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3', tool={'k': 'fingers', 'n': 5}),
    ],
    "prereq": [
        dict(mode='point', prompt='Point to the circle.', at=2, correct_when='Points to B', tool={'k': 'shapes2d', 'shapes': ['square', 'circle', 'triangle'], 'show': ['vertices']}),
        dict(mode='point', prompt='Point to the shape you can hold.', at=2, correct_when='Points to B (the cube)', tool={'k': 'shapes3d', 'shapes': ['cube'], 'show': ['faces']}),
        dict(mode='point', prompt='Point to the shape that rolls.', at=2, correct_when='Points to B (the sphere)', tool={'k': 'shapes3d', 'shapes': ['cube', 'sphere'], 'show': ['faces']}),
    ],
    "ido": [
        dict(mode='point', prompt='Point to the cubes.', correct_when='Points to A and C', tool={'k': 'shapes3d', 'shapes': ['cube', 'cuboid', 'sphere'], 'show': ['faces']}),
        dict(mode='match', prompt='Move each one to its match.', pairs=[['sphere', 'ball'], ['cylinder', 'can'], ['rectangular prism', 'box']], correct_when='Moves or points each one to its match: sphere to ball; cylinder to can; rectangular prism to box', tool={'k': 'shapes3d', 'shapes': ['sphere', 'cylinder', 'cuboid'], 'show': ['faces']}),
    ],
    "wedo": [
        dict(mode='point', prompt='Point to the cylinders.', correct_when='Points to A and C', tool={'k': 'shapes3d', 'shapes': ['cylinder', 'cone', 'cube'], 'show': ['faces']}),
        dict(mode='hold_up', card='word', prompt='Show the cube card or the rectangular prism card.', choices=['cube', 'cuboid'], answer='cuboid', correct_when='Shows rectangular prism: rectangular prism', tool={'k': 'shapes3d', 'shapes': ['cube', 'cuboid'], 'show': ['faces']}),
        dict(mode='point', prompt='Point to the sphere.', at=2, correct_when='Points to B', tool={'k': 'shapes3d', 'shapes': ['cone', 'sphere', 'cylinder'], 'show': ['faces']}),
        dict(mode='sort', prompt='Move each one to its group.', groups={'blue': ['A', 'C'], 'red': ['B', 'D']}, correct_when='Sorts them: blue: A, C (flat) · red: B, D (solid)', tool={'k': 'sorter', 'items': ['triangle', 'cube', 'circle', 'cylinder'], 'groups': ['flat', 'solid']}),
    ],
    "youdo": [
        dict(mode='point', prompt='Point to the cubes.', correct_when='Points to A and C', tool={'k': 'shapes3d', 'shapes': ['cube', 'cylinder', 'cone'], 'show': ['faces']}),
        dict(mode='point', prompt='Point to the cone.', at=2, correct_when='Points to B', tool={'k': 'shapes3d', 'shapes': ['square pyramid', 'cone', 'sphere'], 'show': ['faces']}),
        dict(mode='hold_up', card='word', prompt='Show the cube card or the rectangular prism card.', choices=['cube', 'cuboid'], answer='cube', correct_when='Shows cube: cube', tool={'k': 'shapes3d', 'shapes': ['cube', 'cuboid'], 'show': ['faces']}),
        dict(mode='sort', prompt='Move each one to its group.', groups={'blue': ['A', 'C', 'E'], 'red': ['B', 'D', 'F']}, correct_when='Sorts them: blue: A, C, E (flat) · red: B, D, F (solid)', tool={'k': 'sorter', 'items': ['square', 'cone', 'hexagon', 'triangular prism', 'triangle', 'cuboid'], 'groups': ['flat', 'solid']}),
        dict(mode='point', prompt='Point to all the pyramids.', correct_when='Points to A and C', tool={'k': 'shapes3d', 'shapes': ['square pyramid', 'cone', 'cube'], 'show': ['faces']}),
        dict(mode='match', prompt='Move each one to its match.', pairs=[['cube', 'dice'], ['cone', 'hat'], ['sphere', 'ball']], correct_when='Moves or points each one to its match: cube to dice; cone to hat; sphere to ball', tool={'k': 'shapes3d', 'shapes': ['cube', 'cone', 'sphere'], 'show': ['faces']}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Rania right?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): No. It is a rectangular prism: not all the faces are squares.', tool={'k': 'shapes3d', 'shapes': ['cube', 'cuboid'], 'show': ['faces']}),
        dict(mode='point', prompt='Point to the answer.', at=2, correct_when='Points to B, the cylinder', tool={'k': 'shapes3d', 'shapes': ['sphere', 'cylinder', 'cube'], 'show': ['faces']}),
    ],
    "exit": [
        dict(mode='point', prompt='Point to the cylinder.', at=2, correct_when='Points to B', tool={'k': 'shapes3d', 'shapes': ['cube', 'cylinder', 'cone'], 'show': ['faces']}),
        dict(mode='hold_up', card='word', prompt='Show the cube card or the rectangular prism card.', choices=['cube', 'cuboid'], answer='cuboid', correct_when='Shows rectangular prism: rectangular prism', tool={'k': 'shapes3d', 'shapes': ['cube', 'cuboid'], 'show': ['faces']}),
    ],
})
