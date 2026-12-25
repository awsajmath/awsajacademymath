"""Grade 2 · Make 3D shapes.
Sources: WRM Y3 Summer Block 4 (Shape) Step 10 teaching slides, worksheet, answers, true / false and its Guide D
teaching guide (Curriculum Hub). A 3D shape can be made from small cubes, or as a frame: the straws are the edges and the
clay balls are the vertices, so the number of straws = edges and the number of balls = vertices. Count the edges first
to know the kit. A turned shape is the same shape. Cubes only make flat faces and straight edges. WRM's marshmallows are
clay balls here. "Rectangular prism" from Grade 2 (WRM: rectangular prism). Simplified for Grade 2 (SPED / ELL). Test formats:
3-option multiple choice, True / False, "Explain", a 2-step problem with a working grid (multistep=True). Year build
yb55. Support-block lesson in G2 W25 (no CCSS code on the site; 2.G.A.1)."""
import svg
from defs._yb55 import (N, attach, finish_warm, guide, gd, big, fr, frs, pick, TF, wq, Wm, calc, mc, nc, choices, solid, solids, skeleton,
                        cubes, pic_graph, row_pics)

S3 = lambda k, *show: {"k": "shapes3d", "shape": k, "show": list(show) or ["edges", "vertices"]}
VC = {"k": "volume"}
SB = fr("{B} straws") + fr("{B} clay balls")

WARM4 = [
    calc("6 + 9 =", "15", "Addition facts", "fluency"),
    Wm(wq("How many chose dog?", pic_graph(["Cat", "Dog"], [3, 5], per=6)) + big("{B}"), "5", "Read the Dog row.", "Picture graphs", "last week"),
    calc("50 dh − 20 dh =", "30 dh", "Money", "last month"),
    calc("34 + 25 =", "59", "Add 2-digit numbers", "last term"),
]

L = dict(
    id="G2_Make_3D_shapes", warm_h=30, check_h=46,
    tools=["shapes3d", "volume", "cube", "shapes2d"],
    grade="Grade 2",
    title="Make 3D shapes",
    ican="I can make 3D shapes and count their edges, faces and vertices.",
    ccss="2.G.A.1",
    wrm="WRM Year 3 · Summer Block 4 · Step 10",
    prereq=[
        dict(q=wq("Circle the name of the shape.", solid("cube", 120)) + fr(pick("cube", "sphere", "cone")), a="cube", slide="Name the shape."),
        dict(q=wq("Count the faces of a cube.", solid("cube", 120, nums=True)) + big("{B} faces"), a="6", slide="How many faces does a cube have?"),
        dict(q=wq("Circle the name of the shape.", solid("cuboid", 120)) + fr(pick("cylinder", "rectangular prism", "cone")), a="rectangular prism",
             slide="Name the shape."),
    ],
    intro=dict(
        vocab=[("edge", "where 2 faces meet: a straw"), ("vertex", "a corner where edges meet: a clay ball"), ("face", "a flat surface")],
        svg=nc(svg.side_by_side(solid("cuboid", 150), skeleton("cuboid", 170), gap=50)),
        rule="Straws make the edges. Clay balls make the vertices.",
        stem="The shape has ___ edges, ___ faces and ___ vertices.",
    ),
    ido=[
        dict(prompt="Count the straws and the clay balls.", svg=skeleton("cube", 170), work=SB, a="12 straws; 8 clay balls",
             notes="A cube has 12 edges, so 12 straws, and 8 vertices, so 8 clay balls."),
        dict(prompt="How many cubes make this shape?", svg=cubes([(0, 0, 0, 2, 2, 2, "A")], s=50), work=big("{B} cubes"), a="8",
             notes="2 layers of 4 cubes: 4 + 4 = 8. One cube is hidden at the back."),
        dict(prompt="Count the straws and the clay balls.", svg=skeleton("pyramid", 170), work=SB, a="8 straws; 5 clay balls",
             notes="4 straws on the bottom and 4 up to the top. 4 balls on the bottom and 1 on top."),
    ],
    wedo=[
        dict(prompt="Count the straws and the clay balls.", svg=skeleton("cuboid", 190), work=SB, a="12 straws; 8 clay balls"),
        dict(prompt="How many cubes make this shape?", svg=cubes([(0, 0, 0, 3, 1, 2, "B")], s=50), work=big("{B} cubes"), a="6"),
        dict(prompt="Tariq says: “You must build the shape to know how many straws.” Circle True or False.", svg=solid("pyramid", 120), work=TF,
             a="False. Count the edges: straws = edges."),
        dict(prompt="Circle True or False. You can make a cone from cubes.", svg=solid("cone", 120), work=TF,
             a="False. Cubes make flat faces and straight edges. A cone has a curved surface."),
    ],
    youdo=[
        dict(stars=1, prompt="Count the straws and the clay balls.", svg=skeleton("tetra", 170), work=SB, a="6 straws; 4 clay balls"),
        dict(stars=1, prompt="How many cubes make this shape?", svg=cubes([(0, 0, 0, 2, 1, 2, "C")], s=56), work=big("{B} cubes"), a="4"),
        dict(stars=1, prompt="Circle the kit for a cube.", svg=solid("cube", 110), work=mc(["8 straws, 5 balls", "12 straws, 8 balls", "6 straws, 4 balls"]),
             a="b) 12 straws, 8 balls"),
        dict(stars=2, prompt="Count the straws and the clay balls.", svg=skeleton("prism", 180), work=SB, a="9 straws; 6 clay balls"),
        dict(stars=2, prompt="How many cubes make this shape?", svg=cubes([(0, 0, 0, 4, 1, 1, "A"), (0, 0, 1, 1, 1, 2, "B")], s=50), work=big("{B} cubes"), a="5"),
        dict(stars=2, prompt="1. How many edges does a rectangular prism have? 2. How many straws make 2 rectangular prisms?",
             svg=skeleton("cuboid", 150), work=frs("1. {B} edges", "2. {B} straws"), a="12; 24", multistep=True),
        dict(stars=3, prompt="Ali has 10 straws and 6 clay balls. Can Ali make a square-based pyramid? Circle Yes or No. Explain.",
             svg=solid("pyramid", 110), work=fr(pick("Yes", "No")) + fr("A pyramid needs {B} straws and {B} clay balls."),
             a="Yes. It needs 8 straws and 5 clay balls.", multistep=False),
        dict(stars=3, prompt="Amna turns a rectangular prism. Is it a new shape? Circle Yes or No. Explain.",
             svg=row_pics([solid("cuboid", 120), solid("tall", 120)]), work=fr(pick("Yes", "No")) + fr("It is the {B} shape, turned."),
             a="No. It is the same shape, turned: the edges are the same lengths."),
    ],
    exit=[
        dict(wide=True, prompt="How many straws and clay balls make a square-based pyramid?", svg=solid("pyramid", 110), work=SB, a="8 straws; 5 clay balls"),
        dict(wide=True, prompt="Circle True or False. A rectangular prism needs 12 straws.", work=TF, a="True. It has 12 edges."),
    ],
)
L["student_intro"] = "In this lesson we will make 3D shapes. We count the edges, faces and vertices we need."
finish_warm(L, WARM4, "Give counters for box 1 and box 2, dirham coins for box 3 and base 10 blocks for box 4.")

L["guide_src"] = "Guide D · WRM Y3 · Summer · Block 4 · Step 10 · Make 3-D shapes"
L["guide_url"] = "https://drive.google.com/file/d/1PQyaX3qdM8RVoBrut-fmouaZZVrTwbw4/view"
L["guide"] = guide(
    one="A 3D shape can be made from cubes or as a frame where straws are the edges and clay balls are the vertices: “The shape has ___ edges, ___ faces and ___ vertices.”",
    dnm="straws = edges and clay balls = vertices, so count them first to know the kit. Count the hidden edges at the back too.",
    model="A straw-and-clay-ball frame next to a solid shape; interlocking cubes.",
    avoid="Nets (later); “side” for a face; “box” for a rectangular prism.",
    strands=["addition facts (fluency)", "picture graphs (last week)", "money (last month)", "add 2-digit numbers (last term)"],
    checks=["Names a cube.", "A cube has 6 faces.", "Finds the rectangular prism."],
    gate="if face, edge and vertex are not secure, point to each on a real cube and count them together first.",
    vocab=[("edge", "where 2 faces meet: a straw"), ("vertex", "a corner: a clay ball"), ("face", "a flat surface")],
    words=["“Straws are the edges. Clay balls are the vertices.”", "“Touch each straw as you count.”", "“How many do you need before you build?”"],
    routine="See it, touch it, count edges, then vertices, then faces, say it, write it.",
    route=["Recall face, edge, vertex on a real shape.", "Build with cubes: count layer by layer.", "Make a cube frame: 12 straws, 8 balls.",
           "Make a rectangular prism frame: 12 straws, 8 balls.", "Predict the kit for a pyramid: 8 straws, 5 balls.", "Reason: turned shapes, what cubes can make."],
    ido_watch=["<b>Misses the back edges:</b> “Turn it. Touch and mark each edge.”", "<b>Forgets the hidden cube:</b> “Count the bottom layer, then the top.”"],
    talk="Partner A touches each straw; partner B counts aloud. Swap for the clay balls.",
    wedo_watch=["<b>Agrees with Tariq:</b> “Count the edges. That is the number of straws.”", "<b>Thinks cubes make a cone:</b> “Can a cube make a curve?”"],
    stuck="Build the frame with real straws and clay; check off each part on the picture as it is counted.",
    indep="Check every student's first ★ problem within 2 minutes. Real straws, clay and cubes on the table.",
    skip="Protect: count straws and clay balls for a cube and a pyramid. Leave the Explain items until it is secure.",
    exits=["8 straws, 5 clay balls.", "True: 12 edges."],
    show="Show a straw-and-clay rectangular prism. “How many straws? How many clay balls? How do you know?” (12 and 8: edges and vertices.)",
    stems="“The shape has ___ edges, ___ faces and ___ vertices.” “I need ___ straws because it has ___ edges.”",
    support="Straws, modeling clay, interlocking cubes, plastic 3D shapes.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: edge, vertex, face.",
                      point="Each straw is one edge and each ball joins edges at a vertex, so counting edges and vertices tells us the kit.",
                      ell="Hold up a straw: “edge”. Hold up a clay ball: “vertex”. Touch a flat side of a cube: “face”.",
                      student="“The shape has 12 edges, 6 faces and 8 vertices.” Rehearse: choral, partner, on your own.",
                      tier2="Give a plastic cube to touch while counting.",
                      watch="Students who call a face a side. Response: “For 3D shapes we say face.”")

attach(L, {
    "prereq": [
        N("In this problem we name a shape.", "6 square faces, all the same: a cube.", ["Look at the faces.", "Circle cube."], "Frame: “It is a cube.”",
          "Hold a real cube.", "Circling sphere. Response: “Is it round?”", tools=[S3("cube", "faces")]),
        N("In this problem we count faces.", "A cube has 6 flat faces: top, bottom, front, back and 2 sides.", ["Touch each face.", "Count: 6."],
          "Frame: “A cube has 6 faces.”", "Put a sticker on each face of a real cube.", "Writing 3 (the faces you see). Response: “Count the back too.”",
          tools=[S3("cube", "faces")]),
        N("In this problem we name a rectangular prism.", "It has 6 rectangle faces: a rectangular prism.", ["Look at the faces.", "Circle rectangular prism."],
          "Frame: “It is a rectangular prism.”", "Compare with a real box shape.", "Circling cylinder. Response: “Does it have a curved surface?”", tools=[S3("cuboid", "faces")]),
    ],
    "ido": [
        N("In this problem we count a cube frame.", "Straws are edges: 12. Clay balls are vertices: 8.", ["Touch each straw: 12.", "Touch each ball: 8.", "Write both."],
          "Frame: “A cube needs 12 straws and 8 clay balls.”", "Build it with real straws.", "Counting 9 straws (front only). Response: “Count the back too.”",
          say="“Straws are the edges. Clay balls are the vertices.”", tools=[S3("cube")]),
        N("In this problem we count cubes.", "2 layers of 4 cubes: 8. One is hidden at the back.", ["Count the top layer: 4.", "Count the bottom layer: 4.", "4 + 4 = 8."],
          "Frame: “8 cubes make the shape.”", "Build it with interlocking cubes.", "Writing 7. Response: “Is there a hidden cube?”", tools=[VC]),
        N("In this problem we count a pyramid frame.", "4 straws on the base, 4 up to the top: 8. 4 balls on the base, 1 on top: 5.",
          ["Count the base straws.", "Count the straws to the top.", "Count the balls."], "Frame: “A pyramid needs 8 straws and 5 clay balls.”",
          "Build it with straws.", "Writing 4 straws. Response: “Count the ones going up too.”", student="“The pyramid has 8 edges and 5 vertices.”",
          tools=[S3("square pyramid")]),
    ],
    "wedo": [
        N("In this problem we count a rectangular prism frame.", "Like a cube: 12 edges, 8 vertices.", ["Touch each straw.", "Touch each ball.", "Write both."],
          "Frame: “It needs 12 straws and 8 clay balls.”", "Mark each straw with a tick mark.", "Missing back edges. Response: “Turn it.”", tools=[S3("cuboid")]),
        N("In this problem we count cubes.", "2 layers of 3: 6.", ["Count the top row.", "Count the bottom row.", "Add."], "Frame: “6 cubes make the shape.”",
          "Build it.", "Writing 5. Response: “Count each layer.”", tools=[VC]),
        N("In this problem we check Tariq's idea.", "We can count the edges first: straws = edges.", ["Count the pyramid's edges: 8.", "So 8 straws.", "Circle False."],
          "Frame: “I know it needs 8 straws because it has 8 edges.”", "Point to each edge on the picture.", "Circling True. Response: “Can we count the edges now?”",
          tools=[S3("square pyramid")]),
        N("In this problem we think about cubes.", "Cubes have flat faces and straight edges, so they cannot make a curve.", ["Look at the cone.", "It has a curve.", "Circle False."],
          "Frame: “Cubes cannot make a curved surface.”", "Try with real cubes.", "Circling True. Response: “Can you make it round?”", tools=[S3("cone")]),
    ],
    "youdo": [
        N("In this problem we count a frame.", "A triangle-based pyramid: 6 straws, 4 balls.", ["1. Touch each straw.", "2. Touch each ball.", "3. Write both."],
          "Frame: “It needs 6 straws and 4 clay balls.”", "Check off each part.", "Counting a straw twice. Response: “Check off as you count.”", tell="“Check off each straw.”",
          tools=[S3("triangular pyramid")]),
        N("In this problem we count cubes.", "2 layers of 2: 4.", ["1. Count each layer.", "2. Add."], "Frame: “4 cubes make the shape.”", "Build it.",
          "Writing 2. Response: “Count both layers.”", tell="“Count layer by layer.”", tools=[VC]),
        N("In this problem we choose a kit.", "A cube has 12 edges and 8 vertices: b.", ["1. Count the cube's edges.", "2. Count its vertices.", "3. Circle b."],
          "Frame: “A cube needs 12 straws and 8 clay balls.”", "Use the cube from I Do.", "Circling a. Response: “That is a pyramid.”", tell="“Edges = straws.”",
          tools=[S3("cube")]),
        N("In this problem we count a prism frame.", "Triangular prism: 3 + 3 + 3 = 9 straws, 6 balls.", ["1. Count the front triangle.", "2. Count the back triangle.", "3. Count the straws between."],
          "Frame: “It needs 9 straws and 6 clay balls.”", "Build it with straws.", "Writing 6 straws. Response: “Count the long straws too.”",
          tell="“Front, back, then between.”", tools=[S3("triangular prism")]),
        N("In this problem we count cubes.", "4 in the bottom row and 1 on top: 5.", ["1. Count the bottom row.", "2. Count the top.", "3. Add."],
          "Frame: “5 cubes make the shape.”", "Build it.", "Writing 4. Response: “Look on top.”", tell="“Look at every layer.”", tools=[VC]),
        N("In this problem there are 2 steps.", "1 prism has 12 edges, so 2 prisms need 12 + 12 = 24 straws.", ["1. Count the edges: 12.", "2. Double it: 12 + 12 = 24."],
          "Frame: “2 prisms need 24 straws.”", "Add on the grid: 12 + 12.", "Writing 12. Response: “Is it for 1 or 2 shapes?”", tell="“Find 1 shape first.”",
          tools=[S3("cuboid"), {"k": "grid", "cols": 8, "rows": 4}]),
        N("In this problem we check a kit.", "A pyramid needs 8 straws and 5 balls. 10 &gt; 8 and 6 &gt; 5, so Yes.", ["1. Find the kit: 8 and 5.", "2. Compare with 10 and 6.", "3. Circle Yes."],
          "Frame: “Yes, because 10 is more than 8 and 6 is more than 5.”", "Lay out real straws.", "Circling No because it is not exact. Response: “Is there enough?”",
          tell="“Enough means the same or more.”", reveals="Links the kit to edges and vertices. Skip if overloaded.", tools=[S3("square pyramid")]),
        N("In this problem we explain.", "Turning does not change the edges, so it is the same shape.", ["1. Turn a real box.", "2. Same edges: same shape.", "3. Circle No."],
          "Frame: “It is the same shape, turned.”", "Turn a real box on the desk.", "Circling Yes. Response: “Did the edges change?”",
          tell="“Turning does not change a shape.”", reveals="Knows a turned shape is the same shape. Skip if overloaded.", tools=[S3("cuboid")]),
    ],
    "exit": [
        N("In this problem we find a kit.", "8 straws, 5 clay balls.", ["Count edges and vertices."], "Read the question aloud.", "Read aloud; no prompting.",
          "Writing 4 straws. Note it.", reveals="Links straws and balls to edges and vertices."),
        N("In this problem we check a statement.", "A rectangular prism has 12 edges: True.", ["Think of the frame."], "Read the question aloud.", "Read aloud.",
          "Circling False. Note it.", reveals="Knows the edges of a rectangular prism."),
    ],
})


# ---- 27 Nov (player QA gaps): Visual / concrete support card on every problem; tools on every problem; warm-up wording
from defs._g2gap import S, close_gaps, TF, COL, BUN  # noqa: E402


def _3d(name, show=("edges", "vertices")):
    return {"k": "shapes3d", "shape": name, "show": list(show)}


def _cubes(n):
    return {"k": "objects", "kind": "cube", "n": n}


def _kit(name, word, e, v):
    return S([f"Build a {word} with straws and clay balls (or use the 3D tool).", f"Mark each straw as you count it: {e}. Each ball: {v}."],
             [f"Draw the {word}. Check off each edge as you count it.", "Dot each corner as you count it."],
             "“1 straw for each edge. 1 clay ball for each vertex.”", [_3d(name)])


def _count(n):
    return S([f"Build the shape with real cubes. Take it apart and count: {n}."], ["Count the cubes you see. Then the hidden ones behind or under."], "“Count every cube once, the hidden ones too.”", [_cubes(n)])


close_gaps(L, {
    "prereq": [
        S(["Hold a cube (a die). Feel the flat faces and straight edges."], ["Draw a cube: 2 squares joined at the corners."], "“6 square faces: a cube.”", [_3d("cube", ("faces",))]),
        S(["Hold a cube. Put a sticker on each face as you count: 6."], ["Draw the net of a cube: 6 squares."], "“A cube has 6 faces.”", [_3d("cube", ("faces", "net"))]),
        S(["Hold a box. Feel the flat faces: some long rectangles."], ["Draw the box: 2 rectangles joined at the corners."], "“Rectangle faces: a rectangular prism.”", [_3d("cuboid", ("faces",))]),
    ],
    "ido": [
        _kit("cube", "cube", 12, 8), _count(8), _kit("square pyramid", "square-based pyramid", 8, 5),
    ],
    "wedo": [
        _kit("cuboid", "rectangular prism", 12, 8), _count(6),
        S(["Hold a pyramid. Count its edges with a finger: 8.", "We did not build it to know."], ["Draw the pyramid. Check off each edge."], "“Straws = edges. Count the edges.”", [_3d("square pyramid")]),
        S(["Try to build a cone with cubes. The cubes make steps, not a smooth curve."], ["Draw a cone. Ring the curved surface."], "“Cubes are flat. A cone is curved.”", [_3d("cone", ("faces",)), _cubes(6)]),
    ],
    "youdo": [
        _kit("triangular pyramid", "triangular pyramid", 6, 4), _count(4),
        S(["Build a cube with straws and balls.", "Count: 12 straws, 8 balls. Find that kit."], ["Draw a cube. Check off the edges, dot the corners."], "“Match the kit to the edges and vertices.”", [_3d("cube")]),
        _kit("triangular prism", "triangular prism", 9, 6), _count(5),
        S(["Build a rectangular prism: 12 straws.", "Build a second one: 12 more. 12 + 12 = 24."], ["Draw 2 prisms. Write 12 on each."], "“Double 12 is 24.”", [_3d("cuboid"), COL("+", 12, 12)]),
        S(["Build a square-based pyramid: 8 straws, 5 balls.", "Ali has 10 and 6: enough, with some left."], ["Draw the pyramid. Count edges and corners. Compare with 10 and 6."], "“Enough means the same or more.”", [_3d("square pyramid")]),
        S(["Build a prism with straws. Turn it over.", "Count the straws again: still 12."], ["Draw it 2 ways. Same edges, same lengths."], "“Turning does not change the shape.”", [_3d("cuboid")]),
    ],
    "exit": [
        _kit("square pyramid", "square-based pyramid", 8, 5),
        _kit("cuboid", "rectangular prism", 12, 8),
    ],
}, [
    dict(intro="In this box we add 6 + 9.", steps=["Take 1 from 6 to make 10 with 9.", "10 + 5 = 15."], point="Make 10 first.",
         ell="Frame: “6 + 9 = ___.”", tier2="Use 2 ten frames.", watch="Writing 14. Response: “Count on from 9.”", tools=[TF(9, 6)],
         support=S(["Put 9 and 6 counters in 2 ten frames. Move 1 over: 10 and 5."], ["Draw 2 ten frames. Move 1 dot."], "“9 and 1 make 10.”", [TF(9, 6)])),
    dict(intro="In this box we read one row of a picture graph.", steps=["Find the Dog row.", "Count each picture once: 5."], point="Each picture is 1 child.",
         ell="Frame: “___ children chose dog.”", tier2="Put a counter on each picture.", watch="Reading the wrong row. Response: “Find the word Dog first.”",
         tools=[{"k": "barchart", "mode": "picture", "cats": ["Dog"], "vals": [5], "key": 1, "unit": "child"}],
         support=S(["Put a cube on each dog picture. Count the cubes."], ["Point to the Dog row. Count."], "“1 picture, 1 child.”", [{"k": "barchart", "mode": "picture", "cats": ["Dog"], "vals": [5], "key": 1, "unit": "child"}])),
    dict(intro="In this box we take money away.", steps=["5 tens take away 2 tens.", "3 tens: 30 dh."], point="Use 5 − 2 = 3, so 50 − 20 = 30.",
         ell="Frame: “50 dh − 20 dh = ___ dh.”", tier2="Use 10 dh coins.", watch="Writing 3. Response: “3 tens. Write 30.”", tools=[{"k": "coins", "coins": [10, 10, 10, 10, 10]}],
         support=S(["Put out five 10 dh coins. Take 2 away: 30."], ["Draw 5 coins. Cross out 2."], "“5 tens − 2 tens = 3 tens.”", [{"k": "coins", "coins": [10, 10, 10, 10, 10]}])),
    dict(intro="In this box we add 34 + 25.", steps=["Ones: 4 + 5 = 9.", "Tens: 3 + 2 = 5.", "Write 59."], point="Ones with ones, tens with tens.",
         ell="Frame: “34 + 25 = ___.”", tier2="Build with base 10.", watch="Writing 14 (adds the tens as ones). Response: “5 tens is 50.”", tools=[COL("+", 34, 25)],
         support=S(["Build 34 and 25. Push the rods together, then the cubes."], ["Draw sticks and dots."], "“5 tens and 9 ones.”", [BUN(59)])),
])

# ---------- best tools (best-tools wave G2; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# The 3D shape to turn first, then its net, then picture counters (straws and clay).
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "tenframe", "count": 9, "count2": 6, "frames": 2}, {"k": "partwhole", "whole": "?", "parts": [6, 9], "answer": 15}, {"k": "rekenrek", "beads": 20, "show": 15}],
        [{"k": "barchart", "mode": "picture", "cats": ["Dog"], "vals": [5], "key": 1, "unit": "child"}, {"k": "pictogram", "cats": ["Dog"], "vals": [5], "key": 1}, {"k": "tally", "cats": ["Dog"], "counts": [5]}],
        [{"k": "coins", "coins": [10, 10, 10, 10, 10]}, {"k": "numberline", "from": 10, "to": 50, "step": 5, "labels": [10, 20, 30, 40, 50], "jumps": [[10, 20, "+10"], [20, 30, "+10"], [30, 40, "+10"], [40, 50, "+10"]]}],
        [{"k": "column", "op": "+", "a": 34, "b": 25, "mode": "steps"}, {"k": "bundles", "tens": 5, "ones": 9}, {"k": "base10", "a": 34, "b": 25, "op": "+"}],
    ],
    "prereq": [
        [{"k": "shapes3d", "shape": "cube", "show": ["faces"]}, {"k": "nets", "shape": "cube"}],
        [{"k": "shapes3d", "shape": "cube", "show": ["faces"]}, {"k": "nets", "shape": "cube"}],
        [{"k": "shapes3d", "shape": "cuboid", "show": ["faces"]}, {"k": "nets", "shape": "cuboid"}],
    ],
    "ido": [
        [{"k": "shapes3d", "shape": "cube", "show": ["edges", "vertices"]}, {"k": "nets", "shape": "cube"}],
        [{"k": "objects", "kind": "cube", "n": 8}, {"k": "volume"}],
        [{"k": "shapes3d", "shape": "square pyramid", "show": ["edges", "vertices"]}, {"k": "nets", "shape": "square pyramid"}],
    ],
    "wedo": [
        [{"k": "shapes3d", "shape": "cuboid", "show": ["edges", "vertices"]}, {"k": "nets", "shape": "cuboid"}],
        [{"k": "objects", "kind": "cube", "n": 6}, {"k": "volume"}],
        [{"k": "shapes3d", "shape": "square pyramid", "show": ["edges", "vertices"]}, {"k": "nets", "shape": "square pyramid"}],
        [{"k": "shapes3d", "shape": "cone", "show": ["edges", "vertices"]}, {"k": "objects", "kind": "cube", "n": 6}],
    ],
    "youdo": [
        [{"k": "shapes3d", "shape": "triangular pyramid", "show": ["edges", "vertices"]}, {"k": "shapes2d", "shapes": ["triangle"], "show": ["sides", "vertices"]}],
        [{"k": "objects", "kind": "cube", "n": 4}, {"k": "volume"}],
        [{"k": "shapes3d", "shape": "cube", "show": ["edges", "vertices"]}, {"k": "nets", "shape": "cube"}],
        [{"k": "shapes3d", "shape": "triangular prism", "show": ["edges", "vertices"]}, {"k": "nets", "shape": "triangular prism"}],
        [{"k": "objects", "kind": "cube", "n": 5}, {"k": "volume"}],
        [{"k": "shapes3d", "shape": "cuboid", "show": ["edges", "vertices"]}, {"k": "nets", "shape": "cuboid"}, {"k": "grid", "cols": 8, "rows": 4}],
        [{"k": "shapes3d", "shape": "square pyramid", "show": ["edges", "vertices"]}, {"k": "nets", "shape": "square pyramid"}],
        [{"k": "shapes3d", "shape": "cuboid", "show": ["edges", "vertices"]}, {"k": "nets", "shape": "cuboid"}],
    ],
    "exit": [
        [{"k": "shapes3d", "shape": "square pyramid", "show": ["edges", "vertices"]}, {"k": "nets", "shape": "square pyramid"}],
        [{"k": "shapes3d", "shape": "cuboid", "show": ["edges", "vertices"]}, {"k": "nets", "shape": "cuboid"}],
    ],
})
# the Visual / concrete support card's own tools: (concrete_tool, visual_tool) per problem
set_support_tools(L, {
    "warm": [
        ({"k": "tenframe", "count": 9, "count2": 6, "frames": 2}, {"k": "partwhole", "whole": "?", "parts": [6, 9], "answer": 15}),
        ({"k": "barchart", "mode": "picture", "cats": ["Dog"], "vals": [5], "key": 1, "unit": "child"}, {"k": "pictogram", "cats": ["Dog"], "vals": [5], "key": 1}),
        ({"k": "coins", "coins": [10, 10, 10, 10, 10]}, {"k": "numberline", "from": 10, "to": 50, "step": 5, "labels": [10, 20, 30, 40, 50], "jumps": [[10, 20, "+10"], [20, 30, "+10"], [30, 40, "+10"], [40, 50, "+10"]]}),
        ([{"k": "base10", "a": 34, "b": 25, "op": "+"}, {"k": "pvchart", "digits": 34}], {"k": "bundles", "tens": 5, "ones": 9}),
    ],
    "prereq": [
        ({"k": "shapes3d", "shape": "cube", "show": ["faces"]}, [{"k": "nets", "shape": "cube"}, {"k": "shapes3d", "shape": "cube", "show": ["faces"]}]),
        ({"k": "shapes3d", "shape": "cube", "show": ["faces", "net"]}, [{"k": "nets", "shape": "cube"}, {"k": "shapes3d", "shape": "cube", "show": ["faces"]}]),
        ({"k": "shapes3d", "shape": "cuboid", "show": ["faces"]}, [{"k": "nets", "shape": "cuboid"}, {"k": "shapes3d", "shape": "cuboid", "show": ["faces"]}]),
    ],
    "ido": [
        ({"k": "shapes3d", "shape": "cube", "show": ["edges", "vertices"]}, [{"k": "nets", "shape": "cube"}, {"k": "shapes3d", "shape": "cube", "show": ["edges", "vertices"]}]),
        ({"k": "objects", "kind": "cube", "n": 8}, {"k": "volume"}),
        ({"k": "shapes3d", "shape": "square pyramid", "show": ["edges", "vertices"]}, [{"k": "nets", "shape": "square pyramid"}, {"k": "shapes3d", "shape": "square pyramid", "show": ["edges", "vertices"]}]),
    ],
    "wedo": [
        ({"k": "shapes3d", "shape": "cuboid", "show": ["edges", "vertices"]}, [{"k": "nets", "shape": "cuboid"}, {"k": "shapes3d", "shape": "cuboid", "show": ["edges", "vertices"]}]),
        ({"k": "objects", "kind": "cube", "n": 6}, {"k": "volume"}),
        ({"k": "shapes3d", "shape": "square pyramid", "show": ["edges", "vertices"]}, [{"k": "nets", "shape": "square pyramid"}, {"k": "shapes3d", "shape": "square pyramid", "show": ["edges", "vertices"]}]),
        ({"k": "shapes3d", "shape": "cone", "show": ["faces"]}, {"k": "objects", "kind": "cube", "n": 6}),
    ],
    "youdo": [
        ({"k": "shapes3d", "shape": "triangular pyramid", "show": ["edges", "vertices"]}, {"k": "shapes2d", "shapes": ["triangle"], "show": ["vertices"]}),
        ({"k": "objects", "kind": "cube", "n": 4}, {"k": "volume"}),
        ({"k": "shapes3d", "shape": "cube", "show": ["edges", "vertices"]}, [{"k": "nets", "shape": "cube"}, {"k": "shapes3d", "shape": "cube", "show": ["edges", "vertices"]}]),
        ({"k": "shapes3d", "shape": "triangular prism", "show": ["edges", "vertices"]}, [{"k": "nets", "shape": "triangular prism"}, {"k": "shapes3d", "shape": "triangular prism", "show": ["edges", "vertices"]}]),
        ({"k": "objects", "kind": "cube", "n": 5}, {"k": "volume"}),
        ({"k": "shapes3d", "shape": "cuboid", "show": ["edges", "vertices"]}, {"k": "column", "op": "+", "a": 12, "b": 12, "mode": "steps"}),
        ({"k": "shapes3d", "shape": "square pyramid", "show": ["edges", "vertices"]}, [{"k": "nets", "shape": "square pyramid"}, {"k": "shapes3d", "shape": "square pyramid", "show": ["edges", "vertices"]}]),
        ({"k": "shapes3d", "shape": "cuboid", "show": ["edges", "vertices"]}, [{"k": "nets", "shape": "cuboid"}, {"k": "shapes3d", "shape": "cuboid", "show": ["edges", "vertices"]}]),
    ],
    "exit": [
        ({"k": "shapes3d", "shape": "square pyramid", "show": ["edges", "vertices"]}, [{"k": "nets", "shape": "square pyramid"}, {"k": "shapes3d", "shape": "square pyramid", "show": ["edges", "vertices"]}]),
        ({"k": "shapes3d", "shape": "cuboid", "show": ["edges", "vertices"]}, [{"k": "nets", "shape": "cuboid"}, {"k": "shapes3d", "shape": "cuboid", "show": ["edges", "vertices"]}]),
    ],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 6 + 9 with your number cards.', choices=[14, 15, 16], answer=15, correct_when='Shows 15 (the number cards): 15', tool={'k': 'tenframe', 'count': 9, 'count2': 6, 'frames': 2}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'barchart', 'mode': 'picture', 'cats': ['Dog'], 'vals': [5], 'key': 1, 'unit': 'child'}),
        dict(mode='tap', card='word', prompt='Point to the right amount.', choices=['20 dh', '30 dh', '40 dh'], answer='30 dh', correct_when='Points to or taps 30 dh: 30 dh', tool={'k': 'coins', 'coins': [10, 10, 10, 10, 10]}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 34 + 25 with your number cards.', choices=[58, 59, 60], answer=59, correct_when='Shows 59 (the number cards): 59', tool={'k': 'bundles', 'tens': 5, 'ones': 9}),
    ],
    "prereq": [
        dict(mode='say', prompt='Tell me the name of the shape.', frame='It is a ___.', correct_when='Says it (or points while the adult says it): cube', tool={'k': 'shapes3d', 'shape': 'cube', 'show': ['faces']}),
        dict(mode='hold_up', card='fingers', prompt='Show how many faces on your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'shapes3d', 'shape': 'cube', 'show': ['faces']}),
        dict(mode='say', prompt='Tell me the name of the shape.', frame='It is a ___.', correct_when='Says it (or points while the adult says it): rectangular prism', tool={'k': 'shapes3d', 'shape': 'cuboid', 'show': ['faces']}),
    ],
    "ido": [
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[11, 12, 13], answer=12, correct_when='Shows 12 straws (the number cards): 12 straws; 8 clay balls', tool={'k': 'shapes3d', 'shape': 'cube', 'show': ['edges', 'vertices']}),
        dict(mode='hold_up', card='fingers', prompt='Show how many cubes make this shape on your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8', tool={'k': 'objects', 'kind': 'cube', 'n': 8}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 straws (fingers or the 8 card): 8 straws; 5 clay balls', tool={'k': 'shapes3d', 'shape': 'square pyramid', 'show': ['edges', 'vertices']}),
    ],
    "wedo": [
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[11, 12, 13], answer=12, correct_when='Shows 12 straws (the number cards): 12 straws; 8 clay balls', tool={'k': 'shapes3d', 'shape': 'cuboid', 'show': ['edges', 'vertices']}),
        dict(mode='hold_up', card='fingers', prompt='Show how many cubes make this shape on your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'objects', 'kind': 'cube', 'n': 6}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='false', correct_when='Shows false: False. Count the edges: straws = edges.', tool={'k': 'shapes3d', 'shape': 'square pyramid', 'show': ['edges', 'vertices']}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='false', correct_when='Shows false: False. Cubes make flat faces and straight edges. A cone has a curved surface.', tool={'k': 'shapes3d', 'shape': 'cone', 'show': ['edges', 'vertices']}),
    ],
    "youdo": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 straws (fingers or the 6 card): 6 straws; 4 clay balls', tool={'k': 'shapes3d', 'shape': 'triangular pyramid', 'show': ['edges', 'vertices']}),
        dict(mode='hold_up', card='fingers', prompt='Show how many cubes make this shape on your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'objects', 'kind': 'cube', 'n': 4}),
        dict(mode='point', prompt='Point to the kit for a cube.', correct_when='Points to b) 12 straws, 8 balls', tool={'k': 'shapes3d', 'shape': 'cube', 'show': ['edges', 'vertices']}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[8, 9, 10], answer=9, correct_when='Shows 9 straws (fingers or the 9 card): 9 straws; 6 clay balls', tool={'k': 'shapes3d', 'shape': 'triangular prism', 'show': ['edges', 'vertices']}),
        dict(mode='hold_up', card='fingers', prompt='Show how many cubes make this shape on your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'objects', 'kind': 'cube', 'n': 5}),
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': '___ and ....', 'choices': [11, 12, 13], 'answer': 12, 'card': 'number'}, {'prompt': '12 and ___.', 'choices': [23, 24, 25], 'answer': 24, 'card': 'number'}], correct_when='Says them (or holds up the number cards): 12; 24', tool={'k': 'shapes3d', 'shape': 'cuboid', 'show': ['edges', 'vertices']}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: can Ali make a square-based pyramid?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes: Yes. It needs 8 straws and 5 clay balls.', tool={'k': 'shapes3d', 'shape': 'square pyramid', 'show': ['edges', 'vertices']}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is it a new shape?', choices=['yes', 'no'], answer='no', correct_when='Shows no: No. It is the same shape, turned: the edges are the same lengths.', tool={'k': 'shapes3d', 'shape': 'cuboid', 'show': ['edges', 'vertices']}),
    ],
    "exit": [
        dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 straws (fingers or the 8 card): 8 straws; 5 clay balls', tool={'k': 'shapes3d', 'shape': 'square pyramid', 'show': ['edges', 'vertices']}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='true', correct_when='Shows true: True. It has 12 edges.', tool={'k': 'shapes3d', 'shape': 'cuboid', 'show': ['edges', 'vertices']}),
    ],
})
