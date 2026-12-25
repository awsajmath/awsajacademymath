"""PK4 · Recognize and name 3-D shapes (Spring Block 6, Step 1).
Sources: WRM Reception Spring Block 6 (Explore 3-D shape) Step 1: the teaching slides (a cube, cone, cylinder, sphere,
pyramid and rectangular prism: "This shape is a ___. It has flat faces / a curved surface."; sort into spheres and cubes), the step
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
             a="“This shape is a rectangular prism. It has flat faces.”",
             notes="Hold up a real rectangular prism and a cereal box. SAY: 'This is a rectangular prism. It is like a box.' Rub the faces: 'flat faces'. "
                   "ASK: 'Is it the same as the cube?' (it is longer) All say the stem."),
    ],
    wedo=[
        dict(prompt="Find the shape name. Explain how you know.", svg=named("sphere", "red", "sphere"),
             a="“This shape is a sphere. It has a curved surface.”",
             notes="Pass around a ball. ASK: 'Is it flat anywhere?' (no) SAY: 'It has a curved surface. It rolls.' "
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
             a="can to cylinder, ball to sphere, box to rectangular prism"),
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
    "Title": """<h4>Lesson in one sentence</h4><p>Children name solid shapes (cube, rectangular prism, cylinder, pyramid, cone, sphere) and say: “This shape is a ___. It has flat faces / a curved surface.”</p>
<div class="dnm"><b>Do not miss:</b> 3-D shapes are solid: you can hold them. 2-D shapes are flat.</div>
<h4>Key model</h4><p>Real solid shapes to hold, roll and stack, plus everyday objects (a ball, a box, a tube).</p>
<h4>Avoid</h4><p>Counting faces, edges or vertices. Nets. 2-D names for solids (“circle” for a sphere).</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>2 boxes: box 1 is easier (what comes next), box 2 is harder (find the double). Read each one aloud; children point first, then circle.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Which one rolls (flat or round).</li><li>Name a 2-D shape: the circle.</li></ul>
<div class="dnm"><b>Gate:</b> if a child cannot tell flat from round, run their finger over a flat face, then a curved surface, before naming shapes.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>solid</b> = you can hold it</li><li><b>flat face</b> = a flat side (rub it)</li><li><b>curved surface</b> = a round part (it rolls)</li></ul>
<h4>Teacher words</h4><ul><li>“What is this shape? How do you know?”</li><li>“Does it have flat faces or a curved surface?”</li><li>“Does it roll? Does it stack?”</li></ul>
<h4>Resources</h4><p>A set of real 3-D shapes (cube, rectangular prism, cylinder, cone, sphere, pyramid), everyday objects (ball, cereal box, chip tube, party hat), 2 hoops, a feely bag; books Circle! Sphere! and Changes, Changes.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Hold a cube: name it, rub the flat faces.</li><li>Hold a rectangular prism and a box: flat faces, longer.</li></ol>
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
    _gd(intro="In this problem we name the rectangular prism.",
        steps=["Hold the rectangular prism and a box.", "Rub the faces: flat.", "It is longer than a cube.", "Say: “This shape is a rectangular prism.”"],
        tools=[{"k": "shapes3d", "shapes": ["cuboid", "cube"]}],
        point="A rectangular prism is like a box: flat faces, like the cube, but some faces are longer.", say="“Is it the same as the cube? What is different?”", student="“This shape is a rectangular prism. It has flat faces.”",
        ell="Point to a box in the room: “rectangular prism”.", tier2="Put a cube and a rectangular prism side by side.",
        watch="Calling it a rectangle. Response: “A rectangle is flat. This is a rectangular prism.”"),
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
        steps=["Look at the can: a cylinder.", "Join the can to the cylinder.", "Join the ball to the sphere.", "Join the box to the rectangular prism."],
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

# ---- qw7 b18 (26 Nov additions): Visual / concrete support card on every problem; warm4_guides with tools
from lessons import _gd as _gd26


def _S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _add26(L, cards):
    for sec, lst in cards.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, sup in zip(L[sec], lst):
            p["guide"] = str(p.get("guide", "")) + _gd26(support=sup)


S3 = lambda *sh, **k: {"k": "shapes3d", "shapes": list(sh), **k}
_add26(L, {
    "prereq": [
        _S(["Put a real box and a real ball on a slope.", "Let go. Which one rolls?"], ["Point to the round ball.", "Point to the flat sides of the box."],
           "“Round all over rolls. Flat sides slide.”", [S3("sphere", "cuboid")]),
        _S(["Hold a square, a circle and a triangle card.", "Run a finger around each edge.", "Find the one with no corners."], ["Trace each shape with a finger.", "The circle is round all the way."],
           "“A circle is round. It has no corners.”", [{"k": "shapes2d", "shapes": ["square", "circle", "triangle"], "show": ["vertices"]}]),
    ],
    "ido": [
        _S(["Hold a real cube or a die.", "Rub each face: flat.", "Stack 2 cubes: they stack."], ["Point to each flat face in the picture.", "Count the faces you can see: 3."],
           "“A cube has flat faces, all squares. It stacks.”", [S3("cube", show=["faces", "faces2d"])]),
        _S(["Hold a cube and a cereal box.", "Rub the faces: flat.", "Put them side by side: the box is longer."], ["Point to the long faces of the rectangular prism.", "Compare with the cube: all squares."],
           "“A rectangular prism is like a box: flat faces, and it is longer than a cube.”", [S3("cuboid", "cube", show=["faces"])]),
    ],
    "wedo": [
        _S(["Pass around a ball.", "Feel all over: no flat part.", "Roll it."], ["Trace the round edge of the sphere picture.", "No corners, no flat faces."],
           "“A sphere has a curved surface all over. It rolls.”", [S3("sphere")]),
        _S(["Hold a tube or a can.", "Rub the 2 ends: flat. Rub the side: curved.", "Roll it, then stand it up."], ["Point to the 2 flat ends.", "Trace the curved side."],
           "“A cylinder has 2 flat faces and a curved surface. It rolls and it stacks.”", [S3("cylinder", show=["faces", "faces2d"])]),
        _S(["Hold a party hat or a cone.", "Rub the bottom: 1 flat face.", "Touch the tip."], ["Point to the flat circle at the bottom.", "Trace the side up to the tip."],
           "“A cone has 1 flat face, a curved surface and a tip.”", [S3("cone", show=["faces"])]),
        _S(["Hold a pyramid block.", "Rub the faces: flat.", "Touch the point at the top."], ["Point to each flat face.", "Follow the faces up to the point."],
           "“A pyramid has flat faces that meet at a point.”", [S3("square pyramid", "cone", show=["faces"])]),
    ],
    "youdo": [
        _S(["Put a cube, a can and a cone on the table.", "Find the one with 2 flat ends and a round side."], ["Point to each shape.", "Find 2 flat circle ends: the cylinder."],
           "“2 flat faces and a curved surface: a cylinder.”", [S3("cube", "cylinder", "cone")]),
        _S(["Put a can, a pyramid and a die on the table.", "Find the one with all flat square faces."], ["Point to each shape.", "Find the one like a die: the cube."],
           "“All flat faces, all squares: a cube.”", [S3("cylinder", "square pyramid", "cube")]),
        _S(["Put a ball, a die, a box and a can on a slope.", "Push each one gently.", "Which ones roll?"], ["Point to each shape.", "Find a curved surface: the sphere and the cylinder."],
           "“A curved surface can roll.”", [S3("sphere", "cube", "cuboid", "cylinder")]),
        _S(["Hold a real can, ball and box.", "Put each next to the block that has the same shape."], ["Point to the can, then the cylinder.", "Draw a line from each thing to its shape."],
           "“A can is a cylinder. A ball is a sphere. A box is a rectangular prism.”", [S3("cylinder", "sphere", "cuboid")]),
    ],
    "exit": [
        _S(["Put a die, a can, a ball and a cone on the table.", "Roll each one.", "Find the one that rolls every way: the ball."], ["Point to each shape.", "Find the one round all over."],
           "“A sphere has a curved surface, so it rolls.”", [S3("cube", "cylinder", "sphere", "cone")]),
    ],
})

L["warm4_guides"] = [
    _gd26(intro="In this box we find the next number.", steps=["Say 7, 8, 9.", "Say the next number.", "Write or say 10."],
          point="Counting goes up by 1 each time. After 9 comes 10.", ell="Frame: “After 9 comes 10.”", tier2="Step along a floor number track.",
          watch="Saying 8. Response: “Count on: 7, 8, 9, ...?”", tools=[{"k": "numbertrack", "from": 7, "to": 10, "hide": [10]}],
          support=_S(["Show 9 fingers.", "Put up 1 more: 10."], ["Point to 7, 8, 9 on the track.", "Step 1 box along: 10."],
                     "“The next number is 1 more: 10.”", [{"k": "numbertrack", "from": 7, "to": 10, "hide": [10], "marker": 9}, {"k": "fingers", "n": 9}])),
    _gd26(intro="In this box we find the empty cup.", steps=["Look at the 2 cups.", "Find the one with nothing in it.", "Circle it."],
          point="Empty means nothing is inside.", ell="Frame: “This cup is empty.”", tier2="Pour water out of a real cup.",
          watch="Circling the full cup. Response: “Is there water in it?”", tools=[{"k": "jug", "scale": False, "jugs": [1, 0]}],
          support=_S(["Fill one cup with water. Leave one empty.", "Look inside each cup."], ["Point to the water line in each cup.", "No water: empty."],
                     "“Empty means nothing inside.”", [{"k": "jug", "scale": False, "jugs": [1, 0]}])),
    _gd26(intro="In this box we find what comes next.", steps=["Say: apple, banana, apple, banana.", "Say what comes next.", "Circle the apple."],
          point="Apple, banana repeats. After banana comes apple.", ell="Frame: “Apple comes next.”", tier2="Lay real fruit or picture cards in a row.",
          watch="Circling the banana. Response: “Say it with me: apple, banana, apple, banana, ...?”",
          tools=[{"k": "patternmaker", "pattern": "AB", "items": "objects", "repeats": 2, "blanks": 1}],
          support=_S(["Lay apple, banana, apple, banana cards.", "Say each one. Put the next card."], ["Point to each fruit and say it.", "Clap on apple, tap on banana."],
                     "“Apple, banana repeats. Next is apple.”", [{"k": "patternmaker", "pattern": "AB", "items": "objects", "repeats": 2, "blanks": 1}])),
    _gd26(intro="In this box we find the double.", steps=["Count the spots on each side of each ladybug.", "Find the same on both sides.", "Circle 3 and 3."],
          point="A double has the same number on both sides.", ell="Frame: “3 and 3 is a double.”", tier2="Put counters on the spots and compare.",
          watch="Circling 2 and 3. Response: “Are both sides the same?”", tools=[{"k": "dotcards", "n": 6, "layout": "domino", "parts": [3, 3]}],
          support=_S(["Put 3 counters on each wing.", "Match them in pairs: the same."], ["Point to each side.", "Count: 3 and 3. Same."],
                     "“Same on both sides is a double.”", [{"k": "dotcards", "n": 6, "layout": "domino", "parts": [3, 3]}, {"k": "dice", "n": 2, "values": [3, 3]}])),
]


# ---- best tools (Tim, 27 Nov; handoff/team/BESTTOOLS.md): 2-3 ranked tools per problem, then the support card's
# concrete and visual tools. 3-D shapes: shapes3d (built: turn it, tap the flat faces and the curved surface), its flat
# faces drawn as 2-D shapes, and nets (planned: unfold the box to see every face).
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
import defs._bestpkb as bt  # noqa: E402
o = lambda s, i, j=0, **k: bt.own(L, s, i, j, **k)
S3 = bt.S3
F = lambda *s: S3(*s, show=["faces2d"])
RS = lambda roll, stack: bt.VE(["rolls"], roll + stack)
_sb(L, {
    "warm": [[o("warm", 0), bt.NC(7, 10, hide=[10])], [o("warm", 1), bt.JG(1, 0.5, 0)],
             [o("warm", 2), bt.AP("AB", 2, 1), bt.PM("AB", "colors", 2, 1)], [o("warm", 3), bt.CU(3, 3), bt.DI(3, 3)]],
    "prereq": [[o("prereq", 0), RS(["ball"], ["box"])], [o("prereq", 1, show=["sides", "vertices"]), S3("cylinder", show=["faces2d"])]],
    "ido": [[S3("cube", show=["faces"]), F("cube"), bt.NETS("cube")], [o("ido", 0), F("cuboid", "cube"), bt.NETS("cuboid")]],
    "wedo": [[S3("sphere", "cube"), RS(["sphere"], ["cube"])], [S3("cylinder", show=["faces"]), F("cylinder")],
             [S3("cone", show=["faces"]), F("cone")], [o("wedo", 3), F("square pyramid", "cone"), bt.NETS("square pyramid")]],
    "youdo": [[o("youdo", 0), F("cube", "cylinder", "cone")], [o("youdo", 1), F("cylinder", "square pyramid", "cube")],
              [o("youdo", 2), RS(["sphere", "cylinder"], ["cube", "cuboid"])], [o("youdo", 3), bt.VE(["rolls", "stacks"], ["can", "ball", "box"])]],
    "exit": [[o("exit", 0), RS(["sphere", "cylinder", "cone"], ["cube"])]],
})
_sst(L, {
    "warm": [(o("warm", 0), bt.NC(7, 10, hide=[10])), (o("warm", 1), o("warm", 1)), (bt.PM("AB", "objects", 2, 1), o("warm", 2)), (bt.CU(3, 3), o("warm", 3))],
    "prereq": [(o("prereq", 0), RS(["ball"], ["box"])), (S3("cylinder", show=["faces2d"]), o("prereq", 1))],
    "ido": [(S3("cube", show=["faces"]), F("cube")), (o("ido", 0), F("cuboid"))],
    "wedo": [(S3("sphere"), RS(["sphere"], ["cube"])), (S3("cylinder", show=["faces"]), F("cylinder")), (S3("cone", show=["faces"]), F("cone")), (o("wedo", 3), F("square pyramid"))],
    "youdo": [(o("youdo", 0), F("cube", "cylinder", "cone")), (o("youdo", 1), F("cylinder", "square pyramid", "cube")), (o("youdo", 2), RS(["sphere", "cylinder"], ["cube", "cuboid"])), (o("youdo", 3), F("cylinder", "sphere", "cuboid"))],
    "exit": [(o("exit", 0), RS(["sphere", "cylinder", "cone"], ["cube"]))],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='tap', card='number', prompt='Point to the number that comes next.', choices=[9, 10, 11], answer=10, correct_when='Points to or taps 10: 10', tool={'k': 'numbertrack', 'from': 7, 'to': 10, 'hide': [10]}),
        dict(mode='point', prompt='Point to the empty cup.', choices=['left', 'right'], answer='right', at='right', correct_when='Points to the empty cup (on the right)', tool={'k': 'jug', 'scale': False, 'jugs': [1, 0]}),
        dict(mode='tap', card='picture', prompt='Point to what comes next.', choices=['apple', 'banana'], answer='apple', correct_when='Points to or taps apple: the apple', tool={'k': 'patternmaker', 'pattern': 'AB', 'items': 'objects', 'repeats': 2, 'blanks': 1}),
        dict(mode='point', prompt='Point to the ladybug that is a double.', correct_when='Points to 3 and 3', tool={'k': 'dotcards', 'n': 6, 'layout': 'domino', 'parts': [3, 3]}),
    ],
    "prereq": [
        dict(mode='point', prompt='Point to the one that rolls.', correct_when='Points to the ball', tool={'k': 'shapes3d', 'shapes': ['sphere', 'cuboid']}),
        dict(mode='point', prompt='Point to the circle.', choices=['left', 'middle', 'right'], answer='middle', at='middle', correct_when='Points to the circle (in the middle)', tool={'k': 'shapes2d', 'shapes': ['square', 'circle', 'triangle'], 'show': ['sides', 'vertices']}),
    ],
    "ido": [
        dict(mode='say', prompt='Point to the shape name and tell me how you know.', frame='This shape is a cube. It has flat ___.', correct_when='Says it (or points while the adult says it): “This shape is a cube. It has flat faces.”', tool={'k': 'shapes3d', 'shapes': ['cube'], 'show': ['faces']}),
        dict(mode='say', prompt='Point to the shape name and tell me how you know.', frame='This shape is a rectangular prism. It has flat ___.', correct_when='Says it (or points while the adult says it): “This shape is a rectangular prism. It has flat faces.”', tool={'k': 'shapes3d', 'shape': 'cube', 'show': ['faces']}),
    ],
    "wedo": [
        dict(mode='say', prompt='Point to the shape name and tell me how you know.', frame='This shape is a sphere. It has a curved ___.', correct_when='Says it (or points while the adult says it): “This shape is a sphere. It has a curved surface.”', tool={'k': 'shapes3d', 'shapes': ['sphere', 'cube']}),
        dict(mode='say', prompt='Point to the shape name and tell me how you know.', frame='This shape is a cylinder. It has flat faces and a curved ___.', correct_when='Says it (or points while the adult says it): “This shape is a cylinder. It has flat faces and a curved surface.”', tool={'k': 'shapes3d', 'shapes': ['cylinder'], 'show': ['faces']}),
        dict(mode='say', prompt='Point to the shape name and tell me how you know.', frame='This shape is a cone. It has a flat face and a curved ___.', correct_when='Says it (or points while the adult says it): “This shape is a cone. It has a flat face and a curved surface.”', tool={'k': 'shapes3d', 'shapes': ['cone'], 'show': ['faces']}),
        dict(mode='say', prompt='Point to the shape name and tell me how you know.', frame='This shape is a pyramid. It has flat ___.', correct_when='Says it (or points while the adult says it): “This shape is a pyramid. It has flat faces.”', tool={'k': 'shapes3d', 'shapes': ['square pyramid', 'cone']}),
    ],
    "youdo": [
        dict(mode='point', prompt='Point to the cylinder.', choices=['left', 'middle', 'right'], answer='middle', at='middle', correct_when='Points to the cylinder (in the middle)', tool={'k': 'shapes3d', 'shapes': ['cube', 'cylinder', 'cone']}),
        dict(mode='point', prompt='Point to the cube.', choices=['left', 'right'], answer='right', at='right', correct_when='Points to the cube (on the right)', tool={'k': 'shapes3d', 'shapes': ['cylinder', 'square pyramid', 'cube']}),
        dict(mode='point', prompt='Point to the shapes that roll.', correct_when='Points to the sphere and the cylinder', tool={'k': 'shapes3d', 'shapes': ['sphere', 'cube', 'cuboid', 'cylinder']}),
        dict(mode='match', prompt='Move each one to its match.', pairs=[['can', 'cylinder'], ['ball', 'sphere'], ['box', 'cuboid']], correct_when='Moves or points each one to its match: can to cylinder; ball to sphere; box to rectangular prism', tool={'k': 'shapes3d', 'shapes': ['cylinder', 'sphere', 'cuboid']}),
    ],
    "exit": [
        dict(mode='say', prompt='Point to the sphere and tell me: roll or stack?', frame='It is ___.', correct_when='Says it (or points while the adult says it): the sphere: it rolls (a curved surface)', tool={'k': 'shapes3d', 'shapes': ['cube', 'cylinder', 'sphere', 'cone']}),
    ],
})
