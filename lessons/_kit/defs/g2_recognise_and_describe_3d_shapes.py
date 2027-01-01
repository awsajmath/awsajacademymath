"""Grade 2 · Recognise and describe 3D shapes.
Sources: WRM Y3 Summer Block 4 (Shape) Step 9 teaching slides, worksheet, answers, true or false, TA pre-teach and its
Guide D teaching guide (Curriculum Hub). Name cube, rectangular prism (WRM: rectangular prism), sphere, cylinder, cone, pyramid
and triangular prism; describe them by faces (flat surfaces), edges (where 2 faces meet) and vertices (where edges
meet); count hidden faces too; a cube is a special rectangular prism. Nets and volume are not taught here.
Support-block lesson: the site lists no CCSS code; it serves 2.G.A.1 (the G2 Geometry test asks to name a cube).
Test formats practised: write the name, circle all, circle 1 answer (a, b, c), complete a table, True / False,
Explain why. Pictures are our own 3D drawings (hidden edges dashed). Year build yb57."""
from defs._yb47 import N, attach, finish_warm, guide, gd, wq, fr, frs, big, calc, Wm, TF, pick, trk
from defs._yb38 import mc
from defs._yb36 import finish, dtable
from defs._g1_shapes import solid, solids
from defs._yb57 import pshape, row

S3 = lambda *names: {"k": "shapes3d", "shapes": list(names)}
FEV = frs("{B} faces", "{B} edges", "{B} vertices")

WARM4 = [
    calc("4 × 5 =", "20", "Times tables", "fluency"),
    Wm(wq("Count in 4s.", trk([4, 8, 12, None], cell=70, h=62, fs=32)), "16", "4, 8, 12, ___", "Times tables", "last month"),
    Wm(wq("Write the number of sides.", pshape("hexagon", 60)) + big("{B} sides"), "6", "How many sides does a hexagon have?", "2D shapes", "last week"),
    dict(q='<p class="big">45 + 38 =</p>', a="83", slide="45 + 38 = ___ (column method)", strand="Add 2-digit numbers",
         when="last term", calc=True),
]

L = dict(
    id="G2_Recognise_and_describe_3D_shapes", warm_h=30, check_h=46,
    tools=["shapes3d", "shapes2d", "cubes"],
    grade="Grade 2",
    title="Recognize and describe 3D shapes",
    slug="g2-recognise-and-describe-3d-shapes",  # old title "Recognise and describe 3D shapes" (UK spelling): the slug keeps the live URL
    ican="I can name 3D shapes and count their faces, edges and vertices.",
    ccss="",
    wrm="WRM Year 3 · Summer Block 4 · Step 9",
    prereq=[
        dict(q=wq("Circle the 3D shape.", row([pshape("square", 120), solid("cube", 150, "blue"), pshape("circle", 100)], gap=30)) + mc(["A", "B", "C"]),
             a="b) B (the cube)", slide="Which shape is 3D?"),
        dict(q=wq("Circle the shape of this face.", pshape("square", 80)) + f'<p class="frame">{pick("square", "circle", "triangle")}</p>', a="square",
             slide="What shape is this face?"),
        dict(q=wq("Write the number of sides.", pshape("rectangle", 60)) + big("{B} sides"), a="4", slide="How many sides does a rectangle have?"),
    ],
    intro=dict(
        vocab=[("face", "a flat surface of a 3D shape"), ("edge", "where 2 faces meet"), ("vertex", "a corner where edges meet (2 or more: vertices)")],
        svg=solid("cube", 190, "blue"),
        rule="Hold the shape. Touch each face, run a finger along each edge, tap each vertex. Count them all, the hidden ones too.",
        stem="A ___ has ___ faces, ___ edges and ___ vertices.",
    ),
    ido=[
        dict(prompt="Count the faces, edges and vertices of the cube.", svg=solid("cube", 160, "blue"), work=FEV, a="6 faces, 12 edges, 8 vertices",
             notes="We see 3 faces; 3 are hidden (back, left, bottom): 6. Edges: 4 on top, 4 on the bottom, 4 up the sides: 12. Vertices: 4 on top, 4 on the bottom: 8."),
        dict(prompt="Count the faces of the rectangular prism.", svg=solid("cuboid", 180, "orange"), work=fr("{B} faces"), a="6",
             notes="Open the box: front and back, top and bottom, 2 ends. 6 faces, even though we only see 3."),
    ],
    wedo=[
        dict(prompt="Write the name of each shape.", svg=solids(["cube", "sphere", "cylinder"], size=110), wide=True,
             work=fr("A is a {B}. B is a {B}. C is a {B}."), a="A cube, B sphere, C cylinder"),
        dict(prompt="Count the faces, edges and vertices of the pyramid.", svg=solid("pyramid", 160, "green", yaw=-30, pitch=34), work=FEV, a="5 faces, 8 edges, 5 vertices"),
        dict(prompt="Circle all the shapes with a curved surface.", svg=solids(["cube", "cone", "sphere", "pyramid", "cylinder"], size=90), wide=True,
             work="", a="B, C and E"),
        dict(prompt="Eman says: “A cube has 6 faces, 9 edges and 8 vertices.” Circle True or False.", svg=solid("cube", 140, "purple"), work=TF,
             a="False. A cube has 12 edges."),
    ],
    youdo=[
        dict(stars=1, prompt="Write the name of the shape.", svg=solid("sphere", 140, "pink"), work=fr("It is a {B}."), a="sphere"),
        dict(stars=1, prompt="Count the flat faces of the cylinder.", svg=solid("cylinder", 140, "yellow"), work=fr("{B} flat faces"), a="2"),
        dict(stars=1, prompt="Circle the cylinder.", svg=solids(["cone", "cylinder", "sphere"], size=100), work=mc(["A", "B", "C"]), a="b) B"),
        dict(stars=2, prompt="Count the faces, edges and vertices.", svg=solid("prism", 160, "orange"), work=FEV, a="5 faces, 9 edges, 6 vertices"),
        dict(stars=2, prompt="Complete the table.", wide=True,
             svg=dtable(["Shape", "Faces", "Edges", "Vertices"], [["rectangular prism", None, None, None], ["pyramid", None, None, None]],
                        widths=[250, 120, 120, 140], rh=62, fs=26), work="", a="Rectangular prism 6, 12, 8. Pyramid 5, 8, 5."),
        dict(stars=2, prompt="Circle all the shapes with only flat faces.", svg=solids(["cube", "cone", "pyramid", "sphere", "cuboid"], size=90), wide=True,
             work="", a="A, C and E"),
        dict(stars=3, prompt="Hamad says: “A cube is a square.” Circle True or False. Explain why.", svg=solid("cube", 130, "green"),
             work=TF + fr(f"A cube is a {pick('2D', '3D')} shape. Its faces are {{B}}."), a="False. 3D. Squares."),
        dict(stars=3, prompt="I have 6 faces, 12 edges and 8 vertices. All my faces are squares. What am I? Circle.", svg="",
             work=mc(["cube", "pyramid", "cylinder"]), a="a) cube"),
    ],
    exit=[
        dict(wide=True, prompt="Count the faces, edges and vertices.", svg=solid("cuboid", 210, "blue"), work=FEV, a="6 faces, 12 edges, 8 vertices"),
        dict(wide=True, prompt="Write the name of the shape.", svg=solid("cone", 130, "orange"), work=fr("It is a {B}."), a="cone"),
    ],
)
L["student_intro"] = "In this lesson we will name 3D shapes. We count their faces, edges and vertices."
finish_warm(L, WARM4, "Make 4 groups of 5 with cubes; count in 4s on a hundred square; trace a hexagon card; add with base ten.")

L["guide_src"] = "Guide D · WRM Y3 · Summer · Block 4 · Step 9 · Recognize and describe 3-D shapes"
L["guide_url"] = "https://drive.google.com/file/d/1lW1FLaHIDGGy_o-hIzebT-3Y1AUoEPTV/view"
L["guide"] = guide(
    one="We name 3D shapes and describe them by faces, edges and vertices: “A ___ has ___ faces, ___ edges and ___ vertices.”",
    dnm="count ALL the faces, the hidden ones too (a cube has 6, not 3). Face = flat surface; edge = where 2 faces meet; vertex = where edges meet. Use 3D names for solids (cube, not square).",
    model="Real plastic solids to hold and turn; a box opened up flat to count hidden faces.",
    avoid="Describing a solid from a picture without holding one. Calling a cube a square or a sphere a circle. Nets and volume (later).",
    strands=["times tables (fluency)", "count in 4s (last month)", "2D shapes (last week)", "add 2-digit numbers (last term)"],
    checks=["Picks the 3D shape.", "Names a square face.", "A rectangle has 4 sides."],
    gate="if a student calls a cube a square, stop and let them hold the solid and a square card: “The face is a square; the solid is a cube.”",
    vocab=[("face", "a flat surface of a 3D shape"), ("edge", "where 2 faces meet"), ("vertex", "a corner where edges meet (2 or more: vertices)")],
    words=["“Hold it. What is this shape called?”", "“Point to a flat face. Point to a curved surface.”", "“Run your finger along an edge.”",
           "“How many faces? Let's open it up to check.”"],
    routine="Hold it, touch each face, trace each edge, tap each vertex, count, say the stem.",
    route=["Hold and name each solid.", "Point to a flat face and a curved surface.", "Trace an edge; tap a vertex.",
           "Count all the faces, the hidden ones too.", "Count edges: top, bottom, sides. Count vertices: top, bottom.", "Then sort: flat faces only, or a curved surface."],
    ido_watch=["<b>Counts 3 faces on a cube:</b> “Turn it around. Open it up. Count all 6.”", "<b>Mixes edge and vertex:</b> “Edge = a line. Vertex = a corner point.”"],
    talk="Partner A holds the solid and touches each face; partner B counts and records. Swap for edges.",
    wedo_watch=["<b>Cube with 9 edges:</b> “4 on top, 4 on the bottom, 4 up the sides: 12.”", "<b>Says a cylinder has no curved surface:</b> “Roll it. Does it roll?”"],
    stuck="Put a sticker on each face as you count it, or a dot on each vertex with a dry-wipe pen.",
    indep="Check every student's first ★ problem within 2 minutes. A tub of solids on each table. Read each question aloud.",
    skip="Protect: names, faces, edges, vertices of a cube and rectangular prism. Leave the triangular prism and the table until faces are secure.",
    exits=["Rectangular prism: 6 faces, 12 edges, 8 vertices.", "Names a cone."],
    show="Hold up a rectangular prism. “Describe it: faces, edges, vertices. How do you know?”",
    stems="“A ___ is a 3D shape.” “A ___ has ___ flat faces.” “A ___ has ___ edges and ___ vertices.” “A cube is a special rectangular prism.”",
    support="Plastic 3D shapes, a cereal box to open, stickers, mini whiteboards.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: face, edge, vertex.",
                      point="A 3D shape has flat faces; 2 faces meet at an edge; edges meet at a vertex. Counting them describes the shape.",
                      ell="Touch a face: “face”. Run a finger along an edge: “edge”. Tap a corner: “vertex”. Students copy on their own cube.",
                      student="“A cube has 6 faces, 12 edges and 8 vertices.” Rehearse: choral, partner, on your own.",
                      tier2="Give a real cube; count one property at a time with stickers.",
                      watch="Students who only count the faces they can see. Response: “Turn it around. Count the hidden faces too.”")

TC = "“Count the hidden ones too.”"
attach(L, {
    "prereq": [
        N("In this problem we find a 3D shape.", "A cube is solid (3D); the square and circle are flat (2D).", ["Look at each.", "Which is solid?", "Circle b."],
          "Frame: “B is a 3D shape.”", "Hold a cube and a square card.", "Circling the square. Response: “Can you hold it? Is it flat?”", tools=[S3("cube")],
          stuck="Gate: if 2D and 3D are mixed, hold real solids and flat cards first."),
        N("In this problem we name a face.", "The face has 4 equal sides: a square.", ["Count the sides: 4.", "All equal.", "Circle square."], "Word cards: square, circle, triangle.",
          "Press a cube face on paper and trace it.", "Circling circle. Response: “Count the sides.”", tools=[S3("cube")]),
        N("In this problem we count sides.", "A rectangle has 4 sides.", ["Trace each side.", "Write 4."], "Frame: “A rectangle has 4 sides.”",
          "Trace with a finger.", "Writing 2. Response: “Count all 4 sides.”", tools=[{"k": "shapes2d", "shapes": ["rectangle"]}]),
    ],
    "ido": [
        N("In this problem we describe a cube.", "We see 3 faces but a cube has 6; edges are 4 top, 4 bottom, 4 sides: 12; vertices 4 top, 4 bottom: 8.",
          ["Count the faces we see: 3.", "Turn it: 3 hidden. 6 faces.", "Edges: 4, 4, 4: 12.", "Vertices: 4 and 4: 8."],
          "Touch, trace, tap as you count.", "A real cube with a sticker on each counted face.", "Saying 3 faces. Response: " + TC,
          say="“How many faces? Let's turn it to check.”", student="“A cube has 6 faces, 12 edges and 8 vertices.”", tools=[S3("cube")]),
        N("In this problem we count the faces of a rectangular prism.", "Front and back, top and bottom, 2 ends: 6 faces.",
          ["Count the faces we see: 3.", "Name the hidden ones: back, bottom, end.", "6 faces."], "Frame: “A rectangular prism has 6 faces.”",
          "Open a cereal box flat and count.", "Writing 3. Response: " + TC, tools=[S3("cuboid")]),
    ],
    "wedo": [
        N("In this problem we name 3 shapes.", "Cube (6 square faces), sphere (curved, no faces), cylinder (2 circle faces, curved surface).",
          ["Look at A.", "Write its name.", "Do B and C."], "Word bank: cube, sphere, cylinder.", "Match real solids to the pictures.",
          "Writing square for A. Response: “Is it flat or solid?”", tools=[S3("cube", "sphere", "cylinder")]),
        N("In this problem we describe a pyramid.", "A square base and 4 triangle faces: 5 faces; 4 base edges and 4 up to the top: 8 edges; 4 base vertices and 1 top: 5.",
          ["Faces: 1 base, 4 sides.", "Edges: 4 at the bottom, 4 up.", "Vertices: 4 and 1."], "Partners: A touches, B counts.",
          "Real pyramid with stickers.", "Forgetting the base. Response: " + TC, tools=[S3("square pyramid")]),
        N("In this problem we circle all the shapes with a curved surface.", "Cone, sphere and cylinder roll: they have a curved surface.",
          ["Check each: does it roll?", "Circle B, C and E."], "Read “circle all”: more than 1 answer.", "Roll real solids on the desk.",
          "Missing the cone. Response: “Does it roll?”", tools=[S3("cone", "sphere", "cylinder")]),
        N("In this problem we check Eman's idea.", "A cube has 12 edges, not 9, so Eman is wrong.", ["Count the edges: 4, 4, 4.", "12, not 9.", "Circle False."],
          "Frame: “It is false. A cube has 12 edges.”", "Mark each edge with a pen.", "Circling True. Response: “Count top, bottom, sides.”", tools=[S3("cube")]),
    ],
    "youdo": [
        N("In this problem we name a sphere.", "Round all over, no flat faces: a sphere.", ["1. Look: round all over.", "2. Write sphere."], "Frame: “It is a sphere.”",
          "Hold a ball.", "Writing circle. Response: “A circle is flat. This is solid.”", tell="“Use the 3D name.”", tools=[S3("sphere")]),
        N("In this problem we count the flat faces of a cylinder.", "A cylinder has 2 flat faces (circles), top and bottom; the rest is a curved surface, not a face.",
          ["1. Find the top circle: 1.", "2. Turn it: the bottom circle: 2.", "3. Write 2."],
          "Frame: “A cylinder has 2 flat faces.”", "Hold a real cylinder; press each end on paper.", "Writing 1 or 3. Response: " + TC + " “Is the curved part flat?”",
          tell=TC, tools=[S3("cylinder")]),
        N("In this problem we choose the cylinder.", "B has 2 circle faces and a curved surface: a cylinder (an assessment format: circle 1 answer).",
          ["1. Look at each shape.", "2. Find 2 circle faces.", "3. Circle b."], "Read the choices aloud.", "Match a real cylinder.",
          "Circling the cone. Response: “How many circle faces?”", tell="“A cylinder has 2 circle faces.”", tools=[S3("cylinder", "cone")]),
        N("In this problem we describe a triangular prism.", "★★ 2 triangle faces and 3 rectangle faces: 5; edges 3, 3 and 3: 9; vertices 3 and 3: 6.",
          ["1. Count the faces.", "2. Count the edges.", "3. Count the vertices."], "Frame: “It has 5 faces, 9 edges and 6 vertices.”",
          "Real prism with stickers.", "Counting only the faces we see. Response: " + TC, tell="“One thing at a time.”", tools=[S3("triangular prism")]),
        N("In this problem we complete a table.", "★★ Rectangular prism 6, 12, 8; pyramid 5, 8, 5.", ["1. Do the rectangular prism row.", "2. Do the pyramid row."],
          "Read the headings aloud.", "Give the real solids.", "Writing in the wrong column. Response: “Read the heading.”", tell="“Fill one row at a time.”",
          tools=[S3("cuboid", "square pyramid")]),
        N("In this problem we circle all the shapes with only flat faces.", "★★ Cube, pyramid and rectangular prism have only flat faces; the cone and sphere are curved.",
          ["1. Check each: any curved surface?", "2. Circle A, C and E."], "Frame: “It has only flat faces.”", "Roll each real solid.",
          "Circling the cone. Response: “Does it roll?”", tell="“There can be more than 1 answer.”", tools=[S3("cube", "square pyramid", "cone")]),
        N("In this problem we explain Hamad's mistake.", "★★★ A cube is 3D; each of its faces is a square (2D).", ["1. Circle False.", "2. Circle 3D.", "3. Write squares."],
          "Frame: “A cube is 3D. Its faces are squares.”", "Hold a cube and a square card side by side.", "Writing square. Response: “The face is a square.”",
          tell="“Solid or flat?”", reveals="Keeps 2D and 3D words apart. Skip if overloaded.", tools=[S3("cube")]),
        N("In this problem we solve a shape riddle.", "★★★ 6 square faces, 12 edges, 8 vertices: a cube.", ["1. Read the clues.", "2. Circle a."],
          "Read the riddle aloud.", "Check each real solid against the clues.", "Circling pyramid. Response: “How many faces has a pyramid?”",
          tell="“Check every clue.”", reveals="Uses properties to name. Skip if overloaded.", tools=[S3("cube")]),
    ],
    "exit": [
        N("In this problem we describe a rectangular prism.", "6 faces, 12 edges, 8 vertices.", ["Count each."], "Read the question aloud.",
          "Allow a real box.", "Writing 3 faces. Note it.", reveals="Counts hidden faces and edges."),
        N("In this problem we name a cone.", "1 circle face, a curved surface, 1 point: a cone.", ["Write the name."], "Read aloud.", "Read aloud.",
          "Writing triangle. Note it.", reveals="Uses 3D names."),
    ],
})
finish(L)

# ---------- 26 Nov: visual / concrete support card on every problem; warm-up guides (def-only) ----------
from lessons import _gd as _G26  # noqa: E402


def _S(c, v, s, t):
    return _G26(support=dict(concrete=c, visual=v, say=s, tools=t))


def _add_support(L, cards):
    for k, lst in cards.items():
        assert len(lst) == len(L[k]), (L["id"], k, len(lst), len(L[k]))
        for p, c in zip(L[k], lst):
            p["guide"] = p.get("guide", "") + c


S3F = lambda name: {"k": "shapes3d", "shape": name, "show": ["faces", "edges", "vertices", "faces2d"]}
DESC = lambda name, real, f, e, v, how: _S([f"Hold a real {real}.", "Put a sticker on each face as you count.", "Run a finger along each edge; dot each vertex."],
                                           [f"Draw the {real}: dash the hidden edges.", how], f"“A {real} has {f} faces, {e} edges and {v} vertices.”", [S3F(name)])
NAME = lambda shapes, say: _S(["Hold each real solid.", "Roll it, stand it, touch the faces.", "Match it to its word card."], ["Point to each picture.", "Say its name with the word card."], say,
                              [{"k": "shapes3d", "shapes": shapes}])
_add_support(L, {
    "prereq": [
        _S(["Hold a cube and a square card.", "Which can stand up and be held? The cube."], ["Look at each picture.", "Shading and depth show a solid."], "“A 3D shape is solid. A 2D shape is flat.”",
           [{"k": "shapes3d", "shape": "cube"}, {"k": "shapes2d", "shapes": ["square", "circle"]}]),
        _S(["Press a cube face on paper and trace it.", "Count the sides: 4, all equal."], ["Trace each side with a finger.", "4 equal sides: a square."], "“The face is a square.”",
           [{"k": "shapes2d", "shape": "square", "show": ["sides"]}]),
        _S(["Trace a rectangle card with a finger.", "Count each side: 4."], ["Number the sides 1, 2, 3, 4."], "“A rectangle has 4 sides.”", [{"k": "shapes2d", "shape": "rectangle", "show": ["sides"]}]),
    ],
    "ido": [DESC("cube", "cube", 6, 12, 8, "Count the edges: 4 on top, 4 on the bottom, 4 up the sides."),
            _S(["Open a cereal box flat.", "Count the faces: 6."], ["Draw the box. Name the hidden faces: back, bottom, end.", "3 seen + 3 hidden = 6."], "“A rectangular prism has 6 faces.”",
               [S3F("cuboid")])],
    "wedo": [NAME(["cube", "sphere", "cylinder"], "“A cube, a sphere, a cylinder.”"),
             DESC("square pyramid", "pyramid", 5, 8, 5, "Count the edges: 4 at the bottom, 4 up to the top."),
             _S(["Roll each real solid on the desk.", "The ones that roll have a curved surface."], ["Color the curved surface on each picture."], "“Does it roll?”",
                [{"k": "shapes3d", "shapes": ["cone", "sphere", "cylinder"]}]),
             DESC("cube", "cube", 6, 12, 8, "Count the edges: 4, 4, 4: 12, not 9.")],
    "youdo": [NAME(["sphere"], "“It is round all over: a sphere.”"),
              _S(["Hold a real cylinder.", "Press each end on paper: 2 circles."], ["Color the top and bottom circles.", "Count: 2 flat faces."], "“The curved part is not flat.”", [S3F("cylinder")]),
              NAME(["cone", "cylinder", "sphere"], "“A cylinder has 2 circle faces.”"),
              DESC("triangular prism", "triangular prism", 5, 9, 6, "Count the faces: 2 triangles and 3 rectangles."),
              _S(["Hold a box and a pyramid.", "Count faces, then edges, then vertices for each."], ["Fill one row at a time.", "Check each number on the 3D tool."], "“One thing at a time.”",
                 [S3F("cuboid"), S3F("square pyramid")]),
              _S(["Roll each real solid.", "The ones that do not roll have only flat faces."], ["Look for a curved surface in each picture.", "Ring the shapes with none."], "“Only flat faces: it does not roll.”",
                 [{"k": "shapes3d", "shapes": ["cube", "square pyramid", "cuboid", "cone"]}]),
              _S(["Hold a cube and a square card.", "Press a cube face on the card: they match."], ["Draw the cube and one face beside it.", "Label: cube (3D), square (2D)."], "“A cube is 3D. Its faces are squares.”",
                 [S3F("cube")]),
              _S(["Hold a cube, a pyramid and a cylinder.", "Check each clue on each solid."], ["Cross out a shape when a clue does not fit."], "“Check every clue.”", [S3F("cube")])],
    "exit": [DESC("cuboid", "rectangular prism", 6, 12, 8, "Count the edges: 4 on top, 4 on the bottom, 4 up the sides."), NAME(["cone"], "“1 circle face and a point: a cone.”")],
})

L["warm4_guides"] = [
    _G26(intro="In this box we multiply 4 by 5.", steps=["Count in 5s 4 times.", "5, 10, 15, 20.", "Write 20."], point="4 × 5 is 4 groups of 5: 4 jumps of 5 make 20.",
         ell="Frame: “4 fives are 20.”", tier2="4 hands of 5 fingers.", watch="Writing 9 (added). Response: “× means groups of.”", tools=[{"k": "equalgroups", "groups": 4, "each": 5}],
         support=dict(concrete=["Make 4 towers of 5 cubes.", "Count in 5s: 20."], visual=["Draw 4 jumps of 5.", "Read the end: 20."], say="“4 groups of 5 is 20.”",
                      tools=[{"k": "numberline", "from": 0, "to": 25, "step": 5, "labels": "all", "jumps": [[0, 5, "5"], [5, 10, "5"], [10, 15, "5"], [15, 20, "5"]]}])),
    _G26(intro="In this box we count in 4s.", steps=["Say 4, 8, 12.", "Add 4: 16.", "Write 16."], point="Each step adds 4 more.",
         ell="Frame: “After 12 comes 16.”", tier2="Towers of 4 cubes.", watch="Writing 13. Response: “Jump 4, not 1.”",
         tools=[{"k": "numberline", "from": 0, "to": 20, "step": 1, "labels": "all", "jumps": [[0, 4, "+4"], [4, 8, "+4"], [8, 12, "+4"], [12, 16, "+4"]]}],
         support=dict(concrete=["Build towers of 4 cubes.", "Count in 4s: 4, 8, 12, 16."], visual=["Shade 4, 8, 12, 16 on a hundred square."], say="“4 more each time.”",
                      tools=[{"k": "hundred", "multiples": 4, "window": [1, 20]}])),
    _G26(intro="In this box we count the sides of a hexagon.", steps=["Put a finger on 1 side.", "Count each side once: 6.", "Write 6."], point="A hexagon has 6 sides; hexa means 6.",
         ell="Frame: “A hexagon has 6 sides.”", tier2="A hexagon card to trace.", watch="Writing 5 or 7. Response: “Mark the side you start on.”",
         tools=[{"k": "shapes2d", "shape": "hexagon", "show": ["sides"]}],
         support=dict(concrete=["Trace a hexagon pattern block.", "Put a counter on each side: 6."], visual=["Number each side 1 to 6."], say="“Count each side once.”",
                      tools=[{"k": "patternblocks", "pieces": ["hexagon"]}])),
    _G26(intro="In this box we add 45 and 38.", steps=["Add 5 to make 50.", "Add 3 more: 53.", "Add the tens: 53 + 30 = 83."], point="We make the next ten with the ones first, then add the tens.",
         ell="Frame: “45 and 38 make 83.”", tier2="Base 10: exchange 10 ones for 1 ten.", watch="Writing 73. Response: “13 ones is 1 ten and 3.”",
         tools=[{"k": "column", "op": "+", "a": 45, "b": 38}],
         support=dict(concrete=["Make 45 and 38 with base 10.", "Join the cubes: 13. Swap 10 cubes for 1 rod.", "Count: 83."], visual=["Draw a number line from 45.", "Jump 5, then 3, then 30."],
                      say="“Ones first: make the next ten. Then the tens.”", tools=[{"k": "numberline", "from": 40, "to": 90, "step": 5, "labels": "all", "jumps": [[45, 75, "+30"], [75, 80, "+5"], [80, 83, "+3"]]}])),
]

# ---------- best tools (best-tools wave G2; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# The 3D shape to turn first, then its net, then its faces as 2D shapes.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "equalgroups", "groups": 4, "each": 5}, {"k": "numberline", "from": 0, "to": 25, "step": 5, "labels": "all", "jumps": [[0, 5, "5"], [5, 10, "5"], [10, 15, "5"], [15, 20, "5"]]}, {"k": "array", "rows": 4, "cols": 5}],
        [{"k": "numberline", "from": 0, "to": 20, "step": 1, "labels": "all", "jumps": [[0, 4, "+4"], [4, 8, "+4"], [8, 12, "+4"], [12, 16, "+4"]]}, {"k": "hundred", "multiples": 4, "window": [1, 20]}, {"k": "equalgroups", "groups": 4, "each": 4, "total": "?", "answer": 16}],
        [{"k": "shapes2d", "shape": "hexagon", "show": ["sides"]}, {"k": "patternblocks", "pieces": ["hexagon"]}, {"k": "geoboard", "size": 5, "shapes": [[[1, 0], [3, 0], [4, 2], [3, 4], [1, 4], [0, 2]]], "show": ["sides"]}],
        [{"k": "column", "op": "+", "a": 45, "b": 38}, {"k": "numberline", "from": 40, "to": 90, "step": 5, "labels": "all", "jumps": [[45, 75, "+30"], [75, 80, "+5"], [80, 83, "+3"]]}, {"k": "base10", "a": 45, "b": 38, "op": "+"}],
    ],
    "prereq": [
        [{"k": "shapes3d", "shapes": ["cube"]}, {"k": "nets", "shape": "cube"}, {"k": "shapes2d", "shapes": ["square", "circle"]}],
        [{"k": "shapes3d", "shapes": ["cube"]}, {"k": "nets", "shape": "cube"}, {"k": "shapes2d", "shape": "square", "show": ["sides"]}],
        [{"k": "shapes2d", "shapes": ["rectangle"]}, {"k": "dots"}],
    ],
    "ido": [
        [{"k": "shapes3d", "shapes": ["cube"]}, {"k": "nets", "shape": "cube"}, {"k": "shapes2d", "shapes": ["square"], "show": ["sides"]}],
        [{"k": "shapes3d", "shapes": ["cuboid"]}, {"k": "nets", "shape": "cuboid"}, {"k": "shapes2d", "shapes": ["rectangle", "square"], "show": ["sides"]}],
    ],
    "wedo": [
        [{"k": "shapes3d", "shapes": ["cube", "sphere", "cylinder"]}, {"k": "nets", "shape": "cube"}, {"k": "shapes2d", "shapes": ["square"], "show": ["sides"]}],
        [{"k": "shapes3d", "shapes": ["square pyramid"]}, {"k": "nets", "shape": "square pyramid"}, {"k": "shapes2d", "shapes": ["square", "triangle"], "show": ["sides"]}],
        [{"k": "shapes3d", "shapes": ["cone", "sphere", "cylinder"]}, {"k": "shapes2d", "shapes": ["circle"], "show": ["sides"]}],
        [{"k": "shapes3d", "shapes": ["cube"]}, {"k": "nets", "shape": "cube"}, {"k": "shapes2d", "shapes": ["square"], "show": ["sides"]}],
    ],
    "youdo": [
        [{"k": "shapes3d", "shapes": ["sphere"]}, {"k": "shapes2d", "shapes": ["circle"]}],
        [{"k": "shapes3d", "shapes": ["cylinder"]}, {"k": "shapes2d", "shapes": ["circle"], "show": ["sides"]}],
        [{"k": "shapes3d", "shapes": ["cylinder", "cone"]}, {"k": "shapes2d", "shapes": ["circle"], "show": ["sides"]}],
        [{"k": "shapes3d", "shapes": ["triangular prism"]}, {"k": "nets", "shape": "triangular prism"}, {"k": "shapes2d", "shapes": ["triangle", "rectangle"], "show": ["sides"]}],
        [{"k": "shapes3d", "shapes": ["cuboid", "square pyramid"]}, {"k": "nets", "shape": "cuboid"}, {"k": "shapes2d", "shapes": ["rectangle", "square"], "show": ["sides"]}],
        [{"k": "shapes3d", "shapes": ["cube", "square pyramid", "cone"]}, {"k": "nets", "shape": "cube"}, {"k": "shapes2d", "shapes": ["square"], "show": ["sides"]}],
        [{"k": "shapes3d", "shapes": ["cube"]}, {"k": "nets", "shape": "cube"}, {"k": "shapes2d", "shapes": ["square"], "show": ["sides"]}],
        [{"k": "shapes3d", "shapes": ["cube"]}, {"k": "nets", "shape": "cube"}, {"k": "shapes2d", "shapes": ["square"], "show": ["sides"]}],
    ],
    "exit": [
        [{"k": "shapes3d", "shape": "cuboid", "show": ["faces", "edges", "vertices", "faces2d"]}, {"k": "nets", "shape": "cuboid"}, {"k": "shapes2d", "shapes": ["rectangle", "square"], "show": ["sides"]}],
        [{"k": "shapes3d", "shapes": ["cone"]}, {"k": "shapes2d", "shapes": ["circle"], "show": ["sides"]}],
    ],
})
# the Visual / concrete support card's own tools: (concrete_tool, visual_tool) per problem
set_support_tools(L, {
    "warm": [
        ({"k": "equalgroups", "groups": 4, "each": 5}, {"k": "numberline", "from": 0, "to": 25, "step": 5, "labels": "all", "jumps": [[0, 5, "5"], [5, 10, "5"], [10, 15, "5"], [15, 20, "5"]]}),
        ({"k": "equalgroups", "groups": 4, "each": 4, "total": "?", "answer": 16}, {"k": "hundred", "multiples": 4, "window": [1, 20]}),
        ({"k": "shapes2d", "shape": "hexagon", "show": ["sides"]}, {"k": "patternblocks", "pieces": ["hexagon"]}),
        ([{"k": "base10", "a": 45, "b": 38, "op": "+"}, {"k": "bundles", "tens": 4, "ones": 5}], {"k": "numberline", "from": 40, "to": 90, "step": 5, "labels": "all", "jumps": [[45, 75, "+30"], [75, 80, "+5"], [80, 83, "+3"]]}),
    ],
    "prereq": [
        ({"k": "shapes3d", "shape": "cube"}, {"k": "shapes2d", "shapes": ["square", "circle"]}),
        ({"k": "shapes2d", "shape": "square", "show": ["sides"]}, {"k": "shapes3d", "shapes": ["cube"]}),
        ({"k": "shapes2d", "shape": "rectangle", "show": ["sides"]}, [{"k": "geoboard", "size": 5, "shapes": [[[0, 0], [4, 0], [4, 2], [0, 2]]], "show": ["sides"]}, {"k": "shapes2d", "shapes": ["rectangle"]}]),
    ],
    "ido": [
        ({"k": "shapes3d", "shape": "cube", "show": ["faces", "edges", "vertices", "faces2d"]}, {"k": "shapes2d", "shapes": ["square"], "show": ["sides"]}),
        ({"k": "shapes3d", "shape": "cuboid", "show": ["faces", "edges", "vertices", "faces2d"]}, {"k": "shapes2d", "shapes": ["rectangle", "square"], "show": ["sides"]}),
    ],
    "wedo": [
        ({"k": "shapes3d", "shapes": ["cube", "sphere", "cylinder"]}, {"k": "shapes2d", "shapes": ["square"], "show": ["sides"]}),
        ({"k": "shapes3d", "shape": "square pyramid", "show": ["faces", "edges", "vertices", "faces2d"]}, {"k": "shapes2d", "shapes": ["square", "triangle"], "show": ["sides"]}),
        ({"k": "shapes3d", "shapes": ["cone", "sphere", "cylinder"]}, {"k": "shapes2d", "shapes": ["circle"], "show": ["sides"]}),
        ({"k": "shapes3d", "shape": "cube", "show": ["faces", "edges", "vertices", "faces2d"]}, {"k": "shapes2d", "shapes": ["square"], "show": ["sides"]}),
    ],
    "youdo": [
        ({"k": "shapes3d", "shapes": ["sphere"]}, {"k": "shapes2d", "shapes": ["circle"]}),
        ({"k": "shapes3d", "shape": "cylinder", "show": ["faces", "edges", "vertices", "faces2d"]}, {"k": "shapes2d", "shapes": ["circle"], "show": ["sides"]}),
        ({"k": "shapes3d", "shapes": ["cylinder", "cone"]}, {"k": "shapes2d", "shapes": ["circle"], "show": ["sides"]}),
        ({"k": "shapes3d", "shape": "triangular prism", "show": ["faces", "edges", "vertices", "faces2d"]}, {"k": "shapes2d", "shapes": ["triangle", "rectangle"], "show": ["sides"]}),
        ({"k": "shapes3d", "shape": "cuboid", "show": ["faces", "edges", "vertices", "faces2d"]}, {"k": "shapes2d", "shapes": ["rectangle", "square"], "show": ["sides"]}),
        ({"k": "shapes3d", "shapes": ["cube", "square pyramid", "cone"]}, {"k": "shapes2d", "shapes": ["square"], "show": ["sides"]}),
        ({"k": "shapes3d", "shape": "cube", "show": ["faces", "edges", "vertices", "faces2d"]}, {"k": "shapes2d", "shapes": ["square"], "show": ["sides"]}),
        ({"k": "shapes3d", "shapes": ["cube"]}, {"k": "shapes2d", "shapes": ["square"], "show": ["sides"]}),
    ],
    "exit": [
        ({"k": "shapes3d", "shape": "cuboid", "show": ["faces", "edges", "vertices", "faces2d"]}, {"k": "shapes2d", "shapes": ["rectangle", "square"], "show": ["sides"]}),
        ({"k": "shapes3d", "shapes": ["cone"]}, {"k": "shapes2d", "shapes": ["circle"], "show": ["sides"]}),
    ],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 4 × 5 with your number cards.', choices=[10, 20, 30], answer=20, correct_when='Shows 20 (the number cards): 20', tool={'k': 'equalgroups', 'groups': 4, 'each': 5}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[15, 16, 17], answer=16, correct_when='Shows 16 (the number cards): 16', tool={'k': 'numberline', 'from': 0, 'to': 20, 'step': 1, 'labels': 'all', 'jumps': [[0, 4, '+4'], [4, 8, '+4'], [8, 12, '+4'], [12, 16, '+4']]}),
        dict(mode='hold_up', card='fingers', prompt='Show how many sides on your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'shapes2d', 'shape': 'hexagon', 'show': ['sides']}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 45 + 38 with your number cards.', choices=[82, 83, 84], answer=83, correct_when='Shows 83 (the number cards): 83', tool={'k': 'numberline', 'from': 40, 'to': 90, 'step': 5, 'labels': 'all', 'jumps': [[45, 75, '+30'], [75, 80, '+5'], [80, 83, '+3']]}),
    ],
    "prereq": [
        dict(mode='say', prompt='Tell me the name of the shape.', frame='It is a ___.', correct_when='Says it (or points while the adult says it): b) B (the cube)', tool={'k': 'shapes3d', 'shapes': ['cube']}),
        dict(mode='say', prompt='Tell me the name of the shape.', frame='It is a ___.', correct_when='Says it (or points while the adult says it): square', tool={'k': 'shapes3d', 'shapes': ['cube']}),
        dict(mode='hold_up', card='fingers', prompt='Show how many sides on your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'shapes2d', 'shapes': ['rectangle']}),
    ],
    "ido": [
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ faces.', 'choices': [5, 6, 7], 'answer': 6, 'card': 'fingers'}, {'prompt': '___ edges.', 'choices': [11, 12, 13], 'answer': 12, 'card': 'number'}, {'prompt': '___ vertices.', 'choices': [7, 8, 9], 'answer': 8, 'card': 'fingers'}], correct_when='Says 6 faces, 12 edges, 8 vertices (or holds up the number cards): 6 faces, 12 edges, 8 vertices', tool={'k': 'shapes3d', 'shapes': ['cube']}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'shapes3d', 'shapes': ['cuboid']}),
    ],
    "wedo": [
        dict(mode='say', prompt='Tell me the name of the shape.', frame='It is a ___.', correct_when='Says it (or points while the adult says it): A cube, B sphere, C cylinder', tool={'k': 'shapes3d', 'shapes': ['cube', 'sphere', 'cylinder']}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ faces.', 'choices': [4, 5, 6], 'answer': 5, 'card': 'fingers'}, {'prompt': '___ edges.', 'choices': [7, 8, 9], 'answer': 8, 'card': 'fingers'}, {'prompt': '___ vertices.', 'choices': [4, 5, 6], 'answer': 5, 'card': 'fingers'}], correct_when='Says 5 faces, 8 edges, 5 vertices (or holds up the number cards): 5 faces, 8 edges, 5 vertices', tool={'k': 'shapes3d', 'shapes': ['square pyramid']}),
        dict(mode='tap', card='word', prompt='Point to all the shapes with a curved surface.', choices=['A', 'B', 'C', 'D', 'E'], answers=['B', 'C', 'E'], correct_when='Points to B, C and E', tool={'k': 'shapes3d', 'shapes': ['cone', 'sphere', 'cylinder']}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='false', correct_when='Shows false: False. A cube has 12 edges.', tool={'k': 'shapes3d', 'shapes': ['cube']}),
    ],
    "youdo": [
        dict(mode='say', prompt='Tell me the name of the shape.', frame='It is a ___.', correct_when='Says it (or points while the adult says it): sphere', tool={'k': 'shapes3d', 'shapes': ['sphere']}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 (fingers or the 2 card): 2', tool={'k': 'shapes3d', 'shapes': ['cylinder']}),
        dict(mode='tap', card='word', prompt='Point to the right answer.', choices=['A', 'B', 'C'], answer='B', correct_when='Points to or taps B: b) B', tool={'k': 'shapes3d', 'shapes': ['cylinder', 'cone']}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ faces.', 'choices': [4, 5, 6], 'answer': 5, 'card': 'fingers'}, {'prompt': '___ edges.', 'choices': [8, 9, 10], 'answer': 9, 'card': 'fingers'}, {'prompt': '___ vertices.', 'choices': [5, 6, 7], 'answer': 6, 'card': 'fingers'}], correct_when='Says 5 faces, 9 edges, 6 vertices (or holds up the number cards): 5 faces, 9 edges, 6 vertices', tool={'k': 'shapes3d', 'shapes': ['triangular prism']}),
        dict(mode='say', prompt='Tell me your answer.', frame='Rectangular prism 6, 12, ___.', correct_when='Says it (or points while the adult says it): Rectangular prism 6, 12, 8. Pyramid 5, 8, 5.', tool={'k': 'shapes3d', 'shapes': ['cuboid', 'square pyramid']}),
        dict(mode='tap', card='word', prompt='Point to all the shapes with only flat faces.', choices=['A', 'B', 'C', 'D', 'E'], answers=['A', 'C', 'E'], correct_when='Points to A, C and E', tool={'k': 'shapes3d', 'shapes': ['cube', 'square pyramid', 'cone']}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='false', correct_when='Shows false: False. 3D. Squares.', tool={'k': 'shapes3d', 'shapes': ['cube']}),
        dict(mode='say', prompt='Tell me your answer.', frame='a) ___.', correct_when='Says it (or points while the adult says it): a) cube', tool={'k': 'shapes3d', 'shapes': ['cube']}),
    ],
    "exit": [
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ faces.', 'choices': [5, 6, 7], 'answer': 6, 'card': 'fingers'}, {'prompt': '___ edges.', 'choices': [11, 12, 13], 'answer': 12, 'card': 'number'}, {'prompt': '___ vertices.', 'choices': [7, 8, 9], 'answer': 8, 'card': 'fingers'}], correct_when='Says 6 faces, 12 edges, 8 vertices (or holds up the number cards): 6 faces, 12 edges, 8 vertices', tool={'k': 'shapes3d', 'shape': 'cuboid', 'show': ['faces', 'edges', 'vertices', 'faces2d']}),
        dict(mode='say', prompt='Tell me the name of the shape.', frame='It is a ___.', correct_when='Says it (or points while the adult says it): cone', tool={'k': 'shapes3d', 'shapes': ['cone']}),
    ],
})
