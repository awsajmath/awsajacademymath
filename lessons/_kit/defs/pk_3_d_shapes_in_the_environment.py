"""PK4 · 3-D shapes in the environment (Spring Block 6, Step 4).
Sources: WRM Reception Spring Block 6 (Explore 3-D shape) Step 4: the teaching slides (a cylinder: curved surface and
circle faces, the same as a tin; a cube: flat faces, all squares, the same as a box; go on a shape hunt for cylinders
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
             a="“This tin is a cylinder. It has a curved surface and circle faces.”",
             notes="Hold a real tin beside a cylinder. Rub the side of each: 'curved surface'. Touch the ends: 'circle faces'. "
                   "SAY: 'These shapes are the same because they both have a curved surface and 2 circle faces. The tin is a cylinder.'"),
        dict(prompt="Find the shape. Explain what is the same.", svg=same(obj("gift", 200), "cube", "yellow", "box"),
             a="“This box is a cube. It has flat faces. The faces are all squares.”",
             notes="Hold a cube-shaped box beside a cube. Touch each face: 'flat, square'. "
                   "SAY: 'This box is a cube because all its faces are squares.' Compare with a cereal box: 'Is it a cube? No, its faces are rectangles: a cuboid.'"),
    ],
    wedo=[
        dict(prompt="Find a cylinder. Find a sphere.", svg=SHELF,
             a="cylinders: the tin and the drum; spheres: the ball and the orange",
             notes="Children take turns to point to a shape on the shelf and name it: 'I can see a cylinder: the drum.' "
                   "Then go on a shape hunt round the classroom for cylinders and cubes, holding a real solid to compare."),
        dict(prompt="Find the sphere. Explain how you know.", svg=same(obj("ball", 200), "sphere", "red", "ball"),
             a="The ball is a sphere. “I know it is a sphere because it is round all over: a curved surface.”",
             notes="Pass round a ball and a sphere. ASK: 'What is the same?' (round all over, it rolls) "
                   "All say: 'I know it is a sphere because it has a curved surface.'"),
        dict(prompt="Find the cone. Explain how you know.", svg=same(obj("hat", 200), "cone", "green", "party hat"),
             a="The party hat is a cone. “It is a cone because it has a point, a curved surface and a circle face.”",
             notes="Show a party hat beside a cone. Children point to the tip, the curved side and the round bottom. "
                   "ASK: 'Is the ice cream a cone too?' (the bottom part is, the scoop on top is a sphere)"),
        dict(prompt="Find the cylinder in the castle.", svg=side(castle(260), caption(solid3("cylinder", 190, "purple"), "cylinder", fs=28), gap=80),
             a="Almost. It is nearly a cylinder, but the bumps on top stop it being a cylinder.",
             notes="ASK: 'Is the tower a cylinder? What is the same? What is different?' Point to the curved surface (same) and the bumps on top (different). "
                   "SAY: 'It is almost a cylinder.' Children find other 'almost' shapes in the room."),
    ],
    youdo=[
        dict(stars=1, prompt="Circle the things that are spheres.", svg=stack(row_fit([obj("ball"), obj("box")], cw=110, ch=110, gap=50), row_fit([obj("orange"), obj("can")], cw=110, ch=110, gap=50), gap=24),
             a="the ball and the orange"),
        dict(stars=1, prompt="Circle the cylinder.", svg=row_fit([obj("hat"), obj("drum"), obj("gift")], cw=110, ch=110, gap=36),
             a="the drum"),
        dict(stars=2, prompt="Match each thing to its shape.", svg=match_cols([obj("drum"), obj("hat"), obj("orange")],
                                                                              [solid3("cone", 120, "blue"), solid3("sphere", 120, "blue"), solid3("cylinder", 120, "blue")]),
             a="drum to cylinder, party hat to cone, orange to sphere"),
        dict(stars=3, prompt="Draw something in our classroom that is a cuboid.", svg=stack(solid3("cuboid", 120, "blue"), drawbox(380, 300), gap=20),
             a="any cuboid object, for example a book, a box or a brick"),
    ],
    exit=[
        dict(wide=True, prompt="1. Find the cylinder. 2. Find a cube in our room.",
             svg=side(obj("can", 200), solid3("cylinder", 170, "purple"), solid3("cube", 150, "yellow"), gap=70), work="",
             a="1. The tin (and the purple cylinder): a curved surface and circle faces. 2. A cube in the room: a dice or a cube-shaped box (all square faces)."),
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
<h4>Key model</h4><p>A real object beside the matching solid: a tin and a cylinder, a box and a cube.</p>
<h4>Avoid</h4><p>Counting faces, edges or vertices. Insisting every object is a perfect shape: some are “almost” shapes.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>2 boxes: box 1 is easier (the shorter ribbon), box 2 is harder (the shape that rolls). Read each one aloud; children point first, then circle.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Name a 3-D shape: the cylinder.</li><li>Find square faces: the cube.</li></ul>
<div class="dnm"><b>Gate:</b> if a child cannot name the cylinder and cube, pass the real solids round and name them together first.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>the same</b> = alike</li><li><b>almost</b> = nearly, but not quite</li><li><b>object</b> = a thing we can hold</li></ul>
<h4>Teacher words</h4><ul><li>“What shapes can you see? How do you know?”</li><li>“What is the same / different about your shapes?”</li><li>“Where can you see shapes within shapes?”</li></ul>
<h4>Resources</h4><p>Real 3-D solids, everyday objects (a tin, a cube-shaped box, a cereal box, a ball, an orange, a party hat, a drum), photos of the school and the street, the book Shapes, Shapes, Shapes.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>A tin beside a cylinder: the same because ___.</li><li>A box beside a cube: square faces; a cereal box is a cuboid.</li></ol>
<h4>Watch for</h4><ul><li><b>Names by the picture only:</b> “Hold it. Feel its faces. Now tell me.”</li></ul>""",
    "We Do": """<h4>Whole-class activities</h4><p>A shelf shape hunt, then a classroom hunt; a ball and a sphere; a party hat and a cone; a castle tower: almost a cylinder.</p>
<h4>Watch for</h4><ul><li><b>Calls an almost shape a perfect one:</b> “Nearly a cylinder. What stops it?”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Read each prompt aloud and point to the pictures. Real objects and solids on the tables to compare. Check every child's first ★ within 2 minutes.</p>
<h4>Skip if overloaded</h4><p>Protect: tin is a cylinder, ball is a sphere, with a reason. Offer “cylinder or cube?” before “how do you know?”. Leave the drawing (★★★) for later.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes, say it or point to it)</h4><ul><li>“Is this tin a cylinder? How do you know?” (yes: a curved surface and circle faces)</li><li>“Point to something in the room that is a cube.” (a dice or a cube-shaped box, not a long box)</li></ul>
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
                       ell="Pre-teach 3 words: the same (hold 2 alike things), almost (hand wobble: nearly), object (hold up a tin).",
                       student="“I can see a ___. I know it is a ___ because it has ___.” Rehearse: choral, partner, on your own, holding the object.",
                       tier2="Every child holds a real object and the matching solid.")
for p, g in zip(L["ido"], [
    _gd(intro="In this problem we compare a tin and a cylinder.",
        steps=["Rub the side of each: curved.", "Touch the ends: circle faces.", "Say what is the same.", "Say: “The tin is a cylinder.”"],
        tools=[{"k": "shapes3d", "shape": "cylinder", "show": ["faces"]}],
        point="Real objects are 3-D shapes. A tin is a cylinder because it has a curved side and circle faces.", say="“What is the same about the tin and the cylinder?”",
        student="“The tin is a cylinder because it has a curved surface and circle faces.”",
        ell="Frame: “These shapes are the same because ___.”", tier2="Hold a real tin and a cylinder side by side.",
        watch="Saying “circle” for the tin. Response: “A circle is flat, like the end. The whole tin is solid: a cylinder.”"),
    _gd(intro="In this problem we compare a box and a cube.",
        steps=["Touch each face: flat.", "Each face is a square.", "Say: “The box is a cube.”", "Compare a cereal box: rectangles, a cuboid."],
        tools=[{"k": "shapes3d", "shapes": ["cube", "cuboid"]}],
        point="A box is a cube when all its faces are squares. A long box has rectangle faces: a cuboid.", say="“Is it a cube? How do you know?”",
        student="“This box is a cube because all its faces are squares.”",
        ell="Forced choice: “Cube or cuboid?” Frame: “It is a ___ because the faces are ___.”", tier2="Hold a real cube beside each box.",
        watch="Calling every box a cube. Response: “Look at each face. Are they all squares? Long faces: a cuboid.”"),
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
    _gd(intro="In this problem we look at an almost shape.",
        steps=["Look at the castle tower.", "The same: a curved surface.", "Different: bumps on top.", "Say: “It is almost a cylinder.”"],
        tools=[{"k": "shapes3d", "shape": "cylinder"}],
        point="Some objects are almost a 3-D shape. We check each part: the tower is a cylinder except the top.", say="“Is it a cylinder? What stops it?”", student="“It is almost a cylinder.”",
        ell="Hand wobble for “almost”. Frame: “It is almost a ___ because ___.”", tier2="Compare a toy tower with a cylinder. Feel the top of each.",
        watch="Saying it is a cylinder. Response: “Nearly. What is different on top?”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem we find things that are spheres.",
        steps=["Look at each thing.", "Find the ones round all over.", "Circle the ball and the orange."],
        tools=[{"k": "shapes3d", "shape": "sphere"}],
        point="A sphere is round all over, with no flat faces. The ball and the orange are spheres.", ell="Frame: “The ___ is a sphere.”", tier2="Hold a real ball and orange. Roll them: they roll every way because they are round all over.",
        tell="“There are 2 spheres.”",
        watch="Circling the tin. Response: “Is it round all over? It has flat ends.”"),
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
    _gd(intro="In this problem we draw a cuboid from our classroom.",
        steps=["Look round the room.", "Find a thing like a long box.", "Draw it.", "Say: “It is a cuboid because ___.”"],
        tools=[{"k": "shapes3d", "shape": "cuboid", "show": ["faces"]}],
        point="★★★ A cuboid has 6 flat faces like a box. Find one in our room.", ell="Frame: “I can see a cuboid: a ___.”",
        tier2="Hold a cuboid and walk round the room to find a match.",
        tell="“Look for flat faces like a box.”",
        watch="Drawing a ball. Response: “Does a ball have flat faces? Find a thing with flat faces, like a box.”", reveals="Finds and names a 3-D shape in the room. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="In this problem we find a cylinder and a cube.",
        steps=["Look at the tin and the cylinder.", "Say: “It has a curved surface and circle faces.”", "Look round the room.", "Point to a cube."],
        tools=[{"k": "shapes3d", "shapes": ["cylinder", "cube"]}],
        point="Name a 3-D shape and say why, from its faces; match an object to a solid.",
        reveals="Gives a reason for the tin and points to a cube (not a long box). Note who names by picture only.",
        ell="Frame: “I know it is a ___ because ___.”", tier2="Allow the real tin and a cube to hold.",
        watch="Pointing to a long box for a cube. Note it; do not correct during the exit ticket."),
]): p["guide"] = g

# ---------- 4-box warm-up, 2x2, easy to hard (Tim, 24 Nov: PK uses 4 boxes like other grades) ----------
from defs import _pk_w4 as w
_E = L["warm4"]
w.w4(L, [w.nextnum([5, 6, 7]), _E[0], w.heavy("brick", "feather", "left", when="last term"),
          w.pattern_next(["star", "ball", "star", "ball"], ["ball", "star", "car"], "star", when="last month")])
