"""PK4 · Recognize and name 3-D shapes (Spring Block 6, Step 1).
Sources: WRM Reception Spring Block 6 (Explore 3-D shape) Step 1: the teaching slides (a cube, cone, cylinder, sphere,
pyramid and cuboid: "This shape is a ___. It has flat faces / a curved surface."; sort into spheres and cubes), the step
page (notes and guidance, key questions, sentence stems, adult-led activities: name and describe real solids, Circle!
Sphere! and Changes, Changes, match a crisp tube or cereal box to a solid, tidy-up by shape) and its Guide D teaching
guide. All pictures are redrawn."""
from lessons import _gd
from defs._pk_a import side, stack, frame, caption, pattern, choose
from defs._pk_b6 import solid3, flat, obj, row_fit, match_cols, ladybird

V = lambda s: f'<div class="vis">{s}</div>'
F = lambda s: frame(s, pad=10)
BIG = 230


def named(kind, col, label):
    return caption(solid3(kind, BIG, col), label, fs=30)


L = dict(
    id="PK_Recognise_and_name_3_D_shapes", warm_h=30, check_h=46,
    tools=["shapes3d", "shapes2d", "counters"],
    grade="PK4",
    title="Recognize and name 3-D shapes",
    slug="pk-recognise-and-name-3-d-shapes",  # site title "Recognise and name 3-D shapes"; US spelling on the page (as G4 and PK subitise)
    ican="I can name 3-D shapes.",
    ccss="K.G.A.2, K.G.A.3",
    wrm="WRM Reception · Spring Block 6 · Step 1",
    warm_domains=["Pattern", "Number"],
    prereq=[
        dict(q=f'Circle the one that rolls.{V(row_fit([obj("box"), obj("ball")], cw=110, ch=110, gap=60))}', a="the ball", slide="Circle the one that rolls."),
        dict(q=f'Circle the circle.{V(side(flat("square", 80), flat("circle", 80), flat("triangle", 80), gap=30))}', a="the circle (in the middle)", slide="Circle the circle."),
    ],
    intro=dict(
        vocab=[("solid", "you can hold it"), ("flat face", "a flat side"), ("curved surface", "a round part")],
        svg=row_fit([solid3("cube", 120, "yellow"), solid3("cylinder", 120, "purple"), solid3("sphere", 120, "red")], cw=120, ch=120, gap=40),
        rule="3-D shapes are solid: we can hold them.",
        stem="This shape is a ___. It has flat faces / a curved surface.",
    ),
    ido=[
        dict(prompt="Find the shape name. Explain how you know.", svg=named("cube", "yellow", "cube"),
             a="“This shape is a cube. It has flat faces.”",
             notes="Hold up a real cube. SAY: 'This is a cube. I can hold it: it is solid.' Rub each face: 'Flat face, flat face.' "
                   "Put it down: 'It stacks. It does not roll.' All say: 'This shape is a cube. It has flat faces.'"),
        dict(prompt="Find the shape name. Explain how you know.", svg=named("cuboid", "blue", "cuboid"),
             a="“This shape is a cuboid. It has flat faces.”",
             notes="Hold up a real cuboid and a cereal box. SAY: 'This is a cuboid. It is like a box.' Rub the faces: 'flat faces'. "
                   "ASK: 'Is it the same as the cube?' (it is longer) All say the stem."),
    ],
    wedo=[
        dict(prompt="Find the shape name. Explain how you know.", svg=named("sphere", "red", "sphere"),
             a="“This shape is a sphere. It has a curved surface.”",
             notes="Pass round a ball. ASK: 'Is it flat anywhere?' (no) SAY: 'It has a curved surface. It rolls.' "
                   "Watch for 'circle': 'A circle is flat. This is solid: a sphere.' All say the stem."),
        dict(prompt="Find the shape name. Explain how you know.", svg=named("cylinder", "purple", "cylinder"),
             a="“This shape is a cylinder. It has flat faces and a curved surface.”",
             notes="Hold up a cylinder and a chip tube. Children rub the flat ends: 'flat face'. Then the side: 'curved surface'. "
                   "ASK: 'Does it roll? Does it stack?' (both) All say the stem."),
        dict(prompt="Find the shape name. Explain how you know.", svg=named("cone", "green", "cone"),
             a="“This shape is a cone. It has a flat face and a curved surface.”",
             notes="Hold up a cone (or a party hat). Rub the bottom: '1 flat face.' Rub the side: 'a curved surface.' "
                   "Point to the tip. All say: 'This shape is a cone.'"),
        dict(prompt="Find the shape name. Explain how you know.", svg=named("pyramid", "pink", "pyramid"),
             a="“This shape is a pyramid. It has flat faces.”",
             notes="Hold up a pyramid. Point to the top: 'It comes to a point.' Rub the faces: 'flat faces'. "
                   "Then sort real shapes into 2 hoops: spheres and cubes. ASK: 'How do you know?'"),
    ],
    youdo=[
        dict(stars=1, prompt="Circle the cylinder.", svg=row_fit([solid3("cube", 120, "yellow"), solid3("cylinder", 120, "purple"), solid3("cone", 120, "green")], cw=110, ch=110, gap=36),
             a="the cylinder (in the middle)"),
        dict(stars=1, prompt="Circle the cube.", svg=row_fit([solid3("cylinder", 120, "purple"), solid3("pyramid", 120, "pink"), solid3("cube", 120, "yellow")], cw=110, ch=110, gap=36),
             a="the cube (on the right)"),
        dict(stars=2, prompt="Circle the shapes that roll.", svg=row_fit([solid3("sphere", 120, "red"), solid3("cube", 120, "blue"), solid3("cuboid", 120, "orange"), solid3("cylinder", 120, "purple")], cw=110, ch=110, gap=40),
             a="the sphere and the cylinder"),
        dict(stars=3, prompt="Match each thing to its shape.", svg=match_cols([obj("can"), obj("ball"), obj("box")],
                                                                               [solid3("sphere", 120, "blue"), solid3("tall", 120, "blue"), solid3("cylinder", 120, "blue")]),
             a="can to cylinder, ball to sphere, box to cuboid"),
    ],
    exit=[
        dict(wide=True, prompt="1. Find the sphere. 2. Explain: roll or stack?",
             svg=row_fit([solid3("cube", 120, "blue"), solid3("cylinder", 120, "purple"), solid3("sphere", 120, "red"), solid3("cone", 120, "green")], cw=110, ch=110, gap=40), work="",
             a="the sphere: it rolls (a curved surface)"),
    ],
)
L["warm4"] = [
    dict(q=f'Circle what comes next.{V(stack(pattern(["apple", "banana", "apple", "banana"], s=56, gap=10), choose(["apple", "banana"], s=60, write=False), gap=16))}',
         a="the apple", slide="Apple, banana, apple, banana ... Circle what comes next.", strand="Pattern", when="last term", calc=False),
    dict(q=f'Circle the double.{V(side(ladybird(3, 3, s=120), ladybird(2, 3, s=120), gap=30))}', a="3 and 3",
         slide="Circle the ladybug that is a double.", strand="Number: doubles", when="last week", calc=False),
]
L["student_intro"] = "In this lesson we will name 3-D shapes."
L["sheet_skip"] = ["learn", "ido", "wedo"]

# ---------- Guide D (Reception Spr B6 Step 1), keyed to problem types ----------
L["guide_src"] = "White Rose Teaching Guide (Guide D) · Reception · Spring · Block 6 · Step 1 · Recognize and name 3-D shapes"
L["guide_url"] = "https://drive.google.com/file/d/18U0RUtA1ARVPnUhbc8nTo8kzABWfTgHq/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>Children name solid shapes (cube, cuboid, cylinder, pyramid, cone, sphere) and say: “This shape is a ___. It has flat faces / a curved surface.”</p>
<div class="dnm"><b>Do not miss:</b> 3-D shapes are solid: you can hold them. 2-D shapes are flat.</div>
<h4>Key model</h4><p>Real solid shapes to hold, roll and stack, plus everyday objects (a ball, a box, a tube).</p>
<h4>Avoid</h4><p>Counting faces, edges or vertices. Nets. 2-D names for solids (“circle” for a sphere).</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>2 boxes: box 1 is easier (what comes next), box 2 is harder (find the double). Read each one aloud; children point first, then circle.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Which one rolls (flat or round).</li><li>Name a 2-D shape: the circle.</li></ul>
<div class="dnm"><b>Gate:</b> if a child cannot tell flat from round, run their finger over a flat face, then a curved surface, before naming shapes.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>solid</b> = you can hold it</li><li><b>flat face</b> = a flat side (rub it)</li><li><b>curved surface</b> = a round part (it rolls)</li></ul>
<h4>Teacher words</h4><ul><li>“What is this shape? How do you know?”</li><li>“Does it have flat faces or a curved surface?”</li><li>“Does it roll? Does it stack?”</li></ul>
<h4>Resources</h4><p>A set of real 3-D shapes (cube, cuboid, cylinder, cone, sphere, pyramid), everyday objects (ball, cereal box, chip tube, party hat), 2 hoops, a feely bag; books Circle! Sphere! and Changes, Changes.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Hold a cube: name it, rub the flat faces.</li><li>Hold a cuboid and a box: flat faces, longer.</li></ol>
<h4>Watch for</h4><ul><li><b>Calls a cube a “square”:</b> “A square is flat. This is solid: a cube.”</li></ul>""",
    "We Do": """<h4>Whole-class activities</h4><p>Sphere, cylinder, cone and pyramid: hold, rub, roll or stack, name; then sort into spheres and cubes.</p>
<h4>Watch for</h4><ul><li><b>Calls a sphere a “circle”:</b> “A circle is flat. This is a sphere.”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Read each prompt aloud and point to the pictures. Real solids on the tables to hold. Check every child's first ★ within 2 minutes.</p>
<h4>Skip if overloaded</h4><p>Protect: name cube, sphere and cylinder, and say flat or curved. Leave pyramid and cone names and the matching (★★★) for later.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes, real shapes)</h4><ul><li>“Point to the sphere. Does it roll or stack?” (it rolls: a curved surface)</li><li>If time: “Point to the cube. How do you know?” (flat faces, it stacks)</li></ul>
<h4>Show call</h4><p>Hold up a cereal box. “Which 3-D shape is the same as this? How do you know?”</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and the check. Page 2: You Do from ★, and the exit ticket with the teacher. Learn, I Do and We Do are on the slides only.</p>
<h4>Sentence stems</h4><p>“This shape is a ___.” “It has flat faces.” “It has a curved surface.” “It is the same / different because ___.”</p>
<h4>Resources</h4><p>WRM Reception Spring Block 6 Step 1 slides and adult-led ideas (real solids, everyday objects, sorting, Circle! Sphere!), redrawn.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 2 skills from before.", point="Warm-up is review, not new learning: patterns (last term) and doubles (last week).",
                      tier2="Read each box aloud. Let children point before they circle. Help: say the pattern aloud together; count the spots on each wing.")
for p, g in zip(L["prereq"], [
    _gd(intro="In this problem we find the one that rolls.",
        steps=["Look at the box and the ball.", "Which is round all over?", "Circle the ball."],
        tools=[{"k": "shapes3d", "shapes": ["sphere", "cuboid"]}],
        point="Round things roll. A box has flat faces, so it slides but does not roll.", say="“Which one rolls? Why?”", ell="Show rolling with your hand.",
        tier2="Roll a real ball and push a real box.",
        watch="Circling the box. Response: “Can a box roll? Try it.”"),
    _gd(intro="In this problem we find the circle.",
        steps=["Look at each flat shape.", "Find the round one.", "Circle the circle."],
        tools=[{"k": "shapes2d", "shapes": ["square", "circle", "triangle"]}],
        point="A circle is round with no corners. Trace it to check.", say="“Point to the circle.”", ell="Draw a circle in the air.",
        tier2="Trace each shape with a finger.",
        watch="Circling the square. Response: “A circle has no corners.”",
        stuck="Gate: if a child cannot tell flat from round, rub a flat face, then a curved surface."),
]): p["guide"] = g
L["learn_guide"] = _gd(intro="In this part we learn 3 words: solid, flat face, curved surface.", point="3-D shapes are solid: we can hold them.",
                       ell="Pre-teach 3 words: solid (hold it up), flat face (rub it with a flat hand), curved surface (roll it).",
                       student="“This shape is a ___. It has flat faces / a curved surface.” Rehearse: choral, partner, on your own.",
                       tier2="Every child holds a real shape while they hear its name.")
for p, g in zip(L["ido"], [
    _gd(intro="In this problem we name the cube.",
        steps=["Hold the cube.", "Rub each face: flat.", "Put it down: it stacks.", "Say: “This shape is a cube.”"],
        tools=[{"k": "shapes3d", "shape": "cube", "show": ["faces"]}],
        point="A cube has flat faces that are all squares, so it stacks.", say="“What is this shape? How do you know?”", student="“This shape is a cube. It has flat faces.”",
        ell="Frame: “This shape is a ___.”", tier2="Hold a real cube; build a tower of 2.",
        watch="Calling it a square. Response: “A square is flat. This is solid: a cube.”"),
    _gd(intro="In this problem we name the cuboid.",
        steps=["Hold the cuboid and a box.", "Rub the faces: flat.", "It is longer than a cube.", "Say: “This shape is a cuboid.”"],
        tools=[{"k": "shapes3d", "shapes": ["cuboid", "cube"]}],
        point="A cuboid is like a box: flat faces, like the cube, but some faces are longer.", say="“Is it the same as the cube? What is different?”", student="“This shape is a cuboid. It has flat faces.”",
        ell="Point to a box in the room: “cuboid”.", tier2="Put a cube and a cuboid side by side.",
        watch="Calling it a rectangle. Response: “A rectangle is flat. This is a cuboid.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="In this problem we name the sphere.",
        steps=["Hold the ball.", "Is it flat anywhere? No.", "It rolls: a curved surface.", "Say: “This shape is a sphere.”"],
        tools=[{"k": "shapes3d", "shape": "sphere"}],
        point="A sphere is curved all over, with no flat face, so it rolls every way.", say="“Does it have flat faces or a curved surface?”", student="“This shape is a sphere. It has a curved surface.”",
        ell="Roll a ball: “curved”.", tier2="Feel a real ball all over.",
        watch="Calling it a circle. Response: “A circle is flat. This is a sphere.”"),
    _gd(intro="In this problem we name the cylinder.",
        steps=["Rub the ends: flat faces.", "Rub the side: a curved surface.", "It rolls and it stacks.", "Say: “This shape is a cylinder.”"],
        tools=[{"k": "shapes3d", "shape": "cylinder", "show": ["faces"]}],
        point="A cylinder has 2 flat faces and a curved surface. The curve rolls; a flat face stacks.", say="“Does it roll? Does it stack?”",
        student="“This shape is a cylinder. It has flat faces and a curved surface.”",
        ell="Frame: “It has ___.”", tier2="Hold a real tube; roll it, then stand it up.",
        watch="Saying it only rolls. Response: “Stand it up. Does it stack too?”"),
    _gd(intro="In this problem we name the cone.",
        steps=["Rub the bottom: 1 flat face.", "Rub the side: a curved surface.", "Point to the tip.", "Say: “This shape is a cone.”"],
        tools=[{"k": "shapes3d", "shape": "cone"}],
        point="A cone has 1 flat face, a curved surface and a point. It is solid, so we can hold it.", say="“What is this shape? How do you know?”",
        student="“This shape is a cone. It has a flat face and a curved surface.”",
        ell="Show a party hat: “cone”.", tier2="Hold a real cone.",
        watch="Calling it a triangle. Response: “A triangle is flat. This is solid: a cone.”"),
    _gd(intro="In this problem we name the pyramid.",
        steps=["Point to the top: a point.", "Rub the faces: flat.", "Say: “This shape is a pyramid.”", "Sort shapes: spheres and cubes."],
        tools=[{"k": "shapes3d", "shapes": ["square pyramid", "cone"]}],
        point="A pyramid has only flat faces and a point at the top. A cone has a curved surface.", say="“How is it different from the cone?”",
        student="“This shape is a pyramid. It has flat faces.”",
        ell="Make a point with your hands: “pyramid”.", tier2="Hold a real pyramid and a cone.",
        watch="Mixing up pyramid and cone. Response: “Rub it. All flat? Pyramid.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem we find the cylinder.",
        steps=["Look at each shape.", "Find 2 flat faces and a curved surface.", "Circle the cylinder."],
        tools=[{"k": "shapes3d", "shapes": ["cube", "cylinder", "cone"]}],
        point="A cylinder has 2 flat faces and a curved surface, like a tube. A cone has a point.", ell="Frame: “This shape is a cylinder.”", tier2="Hold a real tube.",
        tell="“A cylinder is like a tube.”",
        watch="Circling the cone. Response: “Does a cylinder have a point? Rub the top.”"),
    _gd(intro="In this problem we find the cube.",
        steps=["Look at each shape.", "Find the one with flat faces, like a box.", "Circle the cube."],
        tools=[{"k": "shapes3d", "shapes": ["cylinder", "square pyramid", "cube"]}],
        point="A cube has flat square faces and no point, so it stacks.", ell="Frame: “This shape is a cube.”", tier2="Hold a real cube.",
        tell="“A cube has flat faces. It stacks.”",
        watch="Circling the pyramid. Response: “Does a cube have a point?”"),
    _gd(intro="In this problem we find the shapes that roll.",
        steps=["Look at each shape.", "Find a curved surface.", "Circle the sphere.", "Circle the cylinder."],
        tools=[{"k": "shapes3d", "shapes": ["sphere", "cube", "cuboid", "cylinder"]}],
        point="★★ A curved surface rolls. The sphere and the cylinder both have one.", ell="Frame: “It rolls. It has a curved surface.”", tier2="Try to roll real shapes.",
        tell="“There are 2 shapes that roll.”",
        watch="Circling only the sphere. Response: “Can a cylinder roll? Try it.”"),
    _gd(intro="In this problem we match things to their shapes.",
        steps=["Look at the can: a cylinder.", "Join the can to the cylinder.", "Join the ball to the sphere.", "Join the box to the cuboid."],
        tools=[{"k": "shapes3d", "shapes": ["cylinder", "sphere", "cuboid"]}],
        point="★★★ Everyday objects are 3-D shapes. Look at the faces: flat or curved, and a point?", ell="Frame: “The ___ is a ___.”", tier2="Match real objects to real solids first.",
        tell="“Join each thing to the shape that is the same.”",
        watch="Joining the box to the sphere. Response: “Does a box roll?”", reveals="Links everyday objects to 3-D shape names. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="In this problem we point to the sphere.",
        steps=["Look at the shapes.", "Point to the sphere.", "Say: “It rolls. It has a curved surface.”"],
        tools=[{"k": "shapes3d", "shapes": ["cube", "cylinder", "sphere", "cone"]}],
        point="Recognize a named solid; flat or curved.",
        reveals="Points to the sphere and says it rolls. Note who points to the cylinder or says “circle”.",
        ell="Forced choice: “Roll or stack?”", tier2="Allow real shapes to hold.",
        watch="Pointing to the cylinder. Note it; do not correct during the exit ticket."),
]): p["guide"] = g

# ---------- 4-box warm-up, 2x2, easy to hard (Tim, 24 Nov: PK uses 4 boxes like other grades) ----------
from defs import _pk_w4 as w
_E = L["warm4"]
w.w4(L, [w.nextnum([7, 8, 9]), w.full("cup", "empty", when="last term"), _E[0], _E[1]])
