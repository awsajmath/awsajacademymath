"""G4 · Cubic centimetres. Lesson (G4 W23), CCSS 5.MD.C.3, 5.MD.C.4.
Sources: WRM Y5 Summer Block 6 (Volume) Step 1 teaching slides, worksheet, TA pre-teach, answers, true or false and its
Guide D teaching guide (Curriculum Hub). Pictures are our own: solids of unit cubes (oblique view, every cube drawn so it
can be counted; some cubes hidden behind or under others), isometric dot paper to draw a solid (CCSS test: draw a solid
with a volume of 11 unit cubes). No formula yet (WRM: the next steps). Year build yb54 (24 Nov)."""
from lessons import yes_no, lines
from defs._yb54 import (solid, cuboid, iso_dots, lettered, fr, frs, big, calc, Wm, vis, W, choices, tf_rows, big_boxes, finish,
                        N, attach, finish_warm, guide, gd, nc, mc, sf, grid_shape, rect_lab)

V = lambda l, w, h, unit="cubes": {"k": "volume", "l": l, "w": w, "h": h, "unit": unit}
CU = {"k": "cube"}
S3 = {"k": "shapes3d", "shape": "cube", "show": ["faces"]}

# solids (x right, y back, z up)
S_learn = solid((0, 0, 0, 3, 2, 1))
S_i1 = solid((0, 0, 0, 3, 1, 1), (0, 1, 0, 1, 2, 1), (0, 0, 1, 1, 1, 2))                       # 5
S_i2 = lettered([solid((0, 0, 0, 4, 1, 1), s=30), solid((0, 0, 0, 2, 1, 2), s=30), solid((0, 0, 0, 3, 1, 1), (0, 0, 1, 1, 1, 2), s=30)])   # 4 each
S_i3 = solid((0, 0, 0, 2, 2, 2))                                                                # 8, 1 hidden
S_w1 = solid((0, 0, 0, 3, 1, 1), (0, 0, 1, 1, 1, 3), col="C")                                   # 5
S_w2 = solid((0, 0, 0, 3, 2, 1), (0, 0, 1, 2, 2, 2), col="B")                                   # Bilal 8, really 10 (2 hidden)
S_w3 = lettered([solid((0, 0, 0, 3, 2, 1), s=46), solid((0, 0, 0, 1, 1, 5), s=46)], gap=80)             # 6 and 5
S_y1 = solid((0, 0, 0, 1, 1, 5), col="B")                                                       # 5
S_y2 = solid((0, 0, 0, 3, 1, 1), (2, 1, 0, 3, 3, 1), (0, 0, 1, 1, 1, 2), col="C")               # 3 + 2 (back, right) + 1 = 6, all seen
S_y3 = lettered([solid((0, 0, 0, 2, 1, 2), s=26), solid((0, 0, 0, 4, 1, 1), s=26), solid((0, 0, 0, 3, 1, 1), (2, 0, 1, 3, 1, 3), s=26),
                 solid((0, 0, 0, 2, 2, 1), s=26)], gap=26)                                       # 4, 4, 5, 4
S_y4 = cuboid(3, 2, 2)                                                                          # 12
S_y5 = solid((0, 0, 0, 2, 2, 1), (0, 0, 1, 1, 2, 2), col="B")                                   # 6, 1 hidden
S_e1 = solid((0, 0, 0, 4, 1, 2), (0, 0, 2, 2, 1, 3), col="C")                                   # 10

WARM4 = [
    calc("9 × 6 =", "54", "Multiply", "fluency"),
    Wm(f'Count the squares. Write the area.{vis(grid_shape(5, 3, [(0, 0), (4, 0), (4, 2), (2, 2), (2, 3), (0, 3)], curved=False, cell=36, scale=None)[0])}'
       f'{big("{B} cm²")}', "10 cm²", "Count the squares. Write the area.", "Area", "last week"),
    calc("345 + 278 =", "623", "Add", "last term"),
    Wm(big(sf(2, 5) + " + " + sf(1, 5) + " = " + sf("{B}", 5)), "3", "2/5 + 1/5 = ___ fifths", "Fractions", "last month"),
]

L = dict(
    id="G4_Cubic_centimetres", warm_h=30, check_h=46,
    tools=["volume", "cube", "shapes3d", "dots"],
    grade="Grade 4",
    title="Cubic centimeters",
    slug="g4-cubic-centimetres",  # old title "Cubic centimetres" (UK spelling): the slug keeps the live URL
    ican="I can find the volume of a shape by counting cubes.",
    ccss="5.MD.C.3, 5.MD.C.4",
    wrm="WRM Year 5 · Summer Block 6 · Step 1",
    prereq=[
        dict(q=f'Count the cubes.{vis(solid((0, 0, 0, 4, 1, 1), s=40))}{big("{B} cubes")}', a="4 cubes", slide="Count the cubes."),
        dict(q='<p class="big">3 × 4 =</p>', a="12", slide="3 × 4 = ___", calc=True),
        dict(q=f'Count the squares. Write the area.{vis(grid_shape(3, 2, [(0, 0), (3, 0), (3, 2), (0, 2)], curved=False, cell=44)[0])}{big("{B} cm²")}',
             a="6 cm²", slide="Count the squares. Write the area."),
    ],
    intro=dict(
        vocab=[("volume", "the space a 3D shape takes up"), ("cube", "a 3D shape with 6 square faces"),
               ("cubic centimeter (cm³)", "a cube 1 cm long, 1 cm wide and 1 cm tall")],
        svg=S_learn,
        rule="Volume is the space a 3D shape takes up. Count the cubes. 1 cube is 1 cm³.",
        stem="The volume is ___ cubes. That is ___ cm³.",
    ),
    ido=[
        dict(prompt="Count the cubes. Write the volume.", svg=S_i1, work=fr("{B} cubes"), a="5 cubes"),
        dict(prompt="Find the volume of each shape. What do you notice?", svg=S_i2, work=fr("A {B}&nbsp; B {B}&nbsp; C {B}"),
             a="A 4, B 4, C 4 cubes. Same cubes, different shapes: the volume is the same."),
        dict(prompt="Each cube is 1 cm³. Some cubes are hidden. Find the volume.", svg=S_i3, work=fr("{B} cm³"),
             a="8 cm³ (2 layers of 4; 1 cube is hidden at the back)"),
    ],
    wedo=[
        dict(prompt="Each cube is 1 cm³. Find the volume.", svg=S_w1, work=fr("{B} cm³"), a="5 cm³"),
        dict(prompt="Bilal sees 8 cubes. Bilal says the volume is 8 cm³. Is Bilal right? Explain.", svg=S_w2, work=yes_no() + lines(1),
             a="No. 2 cubes are hidden at the back, under the top layer. Bottom 6 + top 4 = 10 cm³."),
        dict(wide=True, prompt="Circle the shape with the greater volume.", svg=S_w3, work=fr("A {B} cm³&nbsp; B {B} cm³"), a="A 6 cm³, B 5 cm³. A has the greater volume."),
    ],
    youdo=[
        dict(stars=1, prompt="Count the cubes. Write the volume.", svg=S_y1, work=fr("{B} cm³"), a="5 cm³"),
        dict(stars=1, prompt="Each cube is 1 cm³. Find the volume.", svg=S_y2, work=fr("{B} cm³"), a="6 cm³"),
        dict(stars=1, wide=True, prompt="Circle all the shapes with a volume of 4 cm³.", svg=S_y3, a="A, B and D (C has 5 cubes)"),
        dict(stars=2, prompt="Each cube is 1 cm³. Find the volume.", svg=S_y4, work=fr("{B} cm³"), a="12 cm³ (2 layers of 6)"),
        dict(stars=2, prompt="1 cube is hidden. Find the volume.", svg=S_y5, work=fr("{B} cm³"), a="6 cm³ (4 on the bottom, 2 on top)"),
        dict(stars=2, wide=True, prompt="Circle True or False for each one.",
             work=tf_rows("A cube 1 cm on each edge is 1 cm³.", "We measure volume in cm².", "2 shapes made of 6 cubes have the same volume."),
             a="True. False (volume is cm³). True."),
        dict(stars=3, prompt="Draw a solid with a volume of 8 cubes.", svg=iso_dots(12, 7, s=34), a="Any solid of 8 cubes, e.g. a 2 by 2 by 2 cube."),
        dict(stars=3, work=True, multistep=True,
             prompt="Saad builds a tower of 6 cubes. Ali builds a tower of 9 cubes. They join the towers. Find the volume. Each cube is 1 cm³.",
             a="6 + 9 = 15. The volume is 15 cm³."),
    ],
    exit=[
        dict(wide=True, prompt="Each cube is 1 cm³. Find the volume.", svg=S_e1, work=fr("{B} cm³"), a="10 cm³"),
        dict(wide=True, prompt="Draw a solid with a volume of 11 unit cubes.", svg=iso_dots(14, 6, s=32), a="Any solid of 11 cubes, e.g. a 4 by 2 layer and 3 cubes on top."),
    ],
)
L["student_intro"] = "In this lesson we will find volume by counting cubes. 1 cube is 1 cubic centimeter."

L["guide_src"] = "Guide D · WRM Y5 · Summer · Block 6 · Step 1 · Cubic centimeters"
L["guide_url"] = "https://drive.google.com/file/d/1YioZIbqisvP1dHJzRl50EGpVXpp4oWTh/view"
L["guide"] = guide(
    one="Volume is the space a 3D shape takes up, measured by counting unit cubes; a cube 1 cm on each edge is 1 cubic centimeter: “The volume of the shape is ___ cubes, ___ cm³.”",
    dnm="Count every cube, also the hidden ones. Same cubes in a new shape = the same volume. Area is cm² (squares), volume is cm³ (cubes).",
    model="Real centimeter cubes built into the shape, then the oblique picture of the same shape.",
    avoid="The formula length × width × height (next steps). Counting only the cubes you can see.",
    strands=["multiply (fluency)", "area (last week)", "add (last term)", "fractions (last month)"],
    checks=["Count 4 cubes in a row.", "3 × 4 = 12.", "Area by counting squares: 6 cm²."],
    gate="if counting a set of cubes is not secure, build every shape with real cubes. Run the instructional assistant pre-teach: build towers and count the cubes.",
    vocab=[("volume", "the space a 3D shape takes up"), ("cube", "a 3D shape with 6 square faces"),
           ("cubic centimeter (cm³)", "a cube 1 cm long, 1 cm wide and 1 cm tall")],
    words=["“How many cubes make the shape?”", "“Are there any hidden cubes?”", "“Is the volume the same or different? How do you know?”",
           "“What is the difference between 1 cm² and 1 cm³?”"],
    routine="Build it, count the cubes (layer by layer, hidden ones too), say “The volume is ___ cm³.”",
    route=["Recap: count cubes.", "1 cube is 1 cm³: volume is how many cubes.", "Same 4 cubes, 3 shapes: the same volume.",
           "Hidden cubes: count layer by layer.", "Compare volumes."],
    ido_watch=["<b>Counts faces, not cubes:</b> “Touch each cube once, not each face.”", "<b>Misses hidden cubes:</b> “What holds up the top cube?”"],
    talk="Partner A builds a shape with cubes. Partner B counts it and says “The volume is ___ cm³.” Swap.",
    wedo_watch=["<b>Agrees with Bilal:</b> “Build it. Lift the top layer. What is under it?”", "<b>Picks the taller shape:</b> “Count the cubes, not the height.”"],
    stuck="Build the shape with real cubes, then take it apart and count.",
    indep="Check every student's first ★ problem within 2 minutes. Cubes on every table. Read each question aloud. The ★★★ problems have dot paper and grid paper.",
    skip="Protect: count cubes, use cm³, count hidden cubes. Leave the drawing and the ★★★ problems until counting is secure.",
    exits=["10 cm³: counts cubes in 2 layers and uses cm³.", "Draws a solid of 11 cubes on dot paper: links volume to building."],
    show="Show Bilal's shape. “Bilal says 8 cm³. Do you agree? How can we check?” (Build it: 10 cubes.)",
    stems="“The volume is ___ cubes.” “Each cube is 1 cm³, so the volume is ___ cm³.” “There is a hidden cube under ___.”",
    support="Centimeter cubes, isometric dot paper, a 2 by 2 by 2 cube to take apart.",
)
finish_warm(L, WARM4, "Multiplication chart for box 1; grid paper for box 2; base 10 blocks for box 3; fraction bars for box 4.")
L["learn_guide"] = gd(intro="In this part we learn 3 words: volume, cube and cubic centimeter.",
                      point="Volume is the space a 3D shape takes up. We measure it in cubes: 1 cube with 1 cm edges is 1 cm³, so the number of cubes is the volume.",
                      ell="Hold up 1 cube: “1 cubic centimeter.” Trace a square face: “square centimeter is flat.” Students echo.",
                      student="“The volume is 6 cubes. That is 6 cm³.” Choral, partner, alone.",
                      tier2="Build the Learn shape with real cubes. Count them as you put them in a cup.",
                      watch="Saying cm² for volume. Response: “Squares are flat. Cubes fill space: cm³.”")

attach(L, {
    "prereq": [
        N("In this problem we count cubes.", "1 number for each cube: 4 cubes.", ["Touch each cube once.", "Say 1, 2, 3, 4.", "Write 4."],
          "Frame: “There are 4 cubes.”", "Build it with real cubes.", "Counting faces. Response: “Touch each cube once.”", tools=[V(4, 1, 1)]),
        N("In this problem we multiply.", "3 groups of 4 is 12.", ["Count in 4s: 4, 8, 12."], "Frame: “3 times 4 is 12.”", "Use a multiplication chart.",
          "Writing 7. Response: “Times, not plus.”", tools=[{"k": "multchart", "hit": [3, 4]}, {"k": "array", "rows": 3, "cols": 4, "showTotal": True}]),
        N("In this problem we find area by counting squares.", "Area is flat: 6 squares, 6 cm². Volume will be cubes.", ["Count the squares: 6.", "Write 6 cm²."],
          "Frame: “The area is 6 cm².”", "Touch each square.", "Writing cm³. Response: “Flat squares are cm².”",
          stuck="Gate: if counting is not secure, build each shape with cubes.", tools=[{"k": "grid", "cols": 3, "rows": 2}]),
    ],
    "ido": [
        N("In this problem we count cubes for volume.", "Volume is how many cubes make the shape: 5 cubes.", ["Touch each cube once.", "Count: 5.", "Write 5 cubes."],
          "Frame: “The volume is 5 cubes.”", "Build it with 5 real cubes.", "Counting faces. Response: “Count cubes, not faces.”",
          say="“How many cubes make the shape?”", tools=[CU]),
        N("In this problem we compare 3 shapes.", "Each shape uses 4 cubes, so each volume is 4: moving cubes does not change the volume.",
          ["Count A: 4.", "Count B: 4.", "Count C: 4.", "Say what is the same."], "Frame: “The volume is the same. The shapes are different.”",
          "Build A with 4 cubes, then move them to make B and C.", "Saying the tall one is bigger. Response: “Count the cubes in each.”",
          say="“Is the volume the same or different? How do you know?”", tools=[V(4, 1, 1), V(2, 1, 2)]),
        N("In this problem some cubes are hidden.", "2 layers of 4 cubes: 8 cm³. 1 cube at the back is under the top layer: we cannot see it, but it is there.",
          ["Count the top layer: 4.", "The bottom layer is the same: 4.", "4 + 4 = 8.", "Write 8 cm³."], "Frame: “There is a hidden cube under the top layer.”",
          "Build 2 by 2 by 2, then lift the top layer.", "Writing 7. Response: “What holds up the back top cube?”",
          say="“Are there any hidden cubes?”", tools=[V(2, 2, 2, "cm³")]),
    ],
    "wedo": [
        N("In this problem we find the volume together.", "Count each cube once: 5 cubes, each 1 cm³, so 5 cm³.", ["Count the bottom row.", "Count the tower.", "Add. Write cm³."],
          "Frame: “The volume is 5 cm³.”", "Build it with cubes.", "Counting the corner cube twice. Response: “Touch each cube once.”", tools=[CU]),
        N("In this problem we check what Bilal says.", "The bottom layer is 3 by 2 = 6 and the top layer is 2 by 2 = 4: 10. 2 bottom cubes at the back are under the top layer, so Bilal's 8 is too small.",
          ["Count the top layer: 4.", "Count the bottom layer: 3 in front, 3 at the back: 6.", "6 + 4 = 10.", "Bilal is not right."], "Frame: “Bilal is not right because ___.”",
          "Build it and lift the top layer.", "Agreeing with Bilal. Response: “Count layer by layer.”", tools=[V(3, 2, 1, "cm³"), V(2, 2, 1, "cm³")]),
        N("In this problem we compare 2 volumes.", "A is 6 cubes, B is 5 cubes, so A has the greater volume even though B is taller.",
          ["Count A: 6.", "Count B: 5.", "6 is greater than 5.", "Circle A."], "Frame: “A has the greater volume.”",
          "Build both and put the cubes in 2 rows.", "Circling the tall shape. Response: “Count the cubes, not the height.”", tools=[V(3, 2, 1), V(1, 1, 5)]),
    ],
    "youdo": [
        N("In this problem we count cubes.", "★ A tower of 5 cubes: 5 cm³.", ["Touch each cube.", "Count.", "Write cm³."], "Frame: “The volume is 5 cm³.”",
          "Build it.", "Writing cm². Response: “Cubes are cm³.”", tell="“Touch each cube once.”", tools=[V(1, 1, 5, "cm³")]),
        N("In this problem we find the volume.", "★ 3 in front, 2 going back on the right, 1 on top: 6 cm³.", ["Count the front row: 3.", "Count the cubes going back on the right: 2.", "Count the top cube: 1.", "Add: 6."],
          "Frame: “The volume is 6 cm³.”", "Build it with cubes.", "Counting the corner twice. Response: “Each cube once.”", tell="“Count each part, then add.”", tools=[CU, V(3, 1, 1, "cm³")]),
        N("In this problem we circle all shapes with 4 cubes.", "★ Count each shape: A 4, B 4, C 5, D 4.", ["Count A.", "Count B, C and D.", "Circle every shape with 4."],
          "Frame: “Shape ___ has a volume of 4 cm³.”", "Build each shape.", "Circling only one. Response: “Circle all that have 4.”",
          tell="“There can be more than 1 answer.”", tools=[V(2, 1, 2), V(4, 1, 1)]),
        N("In this problem we count in layers.", "★★ The top layer has 6 cubes. There are 2 layers: 6 + 6 = 12 cm³.", ["Count the top layer: 6.", "Count the layers: 2.", "6 + 6 = 12."],
          "Frame: “There are 2 layers of 6.”", "Build 1 layer, then a second.", "Counting only the faces you see. Response: “Each layer is the same.”",
          tell="“Count 1 layer. Then count the layers.”", tools=[V(3, 2, 2, "cm³")]),
        N("In this problem 1 cube is hidden.", "★★ The bottom layer is 4 cubes; the back-left cube is under the top. Top 2: 6 cm³.",
          ["Count the bottom layer: 4.", "Count the top: 2.", "4 + 2 = 6."], "Frame: “1 cube is hidden under ___.”", "Build it and lift the top cubes.",
          "Writing 5. Response: “What holds up the top cube at the back?”", tell="“Look for cubes under other cubes.”", tools=[CU]),
        N("In this problem we check 3 sentences.", "★★ 1 cm cube = 1 cm³; volume is cm³, not cm²; same cubes = same volume.",
          ["Read one sentence.", "Think of the cubes.", "Circle True or False."], "Teach True = right, False = not right.", "Hold a cube and a paper square.",
          "Calling sentence 2 true. Response: “Squares are flat. Is volume flat?”", tell="“Squares are cm². Cubes are cm³.”", tools=[CU]),
        N("In this problem we draw a solid.", "★★★ Join the dots to draw cubes: 8 cubes, e.g. 2 by 2 by 2.", ["Build it with 8 cubes first.", "Draw 1 cube on the dots.", "Add cubes next to it.", "Count: 8."],
          "Frame: “My solid has a volume of 8 cubes.”", "Build first, then draw the front row only.", "Drawing 8 faces, not 8 cubes. Response: “Count cubes.”",
          tell="“Build it first. Then draw it.”", reveals="Links building and drawing. Skip if overloaded.", tools=[V(2, 2, 2), {"k": "dots"}]),
        N("In this problem we solve a 2-step problem.", "★★★ The towers join, so the cubes add: 6 + 9 = 15 cm³.", ["Saad: 6 cubes.", "Ali: 9 cubes.", "Add: 15.", "Write 15 cm³."],
          "Frame: “The volume is ___ cm³.”", "Build 2 towers and join them.", "Writing 3 (subtracting). Response: “Join means put together.”",
          tell="“Join the towers. Add the cubes.”", reveals="Volume is additive. Skip if overloaded.", tools=[V(1, 1, 6), V(1, 1, 9)]),
    ],
    "exit": [
        N("In this problem we find the volume.", "10 cm³.", ["Count layer by layer."], "Read the question aloud.", "Read aloud.",
          "Writing cm² or 9. Note it; reteach hidden cubes.", reveals="Counts cubes and uses cm³.", tools=[V(4, 1, 2, "cm³"), V(2, 1, 1, "cm³")]),
        N("In this problem we draw a solid of 11 cubes.", "Any solid of 11 cubes.", ["Build it.", "Draw it."], "Read the question aloud.", "Read aloud.",
          "Drawing 11 faces. Note it for tomorrow.", reveals="Draws a solid with a given volume (CCSS assessment format).", tools=[{"k": "dots"}, V(4, 2, 1)]),
    ],
})
from lessons import _gd


def sup(c, v, say, tools):
    return dict(concrete=c, visual=v, say=say, tools=tools)


CB = "Give centimeter cubes."
SUP = {
    "prereq": [
        sup([CB, "Make a row of 4.", "Touch and move each cube as you count."], ["Draw 4 squares in a row; number them 1 to 4."], "“Each cube gets one number.”", [V(4, 1, 1)]),
        sup(["Make 3 rows of 4 cubes.", "Count in 4s: 4, 8, 12."], ["Draw a 3 by 4 array."], "“3 rows of 4 is 12.”", [{"k": "array", "rows": 3, "cols": 4, "showTotal": True}]),
        sup(["Cover the rectangle with 1 cm square tiles: 6 tiles."], ["Draw it on cm grid paper: 2 rows of 3."], "“Area counts flat squares: cm².”", [{"k": "grid", "cols": 3, "rows": 2}, {"k": "array", "rows": 2, "cols": 3, "showTotal": True}]),
    ],
    "ido": [
        sup([CB, "Build the shape: 3 in a row, 1 behind, 1 on top.", "Take it apart and count into a cup: 5."], ["Number each cube on the picture 1 to 5."], "“Volume is how many cubes make the shape.”", [CU, V(3, 1, 1, "cubes")]),
        sup([CB, "Build A with 4 cubes.", "Move the same 4 cubes to make B, then C."], ["Write the count under each shape: 4, 4, 4."], "“Same cubes, new shape: same volume.”", [V(4, 1, 1), V(2, 1, 2)]),
        sup([CB, "Build 2 by 2 by 2.", "Lift the top layer: 4 under, 4 on top."], ["Draw the top layer and the bottom layer side by side as 2 squares of 4."], "“A cube we cannot see is still there.”", [V(2, 2, 2, "cm³")]),
    ],
    "wedo": [
        sup([CB, "Build 3 in a row and a tower of 3 on the left end.", "Count each cube once: 5."], ["Color the corner cube once; number the cubes."], "“The corner cube is counted once.”", [V(3, 1, 1, "cm³"), V(1, 1, 3, "cm³")]),
        sup([CB, "Build a 3 by 2 bottom layer and a 2 by 2 top layer.", "Lift the top: 2 cubes were hidden."], ["Draw the 2 layers from above: 6 squares and 4 squares."], "“Count layer by layer, not only what you see.”", [V(3, 2, 1, "cm³"), V(2, 2, 1, "cm³")]),
        sup([CB, "Build A (3 by 2) and B (a tower of 5).", "Lay B flat beside A and count both."], ["Write 6 and 5 under the pictures."], "“Taller is not always more volume. Count the cubes.”", [V(3, 2, 1), V(1, 1, 5)]),
    ],
    "youdo": [
        sup([CB, "Build a tower of 5."], ["Number the cubes 1 to 5."], "“5 cubes is 5 cm³.”", [V(1, 1, 5, "cm³")]),
        sup([CB, "Build 3 in a row, 2 going back on the right, 1 on top of the left."], ["Number the cubes on the picture."], "“3 + 2 + 1 = 6.”", [CU, V(3, 1, 1, "cm³")]),
        sup([CB, "Build each shape A to D and count."], ["Write the count under each shape."], "“4 cubes in any shape is 4 cm³.”", [V(2, 1, 2), V(4, 1, 1), V(2, 2, 1)]),
        sup([CB, "Build 1 layer of 3 by 2: 6.", "Add a second layer: 12."], ["Draw 1 layer from above (6 squares); write × 2 layers."], "“6 in a layer, 2 layers.”", [V(3, 2, 2, "cm³")]),
        sup([CB, "Build 2 by 2 on the bottom, 2 on top at the left.", "Lift the top: see the hidden cube."], ["Draw bottom (4 squares) and top (2 squares)."], "“4 on the bottom, 2 on top: 6.”", [V(2, 2, 1, "cm³"), V(1, 2, 1, "cm³")]),
        sup(["Hold 1 cube and 1 paper square.", "The cube fills space (cm³); the square is flat (cm²).", "Build 6 cubes in 2 shapes: same count."], ["Draw a square and a cube side by side and label cm² and cm³."], "“Squares are flat; cubes fill space.”", [CU, V(3, 2, 1), V(6, 1, 1)]),
        sup([CB, "Build a solid with 8 cubes, e.g. 2 by 2 by 2.", "Draw one cube on the dot paper, then add the others."], ["Dot paper: draw the front row first."], "“Build it first, then draw it.”", [V(2, 2, 2), {"k": "dots"}]),
        sup([CB, "Build a tower of 6 and a tower of 9.", "Join them and count: 15."], ["Bar model: 6 and 9 make the whole."], "“Join means add the cubes.”", [V(1, 1, 6), V(1, 1, 9), {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [6, 9], "answer": 15}]),
    ],
    "exit": [
        sup([CB, "Build 4 by 1 by 2 (8) and put 2 on top of the left end.", "Count: 10."], ["Draw the layers: 4, 4 and 2."], "“Count layer by layer.”", [V(4, 1, 2, "cm³"), V(2, 1, 1, "cm³")]),
        sup([CB, "Build any solid with 11 cubes (e.g. 4 by 2 and 3 on top).", "Then draw it on the dot paper."], ["Dot paper: draw the bottom layer, then the top cubes."], "“11 cubes make a volume of 11 cubes.”", [{"k": "dots"}, V(4, 2, 1)]),
    ],
}
for sec, lst in SUP.items():
    assert len(lst) == len(L[sec]), (sec, len(lst))
    for p, sp in zip(L[sec], lst):
        p["guide"] = gd(**{**p["guide"].kw, "support": sp})

L["warm4_guides"] = [
    _gd(intro="In this box we multiply 9 × 6.", steps=["Think 10 × 6 = 60.", "Take away 1 six: 60 − 6 = 54."], point="9 sixes is 1 six less than 10 sixes.",
        ell="Frame: “9 × 6 = 54.”", tier2="Multiplication chart: row 9, column 6.", watch="Writing 56. Response: “10 sixes take away 1 six.”", tools=[{"k": "multchart", "hit": [9, 6]}],
        support=sup(["Make 9 rows of 6 counters.", "Add 1 more row to make 60, then take it away."], ["Draw a 9 by 6 array."], "“10 sixes is 60; 9 sixes is 6 less.”", [{"k": "array", "rows": 9, "cols": 6, "showTotal": True}])),
    _gd(intro="In this box we count squares to find the area.", steps=["Count the bottom part: 4 and 4.", "Count the top part: 2.", "8 + 2 = 10 cm²."], point="Area is how many squares cover the shape; each square is 1 cm².",
        ell="Frame: “The area is 10 cm².”", tier2="Touch and cross each square.", watch="Counting edges. Response: “Count the squares inside.”", tools=[{"k": "grid", "cols": 5, "rows": 3}],
        support=sup(["Cover the shape with square tiles; count them."], ["Split it into a 4 by 2 rectangle and a 2 by 1 piece."], "“8 squares and 2 squares make 10.”", [{"k": "array", "rows": 2, "cols": 4, "showTotal": True}, {"k": "grid", "cols": 5, "rows": 3}])),
    _gd(intro="In this box we add 345 + 278.", steps=["Ones: 5 + 8 = 13: write 3, exchange 1 ten.", "Tens: 4 + 7 + 1 = 12: write 2, exchange 1 hundred.", "Hundreds: 3 + 2 + 1 = 6. Answer 623."],
        point="10 ones make a ten and 10 tens make a hundred, so we exchange into the next column.", ell="Frame: “345 plus 278 is 623.”", tier2="Base 10 blocks.",
        watch="Writing 513 (lost exchanges). Response: “Where did the 10 go?”", tools=[{"k": "column", "op": "+", "a": 345, "b": 278}],
        support=sup(["Show 345 and 278 with base 10 blocks.", "Join; exchange 10 ones for a ten and 10 tens for a hundred."], ["Bar model: parts 345 and 278."], "“10 of one make 1 of the next.”", [{"k": "pvchart", "digits": 623}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [345, 278], "answer": 623}])),
    _gd(intro="In this box we add fifths.", steps=["2 fifths and 1 fifth.", "Add the fifths: 3 fifths.", "The fifths stay fifths: write 3."], point="We count fifths like objects: 2 fifths + 1 fifth = 3 fifths; the denominator names the part, so it stays 5.",
        ell="Frame: “2 fifths plus 1 fifth is 3 fifths.”", tier2="Fraction bar in fifths.", watch="Writing 3 over 10. Response: “Are they still fifths?”", tools=[{"k": "fractionbar", "den": 5, "shaded": 3}],
        support=sup(["Fraction strips: lay 2 fifth pieces and 1 more fifth piece.", "Count the pieces: 3 fifths."], ["Draw a bar in 5 parts; shade 2, then 1 more."], "“We add the parts, not the size of the parts.”", [{"k": "fractionbar", "den": 5, "shaded": 3}])),
]

big_boxes(L)
finish(L)

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 4 CCSS: Volume in cubic units is Grade 5 (5.MD.C.3-4)."
