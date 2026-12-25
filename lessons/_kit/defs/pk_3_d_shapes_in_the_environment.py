"""PK4 · 3-D shapes in the environment (Spring Block 6, Step 4).
Sources: WRM Reception Spring Block 6 (Explore 3-D shape) Step 4: the teaching slides (a cylinder: curved surface and
circle faces, the same as a can; a cube: flat faces, all squares, the same as a box; go on a shape hunt for cylinders
and cubes), the step page (notes and guidance, key questions, sentence stems, adult-led activities: a classroom shape
hunt, photos of real scenes, 'almost' shapes such as a castle tower, Shapes, Shapes, Shapes) and its Guide D teaching
guide. All pictures are redrawn."""
from lessons import _gd
from defs._pk_a import side, stack, frame, caption
from defs._pk_b6 import solid3, obj, row_fit, match_cols, drawbox, shelf, castle, ramp, ribbons

V = lambda s: f'<div class="vis">{s}</div>'
F = lambda s: frame(s, pad=10)


def same(o, kind, col, label):
    """an everyday object beside the solid it is shaped like."""
    return side(caption(o, label, fs=28), caption(solid3(kind, 190, col), kind, fs=28), gap=80)


SHELF = shelf([[obj("can"), obj("ball"), obj("box"), obj("hat")], [obj("drum"), obj("orange"), obj("brick"), obj("icecream")]])

L = dict(
    id="PK_3_D_shapes_in_the_environment", warm_h=30, check_h=46,
    tools=["shapes3d", "shapes2d", "counters"],
    grade="PK4",
    title="3-D shapes in the environment",
    ican="I can find 3-D shapes around me.",
    ccss="K.G.A.1",
    wrm="WRM Reception · Spring Block 6 · Step 4",
    warm_domains=["Length", "Shape"],
    prereq=[
        dict(q=f'Circle the cylinder.{V(row_fit([solid3("cone", 150, "green"), solid3("cylinder", 150, "purple")], cw=110, ch=150, gap=50))}', a="the cylinder (on the right)", slide="Circle the cylinder."),
        dict(q=f'Circle the shape with square faces.{V(row_fit([solid3("sphere", 120, "red"), solid3("cube", 120, "yellow")], cw=110, ch=110, gap=60))}', a="the cube (on the right)", slide="Circle the shape with square faces."),
    ],
    intro=dict(
        vocab=[("the same", "alike"), ("almost", "nearly, but not quite"), ("object", "a thing we can hold")],
        svg=side(obj("can", 150), solid3("cylinder", 150, "purple"), gap=50),
        rule="Things around us are 3-D shapes.",
        stem="I can see a ___. I know it is a ___ because it has ___.",
    ),
    ido=[
        dict(prompt="Find the shape. Explain what is the same.", svg=same(obj("can", 220), "cylinder", "purple", "tin"),
             a="“This can is a cylinder. It has a curved surface and circle faces.”",
             notes="Hold a real can beside a cylinder. Rub the side of each: 'curved surface'. Touch the ends: 'circle faces'. "
                   "SAY: 'These shapes are the same because they both have a curved surface and 2 circle faces. The can is a cylinder.'"),
        dict(prompt="Find the shape. Explain what is the same.", svg=same(obj("gift", 200), "cube", "yellow", "box"),
             a="“This box is a cube. It has flat faces. The faces are all squares.”",
             notes="Hold a cube-shaped box beside a cube. Touch each face: 'flat, square'. "
                   "SAY: 'This box is a cube because all its faces are squares.' Compare with a cereal box: 'Is it a cube? No, its faces are rectangles: a rectangular prism.'"),
    ],
    wedo=[
        dict(prompt="Find a cylinder. Find a sphere.", svg=SHELF,
             a="cylinders: the can and the drum; spheres: the ball and the orange",
             notes="Children take turns to point to a shape on the shelf and name it: 'I can see a cylinder: the drum.' "
                   "Then go on a shape hunt round the classroom for cylinders and cubes, holding a real solid to compare."),
        dict(prompt="The ball is a sphere. Explain how you know.", svg=same(obj("ball", 200), "sphere", "red", "ball"),
             a="The ball is a sphere. “I know it is a sphere because it is round all over: a curved surface.”",
             notes="Pass around a ball and a sphere. ASK: 'What is the same?' (round all over, it rolls) "
                   "All say: 'I know it is a sphere because it has a curved surface.'"),
        dict(prompt="The party hat is a cone. Explain how you know.", svg=same(obj("hat", 200), "cone", "green", "party hat"),
             a="The party hat is a cone. “It is a cone because it has a point, a curved surface and a circle face.”",
             notes="Show a party hat beside a cone. Children point to the tip, the curved side and the round bottom. "
                   "ASK: 'Is the ice cream a cone too?' (the bottom part is, the scoop on top is a sphere)"),
        dict(prompt="Find the cylinder in the castle.", svg=side(castle(260), caption(solid3("cylinder", 190, "purple"), "cylinder", fs=28), gap=80),
             a="The tall round part of the tower. The bumps on top are not part of the cylinder.",
             notes="ASK: 'Where is the cylinder? What is the same? What is different?' Point to the curved surface (same) and the bumps on top (different). "
                   "SAY: 'The tall round part is a cylinder. The bumps on top are not part of it. The whole tower is almost a cylinder.' Children find other 'almost' shapes in the room."),
    ],
    youdo=[
        dict(stars=1, prompt="Circle the things that are spheres.", svg=stack(row_fit([obj("ball"), obj("box")], cw=110, ch=110, gap=50), row_fit([obj("orange"), obj("can")], cw=110, ch=110, gap=50), gap=24),
             a="the ball and the orange"),
        dict(stars=1, prompt="Circle the cylinder.", svg=row_fit([obj("hat"), obj("drum"), obj("gift")], cw=110, ch=110, gap=36),
             a="the drum"),
        dict(stars=2, prompt="Match each thing to its shape.", svg=match_cols([obj("drum"), obj("hat"), obj("orange")],
                                                                              [solid3("cone", 120, "blue"), solid3("sphere", 120, "blue"), solid3("cylinder", 120, "blue")]),
             a="drum to cylinder, party hat to cone, orange to sphere"),
        dict(stars=3, prompt="Draw something in our classroom that is a rectangular prism.", svg=stack(solid3("cuboid", 120, "blue"), drawbox(380, 300), gap=20),
             a="any rectangular prism object, for example a book, a box or a brick"),
    ],
    exit=[
        # picture fixes (4 Dec): one cylinder only (the can), beside a sphere and a cone; "find a cube in our room" is said, not printed
        dict(wide=True, prompt="Circle the cylinder.",
             svg=row_fit([obj("ball"), obj("can"), obj("hat")], cw=150, ch=150, gap=70), work="",
             a="The can: a curved surface and circle faces. (Then, said: a cube in the room, such as a die or a cube-shaped box.)"),
    ],
)
L["warm4"] = [
    dict(q=f'Circle the <b>shorter</b> ribbon.{V(ribbons([7, 4], unit=40))}', a="the blue one",
         slide="Circle the shorter ribbon.", strand="Measures: length", when="last month", calc=False),
    dict(q=f'Circle the shape that rolls.{V(row_fit([solid3("cube", 110, "yellow"), solid3("sphere", 110, "red")], cw=100, ch=100, gap=60))}', a="the sphere",
         slide="Circle the shape that rolls.", strand="Shape: 3-D", when="last week", calc=False),
]
L["student_intro"] = "In this lesson we will find 3-D shapes around us."
L["sheet_skip"] = ["learn", "ido", "wedo"]

# ---------- Guide D (Reception Spr B6 Step 4), keyed to problem types ----------
L["guide_src"] = "White Rose Teaching Guide (Guide D) · Reception · Spring · Block 6 · Step 4 · 3-D shapes in the environment"
L["guide_url"] = "https://drive.google.com/file/d/1kW5zNm8fPF7B-T7ykIEpxZ8Otf-rLa9-/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>Everyday objects are 3-D shapes. Children name them by their faces: “I can see a ___. I know it is a ___ because it has ___.”</p>
<div class="dnm"><b>Do not miss:</b> hold the real object beside the solid: “the same because ___”.</div>
<h4>Key model</h4><p>A real object beside the matching solid: a can and a cylinder, a box and a cube.</p>
<h4>Avoid</h4><p>Counting faces, edges or vertices. Insisting every object is a perfect shape: some are “almost” shapes.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>2 boxes: box 1 is easier (the shorter ribbon), box 2 is harder (the shape that rolls). Read each one aloud; children point first, then circle.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Name a 3-D shape: the cylinder.</li><li>Find square faces: the cube.</li></ul>
<div class="dnm"><b>Gate:</b> if a child cannot name the cylinder and cube, pass the real solids round and name them together first.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>the same</b> = alike</li><li><b>almost</b> = nearly, but not quite</li><li><b>object</b> = a thing we can hold</li></ul>
<h4>Teacher words</h4><ul><li>“What shapes can you see? How do you know?”</li><li>“What is the same / different about your shapes?”</li><li>“Where can you see shapes within shapes?”</li></ul>
<h4>Resources</h4><p>Real 3-D solids, everyday objects (a can, a cube-shaped box, a cereal box, a ball, an orange, a party hat, a drum), photos of the school and the street, the book Shapes, Shapes, Shapes.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>A can beside a cylinder: the same because ___.</li><li>A box beside a cube: square faces; a cereal box is a rectangular prism.</li></ol>
<h4>Watch for</h4><ul><li><b>Names by the picture only:</b> “Hold it. Feel its faces. Now tell me.”</li></ul>""",
    "We Do": """<h4>Whole-class activities</h4><p>A shelf shape hunt, then a classroom hunt; a ball and a sphere; a party hat and a cone; a castle tower: find the cylinder (the whole tower is almost a cylinder).</p>
<h4>Watch for</h4><ul><li><b>Calls an almost shape a perfect one:</b> “Nearly a cylinder. What stops it?”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Read each prompt aloud and point to the pictures. Real objects and solids on the tables to compare. Check every child's first ★ within 2 minutes.</p>
<h4>Skip if overloaded</h4><p>Protect: can is a cylinder, ball is a sphere, with a reason. Offer “cylinder or cube?” before “how do you know?”. Leave the drawing (★★★) for later.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes, say it or point to it)</h4><ul><li>“Is this can a cylinder? How do you know?” (yes: a curved surface and circle faces)</li><li>“Point to something in the room that is a cube.” (a die or a cube-shaped box, not a long box)</li></ul>
<h4>Show call</h4><p>Show a cereal box and a cube-shaped box. “Are they both cubes? How do you know?”</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and the check. Page 2: You Do from ★, and the exit ticket with the teacher. Learn, I Do and We Do are on the slides only.</p>
<h4>Sentence stems</h4><p>“I can see a ___.” “I know it is a ___ because ___.” “It is the same / different because ___.”</p>
<h4>Resources</h4><p>WRM Reception Spring Block 6 Step 4 slides and adult-led ideas (shape hunt, photos of real scenes, almost shapes), redrawn.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 2 skills from before.", point="Warm-up is review, not new learning: length (last month) and shapes that roll (last week).",
                      tier2="Read each box aloud. Let children point before they circle. Help: lay 2 real ribbons side by side; roll a real ball.")
for p, g in zip(L["prereq"], [
    _gd(intro="In this problem we find the cylinder.",
        steps=["Look at the 2 shapes.", "Find flat circle faces and a curved side.", "Circle the cylinder."],
        tools=[{"k": "shapes3d", "shapes": ["cone", "cylinder"]}],
        point="A cylinder has a curved side and 2 flat circle faces. A cone has a point.", say="“What is this solid called? How do you know?”", ell="Frame: “This shape is a cylinder.”",
        tier2="Hold a real cylinder and cone.",
        watch="Circling the cone. Response: “Feel the top. Does a cylinder have a point? It has a flat circle.”",
        stuck="Gate: if a child cannot name the cylinder and cube, name the real solids together first."),
    _gd(intro="In this problem we find square faces.",
        steps=["Look at each shape.", "Find flat square faces.", "Circle the cube."],
        tools=[{"k": "shapes3d", "shapes": ["sphere", "cube"]}],
        point="A face is a flat side. A cube's faces are all squares.", say="“Show me a flat face. Is it a square? How do you know?”", ell="Trace a square in the air.",
        tier2="Print a real cube's face in paint. The print is a square.",
        watch="Circling the sphere. Response: “Is a sphere flat anywhere? Roll it. No flat face.”"),
]): p["guide"] = g
L["learn_guide"] = _gd(intro="In this part we learn 3 words: the same, almost, object.", point="Things around us are 3-D shapes.",
                       ell="Pre-teach 3 words: the same (hold 2 alike things), almost (hand wobble: nearly), object (hold up a can).",
                       student="“I can see a ___. I know it is a ___ because it has ___.” Rehearse: choral, partner, on your own, holding the object.",
                       tier2="Every child holds a real object and the matching solid.")
for p, g in zip(L["ido"], [
    _gd(intro="In this problem we compare a can and a cylinder.",
        steps=["Rub the side of each: curved.", "Touch the ends: circle faces.", "Say what is the same.", "Say: “The can is a cylinder.”"],
        tools=[{"k": "shapes3d", "shape": "cylinder", "show": ["faces"]}],
        point="Real objects are 3-D shapes. A can is a cylinder because it has a curved side and circle faces.", say="“What is the same about the can and the cylinder?”",
        student="“The can is a cylinder because it has a curved surface and circle faces.”",
        ell="Frame: “These shapes are the same because ___.”", tier2="Hold a real can and a cylinder side by side.",
        watch="Saying “circle” for the can. Response: “A circle is flat, like the end. The whole can is solid: a cylinder.”"),
    _gd(intro="In this problem we compare a box and a cube.",
        steps=["Touch each face: flat.", "Each face is a square.", "Say: “The box is a cube.”", "Compare a cereal box: rectangles, a rectangular prism."],
        tools=[{"k": "shapes3d", "shapes": ["cube", "cuboid"]}],
        point="A box is a cube when all its faces are squares. A long box has rectangle faces: a rectangular prism.", say="“Is it a cube? How do you know?”",
        student="“This box is a cube because all its faces are squares.”",
        ell="Forced choice: “Cube or rectangular prism?” Frame: “It is a ___ because the faces are ___.”", tier2="Hold a real cube beside each box.",
        watch="Calling every box a cube. Response: “Look at each face. Are they all squares? Long faces: a rectangular prism.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="In this problem we go on a shape hunt on a shelf.",
        steps=["Point to a thing on the shelf.", "Hold up the solid it matches.", "Name it: “I can see a cylinder.”", "Find all the spheres too."],
        tools=[{"k": "shapes3d", "shapes": ["cylinder", "sphere", "cuboid", "cone"]}],
        point="Name shapes in a scene by their faces: round all over is a sphere; curved side and circle faces is a cylinder.", say="“What shapes can you see? How do you know?”",
        student="“I can see a cylinder: the drum.”",
        ell="Frame: “I can see a ___. It is a ___ because ___.”", tier2="Give the child one solid. Feel it, then find a thing in the picture that is the same.",
        watch="Naming the ball a circle. Response: “A circle is flat. A ball is solid and round all over: a sphere.”"),
    _gd(intro="In this problem we decide if a ball is a sphere.",
        steps=["Hold the ball and the sphere.", "Both are round all over.", "Both roll.", "Say: “The ball is a sphere.”"],
        tools=[{"k": "shapes3d", "shape": "sphere"}],
        point="We name a shape by what it has, not its color. Round all over means a sphere.", say="“Is this ball a sphere? How do you know?”",
        student="“I know it is a sphere because it has a curved surface.”",
        ell="Frame: “I know it is a ___ because ___.”", tier2="Roll both and feel them.",
        watch="Saying “because it is red”. Response: “Color does not matter. Feel it.”"),
    _gd(intro="In this problem we decide if a party hat is a cone.",
        steps=["Point to the tip.", "Rub the side: curved.", "Look at the bottom: a circle.", "Say: “It is a cone.”"],
        tools=[{"k": "shapes3d", "shape": "cone"}],
        point="A party hat is a cone because it has a point, a curved side and a circle face.", say="“What is the same about the hat and the cone?”", student="“It is a cone because it has a point and a curved surface.”",
        ell="Point and say: point, curved, circle. Frame: “It is a cone because ___.”", tier2="Hold a real party hat and a cone.",
        watch="Calling it a triangle. Response: “A triangle is flat. This hat is solid: a cone.”"),
    _gd(intro="In this problem we find the cylinder in a castle tower.",
        steps=["Look at the castle tower.", "The same: a curved surface.", "Different: bumps on top.", "Say: “The tall round part is a cylinder.”"],
        tools=[{"k": "shapes3d", "shape": "cylinder"}],
        point="Some objects are almost a 3-D shape. We check each part: the tower is a cylinder except the top.", say="“Where is the cylinder? What is on top of it?”", student="“The tall round part is a cylinder.”",
        ell="Hand wobble for “almost”. Frame: “The ___ part is a cylinder.”", tier2="Compare a toy tower with a cylinder. Feel the top of each.",
        watch="Pointing to the bumps too. Response: “Touch the round part. What is different on top?”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem we find things that are spheres.",
        steps=["Look at each thing.", "Find the ones round all over.", "Circle the ball and the orange."],
        tools=[{"k": "shapes3d", "shape": "sphere"}],
        point="A sphere is round all over, with no flat faces. The ball and the orange are spheres.", ell="Frame: “The ___ is a sphere.”", tier2="Hold a real ball and orange. Roll them: they roll every way because they are round all over.",
        tell="“There are 2 spheres.”",
        watch="Circling the can. Response: “Is it round all over? It has flat ends.”"),
    _gd(intro="In this problem we find the cylinder.",
        steps=["Look at each thing.", "Find circle faces and a curved side.", "Circle the drum."],
        tools=[{"k": "shapes3d", "shape": "cylinder"}],
        point="A cylinder has circle faces and a curved side. The drum has both.", ell="Frame: “The drum is a cylinder because it has circle faces.”", tier2="Hold a real cylinder to compare.",
        tell="“Look for circle faces and a curved side.”",
        watch="Circling the party hat. Response: “Does a cylinder have a point?”"),
    _gd(intro="In this problem we match things to their shapes.",
        steps=["Drum: a cylinder. Join them.", "Party hat: a cone. Join them.", "Orange: a sphere. Join them."],
        tools=[{"k": "shapes3d", "shapes": ["cylinder", "cone", "sphere"]}],
        point="★★ Match each object to the solid with the same faces and sides.", ell="Frame: “The ___ is a ___.”", tier2="Match real objects to real solids first.",
        tell="“Join each thing to the shape that is the same.”",
        watch="Joining the hat to the cylinder. Response: “The hat has a point. Which solid has a point? A cone.”"),
    _gd(intro="In this problem we draw a rectangular prism from our classroom.",
        steps=["Look around the room.", "Find a thing like a long box.", "Draw it.", "Say: “It is a rectangular prism because ___.”"],
        tools=[{"k": "shapes3d", "shape": "cuboid", "show": ["faces"]}],
        point="★★★ A rectangular prism has 6 flat faces like a box. Find one in our room.", ell="Frame: “I can see a rectangular prism: a ___.”",
        tier2="Hold a rectangular prism and walk around the room to find a match.",
        tell="“Look for flat faces like a box.”",
        watch="Drawing a ball. Response: “Does a ball have flat faces? Find a thing with flat faces, like a box.”", reveals="Finds and names a 3-D shape in the room. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="In this problem we find the cylinder. Then, out loud, a cube in our room.",
        steps=["Look at each thing.", "Find the curved surface and circle faces: the can.", "Circle the can.", "Then say it: look around the room and point to a cube."],
        tools=[{"k": "shapes3d", "shapes": ["cylinder", "cube"]}],
        point="Name a 3-D shape and say why, from its faces; match an object to a solid.",
        reveals="Gives a reason for the can and points to a cube (not a long box). Note who names by picture only.",
        ell="Frame: “I know it is a ___ because ___.”", tier2="Allow the real can and a cube to hold.",
        watch="Pointing to a long box for a cube. Note it; do not correct during the exit ticket."),
]): p["guide"] = g

# The spheres picture has no write-in cells: the white faces on the box are not boxes to write in (data-cell="0"), so the
# problem keeps a half-width cell and You Do + exit ticket fit page 2 (PK cap 2 pages; the rest goes to Extra Practice).
L["youdo"][0]["svg"] = L["youdo"][0]["svg"].replace("<rect ", '<rect data-cell="0" ')

# ---------- 4-box warm-up, 2x2, easy to hard (Tim, 24 Nov: PK uses 4 boxes like other grades) ----------
from defs import _pk_w4 as w
_E = L["warm4"]
w.w4(L, [w.nextnum([5, 6, 7]), _E[0], w.heavy("brick", "feather", "left", when="last term"),
          w.pattern_next(["star", "ball", "star", "ball"], ["ball", "star", "car"], "star", when="last month")])


# ---- qw7 (26 Nov additions): intro + pre-loaded tools + Visual / concrete support card on every problem; warm4_guides
from lessons import _gd as _gd26


def _S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _add26(L, cards):
    """cards: {section: [(intro, tools, support), ...]}; adds an intro and tools at the top (if the note has none) and the card."""
    for sec, lst in cards.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, (intro, tools, sup) in zip(L[sec], lst):
            g = str(p.get("guide", ""))
            head = _gd26(intro=intro if "<h4>Introduce</h4>" not in g else None,
                         tools=tools if "gtools" not in g.split("gsupport")[0] else None)
            p["guide"] = head + g + _gd26(support=sup)


S3 = lambda *sh, **k: {"k": "shapes3d", "shapes": list(sh), **k}
_add26(L, {
    "prereq": [
        (None, None, _S(["Hold a real cone and a real cylinder.", "Feel the top of each: a point, or a flat circle.", "Hold up the cylinder."],
                        ["Point to the top of each picture.", "The flat circle on top shows the cylinder."], "“A cylinder has 2 flat circle faces. A cone has a point.”",
                        [S3("cone", "cylinder", show=["faces"])])),
        (None, None, _S(["Hold a real ball and a real cube.", "Find a flat face. Press it in paint and print it: a square."],
                        ["Point to a face of the cube in the picture.", "Trace the square with a finger."], "“The cube has flat square faces. The sphere has no flat face.”",
                        [S3("sphere", "cube", show=["faces", "faces2d"])])),
    ],
    "ido": [
        (None, None, _S(["Hold a can and a cylinder.", "Rub the sides: both curved.", "Touch the ends: both circles."], ["Point to the curved side in each picture.", "Point to the circle face on top."],
                        "“The same: a curved surface and circle faces. The can is a cylinder.”", [S3("cylinder", show=["faces", "faces2d"])])),
        (None, None, _S(["Hold a cube-shaped box and a cube.", "Touch each face: flat squares.", "Hold a cereal box: long faces, a rectangular prism."],
                        ["Point to each face of the box in the picture.", "Trace one: a square."], "“All the faces are squares, so the box is a cube.”",
                        [S3("cube", "cuboid", show=["faces2d"])])),
    ],
    "wedo": [
        (None, None, _S(["Hold a cylinder. Find the things on the shelf with the same shape: the can, the drum.", "Hold a sphere. Find the ball, the orange."],
                        ["Point to each thing on the shelf.", "Say its shape: cylinder, sphere, rectangular prism or cone."], "“Round all over is a sphere. A curved side and circle faces is a cylinder.”",
                        [S3("cylinder", "sphere"), {"k": "objects", "kind": "ball", "n": 1}])),
        (None, None, _S(["Roll a ball and a sphere.", "Feel them: round all over, no flat faces."], ["Point all around the ball in the picture.", "No flat part: a sphere."],
                        "“The ball is round all over. It is a sphere.”", [S3("sphere"), {"k": "objects", "kind": "ball", "n": 1}])),
        (None, None, _S(["Hold a party hat and a cone.", "Touch the tip, the curved side and the circle at the bottom."], ["Point to the tip in each picture.", "Point to the circle at the bottom."],
                        "“A point, a curved side and a circle face: a cone.”", [S3("cone", show=["faces", "faces2d"])])),
        (None, None, _S(["Hold a cylinder next to a toy tower.", "Feel the sides: both curved.", "Feel the tops: the tower has bumps."],
                        ["Point to the curved side: the same.", "Point to the bumps on top: different."], "“It is almost a cylinder. The bumps make it different.”",
                        [S3("cylinder", show=["faces"])])),
    ],
    "youdo": [
        (None, None, _S(["Put a ball, a box, an orange and a can on the table.", "Roll each one. Keep the ones that are round all over."],
                        ["Point all around each picture.", "Circle the ones with no flat part: the ball, the orange."], "“Round all over is a sphere. There are 2.”",
                        [S3("sphere", "cube", "cylinder")])),
        (None, None, _S(["Hold a cylinder.", "Find the thing with the same circle faces and curved side: the drum."], ["Point to the top of each picture.", "A flat circle and a curved side: the drum."],
                        "“The drum has circle faces and a curved side. It is a cylinder.”", [S3("cone", "cylinder", "cube")])),
        (None, None, _S(["Put a drum, a party hat and an orange next to a cylinder, a cone and a sphere.", "Put each thing next to its shape."],
                        ["Find the point on the hat and the cone. Join them.", "Join the drum to the cylinder, the orange to the sphere."], "“Same faces, same shape.”",
                        [S3("cylinder", "cone", "sphere")])),
        (None, None, _S(["Hold a rectangular prism.", "Walk around the room. Find a thing with the same flat faces: a book, a box."], ["Draw the thing you found.", "Trace its flat faces."],
                        "“Flat faces like a box: a rectangular prism.”", [S3("cuboid", show=["faces", "faces2d"])])),
    ],
    "exit": [
        (None, None, _S(["Hold the can beside a cylinder. Feel the curved side and the circle ends.", "Hold a cube. Find a thing in the room with the same square faces."],
                        ["Point to the circle face of the can.", "Point to a square face of the cube."], "“Curved side and circle faces: a cylinder. All square faces: a cube.”",
                        [S3("cylinder", "cube", show=["faces2d"])])),
    ],
})

L["warm4_guides"] = [
    _gd26(intro="In this box we find the next number.", steps=["Say 5, 6, 7.", "Say the next number.", "It is 8."],
          point="Each number we say is 1 more. After 7 comes 8.", ell="Frame: “After 7 comes 8.”", tier2="Count along a number track with a finger.",
          watch="Saying 6. Response: “Go forward: 5, 6, 7, then 8.”", tools=[{"k": "numbertrack", "from": 1, "to": 10, "marker": 7, "hide": [8]}],
          support=_S(["Show 5 fingers, then 6, then 7.", "Put up 1 more finger: 8."], ["Point to 5, 6, 7 on a number track.", "Step 1 box along: 8."],
                     "“The next number is 1 more: 8.”", [{"k": "numbertrack", "from": 1, "to": 10, "marker": 7, "hide": [8]}, {"k": "fingers", "n": 7}])),
    _gd26(intro="In this box we find the shorter ribbon.", steps=["Look at the 2 ribbons.", "Check the ends are lined up.", "Circle the shorter one: the blue one."],
          point="Line up the ends. The shorter ribbon ends first.", ell="Frame: “The blue ribbon is shorter.”", tier2="Lay 2 real ribbons side by side.",
          watch="Circling the longer one. Response: “Which one stops first?”", tools=[{"k": "unitmeasure", "items": [{"name": "red", "len": 7, "color": "red"}, {"name": "blue", "len": 4, "color": "blue"}]}],
          support=_S(["Lay 2 real ribbons side by side.", "Line up the ends at one side.", "Point to the one that stops first."], ["Draw 2 lines from the same start.", "Circle the shorter line."],
                     "“Line up the ends. The shorter one stops first.”", [{"k": "unitmeasure", "items": [{"name": "red", "len": 7, "color": "red"}, {"name": "blue", "len": 4, "color": "blue"}]}])),
    _gd26(intro="In this box we find the heavier one.", steps=["Look at the balance.", "Find the side that is down.", "Circle the brick."],
          point="The heavier one pushes its side of the balance down.", ell="Frame: “The brick is heavier.”", tier2="Hold a brick in one hand and a feather in the other.",
          watch="Circling the side that is up. Response: “Heavy goes down.”", tools=[{"k": "scale", "mode": "balance", "left": ["cube", "cube", "cube"], "right": ["leaf"]}],
          support=_S(["Put a brick and a feather on a balance.", "The brick side goes down."], ["Point to the low side.", "Circle what is on it."],
                     "“The heavier side goes down.”", [{"k": "scale", "mode": "balance", "left": ["cube", "cube", "cube"], "right": ["leaf"]}])),
    _gd26(intro="In this box we find what comes next in the pattern.", steps=["Say the pattern: star, ball, star, ball.", "Say what comes next: star.", "Circle the star."],
          point="A pattern repeats: star, ball, star, ball, so a star comes next.", ell="Say it together with a clap: star, ball, star, ball, star.",
          tier2="Make the pattern with real objects.", watch="Circling the ball. Response: “What came after the last ball before? A star.”",
          tools=[{"k": "patternmaker", "pattern": "AB", "repeats": 2, "blanks": 1, "items": "shapes"}],
          support=_S(["Lay out star, ball, star, ball cards.", "Say it. Put the next card: star."], ["Point to each picture and say it.", "Draw what comes next."],
                     "“Star, ball repeats. Next is star.”", [{"k": "patternmaker", "pattern": "AB", "repeats": 2, "blanks": 1, "items": "shapes"}])),
]


# ---------- best tools (handoff/team/BESTTOOLS.md, Tim 27 Nov): each problem's 2-3 best tools, ranked, pre-loaded with its
# values (rank 1 = the lesson's own model, then the bridge, then another view), and the support card's concrete / visual tools
from lessons import set_best, set_support_tools  # noqa: E402
from defs import _bpka as b  # noqa: E402
_S3 = lambda *s, **k: b.S3(*s, **k)
set_best(L, {
    "warm": [
        [b.NT(1, 10, marker=7, hide=[8]), b.FG(7), b.NC(5, 9, hide=[8])],
        [b.UM(("red", 7, "red"), ("blue", 4, "blue")), b.ML(7, 4, mode="lengths"), b.CT(7, 4)],
        [b.BAL(["cube", "cube", "cube"], ["leaf"]), b.BAL(["leaf"], ["cube"])],
        [b.PAT("AB", repeats=2, blanks=1, items="shapes"), b.PAT("AB", repeats=2, blanks=1, items="objects")],
    ],
    "prereq": [
        [_S3("cone", "cylinder", show=["faces"], hide=True), b.HUNT(["tin", "party hat"], ["cone", "cylinder"])],
        [_S3("sphere", "cube", show=["faces", "faces2d"], hide=True), b.HUNT(["ball", "dice"], ["sphere", "cube"])],
    ],
    "ido": [
        [b.HUNT(["tin"], ["cylinder"], ask="cylinder"), _S3("cylinder", show=["faces", "faces2d"]), b.S2("circle")],
        [b.HUNT(["box", "dice", "cereal box"], ["cube", "cuboid"], ask="cube"), _S3("cube", "cuboid", show=["faces2d"]), b.S2("square", "rectangle")],
    ],
    "wedo": [
        [b.HUNT(["tin", "drum", "ball", "orange", "box", "party hat"], ["cylinder", "sphere", "cuboid", "cone"]), _S3("cylinder", "sphere", "cuboid", "cone", hide=True)],
        [_S3("sphere"), b.HUNT(["ball", "orange", "box"], ["sphere"], ask="sphere"), b.OB("ball", 1)],
        [_S3("cone", show=["faces", "faces2d"]), b.HUNT(["party hat", "ice cream cone", "tin"], ["cone"], ask="cone")],
        [b.HUNT(["castle tower", "tin"], ["cylinder"], ask="cylinder"), _S3("cylinder", show=["faces"])],
    ],
    "youdo": [
        [b.HUNT(["ball", "box", "orange", "tin"], ["sphere"], ask="sphere"), _S3("sphere", "cube", "cylinder", hide=True)],
        [_S3("cone", "cylinder", "cube", show=["faces2d"], hide=True), b.HUNT(["drum", "party hat", "box"], ["cylinder"], ask="cylinder")],
        [b.HUNT(["drum", "party hat", "orange"], ["cylinder", "cone", "sphere"]), _S3("cylinder", "cone", "sphere")],
        [_S3("cuboid", show=["faces", "faces2d"]), b.HUNT(["book", "box", "brick", "ball"], ["cuboid"], ask="cuboid")],
    ],
    "exit": [
        [_S3("cylinder", "cube", show=["faces2d"]), b.HUNT(["tin", "dice", "box", "ball"], ["cylinder", "cube"]), b.S2("circle", "square")],
    ],
})
set_support_tools(L, {
    "warm": [(b.FG(7), b.NT(1, 10, marker=7, hide=[8])), (b.UM(("red", 7, "red"), ("blue", 4, "blue")), b.ML(7, 4, mode="lengths")),
             (b.BAL(["cube", "cube", "cube"], ["leaf"]), b.BAL(["cube", "cube", "cube"], ["leaf"])),
             (b.PAT("AB", repeats=2, blanks=1, items="objects"), b.PAT("AB", repeats=2, blanks=1, items="shapes"))],
    "prereq": [(_S3("cone", "cylinder", show=["faces"]), b.HUNT(["tin", "party hat"], ["cone", "cylinder"])),
               (_S3("sphere", "cube", show=["faces", "faces2d"]), b.S2("square"))],
    "ido": [(_S3("cylinder", show=["faces", "faces2d"]), b.HUNT(["tin"], ["cylinder"])), (_S3("cube", "cuboid", show=["faces2d"]), b.HUNT(["box", "cereal box"], ["cube", "cuboid"]))],
    "wedo": [(_S3("cylinder", "sphere"), b.HUNT(["tin", "drum", "ball", "orange", "box", "party hat"], ["cylinder", "sphere", "cuboid", "cone"])),
             (_S3("sphere"), b.HUNT(["ball"], ["sphere"])), (_S3("cone", show=["faces", "faces2d"]), b.HUNT(["party hat"], ["cone"])),
             (_S3("cylinder", show=["faces"]), b.HUNT(["castle tower"], ["cylinder"]))],
    "youdo": [(_S3("sphere", "cube", "cylinder"), b.HUNT(["ball", "box", "orange", "tin"], ["sphere"])),
              (_S3("cone", "cylinder", "cube"), b.HUNT(["drum", "party hat", "box"], ["cylinder"])),
              (_S3("cylinder", "cone", "sphere"), b.HUNT(["drum", "party hat", "orange"], ["cylinder", "cone", "sphere"])),
              (_S3("cuboid", show=["faces", "faces2d"]), b.HUNT(["book", "box"], ["cuboid"]))],
    "exit": [(_S3("cylinder", "cube", show=["faces2d"]), b.HUNT(["tin", "dice"], ["cylinder", "cube"]))],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='tap', card='number', prompt='Point to the number that comes next.', choices=[7, 8, 9], answer=8, correct_when='Points to or taps 8: 8', tool={'k': 'numbertrack', 'from': 1, 'to': 10, 'marker': 7, 'hide': [8]}),
        dict(mode='point', prompt='Point to the shorter ribbon.', correct_when='Points to the blue one', tool={'k': 'unitmeasure', 'items': [{'name': 'red', 'len': 7, 'color': 'red'}, {'name': 'blue', 'len': 4, 'color': 'blue'}]}),
        dict(mode='point', prompt='Point to the heavier one.', correct_when='Points to the brick (its side is down)', tool={'k': 'scale', 'mode': 'balance', 'left': ['cube', 'cube', 'cube'], 'right': ['leaf']}),
        dict(mode='tap', card='picture', prompt='Point to what comes next.', choices=['star', 'ball'], answer='star', correct_when='Points to or taps star: the star (in the middle)', tool={'k': 'patternmaker', 'pattern': 'AB', 'items': 'shapes', 'blanks': 1, 'repeats': 2}),
    ],
    "prereq": [
        dict(mode='point', prompt='Point to the cylinder.', choices=['left', 'right'], answer='right', at='right', correct_when='Points to the cylinder (on the right)', tool={'k': 'shapes3d', 'shapes': ['cone', 'cylinder'], 'show': ['faces'], 'hideNames': True}),
        dict(mode='point', prompt='Point to the shape with square faces.', choices=['left', 'right'], answer='right', at='right', correct_when='Points to the cube (on the right)', tool={'k': 'shapes3d', 'shapes': ['sphere', 'cube'], 'show': ['faces', 'faces2d'], 'hideNames': True}),
    ],
    "ido": [
        dict(mode='say', prompt='Point to the shape and tell me what is the same.', frame='This can is a cylinder. It has a curved surface and circle ___.', correct_when='Says it (or points while the adult says it): “This can is a cylinder. It has a curved surface and circle faces.”', tool={'k': 'shapes3d', 'shapes': ['cylinder'], 'show': ['faces', 'faces2d']}),
        dict(mode='say', prompt='Point to the shape and tell me what is the same.', frame='This box is a cube. It has flat faces. The faces are all ___.', correct_when='Says it (or points while the adult says it): “This box is a cube. It has flat faces. The faces are all squares.”', tool={'k': 'shapes3d', 'shapes': ['cube', 'cuboid'], 'show': ['faces2d']}),
    ],
    "wedo": [
        dict(mode='point', prompt='Point to a sphere.', correct_when='Points to cylinders: the can and the drum; spheres: the ball and the orange', tool={'k': 'shapes3d', 'shapes': ['cylinder', 'sphere', 'cuboid', 'cone'], 'hideNames': True}),
        dict(mode='say', prompt='Point to the sphere and tell me how you know.', frame='I know it is a sphere because it is round all over: a curved ___.', correct_when='Says it (or points while the adult says it): The ball is a sphere. “I know it is a sphere because it is round all over: a curved ...', tool={'k': 'shapes3d', 'shapes': ['sphere']}),
        dict(mode='say', prompt='Point to the cone and tell me how you know.', frame='It is a cone because it has a point, a curved surface and a circle ___.', correct_when='Says it (or points while the adult says it): The party hat is a cone. “It is a cone because it has a point, a curved surface and a ...', tool={'k': 'shapes3d', 'shapes': ['cone'], 'show': ['faces', 'faces2d']}),
        dict(mode='point', prompt='Point to the cylinder in the castle.', correct_when='Points to the tall round part of the tower, not the bumps on top', tool={'k': 'shapes3d', 'shapes': ['cylinder'], 'show': ['faces']}),
    ],
    "youdo": [
        dict(mode='point', prompt='Point to the things that are spheres.', correct_when='Points to the ball and the orange', tool={'k': 'shapes3d', 'shapes': ['sphere', 'cube', 'cylinder'], 'hideNames': True}),
        dict(mode='point', prompt='Point to the cylinder.', correct_when='Points to the drum', tool={'k': 'shapes3d', 'shapes': ['cone', 'cylinder', 'cube'], 'show': ['faces2d'], 'hideNames': True}),
        dict(mode='match', prompt='Move each one to its match.', pairs=[['drum', 'cylinder'], ['party hat', 'cone'], ['an orange', 'sphere']], correct_when='Moves or points each one to its match: drum to cylinder; party hat to cone; an orange to sphere', tool={'k': 'shapes3d', 'shapes': ['cylinder', 'cone', 'sphere']}),
        dict(mode='build', prompt='Use solid shapes to show something in our classroom that is a rectangular prism.', correct_when='Builds it: any rectangular prism object, for example a book, a box or a brick', tool={'k': 'shapes3d', 'shapes': ['cuboid'], 'show': ['faces', 'faces2d']}),
    ],
    "exit": [
        dict(mode='point', prompt='Point to the cylinder.', choices=['left', 'middle', 'right'], answer='middle', at='middle', correct_when='Points to the can (in the middle). Then the adult asks: “Point to a cube in our room.”', tool={'k': 'shapes3d', 'shapes': ['cylinder', 'cube'], 'show': ['faces2d']}),
    ],
})
