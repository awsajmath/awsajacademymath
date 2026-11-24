"""PK4 · Use 3-D shapes for tasks (Spring Block 6, Step 3).
Sources: WRM Reception Spring Block 6 (Explore 3-D shape) Step 3: the teaching slides (a sphere, cone and cylinder all
have curved surfaces; a cube, cuboid and pyramid all have flat faces; is the sphere good for stacking? it rolls; which
shape is best for the bottom of the tower: "I have chosen this shape because it has a flat top and bottom"), the step
page (notes and guidance, key questions, sentence stems, adult-led activities: a ramp to test which shapes roll, stacking,
Rapunzel's tower, an obstacle course) and its Guide D teaching guide. All pictures are redrawn."""
from lessons import _gd
from defs._pk_a import side, stack, frame, caption, scat
from defs._pk_b6 import solid3, row_fit, match_cols, drawbox, ramp, tower, rows_of

V = lambda s: f'<div class="vis">{s}</div>'
F = lambda s: frame(s, pad=10)


def sh(kind, col, s=110):
    return solid3(kind, s, col)


ROLL_ICON = caption(ramp([sh("sphere", "red", 80)], W=260, H=150), "rolls", fs=34)
STACK_ICON = caption(tower([sh("cube", "blue", 80), sh("cube", "green", 80)]), "stacks", fs=34)

L = dict(
    id="PK_Use_3_D_shapes_for_tasks", warm_h=30, check_h=46,
    tools=["shapes3d", "counters", "cube"],
    grade="PK4",
    title="Use 3-D shapes for tasks",
    ican="I can choose a 3-D shape for a job.",
    ccss="K.G.B.4",
    wrm="WRM Reception · Spring Block 6 · Step 3",
    warm_domains=["Number", "Shape"],
    prereq=[
        dict(q=f'Circle the cone.{V(row_fit([sh("cube", "yellow"), sh("cone", "green"), sh("sphere", "red")], cw=100, ch=100, gap=34))}', a="the cone (in the middle)", slide="Circle the cone."),
        dict(q=f'Circle the shape with only flat faces.{V(row_fit([sh("cylinder", "purple"), sh("cuboid", "orange")], cw=110, ch=100, gap=50))}', a="the cuboid", slide="Circle the shape with only flat faces."),
    ],
    intro=dict(
        vocab=[("roll", "move round and round"), ("stack", "put one on top of another"), ("flat face", "a flat side")],
        svg=side(ROLL_ICON, STACK_ICON, gap=70),
        rule="A curved surface rolls. Flat faces stack.",
        stem="I have chosen this shape because ___.",
    ),
    ido=[
        dict(prompt="Compare the shapes.", svg=row_fit([sh("sphere", "red", 200), sh("cone", "green", 200), sh("cylinder", "purple", 200)], cw=200, ch=200, gap=60),
             a="“All these shapes have curved surfaces.”",
             notes="Hold up a real sphere, cone and cylinder. Children rub each one: 'curved'. ASK: 'What is the same?' "
                   "SAY: 'All these shapes have curved surfaces.' Roll each one on the carpet."),
        dict(prompt="Compare the shapes.", svg=row_fit([sh("cube", "yellow", 200), sh("cuboid", "blue", 200), sh("pyramid", "pink", 200)], cw=200, ch=200, gap=60),
             a="“All these shapes have flat faces.”",
             notes="Hold up a real cube, cuboid and pyramid. Children rub each face: 'flat'. SAY: 'All these shapes have flat faces.' "
                   "Try to roll them: they slide or stay."),
    ],
    wedo=[
        dict(prompt="Find the shapes that roll.", svg=ramp([sh("sphere", "red", 100), sh("cube", "yellow", 100)], W=560, H=300),
             a="the sphere rolls (curved surface); the cube stays or slides (flat faces)",
             notes="Set up a ramp. A child lets go of a sphere, then a cube, then a cylinder lying down. ASK: 'Which ones rolled? What is the same about them?' "
                   "Put them in 2 piles: 'rolls' and 'does not roll'."),
        dict(prompt="Explain: can the sphere stack?", svg=tower([sh("cuboid", "orange", 190), sh("cube", "yellow", 130), sh("sphere", "red", 100)]),
             a="No. The sphere rolls off: it has a curved surface.",
             notes="Build the tower: cuboid, cube, then try a sphere on top. ASK: 'What happens?' (it rolls off) "
                   "SAY: 'The sphere rolls. It is not good for stacking.' Try a cube on top instead: it stays."),
        dict(prompt="Find the best shape for the bottom.", svg=row_fit([sh("cuboid", "orange", 150), sh("cylinder", "purple", 150), sh("pyramid", "pink", 150), sh("sphere", "red", 150)], cw=150, ch=150, gap=40),
             a="the cuboid. “I have chosen this shape because it has a flat top and bottom.”",
             notes="Read Rapunzel. ASK: 'Which shape goes at the bottom of Rapunzel's tower?' Children test each real shape. "
                   "Model: 'I have chosen the cuboid because it has a flat top and a flat bottom.'"),
        dict(prompt="Find the best shape for the top.", svg=side(tower([sh("cuboid", "orange", 170), sh("cube", "yellow", 120), sh("cube", "blue", 120)]),
                                                                              row_fit([sh("cone", "green", 120), sh("sphere", "red", 120)], cw=120, ch=120, gap=40), gap=70),
             a="the cone: its flat face sits on the tower and it makes a pointed roof",
             notes="ASK: 'Rapunzel's tower needs a roof. Which shape?' Children try a cone and a sphere on top. "
                   "SAY: 'The cone has a flat face at the bottom, so it sits. The sphere rolls off.' Children say: 'I have chosen the cone because ___.'"),
    ],
    youdo=[
        dict(stars=1, prompt="Circle the shape that will roll down the ramp.", svg=stack(ramp([], W=300, H=140), row_fit([sh("pyramid", "pink"), sh("cylinder", "purple")], cw=100, ch=100, gap=60), gap=16),
             a="the cylinder (lying down, it rolls on its curved surface)"),
        dict(stars=1, prompt="Circle the best shape for a ball game.", svg=row_fit([sh("cube", "blue", 130), sh("pyramid", "pink", 130), sh("sphere", "red", 130)], cw=110, ch=110, gap=30),
             a="the sphere (it rolls every way)"),
        dict(stars=2, prompt="Match each shape to roll or stack.", svg=match_cols([sh("sphere", "red", 120), sh("cube", "yellow", 120), sh("cuboid", "blue", 120)],
                                                                                         [ROLL_ICON, STACK_ICON], cw=120, ch=110, gap=90, rw=200),
             a="sphere to rolls; cube and cuboid to stacks"),
        dict(stars=3, prompt="Draw a tower. Choose shapes that stack.", svg=drawbox(400, 440),
             a="a tower of cubes or cuboids (a cone or pyramid only on top)"),
    ],
    exit=[
        dict(wide=True, prompt="Find a shape for a tower. Explain: “I chose it because ___.”",
             svg=row_fit([sh("sphere", "red", 130), sh("cube", "yellow", 130), sh("cone", "green", 130), sh("cuboid", "blue", 130)], cw=120, ch=120, gap=40), work="",
             a="the cube or the cuboid: “because it has flat faces”"),
    ],
)
L["warm4"] = [
    dict(q=f'Circle the group with <b>more</b> fish.{V(side(F(rows_of([3, 3], "fish", s=44, gap=10)), F(rows_of([3, 3, 3], "fish", s=44, gap=10)), gap=30))}', a="the group of 9",
         slide="Circle the group with more.", strand="Number", when="last month", calc=False),
    dict(q=f'Circle the cylinder.{V(row_fit([sh("cube", "yellow"), sh("cylinder", "purple"), sh("sphere", "red")], cw=90, ch=90, gap=30))}', a="the cylinder",
         slide="Circle the cylinder.", strand="Shape: 3-D", when="last week", calc=False),
]
L["student_intro"] = "In this lesson we will find shapes that roll or stack."
L["sheet_skip"] = ["learn", "ido", "wedo"]

# ---------- Guide D (Reception Spr B6 Step 3), keyed to problem types ----------
L["guide_src"] = "White Rose Teaching Guide (Guide D) · Reception · Spring · Block 6 · Step 3 · Use 3-D shapes for tasks"
L["guide_url"] = "https://drive.google.com/file/d/1EsAB2RoGyFPtKInwIG9gPA3C9SRY-f0r/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>A 3-D shape's faces decide the job it is good for: flat faces stack, curved surfaces roll. Children say: “I have chosen this shape because ___.”</p>
<div class="dnm"><b>Do not miss:</b> test it with real shapes: roll it, stack it, then choose.</div>
<h4>Key model</h4><p>Real 3-D solids tested on a ramp (roll) and in a tower (stack).</p>
<h4>Avoid</h4><p>Deciding from pictures only. Choosing by color or size.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>2 boxes: box 1 is easier (the group with more), box 2 is harder (name the cylinder). Read each one aloud; children point first, then circle.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Name a 3-D shape: the cone.</li><li>Flat faces or a curved surface.</li></ul>
<div class="dnm"><b>Gate:</b> if a child cannot tell a flat face from a curved surface, rub each one again before testing shapes.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>roll</b> = move round and round (roll your arms)</li><li><b>stack</b> = put one on top of another</li><li><b>flat face</b> = a flat side</li></ul>
<h4>Teacher words</h4><ul><li>“Does your shape roll or stack? Try it.”</li><li>“What is the same about the shapes that roll?”</li><li>“Which shape have you chosen and why?”</li></ul>
<h4>Resources</h4><p>Real 3-D shapes, a ramp (a board on a box), building blocks, 2 hoops (rolls / stacks), the story Rapunzel.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Sphere, cone, cylinder: all have curved surfaces.</li><li>Cube, cuboid, pyramid: all have flat faces.</li></ol>
<h4>Watch for</h4><ul><li><b>“A sphere can stack”:</b> “Try it. What happens?”</li></ul>""",
    "We Do": """<h4>Whole-class activities</h4><p>The ramp test; is the sphere good for stacking; the bottom and the top of Rapunzel's tower.</p>
<h4>Watch for</h4><ul><li><b>Choosing by color or size:</b> “Does it have a flat face? Try it.”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Read each prompt aloud and point to the pictures. Real shapes and a ramp on the tables to test. Check every child's first ★ within 2 minutes.</p>
<h4>Skip if overloaded</h4><p>Protect: roll or stack, and why. Ask “Roll or stack?” before “Why did you choose it?”. Leave the drawing (★★★) for later.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes, show me or do it)</h4><ul><li>“Pick a shape to build a tower. I chose it because ___.” (a cube or cuboid: flat faces)</li><li>If time: “Pick a shape that rolls. Why?” (a sphere: a curved surface)</li></ul>
<h4>Show call</h4><p>Show a tower with a sphere at the bottom. “Will it work? What would you change? Why?”</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and the check. Page 2: You Do from ★, and the exit ticket with the teacher. Learn, I Do and We Do are on the slides only.</p>
<h4>Sentence stems</h4><p>“I have chosen this shape because ___.” “This shape has ___.” “It rolls / It stacks.”</p>
<h4>Resources</h4><p>WRM Reception Spring Block 6 Step 3 slides and adult-led ideas (a ramp, stacking, Rapunzel's tower, an obstacle course), redrawn.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 2 skills from before.", point="Warm-up is review, not new learning: comparing numbers (last month) and 3-D shape names (last week).",
                      tier2="Read each box aloud. Let children point before they circle. Help: match the fish 1 to 1; hold a real cylinder.")
for p, g in zip(L["prereq"], [
    _gd(intro="In this problem we find the cone.",
        steps=["Look at the 3 shapes.", "Find the one with a point and a round bottom.", "Circle the cone."],
        tools=[{"k": "shapes3d", "shapes": ["cube", "cone", "sphere"]}],
        point="A cone has a flat face, a curved surface and a point.", say="“What is this shape called? How do you know?”", ell="Frame: “This shape is a cone.”",
        tier2="Hold a real cone.",
        watch="Circling the sphere. Response: “Does a cone have a point?”"),
    _gd(intro="In this problem we find the shape with only flat faces.",
        steps=["Look at each shape.", "Is any part curved?", "Circle the cuboid: all flat."],
        tools=[{"k": "shapes3d", "shapes": ["cylinder", "cuboid"]}],
        point="Rub the shape: a flat face feels flat, a curved surface bends round.", say="“Show me a flat face. Show me a curved surface.”", ell="Forced choice: “Flat or curved?”",
        tier2="Rub a real cylinder and a real box.",
        watch="Circling the cylinder. Response: “Rub the side. Is it flat?”",
        stuck="Gate: if a child cannot tell flat from curved, rub each surface again before testing."),
]): p["guide"] = g
L["learn_guide"] = _gd(intro="In this part we learn 3 words: roll, stack, flat face.", point="A curved surface rolls. Flat faces stack.",
                       ell="Pre-teach 3 words: roll (roll your arms), stack (one fist on top of the other), flat face (a flat hand).",
                       student="“I have chosen this shape because ___.” Rehearse: choral, partner, on your own.",
                       tier2="Keep a “rolls” pile and a “stacks” pile on the table all lesson.")
for p, g in zip(L["ido"], [
    _gd(intro="In this problem we look at shapes with curved surfaces.",
        steps=["Rub the sphere, cone and cylinder.", "Each has a curved part.", "Roll each one.", "Say: “All these shapes have curved surfaces.”"],
        tools=[{"k": "shapes3d", "shapes": ["sphere", "cone", "cylinder"]}],
        point="A sphere, a cone and a cylinder have curved surfaces, so they can roll.", say="“What is the same? How do you know?”", student="“All these shapes have curved surfaces.”",
        ell="Run a hand round the curve: “curved”.", tier2="Hold each real shape.",
        watch="Saying the cone is flat. Response: “Rub the side. Is it flat or curved?”"),
    _gd(intro="In this problem we look at shapes with flat faces.",
        steps=["Rub the cube, cuboid and pyramid.", "Every face is flat.", "Try to roll them: they do not.", "Say: “All these shapes have flat faces.”"],
        tools=[{"k": "shapes3d", "shapes": ["cube", "cuboid", "square pyramid"]}],
        point="A cube, a cuboid and a pyramid have only flat faces, so they do not roll.", say="“Can it roll? Why not?”", student="“All these shapes have flat faces.”",
        ell="Flat hand on each face: “flat”.", tier2="Try to roll a real cube.",
        watch="Saying the pyramid rolls. Response: “Try it. Does it roll?”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="In this problem we test shapes on a ramp.",
        steps=["Let go of the sphere: it rolls.", "Let go of the cube: it stays.", "Sort: rolls, does not roll.", "Say why: curved or flat."],
        tools=[{"k": "shapes3d", "shapes": ["sphere", "cube"]}],
        point="A curved surface rolls. Size does not matter; the faces do.", say="“Which ones rolled? What is the same about them?”", student="“The sphere rolls because it has a curved surface.”",
        ell="Forced choice: “Roll or stack?”", tier2="Each child tests one real shape on the ramp.",
        watch="Thinking a big cube will roll. Response: “Try it. Size does not matter: look at the faces.”"),
    _gd(intro="In this problem we test a sphere on a tower.",
        steps=["Build: cuboid, then cube.", "Put the sphere on top.", "It rolls off.", "Say: “The sphere is not good for stacking.”"],
        tools=[{"k": "shapes3d", "shapes": ["cuboid", "cube", "sphere"]}],
        point="A sphere is curved all over, so a block on it rolls off. It does not stack.", say="“What happens? Why?”", student="“The sphere rolls off. It has a curved surface.”",
        ell="Frame: “It rolls because ___.”", tier2="Let the child try it with real blocks.",
        watch="Saying it will stay. Response: “Let's try. What happened?”"),
    _gd(intro="In this problem we choose a shape for the bottom of a tower.",
        steps=["Look at each shape.", "Which has a flat top and bottom?", "Test it: the cuboid.", "Say: “I have chosen this shape because ___.”"],
        tools=[{"k": "shapes3d", "shapes": ["cuboid", "cylinder", "square pyramid", "sphere"]}],
        point="The bottom block needs a flat top and bottom, so others can sit on it.", say="“Which shape have you chosen and why?”",
        student="“I have chosen the cuboid because it has a flat top and bottom.”",
        ell="Frame: “I have chosen ___ because ___.”", tier2="Test each real shape as the bottom block.",
        watch="Choosing the pyramid. Response: “Can we put a block on its point?”"),
    _gd(intro="In this problem we choose a roof for the tower.",
        steps=["Try the cone on top.", "Its flat face sits on the tower.", "Try the sphere: it rolls off.", "Say: “I have chosen the cone because ___.”"],
        tools=[{"k": "shapes3d", "shapes": ["cone", "sphere"]}],
        point="A cone sits on its flat face and its point makes a roof.", say="“Which shape is best for the top? Why?”",
        student="“I have chosen the cone because its flat face sits on the tower.”",
        ell="Frame: “It sits because it has a flat face.”", tier2="Try both real shapes on a block tower.",
        watch="Choosing the sphere for the roof. Response: “Try it. Does it stay?”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem we find the shape that rolls.",
        steps=["Look at the pyramid and the cylinder.", "Which has a curved surface?", "Circle the cylinder."],
        tools=[{"k": "shapes3d", "shapes": ["square pyramid", "cylinder"]}],
        point="Look for a curved surface: it rolls. A pyramid has only flat faces, so it slides or stays.", ell="Frame: “The cylinder rolls.”", tier2="Roll real shapes down a ramp first.",
        tell="“Look for a curved surface.”",
        watch="Circling the pyramid. Response: “Can a pyramid roll? Try it.”"),
    _gd(intro="In this problem we choose a shape for a ball game.",
        steps=["Look at each shape.", "Which one rolls every way?", "Circle the sphere."],
        tools=[{"k": "shapes3d", "shapes": ["cube", "square pyramid", "sphere"]}],
        point="A ball game needs a shape that rolls every way. A sphere is curved all over, so it rolls every way.", ell="Frame: “I have chosen the sphere because it rolls.”", tier2="Roll real shapes first.",
        tell="“A ball game needs a shape that rolls.”",
        watch="Circling the cube. Response: “Can we roll a cube to a friend?”"),
    _gd(intro="In this problem we sort shapes: roll or stack.",
        steps=["Sphere: curved, it rolls. Join it.", "Cube: flat, it stacks. Join it.", "Cuboid: flat, it stacks. Join it."],
        tools=[{"k": "shapes3d", "shapes": ["sphere", "cube", "cuboid"]}],
        point="★★ Sort by what a shape can do: curved rolls, flat stacks.", ell="Frame: “The ___ rolls / stacks.”", tier2="Sort real shapes into 2 hoops first.",
        tell="“Flat faces stack. 2 shapes join to stacks.”",
        watch="Joining the cuboid to rolls. Response: “Is any part curved?”"),
    _gd(intro="In this problem we draw a tower.",
        steps=["Draw a big flat shape at the bottom.", "Draw shapes with flat faces on top.", "A cone or pyramid can go at the very top."],
        tools=[{"k": "shapes3d", "shapes": ["cube", "cuboid", "cone"]}],
        point="★★★ A tower needs flat faces at the bottom, so each shape sits on the one below.", ell="Frame: “I chose ___ because it has flat faces.”",
        tier2="Build the tower with blocks first, then draw it.",
        tell="“Use shapes that stack.”",
        watch="Drawing a sphere at the bottom. Response: “Will it stay? Why not?”", reveals="Chooses shapes for a purpose and explains. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="In this problem we find a shape for a tower.",
        steps=["Look at the 4 shapes.", "Pick one with flat faces.", "Say: “I chose it because it has flat faces.”"],
        tools=[{"k": "shapes3d", "shapes": ["sphere", "cube", "cone", "cuboid"]}],
        point="Choose by property and justify.",
        reveals="Chooses a cube or cuboid and gives a reason (flat faces). Note who chooses by color or size.",
        ell="Frame: “I chose it because ___.”", tier2="Allow real shapes to test.",
        watch="Choosing the sphere. Note it; do not correct during the exit ticket."),
]): p["guide"] = g

# ---------- 4-box warm-up, 2x2, easy to hard (Tim, 24 Nov: PK uses 4 boxes like other grades) ----------
from defs import _pk_w4 as w
_E = L["warm4"]
w.w4(L, [w.fingers(3), w.night(when="last term"), _E[0], _E[1]])
