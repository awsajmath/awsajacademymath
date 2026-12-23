"""Grade 4 · 3D shapes (1.G.A.1).
Sources: WRM Y5 Summer Block 1 (Shape) Step 10 teaching slides, worksheet, answers, true or false, TA pre-teach and its
Guide D teaching guide (Curriculum Hub). A 3D shape is described by its faces, edges and vertices; count them all,
including the ones you cannot see (hidden edges dashed). Pictures redrawn: clean solids (cube, rectangular prism, square-based and
triangular pyramids, triangular prism, cylinder, cone, sphere) with hidden edges dashed, a properties table.
Test formats added: 3-option multiple choice, circle all that apply, true or false with "Explain why".
Year build yb53 (24 Nov)."""
from defs._yb53 import (gd, N, attach, finish_warm, guide, big, fr, pick, wq, Wm, calc, TF, choices, keep_amounts,
                        mc, lines)
from defs._g1_shapes import solid, solids
from defs._yb48 import angle, table

FEV = fr("faces {S} &nbsp;edges {S}") + fr("vertices {S}")
S3 = lambda *n: {"k": "shapes3d", "shapes": list(n)}

WARM4 = [
    calc("7 × 8 =", "56", "Multiplication", "fluency"),
    Wm(wq("Is the angle acute or obtuse?", angle(130, R=80), pick("acute", "obtuse")), "obtuse", "Is a 130° angle acute or obtuse?", "Angles", "last week"),
    Wm(wq("Circle the bigger fraction.", None, pick("1/3", "1/5")), "1/3", "Which is bigger: 1/3 or 1/5?", "Fractions", "earlier grade"),
    calc("456 + 238 =", "694", "Addition", "last term"),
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
        dict(q=wq("Name the shape.", solid("cube", size=80), "{B}"), a="cube", slide="Name the shape."),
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
        dict(prompt="Count the faces, edges and vertices of the rectangular prism. Count the hidden ones too.", svg=solid("cuboid", size=140), work=FEV, a="6, 12, 8",
             notes="Like a cube: 6 faces (3 we see, 3 hidden), 12 edges, 8 vertices. The faces are rectangles."),
        dict(prompt="Look at the sphere. How many edges? How many vertices?", svg=solid("sphere", size=110), work=fr("edges: {S}") + fr("vertices: {S}"), a="0, 0",
             notes="A sphere has 1 curved surface. No faces meet, so no edges and no vertices."),
        dict(prompt="I have 2 flat faces that are circles and 1 curved surface. What am I? Circle it.", work=mc(["cone", "cylinder", "sphere"]), a="b) cylinder",
             notes="A cone has 1 circle. A sphere has none. 2 circles and a curved surface: cylinder."),
    ],
    youdo=[
        dict(stars=1, prompt="Name the shape.", svg=solid("cuboid", size=130), work=fr("It is a {B}"), a="rectangular prism"),
        dict(stars=1, prompt="Count the faces, edges and vertices of the triangular pyramid.", svg=solid("tetra", size=130), work=FEV, a="4, 6, 4"),
        dict(stars=1, prompt="How many faces does a cube have? Circle the answer.", work=mc(["4", "6", "8"]), a="b) 6"),
        dict(stars=2, prompt="Complete the table.", svg=table(["shape", "faces", "edges", "vertices"], [["cube", "6", "?", "8"], ["prism", "5", "9", "?"]], cw=[150, 110, 110, 130], fs=28),
             work=fr("cube edges: {S}") + fr("prism vertices: {S}"), a="12; 6"),
        dict(stars=2, prompt="True or false? All 3D shapes have at least 1 vertex. Explain why.", work=TF + fr("because") + lines(1),
             a="False. A sphere has no vertices. A cylinder has none too."),
        dict(stars=2, prompt="Circle all the shapes with an even number of vertices.", wide=True, svg=solids(["cube", "pyramid", "prism", "tetra"], size=95),
             work=fr("{S}, {S}, {S}"), a="A (8), C (6), D (4)"),
        dict(stars=3, prompt="I have 5 faces. 2 faces are triangles. 3 faces are rectangles. What am I?", work=fr("I am a {B}"), a="triangular prism", multistep=False),
        dict(stars=3, prompt="Mo says a triangular prism has 6 edges. Explain Mo's mistake.", svg=solid("prism", size=110),
             work=fr("Mo is wrong because") + lines(1), a="Mo missed the 3 edges joining the triangles: it has 9 edges."),
    ],
    exit=[
        dict(wide=True, prompt="Complete. A rectangular prism has", work=fr("{S} faces, {S} edges and {S} vertices."), a="6, 12, 8"),
        dict(wide=True, prompt="True or false? All 3D shapes have at least 1 vertex.", work=TF, a="False. A sphere has none."),
    ],
)
L["student_intro"] = "In this lesson we will count the faces, edges and vertices of 3D shapes."
finish_warm(L, WARM4, "Split 7 × 8 into 5 × 8 + 2 × 8; check the angle with a paper corner; compare 1/3 and 1/5 with fraction strips; add hundreds, tens, ones.")

L["guide_src"] = "Guide D · WRM Y5 · Summer · Block 1 · Step 10 · 3-D shapes"
L["guide_url"] = "https://drive.google.com/file/d/1wbhbrpRPnozzR9MoqxXNh2jXjOIir91n/view"
L["guide"] = guide(
    one="A 3D shape is described by its faces, edges and vertices; we count each one, hidden ones too: “This shape has ___ faces, ___ edges and ___ vertices.”",
    dnm="count what you cannot see (dashed edges, the back and bottom). Curved surfaces: a sphere has 0 edges and 0 vertices.",
    model="Real solids to hold, with stickers on faces as they are counted; pictures with hidden edges dashed.",
    avoid="Counting only what the picture shows. Mixing up an edge (a line) and a vertex (a point).",
    strands=["multiplication (fluency)", "angles (last week)", "fractions (earlier grade)", "addition (last term)"],
    checks=["The shape is a cube.", "A pentagon has 5 sides.", "Each face of a cube is a square."],
    gate="if the 3D shape names or 2D face names are not secure, run the instructional assistant pre-teach (name and handle the solids) first.",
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
    show="Show a rectangular prism counted as 3 faces, 9 edges, 7 vertices. “What was missed?” (The hidden ones: 6, 12, 8.)",
    stems="“This shape has ___ faces, ___ edges and ___ vertices.” “I can't see ___, but it is there.”",
    support="Real solids (cube, rectangular prism, pyramids, prism, cylinder, cone, sphere), stickers, wipe-clean pens.",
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
          "Print a cube's face on paper.", "Saying cube. Response: “One face is flat: what 2D shape?”", stuck="Gate: if names are not secure, run the instructional assistant pre-teach first.", tools=[S3("cube")]),
    ],
    "ido": [
        N("In this problem we count a cube.", "Count in an order so nothing is missed: faces top, bottom, around; edges top, bottom, up; vertices top, bottom.",
          ["Faces: 1 + 1 + 4 = 6.", "Edges: 4 + 4 + 4 = 12.", "Vertices: 4 + 4 = 8."], "Point: “face”, “edge”, “vertex”.", "Use a real cube and stickers.",
          "Writing 3 faces. Response: “What is at the back?”", say="“Top, bottom, then around.”", student="“A cube has 6 faces, 12 edges and 8 vertices.”", tools=[S3("cube")]),
        N("In this problem we count a triangular prism.", "2 triangle faces at the ends and 3 rectangles around the sides.",
          ["Faces: 2 + 3 = 5.", "Edges: 3 + 3 + 3 = 9.", "Vertices: 3 + 3 = 6."], "Frame: “It has ___ faces.”", "Use a real prism.",
          "Writing 6 edges (only the triangles). Response: “What joins the 2 triangles?”", tools=[S3("triangular prism")]),
        N("In this problem we name shapes.", "Use the faces: circles and curved surfaces, or a square base with triangles.",
          ["A: 1 circle and a point: cone.", "B: 2 circles: cylinder.", "C: square base: square-based pyramid.", "D: sphere."], "Frame: “A is a ___ because ___.”",
          "Hold each real shape.", "Calling the cylinder a circle. Response: “It is solid: cylinder.”", tools=[S3("cone", "cylinder", "square pyramid", "sphere")]),
    ],
    "wedo": [
        N("In this problem we count a pyramid.", "1 square base and 4 triangles meeting at the top.", ["Faces: 1 + 4 = 5.", "Edges: 4 + 4 = 8.", "Vertices: 4 + 1 = 5."],
          "Frame: “It has ___ vertices.”", "Use a real pyramid.", "Forgetting the top vertex. Response: “Press the top.”", tools=[S3("square pyramid")]),
        N("In this problem we count hidden faces.", "We see 3 faces; 3 more are hidden. A rectangular prism counts like a cube.", ["Faces: 6.", "Edges: 12.", "Vertices: 8."],
          "Frame: “I can't see ___, but it is there.”", "Turn a real box over.", "Writing 3, 9, 7. Response: “Turn it: what is behind?”", tools=[S3("cuboid")]),
        N("In this problem we look at a sphere.", "A sphere has 1 curved surface and no faces meet, so 0 edges and 0 vertices.", ["Edges: 0.", "Vertices: 0."],
          "Frame: “A sphere has no edges.”", "Roll a ball; feel for edges.", "Writing 1. Response: “Is there a line or a corner?”", tools=[S3("sphere")]),
        N("In this problem we solve a mystery.", "2 circle faces and a curved surface: cylinder.", ["Cone: 1 circle.", "Sphere: 0.", "Cylinder: 2. Circle b)."],
          "Read each choice aloud.", "Hold each solid and count circles.", "Circling cone. Response: “How many circles does a cone have?”", tools=[S3("cone", "cylinder", "sphere")]),
    ],
    "youdo": [
        N("In this problem we name a shape.", "6 rectangle faces: a rectangular prism.", ["Look at the faces.", "Rectangles.", "Rectangular prism."], "Frame: “It is a rectangular prism.”", "Hold a box.",
          "Saying rectangle. Response: “It is solid.”", tell="“Look at the faces.”", tools=[S3("cuboid")]),
        N("In this problem we count a triangular pyramid.", "4 triangle faces.", ["Faces: 4.", "Edges: 3 + 3 = 6.", "Vertices: 3 + 1 = 4."],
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
        N("In this problem we solve a mystery.", "2 triangles and 3 rectangles: a triangular prism.", ["Triangles at the ends.", "Rectangles around the sides.", "Triangular prism."],
          "Frame: “I am a ___.”", "Hold a prism.", "Saying pyramid. Response: “A pyramid has 1 base.”", tell="“Picture the faces.”", reveals="Reasons from properties.", tools=[S3("triangular prism")]),
        N("In this problem we find Mo's mistake.", "Mo counted only the 2 triangles' edges (6). 3 more edges join the triangles: 9.",
          ["Triangle edges: 3 + 3 = 6.", "Joining edges: 3.", "9 edges."], "Frame: “Mo forgot ___.”", "Run a finger along each edge of a prism.",
          "Agreeing with Mo. Response: “Count the long edges too.”", tell="“Count every edge.”", reveals="Checks counting. Skip if overloaded.", tools=[S3("triangular prism")]),
    ],
    "exit": [
        N("In this problem we count a rectangular prism.", "6, 12, 8.", ["Hidden parts count."], "Read the question aloud.", "Read aloud.",
          "Writing 3, 9, 7. Note it; do not correct now.", reveals="Counts hidden parts."),
        N("In this problem we check a statement.", "False.", ["A sphere has none."], "Read the question aloud.", "Read aloud.",
          "Circling true. Note it for tomorrow.", reveals="Reasons about curved surfaces."),
    ],
})
keep_amounts(L)


# ---- 27 Nov (QA qw7): Visual / concrete support card on every problem, warm-up wording and tools (pre-loaded)
from lessons import _gd as _gd0


def _sup(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _add_support(L, sup):
    for sec, lst in sup.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            g = p.get("guide", "")
            kw = dict(getattr(g, "kw", {}) or {})
            if kw:
                kw.setdefault("tools", s["tools"]); kw["support"] = s
                p["guide"] = gd(**kw)
            else:
                p["guide"] = g + _gd0(support=s)


F3 = lambda *n: {"k": "shapes3d", "shapes": list(n), "show": ["faces", "edges", "vertices"]}
_add_support(L, {
    "prereq": [
        _sup(["Hold a real cube (a dice or a box).", "Touch each face: all squares, all the same size.", "Say: “It is a cube.”"],
             ["Look at the picture.", "Trace the front face: a square.", "All 6 faces are equal squares."],
             "“A cube is solid. Every face is the same square.”", [S3("cube")]),
        _sup(["Make a pentagon with 5 straws or sticks.", "Touch and count each side: 1, 2, 3, 4, 5."],
             ["Draw a pentagon.", "Number each side as you count it."],
             "“Penta means 5. A pentagon has 5 sides.”", [{"k": "shapes2d", "shapes": ["pentagon"], "show": ["sides"]}]),
        _sup(["Press a cube onto paper and draw around one face.", "Count its sides: 4 equal sides.", "It is a square."],
             ["Open the cube's net: 6 squares.", "Point to one face: a square."],
             "“A face is flat. A cube's flat face is a square.”", [{"k": "shapes3d", "shape": "cube", "show": ["faces2d"]}]),
    ],
    "ido": [
        _sup(["Hold a real cube. Put a sticker on each face as you count: 6.", "Run a finger along each edge: top 4, bottom 4, up 4: 12.",
              "Press each corner: top 4, bottom 4: 8."],
             ["Look at the dashed lines: hidden edges.", "Count in an order: top, bottom, around.", "Write 6, 12, 8."],
             "“Count in an order, so we do not miss any. Hidden ones count too.”", [F3("cube")]),
        _sup(["Hold a triangular prism (or a cheese box).", "Stickers: 2 triangle faces and 3 rectangle faces: 5.",
              "Edges: 3 on each triangle and 3 long ones: 9. Vertices: 3 on each triangle: 6."],
             ["Trace the 2 triangles in one color.", "Trace the 3 long edges in another color.", "Count: 5 faces, 9 edges, 6 vertices."],
             "“The 3 long edges join the 2 triangles. Count them too.”", [F3("triangular prism")]),
        _sup(["Hold each real shape: cone, cylinder, pyramid, ball.", "Feel the flat faces and the curved surfaces.", "Match each one to A, B, C, D."],
             ["Draw the flat faces under each picture: 1 circle, 2 circles, a square and 4 triangles, none.", "Name each shape."],
             "“The flat faces tell us the name.”", [{"k": "shapes3d", "shapes": ["cone", "cylinder", "square pyramid", "sphere"], "show": ["faces2d"], "hideNames": True}]),
    ],
    "wedo": [
        _sup(["Hold a square-based pyramid.", "Stickers on faces: 1 square and 4 triangles: 5.", "Edges: 4 round the base, 4 up: 8. Vertices: 4 on the base, 1 on top: 5."],
             ["Trace the base edges in one color, the slant edges in another.", "Dot each vertex. Count: 5."],
             "“Do not forget the vertex at the top.”", [F3("square pyramid")]),
        _sup(["Hold a box (rectangular prism). Turn it over.", "Put a sticker on each face: 6.", "Count edges 4 + 4 + 4 = 12. Vertices 4 + 4 = 8."],
             ["Look at the dashed lines: the hidden edges.", "Count the 3 faces we see and the 3 hidden: 6."],
             "“A rectangular prism counts like a cube: 6, 12, 8.”", [F3("cuboid")]),
        _sup(["Hold a ball. Run a finger all over it.", "Is there a line where 2 faces meet? No: 0 edges.", "Is there a corner? No: 0 vertices."],
             ["Look at the sphere picture.", "No straight lines, no corners."],
             "“A sphere has 1 curved surface. No edges, no vertices.”", [F3("sphere")]),
        _sup(["Hold a cone, a cylinder and a ball.", "Count the circle faces: cone 1, cylinder 2, ball 0.", "2 circles: the cylinder."],
             ["Draw the flat faces of each shape.", "Find the one with 2 circles."],
             "“Count the flat circle faces.”", [{"k": "shapes3d", "shapes": ["cone", "cylinder", "sphere"], "show": ["faces2d"]}]),
    ],
    "youdo": [
        _sup(["Hold a cereal box.", "Touch each face: all rectangles.", "Say: “It is a rectangular prism.”"],
             ["Trace one face: a rectangle.", "Rectangle faces: rectangular prism."],
             "“A rectangular prism has rectangle faces.”", [{"k": "shapes3d", "shape": "cuboid", "show": ["faces2d"]}]),
        _sup(["Hold a triangular pyramid.", "Stickers: 4 triangle faces.", "Edges: 3 on the base, 3 up: 6. Vertices: 3 on the base, 1 on top: 4."],
             ["Dot each vertex in the picture.", "Trace each edge. Count: 4, 6, 4."],
             "“Count the base too.”", [F3("triangular pyramid")]),
        _sup(["Hold a cube. Put a sticker on each face.", "Count the stickers: 6."],
             ["Draw the cube's net: 6 squares.", "Count the squares."],
             "“Faces are flat surfaces, not corners.”", [{"k": "shapes3d", "shape": "cube", "show": ["faces", "net"]}]),
        _sup(["Hold a cube: count the edges 4 + 4 + 4 = 12.", "Hold a prism: count the vertices 3 + 3 = 6."],
             ["Point to the column title first.", "Fill one gap at a time."],
             "“Read the top of the column. Then count.”", [F3("cube", "triangular prism")]),
        _sup(["Hold a ball.", "Look for a corner: there is none."],
             ["Draw a sphere.", "Can you dot a vertex? No."],
             "“One shape with no vertices makes it false.”", [F3("sphere")]),
        _sup(["Hold each shape. Dot the vertices with a sticker.", "Count: cube 8, pyramid 5, prism 6, triangular pyramid 4.", "Even numbers: 8, 6, 4."],
             ["Write the vertex number under each picture.", "Circle the even numbers."],
             "“Even numbers make pairs: 4, 6, 8.”", [F3("cube", "square pyramid", "triangular prism", "triangular pyramid")]),
        _sup(["Take 2 paper triangles and 3 paper rectangles.", "Fold them into a solid.", "It is a triangular prism."],
             ["Draw the net: 3 rectangles in a row, a triangle at each side.", "Name the shape."],
             "“2 triangle faces at the ends: a triangular prism.”", [{"k": "shapes3d", "shape": "triangular prism", "show": ["net"], "hideNames": True}]),
        _sup(["Hold a prism. Run a finger around each triangle: 3 + 3 = 6.", "Now run along the 3 long edges.", "6 + 3 = 9 edges."],
             ["Color the triangle edges red, the long edges blue.", "Count all of them: 9."],
             "“Mo missed the 3 long edges.”", [F3("triangular prism")]),
    ],
    "exit": [
        _sup(["Hold a box. Stickers on faces: 6.", "Edges 12, vertices 8."], ["Count the dashed edges too."],
             "“Hidden faces, edges and vertices count.”", [F3("cuboid")]),
        _sup(["Hold a ball. Feel for a corner: none."], ["Picture a sphere: no vertices."],
             "“A sphere has 0 vertices.”", [F3("sphere")]),
    ],
})

L["warm4_guides"] = [
    gd(intro="In this box we multiply 7 × 8.", steps=["Find 5 × 8 = 40.", "Add 2 more eights: 16.", "40 + 16 = 56."],
       point="7 × 8 means 7 groups of 8. 5 eights are 40 and 2 more eights are 16, so 56.", ell="Frame: “7 groups of 8 is 56.”",
       tier2="Read the chart down the 8 column to row 7.", watch="Writing 54 or 63. Response: “Count 7 groups of 8.”",
       tools=[{"k": "multchart", "hit": [7, 8], "col": 8}, {"k": "array", "rows": 7, "cols": 8, "showTotal": True}],
       support=_sup(["Make 7 rows of 8 counters.", "Count 5 rows: 40. Add 2 rows: 56."], ["Draw a 7 by 8 array.", "Split it after 5 rows: 40 + 16."],
                    "“5 eights and 2 eights make 7 eights.”", [{"k": "array", "rows": 7, "cols": 8, "split": 5, "showTotal": True}])),
    gd(intro="In this box we sort a 130° angle.", steps=["Compare it with a square corner.", "It is wider than a right angle.", "Circle obtuse."],
       point="A right angle is 90°. 130° is more than 90° and less than 180°, so it is obtuse.", ell="Frame: “It is bigger than a right angle. It is obtuse.”",
       tier2="Hold a paper corner on the angle.", watch="Circling acute. Response: “Is it smaller or bigger than the paper corner?”",
       tools=[{"k": "angle", "deg": 130, "hideDeg": False}],
       support=_sup(["Fold a paper square corner: a right angle.", "Put it on the angle: the angle opens wider.", "Wider than a right angle: obtuse."],
                    ["Draw a right angle on top in a color.", "See the extra opening past 90°."],
                    "“Obtuse is bigger than a right angle.”", [{"k": "angle", "deg": 130}])),
    gd(intro="In this box we compare 1/3 and 1/5.", steps=["Show 1 whole cut into 3 equal parts.", "Show the same whole cut into 5.", "1 third is bigger. Circle 1/3."],
       point="The same whole cut into fewer equal parts makes bigger parts, so 1/3 is bigger than 1/5.", ell="Frame: “1/3 is bigger than 1/5.”",
       tier2="Lay a 1/3 strip under a 1/5 strip.", watch="Circling 1/5 because 5 is bigger. Response: “More parts, so each part is smaller.”",
       tools=[{"k": "fractionlines", "dens": [3, 5], "marks": ["1/3", "1/5"]}],
       support=_sup(["Fold one paper strip into 3 equal parts, another into 5.", "Lay 1 part of each side by side.", "The third is longer."],
                    ["Draw 2 equal bars: one in 3 parts, one in 5.", "Shade 1 part of each. Compare."],
                    "“Fewer parts, bigger parts.”", [{"k": "fractionbar", "den": 3, "shaded": 1}, {"k": "fractionbar", "den": 5, "shaded": 1}])),
    gd(intro="In this box we add 456 + 238.", steps=["Ones: 6 + 8 = 14. Write 4, regroup 1 ten.", "Tens: 5 + 3 + 1 = 9.", "Hundreds: 4 + 2 = 6. Write 694."],
       point="We add ones, tens and hundreds. 14 ones is 1 ten and 4 ones, so 1 ten goes to the tens.", ell="Frame: “456 + 238 = 694.”",
       tier2="Base 10 on a place value chart.", watch="Writing 6,814 or 684. Response: “14 ones is 1 ten and 4 ones.”",
       tools=[{"k": "column", "op": "+", "a": 456, "b": 238}],
       support=_sup(["Build 456 and 238 with base 10.", "Put the ones together: 14. Swap 10 ones for 1 ten.", "Count: 6 hundreds, 9 tens, 4 ones."],
                    ["Number line: 456, jump 200 to 656, jump 30 to 686, jump 8 to 694."],
                    "“10 ones make 1 ten.”", [{"k": "pvchart", "cols": ["H", "T", "O"], "digits": "456"},
                                              {"k": "numberline", "from": 450, "to": 700, "step": 50, "open": True, "jumps": [[456, 656, "+200"], [656, 686, "+30"], [686, 694, "+8"]]}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g


# ---- best tools (BESTTOOLS.md, Tim 27 Nov): 2-3 ranked tools per problem, pre-loaded; support card concrete/visual tools ----
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "hit": [7, 8], "col": 8}, {"k": "array", "rows": 7, "cols": 8, "showTotal": True}, {"k": "countingstick", "step": 8}],
        [{"k": "angle", "deg": 130, "hideDeg": False}, {"k": "protractor", "deg": 130}],
        [{"k": "fractionlines", "dens": [3, 5], "marks": ["1/3", "1/5"]}, {"k": "fractionstrips", "dens": [1, 3, 5], "line": "1/3"}, {"k": "fractionbar", "den": 3, "shaded": 1}],
        [{"k": "column", "op": "+", "a": 456, "b": 238}, {"k": "base10", "a": 456, "b": 238, "op": "+"}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": "456"}],
    ],
    "prereq": [
        [{"k": "shapes3d", "shapes": ["cube"]}, {"k": "nets", "shape": "cube"}, {"k": "shapehunt", "mode": "3d", "shapes": ["cube"], "overlay": True}],
        [{"k": "shapes2d", "shapes": ["pentagon"]}, {"k": "geoboard", "size": 5}],
        [{"k": "shapes3d", "shapes": ["cube"]}, {"k": "nets", "shape": "cube"}, {"k": "shapehunt", "mode": "3d", "shapes": ["cube"], "overlay": True}],
    ],
    "ido": [
        [{"k": "shapes3d", "shapes": ["cube"]}, {"k": "nets", "shape": "cube"}, {"k": "shapehunt", "mode": "3d", "shapes": ["cube"], "overlay": True}],
        [{"k": "shapes3d", "shapes": ["triangular prism"]}, {"k": "nets", "shape": "triangular prism"}, {"k": "shapehunt", "mode": "3d", "shapes": ["triangular prism"], "overlay": True}],
        [{"k": "shapes3d", "shapes": ["cone", "cylinder", "square pyramid", "sphere"]}, {"k": "nets", "shape": "square pyramid"}, {"k": "shapehunt", "mode": "3d", "shapes": ["cone", "cylinder", "square pyramid"], "overlay": True}],
    ],
    "wedo": [
        [{"k": "shapes3d", "shapes": ["square pyramid"]}, {"k": "nets", "shape": "square pyramid"}, {"k": "shapehunt", "mode": "3d", "shapes": ["square pyramid"], "overlay": True}],
        [{"k": "shapes3d", "shapes": ["cuboid"]}, {"k": "nets", "shape": "cuboid"}, {"k": "shapehunt", "mode": "3d", "shapes": ["cuboid"], "overlay": True}],
        [{"k": "shapes3d", "shapes": ["sphere"]}, {"k": "shapehunt", "mode": "3d", "shapes": ["sphere"], "overlay": True}],
        [{"k": "shapes3d", "shapes": ["cone", "cylinder", "sphere"]}, {"k": "shapehunt", "mode": "3d", "shapes": ["cone", "cylinder", "sphere"], "overlay": True}],
    ],
    "youdo": [
        [{"k": "shapes3d", "shapes": ["cuboid"]}, {"k": "nets", "shape": "cuboid"}, {"k": "shapehunt", "mode": "3d", "shapes": ["cuboid"], "overlay": True}],
        [{"k": "shapes3d", "shapes": ["triangular pyramid"]}, {"k": "shapehunt", "mode": "3d", "shapes": ["triangular pyramid"], "overlay": True}],
        [{"k": "shapes3d", "shapes": ["cube"]}, {"k": "nets", "shape": "cube"}, {"k": "shapehunt", "mode": "3d", "shapes": ["cube"], "overlay": True}],
        [{"k": "shapes3d", "shapes": ["cube", "triangular prism"]}, {"k": "nets", "shape": "cube"}, {"k": "shapehunt", "mode": "3d", "shapes": ["cube", "triangular prism"], "overlay": True}],
        [{"k": "shapes3d", "shapes": ["sphere"]}, {"k": "shapehunt", "mode": "3d", "shapes": ["sphere"], "overlay": True}],
        [{"k": "shapes3d", "shapes": ["cube", "square pyramid", "triangular prism", "triangular pyramid"]}, {"k": "nets", "shape": "cube"}, {"k": "shapehunt", "mode": "3d", "shapes": ["cube", "square pyramid", "triangular prism"], "overlay": True}],
        [{"k": "shapes3d", "shapes": ["triangular prism"]}, {"k": "nets", "shape": "triangular prism"}, {"k": "shapehunt", "mode": "3d", "shapes": ["triangular prism"], "overlay": True}],
        [{"k": "shapes3d", "shapes": ["triangular prism"]}, {"k": "nets", "shape": "triangular prism"}, {"k": "shapehunt", "mode": "3d", "shapes": ["triangular prism"], "overlay": True}],
    ],
    "exit": [
        [{"k": "shapes3d", "shapes": ["cuboid"], "show": ["faces", "edges", "vertices"]}, {"k": "nets", "shape": "cuboid"}, {"k": "shapehunt", "mode": "3d", "shapes": ["cuboid"], "overlay": True}],
        [{"k": "shapes3d", "shapes": ["sphere"], "show": ["faces", "edges", "vertices"]}, {"k": "shapehunt", "mode": "3d", "shapes": ["sphere"], "overlay": True}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "array", "rows": 7, "cols": 8, "split": 5, "showTotal": True}, {"k": "array", "rows": 7, "cols": 8, "split": 5, "showTotal": True}),
        ({"k": "angle", "deg": 130}, {"k": "angle", "deg": 130}),
        ([{"k": "paperfold", "shape": "strip", "parts": 3, "shade": 1}, {"k": "fractionbar", "den": 3, "shaded": 1}], {"k": "fractionbar", "den": 3, "shaded": 1}),
        ([{"k": "base10", "a": 456, "b": 238, "op": "+"}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": "456"}], {"k": "numberline", "from": 450, "to": 700, "step": 50, "open": True, "jumps": [[456, 656, "+200"], [656, 686, "+30"], [686, 694, "+8"]]}),
    ],
    "prereq": [
        ([{"k": "nets", "shape": "cube"}, {"k": "shapes3d", "shapes": ["cube"]}], {"k": "shapes3d", "shapes": ["cube"]}),
        ({"k": "shapes2d", "shapes": ["pentagon"], "show": ["sides"]}, {"k": "shapes2d", "shapes": ["pentagon"]}),
        ({"k": "shapes3d", "shape": "cube", "show": ["faces2d"]}, {"k": "shapes3d", "shapes": ["cube"]}),
    ],
    "ido": [
        ({"k": "shapes3d", "shapes": ["cube"], "show": ["faces", "edges", "vertices"]}, {"k": "shapes3d", "shapes": ["cube"]}),
        ([{"k": "nets", "shape": "triangular prism"}, {"k": "shapes3d", "shapes": ["triangular prism"]}], {"k": "shapes3d", "shapes": ["triangular prism"], "show": ["faces", "edges", "vertices"]}),
        ({"k": "shapes3d", "shapes": ["cone", "cylinder", "square pyramid", "sphere"], "show": ["faces2d"], "hideNames": True}, {"k": "shapes3d", "shapes": ["cone", "cylinder", "square pyramid", "sphere"]}),
    ],
    "wedo": [
        ({"k": "shapes3d", "shapes": ["square pyramid"], "show": ["faces", "edges", "vertices"]}, {"k": "shapes3d", "shapes": ["square pyramid"]}),
        ([{"k": "nets", "shape": "cuboid"}, {"k": "shapes3d", "shapes": ["cuboid"]}], {"k": "shapes3d", "shapes": ["cuboid"], "show": ["faces", "edges", "vertices"]}),
        ({"k": "shapes3d", "shapes": ["sphere"], "show": ["faces", "edges", "vertices"]}, {"k": "shapes3d", "shapes": ["sphere"]}),
        ({"k": "shapes3d", "shapes": ["cone", "cylinder", "sphere"], "show": ["faces2d"]}, {"k": "shapes3d", "shapes": ["cone", "cylinder", "sphere"]}),
    ],
    "youdo": [
        ([{"k": "nets", "shape": "cuboid"}, {"k": "shapes3d", "shapes": ["cuboid"]}], {"k": "shapes3d", "shape": "cuboid", "show": ["faces2d"]}),
        ({"k": "shapes3d", "shapes": ["triangular pyramid"], "show": ["faces", "edges", "vertices"]}, {"k": "shapes3d", "shapes": ["triangular pyramid"]}),
        ({"k": "shapes3d", "shape": "cube", "show": ["faces", "net"]}, {"k": "shapes3d", "shapes": ["cube"]}),
        ({"k": "shapes3d", "shapes": ["cube", "triangular prism"], "show": ["faces", "edges", "vertices"]}, {"k": "shapes3d", "shapes": ["cube", "triangular prism"]}),
        ({"k": "shapes3d", "shapes": ["sphere"], "show": ["faces", "edges", "vertices"]}, {"k": "shapes3d", "shapes": ["sphere"]}),
        ({"k": "shapes3d", "shapes": ["cube", "square pyramid", "triangular prism", "triangular pyramid"], "show": ["faces", "edges", "vertices"]}, {"k": "shapes3d", "shapes": ["cube", "square pyramid", "triangular prism", "triangular pyramid"]}),
        ({"k": "shapes3d", "shape": "triangular prism", "show": ["net"], "hideNames": True}, {"k": "shapes3d", "shapes": ["triangular prism"]}),
        ({"k": "shapes3d", "shapes": ["triangular prism"], "show": ["faces", "edges", "vertices"]}, {"k": "shapes3d", "shapes": ["triangular prism"]}),
    ],
    "exit": [
        ([{"k": "nets", "shape": "cuboid"}, {"k": "shapes3d", "shapes": ["cuboid"], "show": ["faces", "edges", "vertices"]}], {"k": "shapes3d", "shapes": ["cuboid"], "show": ["faces", "edges", "vertices"]}),
        ({"k": "shapes3d", "shapes": ["sphere"], "show": ["faces", "edges", "vertices"]}, [{"k": "shapehunt", "mode": "3d", "shapes": ["sphere"], "overlay": True}, {"k": "shapes3d", "shapes": ["sphere"], "show": ["faces", "edges", "vertices"]}]),
    ],
})
# ---- end best tools ----
