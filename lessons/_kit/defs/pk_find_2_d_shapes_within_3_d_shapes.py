"""PK4 · Find 2-D shapes within 3-D shapes (Spring Block 6, Step 2).
Sources: WRM Reception Spring Block 6 (Explore 3-D shape) Step 2: the teaching slides (the faces of a cube are squares,
of a cylinder circles, of a rectangular prism rectangles, of a cone a circle; which 3-D shape could have made this footprint: a
square, a circle, could another shape have made it?), the step page (notes and guidance, key questions, sentence stems,
adult-led activities: printing with 3-D shapes and paint, predicting footprints, making 3-D shapes with dough, Changes,
Changes and Naughty Bus) and its Guide D teaching guide. All pictures are redrawn."""
from lessons import _gd
from defs._pk_a import side, stack, frame, caption, container
from defs._pk_b6 import solid3, flat, arrow, row_fit, match_cols, drawbox, domino

V = lambda s: f'<div class="vis">{s}</div>'
F = lambda s: frame(s, pad=10)
PAINT = "#36b3e0"


def face(kind, col, print_, label=None):
    """a solid, an arrow, and the 2-D shape its flat face prints."""
    p = flat(print_, 130, PAINT)
    return side(solid3(kind, 210, col), arrow(90, 44), caption(p, label, fs=28) if label else p, gap=36)


def which(print_, kinds=(("cube", "red"), ("cylinder", "yellow"), ("cone", "blue"), ("cuboid", "orange"))):
    """a footprint in the middle and 4 solids to choose from."""
    return stack(F(flat(print_, 110, PAINT)), row_fit([solid3(k, 120, c) for k, c in kinds], cw=120, ch=120, gap=40), gap=24)


L = dict(
    id="PK_Find_2_D_shapes_within_3_D_shapes", warm_h=30, check_h=46,
    tools=["shapes3d", "shapes2d", "counters"],
    grade="PK4",
    title="Find 2-D shapes within 3-D shapes",
    ican="I can find 2-D shapes on 3-D shapes.",
    ccss="K.G.A.3, K.G.B.4",
    wrm="WRM Reception · Spring Block 6 · Step 2",
    warm_domains=["Capacity", "Number"],
    prereq=[
        dict(q=f'Circle the cube.{V(row_fit([solid3("sphere", 120, "red"), solid3("cube", 120, "yellow")], cw=110, ch=110, gap=60))}', a="the cube (on the right)", slide="Circle the cube."),
        dict(q=f'Circle the square.{V(side(flat("circle", 80, "#f2c418"), flat("triangle", 80, "#f2c418"), flat("square", 80, "#f2c418"), gap=30))}', a="the square (on the right)", slide="Circle the square."),
    ],
    intro=dict(
        vocab=[("face", "a flat part of a 3-D shape"), ("print", "press it in paint to make a mark"), ("2-D shape", "a flat shape")],
        svg=face("cube", "red", "square"),
        rule="A flat face of a 3-D shape is a 2-D shape.",
        stem="This shape has a ___ face.",
    ),
    ido=[
        dict(prompt="Find the 2-D shapes on the cube.", svg=face("cube", "red", "square", "square"),
             a="“The faces on this shape are squares.”",
             notes="Hold a real cube. SAY: 'Rub the flat part. That is a face.' Press a face into paint and print it: 'What shape is it?' (a square) "
                   "Turn it and print another face: a square again. All say: 'This shape has a square face.'"),
        dict(prompt="Find the 2-D shapes on the cylinder.", svg=face("cylinder", "yellow", "circle", "circle"),
             a="“The faces on this shape are circles.”",
             notes="Hold a cylinder. Rub the flat end: 'a face'. Print it: a circle. Rub the side: 'This part is curved. It is not a face.' "
                   "All say: 'This shape has a circle face.'"),
    ],
    wedo=[
        dict(prompt="Find the 2-D shapes on the rectangular prism.", svg=face("cuboid", "orange", "rect", "rectangle"),
             a="“The faces on this shape are rectangles.”",
             notes="A child prints with a rectangular prism (a small box): a rectangle. ASK: 'Is it a square?' (no, it is longer) "
                   "All say: 'This shape has a rectangle face.'"),
        dict(prompt="Find the 2-D shape on the cone.", svg=face("cone", "blue", "circle", "circle"),
             a="“The face on this shape is a circle.”",
             notes="A child rubs the bottom of a cone: 1 flat face. Print it: a circle. ASK: 'Can we print the pointy part?' (no, it is curved) "
                   "All say: 'This shape has a circle face.'"),
        dict(prompt="Find the shape that made this print.", svg=which("square"),
             a="the cube: its faces are squares",
             notes="Show the square footprint. Children look at the 4 shapes. ASK: 'Which shape has a square face?' A child checks by pressing the real cube "
                   "on top of the print. 'It fits: the cube.'"),
        dict(prompt="Find 2 shapes that make this print.", svg=which("circle"),
             a="the cylinder or the cone: both have a circle face",
             notes="Show the circle footprint. A child chooses the cylinder and checks. ASK: 'Could another shape have made it?' (the cone) "
                   "SAY: 'Both have a circle face.' Children predict, then print to check."),
    ],
    youdo=[
        dict(stars=1, prompt="Circle the shape that made this print.", svg=stack(F(flat("circle", 90, PAINT)), row_fit([solid3("cube", 120, "red"), solid3("cylinder", 120, "yellow")], cw=110, ch=110, gap=60), gap=20),
             a="the cylinder"),
        dict(stars=1, prompt="Circle the shape of a cube face.", svg=stack(solid3("cube", 120, "red"), side(flat("circle", 70, PAINT), flat("square", 70, PAINT), flat("triangle", 70, PAINT), gap=26), gap=20),
             a="the square"),
        dict(stars=2, prompt="Match each shape to its print.", svg=match_cols([solid3("cube", 120, "red"), solid3("cylinder", 120, "yellow"), solid3("cuboid", 120, "orange")],
                                                                              [flat("rect", 80, PAINT), flat("square", 80, PAINT), flat("circle", 80, PAINT)], cw=120, ch=96, gap=110),
             a="cube to square, cylinder to circle, rectangular prism to rectangle"),
        dict(stars=3, prompt="Draw the print the cone makes.", svg=stack(solid3("cone", 150, "blue"), drawbox(320, 240), gap=24),
             a="a circle"),
    ],
    exit=[
        dict(wide=True, prompt="1. Show a face of the cube. 2. Circle the shape that made the circle print.", multistep=False,
             svg=stack(F(flat("circle", 90, PAINT)), row_fit([solid3("cube", 120, "red"), solid3("cuboid", 120, "orange"), solid3("cone", 120, "blue")], cw=120, ch=120, gap=60), gap=20), work="",
             a="a square face; the cone (its flat face is a circle)"),
    ],
)
L["warm4"] = [
    dict(q=f'Circle the <b>empty</b> cup.{V(side(container("cup", 0.9, s=110), container("cup", 0.0, s=110), gap=40))}', a="the empty cup",
         slide="Circle the empty cup.", strand="Measures: capacity", when="last term", calc=False),
    dict(q=f'Circle the double.{V(side(domino(4, 4, s=70), domino(4, 3, s=70), gap=30))}', a="4 and 4",
         slide="Circle the double.", strand="Number: doubles", when="last week", calc=False),
]
L["student_intro"] = "In this lesson we will find flat faces on 3-D shapes."
L["sheet_skip"] = ["learn", "ido", "wedo"]

# ---------- Guide D (Reception Spr B6 Step 2), keyed to problem types ----------
L["guide_src"] = "White Rose Teaching Guide (Guide D) · Reception · Spring · Block 6 · Step 2 · Find 2-D shapes within 3-D shapes"
L["guide_url"] = "https://drive.google.com/file/d/1TLHqWEK2tCYfMSBB8gf1HEfH4ISsp1Ls/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>The flat faces of a 3-D shape are 2-D shapes. Children say: “This shape has a ___ face.” “I can see a ___ on the ___.”</p>
<div class="dnm"><b>Do not miss:</b> name the face (square), not the solid (cube).</div>
<h4>Key model</h4><p>Real 3-D solids to hold, and printing a face in paint or pressing it in dough.</p>
<h4>Avoid</h4><p>Teaching from pictures only: hold and print real shapes. Naming edges and vertices.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>2 boxes: box 1 is easier (the empty cup), box 2 is harder (find the double). Read each one aloud; children point first, then circle.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Name a 3-D shape: the cube.</li><li>Name a 2-D shape: the square.</li></ul>
<div class="dnm"><b>Gate:</b> if a child cannot name the cube, go back to holding and naming 3-D shapes first.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>face</b> = a flat part of a 3-D shape (rub it)</li><li><b>print</b> = press it in paint to make a mark</li><li><b>2-D shape</b> = a flat shape</li></ul>
<h4>Teacher words</h4><ul><li>“Rub the flat part. That is a face.”</li><li>“What 2-D shape can you see on this shape?”</li><li>“Which 3-D shape could have made this footprint? How do you know?”</li></ul>
<h4>Resources</h4><p>Real 3-D shapes (cube, rectangular prism, cylinder, cone), trays of paint and paper, dough, a feely bag; books Changes, Changes and Naughty Bus.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Rub a face of a cube; print it: a square.</li><li>Print the end of a cylinder: a circle; the curved side is not a face.</li></ol>
<h4>Watch for</h4><ul><li><b>Says “cube” for the print:</b> “The print is flat. What 2-D shape is it?”</li></ul>""",
    "We Do": """<h4>Whole-class activities</h4><p>Print a rectangular prism (rectangle) and a cone (circle); then which shape made the square footprint, and the circle footprint (2 answers).</p>
<h4>Watch for</h4><ul><li><b>Thinks only one shape makes a circle:</b> “Could another shape have made it? Try the cone.”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Read each prompt aloud and point to the pictures. Real shapes and paint or dough on the tables to check. Check every child's first ★ within 2 minutes.</p>
<h4>Skip if overloaded</h4><p>Protect: cube gives a square, cylinder gives a circle. Leave the matching (★★) and drawing (★★★) until those are secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes, show me or point)</h4><ul><li>“Point to a face on your cube. This shape has a ___ face.” (square)</li><li>“Which 3-D shape made this circle footprint?” (the cone; a cylinder could too)</li></ul>
<h4>Show call</h4><p>Show a rectangle print. “Which shape made this? How do you know?”</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and the check. Page 2: You Do from ★, and the exit ticket with the teacher. Learn, I Do and We Do are on the slides only.</p>
<h4>Sentence stems</h4><p>“This shape is a ___.” “This shape has a ___ face.” “I can see a ___ on the ___.”</p>
<h4>Resources</h4><p>WRM Reception Spring Block 6 Step 2 slides and adult-led ideas (printing with 3-D shapes, predicting footprints, dough shapes), redrawn.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 2 skills from before.", point="Warm-up is review, not new learning: capacity (last term) and doubles (last week).",
                      tier2="Read each box aloud. Let children point before they circle. Help: show a real empty cup; count the dots on each side of the domino.")
for p, g in zip(L["prereq"], [
    _gd(intro="In this problem we find the cube.",
        steps=["Look at the 2 shapes.", "Find the one with flat faces.", "Circle the cube."],
        tools=[{"k": "shapes3d", "shapes": ["sphere", "cube"]}],
        point="A cube has flat square faces, so it does not roll.", say="“What is this shape called? How do you know?”", ell="Frame: “This shape is a cube.”",
        tier2="Hold a real cube and a ball.",
        watch="Circling the sphere. Response: “Does a cube roll? It has flat faces. A sphere rolls.”",
        stuck="Gate: if a child cannot name the cube, hold and name 3-D shapes again first."),
    _gd(intro="In this problem we find the square.",
        steps=["Look at the flat shapes.", "Find 4 sides the same.", "Circle the square."],
        tools=[{"k": "shapes2d", "shapes": ["circle", "triangle", "square"]}],
        point="A square has 4 sides, all the same.", say="“Point to the square. How do you know?”", ell="Trace 4 sides in the air.",
        tier2="Match a square card to the picture.",
        watch="Circling the triangle. Response: “Count the sides: 3 or 4? A square has 4.”"),
]): p["guide"] = g
L["learn_guide"] = _gd(intro="In this part we learn 3 words: face, print, 2-D shape.", point="A flat face of a 3-D shape is a 2-D shape.",
                       ell="Pre-teach 3 words: face (rub the flat part), print (press it in paint), 2-D shape (a flat shape on paper).",
                       student="“This shape has a ___ face.” Rehearse: choral, partner, on your own, holding the shape.",
                       tier2="Every child holds a real shape and prints it.")
for p, g in zip(L["ido"], [
    _gd(intro="In this problem we find the faces of a cube.",
        steps=["Rub a flat part: a face.", "Print it in paint.", "Look at the print: a square.", "Say: “This shape has a square face.”"],
        tools=[{"k": "shapes3d", "shape": "cube", "show": ["faces"]}, {"k": "shapes2d", "shapes": ["square"]}],
        point="A face is a flat side of a 3-D shape. A cube's faces print squares.", say="“What 2-D shape can you see? How do you know?”", student="“This shape has a square face.”",
        ell="Frame: “The faces are ___.”", tier2="Print with a real cube.",
        watch="Saying “cube” for the print. Response: “The cube is solid. The print is flat. What 2-D shape is it?”"),
    _gd(intro="In this problem we find the faces of a cylinder.",
        steps=["Rub the flat end: a face.", "Print it: a circle.", "Rub the side: curved, not a face.", "Say: “This shape has a circle face.”"],
        tools=[{"k": "shapes3d", "shape": "cylinder", "show": ["faces"]}, {"k": "shapes2d", "shapes": ["circle"]}],
        point="The flat faces of a cylinder are circles. The curved side is not a face, so it cannot print a flat shape.", say="“Is this part flat or curved? Can it print a shape?”", student="“This shape has a circle face.”",
        ell="Forced choice: “Flat or curved?”", tier2="Print the end of a real tube.",
        watch="Calling the curved side a face. Response: “Can you print it flat? It is curved, so it rolls.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="In this problem we find the faces of a rectangular prism.",
        steps=["Rub a face of the rectangular prism.", "Print it: a rectangle.", "Is it a square? No, it is longer.", "Say: “This shape has a rectangle face.”"],
        tools=[{"k": "shapes3d", "shape": "cuboid", "show": ["faces"]}, {"k": "shapes2d", "shapes": ["rectangle", "square"]}],
        point="The faces of a rectangular prism are rectangles: long and short sides.", say="“Is it a square? How do you know?”", student="“This shape has a rectangle face.”",
        ell="Frame: “I can see a ___ on the rectangular prism.”", tier2="Print with a small box.",
        watch="Calling it a square. Response: “Are the sides the same? It is longer: a rectangle.”"),
    _gd(intro="In this problem we find the face of a cone.",
        steps=["Rub the bottom: 1 flat face.", "Print it: a circle.", "The point is curved.", "Say: “This shape has a circle face.”"],
        tools=[{"k": "shapes3d", "shape": "cone"}, {"k": "shapes2d", "shapes": ["circle"]}],
        point="A cone has 1 flat face: a circle. The pointy part is curved, so it does not print.", say="“Can we print the pointy part? Why not?”", student="“This shape has a circle face.”",
        ell="Point and say: “face” (bottom), “curved” (side).", tier2="Press a real cone into dough.",
        watch="Saying a triangle. Response: “Print the flat part. What shape is it? A circle.”"),
    _gd(intro="In this problem we find the shape that made a square print.",
        steps=["Look at the print: a square.", "Which shape has a square face?", "Check: press the cube on the print.", "Say: “The cube made it.”"],
        tools=[{"k": "shapes3d", "shapes": ["cube", "cylinder", "cone", "cuboid"]}, {"k": "shapes2d", "shapes": ["square"]}],
        point="A print shows the face that touched it: a square print comes from a cube.", say="“Which 3-D shape could have made this footprint? How do you know?”",
        student="“The cube. It has a square face.”",
        ell="Frame: “The ___ made it. It has a ___ face.”", tier2="Hold each real shape over the print.",
        watch="Choosing the rectangular prism. Response: “Is its face a square or a rectangle? Check the sides.”"),
    _gd(intro="In this problem we find the shapes that made a circle print.",
        steps=["Look at the print: a circle.", "Find a circle face: the cylinder.", "Could another shape? The cone.", "Say: “The cylinder or the cone.”"],
        tools=[{"k": "shapes3d", "shapes": ["cylinder", "cone"]}, {"k": "shapes2d", "shapes": ["circle"]}],
        point="More than one solid can make the same print, because both have a circle face.", say="“Could another shape have made it? Why?”",
        student="“The cylinder or the cone. Both have a circle face.”",
        ell="Forced choice: “Cylinder or cube?”", tier2="Print with both and compare.",
        watch="Stopping at one answer. Response: “Does the cone have a circle face too? Try it.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem we find the shape that made a circle print.",
        steps=["Look at the print: a circle.", "Which shape has a circle face?", "Circle the cylinder."],
        tools=[{"k": "shapes3d", "shapes": ["cube", "cylinder"]}, {"k": "shapes2d", "shapes": ["circle"]}],
        point="The print is a circle, so it came from a shape with a circle face: the cylinder.", ell="Frame: “The cylinder made it.”", tier2="Hold a real cylinder over the print.",
        tell="“Look for a circle face.”",
        watch="Circling the cube. Response: “Is a cube's face a circle? It is a square.”"),
    _gd(intro="In this problem we name the face of a cube.",
        steps=["Look at the cube.", "Find a flat face.", "It is a square.", "Circle the square."],
        tools=[{"k": "shapes3d", "shape": "cube", "show": ["faces"]}, {"k": "shapes2d", "shapes": ["circle", "square", "triangle"]}],
        point="A cube's face is a square: 4 sides, all the same.", ell="Frame: “This shape has a square face.”", tier2="Print a real cube first.",
        tell="“Name the flat face, not the shape.”",
        watch="Circling the triangle. Response: “Count the sides of the face: 4.”"),
    _gd(intro="In this problem we match shapes to prints.",
        steps=["Cube: square face. Join them.", "Cylinder: circle face. Join them.", "Rectangular prism: rectangle face. Join them."],
        tools=[{"k": "shapes3d", "shapes": ["cube", "cylinder", "cuboid"]}, {"k": "shapes2d", "shapes": ["rectangle", "square", "circle"]}],
        point="★★ Each solid's flat face prints a 2-D shape: cube a square, cylinder a circle, rectangular prism a rectangle.", ell="Frame: “The ___ makes a ___.”", tier2="Print each real shape first.",
        tell="“Join each shape to the print it makes.”",
        watch="Joining the rectangular prism to the square. Response: “Is its face longer? Rectangle.”"),
    _gd(intro="In this problem we draw the print of a cone.",
        steps=["Look at the cone.", "Find the flat face: the bottom.", "It is a circle.", "Draw a circle."],
        tools=[{"k": "shapes3d", "shape": "cone"}, {"k": "shapes2d", "shapes": ["circle"]}],
        point="★★★ Only the flat face prints. The cone's flat face is a circle.", ell="Frame: “The cone makes a circle.”", tier2="Press a real cone in dough first.",
        tell="“Think: which part is flat?”",
        watch="Drawing a triangle. Response: “Can the pointy side print? Only the flat face.”", reveals="Predicts the 2-D face of a solid. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="In this problem we name a face. We find a circle print.",
        steps=["Point to a face on the cube.", "Say: “This shape has a square face.”", "Look at the circle print.", "Circle the cone: its face is a circle."],
        tools=[{"k": "shapes3d", "shapes": ["cube", "cuboid", "cone"]}, {"k": "shapes2d", "shapes": ["square", "circle"]}],
        point="Name the 2-D face of a solid; match a print to a solid and say why.",
        reveals="Says “square” (not “cube”) and circles the cone. Note who names the solid for the face.",
        ell="Frame: “This shape has a ___ face.”", tier2="Allow real shapes and a print to check.",
        watch="Saying “cube” for the face. Note it; do not correct during the exit ticket."),
]): p["guide"] = g

# ---------- 4-box warm-up, 2x2, easy to hard (Tim, 24 Nov: PK uses 4 boxes like other grades) ----------
from defs import _pk_w4 as w
_E = L["warm4"]
w.w4(L, [w.dots(5), _E[0], w.count("apple", 10, [8, 9, 10], when="last month"), _E[1]])


# ---- qw7 (26 Nov additions): Visual / concrete support card on every problem; warm4_guides
def _S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _add26(L, cards):
    for sec, lst in cards.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, sup in zip(L[sec], lst):
            p["guide"] = str(p.get("guide", "")) + _gd(support=sup)


_3 = lambda *k: {"k": "shapes3d", "shapes": list(k), "show": ["faces2d"]}
_2 = lambda *k: {"k": "shapes2d", "shapes": list(k), "show": ["sides"]}
_add26(L, {
    "prereq": [
        _S(["Give a real ball and a real cube.", "Try to roll each one.", "The cube has flat faces: it does not roll."], ["Point to each shape.", "Find the flat faces. Circle the cube."],
           "“A cube has flat faces, so it stays still.”", [{"k": "shapes3d", "shapes": ["sphere", "cube"]}]),
        _S(["Give a circle, a triangle and a square card.", "Run a finger along each side and count.", "The square has 4 sides, all the same."], ["Point to each shape.", "Count the sides. Circle the one with 4."],
           "“4 sides, all the same: a square.”", [_2("circle", "triangle", "square")]),
    ],
    "ido": [
        _S(["Hold a real cube. Rub a flat face.", "Press it in paint or dough.", "Look at the mark: a square."], ["Draw around a face of the cube on paper.", "Look: a square."],
           "“The face is flat. It makes a square.”", [_3("cube"), _2("square")]),
        _S(["Hold a tube or a can. Rub the flat end.", "Press it in dough: a circle.", "Roll the curved side: no flat mark."], ["Draw around the end of the can.", "Look: a circle."],
           "“The flat end makes a circle. The curved side rolls.”", [_3("cylinder"), _2("circle")]),
    ],
    "wedo": [
        _S(["Hold a small box. Press a face in dough.", "Look at the mark: long sides and short sides.", "It is a rectangle."], ["Draw around a face of the box.", "Trace the long sides, then the short sides."],
           "“Long and short sides: a rectangle face.”", [_3("cuboid"), _2("rectangle", "square")]),
        _S(["Hold a real cone. Rub the bottom: flat.", "Press it in dough: a circle.", "Try the point: no flat mark."], ["Draw around the bottom of the cone.", "Look: a circle."],
           "“The cone has 1 flat face. It makes a circle.”", [_3("cone"), _2("circle")]),
        _S(["Put a square print on the table.", "Hold each real shape over it.", "The cube fits: its face is a square."], ["Point to the print: a square.", "Point to the shape with a square face."],
           "“The print shows the face that touched it: a square, so the cube.”", [_3("cube", "cylinder", "cone", "cuboid"), _2("square")]),
        _S(["Press a cylinder in dough, then a cone.", "Both make a circle.", "Put both by the circle print."], ["Point to the circle print.", "Point to each shape with a circle face."],
           "“Both have a circle face, so both could make it.”", [_3("cylinder", "cone"), _2("circle")]),
    ],
    "youdo": [
        _S(["Hold a real cube and a can over the circle print.", "Which one fits?"], ["Point to the print: a circle.", "Circle the shape with a circle face."],
           "“A circle print comes from a circle face.”", [_3("cube", "cylinder"), _2("circle")]),
        _S(["Press a real cube in dough.", "Lay the circle, square and triangle cards by the mark.", "Which card is the same?"], ["Count the sides of a cube face: 4.", "Circle the square."],
           "“Name the flat face, not the shape: a square.”", [_3("cube"), _2("circle", "square", "triangle")]),
        _S(["Press a cube, a can and a box in dough.", "Put each shape by its mark."], ["Point to a shape, then its print.", "Join them with a finger, then a line."],
           "“Cube: square. Cylinder: circle. Rectangular prism: rectangle.”", [_3("cube", "cylinder", "cuboid"), _2("rectangle", "square", "circle")]),
        _S(["Press a real cone in dough.", "Look at the mark it makes."], ["Draw around the bottom of a real cone.", "Then draw a circle in the box."],
           "“Only the flat face prints. It is a circle.”", [_3("cone"), _2("circle")]),
    ],
    "exit": [
        _S(["Hold a real cube. Rub a face.", "Hold a box and a cone over the circle print."], ["Point to a face: a square.", "Circle the shape with a circle face: the cone."],
           "“The cube has a square face. The cone has a circle face.”", [_3("cube", "cuboid", "cone"), _2("square", "circle")]),
    ],
})

L["warm4_guides"] = [
    _gd(intro="In this box we count the dots.", steps=["Touch each dot.", "Say one number for each dot.", "The last number is how many: 5."],
        point="The last number we say tells how many: 5.", ell="Frame: “There are 5 dots.”", tier2="Put a counter on each dot.",
        watch="Counting a dot twice. Response: “One touch, one number.”", tools=[{"k": "dice", "n": 1, "value": 5}],
        support=_S(["Put a counter on each dot.", "Count: 1, 2, 3, 4, 5."], ["Draw 5 dots like the dice.", "Check off each dot as you count."], "“The last number tells how many: 5.”",
                   [{"k": "dotcards", "n": 5}, {"k": "fingers", "n": 5}])),
    _gd(intro="In this box we find the empty cup.", steps=["Look at the 2 cups.", "Which has no water?", "Circle the empty cup."],
        point="Empty means nothing is inside.", ell="Frame: “This cup is empty.” Turn a real cup upside down: nothing comes out.", tier2="Hold a real full cup and an empty cup.",
        watch="Circling the full cup. Response: “Is there water inside? Empty has none.”", tools=[{"k": "jug", "scale": False, "jugs": [0.9, 0]}],
        support=_S(["Fill one cup with water. Leave one cup empty.", "Look inside each cup.", "Point to the one with nothing in it."], ["Point to the water in the cups.", "Circle the cup with no water."],
                   "“Empty: nothing inside.”", [{"k": "jug", "scale": False, "jugs": [0.9, 0]}])),
    _gd(intro="In this box we count the apples.", steps=["Touch each apple.", "Count to the last one: 10.", "Circle 10."],
        point="The last number we say tells how many: 10.", ell="Frame: “There are 10 apples.”", tier2="Put each apple's counter in a ten frame.",
        watch="Stopping at 8 or 9. Response: “Touch each one. Did you touch them all?”", tools=[{"k": "objects", "items": [{"kind": "apple", "n": 10}]}, {"k": "tenframe", "count": 10}],
        support=_S(["Put a counter on each apple.", "Move the counters into a ten frame.", "It is full: 10."], ["Cross off each apple as you count.", "Circle the last number you say."],
                   "“A full ten frame is 10.”", [{"k": "tenframe", "count": 10}, {"k": "numcards", "from": 8, "to": 10}])),
    _gd(intro="In this box we find the double.", steps=["Count the dots on each side.", "Are both sides the same?", "Circle 4 and 4."],
        point="A double has the same number on both sides.", ell="Frame: “4 and 4 is a double.”", tier2="Put counters on each side and match them.",
        watch="Circling 4 and 3. Response: “Count each side. Are they the same?”", tools=[{"k": "dotcards", "n": 8, "layout": "domino", "parts": [4, 4]}],
        support=_S(["Make 2 towers: 4 cubes and 4 cubes.", "Stand them side by side: the same.", "Make 4 and 3: not the same."], ["Draw a line from each dot on one side to a dot on the other.", "None left over: a double."],
                   "“Same on both sides: a double.”", [{"k": "dotcards", "n": 8, "layout": "domino", "parts": [4, 4]}, {"k": "dice", "n": 2, "values": [4, 4], "doubles": True}])),
]


# ---- best tools (Tim, 27 Nov; handoff/team/BESTTOOLS.md): 2-3 ranked tools per problem, then the support card's
# concrete and visual tools. 2-D in 3-D: shapes3d with its flat faces drawn beside it (the print a face makes), the 2-D
# shape to name, and nets (planned: unfold the box, every face laid flat).
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
import defs._bestpkb as bt  # noqa: E402
o = lambda s, i, j=0, **k: bt.own(L, s, i, j, **k)
F = lambda *s: bt.S3(*s, show=["faces2d"])
S = lambda *s: bt.S2(*s, show=["sides"])
_sb(L, {
    "warm": [[o("warm", 0), bt.DC(5), bt.CM(5, "counter", "line")], [o("warm", 1), bt.JG(1, 0)],
             [bt.CM(10, "apple", "scatter"), o("warm", 2), bt.TF(10)], [o("warm", 3), bt.CU(4, 4), bt.DI(4, 4)]],
    "prereq": [[o("prereq", 0), S("square"), bt.NETS("cube")], [S("circle", "triangle", "square"), bt.PB(["triangle", "square"])]],
    "ido": [[F("cube"), S("square"), bt.NETS("cube")], [F("cylinder"), S("circle"), o("ido", 1)]],
    "wedo": [[F("cuboid"), S("rectangle", "square"), bt.NETS("cuboid")], [F("cone"), S("circle")],
             [F("cube", "cylinder", "cone", "cuboid"), S("square")], [F("cylinder", "cone"), S("circle")]],
    "youdo": [[F("cube", "cylinder"), S("circle")], [F("cube"), S("circle", "square", "triangle"), bt.NETS("cube")],
              [F("cube", "cylinder", "cuboid"), S("rectangle", "square", "circle")], [F("cone"), S("circle")]],
    "exit": [[F("cube", "cuboid", "cone"), S("square", "circle")]],
})
_sst(L, {
    "warm": [(bt.CT(5), bt.DC(5)), (o("warm", 1), o("warm", 1)), (bt.TF(10), bt.NC(8, 10)), (bt.CU(4, 4), bt.ML(4, 4, "dot"))],
    "prereq": [(o("prereq", 0), F("sphere", "cube")), (bt.PB(["triangle", "square"]), S("circle", "triangle", "square"))],
    "ido": [(F("cube"), S("square")), (F("cylinder"), S("circle"))],
    "wedo": [(F("cuboid"), S("rectangle")), (F("cone"), S("circle")), (F("cube", "cylinder", "cone", "cuboid"), S("square")), (F("cylinder", "cone"), S("circle"))],
    "youdo": [(F("cube", "cylinder"), S("circle")), (F("cube"), S("circle", "square", "triangle")), (F("cube", "cylinder", "cuboid"), S("rectangle", "square", "circle")), (F("cone"), S("circle"))],
    "exit": [(F("cube", "cuboid", "cone"), S("square", "circle"))],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
from defs._pk_a import np_pic  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show how many dots on your fingers.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'dice', 'n': 1, 'value': 5}),
        dict(mode='point', prompt='Point to the empty cup.', correct_when='Points to the empty cup', tool={'k': 'jug', 'scale': False, 'jugs': [0.9, 0]}),
        dict(mode='tap', card='number', prompt='Point to the number that shows how many apples.', choices=[9, 10, 11], answer=10, correct_when='Points to or taps 10: 10', tool={'k': 'countmat', 'n': 10, 'kind': 'apple', 'layout': 'scatter'}),
        dict(mode='point', prompt='Point to the double.', correct_when='Points to 4 and 4', tool={'k': 'dotcards', 'n': 8, 'layout': 'domino', 'parts': [4, 4]}),
    ],
    "prereq": [
        dict(mode='point', prompt='Point to the cube.', choices=['left', 'right'], answer='right', at='right', correct_when='Points to the cube (on the right)', tool={'k': 'shapes3d', 'shapes': ['sphere', 'cube']}),
        dict(mode='point', prompt='Point to the square.', choices=['left', 'right'], answer='right', at='right', correct_when='Points to the square (on the right)', tool={'k': 'shapes2d', 'shapes': ['circle', 'triangle', 'square'], 'show': ['sides']}),
    ],
    "ido": [
        dict(mode='say', prompt='Find the 2-D shapes on the cube.', frame='The faces on this shape are ___.', correct_when='Points to it and says it (or points while the adult says it): “The faces on this shape are squares.”', tool={'k': 'shapes3d', 'shapes': ['cube'], 'show': ['faces2d']}),
        dict(mode='say', prompt='Find the 2-D shapes on the cylinder.', frame='The faces on this shape are ___.', correct_when='Points to it and says it (or points while the adult says it): “The faces on this shape are circles.”', tool={'k': 'shapes3d', 'shapes': ['cylinder'], 'show': ['faces2d']}),
    ],
    "wedo": [
        dict(mode='say', prompt='Find the 2-D shapes on the rectangular prism.', frame='The faces on this shape are ___.', correct_when='Points to it and says it (or points while the adult says it): “The faces on this shape are rectangles.”', tool={'k': 'shapes3d', 'shapes': ['cuboid'], 'show': ['faces2d']}),
        dict(mode='say', prompt='Find the 2-D shape on the cone.', frame='The face on this shape is a ___.', correct_when='Points to it and says it (or points while the adult says it): “The face on this shape is a circle.”', tool={'k': 'shapes3d', 'shapes': ['cone'], 'show': ['faces2d']}),
        dict(mode='point', prompt='Point to the shape that made this print.', correct_when='Points to the cube: its faces are squares', tool={'k': 'shapes3d', 'shapes': ['cube', 'cylinder', 'cone', 'cuboid'], 'show': ['faces2d']}),
        dict(mode='point', prompt='Point to 2 shapes that make this print.', correct_when='Points to the cylinder or the cone: both have a circle face', tool={'k': 'shapes3d', 'shapes': ['cylinder', 'cone'], 'show': ['faces2d']}),
    ],
    "youdo": [
        dict(mode='point', prompt='Point to the shape that made this print.', correct_when='Points to the cylinder', tool={'k': 'shapes3d', 'shapes': ['cube', 'cylinder'], 'show': ['faces2d']}),
        dict(mode='point', prompt='Point to the shape of a cube face.', correct_when='Points to the square', tool={'k': 'shapes3d', 'shapes': ['cube'], 'show': ['faces2d']}),
        dict(mode='match', prompt='Move each one to its match.', pairs=[['cube', 'square'], ['cylinder', 'circle'], ['rectangular prism', 'rectangle']], pics={'cube': np_pic(solid3('cube', 120, 'red')), 'cylinder': np_pic(solid3('cylinder', 120, 'yellow')), 'rectangular prism': np_pic(solid3('cuboid', 120, 'orange'))}, correct_when='Moves or points each one to its match: cube to square; cylinder to circle; rectangular prism to rectangle', tool={'k': 'shapes3d', 'shapes': ['cube', 'cylinder', 'cuboid'], 'show': ['faces2d']}),
        dict(mode='build', prompt='Use solid shapes to show the print the cone makes.', correct_when='Builds it: a circle', tool={'k': 'shapes3d', 'shapes': ['cone'], 'show': ['faces2d']}),
    ],
    "exit": [
        dict(mode='point', prompt='Point to the shape that made the circle print.', correct_when='Points to a square face; the cone (its flat face is a circle)', tool={'k': 'shapes3d', 'shapes': ['cube', 'cuboid', 'cone'], 'show': ['faces2d']}),
    ],
})
