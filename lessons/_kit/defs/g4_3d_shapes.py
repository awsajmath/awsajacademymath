"""Grade 4 · 3D shapes (1.G.A.1).
Sources: WRM Y5 Summer Block 1 (Shape) Step 10 teaching slides, worksheet, answers, true or false, TA pre-teach and its
Guide D teaching guide (Curriculum Hub). A 3D shape is described by its faces, edges and vertices; count them all,
including the ones you cannot see (hidden edges dashed). Pictures redrawn: clean solids (cube, cuboid, square-based and
triangular-based pyramids, triangular prism, cylinder, cone, sphere) with hidden edges dashed, a properties table.
Test formats added: 3-option multiple choice, circle all that apply, true or false with "Explain why".
Year build yb53 (24 Nov)."""
from defs._yb53 import (gd, N, attach, finish_warm, guide, big, fr, pick, wq, Wm, calc, TF, choices, keep_amounts,
                        mc, lines)
from defs._g1_shapes import solid, solids
from defs._yb48 import angle, table

FEV = fr("faces {S} &nbsp;edges {S}") + fr("vertices {S}")
S3 = lambda *n: {"k": "shapes3d", "shapes": list(n)}

WARM4 = [
    calc("7 × 12 =", "84", "Multiplication", "fluency"),
    Wm(wq("Is the angle acute or obtuse?", angle(130, R=80), pick("acute", "obtuse")), "obtuse", "Is a 130° angle acute or obtuse?", "Angles", "last week"),
    calc("7/10 + 20/100 =", "90/100", "Fractions", "last month"),
    calc("4,560 + 2,380 =", "6,940", "Addition", "last term"),
]

L = dict(
    id="G4_3D_shapes", warm_h=30, check_h=46,
    tools=["shapes3d", "shapes2d"],
    grade="Grade 4",
    title="3D shapes",
    ican="I can count the faces, edges and vertices of 3D shapes.",
    ccss="1.G.A.1",
    wrm="WRM Year 5 · Summer Block 1 · Step 10",
    prereq=[
        dict(q=wq("Name the shape.", solid("cube", size=80), "{B}"), a="cube", slide="Name the shape. (a cube)"),
        dict(q=wq("How many sides does a pentagon have?", None, "{B}"), a="5", slide="How many sides does a pentagon have?"),
        dict(q=wq("What shape is each face of a cube?", None, "{B}"), a="square", slide="What shape is each face of a cube?"),
    ],
    intro=dict(
        vocab=[("face", "a flat surface of a 3D shape"), ("edge", "where 2 faces meet"), ("vertex", "a corner where edges meet")],
        svg=solid("cube", size=150),
        rule="A cube has 6 faces, 12 edges and 8 vertices. The dashed lines are edges we cannot see. We count them too.",
        stem="This shape has ___ faces, ___ edges and ___ vertices.",
    ),
    ido=[
        dict(prompt="Count the faces, edges and vertices of the cube.", svg=solid("cube", size=130), work=FEV, a="6, 12, 8",
             notes="Faces: top, bottom, 4 around: 6. Edges: 4 on top, 4 on the bottom, 4 up the sides: 12. Vertices: 4 on top, 4 on the bottom: 8."),
        dict(prompt="Count the faces, edges and vertices of the triangular prism.", svg=solid("prism", size=130), work=FEV, a="5, 9, 6",
             notes="Faces: 2 triangles and 3 rectangles: 5. Edges: 3 on each triangle and 3 joining them: 9. Vertices: 3 on each triangle: 6."),
        dict(prompt="Write the name of each shape.", svg=solids(["cone", "cylinder", "pyramid", "sphere"], size=100),
             work=fr("A {B}") + fr("B {B}") + fr("C {B}") + fr("D {B}"), a="A cone, B cylinder, C square-based pyramid, D sphere",
             notes="Cone: 1 circle face and a point. Cylinder: 2 circle faces. Pyramid: square base, triangles meet at the top. Sphere: round all over."),
    ],
    wedo=[
        dict(prompt="Count the faces, edges and vertices of the square-based pyramid.", svg=solid("pyramid", size=130), work=FEV, a="5, 8, 5",
             notes="Faces: 1 square and 4 triangles: 5. Edges: 4 round the base and 4 up to the top: 8. Vertices: 4 on the base and 1 on top: 5."),
        dict(prompt="Count the faces, edges and vertices of the cuboid. Count the hidden ones too.", svg=solid("cuboid", size=140), work=FEV, a="6, 12, 8",
             notes="Like a cube: 6 faces (3 we see, 3 hidden), 12 edges, 8 vertices. The faces are rectangles."),
        dict(prompt="Look at the sphere. How many edges? How many vertices?", svg=solid("sphere", size=110), work=fr("edges: {S}") + fr("vertices: {S}"), a="0, 0",
             notes="A sphere has 1 curved surface. No faces meet, so no edges and no vertices."),
        dict(prompt="I have 2 flat faces that are circles and 1 curved surface. What am I? Circle it.", work=mc(["cone", "cylinder", "sphere"]), a="b) cylinder",
             notes="A cone has 1 circle. A sphere has none. 2 circles and a curved surface: cylinder."),
    ],
    youdo=[
        dict(stars=1, prompt="Name the shape.", svg=solid("cuboid", size=130), work=fr("It is a {B}"), a="cuboid"),
        dict(stars=1, prompt="Count the faces, edges and vertices of the triangular-based pyramid.", svg=solid("tetra", size=130), work=FEV, a="4, 6, 4"),
        dict(stars=1, prompt="How many faces does a cube have? Circle the answer.", work=mc(["4", "6", "8"]), a="b) 6"),
        dict(stars=2, prompt="Complete the table.", svg=table(["shape", "faces", "edges", "vertices"], [["cube", "6", "?", "8"], ["prism", "5", "9", "?"]], cw=[150, 110, 110, 130], fs=28),
             work=fr("cube edges: {S}") + fr("prism vertices: {S}"), a="12; 6"),
        dict(stars=2, prompt="True or false? All 3D shapes have at least 1 vertex. Explain why.", work=TF + fr("because") + lines(1),
             a="False. A sphere has no vertices."),
        dict(stars=2, prompt="Circle all the shapes with an even number of vertices.", wide=True, svg=solids(["cube", "pyramid", "prism", "tetra"], size=95),
             work=fr("{S}, {S}, {S}"), a="A (8), C (6), D (4)"),
        dict(stars=3, prompt="I have 5 faces. 2 faces are triangles. 3 faces are rectangles. What am I?", work=fr("I am a {B}"), a="triangular prism", multistep=False),
        dict(stars=3, prompt="Mo says a triangular prism has 6 edges. Explain Mo's mistake.", svg=solid("prism", size=110),
             work=fr("Mo is wrong because") + lines(1), a="Mo missed the 3 edges joining the triangles: it has 9 edges."),
    ],
    exit=[
        dict(wide=True, prompt="Complete. A cuboid has", work=fr("{S} faces, {S} edges and {S} vertices."), a="6, 12, 8"),
        dict(wide=True, prompt="True or false? All 3D shapes have at least 1 vertex.", work=TF, a="False. A sphere has none."),
    ],
)
L["student_intro"] = "In this lesson we will count the faces, edges and vertices of 3D shapes."
finish_warm(L, WARM4, "Split 7 × 12 into 7 × 10 + 7 × 2; check the angle with a paper corner; add tenths with a decimal grid; add thousands, hundreds, tens.")

L["guide_src"] = "Guide D · WRM Y5 · Summer · Block 1 · Step 10 · 3-D shapes"
L["guide_url"] = "https://drive.google.com/file/d/1wbhbrpRPnozzR9MoqxXNh2jXjOIir91n/view"
L["guide"] = guide(
    one="A 3D shape is described by its faces, edges and vertices; we count each one, hidden ones too: “This shape has ___ faces, ___ edges and ___ vertices.”",
    dnm="count what you cannot see (dashed edges, the back and bottom). Curved surfaces: a sphere has 0 edges and 0 vertices.",
    model="Real solids to hold, with stickers on faces as they are counted; pictures with hidden edges dashed.",
    avoid="Counting only what the picture shows. Mixing up an edge (a line) and a vertex (a point).",
    strands=["multiplication (fluency)", "angles (last week)", "fractions (last month)", "addition (last term)"],
    checks=["The shape is a cube.", "A pentagon has 5 sides.", "Each face of a cube is a square."],
    gate="if the 3D shape names or 2D face names are not secure, run the TA pre-teach (name and handle the solids) first.",
    vocab=[("face", "a flat surface of a 3D shape"), ("edge", "where 2 faces meet"), ("vertex", "a corner where edges meet")],
    words=["“Touch a face. Run your finger along an edge. Press a vertex.”", "“What can't we see? Turn it over.”",
           "“How do you know you did not miss any?”", "“Count in an order: top, bottom, then around.”"],
    routine="Hold or picture the shape, count faces (top, bottom, around), edges (top, bottom, up), vertices (top, bottom), say the sentence.",
    route=["Recall shape names; sphere is the odd one out (no vertices).", "Cube: point to a face, an edge, a vertex.",
           "Count a cube in an order: 6, 12, 8.", "Triangular prism: 5, 9, 6.", "Square-based pyramid: 5, 8, 5.", "Curved surfaces: sphere, cylinder, cone."],
    ido_watch=["<b>Counts 3 faces of the cube (only the ones seen):</b> “Turn it. What is at the back and bottom?”",
               "<b>Counts vertices as edges:</b> “An edge is a line. A vertex is a point.”"],
    talk="Partner A counts faces with stickers. Partner B counts edges. Together say the sentence. Swap for vertices.",
    wedo_watch=["<b>Counts 4 vertices on the pyramid:</b> “What about the top?”", "<b>Says a sphere has 1 edge:</b> “Is there a line where 2 faces meet?”"],
    stuck="Give the real solid and stickers: one sticker per face, a pen line on each edge (on a wipe-clean shape), a dot on each vertex.",
    indep="Check every student's first ★ problem within 2 minutes. Keep real solids on the tables. Read each question aloud.",
    skip="Protect: count faces, edges and vertices of a cube and a prism. Leave the ★★★ mystery and explain items until counting is secure.",
    exits=["6, 12, 8: counts hidden parts.", "False: reasons about curved surfaces."],
    show="Show a cuboid counted as 3 faces, 9 edges, 7 vertices. “What was missed?” (The hidden ones: 6, 12, 8.)",
    stems="“This shape has ___ faces, ___ edges and ___ vertices.” “I can't see ___, but it is there.”",
    support="Real solids (cube, cuboid, pyramids, prism, cylinder, cone, sphere), stickers, wipe-clean pens.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: face, edge, vertex.",
                      point="Faces are flat surfaces, edges are lines where 2 faces meet, vertices are corners where edges meet. We count the hidden ones too.",
                      ell="Touch a face: “face”. Run a finger along a line: “edge”. Press a corner: “vertex”. Students echo and copy.",
                      student="“A cube has 6 faces, 12 edges and 8 vertices.” Choral, partner, alone.",
                      tier2="Put a sticker on each face of a real cube as you count. Then count the stickers.")

attach(L, {
    "prereq": [
        N("In this problem we name a 3D shape.", "All faces are equal squares: a cube.", ["Look at the faces.", "All squares.", "Cube."], "Frame: “It is a cube.”",
          "Hold a real cube.", "Saying square (2D name). Response: “It is solid: cube.”", tools=[S3("cube")]),
        N("In this problem we count sides.", "Penta means 5: a pentagon has 5 sides.", ["Draw a pentagon.", "Count: 5."], "Frame: “A pentagon has 5 sides.”",
          "Trace a pentagon.", "Writing 6. Response: “Count again, touching each side.”", tools=[{"k": "shapes2d", "shapes": ["pentagon"]}]),
        N("In this problem we name a face.", "Every face of a cube is a square.", ["Look at one face.", "4 equal sides.", "Square."], "Frame: “Each face is a square.”",
          "Print a cube's face on paper.", "Saying cube. Response: “One face is flat: what 2D shape?”", stuck="Gate: if names are not secure, run the TA pre-teach first.", tools=[S3("cube")]),
    ],
    "ido": [
        N("In this problem we count a cube.", "Count in an order so nothing is missed: faces top, bottom, around; edges top, bottom, up; vertices top, bottom.",
          ["Faces: 1 + 1 + 4 = 6.", "Edges: 4 + 4 + 4 = 12.", "Vertices: 4 + 4 = 8."], "Point: “face”, “edge”, “vertex”.", "Use a real cube and stickers.",
          "Writing 3 faces. Response: “What is at the back?”", say="“Top, bottom, then around.”", student="“A cube has 6 faces, 12 edges and 8 vertices.”", tools=[S3("cube")]),
        N("In this problem we count a triangular prism.", "2 triangle faces at the ends and 3 rectangles round the sides.",
          ["Faces: 2 + 3 = 5.", "Edges: 3 + 3 + 3 = 9.", "Vertices: 3 + 3 = 6."], "Frame: “It has ___ faces.”", "Use a real prism.",
          "Writing 6 edges (only the triangles). Response: “What joins the 2 triangles?”", tools=[S3("triangular prism")]),
        N("In this problem we name shapes.", "Use the faces: circles and curved surfaces, or a square base with triangles.",
          ["A: 1 circle and a point: cone.", "B: 2 circles: cylinder.", "C: square base: square-based pyramid.", "D: sphere."], "Frame: “A is a ___ because ___.”",
          "Hold each real shape.", "Calling the cylinder a circle. Response: “It is solid: cylinder.”", tools=[S3("cone", "cylinder", "square pyramid", "sphere")]),
    ],
    "wedo": [
        N("In this problem we count a pyramid.", "1 square base and 4 triangles meeting at the top.", ["Faces: 1 + 4 = 5.", "Edges: 4 + 4 = 8.", "Vertices: 4 + 1 = 5."],
          "Frame: “It has ___ vertices.”", "Use a real pyramid.", "Forgetting the top vertex. Response: “Press the top.”", tools=[S3("square pyramid")]),
        N("In this problem we count hidden faces.", "We see 3 faces; 3 more are hidden. A cuboid counts like a cube.", ["Faces: 6.", "Edges: 12.", "Vertices: 8."],
          "Frame: “I can't see ___, but it is there.”", "Turn a real box over.", "Writing 3, 9, 7. Response: “Turn it: what is behind?”", tools=[S3("cuboid")]),
        N("In this problem we look at a sphere.", "A sphere has 1 curved surface and no faces meet, so 0 edges and 0 vertices.", ["Edges: 0.", "Vertices: 0."],
          "Frame: “A sphere has no edges.”", "Roll a ball; feel for edges.", "Writing 1. Response: “Is there a line or a corner?”", tools=[S3("sphere")]),
        N("In this problem we solve a mystery.", "2 circle faces and a curved surface: cylinder.", ["Cone: 1 circle.", "Sphere: 0.", "Cylinder: 2. Circle b)."],
          "Read each choice aloud.", "Hold each solid and count circles.", "Circling cone. Response: “How many circles does a cone have?”", tools=[S3("cone", "cylinder", "sphere")]),
    ],
    "youdo": [
        N("In this problem we name a shape.", "6 rectangle faces: a cuboid.", ["Look at the faces.", "Rectangles.", "Cuboid."], "Frame: “It is a cuboid.”", "Hold a box.",
          "Saying rectangle. Response: “It is solid.”", tell="“Look at the faces.”", tools=[S3("cuboid")]),
        N("In this problem we count a triangular-based pyramid.", "4 triangle faces.", ["Faces: 4.", "Edges: 3 + 3 = 6.", "Vertices: 3 + 1 = 4."],
          "Frame: “It has ___ faces.”", "Use a real one.", "Writing 3 faces. Response: “What is underneath?”", tell="“Count the base too.”", tools=[S3("triangular pyramid")]),
        N("In this problem we choose the answer.", "A cube has 6 faces.", ["Top, bottom: 2.", "Around: 4.", "Circle b) 6."], "Read each choice aloud.", "Use a cube and stickers.",
          "Circling 8 (vertices). Response: “Faces, not corners.”", tell="“Faces: flat surfaces.”", tools=[S3("cube")]),
        N("In this problem we complete a table.", "Cube edges: 12. Prism vertices: 6.", ["Cube: 4 + 4 + 4 = 12 edges.", "Prism: 3 + 3 = 6 vertices."],
          "Frame: “A cube has 12 edges.”", "Use real solids.", "Mixing columns. Response: “Read the column title.”", tell="“Read the top of each column.”", tools=[S3("cube", "triangular prism")]),
        N("In this problem we check a statement.", "A sphere has no vertices, so it is false.", ["Think of a sphere.", "No corners.", "False."],
          "Frame: “It is false because ___.”", "Roll a ball.", "Circling true. Response: “Can you find a corner on a ball?”", tell="“Think of every 3D shape.”", tools=[S3("sphere")]),
        N("In this problem we circle all that apply.", "Count vertices: cube 8, pyramid 5, prism 6, triangular pyramid 4. Even: 8, 6, 4.",
          ["A: 8, even.", "B: 5, odd.", "C: 6, even.", "D: 4, even."], "Frame: “___ has an even number.”", "Count with real solids.",
          "Circling 1 only. Response: “Check every shape.”", tell="“Count each one. Circle all the even ones.”", tools=[S3("cube", "square pyramid", "triangular prism", "triangular pyramid")]),
        N("In this problem we solve a mystery.", "2 triangles and 3 rectangles: a triangular prism.", ["Triangles at the ends.", "Rectangles round the sides.", "Triangular prism."],
          "Frame: “I am a ___.”", "Hold a prism.", "Saying pyramid. Response: “A pyramid has 1 base.”", tell="“Picture the faces.”", reveals="Reasons from properties.", tools=[S3("triangular prism")]),
        N("In this problem we find Mo's mistake.", "Mo counted only the 2 triangles' edges (6). 3 more edges join the triangles: 9.",
          ["Triangle edges: 3 + 3 = 6.", "Joining edges: 3.", "9 edges."], "Frame: “Mo forgot ___.”", "Run a finger along each edge of a prism.",
          "Agreeing with Mo. Response: “Count the long edges too.”", tell="“Count every edge.”", reveals="Checks counting. Skip if overloaded.", tools=[S3("triangular prism")]),
    ],
    "exit": [
        N("In this problem we count a cuboid.", "6, 12, 8.", ["Hidden parts count."], "Read the question aloud.", "Read aloud.",
          "Writing 3, 9, 7. Note it; do not correct now.", reveals="Counts hidden parts."),
        N("In this problem we check a statement.", "False.", ["A sphere has none."], "Read the question aloud.", "Read aloud.",
          "Circling true. Note it for tomorrow.", reveals="Reasons about curved surfaces."),
    ],
})
keep_amounts(L)
