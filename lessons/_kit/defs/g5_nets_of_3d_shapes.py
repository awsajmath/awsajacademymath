"""Grade 5 · Nets of 3D shapes.
Sources: WRM Y6 Summer Block 1 (Shape) Step 11 teaching slides, worksheet, answers, true or false, TA pre-teach and
its Guide D teaching guide (Curriculum Hub). A net is a flat shape that folds to make a 3D shape: one 2D shape for
each face. Count the faces, name their shapes, then fold the net in your head: no faces overlap and there are no
gaps. A cube has 6 square faces, but not every 6 squares fold into a cube. Pictures are our own: nets drawn big on a
square grid (and some that are NOT nets), 3D solids. Test formats practised: multiple choice, "circle all that apply",
True / False with "Explain". Year build yb71."""
from lessons import lines
from defs._yb71 import (N, attach, finish_warm, guide, gd, fr, frs, TF, wq, Wm, calc, mc, choices, net, nets_row,
                        solids_row, shape3d, raw_row)

S3 = lambda shape, **k: dict({"k": "shapes3d", "shape": shape, "show": ["net"]}, **k)
NET = lambda k, c=70: net(k, cell=c)

WARM4 = [
    calc("48 ÷ 6 =", "8", "Division facts", "fluency"),
    Wm(wq("Find 1/4 of 80.") + fr("{B}"), "20", "Find 1/4 of 80.", "Fractions of amounts", "last year"),
    calc("7, 11, 15, 19,", "23", "Patterns: add 4", "last year"),
    Wm(wq("Find the mean of 4, 6 and 8.") + fr("The mean is {B}."), "6", "Find the mean of 4, 6 and 8.", "Statistics", "last term"),
]

L = dict(
    id="G5_Nets_of_3D_shapes", warm_h=30, check_h=46,
    tools=["shapes3d", "shapes2d", "grid"],
    grade="Grade 5",
    title="Nets of 3D shapes",
    ican="I can match a net to the 3D shape it makes.",
    ccss="6.G.A.4",
    wrm="WRM Year 6 · Summer Block 1 · Step 11",
    prereq=[
        dict(q=wq("How many faces does a cube have?", shape3d("cube", size=140)) + fr("{B} faces"), a="6", slide="How many faces does a cube have?"),
        dict(q=wq("Name the 3D shape. Circle.", shape3d("prism", size=140)) + choices(["cube", "triangular prism", "pyramid"]), a="triangular prism",
             slide="What is this 3D shape?"),
        dict(q=wq("What shape are the faces of a cube? Circle.") + choices(["square", "triangle", "circle"]), a="square", slide="What shape are the faces of a cube?"),
    ],
    intro=dict(
        vocab=[("net", "a flat shape that folds to make a 3D shape"), ("face", "a flat surface of a 3D shape"),
               ("prism", "a 3D shape with the same face at each end")],
        svg=raw_row([NET("cube", 60), shape3d("cube", size=170)], gap=80, letters=False),
        rule="Count the faces. Name the face shapes. Fold the net in your head: no faces overlap and there are no gaps.",
        stem="The net of a ___ has ___ and ___.",
    ),
    ido=[
        dict(wide=True, prompt="Circle all the nets that fold to make a cube.", svg=nets_row(["cube", "not_cube_row", "cube2", "not_cube_sq"]),
             work=choices(["A", "B", "C", "D"]), a="A and C",
             notes="All 4 have 6 squares. Fold each in your head. B has 5 in a row: 2 faces overlap. D has a block of 4: it cannot close."),
        dict(wide=True, prompt="Which 3D shape does this net make? Circle.", svg=NET("tri_prism", 80),
             work=choices(["triangular prism", "square-based pyramid", "cube"]), a="triangular prism (3 rectangles and 2 triangles)",
             notes="3 rectangles fold into a tube. The 2 triangles close the ends. The same face at each end: a prism."),
        dict(wide=True, prompt="Fatima says: “This net will make a cube.” Circle True or False. Explain.", svg=NET("not_cube_5", 80), work=TF,
             a="False. A cube has 6 faces. The net has only 5 squares.", notes="Count the squares: 5. A cube needs 6. 1 face would be missing."),
    ],
    wedo=[
        dict(wide=True, prompt="Which 3D shape does this net make? Circle.", svg=NET("sq_pyramid", 80),
             work=mc(["cube", "square-based pyramid", "triangular prism"]), a="b) square-based pyramid"),
        dict(wide=True, prompt="Count the faces of the net. Circle the shape it makes.", svg=NET("cuboid", 60), work=fr("{B} faces") + choices(["cube", "cuboid"]),
             a="6 faces; rectangular prism"),
        dict(wide=True, prompt="Circle all the nets of a cube.", svg=nets_row(["cube_t", "not_cube_sq", "cube3"]), work=choices(["A", "B", "C"]), a="A and C"),
        dict(prompt="A net has 4 rectangles and 2 squares. Which 3D shape does it make? Circle.",
             work=mc(["cube", "cuboid", "triangular prism", "square-based pyramid"]), a="b) rectangular prism"),
    ],
    youdo=[
        dict(stars=1, wide=True, prompt="Count the faces in the net.", svg=NET("cube", 64), work=fr("{B} faces"), a="6"),
        dict(stars=1, wide=True, prompt="Which 3D shape does this net make? Circle.", svg=NET("tetra", 64),
             work=mc(["triangular-based pyramid", "cube", "triangular prism"]), a="a) triangular-based pyramid"),
        dict(stars=1, wide=True, prompt="Which 3D shape does this net make? Circle.", svg=NET("cuboid", 56),
             work=mc(["cube", "cuboid", "square-based pyramid"]), a="b) rectangular prism"),
        dict(stars=2, wide=True, prompt="Circle all the nets of a cube.", svg=nets_row(["not_cube_row", "cube2", "cube_t", "not_cube_5"]),
             work=choices(["A", "B", "C", "D"]), a="B and C"),
        dict(stars=2, wide=True, prompt="Complete the sentence about the net of a triangular prism.", svg=NET("tri_prism", 64),
             work=fr("{B} rectangles and {B} triangles"), a="3 rectangles and 2 triangles"),
        dict(stars=2, wide=True, prompt="The faces are 1 square and 4 triangles. Circle the 3D shape.",
             svg=solids_row(["cube", "pyramid", "prism"], size=120, names=["A", "B", "C"]), work=choices(["A", "B", "C"]), a="B (square-based pyramid)"),
        dict(stars=3, wide=True, prompt="Dhiyab says: “This net will make a square-based pyramid.” Circle True or False. Explain.", svg=NET("not_pyramid", 70),
             work=TF + lines(1), a="False. It has only 3 triangles. A square-based pyramid needs 4 triangles."),
        dict(stars=3, prompt="Draw a net of a cube. Use 6 squares. Make it different from a cross.", multistep=True,
             a="any cube net, for example 4 squares in a row with 1 above the first and 1 below the last"),
    ],
    exit=[
        dict(wide=True, prompt="How many squares are in the net of a cube?", work=fr("{B} squares"), a="6"),
        dict(wide=True, prompt="A net has 4 rectangles and 2 squares. Which 3D shape does it make? Circle.", work=mc(["cube", "cuboid", "triangular prism"]),
             a="b) rectangular prism"),
    ],
)
L["student_intro"] = "In this lesson we will look at nets. We find the 3D shape each net makes."

L["guide_src"] = "Guide D · WRM Y6 · Summer · Block 1 · Step 11 · Nets of 3-D shapes"
L["guide_url"] = "https://drive.google.com/file/d/1zh3ukaTkFnAAG9Uya3py8ybL6R31YsBT/view"
L["guide"] = guide(
    one="A net is one 2D shape for each face of a 3D shape: “The net of a triangular prism has 3 rectangles and 2 triangles. I know it makes a prism because ...”",
    dnm="The right number of faces is not enough: the faces must be arranged so they fold with no overlap and no gap. Count first, then fold in your head.",
    model="Real cut-out nets folded in front of the class, then nets drawn on a square grid beside the 3D shape they make.",
    avoid="Naming a shape from 1 face only. Saying any 6 squares make a cube.",
    strands=["division facts (fluency)", "fractions of amounts (last year)", "patterns (last year)", "statistics (last term)"],
    checks=["A cube has 6 faces.", "Point to the triangular prism.", "The faces of a cube are squares."],
    gate="if students cannot name the faces of a cube, prism and pyramid, stop: hold up real solids and trace each face with a finger, naming its shape.",
    vocab=[("net", "a flat shape that folds to make a 3D shape"), ("face", "a flat surface of a 3D shape"), ("prism", "a 3D shape with the same face at each end")],
    words=["“How many faces does a ___ have? What shapes are they?”", "“Fold it in your head. Do 2 faces land on top of each other?”",
           "“Which faces will be opposite?”", "“How do you know?”"],
    routine="Count the faces. Name each face shape. Pick a base face. Fold the others up in your head. Check: no overlap, no gap. Name the 3D shape.",
    route=["Fold a real cube net. Count 6 squares.", "Which 6-square shapes fold to a cube? Try them.", "Nets of a rectangular prism and a triangular prism: faces and shapes.",
           "Square-based pyramid: 1 square and 4 triangles.", "From faces to the solid: 4 rectangles and 2 squares.", "Check a wrong net: missing or overlapping faces."],
    ido_watch=["<b>Circles every 6-square net:</b> “Fold it. Do 2 faces land on the same side?”", "<b>Names the prism a pyramid:</b> “Same face at each end? That is a prism.”"],
    talk="Partner A counts and names the faces. Partner B folds it in their head and names the 3D shape. Swap.",
    wedo_watch=["<b>Picks the block of 4 squares:</b> “Fold it. Can the block close up?”", "<b>Says a cube for 4 rectangles and 2 squares:</b> “Are all the faces squares?”"],
    stuck="Give a real cut-out of the net. Fold it. Then find the same net on the sheet.",
    indep="Check every student's first ★ problem within 2 minutes. Squared paper and scissors on the tables to test nets. Read each problem aloud.",
    skip="Protect: count faces, name face shapes, match net to solid. Leave the pyramid check (★★★ 7) and drawing a net (★★★ 8) until matching is secure.",
    exits=["6 squares.", "4 rectangles and 2 squares: a rectangular prism."],
    show="Show a cross-shaped net. “Fatima says this is a net of a cube. True or false? Fold it in your head. How do you know?” True: 6 squares, no overlap.",
    stems="“The net of a ___ has ___ and ___.” “I know this net makes a ___ because ___.”",
    support="Real 3D shapes, cut-out nets to fold, squared paper, scissors.",
)
finish_warm(L, WARM4, "Give a multiplication chart for box 1, a bar of 4 parts for box 2, a number line for box 3 and counters for box 4.")
L["learn_guide"] = gd(intro="In this part we learn 3 words: net, face and prism.",
                      point="A cube has 6 square faces, so its net has 6 squares. When the net folds, each square becomes 1 face of the cube.",
                      ell="Fold a real net while saying “face” for each square. Students echo: “The net of a cube has 6 squares.”",
                      student="“The net of a cube has 6 squares.” Choral, partner, alone.",
                      tier2="Give each student a cut-out cube net. Number the faces 1 to 6. Fold it.",
                      watch="Students who think a net is any drawing of the solid. Response: “A net is flat. It folds up.”")

attach(L, {
    "prereq": [
        N("In this problem we count the faces of a cube.", "A cube has 6 flat faces: top, bottom and 4 sides. Some are hidden.", ["Count the faces you see: 3.",
          "Add the hidden ones: 3.", "Write 6."], "Frame: “A cube has 6 faces.”", "Hold a real cube and touch each face.", "Writing 3. Response: “Some faces are hidden at the back.”",
          tools=[S3("cube", show=["faces"])]),
        N("In this problem we name a 3D shape.", "A triangular prism has a triangle at each end and rectangles between.", ["Look for 2 triangle ends.", "Circle triangular prism."],
          "Frame: “It is a triangular prism.”", "Hold real solids: cube, prism, pyramid.", "Circling pyramid. Response: “Does it have the same face at each end?”",
          tools=[{"k": "shapes3d", "shapes": ["cube", "triangular prism", "square pyramid"]}]),
        N("In this problem we name the faces of a cube.", "Every face of a cube is a square.", ["Look at 1 face.", "4 equal sides: a square."], "Frame: “The faces are squares.”",
          "Trace a face of a real cube.", "Circling circle. Response: “Does a cube have curved faces?”", tools=[S3("cube", show=["faces2d"])]),
    ],
    "ido": [
        N("In this problem we find nets of a cube.", "All 4 have 6 squares, but only A and C fold with no overlap. B has 5 in a row: the ends overlap. D has a block of 4: it cannot close.",
          ["Count the squares: 6.", "Fold each in your head.", "Circle A and C."], "Frame: “A folds to make a cube.”",
          "Cut out B and D and try to fold them.", "Circling all 4. Response: “Fold it. Do 2 faces land on the same side?”", say="“Fold it in your head.”",
          tools=[S3("cube")]),
        N("In this problem we name the shape a net makes.", "3 rectangles fold into a tube. The 2 triangles close the ends. Same face at each end: a triangular prism.",
          ["Count: 3 rectangles, 2 triangles.", "Fold the rectangles into a tube.", "The triangles close the ends."], "Frame: “3 rectangles and 2 triangles make a triangular prism.”",
          "Fold a real triangular prism net.", "Saying pyramid. Response: “Do the triangles meet at a point or close the ends?”", tools=[S3("triangular prism")]),
        N("In this problem we check Fatima.", "A cube has 6 faces. This net has 5 squares, so 1 face is missing: it makes an open box, not a cube.",
          ["Count the squares: 5.", "A cube needs 6.", "Circle False."], "Frame: “A cube has 6 faces, but the net has only 5.”",
          "Fold it: show the open top.", "Circling True. Response: “Count the squares. How many faces does a cube need?”", tools=[S3("cube")]),
    ],
    "wedo": [
        N("In this problem we name a net.", "1 square and 4 triangles. The triangles fold up and meet at a point: a square-based pyramid.",
          ["Count: 1 square, 4 triangles.", "Fold the triangles up.", "Circle b)."], "Frame: “1 square and 4 triangles make a square-based pyramid.”",
          "Fold a real pyramid net.", "Circling c). Response: “Do the triangles meet at a point?”", tools=[S3("square pyramid")]),
        N("In this problem we count faces.", "6 faces: 4 long rectangles and 2 squares. The faces are not all squares, so it is a rectangular prism.",
          ["Count the faces: 6.", "Are they all squares? No.", "Circle rectangular prism."], "Frame: “It has 6 faces. It is a rectangular prism.”",
          "Color the 2 squares one color, the rectangles another.", "Circling cube. Response: “Are all the faces squares?”", tools=[S3("cuboid")]),
        N("In this problem we find nets of a cube.", "A is a cross (a column of 4 with 1 on each side). C is a staircase. B has a block of 4 squares: it cannot fold.",
          ["Count the squares in each.", "Fold each in your head.", "Circle A and C."], "Frame: “C folds into a cube.”",
          "Cut out C and fold it.", "Circling B. Response: “Can a block of 4 squares fold into a box?”", tools=[S3("cube")]),
        N("In this problem we go from faces to the shape.", "6 faces: 4 rectangles and 2 squares. That is a rectangular prism: b).",
          ["Count the faces: 6.", "Not all squares.", "Circle b)."], "Frame: “4 rectangles and 2 squares make a rectangular prism.”",
          "Hold a real rectangular prism. Count its faces.", "Circling a). Response: “A cube has only squares.”", tools=[S3("cuboid", show=["faces2d"])]),
    ],
    "youdo": [
        N("In this problem we count the faces.", "The net has 6 squares, so the shape has 6 faces.", ["Touch each square.", "Count: 6."], "Frame: “The net has 6 faces.”",
          "Number each square 1 to 6.", "Counting a square twice. Response: “Number each square.”", tell="“Number each face as you count.”", tools=[S3("cube")]),
        N("In this problem we name the shape.", "4 triangles. 1 triangle is the base and 3 fold up to a point: a triangular-based pyramid.",
          ["Count: 4 triangles.", "Fold 3 up to a point.", "Circle a)."], "Frame: “4 triangles make a triangular-based pyramid.”",
          "Fold a real net.", "Circling c) (prism). Response: “A prism has rectangles too.”", tell="“Count the triangles.”", tools=[S3("triangular pyramid")]),
        N("In this problem we name the shape.", "6 faces: long rectangles and 2 squares. It makes a rectangular prism.", ["Count: 6 faces.", "Not all squares.", "Circle b)."],
          "Frame: “It makes a rectangular prism.”", "Color the 2 square ends.", "Circling a). Response: “Are all the faces squares?”", tell="“Check: are all the faces the same?”",
          tools=[S3("cuboid")]),
        N("In this problem we find nets of a cube.", "B and C fold into a cube. A has 5 in a row: 2 faces overlap. D has only 5 squares.",
          ["Count the squares.", "Fold each in your head.", "Circle B and C."], "Frame: “B is a net of a cube.”",
          "Cut out the nets and fold them.", "Circling D. Response: “Count the squares: 5 or 6?”", tell="“There can be more than 1 answer.”", tools=[S3("cube")]),
        N("In this problem we describe a net.", "A triangular prism has 3 rectangle faces and 2 triangle ends.", ["Count the rectangles: 3.", "Count the triangles: 2."],
          "Frame: “3 rectangles and 2 triangles.”", "Color rectangles blue and triangles red.", "Writing 3 triangles. Response: “Count again: which shape is which?”",
          tell="“Count each shape.”", tools=[S3("triangular prism")]),
        N("In this problem we go from faces to the shape.", "1 square base and 4 triangles that meet at a point: a square-based pyramid, B.",
          ["Look for 1 square.", "Look for 4 triangles.", "Circle B."], "Frame: “1 square and 4 triangles: a pyramid.”", "Hold real solids and count faces.",
          "Circling C. Response: “A prism has rectangles. Where are the 4 triangles?”", tell="“Match the faces to the shape.”",
          tools=[{"k": "shapes3d", "shapes": ["cube", "square pyramid", "triangular prism"], "show": ["faces2d"]}]),
        N("In this problem we check Dhiyab.", "A square-based pyramid has 1 square and 4 triangles. This net has only 3 triangles, so 1 face is missing.",
          ["Count the triangles: 3.", "A pyramid needs 4.", "Circle False."], "Frame: “It needs 4 triangles. It has 3.”",
          "Fold a real net with 1 triangle covered.", "Circling True. Response: “Count the faces. Is one missing?”", tell="“Count the faces first.”",
          reveals="Checks a net by its faces.", tools=[S3("square pyramid")]),
        N("In this problem we draw a net.", "There are 11 nets of a cube. Any 6 squares that fold with no overlap work, for example 4 in a row with 1 above and 1 below.",
          ["Draw 4 squares in a row.", "Add 1 above and 1 below.", "Fold it in your head to check."], "Frame: “My net has 6 squares.”",
          "Cut out 6 paper squares and arrange them first.", "Drawing a block of 4. Response: “Fold it. Can it close?”", tell="“Use 6 squares. Check it folds.”",
          reveals="Can build a net, not only spot one.", tools=[S3("cube")]),
    ],
    "exit": [
        N("In this problem we recall the net of a cube.", "6 squares.", ["A cube has 6 square faces."], "Read the question aloud.", "Read aloud; no prompting.",
          "Writing 4. Note it.", reveals="Links faces and net."),
        N("In this problem we match faces to a shape.", "4 rectangles and 2 squares: a rectangular prism.", ["Count the faces.", "Not all squares."], "Read the question aloud.",
          "Read aloud.", "Circling cube. Note it.", reveals="Matches a net to a solid by its faces."),
    ],
})


# ---- 26 Nov additions: support card on every problem, warm-up guides, tools pre-loaded with each problem's numbers ----
from lessons import _gd as _gdl


def SC(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _support(L, cards, warm):
    for sec, lst in cards.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            g = p.get("guide", "")
            kw = getattr(g, "kw", None)
            if kw is not None:
                kw = dict(kw, support=s); kw.setdefault("tools", s["tools"])
                g2 = type(g)(_gdl(**kw)); g2.kw = kw; p["guide"] = g2
            else:
                p["guide"] = ("" if "gtools" in g else _gdl(tools=s["tools"])) + g + _gdl(support=s)
    assert len(warm) == 4
    L["warm4_guides"] = [_gdl(**w) for w in warm]
    for w, g in zip(L["warm4"], L["warm4_guides"]): w["guide"] = g

FACES = {"cube": "6 squares", "cuboid": "2 squares and 4 rectangles", "triangular prism": "2 triangles and 3 rectangles",
         "square pyramid": "1 square and 4 triangles", "triangular pyramid": "4 triangles"}
def _net(shape, extra=""):
    nm = shape.replace("square pyramid", "square-based pyramid").replace("triangular pyramid", "triangular-based pyramid")
    return SC([f"Hold a real {nm}. Touch and count each face: {FACES[shape]}.", f"Cut out the net (squared paper). Fold it up around the {nm}." + (" " + extra if extra else ""),
               "Check: every face is covered once, no overlap, no gap."],
              [f"Draw the net. Color matching faces the same color ({FACES[shape]}).", "Mark with an arrow which way each face folds."],
              f"“Each shape in the net becomes one face of the {nm}.”", [S3(shape), {"k": "shapes3d", "shape": shape, "show": ["faces2d"]}])
CUBE_TEST = SC(["Cut out each 6-square net from squared paper.", "Fold it: does it close into a cube with no overlap?", "Keep the ones that work."],
               ["Shade the square that will be the base.", "Number the other faces and mark where each lands: top, front, back, left, right.", "Two faces on the same place: not a net."],
               "“6 squares is not enough. They must fold with no overlap and no gap.”", [S3("cube"), {"k": "grid", "cols": 8, "rows": 6}])
_support(L, {
    "prereq": [_net("cube", "Count: top, bottom and 4 sides."), _net("triangular prism"), _net("cube", "Trace one face: 4 equal sides, a square.")],
    "ido": [CUBE_TEST, _net("triangular prism"),
            SC(["Cut out the 5-square net. Fold it.", "It makes an open box: the top is missing."], ["Count the squares: 5. A cube needs 6."], "“A cube has 6 faces, so its net has 6 squares.”", [S3("cube")])],
    "wedo": [_net("square pyramid"), _net("cuboid"), CUBE_TEST, _net("cuboid")],
    "youdo": [_net("cube", "Number each square 1 to 6 as you count."), _net("triangular pyramid"), _net("cuboid"), CUBE_TEST, _net("triangular prism"),
              _net("square pyramid"),
              SC(["Hold a square-based pyramid: 1 square and 4 triangles.", "Cut out the net on the sheet and fold it: one side stays open."], ["Count the triangles in the net: 3.", "A square-based pyramid needs 4."],
                 "“Count each kind of face. All must be there.”", [S3("square pyramid")]),
              SC(["Make a cube net with 6 square tiles (or cut squared paper).", "Try 4 in a row with 1 above the first and 1 below the last. Fold it to check."],
                 ["Draw it on squared paper. Number the faces.", "Check no two faces land in the same place."], "“There are 11 different nets of a cube. Find one that is not a cross.”",
                 [S3("cube"), {"k": "grid", "cols": 8, "rows": 6}])],
    "exit": [_net("cube"), _net("cuboid")],
}, [
    dict(intro="In this box we use a division fact.", point="48 ÷ 6 asks how many 6s make 48: 8 × 6 = 48, so 8.", steps=["Think: 6 × ___ = 48.", "6 × 8 = 48: 8."],
         ell="Frame: “48 divided by 6 is ___.”", tier2="Multiplication chart: find 48 in the 6 column.", watch="Writing 7 or 9. Response: “Count in 6s to 48.”",
         tools=[{"k": "multchart", "col": 6}],
         support=SC(["Take 48 counters. Make groups of 6.", "Count the groups: 8."], ["Array of 8 rows of 6."], "“Division undoes multiplication.”",
                    [{"k": "array", "rows": 8, "cols": 6, "showTotal": True}])),
    dict(intro="In this box we find a quarter of 80.", point="A quarter is 1 of 4 equal parts: 80 ÷ 4 = 20.", steps=["Split 80 into 4 equal parts.", "1 part is 20."],
         ell="Frame: “A quarter of 80 is ___.”", tier2="8 ten rods in 4 cups.", watch="Writing 320 or 76. Response: “4 equal parts: share.”",
         tools=[{"k": "barmodel", "mode": "share", "total": 80, "groups": 4, "each": "?"}],
         support=SC(["Share 8 ten rods into 4 cups: 2 tens each.", "2 tens = 20."], ["Bar of 80 in 4 equal parts: 20 each."], "“A quarter means 4 equal parts.”",
                    [{"k": "barmodel", "mode": "share", "total": 80, "groups": 4, "each": "?"}])),
    dict(intro="In this box we continue a pattern.", point="The rule is add 4: 19 + 4 = 23.", steps=["Check the rule: 7 + 4 = 11.", "19 + 4 = 23."],
         ell="Frame: “The next number is ___.”", tier2="Number line: jumps of 4.", watch="Writing 22 (+3). Response: “What do we add each time?”",
         tools=[{"k": "numberline", "from": 0, "to": 25, "step": 1, "labels": "all", "jumps": [[7, 11, "+4"], [11, 15, "+4"], [15, 19, "+4"], [19, 23, "+4"]]}],
         support=SC(["Build towers of 7, 11, 15, 19 cubes.", "Each tower has 4 more: the next has 23."], ["Number line from 7 with jumps of 4."], "“A rule does the same thing every time.”",
                    [{"k": "numberline", "from": 0, "to": 25, "step": 1, "labels": "all", "jumps": [[7, 11, "+4"], [11, 15, "+4"], [15, 19, "+4"], [19, 23, "+4"]]}])),
    dict(intro="In this box we find the mean.", point="The mean shares the total equally: 4 + 6 + 8 = 18, 18 ÷ 3 = 6.", steps=["Add: 18.", "Divide by 3: 6."],
         ell="Frame: “The mean is ___.”", tier2="Cube towers of 4, 6 and 8: level them.", watch="Dividing by 2. Response: “How many numbers?”",
         tools=[{"k": "barchart", "cats": ["A", "B", "C"], "vals": [4, 6, 8]}],
         support=SC(["Build towers of 4, 6 and 8 cubes.", "Move 2 cubes from the 8 to the 4: all are 6."], ["Bar graph of 4, 6, 8 with a line at 6."], "“The mean makes all the towers the same.”",
                    [{"k": "barchart", "cats": ["A", "B", "C"], "vals": [4, 6, 8]}])),
])

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 5 CCSS: Nets of 3-D shapes are Grade 6 (6.G.A.4)."
