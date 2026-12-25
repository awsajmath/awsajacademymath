"""Kindergarten · Sort 3D shapes (support-block lesson).
Sources: WRM Y1 Autumn Block 3 (Shape) Step 2 "Sort 3-D shapes": teaching slides, worksheet, TA pre-teach, answers,
true or false, and its Guide D teaching guide (Curriculum Hub). Solids are redrawn with defs/_g1_shapes.solid():
cube, rectangular prism, cylinder, cone, sphere and square-based pyramid. Sorting by name, by flat faces or a curved surface,
and by roll or stack."""
from lessons import yes_no, _gd
from defs._cc_b1 import w4, big, choices, vis, fr, row
from defs._yb14_b import row3, hoops3, vstack, hstack, _sol

CURVED, FLAT = "curved surface", "only flat faces"   # picture fixes (4 Dec): a cylinder has flat faces too, as in the 3-D twin lesson
LET = "Write the letters in the hoops."


def sortq(items, labels, size=84, hw=250, hh=170, per=None):
    """a row of lettered solids with empty labeled hoops under it (per: shapes in a row, so 6 shapes make 2 rows and print bigger)."""
    if per:                                                   # 2 rows of shapes with the hoops beside them: prints bigger in a wide box
        return hstack(row3(items, size=size, gap=24, per=per), hoops3([[], []], labels, w=hw, h=hh), gap=40)
    return vstack(row3(items, size=size, gap=24), hoops3([[], []], labels, w=hw, h=hh), gap=14)


W4, WARM = w4([
    dict(q=big("4 + 1 = {B}"), a="5", slide="4 + 1 = ___", strand="Add", when="fluency", calc=True),
    dict(q=f'Count. How many?{vis(row("bear", 6, s=40))}{big("{B}")}', a="6", slide="Count the bears. How many?", strand="Counting", when="last term"),
    dict(q=f'Circle the <b>bigger</b> number.{choices([7, 9])}', a="9", slide="Circle the bigger number: 7 or 9.", strand="Compare", when="last month"),
    dict(q=f'Circle the <b>cube</b>.{vis(row3([("cuboid", "orange"), ("cube", "blue"), ("cylinder", "green")], size=70))}',
         a="B", slide="Circle the cube: A, B or C.", strand="Shape", when="last week"),
])

L = dict(
    id="K_Sort_3D_shapes", warm_h=30, check_h=46,
    tools=["shapes3d", "objects", "timer"],
    grade="Kindergarten",
    title="Sort 3D shapes",
    ican="I can sort 3D shapes into groups and say my rule.",
    ccss="",
    wrm="WRM Year 1 · Autumn Block 3 · Step 2",
    warm_domains=["Add", "Counting", "Compare", "Shape"],
    warm4=W4, warm=WARM,
    prereq=[
        dict(q=f'Circle the <b>sphere</b>.{vis(row3([("cube", "yellow"), ("sphere", "red"), ("cone", "green")], size=72))}',
             a="B", slide="Circle the sphere: A, B or C."),
        dict(q=f'Circle the shape with a <b>curved surface</b>.{vis(row3([("cube", "orange"), ("cylinder", "teal")], size=80))}',
             a="B (the cylinder)", slide="Circle the shape with a curved surface: A or B."),
        dict(q=f'Circle the one that is a different color.{vis(row3([("sphere", "red"), ("sphere", "red"), ("sphere", "blue"), ("sphere", "red")], size=64, gap=18, per=2))}',
             a="C", slide="Circle the one that is a different color."),
    ],
    intro=dict(
        vocab=[("sort", "put things that are the same in a group"), ("flat face", "a flat surface; it does not roll"),
               ("curved surface", "a round surface; it can roll")],
        svg=hoops3([[("cube", "blue"), ("cuboid", "orange"), ("pyramid", "green")], [("sphere", "red"), ("cylinder", "purple"), ("cone", "yellow")]],
                   [FLAT, CURVED], w=260, h=200, size=64),
        rule="Choose a rule. Look at each shape. Put it in the group it matches.",
        stem="The ___ goes in this group because it has ___.",
    ),
    ido=[
        dict(wide=True, prompt="Circle the odd one out.", svg=row3([("cuboid", "blue"), ("cuboid", "blue"), ("cylinder", "blue"), ("cuboid", "blue")], size=96), a="C, the cylinder. It has a curved surface.",
             notes="SAY: “3 are rectangular prisms. They have only flat faces.” Touch the cylinder: “This one has a curved surface. It is the odd one out.” ASK: “Can color help us? No, they are all blue.”"),
        dict(wide=True, prompt="Sort the shapes. " + LET, svg=sortq([("cube", "yellow"), ("sphere", "red"), ("pyramid", "orange"), ("cylinder", "purple")], [FLAT, CURVED]),
             a=f"{FLAT}: A, C · {CURVED}: B, D",
             notes="DO: Run a finger over each shape. SAY: “Flat or curved?” Write the letter in the hoop that matches. SAY: “The sphere goes here because it has a curved surface.”"),
    ],
    wedo=[
        dict(prompt="Which shapes roll? Check them off.", svg=row3([("sphere", "green"), ("cube", "blue"), ("cylinder", "orange"), ("pyramid", "purple")], per=2, size=88, box=True, ticks=True),
             a="A (sphere) and C (cylinder)",
             notes="Roll real shapes on the table. ASK: “Did it roll? Why?” SAY: “It rolls because it has a curved surface.”"),
        dict(prompt="Which shapes stack? Check them off.", svg=row3([("cube", "yellow"), ("sphere", "red"), ("cuboid", "teal"), ("cone", "green")], per=2, size=88, box=True, ticks=True),
             a="A (cube) and C (rectangular prism)",
             notes="Build a tower with real shapes. ASK: “Can I put one on top? Does it stay?” SAY: “Flat faces stack. The sphere rolls off.”"),
        dict(prompt="How are the shapes sorted? Circle.",
             svg=hoops3([[("sphere", "red"), ("sphere", "blue", 0.75), ("sphere", "yellow", 0.9)], [("cylinder", "green"), ("cylinder", "red", 0.8), ("cylinder", "blue", 0.9)]],
                        ["", ""], w=250, h=190, size=66, write=False),
             work=choices(["by name", "by color"]), a="by name: spheres and cylinders",
             notes="ASK: “What is the same in this hoop?” Colors are mixed, so the rule is not color. SAY: “These are all spheres. These are all cylinders.”"),
        dict(prompt="Circle the shape in the wrong group.",
             svg=hoops3([[("cone", "orange"), ("sphere", "orange"), ("cone", "orange")], [("cube", "purple"), ("cube", "purple")]], ["cones", "cubes"], w=240, h=170, size=62),
             a="the sphere in the cones hoop",
             notes="Point to each shape and say its name. ASK: “Is it a cone?” SAY: “The sphere is in the wrong group.”"),
    ],
    youdo=[
        dict(stars=1, prompt="Circle the odd one out.", svg=row3([("cylinder", "teal"), ("cylinder", "teal"), ("cone", "teal"), ("cylinder", "teal")], per=2, size=84), a="C, the cone"),
        dict(stars=1, prompt="Circle the odd one out.", svg=row3([("sphere", "red"), ("cube", "red"), ("sphere", "red"), ("sphere", "red")], per=2, size=84), a="B, the cube"),
        dict(stars=1, prompt="Which shapes roll? Check them off.", svg=row3([("cuboid", "blue"), ("sphere", "yellow"), ("pyramid", "green"), ("cylinder", "pink")], per=2, size=84, box=True, ticks=True),
             a="B (sphere) and D (cylinder)"),
        dict(stars=2, prompt="Which shapes stack? Check them off.", svg=row3([("sphere", "orange"), ("cube", "green"), ("cone", "purple"), ("cuboid", "red")], per=2, size=74, box=True, ticks=True),
             a="B (cube) and D (rectangular prism)"),
        dict(stars=2, wide=True, prompt="Sort the shapes. " + LET,
             svg=sortq([("cylinder", "blue"), ("sphere", "green"), ("cylinder", "orange"), ("sphere", "yellow"), ("sphere", "purple"), ("cylinder", "red")], ["cylinders", "spheres"], size=76, per=3),
             a="cylinders: A, C, F · spheres: B, D, E"),
        dict(stars=2, prompt="How are the shapes sorted? Circle.",
             svg=hoops3([[("sphere", "blue"), ("cylinder", "red"), ("cone", "yellow")], [("cube", "red"), ("cuboid", "yellow"), ("pyramid", "blue")]],
                        ["", ""], w=240, h=180, size=60, write=False),
             work=choices(["curved or flat", "by color"]), a="curved or flat: curved surface, then only flat faces"),
        dict(stars=3, prompt="A cylinder can roll. Can it stack too?", svg=_sol(("cylinder", "purple"), 110),
             work=yes_no(), a="Yes. It has 2 flat faces, so it can stack."),
        dict(stars=3, wide=True, prompt="Sort a new way. " + LET,
             svg=sortq([("sphere", "red"), ("cube", "blue"), ("cylinder", "green"), ("pyramid", "orange"), ("cone", "purple"), ("cuboid", "yellow")], ["rolls", "does not roll"], size=76, per=3),
             a="rolls: A, C, E · does not roll: B, D, F"),
    ],
    exit=[
        dict(wide=True, prompt="Circle the odd one out.", svg=row3([("cube", "green"), ("cube", "green"), ("cube", "green"), ("cylinder", "green")], size=70, gap=44, letters=False), a="the cylinder (the 4th shape). It has a curved surface."),
        dict(wide=True, prompt="Sort the shapes. " + LET,
             svg=hstack(row3([("sphere", "yellow"), ("cylinder", "teal"), ("sphere", "pink"), ("cylinder", "orange")], size=56, gap=20),
                        hoops3([[], []], ["spheres", "cylinders"], w=210, h=130, write=False), gap=30, write=False),
             a="spheres: A, C · cylinders: B, D"),
    ],
)
L["student_intro"] = "In this lesson we will sort 3D shapes into groups and say the rule we used."

L["guide_src"] = "Guide D · WRM Y1 · Autumn · Block 3 · Step 2 · Sort 3-D shapes"
L["guide_url"] = "https://drive.google.com/file/d/1GmSFOFVgE-yTHDAOuwYV8-DIM3IafEwc/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>We sort 3D shapes into groups by one rule (the same name, flat faces or a curved surface, roll or stack) and say why: “The ___ goes in this group because it has ___.”</p>
<div class="dnm"><b>Do not miss:</b> choose the rule first, then sort. Feel each shape: flat or curved? A shape turned on its side is still the same shape.</div>
<h4>Key model</h4><p>Real solids and two sorting hoops: curved surface or only flat faces.</p>
<h4>Avoid</h4><p>Counting faces, edges or vertices (later). Color as the final rule.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: add, counting, compare, shape.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Name a sphere.</li><li>Find a curved surface.</li><li>See what is different (color).</li></ul>
<div class="dnm"><b>Gate:</b> if shape names are not secure, sorting turns into guessing. Run the instructional assistant pre-teach: 4 cylinders and 1 cone, 4 cubes and 1 sphere. “Which is the odd one out? Why?”</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>sort</b> = put things that are the same in a group</li><li><b>flat face</b> = a flat surface; it does not roll</li><li><b>curved surface</b> = a round surface; it can roll</li></ul>
<h4>Teacher words</h4><ul><li>“What is the same in this group?”</li><li>“Flat face or curved surface? Show me.”</li><li>“Which one is the odd one out? Why?”</li><li>“Can you sort them a different way?”</li></ul>
<h4>Routine</h4><p>Feel it, name it, choose the group, say the rule. Choral, partner, alone.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Odd one out: 3 rectangular prisms and a cylinder (all one color, so color cannot help).</li><li>Sort 4 shapes into flat faces and curved surface; say why for each.</li></ol>
<h4>Watch for</h4><ul><li><b>Sorts by color:</b> “Color is one way. Now feel it: flat or curved?”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>A pulls a shape from a feely bag and says “flat” or “curved”. B puts it in the hoop and says the stem. Swap.</p>
<h4>Watch for</h4><ul><li><b>A cone counted as stacking:</b> “Put one on top. Does it stay?”</li><li><b>No clear rule:</b> “Choose your rule first. What is the same?”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Real solids on every table: cube, rectangular prism, cylinder, cone, sphere, pyramid. Check every student's first ★ problem within 2 minutes. Read each question aloud.</p>
<h4>Skip if overloaded</h4><p>Protect: odd one out and sorting by name. Leave “sort a new way” until sorting by one rule is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>Cube, cube, cube, cylinder: the cylinder, it has a curved surface. Shows: finds the odd one out by a property.</li><li>Spheres A, C; cylinders B, D. Shows: sorts by name.</li></ul>
<h4>Show call</h4><p>Show two hoops: sphere, cone and cylinder; cube and pyramid. “What is my rule? Where does this rectangular prism go?” (Only flat faces.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“The ___ goes in this group because it has ___.” “The ___ is the odd one out because ___.”</p><h4>Support</h4><p>Real solids, two hoops, a feely bag.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    tier2="Read every box aloud. Help: fingers for 4 + 1; touch and count each bear; find 7 and 9 on a number track; hold a real cube.")
SH3 = lambda *s: [{"k": "shapes3d", "shapes": list(s)}]
for p, g in zip(L["prereq"], [
    _gd(intro="In this problem we find the sphere.", steps=["Say the name of each shape.", "Find the sphere.", "Circle B."], tools=SH3("cube", "sphere", "cone"),
        point="Name a sphere: round all over, like a ball.", say="“Which one is the sphere?”", ell="Point and say: “This is a sphere.”",
        tier2="Hold a real sphere and a cube. Forced choice.", watch="Circling the cone. Response: “A sphere is round all over.”",
        stuck="Gate: if names are not secure, match solids to name cards first (Step 1)."),
    _gd(intro="In this problem we find a curved surface.", steps=["Feel a real cube: flat.", "Feel a real cylinder: curved.", "Circle B."], tools=SH3("cube", "cylinder"),
        point="Flat or curved: feel it.", say="“Run your finger over it. Flat or curved?”", ell="Gesture: flat hand for flat; round hand for curved.",
        tier2="Give a real cube and a can to feel.", watch="Circling the cube. Response: “Does it roll? Feel the side.”"),
    _gd(intro="In this problem we find the one that is not the same.", steps=["Say the color of each ball.", "Find the blue one.", "Circle C."],
        point="See what is the same and what is different.", say="“What is the same? What is different?”", ell="Frame: “C is different. It is blue.”",
        tier2="Use 3 red cubes and 1 blue cube.", watch="Circling a red one. Response: “Say each color: red, red, blue.”"),
]): p["guide"] = g
L["learn_guide"] = _gd(intro="In this part we learn 3 words: sort, flat face and curved surface.",
                       point="Choose a rule, then sort. A curved surface can roll; flat faces stack.",
                       ell="Pre-teach 3 words: sort, flat face, curved surface. Feel each one with a real solid.",
                       student="“The ___ goes in this group because it has ___.” Rehearse: choral, partner, on your own.",
                       tier2="Model before procedure: put real solids in two hoops. Feel, name, choose the group, say the rule.")
for p, g in zip(L["ido"], [
    _gd(intro="In this problem we find the odd one out.", steps=["Name each shape: rectangular prism, rectangular prism, cylinder, rectangular prism.", "Feel: flat or curved?", "The cylinder has a curved surface.", "Circle C."],
        tools=SH3("cuboid", "cylinder"), point="Odd one out: it does not match the rule.", say="“Which one does not match? Why?”",
        student="“The cylinder is the odd one out because it has a curved surface.”", ell="Point first, then say the stem.",
        tier2="Real rectangular prisms and a can on the table.", watch="Choosing by color or size. Response: “They are all blue. Feel it: flat or curved?”"),
    _gd(intro="In this problem we sort by flat faces or a curved surface.", steps=["Look at shape A, the cube.", "Flat faces: write A in that hoop.", "Do B, C and D the same way.", "Say why for each one."],
        tools=SH3("cube", "sphere", "square pyramid", "cylinder"), point="Sort by one rule: curved surface or only flat faces.", say="“Flat or curved? Which hoop?”",
        student="“The sphere goes in this group because it has a curved surface.”", ell="Point to the hoop label as you read it.",
        tier2="Real solids into real hoops before the letters.", watch="Putting the cylinder with flat faces (it has flat faces too). Response: “Does it have a curved surface? Then it goes here.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="In this problem we find the shapes that roll.", steps=["Roll each real shape.", "The sphere rolls. Check A.", "The cylinder rolls. Check C.", "The cube and pyramid do not roll."],
        tools=SH3("sphere", "cube", "cylinder", "square pyramid"), point="A curved surface can roll.", say="“Did it roll? Why?”", student="“It rolls because it has a curved surface.”",
        ell="Act it out: roll your hands.", tier2="Roll real shapes on a tray.", watch="Checking off the cube. Response: “Push it. Does it roll or slide?”"),
    _gd(intro="In this problem we find the shapes that stack.", steps=["Try to put one shape on another.", "The cube stacks. Check A.", "The rectangular prism stacks. Check C.", "The sphere and cone do not."],
        tools=SH3("cube", "sphere", "cuboid", "cone"), point="Flat faces stack.", say="“Does it stay on top?”", student="“It stacks because it has flat faces.”",
        ell="Teach “stack” with blocks: one on top.", tier2="Build a real tower.", watch="Checking off the cone. Response: “Put one on top of the cone. Does it stay?”"),
    _gd(intro="In this problem we find the rule.", steps=["Look at one hoop.", "Say the names: sphere, sphere, sphere.", "The colors are mixed.", "Circle “by name”."],
        tools=SH3("sphere", "cylinder"), point="Find the rule: what is the same in each hoop?", say="“What is the same in this hoop?”", student="“They are sorted by name.”",
        ell="Frame: “These are all ___.”", tier2="Forced choice: name or color?", watch="Circling color. Response: “Is this hoop all one color? No. What is the same?”"),
    _gd(intro="In this problem we check a sort.", steps=["Say the name of each shape in the cones hoop.", "Find the sphere.", "Circle the sphere."],
        tools=SH3("cone", "sphere", "cube"), point="Check each shape against the rule.", say="“Is every one a cone?”", student="“The sphere is in the wrong group.”",
        ell="Frame: “The ___ is in the wrong group.”", tier2="Point to each one; say “yes” or “no”.", watch="Circling a cone. Response: “Say its name. Is it a cone?”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem we find the odd one out.", steps=["Name each shape.", "3 are cylinders.", "Circle C, the cone."], tools=SH3("cylinder", "cone"),
        point="★ Odd one out by name.", tell="“Say the name of each shape first.”", ell="Frame: “The cone is the odd one out.”",
        tier2="Real cylinders and a cone.", watch="Choosing by color. Response: “They are all the same color. Look at the shape.”"),
    _gd(intro="In this problem we find the odd one out.", steps=["Name each shape.", "3 are spheres.", "Circle B, the cube."], tools=SH3("sphere", "cube"),
        point="★ Odd one out: flat faces among curved.", tell="“Same color. Look at the shape.”", ell="Frame: “The cube is the odd one out because it has flat faces.”",
        tier2="Feel a real cube and a ball.", watch="No answer because the colors match. Response: “Color cannot help. Feel it.”"),
    _gd(intro="In this problem we find the shapes that roll.", steps=["Look for a curved surface.", "Check B, the sphere.", "Check D, the cylinder."], tools=SH3("cuboid", "sphere", "square pyramid", "cylinder"),
        point="★ Roll: a curved surface.", tell="“A curved surface can roll.”", ell="Act out roll.", tier2="Roll real shapes.", watch="Checking off the pyramid. Response: “Is it curved? Push it.”"),
    _gd(intro="In this problem we find the shapes that stack.", steps=["Look for flat faces top and bottom.", "Check B, the cube.", "Check D, the rectangular prism."], tools=SH3("sphere", "cube", "cone", "cuboid"),
        point="★★ Stack: flat faces.", tell="“Can another shape sit on top?”", ell="Frame: “It stacks because it has flat faces.”",
        tier2="Build with real blocks.", watch="Checking off the cone. Response: “Nothing stays on the point.”"),
    _gd(intro="In this problem we sort cylinders and spheres.", steps=["Say the name of shape A.", "Write A in its hoop.", "Do every letter.", "Check: 3 in each hoop."], tools=SH3("cylinder", "sphere"),
        point="★★ Sort by name.", tell="“Cross off each shape when you sort it.”", ell="Read the hoop labels together.",
        tier2="Cover the row; show one shape at a time.", watch="Sorting by color. Response: “Read the label: cylinders.”"),
    _gd(intro="In this problem we find the rule.", steps=["Look at the left hoop: sphere, cylinder, cone.", "They all have a curved surface.", "The right hoop: only flat faces.", "Circle “curved or flat”."],
        tools=SH3("sphere", "cylinder", "cone", "cube", "cuboid", "square pyramid"), point="★★ Find the rule: curved or flat.", tell="“Colors are mixed. Feel the shapes.”",
        ell="Frame: “These all have a curved surface.”", tier2="Real solids in real hoops.", watch="Circling color. Response: “Is each hoop one color?”"),
    _gd(intro="In this problem we think about the cylinder.", steps=["Roll a real cylinder: it rolls.", "Stand it up: it has a flat face.", "Put a cube on top: it stays.", "Circle Yes."], tools=SH3("cylinder"),
        point="★★★ One shape can fit two rules.", tell="“Look at the top and the bottom.”", ell="Frame: “It rolls and it stacks.”",
        tier2="Give a real can.", watch="Saying no because it rolls. Response: “Stand it up. Can a block sit on top?”",
        reveals="Sees a shape can belong to more than one group. Skip if overloaded."),
    _gd(intro="In this problem we sort by roll.", steps=["Look at each shape.", "Curved surface: rolls.", "Only flat faces: does not roll.", "Write each letter."], tools=SH3("sphere", "cube", "cylinder", "square pyramid", "cone", "cuboid"),
        point="★★★ Sort a new way: roll or not.", tell="“A cone can roll round in a circle.”", ell="Read the labels: rolls, does not roll.",
        tier2="Roll each real shape first.", watch="Putting the cone in “does not roll”. Response: “Roll it. It goes around.”", reveals="Sorts the same set by a new rule. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="In this problem we find the odd one out.", steps=["Name each shape.", "3 are cubes.", "Circle the cylinder (the 4th shape)."], tools=SH3("cube", "cylinder"),
        point="Odd one out by a property.", reveals="The cylinder: it has a curved surface.", ell="Read the prompt aloud.", tier2="Allow real solids.", watch="Choosing by color. Note it for tomorrow."),
    _gd(intro="In this problem we sort spheres and cylinders.", steps=["Name each shape.", "Write A and C in spheres.", "Write B and D in cylinders."], tools=SH3("sphere", "cylinder"),
        point="Sort by name.", reveals="Spheres A, C; cylinders B, D.", ell="Read the hoop labels aloud.", tier2="Allow pointing first.", watch="Mixing groups. Note it; re-sort real solids tomorrow."),
]): p["guide"] = g

# ---------- 26 Nov additions (QA qw1 w4): per-problem tools + Visual / concrete support card ----------
SOL = lambda *s: {"k": "shapes3d", "shapes": list(s)}


def _odd(many, one, n=3):
    return dict(concrete=[f"Put {n} real {many}s and 1 {one} on the table.", "Feel each one: flat faces or a curved surface?", f"The {one} feels different: it is the odd one out."],
                visual=[f"Point to each shape and say its name.", f"Put a cross on the one that is not a {many}: the {one}."],
                say=f"“{n} are {many}s. The {one} does not match, so it is the odd one out.”", tools=[SOL(many, one)])


def _roll(shapes, yes, verb="roll"):
    return dict(concrete=[f"Put real {', '.join(shapes)} on a tray.", f"Try to {verb} each one." if verb == "roll" else "Try to put a cube on top of each one.",
                          f"These {verb}: {' and '.join(yes)}."],
                visual=["Look at each shape: curved surface or flat faces?", f"Check the ones that {verb}: {' and '.join(yes)}."],
                say=("“It rolls because it has a curved surface.”" if verb == "roll" else "“It stacks because it has flat faces top and bottom.”"),
                tools=[SOL(*shapes)])


def _sort(groups, rule):
    a, b = groups
    return dict(concrete=["Put 2 hoops on the table: " + rule + ".", "Pick up each real shape. Feel it and name it.", "Put it in the hoop that matches."],
                visual=["Say the name of each lettered shape.", f"Write the letters in the hoops: {a} and {b}."],
                say="“The ___ goes in this group because it has ___.”", tools=[SOL("sphere", "cylinder", "cube", "cuboid", "cone", "square pyramid")])


_SUP = {
    "prereq": [dict(concrete=["Put a real cube, sphere and cone on the table.", "Roll each one. The sphere rolls every way: it is round like a ball."],
                    visual=["Name each picture.", "Ring the ball shape: the sphere, B."], say="“A sphere is round all over, like a ball.”", tools=[SOL("cube", "sphere", "cone")]),
               dict(concrete=["Give a real cube and a can (cylinder).", "Run a hand over each.", "The can has a round side: a curved surface."],
                    visual=["Trace the round side of the cylinder.", "Ring B."], say="“A curved surface is round. The cylinder has one.”", tools=[SOL("cube", "cylinder")]),
               dict(concrete=["Put 3 red balls and 1 blue ball in a line.", "Point to the one that looks different: blue."], visual=["Say the color of each.", "Ring the blue one: C."],
                    say="“3 are red. The blue one is different.”", tools=[{"k": "objects", "items": [{"kind": "ball", "n": 3, "color": "red"}, {"kind": "ball", "n": 1, "color": "blue"}]}])],
    "ido": [_odd("cuboid", "cylinder"), _sort(("flat faces: A, C", "curved surface: B, D"), "flat faces and curved surface")],
    "wedo": [_roll(["sphere", "cube", "cylinder", "square pyramid"], ["sphere", "cylinder"]), _roll(["cube", "sphere", "cuboid", "cone"], ["cube", "cuboid"], "stack"),
             dict(concrete=["Make 2 hoops: 3 spheres of mixed colors, 3 cylinders of mixed colors.", "Ask: what is the same in this hoop? Not color: the shape."],
                  visual=["Name the shapes in each hoop.", "One hoop is all spheres, one is all cylinders: by name."], say="“The colors are mixed. The names are the same. They are sorted by name.”",
                  tools=[SOL("sphere", "cylinder")]),
             dict(concrete=["Put 2 cones and 1 sphere in a cones hoop.", "Check each one: is it a cone?", "Take out the sphere."], visual=["Name each shape in the hoop.", "Ring the one that is not a cone: the sphere."],
                  say="“Every shape must match the rule. The sphere is not a cone.”", tools=[SOL("cone", "sphere", "cube")])],
    "youdo": [_odd("cylinder", "cone"), _odd("sphere", "cube"), _roll(["cuboid", "sphere", "square pyramid", "cylinder"], ["sphere", "cylinder"]),
              _roll(["sphere", "cube", "cone", "cuboid"], ["cube", "cuboid"], "stack"),
              _sort(("cylinders: A, C, F", "spheres: B, D, E"), "cylinders and spheres"),
              dict(concrete=["Make 2 hoops: sphere, cylinder, cone in one; cube, rectangular prism, pyramid in the other.", "Feel each one: the first hoop all have a curved surface."],
                   visual=["Ring the curved part of each shape in hoop 1.", "Hoop 2 has only flat faces."], say="“The colors are mixed. The rule is curved or flat.”",
                   tools=[SOL("sphere", "cylinder", "cone", "cube", "cuboid", "square pyramid")]),
              dict(concrete=["Roll a real can: it rolls.", "Stand it up. Put a block on top: it stays.", "So it can roll and stack."], visual=["Ring the round side: it rolls.", "Ring the flat top: it stacks."],
                   say="“A cylinder has a curved surface and 2 flat faces. It can roll and stack.”", tools=[SOL("cylinder")]),
              _sort(("rolls: A, C, E", "does not roll: B, D, F"), "rolls and does not roll")],
    "exit": [_odd("cube", "cylinder"), _sort(("spheres: A, C", "cylinders: B, D"), "spheres and cylinders")],
}
for _k, _lst in _SUP.items():
    assert len(_lst) == len(L[_k]), (_k, len(_lst), len(L[_k]))
    for _p, _s in zip(L[_k], _lst):
        _g = _p["guide"]
        if not _g.startswith('<div class="gtools"'): _g = _gd(tools=_s["tools"]) + _g
        _p["guide"] = _g + _gd(support=_s)

L["warm4_guides"] = [
    _gd(intro="In this box we add 4 and 1.", steps=["Show 4 fingers.", "Put up 1 more.", "Count: 5."],
        point="4 and 1 more is 5: the next number.", ell="Frame: “4 and 1 make 5.”", tier2="Use 4 cubes and 1 more.",
        watch="Writing 41 or 4. Say: “Plus means put together.”", tools=[{"k": "fingers", "n": 5}],
        support=dict(concrete=["Put 4 counters on a ten frame.", "Add 1 more.", "Count: 5."], visual=["Draw 4 dots and 1 dot.", "Count all: 5."],
                     say="“4 and 1 more is 5.”", tools=[{"k": "tenframe", "count": 5}, {"k": "partwhole", "whole": 5, "parts": [4, 1]}])),
    _gd(intro="In this box we count 6 bears.", steps=["Touch each bear once.", "Count: 1 to 6.", "Write 6."],
        point="The last number we say tells how many: 6.", ell="Frame: “There are 6 bears.”", tier2="Count 6 real toys.",
        watch="Counting a bear twice. Say: “Touch each one once.”", tools=[{"k": "objects", "kind": "teddy", "n": 6}],
        support=dict(concrete=["Line up 6 cubes.", "Move each cube as you count."], visual=["Cross out each bear as you count.", "Write 6."],
                     say="“The last number tells how many: 6.”", tools=[{"k": "tenframe", "count": 6}])),
    _gd(intro="In this box we find the bigger number: 7 or 9.", steps=["Find 7 and 9 on a track.", "9 is further on.", "Circle 9."],
        point="9 comes after 7 when we count, so 9 is bigger.", ell="Frame: “9 is bigger than 7.”", tier2="Build towers of 7 and 9.",
        watch="Circling 7. Say: “Which tower is taller?”", tools=[{"k": "compare", "a": 7, "b": 9}],
        support=dict(concrete=["Build towers of 7 and 9 cubes.", "Stand them side by side: 9 is taller."], visual=["Draw 7 dots and 9 dots in rows.", "Match them: 9 has 2 left over."],
                     say="“9 has more. 9 is bigger than 7.”", tools=[{"k": "compare", "a": 7, "b": 9}, {"k": "numbertrack", "from": 1, "to": 10}])),
    _gd(intro="In this box we find the cube.", steps=["Name each shape.", "A cube has 6 square faces.", "Circle B."],
        point="A cube has only flat faces, all squares.", ell="Frame: “This is a cube.”", tier2="Hold a real cube and a rectangular prism.",
        watch="Circling the rectangular prism. Say: “Are all the faces squares?”", tools=[SOL("cuboid", "cube", "cylinder")],
        support=dict(concrete=["Give a real rectangular prism, cube and can.", "Feel each face of the cube: all squares, all the same."], visual=["Look at the faces you can see.", "All squares: the cube, B."],
                     say="“A cube has square faces, all the same size.”", tools=[{"k": "shapes3d", "shapes": ["cuboid", "cube", "cylinder"], "show": ["faces"]}])),
]

# ---------- best tools (27 Nov; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# Sorting solids by a rule (name, colour, flat faces or a curved surface, rolls or stacks) and saying the rule: the
# sorter with the problem's solids in labelled hoops first; the 3D shapes tool with the same solids (turn them, tap the
# faces) second; the flat faces laid out (faces2d: flat faces stack, a curved surface rolls) third.
from lessons import set_best, set_support_tools  # noqa: E402
SO = lambda items, groups: {"k": "sorter", "items": items, "groups": groups}
S3 = lambda *s: {"k": "shapes3d", "shapes": list(s), "show": ["faces"]}
F2 = lambda *s: {"k": "shapes3d", "shapes": list(s), "show": ["faces2d"]}
ODD = lambda same, odd: [SO([same, same, odd, same], [same + "s", "odd one out"]), S3(same, odd), F2(same, odd)]
ROLL = lambda *s: [SO(list(s), ["rolls", "does not roll"]), S3(*s), F2(*s)]
STACK = lambda *s: [SO(list(s), ["stacks", "does not stack"]), S3(*s), F2(*s)]
set_best(L, {
    "warm": [
        [{"k": "tenframe", "count": 4, "count2": 1}, {"k": "fingers", "n": 5}, {"k": "partwhole", "whole": "?", "parts": [4, 1], "answer": 5}],
        [{"k": "countmat", "n": 6, "kind": "teddy", "layout": "line"}, {"k": "objects", "kind": "teddy", "n": 6}, {"k": "tenframe", "count": 6}],
        [{"k": "compare", "a": 7, "b": 9}, {"k": "cube", "towers": [7, 9]}, {"k": "matchline", "a": 7, "b": 9, "kind_a": "counter", "kind_b": "counter", "spread": "even"}],
        [S3("cuboid", "cube", "cylinder"), F2("cube", "cuboid")],
    ],
    "prereq": [
        [S3("cube", "sphere", "cone"), SO(["cube", "sphere", "cone"], ["rolls every way", "does not"])],
        [S3("cube", "cylinder"), F2("cube", "cylinder")],
        [{"k": "objects", "items": [{"kind": "ball", "n": 3, "color": "red"}, {"kind": "ball", "n": 1, "color": "blue"}]}, SO(["red", "red", "blue", "red"], ["red", "blue"])],
    ],
    "ido": [ODD("cuboid", "cylinder"), [SO(["A cube", "B sphere", "C pyramid", "D cylinder"], ["flat faces", "curved surface"]), S3("cube", "sphere", "square pyramid", "cylinder"), F2("cube", "sphere", "square pyramid", "cylinder")]],
    "wedo": [
        ROLL("sphere", "cube", "cylinder", "square pyramid"),
        STACK("cube", "sphere", "cuboid", "cone"),
        [SO(["red sphere", "blue sphere", "green sphere", "red cylinder", "blue cylinder", "green cylinder"], ["spheres", "cylinders"]), S3("sphere", "cylinder"), F2("sphere", "cylinder")],
        [SO(["cone", "cone", "sphere"], ["cones", "not a cone"]), S3("cone", "sphere", "cube"), F2("cone", "sphere")],
    ],
    "youdo": [
        ODD("cylinder", "cone"),
        ODD("sphere", "cube"),
        ROLL("cuboid", "sphere", "square pyramid", "cylinder"),
        STACK("sphere", "cube", "cone", "cuboid"),
        [SO(["A cylinder", "B sphere", "C cylinder", "D sphere", "E sphere", "F cylinder"], ["cylinders", "spheres"]), S3("cylinder", "sphere"), F2("cylinder", "sphere")],
        [SO(["sphere", "cylinder", "cone", "cube", "cuboid", "pyramid"], ["curved surface", "only flat faces"]), S3("sphere", "cylinder", "cone", "cube", "cuboid", "square pyramid"), F2("sphere", "cylinder", "cone", "cube", "cuboid", "square pyramid")],
        [S3("cylinder"), F2("cylinder"), SO(["cylinder"], ["rolls and stacks", "rolls only"])],
        ROLL("sphere", "cube", "cylinder", "square pyramid", "cone", "cuboid"),
    ],
    "exit": [ODD("cube", "cylinder"), [SO(["A sphere", "B cylinder", "C sphere", "D cylinder"], ["spheres", "cylinders"]), S3("sphere", "cylinder"), F2("sphere", "cylinder")]],
})
set_support_tools(L, {
    "warm": [
        ({"k": "tenframe", "count": 4, "count2": 1}, {"k": "dotcards", "n": 5, "layout": "line", "parts": [4, 1]}),
        ({"k": "cube", "n": 6}, {"k": "objects", "kind": "teddy", "n": 6}),
        ({"k": "cube", "towers": [7, 9]}, {"k": "matchline", "a": 7, "b": 9, "kind_a": "counter", "kind_b": "counter", "spread": "even"}),
        (S3("cuboid", "cube", "cylinder"), F2("cube")),
    ],
    "prereq": [(S3("cube", "sphere", "cone"), S3("cube", "sphere", "cone")), (S3("cube", "cylinder"), F2("cylinder")),
               ({"k": "objects", "items": [{"kind": "ball", "n": 3, "color": "red"}, {"kind": "ball", "n": 1, "color": "blue"}]}, {"k": "objects", "items": [{"kind": "ball", "n": 3, "color": "red"}, {"kind": "ball", "n": 1, "color": "blue"}]})],
    "ido": [(S3("cuboid", "cylinder"), SO(["cuboid", "cuboid", "cylinder", "cuboid"], ["cuboids", "odd one out"])),
            (SO(["sphere", "cylinder", "cube", "cuboid", "cone", "pyramid"], ["flat faces", "curved surface"]), S3("sphere", "cylinder", "cube", "cuboid", "cone", "square pyramid"))],
    "wedo": [(S3("sphere", "cube", "cylinder", "square pyramid"), SO(["sphere", "cube", "cylinder", "pyramid"], ["rolls", "does not roll"])),
             (S3("cube", "sphere", "cuboid", "cone"), SO(["cube", "sphere", "cuboid", "cone"], ["stacks", "does not stack"])),
             (SO(["red sphere", "blue sphere", "green sphere", "red cylinder", "blue cylinder", "green cylinder"], ["spheres", "cylinders"]), S3("sphere", "cylinder")),
             (SO(["cone", "cone", "sphere"], ["cones", "not a cone"]), S3("cone", "sphere", "cube"))],
    "youdo": [(S3("cylinder", "cone"), SO(["cylinder", "cylinder", "cone", "cylinder"], ["cylinders", "odd one out"])), (S3("sphere", "cube"), SO(["sphere", "sphere", "cube", "sphere"], ["spheres", "odd one out"])),
              (S3("cuboid", "sphere", "square pyramid", "cylinder"), SO(["cuboid", "sphere", "pyramid", "cylinder"], ["rolls", "does not roll"])),
              (S3("sphere", "cube", "cone", "cuboid"), SO(["sphere", "cube", "cone", "cuboid"], ["stacks", "does not stack"])),
              (SO(["sphere", "cylinder", "cube", "cuboid", "cone", "pyramid"], ["cylinders", "spheres"]), S3("sphere", "cylinder", "cube", "cuboid", "cone", "square pyramid")),
              (S3("sphere", "cylinder", "cone", "cube", "cuboid", "square pyramid"), F2("sphere", "cylinder", "cone", "cube", "cuboid", "square pyramid")),
              (S3("cylinder"), F2("cylinder")),
              (SO(["sphere", "cylinder", "cube", "cuboid", "cone", "pyramid"], ["rolls", "does not roll"]), S3("sphere", "cylinder", "cube", "cuboid", "cone", "square pyramid"))],
    "exit": [(S3("cube", "cylinder"), SO(["cube", "cube", "cube", "cylinder"], ["cubes", "odd one out"])),
             (SO(["sphere", "cylinder", "cube", "cuboid", "cone", "pyramid"], ["spheres", "cylinders"]), S3("sphere", "cylinder", "cube", "cuboid", "cone", "square pyramid"))],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'tenframe', 'count': 4, 'count2': 1}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'countmat', 'n': 6, 'kind': 'teddy', 'layout': 'line'}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[7, 9], answer=9, correct_when='Points to or taps 9: 9', tool={'k': 'compare', 'a': 7, 'b': 9}),
        dict(mode='point', prompt='Point to the cube.', at=2, correct_when='Points to B', tool={'k': 'shapes3d', 'shapes': ['cuboid', 'cube', 'cylinder'], 'show': ['faces']}),
    ],
    "prereq": [
        dict(mode='point', prompt='Point to the sphere.', at=2, correct_when='Points to B', tool={'k': 'shapes3d', 'shapes': ['cube', 'sphere', 'cone'], 'show': ['faces']}),
        dict(mode='point', prompt='Point to the shape with a curved surface.', at=2, correct_when='Points to B (the cylinder)', tool={'k': 'shapes3d', 'shapes': ['cube', 'cylinder'], 'show': ['faces']}),
        dict(mode='point', prompt='Point to the one that is a different color.', at=3, correct_when='Points to C', tool={'k': 'objects', 'items': [{'kind': 'ball', 'n': 3, 'color': 'red'}, {'kind': 'ball', 'n': 1, 'color': 'blue'}]}),
    ],
    "ido": [
        dict(mode='point', prompt='Point to the odd one out.', at=3, correct_when='Points to C, the cylinder. It has a curved surface.', tool={'k': 'sorter', 'items': ['cuboid', 'cuboid', 'cylinder', 'cuboid'], 'groups': ['rectangular prisms', 'odd one out']}),
        dict(mode='sort', prompt='Move each one to its group.', groups={'flat faces': ['A', 'C'], 'curved surface': ['B', 'D']}, correct_when='Sorts them: flat faces: A, C · curved surface: B, D', tool={'k': 'sorter', 'items': ['A cube', 'B sphere', 'C pyramid', 'D cylinder'], 'groups': ['flat faces', 'curved surface']}),
    ],
    "wedo": [
        dict(mode='point', prompt='Point to the shapes that roll.', at=1, correct_when='Points to A (sphere) and C (cylinder)', tool={'k': 'sorter', 'items': ['sphere', 'cube', 'cylinder', 'square pyramid'], 'groups': ['rolls', 'does not roll']}),
        dict(mode='point', prompt='Point to the shapes that stack.', at=1, correct_when='Points to A (cube) and C (rectangular prism)', tool={'k': 'sorter', 'items': ['cube', 'sphere', 'cuboid', 'cone'], 'groups': ['stacks', 'does not stack']}),
        dict(mode='say', prompt='Tell me: how are the shapes sorted?', frame='by name: spheres and ___.', correct_when='Says it (or points while the adult says it): by name: spheres and cylinders', tool={'k': 'sorter', 'items': ['red sphere', 'blue sphere', 'green sphere', 'red cylinder', 'blue cylinder', 'green cylinder'], 'groups': ['spheres', 'cylinders']}),
        dict(mode='point', prompt='Point to the shape in the wrong group.', correct_when='Points to the sphere in the cones hoop', tool={'k': 'sorter', 'items': ['cone', 'cone', 'sphere'], 'groups': ['cones', 'not a cone']}),
    ],
    "youdo": [
        dict(mode='point', prompt='Point to the odd one out.', at=3, correct_when='Points to C, the cone', tool={'k': 'sorter', 'items': ['cylinder', 'cylinder', 'cone', 'cylinder'], 'groups': ['cylinders', 'odd one out']}),
        dict(mode='point', prompt='Point to the odd one out.', at=2, correct_when='Points to B, the cube', tool={'k': 'sorter', 'items': ['sphere', 'sphere', 'cube', 'sphere'], 'groups': ['spheres', 'odd one out']}),
        dict(mode='point', prompt='Point to the shapes that roll.', at=2, correct_when='Points to B (sphere) and D (cylinder)', tool={'k': 'sorter', 'items': ['cuboid', 'sphere', 'square pyramid', 'cylinder'], 'groups': ['rolls', 'does not roll']}),
        dict(mode='point', prompt='Point to the shapes that stack.', at=2, correct_when='Points to B (cube) and D (rectangular prism)', tool={'k': 'sorter', 'items': ['sphere', 'cube', 'cone', 'cuboid'], 'groups': ['stacks', 'does not stack']}),
        dict(mode='sort', prompt='Move each one to its group.', groups={'cylinders': ['A', 'C', 'F'], 'spheres': ['B', 'D', 'E']}, correct_when='Sorts them: cylinders: A, C, F · spheres: B, D, E', tool={'k': 'sorter', 'items': ['A cylinder', 'B sphere', 'C cylinder', 'D sphere', 'E sphere', 'F cylinder'], 'groups': ['cylinders', 'spheres']}),
        dict(mode='say', prompt='Tell me: how are the shapes sorted?', frame='curved or flat: curved surface, then only flat ___.', correct_when='Says it (or points while the adult says it): curved or flat: curved surface, then only flat faces', tool={'k': 'sorter', 'items': ['sphere', 'cylinder', 'cone', 'cube', 'cuboid', 'pyramid'], 'groups': ['curved surface', 'only flat faces']}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: can it stack too?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes (card or thumb up): Yes. It has 2 flat faces, so it can stack.', tool={'k': 'shapes3d', 'shapes': ['cylinder'], 'show': ['faces']}),
        dict(mode='sort', prompt='Move each one to its group.', groups={'rolls': ['A', 'C', 'E'], 'does not roll': ['B', 'D', 'F']}, correct_when='Sorts them: rolls: A, C, E · does not roll: B, D, F', tool={'k': 'sorter', 'items': ['sphere', 'cube', 'cylinder', 'square pyramid', 'cone', 'cuboid'], 'groups': ['rolls', 'does not roll']}),
    ],
    "exit": [
        dict(mode='point', prompt='Point to the odd one out.', at=4, correct_when='Points to the cylinder (the 4th shape). It has a curved surface.', tool={'k': 'sorter', 'items': ['cube', 'cube', 'cylinder', 'cube'], 'groups': ['cubes', 'odd one out']}),
        dict(mode='sort', prompt='Move each one to its group.', groups={'spheres': ['A', 'C'], 'cylinders': ['B', 'D']}, correct_when='Sorts them: spheres: A, C · cylinders: B, D', tool={'k': 'sorter', 'items': ['A sphere', 'B cylinder', 'C sphere', 'D cylinder'], 'groups': ['spheres', 'cylinders']}),
    ],
})
