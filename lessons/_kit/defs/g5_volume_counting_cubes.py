"""G5 · Volume - counting cubes. Lesson (G5 W23), CCSS 5.MD.C.3, 5.MD.C.4.
Sources: WRM Y6 Spring Block 5 (Area, perimeter and volume) Step 7 teaching slides, worksheet, TA pre-teach, answers,
true or false and its Guide D teaching guide (Curriculum Hub). Pictures are our own: solids of unit cubes (oblique view,
every cube drawn; some hidden behind or under others), cuboids pulled apart into layers. CCSS test formats added: count
the cubes in a stacked solid with hidden cubes; a prism of cubes in cubic inches. Year build yb54 (24 Nov)."""
from lessons import yes_no, lines
from defs._yb54 import (solid, cuboid, layers, lettered, para_lab, fr, frs, big, calc, Wm, vis, W, choices, tf_rows, big_boxes, finish,
                        N, attach, finish_warm, guide, gd, nc, mc, sf, grid_shape)

V = lambda l, w, h, unit="cm³": {"k": "volume", "l": l, "w": w, "h": h, "unit": unit, "layers": True}
CU = {"k": "cube"}
LAY = fr("{B} × {B} = {B} cm³")

S_i2 = solid((0, 0, 0, 3, 2, 1), (0, 0, 1, 2, 2, 2), (0, 0, 2, 1, 2, 3))          # 6 + 4 + 2 = 12
S_w2 = solid((0, 0, 0, 3, 2, 2), (0, 0, 2, 1, 2, 3), col="B")                     # 12 + 2 = 14
S_y5 = solid((0, 0, 0, 4, 2, 1), (0, 0, 1, 2, 2, 2), (0, 0, 2, 1, 1, 3), col="C")  # 8 + 4 + 1 = 13
S_e2 = solid((0, 0, 0, 2, 2, 1), (0, 1, 1, 2, 2, 2), (0, 0, 1, 1, 1, 2), col="B")  # 4 + 2 + 1 = 7

WARM4 = [
    calc("7 × 9 =", "63", "Multiply", "fluency"),
    Wm(f'Find the area.{vis(para_lab(6, 4, w=220, hpx=110, off=60))}{big("{B} cm²")}', "24 cm²", "A parallelogram has base 6 cm and height 4 cm. Find the area.",
       "Area", "last week"),
    Wm(big(sf(3, 4) + " of 12 = {B}"), "9", "3/4 of 12 = ___", "Fractions", "last month"),
    calc("0.6 × 4 =", "2.4", "Decimals", "last term"),
]

L = dict(
    id="G5_Volume_counting_cubes", warm_h=30, check_h=46,
    tools=["volume", "cube", "shapes3d", "multchart"],
    grade="Grade 5",
    title="Volume - counting cubes",
    ican="I can find volume by counting cubes in layers.",
    ccss="5.MD.C.3, 5.MD.C.4",
    wrm="WRM Year 6 · Spring Block 5 · Step 7",
    prereq=[
        dict(q=f'Count the cubes.{vis(solid((0, 0, 0, 3, 1, 1), (0, 0, 1, 3, 1, 2), s=40))}{big("{B} cubes")}', a="6 cubes", slide="Count the cubes."),
        dict(q=f'Count the squares.{vis(grid_shape(4, 3, [(0, 0), (4, 0), (4, 3), (0, 3)], curved=False, cell=36, scale=None)[0])}{big("{B} squares")}',
             a="12 squares", slide="Count the squares. 4 in a row, 3 rows."),
        dict(q='<p class="big">12 × 3 =</p>', a="36", slide="12 × 3 = ___", calc=True),
    ],
    intro=dict(
        vocab=[("volume", "how many cubes fill a 3D shape"), ("cubic centimeter (cm³)", "1 cube, 1 cm on each edge"),
               ("layer", "1 flat level of cubes")],
        svg=layers(3, 2, 2, s=36),
        rule="Count the cubes in 1 layer. Count the layers. Multiply. Count hidden cubes too.",
        stem="There are ___ cubes in each layer. There are ___ layers. The volume is ___ cm³.",
    ),
    ido=[
        dict(prompt="Each cube is 1 cm³. Count 1 layer. Count the layers. Find the volume.", svg=layers(3, 2, 3, s=30, gap=30, across=True), work=LAY, a="6 × 3 = 18 cm³"),
        dict(prompt="Each cube is 1 cm³. Some cubes are hidden. Find the volume.", svg=S_i2, work=fr("{B} + {B} + {B} = {B} cm³"),
             a="Bottom 6 + middle 4 + top 2 = 12 cm³"),
        dict(prompt="Each cube is 1 cubic inch. Find the volume.", svg=cuboid(4, 3, 2), work=fr("{B} × {B} = {B} cubic inches"), a="12 × 2 = 24 cubic inches"),
    ],
    wedo=[
        dict(prompt="Each cube is 1 cm³. Find the volume.", svg=cuboid(5, 2, 2, col="C"), work=LAY, a="10 × 2 = 20 cm³"),
        dict(prompt="Find the volume. Some cubes are hidden.", svg=S_w2, work=fr("{B} cubic units"), a="2 layers of 6 = 12, and 2 on top: 14 cubic units"),
        dict(prompt="Tiny says the volume is 11 cm³. Is Tiny right? Explain.", svg=cuboid(3, 3, 2, col="B"), work=yes_no() + lines(1),
             a="No. 9 cubes in each layer and 2 layers: 9 × 2 = 18 cm³."),
    ],
    youdo=[
        dict(stars=1, prompt="Each cube is 1 cm³. Find the volume.", svg=cuboid(4, 2, 1), work=fr("{B} cm³"), a="8 cm³"),
        dict(stars=1, prompt="Each cube is 1 cm³. Find the volume.", svg=cuboid(2, 2, 3, col="C"), work=LAY, a="4 × 3 = 12 cm³"),
        dict(stars=1, wide=True, prompt="Circle the shape with a volume of 12 cm³.",
             svg=lettered([cuboid(3, 2, 2, s=28), cuboid(4, 1, 2, s=28), cuboid(3, 2, 1, s=28)]), a="A (3 × 2 × 2 = 12). B is 8, C is 6."),
        dict(stars=2, prompt="Each cube is 1 cubic inch. Find the volume.", svg=cuboid(5, 2, 3, s=30, col="B"), work=fr("{B} cubic in."),
             a="10 in each layer × 3 layers = 30 cubic inches"),
        dict(stars=2, prompt="Find the volume. Some cubes are hidden.", svg=S_y5, work=fr("{B} cubic units"), a="8 + 4 + 1 = 13 cubic units"),
        dict(stars=2, wide=True, prompt="Circle True or False for each one.",
             work=tf_rows("3 long, 2 wide, 2 tall is 12 cubes.", "Hidden cubes do not count.", "4 layers of 5 cubes is 20 cm³."),
             a="True. False (hidden cubes fill space too). True."),
        dict(stars=3, work=True, multistep=True,
             prompt="A box holds 3 layers of cubes. Each layer has 4 rows of 5 cubes. How many cubes fill the box?",
             a="1 layer: 4 × 5 = 20. 3 layers: 20 × 3 = 60 cubes."),
        dict(stars=3, prompt="Sara has 24 cubes. She makes a cuboid with all of them. Write a length, width and height.",
             work=fr("{B} × {B} × {B} = 24"), a="Any, e.g. 4 × 3 × 2, 6 × 2 × 2, 2 × 2 × 6, 8 × 3 × 1."),
    ],
    exit=[
        dict(wide=True, prompt="A cuboid has 9 cubes in each layer. It has 2 layers. Find the volume.", work=fr("{B} cm³"), a="9 × 2 = 18 cm³"),
        dict(wide=True, prompt="Each cube is 1 cm³. 1 cube is hidden. Find the volume.", svg=S_e2, work=fr("{B} cm³"), a="7 cm³"),
    ],
)
L["student_intro"] = "In this lesson we will find volume by counting cubes in layers. We count the hidden cubes too."

L["guide_src"] = "Guide D · WRM Y6 · Spring · Block 5 · Step 7 · Volume: counting cubes"
L["guide_url"] = "https://drive.google.com/file/d/1EEkOzXA57ugYKvFgL1aOsb6d7WArMY5q/view"
L["guide"] = guide(
    one="Volume is the number of unit cubes that fill a solid, found by counting the cubes in 1 layer and multiplying by the number of layers: “Count each layer, then the layers, and do not forget the hidden cubes.”",
    dnm="Every layer of a cuboid is the same, so cubes in 1 layer × layers = volume. Hidden cubes fill space too. 1 cube = 1 cm³ (or 1 cubic inch).",
    model="Real cubes built into a cuboid, then pulled apart into layers; the picture with the layers drawn apart.",
    avoid="The formula length × width × height before layers make sense (next step). Counting only the faces you can see.",
    strands=["multiply (fluency)", "area (last week)", "fractions (last month)", "decimals (last term)"],
    checks=["Count 6 cubes.", "4 rows of 3 squares: 12.", "12 × 3 = 36."],
    gate="if counting cubes in a picture is not secure, build every shape with real cubes. Run the TA pre-teach: build 2 layers of 6 and count.",
    vocab=[("volume", "how many cubes fill a 3D shape"), ("cubic centimeter (cm³)", "1 cube, 1 cm on each edge"), ("layer", "1 flat level of cubes")],
    words=["“How many cubes are in 1 layer?”", "“How many layers are there?”", "“Are any cubes hidden? How do you know?”", "“Is there a quicker way than counting 1 by 1?”"],
    routine="Find 1 layer, count it (rows × cubes in a row), count the layers, multiply, add any extra cubes, write the unit.",
    route=["Recap: count cubes; rows × columns.", "Pull a cuboid apart into layers: each layer is the same.", "Cubes in 1 layer × layers.",
           "Stacked solids: count each level, hidden cubes too.", "Cubic inches: the same counting, a new unit."],
    ido_watch=["<b>Counts only what is seen:</b> “What holds up the top cube?”", "<b>Adds the layers:</b> “3 layers of 6: that is 6 + 6 + 6, or 6 × 3.”"],
    talk="Partner A says the cubes in 1 layer. Partner B says the number of layers. Together say “___ × ___ = ___ cm³.” Swap.",
    wedo_watch=["<b>Agrees with Tiny:</b> “Count 1 layer. How many layers?”", "<b>Misses the hidden cubes in a stack:</b> “Count the bottom level first: it is under everything.”"],
    stuck="Build the shape with real cubes, then lift off 1 layer at a time.",
    indep="Check every student's first ★ problem within 2 minutes. Cubes on every table. Read each question aloud. The ★★★ box problem has grid paper.",
    skip="Protect: cubes in 1 layer × layers, hidden cubes. Leave the ★★★ problems until layers are secure.",
    exits=["9 × 2 = 18 cm³: uses cubes in a layer × layers.", "7 cm³: includes the hidden cube."],
    show="Show the Tiny cuboid. “Tiny says 11 cm³. Do you agree? How many in 1 layer? How many layers?” (9 × 2 = 18.)",
    stems="“There are ___ cubes in each layer.” “There are ___ layers.” “___ × ___ = ___ cm³.” “There is a hidden cube under ___.”",
    support="Centimeter cubes, inch cubes, the volume explorer tool, a cuboid to pull apart.",
)
finish_warm(L, WARM4, "Multiplication chart for box 1; grid paper for box 2; fraction bars for box 3; place value chart for box 4.")
L["learn_guide"] = gd(intro="In this part we learn 3 words: volume, cubic centimeter and layer.",
                      point="A cuboid is made of equal layers. Count the cubes in 1 layer, count the layers, multiply: that is the volume, because every layer is the same.",
                      ell="Lift 1 layer of real cubes: “1 layer.” Count the layers with fingers. Students echo “layer”.",
                      student="“There are 6 cubes in each layer. There are 2 layers. The volume is 12 cm³.” Choral, partner, alone.",
                      tier2="Build the 2 layers with real cubes. Count 1 layer, then put the second on top.",
                      watch="Counting faces, not cubes. Response: “Touch each cube once. Faces are not cubes.”")

attach(L, {
    "prereq": [
        N("In this problem we count cubes.", "2 rows of 3: 6 cubes.", ["Count the bottom row: 3.", "Count the top row: 3.", "3 + 3 = 6."],
          "Frame: “There are 6 cubes.”", "Build it.", "Counting faces. Response: “Touch each cube once.”", tools=[V(3, 1, 2, "cubes")]),
        N("In this problem we count squares in rows.", "4 in a row, 3 rows: 4 × 3 = 12. A layer of cubes is the same.", ["Count 1 row: 4.", "Count the rows: 3.", "4 × 3 = 12."],
          "Frame: “3 rows of 4 is 12.”", "Draw it on grid paper.", "Counting 1 by 1 and losing count. Response: “Count 1 row, then the rows.”", tools=[{"k": "grid", "cols": 4, "rows": 3}]),
        N("In this problem we multiply.", "12 × 3: 10 × 3 = 30 and 2 × 3 = 6, so 36.", ["10 × 3 = 30.", "2 × 3 = 6.", "30 + 6 = 36."],
          "Frame: “12 times 3 is 36.”", "Use base 10 blocks: 3 groups of 12.", "Writing 15. Response: “Times, not plus.”",
          stuck="Gate: if counting cubes is not secure, build every shape.", tools=[{"k": "multchart"}]),
    ],
    "ido": [
        N("In this problem we count in layers.", "Each layer is 3 by 2 = 6 cubes. 3 equal layers: 6 × 3 = 18 cm³.", ["Count 1 layer: 6.", "Count the layers: 3.", "6 × 3 = 18.", "Write cm³."],
          "Frame: “There are 6 cubes in each layer. There are 3 layers.”", "Build 1 layer of 6; stack 3.", "Adding 6 + 3. Response: “3 layers of 6: multiply.”",
          say="“How many cubes are in 1 layer? How many layers?”", tools=[V(3, 2, 3)]),
        N("In this problem some cubes are hidden.", "Count level by level from the bottom: 6, then 4, then 2. The bottom cubes hold up the top ones, so they are there: 12 cm³.",
          ["Bottom level: 3 by 2 = 6.", "Middle level: 2 by 2 = 4.", "Top level: 2.", "6 + 4 + 2 = 12."], "Frame: “There is a hidden cube under ___.”",
          "Build it from the bottom up.", "Writing 9 (only seen cubes). Response: “What holds up the top cubes?”", say="“Are any cubes hidden? How do you know?”", tools=[CU]),
        N("In this problem the unit is cubic inches.", "Same counting, new unit: 4 by 3 = 12 in a layer, 2 layers: 24 cubic inches.",
          ["Count 1 layer: 12.", "Count the layers: 2.", "12 × 2 = 24.", "Write cubic inches."], "Frame: “The volume is 24 cubic inches.”",
          "Hold an inch cube and a centimeter cube.", "Writing cm³. Response: “Each cube is 1 cubic inch.”", tools=[V(4, 3, 2, "cubes")]),
    ],
    "wedo": [
        N("In this problem we find the volume together.", "1 layer is 5 by 2 = 10. 2 layers: 10 × 2 = 20 cm³.", ["Count 1 layer.", "Count the layers.", "Multiply."],
          "Frame: “___ × ___ = ___ cm³.”", "Build 1 layer.", "Counting only the front. Response: “The layer goes back too.”", tools=[V(5, 2, 2)]),
        N("In this problem we count a stacked solid.", "The big part is 2 layers of 6 = 12. 2 more cubes on top: 14 cubic units.", ["Count the big part in layers.", "Count the cubes on top.", "Add."],
          "Frame: “The volume is 14 cubic units.”", "Build it.", "Missing the hidden back cubes. Response: “Each layer is 3 by 2.”", tools=[CU]),
        N("In this problem we check what Tiny says.", "1 layer is 3 by 3 = 9. 2 layers: 18. Tiny added 9 + 2.", ["Count 1 layer: 9.", "Count the layers: 2.", "9 × 2 = 18.", "Tiny is not right."],
          "Frame: “Tiny is not right because ___.”", "Build 2 layers of 9.", "Agreeing with Tiny. Response: “2 layers of 9: is that 11?”", tools=[V(3, 3, 2)]),
    ],
    "youdo": [
        N("In this problem we count cubes.", "★ 1 layer of 4 by 2: 8 cm³.", ["Count the front row.", "Count the back row.", "Add."], "Frame: “The volume is 8 cm³.”",
          "Build it.", "Writing 4. Response: “There is a row at the back.”", tell="“Count the back row too.”", tools=[V(4, 2, 1)]),
        N("In this problem we count in layers.", "★ 1 layer is 2 by 2 = 4. 3 layers: 12 cm³.", ["Count 1 layer: 4.", "Count the layers: 3.", "4 × 3 = 12."],
          "Frame: “There are 4 cubes in each layer.”", "Build 1 layer and stack.", "Adding 4 + 3. Response: “3 layers of 4.”", tell="“Count 1 layer. Then the layers.”", tools=[V(2, 2, 3)]),
        N("In this problem we choose the shape.", "★ A: 6 × 2 = 12. B: 4 × 2 = 8. C: 6 × 1 = 6.", ["Find each volume.", "Circle the one with 12."], "Frame: “Shape ___ has a volume of 12 cm³.”",
          "Build each one.", "Choosing the tallest. Response: “Count the cubes.”", tell="“Find all 3 volumes first.”", tools=[V(3, 2, 2), V(4, 1, 2)]),
        N("In this problem the unit is cubic inches.", "★★ 1 layer 5 by 2 = 10. 3 layers: 30 cubic inches.", ["Count 1 layer.", "Count the layers.", "Multiply.", "Write cubic inches."],
          "Frame: “The volume is 30 cubic inches.”", "Build it with inch cubes.", "Writing cm³. Response: “Read the unit.”", tell="“Check the unit: cubic inches.”", tools=[V(5, 2, 3, "cubes")]),
        N("In this problem we count a stacked solid.", "★★ Bottom 4 by 2 = 8, middle 2 by 2 = 4, top 1: 13 cubic units.", ["Count the bottom level.", "Count the middle level.", "Count the top.", "Add."],
          "Frame: “There is a hidden cube under ___.”", "Build from the bottom up.", "Missing hidden cubes. Response: “What holds up the top?”",
          tell="“Count from the bottom up. Each level goes back too.”", tools=[CU]),
        N("In this problem we check 3 sentences.", "★★ 3 × 2 × 2 = 12 is true; hidden cubes count; 5 × 4 = 20 is true.", ["Read one sentence.", "Picture the cubes.", "Circle True or False."],
          "Teach True = right, False = not right.", "Build each one.", "Calling sentence 2 true. Response: “Does a hidden cube take up space?”", tell="“Build it in your mind.”", tools=[V(3, 2, 2)]),
        N("In this problem we solve a 2-step problem.", "★★★ 1 layer: 4 rows of 5 = 20. 3 layers: 20 × 3 = 60 cubes.", ["Find 1 layer: 4 × 5.", "Multiply by the layers: × 3.", "Write 60 cubes."],
          "Frame: “1 layer has ___ cubes. The box holds ___ cubes.”", "Draw 1 layer on the grid.", "Writing 12 (4 + 5 + 3). Response: “1 layer first: 4 rows of 5.”",
          tell="“Step 1: 1 layer. Step 2: times the layers.”", reveals="Plans 2 steps. Skip if overloaded.", tools=[V(5, 4, 3)]),
        N("In this problem we build a cuboid from 24 cubes.", "★★★ Any 3 numbers that multiply to 24: 4 × 3 × 2.", ["Choose 1 layer, e.g. 4 by 3 = 12.", "How many layers make 24? 2.", "Write 4 × 3 × 2 = 24."],
          "Frame: “My cuboid is ___ by ___ by ___.”", "Build it with 24 cubes.", "Writing 3 numbers that add to 24. Response: “Multiply to check.”",
          tell="“Multiply your 3 numbers. Do you get 24?”", reveals="Links layers to 3 lengths. Skip if overloaded.", tools=[V(4, 3, 2)]),
    ],
    "exit": [
        N("In this problem we use layers.", "9 × 2 = 18 cm³.", ["Cubes in a layer × layers."], "Read the question aloud.", "Read aloud.",
          "Writing 11. Note it; reteach layers.", reveals="Uses cubes in 1 layer × layers."),
        N("In this problem 1 cube is hidden.", "7 cm³.", ["Count level by level."], "Read the question aloud.", "Read aloud.",
          "Writing 6. Note it for tomorrow.", reveals="Includes the hidden cube."),
    ],
})
big_boxes(L)
finish(L)
