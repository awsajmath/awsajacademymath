"""Grade 1 · Recognise 2D and 3D shapes.
Sources: WRM Y2 Autumn Block 3 Step 1 (Recognise 2-D and 3-D shapes): teaching slides, worksheet, TA pre-teach,
true or false, and its Guide D teaching guide (Curriculum Hub). Slides give the I Do / We Do (flat or solid, name the
shape, hexagons in any orientation, sort into 2D and 3D, odd one out, Jaber's shape), the worksheet gives the You Do
(match names, odd one out, count each shape), the Guide D exit ticket gives the Exit. Pictures are our own: flat shapes
drawn flat, solids drawn in 3D, a two-column 2D / 3D chart."""
import svg
from lessons import yes_no, _gd
from defs._cc_b1 import w4, fr, choices, vis, big, cstack
from defs._g1_shapes import SQUARE, TRI, RECT, PENT, HEX, C_HEX, SCALENE, RIGHT_TRI, ARROW, reg, turn
from defs._yb14_c import S, W, mh, strip, cards, tchart, name_cards, scatter, count_rows

TF = '<p class="frame"><span class="pick">True</span> <span class="pick">False</span></p>'
DIAMOND_SQ = reg(4)                      # a square turned onto a corner
TRI_DOWN = turn(TRI, 180)
PENT_T = turn(PENT, 20)
HEX_P = reg(6)                           # hexagon with a corner at the top
SH = lambda *n: {"k": "shapes2d", "shapes": list(n)}
S3 = lambda *n: {"k": "shapes3d", "shapes": list(n)}


def sort_pic(items, size=78, h=120):
    """lettered shapes above an empty 2D / 3D chart to write the letters in."""
    return W(cstack(strip(items, size=size, letters=True, gap=16), tchart(w=250, h=h), gap=14))


def match_pic(items, names, size=86):
    """lettered shapes beside name cards with a box for a letter."""
    return W(svg.side_by_side(strip(items, size=size, letters=True, gap=14), name_cards(names), gap=36))


W4, WARM = w4([
    dict(q=big("8 + 7 = {B}"), a="15", slide="8 + 7 = ___", strand="Add facts", when="fluency", calc=True),
    dict(q=f'Count in tens.{big("40, 50, {B}")}', a="60", slide="Count in tens: 40, 50, ___", strand="Counting", when="last term"),
    dict(q=f'Count. How many?{vis(svg.base10(5, 3, s=11))}{big("{B}")}', a="53", slide="5 tens and 3 ones. How many?", strand="Place value", when="last month"),
    dict(q=big("46 − 20 = {B}"), a="26", slide="46 − 20 = ___", strand="Subtract tens", when="last week", calc=True),
])

L = dict(
    id="G1_Recognise_2D_and_3D_shapes", warm_h=30, check_h=46,
    tools=["shapes2d", "shapes3d", "objects"],
    grade="Grade 1",
    title="Recognize 2D and 3D shapes",
    slug="g1-recognise-2d-and-3d-shapes",  # old title "Recognise 2D and 3D shapes" (UK spelling): the slug keeps the live URL
    ican="I can name 2D and 3D shapes and sort them.",
    ccss="1.G.A.1",
    wrm="WRM Year 2 · Autumn Block 3 · Step 1",
    warm_domains=["Add facts", "Counting", "Place value", "Subtract tens"],
    warm4=W4, warm=WARM,
    prereq=[
        dict(q=f'Circle the <b>triangle</b>.{vis(strip([S(SQUARE, "green"), S(TRI, "yellow"), S("circle", "pink")], size=64, letters=True))}{choices(["A", "B", "C"])}',
             a="B", slide="Circle the triangle: A, B or C?"),
        dict(q=f'Circle the <b>sphere</b>.{vis(strip([("cube", "orange"), ("sphere", "red"), ("cylinder", "purple")], size=64, letters=True))}{choices(["A", "B", "C"])}',
             a="B", slide="Circle the sphere: A, B or C?"),
        dict(q=f'Name the shape.{vis(strip([S(PENT, "orange")], size=74))}{choices(["pentagon", "hexagon"])}', a="pentagon", slide="Name the shape: pentagon or hexagon?"),
    ],
    intro=dict(
        vocab=[("2D shape", "a flat shape"), ("3D shape", "a solid shape you can hold"), ("solid", "it takes up space")],
        svg=tchart([S(SQUARE, "green"), S("circle", "pink")], [("cube", "yellow"), ("cylinder", "purple")], w=250, h=140, size=76),
        rule="Flat shapes are 2D. Solid shapes are 3D. A turned shape keeps its name.",
        stem="A ___ is a 2D shape. A ___ is a 3D shape.",
    ),
    ido=[
        dict(prompt="Is it 2D or 3D? Write 2D or 3D.", svg=strip([S(SQUARE, "green"), ("cube", "green")], size=110, gap=70, boxes=True),
             a="square: 2D · cube: 3D",
             notes="DO: Lay a paper square flat on the table. Hold up a cube. SAY: “The square is flat. It is 2D. The cube is solid. I can hold it. It is 3D.”"),
        dict(prompt="Circle the hexagons.", svg=cards([S(HEX, "blue"), S(HEX_P, "blue"), S(C_HEX, "blue"), S(PENT, "blue")], per=4, size=96),
             work=choices(["A", "B", "C", "D"]), a="A, B and C (6 sides each). D is a pentagon (5 sides).",
             notes="ASK: “Do all hexagons look the same?” Count the sides of each: 6, 6, 6, 5. SAY: “A turned shape keeps its name. 6 sides means hexagon.”"),
    ],
    wedo=[
        dict(prompt="Sort the shapes. Write the letters.", wide=True,
             svg=sort_pic([S(TRI_DOWN, "pink"), ("pyramid", "pink"), ("cylinder", "purple"), ("cube", "yellow"), S("circle", "yellow"), S(DIAMOND_SQ, "blue")]),
             a="2D: A, E, F · 3D: B, C, D",
             notes="Partners hold each real shape. ASK: “Is it flat or solid?” Flat goes in 2D. Solid goes in 3D. Then ASK: “What is the same in each column?”"),
        dict(prompt="Match the shape to its name. Write the letter.", svg=match_pic([("sphere", "red"), ("cone", "green"), ("cylinder", "blue")], ["cylinder", "sphere", "cone"]),
             a="cylinder C · sphere A · cone B",
             notes="Hold each real solid. Name it together. ASK: “Which one has a point?” (the cone)"),
        dict(prompt="Circle the odd one out.", svg=mh(cards([("cube", "yellow"), ("tall", "pink"), S(TRI, "pink"), ("pyramid", "pink")], per=2, size=96), 44),
             work=choices(["A", "B", "C", "D"]), a="C, the triangle. It is the only 2D shape.",
             notes="ASK: “Which one is flat?” The triangle is 2D. The others are solid: 3D. ASK: “Could another shape be the odd one out? Why?”"),
        dict(prompt="Esraa says: “This is a square.” Do you agree?", svg=mh(strip([("cube", "orange")], size=130), 30),
             work=yes_no() + fr("It is a {B}."), a="No. It is a cube, a 3D shape. Its faces are squares.",
             notes="Hand out cubes. ASK: “Can you hold it? Then it is solid. It is a cube.” SAY: “A face of the cube is a square. The whole shape is a cube.”"),
    ],
    youdo=[
        dict(stars=1, wide=True, prompt="Match the shape to its name. Write the letter.",
             svg=match_pic([S("circle", "pink"), S(RECT, "teal"), S(PENT, "orange"), S(HEX, "red")], ["hexagon", "circle", "pentagon", "rectangle"], size=80),
             a="hexagon D · circle A · pentagon C · rectangle B"),
        dict(stars=1, prompt="Circle the 3D shape.", svg=strip([S("circle", "blue"), ("cylinder", "blue"), S(RECT, "blue")], size=96, letters=True),
             work=choices(["A", "B", "C"]), a="B, the cylinder"),
        dict(stars=1, prompt="Match the shape to its name. Write the letter.", svg=match_pic([("cube", "yellow"), ("pyramid", "pink"), ("cuboid", "green")], ["cuboid", "cube", "pyramid"], size=80),
             a="rectangular prism C · cube A · pyramid B"),
        dict(stars=2, prompt="Circle the odd one out.", svg=cards([S(SQUARE, "green"), S(DIAMOND_SQ, "yellow"), ("cube", "yellow"), S(SQUARE, "red", s=0.6)], per=2, size=84),
             work=choices(["A", "B", "C", "D"]), a="C, the cube. It is the only 3D shape."),
        dict(stars=2, wide=True, prompt="Sort the shapes. Write the letters.",
             svg=sort_pic([("cone", "orange"), S(RECT, "green"), ("sphere", "blue"), S(TRI_DOWN, "yellow"), ("cuboid", "purple"), S(HEX_P, "pink")]),
             a="2D: B, D, F · 3D: A, C, E"),
        dict(stars=2, prompt="Circle the triangles.", svg=cards([S(TRI_DOWN, "yellow"), S(SCALENE, "yellow"), S(ARROW, "yellow"), S(RIGHT_TRI, "yellow")], per=4, size=84),
             work=choices(["A", "B", "C", "D"]), a="A, B and D (3 sides each). C has 4 sides."),
        dict(stars=3, prompt="Jaber's shape is 2D. It has 5 sides. Circle Jaber's shape.",
             svg=cards([S(HEX, "purple"), ("pyramid", "purple"), S(PENT_T, "purple"), S(SQUARE, "purple")], per=2, size=84),
             work=choices(["A", "B", "C", "D"]), a="C, the pentagon"),
        dict(stars=3, wide=True, prompt="Count each shape. Write how many.",
             svg=W(svg.side_by_side(scatter([S(TRI, "yellow")] * 5 + [S("circle", "pink")] * 4 + [S(SQUARE, "green")] * 3 + [S(RECT, "purple", s=0.8)] * 2, cols=5, rows=4, cell=74, size=54, seed=7),
                                    count_rows([(S(TRI, "yellow"), "triangle"), (S("circle", "pink"), "circle"), (S(SQUARE, "green"), "square"), (S(RECT, "purple"), "rectangle")], bh=50), gap=30)),
             a="triangle 5 · circle 4 · square 3 · rectangle 2"),
    ],
    exit=[
        dict(wide=True, prompt="True or false? A cube is a 3D shape.", work=TF, a="True. A cube is solid."),
        dict(wide=True, prompt="Sort the shapes. Write the letters.", svg=W(svg.side_by_side(strip([S(TRI, "green"), ("cylinder", "orange"), S("circle", "blue"), ("cube", "pink")], size=70, letters=True, gap=14), tchart(w=200, h=80), gap=40)),
             a="2D: A, C · 3D: B, D"),
    ],
)
L["student_intro"] = "In this lesson we will name 2D and 3D shapes and sort them into flat and solid."

L["guide_src"] = "Guide D · WRM Y2 · Autumn · Block 3 · Step 1 · Recognize 2-D and 3-D shapes"
L["guide_url"] = "https://drive.google.com/file/d/10w7fOhOPIjWBdchP2JX_6IOh59WPJEu0/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>A 2D shape is flat. A 3D shape is solid: you can hold it. We name each shape and sort it: “A ___ is a 2D shape.” “A ___ is a 3D shape.”</p>
<div class="dnm"><b>Do not miss:</b> decide flat or solid first, then name it. A turned shape keeps its name. A cube is not “a square”: its faces are squares.</div>
<h4>Key model</h4><p>Real flat shape tiles and real solids, sorted into a two-column chart: 2D shapes | 3D shapes.</p>
<h4>Avoid</h4><p>Counting sides, corners, faces or edges: later steps this block.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: add facts, counting, place value, subtract tens.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Name a triangle.</li><li>Name a sphere.</li><li>Name a pentagon.</li></ul>
<div class="dnm"><b>Gate:</b> if students cannot name the Grade K shapes the usual way up (circle, square, triangle, cube, sphere, cylinder), run the instructional assistant pre-teach first: pick up each shape and name it.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>2D shape</b> = a flat shape</li><li><b>3D shape</b> = a solid shape you can hold</li><li><b>solid</b> = it takes up space</li></ul>
<h4>Teacher words</h4><ul><li>“Is this shape flat or solid?”</li><li>“Name this shape.”</li><li>“It is turned. Is it still the same shape?”</li><li>“Which shapes are 2D? Which are 3D? How do you know?”</li></ul>
<h4>Routine</h4><p>See it, touch it (flat or solid?), say it, sort it. Choral, partner, alone.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Flat or solid: a square and a cube.</li><li>Hexagons in different turns and shapes: count the sides, the name stays.</li></ol>
<h4>Watch for</h4><ul><li><b>Names by turn (“that is not a square, it is tipped”):</b> turn the tile back: “Same shape?”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>A holds a shape and asks “Flat or solid?”. B answers and names it with the stem. Swap.</p>
<h4>Watch for</h4><ul><li><b>Calls a cube “a square”:</b> “Can you hold it? Then it is solid: a cube.”</li><li><b>Mixes up 2D and 3D:</b> feel a tile and a block: “flat is 2D, solid is 3D.”</li><li><b>Odd one out by color:</b> “Which is the only flat one?”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Real shape tiles and solids on every table. Check every student's first ★ problem within 2 minutes. Read each question aloud.</p>
<h4>Skip if overloaded</h4><p>Protect: match names, find the 3D shape, sort into 2D and 3D. Leave Jaber's 5-sided shape and the count table until naming and sorting are secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>A cube is a 3D shape: true. Shows: solid is 3D, a cube is not its face.</li><li>Sort a triangle, cylinder, circle and cube. Shows: sorts by flat or solid.</li></ul>
<h4>Show call</h4><p>Hold up a paper circle and a real cylinder. “Which is 2D? Which is 3D? How do you know?” (The circle is flat: 2D. The cylinder is solid: 3D.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“A ___ is a 2D shape.” “A ___ is a 3D shape.” “It is 2D because it is flat.” “It is 3D because it is solid.”</p><h4>Support</h4><p>Shape tiles, solids, 2 hoops or a 2-column mat, a feely bag.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    tier2="Read every box aloud. Help: count on from 8 with fingers; say the 10s on a hundred square; count the rods as 10s; take away 2 rods from 46.")
for p, g in zip(L["prereq"], [
    _gd(intro="In this problem we find the triangle.", steps=["Say the name of each shape.", "Find the triangle.", "Circle B."], tools=[SH("square", "triangle", "circle")],
        point="Name a 2D shape from Grade K.", say="“Which is the triangle?”", ell="Point and say each name with the class: square, triangle, circle.",
        tier2="Hold real tiles; forced choice: “triangle or circle?”", watch="Circling the square. Response: “A triangle has 3 sides. Count them.”",
        stuck="Gate: if naming is not secure, run the instructional assistant pre-teach first."),
    _gd(intro="In this problem we find the sphere.", steps=["Say the name of each solid.", "Find the sphere.", "Circle B."], tools=[S3("cube", "sphere", "cylinder")],
        point="Name a 3D shape from Grade K.", say="“Which is the sphere?”", ell="Teach “sphere” with a real one: “round all over”.",
        tier2="Hold the real cube, sphere and cylinder.", watch="Calling it a circle. Response: “Can you hold it? It is solid: a sphere.”"),
    _gd(intro="In this problem we name a 5-sided shape.", steps=["Count the sides: 5.", "5 sides is a pentagon.", "Circle pentagon."], tools=[SH("pentagon", "hexagon")],
        point="Pentagon and hexagon are often mixed up.", say="“Count the sides. 5 or 6?”", ell="Word card: pentagon 5, hexagon 6.",
        tier2="Put a counter on each side as you count.", watch="Choosing hexagon. Response: “Count again. How many sides?”"),
]): p["guide"] = g
L["learn_guide"] = _gd(intro="In this part we learn 3 words: 2D shape, 3D shape and solid.",
                       point="A 2D shape is flat. A 3D shape is solid. Decide flat or solid first, then name it.",
                       ell="Pre-teach 3 words. Gesture: flat hand on the table for 2D, two hands around a solid for 3D. Read “2D” as “two-D”.",
                       student="“A ___ is a 2D shape. A ___ is a 3D shape.” Rehearse: choral, partner, on your own.",
                       tier2="Every student holds a flat tile and a solid. Try to pick up the flat one: it lies flat.")
for p, g in zip(L["ido"], [
    _gd(intro="In this problem we look at a square and a cube.", steps=["Touch the square: it is flat.", "Hold the cube: it is solid.", "Say: “A square is a 2D shape.”", "Say: “A cube is a 3D shape.”"],
        tools=[SH("square"), S3("cube")], point="Flat is 2D; solid is 3D. A cube is not a square.", say="“Is it flat or solid?”", student="“A cube is a 3D shape.”",
        ell="Gesture flat and solid as you say each word.", tier2="Lay a paper square on a cube face: the face is a square, the whole shape is a cube.",
        watch="Calling the cube a square. Response: “Can you hold it? Then it is solid: a cube.”"),
    _gd(intro="In this problem we find all the hexagons.", steps=["Count the sides of A: 6.", "Count B and C: 6 each.", "Count D: 5.", "A, B and C are hexagons."],
        tools=[SH("hexagon", {"name": "hexagon", "rotate": 30}, {"name": "hexagon", "regular": False}, "pentagon")], point="A turned or stretched hexagon is still a hexagon.",
        say="“Do all hexagons look the same?”", student="“It is a hexagon because it has 6 sides.”", ell="Frame: “It has ___ sides. It is a ___.”",
        tier2="Turn a real hexagon tile round in your hand.", watch="Rejecting C because it looks odd. Response: “Count the sides. 6 sides means hexagon.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="In this problem we sort 6 shapes into 2D and 3D.", steps=["Look at A: flat or solid?", "Flat: write A under 2D.", "Solid: write the letter under 3D.", "Do each shape."],
        tools=[SH("triangle", "circle", "square"), S3("square pyramid", "cylinder", "cube")], point="Sort by flat or solid, not by color.",
        say="“Flat or solid? Which column?”", student="“It is 3D because it is solid.”", ell="Point to the 2D and 3D headings as you say them.",
        tier2="Sort real shapes into 2 hoops first, then write the letters.", watch="The pink triangle and pink pyramid in one column. Response: “Same color, but is it flat or solid?”"),
    _gd(intro="In this problem we match 3 solids to their names.", steps=["Name A.", "Find its name card.", "Write A in the box.", "Do B and C."],
        tools=[S3("sphere", "cone", "cylinder")], point="Name the 3D shapes: sphere, cone, cylinder.", say="“Which one has a point?”", student="“B is a cone.”",
        ell="Read each name card aloud together first.", tier2="Hold each real solid as you match it.", watch="Mixing up the cone and the cylinder. Response: “A cone has a point.”"),
    _gd(intro="In this problem we find the odd one out.", steps=["Look at each shape.", "Flat or solid?", "Find the only flat one.", "Circle C."],
        tools=[S3("cube", "cuboid", "square pyramid"), SH("triangle")], point="The triangle is the only 2D shape.", say="“Which one is flat?”",
        student="“C is the odd one out because it is 2D.”", ell="Frame: “___ is the odd one out because ___.”", tier2="Forced choice: “flat or solid?” for each card.",
        watch="Choosing the yellow cube (the only yellow). Response: “Look at flat or solid, not the color.”"),
    _gd(intro="In this problem we check what Esraa says.", steps=["Hold a cube.", "Is it flat or solid? Solid.", "So it is a cube, not a square.", "Circle No."],
        tools=[S3("cube"), SH("square")], point="A cube is a 3D shape; its faces are squares.", say="“Do you agree with Esraa?”", student="“No. It is a cube.”",
        ell="Frame: “It is a ___ because it is ___.”", tier2="Press a cube face onto paper and draw around it: the drawing is a square.",
        watch="Agreeing with Esraa. Response: “The face is a square. The whole shape is a cube.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem we match 2D shapes to their names.", steps=["Name A.", "Find its name card.", "Write the letter in the box.", "Do each shape."],
        tools=[SH("circle", "rectangle", "pentagon", "hexagon")], point="★ Name 2D shapes.", tell="“Count the sides for the pentagon and the hexagon.”",
        ell="Read each name card aloud first.", tier2="Give the 4 real tiles to hold.", watch="Swapping pentagon and hexagon. Response: “Count the sides: 5 or 6?”"),
    _gd(intro="In this problem we find the 3D shape.", steps=["Look at each shape.", "Flat or solid?", "Circle the solid one: B."], tools=[SH("circle", "rectangle"), S3("cylinder")],
        point="★ A cylinder is solid: 3D.", tell="“A 3D shape looks solid. You can hold it.”", ell="Frame: “B is 3D because it is solid.”",
        tier2="Hold a real cylinder and a paper circle.", watch="Circling the circle. Response: “Is it flat? Then it is 2D.”"),
    _gd(intro="In this problem we match 3D shapes to their names.", steps=["Name A.", "Find its name card.", "Write the letter in the box.", "Do each shape."],
        tools=[S3("cube", "square pyramid", "cuboid")], point="★ Name 3D shapes: cube, rectangular prism, pyramid.", tell="“A cube has all square faces. A rectangular prism is longer.”",
        ell="Read each name card aloud first.", tier2="Hold a real cube and rectangular prism side by side.", watch="Swapping cube and rectangular prism. Response: “Are all the faces the same square?”"),
    _gd(intro="In this problem we find the odd one out.", steps=["Look at each shape.", "Flat or solid?", "Find the only solid one.", "Circle C."], tools=[SH("square"), S3("cube")],
        point="★★ All are squares except the cube: it is 3D.", tell="“A turned square is still a square.”", ell="Frame: “___ is the odd one out because ___.”",
        tier2="Turn a square tile onto its corner.", watch="Choosing B (turned) or D (small). Response: “Turned or small, is it still a square?”"),
    _gd(intro="In this problem we sort 6 shapes into 2D and 3D.", steps=["Look at a shape: flat or solid?", "Write its letter in the 2D or 3D column.", "Do each shape.", "Check: 3 and 3."],
        tools=[SH("rectangle", "triangle", "hexagon"), S3("cone", "sphere", "cuboid")], point="★★ Sort by flat or solid.", tell="“Flat goes under 2D. Solid goes under 3D.”",
        ell="Read the headings aloud: “two-D”, “three-D”.", tier2="Sort real shapes into 2 hoops first.", watch="Putting the sphere under 2D (it looks like a circle). Response: “Is it flat or round all over?”"),
    _gd(intro="In this problem we find all the triangles.", steps=["Count the sides of A.", "3 sides: a triangle.", "Count B, C and D.", "Circle A, B and D."],
        tools=[SH({"name": "triangle", "rotate": 180}, {"name": "triangle", "regular": False}, "right triangle")], point="★★ A triangle can be turned or stretched; it has 3 sides.",
        tell="“Count the sides. Do not look only at the shape's turn.”", ell="Frame: “It has 3 sides. It is a triangle.”", tier2="Mark each side with a dot as you count.",
        watch="Circling C because it looks pointed. Response: “Count its sides: 4. Not a triangle.”"),
    _gd(intro="In this problem we find Jaber's shape.", steps=["Cross out the 3D shape.", "Count the sides of the others.", "Find 5 sides.", "Circle C."], tools=[SH("hexagon", "pentagon", "square"), S3("square pyramid")],
        point="★★★ Use 2 clues: 2D, then 5 sides.", tell="“Use one clue at a time.”", ell="Read the 2 clues aloud, one at a time.",
        tier2="Cover the shapes that do not fit each clue.", watch="Choosing the hexagon. Response: “Count again. 5 or 6?”", reveals="Reasons with 2 clues. Skip if overloaded."),
    _gd(intro="In this problem we count each 2D shape.", steps=["Find all the triangles. Check off each one.", "Write how many: 5.", "Do circles, squares, rectangles.", "Check: 14 shapes in all."],
        tools=[{"k": "objects"}, SH("triangle", "circle", "square", "rectangle")], point="★★★ Name and count shapes in a mixed set.", tell="“Check off each shape when you count it.”",
        ell="Name the 4 shapes in the table first.", tier2="Cover the mat and count one shape at a time.",
        watch="Counting squares as rectangles. Response: “Are all 4 sides the same? Then it is a square.”", reveals="Names and counts reliably. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="In this problem we say true or false.", steps=["Look at the cube.", "Flat or solid? Solid.", "Circle True."], tools=[S3("cube")],
        point="A cube is solid: a 3D shape.", reveals="Knows solid means 3D.", ell="Teach true = right, false = wrong.", tier2="Allow a real cube.",
        watch="Choosing False (thinks it is a square). Response tomorrow: “The face is a square. The whole shape is a cube.”"),
    _gd(intro="In this problem we sort 4 shapes.", steps=["Flat or solid for each shape.", "Write the letters under 2D or 3D."], tools=[SH("triangle", "circle"), S3("cylinder", "cube")],
        point="Sort into 2D and 3D.", reveals="Sorts by flat or solid.", ell="Read the headings aloud.", tier2="Allow real shapes.",
        watch="The circle under 3D. Note it; feel a tile and a cylinder tomorrow."),
]): p["guide"] = g


# ---- 27 Nov (content gaps): Visual / concrete support on every problem, warm-up box notes
from defs._gapg1 import S, add_support, warm_guides, W, TF, NL, BUN, PV, HUND, SH2, SH3, OBJ  # noqa: E402


def _sort(two, three, say="“Flat shapes are 2D. Solid shapes are 3D.”"):
    return S(["Put out card shapes and solid shapes.", "Try to pick each one up and hold it like a ball.", "Flat cards: 2D. Solids you can hold: 3D."],
             ["Draw 2 hoops: 2D and 3D.", "Write each letter in its hoop."], say, [SH2(two), SH3(three)])


add_support(L, {
    "prereq": [
        S(["Give card shapes: square, triangle, circle.", "Count the sides of each.", "3 sides: the triangle."], ["Mark each side on the picture.", "Find the shape with 3."], "“A triangle has 3 sides.”",
          [SH2(["square", "triangle", "circle"], show=["sides"])]),
        S(["Hold a cube, a ball and a can.", "Roll each one. The ball rolls every way."], ["Draw a circle and shade it round.", "That is a sphere."], "“A sphere is round like a ball.”",
          [SH3(["cube", "sphere", "cylinder"])]),
        S(["Give a card pentagon and a card hexagon.", "Lay a straw on each side. Count."], ["Mark each side on the picture.", "5 sides: pentagon."], "“5 sides is a pentagon. 6 sides is a hexagon.”",
          [SH2(["pentagon", "hexagon"], show=["sides"])]),
    ],
    "ido": [
        S(["Hold a card square and a cube.", "The card is flat: 2D.", "The cube is solid: 3D. Its faces are squares."], ["Draw a square.", "Draw a cube with depth lines."],
          "“A square is flat: 2D. A cube is solid: 3D.”", [SH2("square"), SH3("cube", show=["faces"])]),
        S(["Give card shapes A to D.", "Lay a straw on each side. Count.", "6 sides: a hexagon, even when it is turned."], ["Mark each side on the pictures.", "Circle the ones with 6."],
          "“Any shape with 6 straight sides is a hexagon.”", [SH2(["hexagon", {"name": "hexagon", "rotate": 30}, {"name": "hexagon", "regular": False}, "pentagon"], show=["sides"])]),
    ],
    "wedo": [
        _sort(["triangle", "circle", "square"], ["square pyramid", "cylinder", "cube"]),
        S(["Hold a cylinder, a sphere and a cone.", "Feel the faces: 2 circles, none, 1 circle and a point."], ["Draw each one.", "Write the name under it."],
          "“Cylinder: 2 circle faces. Sphere: round. Cone: a point.”", [SH3(["sphere", "cone", "cylinder"], show=["faces"])]),
        S(["Put out the 4 shapes (or real ones).", "Try to stand each one up.", "The triangle card is flat: it is the odd one out."], ["Write 2D or 3D under each.", "Circle the one that is different."],
          "“3 are solid. 1 is flat.”", [SH3(["cube", "cuboid", "square pyramid"]), SH2("triangle")]),
        S(["Hold a cube.", "Press one face onto paper and draw around it: a square.", "The cube is solid: not a square."], ["Draw a cube.", "Shade 1 face: that face is a square."],
          "“It is a cube. Its faces are squares.”", [SH3("cube", show=["faces", "faces2d"]), SH2("square")]),
    ],
    "youdo": [
        S(["Give card shapes.", "Count the sides of each: 0, 4, 5, 6."], ["Mark each side on the pictures.", "Match: 0 sides circle, 5 pentagon, 6 hexagon, 4 rectangle."],
          "“Count the sides to name the shape.”", [SH2(["circle", "rectangle", "pentagon", "hexagon"], show=["sides"])]),
        S(["Hold a card circle, a card rectangle and a can.", "The can is solid: 3D."], ["Write 2D or 3D under each.", "Circle the 3D one."], "“Solid shapes are 3D.”",
          [SH2(["circle", "rectangle"]), SH3("cylinder")]),
        S(["Hold a cube, a pyramid and a rectangular prism.", "Feel the faces: all squares, a point, long faces."], ["Draw each one.", "Write the name under it."],
          "“A cube has square faces. A rectangular prism is longer.”", [SH3(["cube", "square pyramid", "cuboid"], show=["faces"])]),
        S(["Put out 3 card squares and a cube.", "Which one can you hold like a box? The cube."], ["Write 2D or 3D under each.", "Circle the one that is different."], "“3 are flat. The cube is solid.”",
          [SH2("square"), SH3("cube")]),
        _sort(["rectangle", "triangle", "hexagon"], ["cone", "sphere", "cuboid"]),
        S(["Give card shapes A to D.", "Lay a straw on each side. Count.", "3 sides: a triangle, even when it is turned or long."], ["Mark each side on the pictures.", "Circle the ones with 3 sides."],
          "“Any shape with 3 straight sides is a triangle.”", [SH2([{"name": "triangle", "rotate": 180}, {"name": "triangle", "regular": False}, "right triangle", "square"], show=["sides"])]),
        S(["Jaber's shape is flat: put away the solid.", "Count the sides of the flat ones.", "5 sides: the pentagon."], ["Write 2D or 3D under each.", "Count the sides of the 2D ones."],
          "“2D and 5 sides: a pentagon.”", [SH2(["hexagon", "pentagon", "square"], show=["sides"]), SH3("square pyramid")]),
        S(["Give card shapes like the picture.", "Sort them into piles: triangles, circles, squares, rectangles.", "Count each pile."], ["Check off each shape as you count it.", "Write the count for each kind."],
          "“Sort first. Then count each pile.”", [SH2(["triangle", "circle", "square", "rectangle"]), {"k": "tally", "cats": ["triangle", "circle", "square", "rectangle"], "counts": [5, 4, 3, 2], "hide": True}]),
    ],
    "exit": [
        S(["Hold a cube.", "It is solid. You can hold it like a box."], ["Draw a cube with depth lines."], "“A cube is a 3D shape. True.”", [SH3("cube")]),
        _sort(["triangle", "circle"], ["cylinder", "cube"]),
    ],
})

warm_guides(L, [
    W("In this box we add 8 and 7.", ["Show 8 on a ten frame.", "Move 2 from the 7 to fill it.", "10 and 5 is 15."], "Make 10 first: 7 is 2 and 5.",
      "Frame: “8 + 7 = ___.”", "Use two ten frames.", "Writing 14 or 16. Response: “Fill the frame. How many are left?”", [TF(8, 7)],
      S(["Put 8 and 7 counters on two ten frames.", "Move 2 to fill the first frame.", "10 and 5 is 15."], ["Draw a number line 0 to 20.", "Jump 2 to 10, then 5 more."],
        "“Make 10. 10 and 5 is 15.”", [TF(8, 7), NL(0, 20, [8, 10, "+2"], [10, 15, "+5"])])),
    W("In this box we count in 10s.", ["Say 40, 50.", "Add 1 ten each time.", "Next is 60."], "Counting in 10s: the tens digit goes up 1.",
      "Frame: “After 50 comes ___.”", "Count rods: 4, 5, 6 tens.", "Writing 51. Response: “10 more, not 1 more.”", [HUND([40, 50, 60]), NL(0, 100, step=10, labels="all", marks=[60])],
      S(["Put out rods one at a time: 40, 50, 60."], ["Draw a number line in 10s.", "Jump 10 from 50: 60."], "“10 more each time.”", [HUND([40, 50, 60])])),
    W("In this box we find 5 tens and 3 ones.", ["5 tens is 50.", "3 ones is 3.", "Write 53."], "Tens digit first, then the ones digit.",
      "Frame: “5 tens and 3 ones is ___.”", "Build it with rods and cubes.", "Writing 35. Response: “Which digit tells the tens?”", [BUN(53), PV(53)],
      S(["Build 5 rods and 3 cubes.", "Count in 10s, then on: 53."], ["Write 5 under T and 3 under O."], "“5 tens and 3 ones is 53.”", [BUN(53), PV(53)])),
    W("In this box we take 2 tens from 46.", ["46 is 4 tens and 6 ones.", "Take 2 tens: 2 tens.", "The ones stay 6: 26."], "Taking tens changes only the tens digit.",
      "Frame: “4 tens take 2 tens is 2 tens.”", "Build 46 and take 2 rods.", "Writing 44 (took 2 ones). Response: “20 is 2 tens.”", [BUN(46), HUND([46, 36, 26])],
      S(["Build 46 with rods and cubes.", "Take away 2 rods. Count: 26."], ["Find 46 on a hundred square.", "Go up 2 rows: 26."], "“Only the tens change.”", [BUN(26), HUND([46, 36, 26])])),
])


# ---- 27 Nov (best tools, G1 wave): every problem's 2-3 best tools, ranked (lesson model first), pre-loaded with its
# values, and each Visual / concrete support card's concrete + visual tool (handoff/team/BESTTOOLS.md). Keep this LAST.
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "tenframe", "count": 8, "frames": 2, "count2": 7}, {"k": "numberline", "from": 0, "to": 20, "jumps": [[8, 10, "+2"], [10, 15, "+5"]]}, {"k": "partwhole", "whole": "?", "parts": [8, 7], "answer": 15}],
        [{"k": "hundred", "shade": [40, 50, 60]}, {"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": "all", "marks": [60]}, {"k": "base10", "a": 40, "op": "show", "cols": ["T", "O"]}],
        [{"k": "bundles", "tens": 5, "ones": 3}, {"k": "pvchart", "digits": 53, "cols": ["T", "O"]}, {"k": "base10", "a": 53, "op": "show", "cols": ["T", "O"]}],
        [{"k": "bundles", "tens": 4, "ones": 6}, {"k": "hundred", "shade": [46, 36, 26]}, {"k": "base10", "a": 46, "b": 20, "op": "-", "cols": ["T", "O"], "answer": 26}],
    ],
    "prereq": [
        [{"k": "shapes2d", "shapes": ["square", "triangle", "circle"]}, {"k": "shapehunt", "mode": "2d", "shapes": ["square", "triangle", "circle"]}, {"k": "geoboard", "size": 5, "shapes": [[[0, 0], [3, 0], [3, 3], [0, 3]], [[0, 4], [4, 4], [2, 0]]], "show": ["sides"]}],
        [{"k": "shapes3d", "shapes": ["cube", "sphere", "cylinder"]}, {"k": "shapehunt", "mode": "3d", "shapes": ["cube", "sphere", "cylinder"], "objects": ["ball", "dice", "tin"]}],
        [{"k": "shapes2d", "shapes": ["pentagon", "hexagon"]}, {"k": "shapehunt", "mode": "2d", "shapes": ["pentagon", "hexagon"]}, {"k": "geoboard", "size": 5, "shapes": [[[2, 0], [4, 1], [3, 4], [1, 4], [0, 1]], [[1, 0], [3, 0], [4, 2], [3, 4], [1, 4], [0, 2]]], "show": ["sides"]}],
    ],
    "ido": [
        [{"k": "shapes3d", "shapes": ["cube"]}, {"k": "shapes2d", "shapes": ["square"]}, {"k": "shapehunt", "mode": "3d", "shapes": ["cube"], "objects": ["dice"]}],
        [{"k": "shapes2d", "shapes": ["hexagon", {"name": "hexagon", "rotate": 30}, {"name": "hexagon", "regular": False}, "pentagon"]}, {"k": "shapehunt", "mode": "2d", "shapes": ["hexagon", "hexagon", "hexagon"]}, {"k": "geoboard", "size": 5, "shapes": [[[1, 0], [3, 0], [4, 2], [3, 4], [1, 4], [0, 2]], [[1, 0], [3, 0], [4, 2], [3, 4], [1, 4], [0, 2]], [[1, 0], [3, 0], [4, 2], [3, 4], [1, 4], [0, 2]]], "show": ["sides"]}],
    ],
    "wedo": [
        [{"k": "shapes3d", "shapes": ["square pyramid", "cylinder", "cube"]}, {"k": "shapes2d", "shapes": ["triangle", "circle", "square"]}, {"k": "shapehunt", "mode": "3d", "shapes": ["square pyramid", "cylinder", "cube"], "objects": ["box", "dice", "tin"]}],
        [{"k": "shapes3d", "shapes": ["sphere", "cone", "cylinder"]}, {"k": "shapes2d", "shapes": ["square", "circle", "triangle"], "show": ["sides"]}, {"k": "shapehunt", "mode": "3d", "shapes": ["sphere", "cone", "cylinder"], "objects": ["ball", "party hat", "tin"]}],
        [{"k": "shapes3d", "shapes": ["cube", "cuboid", "square pyramid"]}, {"k": "shapes2d", "shapes": ["triangle"]}, {"k": "shapehunt", "mode": "3d", "shapes": ["cube", "cuboid", "square pyramid"], "objects": ["box", "dice"]}],
        [{"k": "shapes3d", "shapes": ["cube"]}, {"k": "shapes2d", "shapes": ["square"]}, {"k": "shapehunt", "mode": "3d", "shapes": ["cube"], "objects": ["dice"]}],
    ],
    "youdo": [
        [{"k": "shapes2d", "shapes": ["circle", "rectangle", "pentagon", "hexagon"]}, {"k": "shapehunt", "mode": "2d", "shapes": ["circle", "rectangle", "pentagon"]}, {"k": "geoboard", "size": 5, "shapes": [[[0, 0], [4, 0], [4, 2], [0, 2]], [[2, 0], [4, 1], [3, 4], [1, 4], [0, 1]], [[1, 0], [3, 0], [4, 2], [3, 4], [1, 4], [0, 2]]], "show": ["sides"]}],
        [{"k": "shapes3d", "shapes": ["cylinder"]}, {"k": "shapes2d", "shapes": ["circle", "rectangle"]}, {"k": "shapehunt", "mode": "3d", "shapes": ["cylinder"], "objects": ["tin"]}],
        [{"k": "shapes3d", "shapes": ["cube", "square pyramid", "cuboid"]}, {"k": "shapes2d", "shapes": ["square", "circle", "triangle"], "show": ["sides"]}, {"k": "shapehunt", "mode": "3d", "shapes": ["cube", "square pyramid", "cuboid"], "objects": ["box", "dice"]}],
        [{"k": "shapes3d", "shapes": ["cube"]}, {"k": "shapes2d", "shapes": ["square"]}, {"k": "shapehunt", "mode": "3d", "shapes": ["cube"], "objects": ["dice"]}],
        [{"k": "shapes3d", "shapes": ["cone", "sphere", "cuboid"]}, {"k": "shapes2d", "shapes": ["rectangle", "triangle", "hexagon"]}, {"k": "shapehunt", "mode": "3d", "shapes": ["cone", "sphere", "cuboid"], "objects": ["ball", "box", "party hat"]}],
        [{"k": "shapes2d", "shapes": [{"name": "triangle", "rotate": 180}, {"name": "triangle", "regular": False}, "right triangle"]}, {"k": "shapehunt", "mode": "2d", "shapes": ["triangle", "triangle", "right triangle"]}, {"k": "geoboard", "size": 5, "shapes": [[[0, 4], [4, 4], [2, 0]], [[0, 4], [4, 4], [2, 0]], [[0, 0], [0, 3], [3, 3]]], "show": ["sides"]}],
        [{"k": "shapes3d", "shapes": ["square pyramid"]}, {"k": "shapes2d", "shapes": ["hexagon", "pentagon", "square"]}, {"k": "shapehunt", "mode": "3d", "shapes": ["square pyramid"], "objects": ["box"]}],
        [{"k": "shapes2d", "shapes": ["triangle", "circle", "square", "rectangle"]}, {"k": "shapehunt", "mode": "2d", "shapes": ["triangle", "circle", "square"]}, {"k": "geoboard", "size": 5, "shapes": [[[0, 4], [4, 4], [2, 0]], [[0, 0], [3, 0], [3, 3], [0, 3]], [[0, 0], [4, 0], [4, 2], [0, 2]]], "show": ["sides"]}],
    ],
    "exit": [
        [{"k": "shapes3d", "shapes": ["cube"]}, {"k": "shapehunt", "mode": "3d", "shapes": ["cube"], "objects": ["dice"]}],
        [{"k": "shapes3d", "shapes": ["cylinder", "cube"]}, {"k": "shapes2d", "shapes": ["triangle", "circle"]}, {"k": "shapehunt", "mode": "3d", "shapes": ["cylinder", "cube"], "objects": ["dice", "tin"]}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "tenframe", "count": 8, "frames": 2, "count2": 7}, {"k": "numberline", "from": 0, "to": 20, "jumps": [[8, 10, "+2"], [10, 15, "+5"]]}),
        ({"k": "hundred", "shade": [40, 50, 60]}, {"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": "all", "marks": [60]}),
        ({"k": "base10", "a": 53, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 5, "ones": 3}),
        ({"k": "base10", "a": 46, "b": 20, "op": "-", "cols": ["T", "O"], "answer": 26}, {"k": "hundred", "shade": [46, 36, 26]}),
    ],
    "prereq": [
        ({"k": "shapes2d", "shapes": ["square", "triangle", "circle"], "show": ["sides"]}, {"k": "shapes2d", "shapes": ["square", "triangle", "circle"]}),
        ({"k": "shapes3d", "shapes": ["cube", "sphere", "cylinder"]}, {"k": "shapehunt", "mode": "3d", "shapes": ["cube", "sphere", "cylinder"], "objects": ["ball", "dice", "tin"]}),
        ({"k": "shapes2d", "shapes": ["pentagon", "hexagon"], "show": ["sides"]}, {"k": "shapes2d", "shapes": ["pentagon", "hexagon"]}),
    ],
    "ido": [
        ({"k": "shapes3d", "shapes": ["cube"], "show": ["faces"]}, {"k": "shapes2d", "shapes": ["square"]}),
        ({"k": "shapes2d", "shapes": ["hexagon", {"name": "hexagon", "rotate": 30}, {"name": "hexagon", "regular": False}, "pentagon"], "show": ["sides"]}, {"k": "shapes2d", "shapes": ["hexagon", {"name": "hexagon", "rotate": 30}, {"name": "hexagon", "regular": False}, "pentagon"]}),
    ],
    "wedo": [
        ({"k": "shapes3d", "shapes": ["square pyramid", "cylinder", "cube"]}, {"k": "shapes2d", "shapes": ["triangle", "circle", "square"]}),
        ({"k": "shapes3d", "shapes": ["sphere", "cone", "cylinder"], "show": ["faces"]}, {"k": "shapes3d", "shapes": ["sphere", "cone", "cylinder"]}),
        ({"k": "shapes2d", "shapes": ["triangle"]}, {"k": "shapes3d", "shapes": ["cube", "cuboid", "square pyramid"]}),
        ({"k": "shapes3d", "shapes": ["cube"], "show": ["faces", "faces2d"]}, {"k": "shapes2d", "shapes": ["square"]}),
    ],
    "youdo": [
        ({"k": "shapes2d", "shapes": ["circle", "rectangle", "pentagon", "hexagon"], "show": ["sides"]}, {"k": "shapes2d", "shapes": ["circle", "rectangle", "pentagon", "hexagon"]}),
        ({"k": "shapes3d", "shapes": ["cylinder"]}, {"k": "shapes2d", "shapes": ["circle", "rectangle"]}),
        ({"k": "shapes3d", "shapes": ["cube", "square pyramid", "cuboid"], "show": ["faces"]}, {"k": "shapes3d", "shapes": ["cube", "square pyramid", "cuboid"]}),
        ({"k": "shapes2d", "shapes": ["square"]}, {"k": "shapes3d", "shapes": ["cube"]}),
        ({"k": "shapes3d", "shapes": ["cone", "sphere", "cuboid"]}, {"k": "shapes2d", "shapes": ["rectangle", "triangle", "hexagon"]}),
        ({"k": "shapes2d", "shapes": [{"name": "triangle", "rotate": 180}, {"name": "triangle", "regular": False}, "right triangle", "square"], "show": ["sides"]}, {"k": "shapes2d", "shapes": [{"name": "triangle", "rotate": 180}, {"name": "triangle", "regular": False}, "right triangle"]}),
        ({"k": "shapes3d", "shapes": ["square pyramid"]}, {"k": "shapes2d", "shapes": ["hexagon", "pentagon", "square"], "show": ["sides"]}),
        ({"k": "shapes2d", "shapes": ["triangle", "circle", "square", "rectangle"]}, {"k": "geoboard", "size": 5, "shapes": [[[0, 4], [4, 4], [2, 0]], [[0, 0], [3, 0], [3, 3], [0, 3]], [[0, 0], [4, 0], [4, 2], [0, 2]]], "show": ["sides"]}),
    ],
    "exit": [
        ({"k": "shapes3d", "shapes": ["cube"]}, {"k": "shapehunt", "mode": "3d", "shapes": ["cube"], "objects": ["dice"]}),
        ({"k": "shapes3d", "shapes": ["cylinder", "cube"]}, {"k": "shapes2d", "shapes": ["triangle", "circle"]}),
    ],
})

# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 8 + 7 with your number cards.', choices=[14, 15, 16], answer=15, correct_when='Shows 15 (the number cards): 15', tool={'k': 'tenframe', 'count': 8, 'frames': 2, 'count2': 7}),
        dict(mode='hold_up', card='number', prompt='Show the next number with your number cards.', choices=[50, 60, 70], answer=60, correct_when='Shows 60 (the number cards): 60', tool={'k': 'hundred', 'shade': [40, 50, 60]}),
        dict(mode='hold_up', card='number', prompt='Show how many with your number cards.', choices=[52, 53, 54], answer=53, correct_when='Shows 53 (the number cards): 53', tool={'k': 'bundles', 'tens': 5, 'ones': 3}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 46 − 20 with your number cards.', choices=[25, 26, 27], answer=26, correct_when='Shows 26 (the number cards): 26', tool={'k': 'bundles', 'tens': 4, 'ones': 6}),
    ],
    "prereq": [
        dict(mode='point', prompt='Point to the triangle.', at=2, correct_when='Points to B', tool={'k': 'shapes2d', 'shapes': ['square', 'triangle', 'circle']}),
        dict(mode='point', prompt='Point to the sphere.', at=2, correct_when='Points to B', tool={'k': 'shapes3d', 'shapes': ['cube', 'sphere', 'cylinder']}),
        dict(mode='tap', card='word', prompt='Point to the right one.', choices=['pentagon', 'hexagon'], answer='pentagon', correct_when='Points to or taps pentagon: pentagon', tool={'k': 'shapes2d', 'shapes': ['pentagon', 'hexagon']}),
    ],
    "ido": [
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'square: ___D.', 'choices': [1, 2, 3], 'answer': 2, 'card': 'fingers'}, {'prompt': 'cube: ___D.', 'choices': [2, 3, 4], 'answer': 3, 'card': 'fingers'}], correct_when='Says 2 and 3 (or holds up the cards): square: 2D · cube: 3D', tool={'k': 'shapes3d', 'shapes': ['cube']}),
        dict(mode='tap', card='word', prompt='Point to the hexagons.', choices=['A', 'B', 'C', 'D'], answers=['A', 'B', 'C'], correct_when='Points to A, B and C (6 sides each). D is a pentagon (5 sides).', tool={'k': 'shapes2d', 'shapes': ['hexagon', {'name': 'hexagon', 'rotate': 30}, {'name': 'hexagon', 'regular': False}, 'pentagon']}),
    ],
    "wedo": [
        dict(mode='sort', prompt='Sort the shapes into the groups.', groups={'2D': ['A', 'E', 'F'], '3D': ['B', 'C', 'D']}, correct_when='Sorts: 2D: A, E, F · 3D: B, C, D', tool={'k': 'shapes3d', 'shapes': ['square pyramid', 'cylinder', 'cube']}),
        dict(mode='match', prompt='Match each name to its shape.', pairs=[['cylinder', 'C'], ['sphere', 'A'], ['cone', 'B']], correct_when='Matches: cylinder C · sphere A · cone B', tool={'k': 'shapes3d', 'shapes': ['sphere', 'cone', 'cylinder']}),
        dict(mode='point', prompt='Point to the odd one out.', at=3, correct_when='Points to C, the triangle. It is the only 2D shape.', tool={'k': 'shapes3d', 'shapes': ['cube', 'cuboid', 'square pyramid']}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: do you agree?', choices=['yes', 'no'], answer='no', correct_when='Shows no: No. It is a cube, a 3D shape. Its faces are squares.', tool={'k': 'shapes3d', 'shapes': ['cube']}),
    ],
    "youdo": [
        dict(mode='match', prompt='Match each name to its shape.', pairs=[['hexagon', 'D'], ['circle', 'A'], ['pentagon', 'C'], ['rectangle', 'B']], correct_when='Matches: hexagon D · circle A · pentagon C · rectangle B', tool={'k': 'shapes2d', 'shapes': ['circle', 'rectangle', 'pentagon', 'hexagon']}),
        dict(mode='point', prompt='Point to the 3D shape.', at=2, correct_when='Points to B, the cylinder', tool={'k': 'shapes3d', 'shapes': ['cylinder']}),
        dict(mode='match', prompt='Match each name to its shape.', pairs=[['cuboid', 'C'], ['cube', 'A'], ['pyramid', 'B']], correct_when='Matches: rectangular prism C · cube A · pyramid B', tool={'k': 'shapes3d', 'shapes': ['cube', 'square pyramid', 'cuboid']}),
        dict(mode='point', prompt='Point to the odd one out.', at=3, correct_when='Points to C, the cube. It is the only 3D shape.', tool={'k': 'shapes3d', 'shapes': ['cube']}),
        dict(mode='sort', prompt='Sort the shapes into the groups.', groups={'2D': ['B', 'D', 'F'], '3D': ['A', 'C', 'E']}, correct_when='Sorts: 2D: B, D, F · 3D: A, C, E', tool={'k': 'shapes3d', 'shapes': ['cone', 'sphere', 'cuboid']}),
        dict(mode='tap', card='word', prompt='Point to the triangles.', choices=['A', 'B', 'C', 'D'], answers=['A', 'B', 'D'], correct_when='Points to A, B and D (3 sides each). C has 4 sides.', tool={'k': 'shapes2d', 'shapes': [{'name': 'triangle', 'rotate': 180}, {'name': 'triangle', 'regular': False}, 'right triangle']}),
        dict(mode='point', prompt="Point to Jaber's shape.", at=3, correct_when='Points to C, the pentagon', tool={'k': 'shapes3d', 'shapes': ['square pyramid']}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'triangle ___.', 'choices': [4, 5, 6], 'answer': 5, 'card': 'fingers'}, {'prompt': 'circle ___.', 'choices': [3, 4, 5], 'answer': 4, 'card': 'fingers'}, {'prompt': 'square ___.', 'choices': [2, 3, 4], 'answer': 3, 'card': 'fingers'}, {'prompt': 'rectangle ___.', 'choices': [1, 2, 3], 'answer': 2, 'card': 'fingers'}], correct_when='Says 5, 4, 3 and 2 (or holds up the cards): triangle 5 · circle 4 · square 3 · rectangle 2', tool={'k': 'shapes2d', 'shapes': ['triangle', 'circle', 'square', 'rectangle']}),
    ],
    "exit": [
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='true', correct_when='Shows true: True. A cube is solid.', tool={'k': 'shapes3d', 'shapes': ['cube']}),
        dict(mode='sort', prompt='Sort the shapes into the groups.', groups={'2D': ['A', 'C'], '3D': ['B', 'D']}, correct_when='Sorts: 2D: A, C · 3D: B, D', tool={'k': 'shapes3d', 'shapes': ['cylinder', 'cube']}),
    ],
})
