"""Kindergarten · Sort 3-D shapes (support-block lesson, W32 review).
Sources: WRM Y1 Autumn Block 3 (Shape) Step 2 "Sort 3-D shapes": teaching slides, worksheet, TA pre-teach, answers,
true or false and its Guide D teaching guide (Curriculum Hub). A second, later pass on the same step as
K_Sort_3D_shapes (W27) with new problems: everyday objects (ball, can, box, dice, party hat, tent) sorted by shape
name, by curved surface or flat faces, by roll or stack, "guess my rule" and the odd one out. CCSS test type added
(K.G.A.3, Geometry test Q3): flat (2-D) shapes and solid (3-D) shapes sorted in one mixed row. Test formats:
circle 1 answer (a, b, c), circle all, True / False. Pictures are our own (defs/_g1_shapes.solid, yb58 objects).
Year build yb63."""
from defs._yb35 import vis, big, fr, choices, TF, w4, wcmp, wtrack, mc, fin, N, guide, learn_guide, warm_guide, wide3
from defs._yb14_b import row3, hoops3
from defs._yb63 import thing3d, mixrow, labeled
from defs._k_w09 import trk

CURVED, FLAT = "curved surface", "only flat faces"   # QA qw1: "flat faces" was ambiguous (a can and a cone have flat faces too)
S3 = lambda *names: {"k": "shapes3d", "shapes": list(names)}
OBJ = lambda names, gap=40: labeled([thing3d(n, 110) for n in names], [chr(65 + i) for i in range(len(names))], gap=gap, fs=34)
LET = "Write the letters in the hoops."


def side_can():
    """the can lying on its side (a cylinder turned)."""
    import re, svg
    c = thing3d("can", 130)
    w, h = map(float, re.search(r'viewBox="0 0 ([0-9.]+) ([0-9.]+)"', c).groups())
    inner = c[c.index('>') + 1:c.rindex('</svg>')]
    return svg._svg(round(h), round(w), f'<g transform="translate({h:.1f},0) rotate(90)">{inner}</g>')

W4, WARM = w4([
    dict(q=f'Count in 5s.{vis(trk([5, 10, None, 20], cell=70, h=62, fs=30))}', a="15", slide="Count in 5s: 5, 10, ___, 20", strand="Count in 5s", when="last week"),
    dict(q=big("5 + 5 = {B}"), a="10", slide="5 + 5 = ___", strand="Doubles", when="fluency", calc=True),
    dict(q=f'Circle the <b>cube</b>.{vis(row3([("sphere", "red"), ("cube", "blue"), ("cone", "green")], size=70))}', a="B", slide="Circle the cube: A, B or C.",
         strand="Shape", when="last term"),
    wcmp("greater", [15, 51], 51),
])

L = dict(
    id="K_Sort_3_D_shapes", warm_h=30, check_h=46,
    tools=["shapes3d", "objects", "shapes2d"],
    grade="Kindergarten",
    title="Sort 3-D shapes",
    ican="I can sort 3-D shapes and say my rule.",
    ccss="K.G.A.2, K.G.A.3, K.G.B.4",
    wrm="WRM Year 1 · Autumn Block 3 · Step 2",
    student_intro="In this lesson we will sort 3-D shapes into groups. We say the rule.",
    warm4=W4, warm=WARM, warm_domains=["Count in 5s", "Doubles", "Shape", "Compare"],
    prereq=[
        dict(q=f'Circle the <b>sphere</b>.{vis(row3([("cylinder", "teal"), ("sphere", "red")], size=80))}', a="B", slide="Circle the sphere: A or B."),
        dict(q=f'Circle the <b>cylinder</b>.{vis(row3([("cylinder", "orange"), ("cube", "yellow")], size=80))}', a="A", slide="Circle the cylinder: A or B."),
        dict(q=f'Which one rolls?{vis(row3([("cube", "green"), ("sphere", "blue")], size=80))}{choices(["A", "B"])}', a="B", slide="Which one rolls: A or B?"),
    ],
    intro=dict(
        vocab=[("sort", "put things that are the same in a group"), ("rule", "what is the same in a group"),
               ("curved surface", "a round surface; it can roll")],
        svg=hoops3([[("cube", "blue"), ("cuboid", "orange")], [("sphere", "red"), ("cylinder", "purple")]], [FLAT, CURVED], w=250, h=190, size=64),
        rule="Choose a rule. Feel each shape. Put it in the group it matches.",
        stem="The ___ goes in this group because it has ___.",
    ),
    ido=[
        dict(wide=True, prompt="Sort the objects. " + LET,
             svg=__import__("svg").stack(OBJ(["ball", "box", "can", "dice"]), hoops3([[], []], [FLAT, CURVED], w=250, h=150), gap=22).replace("<svg ", '<svg data-write="1" ', 1),
             work="", a=f"{FLAT}: B, D · {CURVED}: A, C",
             notes="Name each shape: ball is a sphere, box is a rectangular prism, can is a cylinder, dice is a cube. Feel for a curved surface. The can has a curved surface too."),
    ],
    wedo=[
        dict(prompt="Circle the odd one out.", svg=row3([("cube", "red"), ("cube", "blue"), ("sphere", "yellow"), ("cube", "green")], per=2, size=80),
             a="C, the sphere", notes="3 are cubes with flat faces. The sphere has a curved surface. Colors do not matter."),
        dict(prompt="Which objects stack? Circle all.", svg=OBJ(["box", "ball", "dice"]), work=choices(["A", "B", "C"]), a="A and C",
             notes="Flat faces stack. The ball rolls off."),
        dict(prompt="What is the rule? Circle 1 answer.", svg=hoops3([[("cone", "red"), ("cone", "blue")], [("cylinder", "green"), ("cylinder", "yellow")]], ["", ""], w=230, h=220, size=84, write=False),
             work=mc(["by color", "by name", "by size"]), a="b) by name: cones and cylinders",
             notes="Colors are mixed in each hoop, so the rule is not color. All cones here, all cylinders there."),
        dict(prompt="Khadija says: “The can is on its side, so it is not a cylinder.” Circle True or False.", svg=side_can(), work=TF,
             a="False. A turned cylinder is still a cylinder.", notes="Turn a real can. It has the same faces and the same curved surface."),
    ],
    youdo=[
        dict(stars=1, prompt="Circle the odd one out.", svg=row3([("cylinder", "teal"), ("cuboid", "teal"), ("cylinder", "teal")], size=86), a="B, the rectangular prism"),
        dict(stars=1, prompt="Which objects roll? Circle all.", svg=OBJ(["can", "box", "ball"]), work=choices(["A", "B", "C"]), a="A and C"),
        dict(stars=1, prompt="Circle the shape in the wrong group.", svg=hoops3([[("sphere", "red"), ("sphere", "blue"), ("cube", "red")], [("cone", "green"), ("cone", "yellow")]], ["spheres", "cones"], w=230, h=170, size=56),
             a="the cube in the spheres hoop"),
        dict(stars=2, wide=True, prompt="Sort the shapes. " + LET, svg=__import__("svg").stack(row3([("cone", "orange"), ("cube", "purple"), ("cylinder", "green"), ("pyramid", "yellow")], size=80),
                                         hoops3([[], []], [FLAT, CURVED], w=250, h=150), gap=22).replace("<svg ", '<svg data-write="1" ', 1),
             work="", a=f"{FLAT}: B, D · {CURVED}: A, C"),
        dict(stars=2, prompt="Circle the object that is a cone.", svg=OBJ(["tent", "hat", "box"]), work=choices(["A", "B", "C"]), a="B (the party hat)"),
        dict(stars=2, wide=True, prompt="Color the flat shapes blue. Color the solid shapes red.",
             svg=mixrow([("flat", "circle"), ("solid", "cube"), ("flat", "triangle"), ("solid", "cylinder"), ("flat", "square"), ("solid", "cone")], size=74, per=6),
             a="Blue: A, C, E (flat). Red: B, D, F (solid)."),
        dict(stars=3, prompt="What is the rule? Circle 1 answer.", svg=hoops3([[("cube", "red"), ("cuboid", "green"), ("pyramid", "blue")], [("sphere", "red"), ("cone", "yellow")]], ["", ""], w=240, h=230, size=70, write=False),
             work=mc(["by color", "flat or curved", "by size"]), a="b) flat faces or curved surface"),
        dict(stars=3, prompt="Draw a ring around all the spheres.", svg=OBJ(["ball", "dice", "ball", "can"], gap=24), a="A and C (the balls)"),
    ],
    exit=[
        dict(wide=True, prompt="Circle the odd one out.", svg=row3([("cone", "red"), ("cone", "red"), ("cube", "red")], size=90), a="C, the cube"),
        dict(wide=True, prompt="Which objects roll? Circle all.", svg=OBJ(["ball", "dice", "can"]), work=choices(["A", "B", "C"]), a="A and C"),
    ],
)

L["guide_src"] = "Guide D · WRM Y1 · Autumn · Block 3 · Step 2 · Sort 3-D shapes"
L["guide_url"] = "https://drive.google.com/file/d/1GmSFOFVgE-yTHDAOuwYV8-DIM3IafEwc/view"
L["guide"] = guide(
    one="3-D shapes can be sorted into groups by a shared property (the shape name, or a curved surface or flat faces): “The ___ goes in this group because it has ___.”",
    dnm="choose the rule first, then test each shape. Sort by shape, not by color. A turned shape is still the same shape.",
    model="Real solids and everyday objects (ball, can, box, dice) placed in two hoops.",
    avoid="Counting faces, edges and vertices (later).",
    strands=["count in 5s (last week)", "doubles (fluency)", "3-D shapes (last term)", "compare numbers (last month)"],
    checks=["Names a sphere.", "Names a cylinder.", "A sphere rolls."],
    gate="if shape names are not secure, sorting becomes guessing: run the odd-one-out pre-teach (4 cylinders + 1 cone; 4 cubes + 1 sphere).",
    vocab=[("sort", "put things that are the same in a group"), ("rule", "what is the same in a group"), ("curved surface", "a round surface; it can roll")],
    words=["“What is the same about the shapes in this group?”", "“What rule did you use?”", "“Flat face or curved surface? Show me.”",
           "“Which one is the odd one out? Why?”", "“Can you sort them a different way?”"],
    routine="Feel it, name it, choose the group, say the rule.",
    route=["Name each object's shape.", "Choose a rule: flat faces or curved surface.", "Feel and place each one; say why.",
           "Odd one out: which breaks the rule?", "Guess my rule; sort another way (roll or stack)."],
    ido_watch=["<b>Puts the can with flat faces:</b> “Run your finger around the side. Curved?”", "<b>Sorts by color:</b> “Look at the shape, not the color.”"],
    talk="Partner A chooses a rule and sorts; partner B guesses the rule. Swap.",
    wedo_watch=["<b>Agrees with Khadija:</b> “Turn it. Is it still a cylinder?”", "<b>Says the rule is color:</b> “Are all the colors the same in a hoop?”"],
    stuck="Give the rule (“curved surface”) and 4 real solids; then ask them to make a rule.",
    indep="Check every student's first ★ problem within 2 minutes. Real solids on the tables. Read each problem aloud.",
    skip="Protect: odd one out and roll or stack. Leave “guess my rule” and the spheres ring until sorting is secure.",
    exits=["Odd one out (cube among cones): sorts by shape.", "Ball and can roll: curved surfaces."],
    show="Show a cylinder lying down and one standing up. “Are they in the same group? Why?”",
    stems="“A ___ has flat faces.” “A ___ has a curved surface.” “These are in the same group because ___.” “The ___ is the odd one out because ___.”",
    support="Real solids, everyday objects (ball, can, box, dice), sorting hoops, a feely bag.",
)
L["warm_guide"] = warm_guide(["count in 5s", "doubles", "3-D shapes", "compare numbers"],
                             "Hands for box 1; counters for box 2; real solids for box 3; a number track for box 4.")
L["learn_guide"] = learn_guide(
    intro="In this lesson we will sort 3-D shapes.",
    point="A group shares one property: shapes with a curved surface roll, shapes with only flat faces stack, so the rule tells us where each shape goes.",
    ell="Pre-teach sort, rule, curved surface. Roll a ball: “curved”. Stack a box: “flat”. Chorus the stem.",
    student="“The ball goes here because it has a curved surface.” Rehearse: choral, partner, on your own.",
    tier2="Feely bag: pull out a solid, feel it, say “curved” or “flat”, drop it in a hoop.",
    watch="Students who sort by color. Response: “Look at the shape.”")

fin(L, {
    "prereq": [
        N("In this problem we find the sphere.", "A sphere is round all over, like a ball.", ["Look at A and B.", "Round all over: B.", "Circle B."], "Point: “sphere, like a ball”.",
          "Real ball and can.", "Circling the cylinder. Response: “Is it round all over?”", tools=[S3("sphere", "cylinder")]),
        N("In this problem we find the cylinder.", "A cylinder has 2 flat circle faces and a curved surface, like a can.", ["Look at A and B.", "Like a can: A.", "Circle A."],
          "Point: “cylinder, like a can”.", "Real can.", "Circling the cube. Response: “Which is like a can?”", tools=[S3("cylinder", "cube")]),
        N("In this problem we find what rolls.", "A sphere has a curved surface, so it rolls.", ["Roll each one in your mind.", "The sphere rolls.", "Circle B."], "Frame: “The sphere rolls.”",
          "Roll real shapes.", "Circling the cube. Response: “Try it. Does it roll?”", stuck="Gate: if names are not secure, do the odd-one-out pre-teach.", tools=[S3("cube", "sphere")]),
    ],
    "ido": [
        N("In this problem we sort everyday objects.", "The rule is the surface: the ball and the can have a curved surface; the box and the dice have only flat faces.",
          ["Name each shape.", "Feel each one: flat or curved?", "Write the letter in its hoop.", "Say why."], "Roll and stack real objects; chorus “curved” or “flat”.",
          "Real ball, can, box and dice.", "Putting the can with flat faces. Response: “Feel the side. Curved?”", say="“What rule did you use?”",
          student="“The can goes here because it has a curved surface.”", tools=[S3("sphere", "cuboid", "cylinder", "cube")]),
    ],
    "wedo": [
        N("In this problem we find the odd one out.", "3 cubes and 1 sphere: the sphere has a curved surface.", ["Name each shape.", "3 are cubes.", "Circle the sphere."],
          "Partner A names; B circles.", "Real solids.", "Circling by color. Response: “Look at the shape.”", tools=[S3("cube", "sphere")]),
        N("In this problem we find what stacks.", "Flat faces stack: the box and the dice.", ["Stack in your mind.", "The ball rolls off.", "Circle A and C."],
          "Frame: “It stacks because it has flat faces.”", "Build a tower with real objects.", "Circling only one. Response: “Circle ALL.”", tools=[S3("cuboid", "sphere", "cube")]),
        N("In this problem we guess the rule.", "Each hoop has mixed colors but one shape: sorted by name.", ["Look in hoop 1: cones.", "Hoop 2: cylinders.", "Circle b)."],
          "Read each choice aloud.", "Real solids in hoops.", "Choosing color. Response: “Are the colors the same in a hoop?”", tools=[S3("cone", "cylinder")]),
        N("In this problem we check Khadija.", "A cylinder on its side is still a cylinder: same faces, same curved surface.", ["Turn a real can.", "Still a cylinder.", "Circle False."],
          "Frame: “It is still a cylinder.”", "Turn a real can in your hands.", "Circling True. Response: “Did the shape change?”", tools=[S3("cylinder")]),
    ],
    "youdo": [
        N("In this problem we find the odd one out.", "2 cylinders and a rectangular prism: the rectangular prism.", ["1. Name each shape.", "2. Find the different one.", "3. Circle B."],
          "Frame: “The rectangular prism is the odd one out.”", "Real solids.", "Circling a cylinder. Response: “Which is different?”", tell="“Look at the shape, not the color.”", tools=[S3("cylinder", "cuboid")]),
        N("In this problem we find what rolls.", "The can and the ball have curved surfaces.", ["1. Which has a curved surface?", "2. Circle A and C."], "Frame: “It rolls because it is curved.”",
          "Roll real objects.", "Circling only the ball. Response: “Does a can roll?”", tell="“Circle ALL that roll.”", tools=[S3("cylinder", "cuboid", "sphere")]),
        N("In this problem we find the shape in the wrong group.", "The cube is not a sphere.", ["1. Read the labels.", "2. Check each shape.", "3. Circle the cube."],
          "Frame: “The cube is in the wrong group.”", "Real solids in hoops.", "Circling a red sphere (same color). Response: “Is it a sphere?”", tell="“Check each shape with the label.”", tools=[S3("sphere", "cube", "cone")]),
        N("In this problem we sort shapes.", "★★ Cone and cylinder: curved surface. Cube and pyramid: flat faces.", ["1. Feel each in your mind.", "2. Write the letters.", "3. Say why."],
          "Frame: “The cone goes here because it has a curved surface.”", "Real solids.", "Putting the cone with flat faces. Response: “Feel its side.”", tell="“One letter, one hoop.”",
          tools=[S3("cone", "cube", "cylinder", "square pyramid")]),
        N("In this problem we match an object to a shape.", "★★ The party hat is a cone.", ["1. Name each object's shape.", "2. Hat: cone.", "3. Circle B."], "Read the choices aloud.",
          "A real party hat or a cone.", "Circling A, the tent (a pyramid). Response: “Is the bottom a circle?”", tell="“A cone has a circle face and a point.”", tools=[S3("cone", "square pyramid")]),
        N("In this problem we sort flat and solid shapes.", "★★ Flat shapes lie on the page; solid shapes have depth: color flat blue, solid red.", ["1. Find the flat shapes.", "2. Color them blue.", "3. Color the solids red."],
          "Frame: “The circle is flat. The cube is solid.”", "Real solids and paper shapes.", "Coloring the circle red. Response: “Can you hold it? Is it flat?”", tell="“Flat shapes: blue. Solid shapes: red.”",
          tools=[{"k": "shapes2d", "shapes": ["circle", "triangle", "square"]}, S3("cube", "cylinder", "cone")]),
        N("In this problem we guess the rule.", "★★★ Hoop 1 has only flat faces; hoop 2 has curved surfaces.", ["1. Look in each hoop.", "2. What is the same?", "3. Circle b)."],
          "Frame: “The rule is flat or curved.”", "Real solids.", "Choosing by color. Response: “Are the colors the same?”", tell="“Look for what is the same in each hoop.”",
          reveals="Finds a rule. Skip if overloaded.", tools=[S3("cube", "cuboid", "square pyramid", "sphere", "cone")]),
        N("In this problem we find all the spheres.", "★★★ The 2 balls are spheres.", ["1. Name each object's shape.", "2. Ring the balls."], "Frame: “A ball is a sphere.”",
          "Real objects.", "Ringing the can. Response: “Is a can round all over?”", tell="“Ring ALL the spheres.”", reveals="Matches objects to a shape. Skip if overloaded.", tools=[S3("sphere", "cube", "cylinder")]),
    ],
    "exit": [
        N("In this problem we find the odd one out.", "2 cones and a cube: the cube.", ["Name each.", "Circle the different one."], "Read the problem aloud.", "No prompting.",
          "Circling a cone. Note it for tomorrow.", reveals="C. Sorts by shape."),
        N("In this problem we find what rolls.", "The ball and the can.", ["Which are curved?", "Circle all."], "Read the problem aloud.", "No prompting.",
          "Circling the dice. Note it for tomorrow.", reveals="A and C. Uses curved surface."),
    ],
})
wide3(L)


# ---------- QA qw1 (27 Nov): visual / concrete support cards, warm-up teacher notes ----------
from lessons import _gd as _lgd


def _S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _add(p, s):
    p["guide"] = p["guide"] + _lgd(support=s)


def odd(same, other, n=3):
    return _S([f"Put real solids on the table: {n} {same}s and 1 {other}.", "Hold each one. Feel the faces and roll it.", f"Which is not like the others? The {other}."],
              [f"Ring the {same}s. The one left out is the {other}."], f"“Color does not matter. The {same}s match; the {other} has a different shape.”", [S3(same, other)])


def roll(objs, yes):
    return _S([f"Put real things on a slope: {', '.join(objs)}.", f"Which ones roll down? {' and '.join(yes)}.", "Feel them: they have a curved surface."],
              ["Draw an arrow by each one that rolls."], "“A curved surface rolls. Flat faces do not roll; they stack.”",
              [{"k": "objects", "items": [{"kind": "ball" if o == "ball" else ("cup" if o == "can" else "cube"), "n": 1} for o in objs]}, S3("sphere", "cylinder", "cube")])


def sort2(items, ans):
    return _S(["Put 2 hoops on the table: “only flat faces” and “curved surface”.", "Hold each shape. Run a finger over it: is any part round?",
               "Round part: curved surface hoop. All flat: the other hoop.", f"Check the hoops: {ans}."],
              ["Draw a curved line under each shape with a curved surface.", "Write its letter in that hoop. Write the others in the flat hoop."],
              "“If a shape has a curved surface, it goes in the curved hoop, even if it has flat faces too.”", [S3(*items)])


for p, s in zip(L["prereq"], [
    _S(["Hold a ball and a can. The ball is round all over: a sphere."], ["Ring the shape that is round all over."], "“A sphere is round all over, like a ball.”", [S3("sphere", "cylinder")]),
    _S(["Hold a can and a die. The can has 2 flat circle faces and a curved surface: a cylinder."], ["Trace the circle faces at the ends."], "“A cylinder is like a can.”", [S3("cylinder", "cube")]),
    _S(["Roll a die and a ball on the table.", "The ball rolls: it has a curved surface."], ["Draw an arrow by the one that rolls."], "“Curved surfaces roll. Flat faces do not.”", [S3("cube", "sphere")]),
]): _add(p, s)
_add(L["ido"][0], sort2(["sphere", "cuboid", "cylinder", "cube"], "only flat faces: box and dice; curved surface: ball and can"))
for p, s in zip(L["wedo"], [
    odd("cube", "sphere"),
    _S(["Try to stack a box, a ball and a die.", "The box and the dice stack: flat faces. The ball rolls off."], ["Ring the shapes with flat faces to stand on."],
       "“Flat faces let shapes stack. A curved surface rolls.”", [S3("cuboid", "sphere", "cube")]),
    _S(["Make 2 hoops: 2 cones in one, 2 cylinders in the other, mixed colors.", "Ask: same color in a hoop? No. Same shape? Yes."],
       ["Write the shape name under each hoop: cones, cylinders."], "“The colors are mixed, so the rule is the name of the shape.”", [S3("cone", "cylinder")]),
    _S(["Stand a can up. Then lay it on its side.", "Feel: same 2 flat faces, same curved surface."], ["Draw the can standing and lying. Same shape."],
       "“Turning a shape does not change it. It is still a cylinder.”", [S3("cylinder")]),
]): _add(p, s)
for p, s in zip(L["youdo"], [
    odd("cylinder", "cuboid", 2),
    roll(["can", "box", "ball"], ["the can", "the ball"]),
    _S(["Put 2 spheres and a cube in the spheres hoop.", "Roll each one: the cube does not roll. Take it out."], ["Ring the shape that is not a sphere."],
       "“Every shape in the spheres hoop must be round all over.”", [S3("sphere", "cube", "cone")]),
    sort2(["cone", "cube", "cylinder", "square pyramid"], "only flat faces: cube and pyramid; curved surface: cone and cylinder"),
    _S(["Hold a party hat, a toy tent and a box.", "The hat has a point and a round flat face: a cone."], ["Trace the round face of each object."], "“A cone has 1 flat circle face and a point.”",
       [S3("cone", "square pyramid", "cuboid")]),
    _S(["Hold paper shapes and real solids.", "Try to pick up each one: solids are thick, paper shapes are flat.", "Sort into 2 piles."],
       ["Color the flat shapes blue and the solid shapes red."], "“Flat shapes are like paper. Solid 3D shapes can be held and have faces.”",
       [{"k": "shapes2d", "shapes": ["circle", "triangle", "square"]}, S3("cube", "cylinder", "cone")]),
    _S(["Put the shapes in 2 hoops as in the picture.", "Roll each one: one hoop rolls, the other does not."], ["Write “flat” or “curved” under each hoop."],
       "“The colors and sizes are mixed. One hoop has only flat faces; the other has a curved surface.”", [S3("cube", "cuboid", "square pyramid", "sphere", "cone")]),
    _S(["Hold 2 balls, a die and a can. Which are round all over? The balls."], ["Ring each ball. A can is a cylinder, not a sphere."],
       "“A sphere is round all over. A can has flat faces too, so it is a cylinder.”", [S3("sphere", "cube", "cylinder")]),
]): _add(p, s)
for p, s in zip(L["exit"], [odd("cone", "cube", 2), roll(["ball", "dice", "can"], ["the ball", "the can"])]): _add(p, s)

L["warm4_guides"] = [
    _lgd(intro="In this box we count in 5s.", steps=["Read 5, 10.", "Say 5 more: 15.", "Check: 20 comes next."], point="Counting in 5s adds 5 each time, 1 hand at a time.",
         ell="Frame: “After 10 comes ___.”", tier2="Show 1 hand for each 5.", watch="Writing 11. Response: “5 more, not 1 more.”",
         tools=[{"k": "hundred", "window": [1, 20], "multiples": 5}],
         support=_S(["Hold up hands: 1 hand 5, 2 hands 10, 3 hands 15."], ["Hundred square 1 to 20: jump in 5s."], "“Each hand is 5 more: 5, 10, 15, 20.”",
                    [{"k": "hundred", "window": [1, 20], "multiples": 5}, {"k": "fingers", "n": 10}])),
    _lgd(intro="In this box we add 5 and 5.", steps=["Show 5 fingers.", "Show 5 more.", "Count all: 10.", "Write 10."], point="5 and 5 fill a ten frame: 10.",
         ell="Frame: “5 and 5 make ___.”", tier2="Use 2 hands.", watch="Writing 55. Response: “Count both hands.”", tools=[{"k": "tenframe", "count": 5, "count2": 5}],
         support=_S(["Put 5 red and 5 yellow counters on a ten frame."], ["Draw a full ten frame: 2 rows of 5."], "“2 rows of 5 fill the frame: 10.”", [{"k": "tenframe", "count": 5, "count2": 5}])),
    _lgd(intro="In this box we find the cube.", steps=["Look at each shape.", "A cube has square faces, like a die.", "Circle B."], point="A cube has 6 square faces.",
         ell="Frame: “B is a cube.”", tier2="Hold a real dice.", watch="Circling the sphere. Response: “Does it have flat square faces?”", tools=[S3("sphere", "cube", "cone")],
         support=_S(["Hold a die. Feel the flat square faces.", "Find the picture that looks like the dice."], ["Trace a square face on the cube picture."], "“A cube is like a die: all square faces.”",
                    [S3("sphere", "cube", "cone")])),
    _lgd(intro="In this box we find the greater number.", steps=["Read 15 and 51.", "15 has 1 ten. 51 has 5 tens.", "Circle 51."], point="The tens tell more: 5 tens is more than 1 ten.",
         ell="Frame: “51 is greater than 15.”", tier2="Build both with ten rods and cubes.", watch="Circling 15. Response: “How many tens in each?”",
         tools=[{"k": "compare", "a": 15, "b": 51}],
         support=_S(["Build 15: 1 ten rod and 5 cubes. Build 51: 5 ten rods and 1 cube.", "51 has more."], ["Find 15 and 51 on a hundred square: 51 is further on."],
                    "“51 has 5 tens; 15 has only 1 ten. So 51 is greater.”", [{"k": "compare", "a": 15, "b": 51}, {"k": "bundles", "tens": 5, "ones": 1}])),
]

# ---------- best tools (27 Nov; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# Sorting solids and saying the rule (name, flat faces or a curved surface, rolls or stacks): the sorter with the
# problem's solids in labelled hoops first; the 3D shapes tool with the same solids (turn them, tap the faces and the
# curved surface) second; the faces laid out flat (faces2d: an all-flat solid stacks, a curved one rolls) third.
from lessons import set_best, set_support_tools  # noqa: E402
SO = lambda items, groups: {"k": "sorter", "items": items, "groups": groups}
S3 = lambda *s: {"k": "shapes3d", "shapes": list(s), "show": ["faces"]}
F2 = lambda *s: {"k": "shapes3d", "shapes": list(s), "show": ["faces2d"]}
FC = ["only flat faces", "curved surface"]
set_best(L, {
    "warm": [
        [{"k": "hundred", "window": [1, 20], "multiples": 5}, {"k": "fingers", "n": 10}, {"k": "numberline", "from": 0, "to": 20, "step": 5, "jumps": [[0, 5, "+5"], [5, 10, "+5"], [10, 15, "+5"]]}],
        [{"k": "tenframe", "count": 5, "count2": 5}, {"k": "fingers", "n": 10}, {"k": "cube", "towers": [5, 5]}],
        [S3("sphere", "cube", "cone"), F2("cube"), {"k": "dice", "n": 1, "value": 6}],
        [{"k": "bundles", "tens": 5, "ones": 1}, {"k": "compare", "a": 15, "b": 51}, {"k": "hundred", "shade": [15, 51]}],
    ],
    "prereq": [
        [S3("sphere", "cylinder"), SO(["sphere", "cylinder"], ["round all over", "not round all over"])],
        [S3("cylinder", "cube"), F2("cylinder", "cube")],
        [S3("cube", "sphere"), SO(["cube", "sphere"], ["rolls", "does not roll"])],
    ],
    "ido": [[SO(["A ball", "B box", "C can", "D dice"], FC), S3("sphere", "cuboid", "cylinder", "cube"), F2("sphere", "cuboid", "cylinder", "cube")]],
    "wedo": [
        [SO(["cube", "cube", "sphere", "cube"], ["cubes", "not a cube"]), S3("cube", "sphere"), F2("cube", "sphere")],
        [SO(["A box", "B ball", "C dice"], ["stacks", "does not stack"]), S3("cuboid", "sphere", "cube"), F2("cuboid", "sphere", "cube")],
        [SO(["red cone", "blue cone", "red cylinder", "blue cylinder"], ["cones", "cylinders"]), S3("cone", "cylinder"), F2("cone", "cylinder")],
        [S3("cylinder"), F2("cylinder"), {"k": "objects", "items": [{"kind": "cup", "n": 1}]}],
    ],
    "youdo": [
        [SO(["cylinder", "cuboid", "cylinder"], ["cylinders", "not a cylinder"]), S3("cylinder", "cuboid"), F2("cylinder", "cuboid")],
        [SO(["A can", "B box", "C ball"], ["rolls", "does not roll"]), S3("cylinder", "cuboid", "sphere"), {"k": "objects", "items": [{"kind": "cup", "n": 1}, {"kind": "cube", "n": 1}, {"kind": "ball", "n": 1}]}],
        [SO(["sphere", "sphere", "cube"], ["spheres", "not a sphere"]), S3("sphere", "cube", "cone"), F2("sphere", "cube")],
        [SO(["A cone", "B cube", "C cylinder", "D pyramid"], FC), S3("cone", "cube", "cylinder", "square pyramid"), F2("cone", "cube", "cylinder", "square pyramid")],
        [S3("cone", "square pyramid", "cuboid"), F2("cone", "square pyramid"), SO(["party hat", "tent", "box"], ["cone", "not a cone"])],
        [SO(["circle", "cube", "triangle", "cylinder", "square", "cone"], ["flat", "solid"]), S3("cube", "cylinder", "cone"), {"k": "shapes2d", "shapes": ["circle", "triangle", "square"]}],
        [SO(["cube", "cuboid", "pyramid", "sphere", "cone"], FC), S3("cube", "cuboid", "square pyramid", "sphere", "cone"), F2("cube", "cuboid", "square pyramid", "sphere", "cone")],
        [SO(["A ball", "B dice", "C ball", "D can"], ["spheres", "not spheres"]), S3("sphere", "cube", "cylinder")],
    ],
    "exit": [[SO(["cone", "cone", "cube"], ["cones", "not a cone"]), S3("cone", "cube"), F2("cone", "cube")],
             [SO(["A ball", "B dice", "C can"], ["rolls", "does not roll"]), S3("sphere", "cube", "cylinder"), {"k": "objects", "items": [{"kind": "ball", "n": 1}, {"kind": "cube", "n": 1}, {"kind": "cup", "n": 1}]}]],
})
set_support_tools(L, {
    "warm": [
        ({"k": "fingers", "n": 10}, {"k": "hundred", "window": [1, 20], "multiples": 5}),
        ({"k": "tenframe", "count": 5, "count2": 5}, {"k": "tenframe", "count": 10}),
        ({"k": "dice", "n": 1, "value": 6}, F2("cube")),
        ({"k": "bundles", "tens": 1, "ones": 5}, {"k": "hundred", "shade": [15, 51]}),
    ],
    "prereq": [(S3("sphere", "cylinder"), S3("sphere", "cylinder")), (S3("cylinder", "cube"), F2("cylinder")), (S3("cube", "sphere"), S3("cube", "sphere"))],
    "ido": [(SO(["A ball", "B box", "C can", "D dice"], FC), S3("sphere", "cuboid", "cylinder", "cube"))],
    "wedo": [(S3("cube", "sphere"), SO(["cube", "cube", "sphere", "cube"], ["cubes", "not a cube"])), (S3("cuboid", "sphere", "cube"), F2("cuboid", "cube")),
             (SO(["red cone", "blue cone", "red cylinder", "blue cylinder"], ["cones", "cylinders"]), S3("cone", "cylinder")), (S3("cylinder"), F2("cylinder"))],
    "youdo": [(S3("cylinder", "cuboid"), SO(["cylinder", "cuboid", "cylinder"], ["cylinders", "not a cylinder"])),
              ({"k": "objects", "items": [{"kind": "cup", "n": 1}, {"kind": "cube", "n": 1}, {"kind": "ball", "n": 1}]}, S3("sphere", "cylinder", "cube")),
              (S3("sphere", "cube"), SO(["sphere", "sphere", "cube"], ["spheres", "not a sphere"])),
              (SO(["A cone", "B cube", "C cylinder", "D pyramid"], FC), S3("cone", "cube", "cylinder", "square pyramid")),
              (S3("cone", "square pyramid", "cuboid"), F2("cone", "square pyramid", "cuboid")),
              (SO(["circle", "cube", "triangle", "cylinder", "square", "cone"], ["flat", "solid"]), [{"k": "shapes2d", "shapes": ["circle", "triangle", "square"]}, S3("cube", "cylinder", "cone")]),
              (S3("cube", "cuboid", "square pyramid", "sphere", "cone"), SO(["cube", "cuboid", "pyramid", "sphere", "cone"], ["flat", "curved"])),
              (S3("sphere", "cube", "cylinder"), SO(["A ball", "B dice", "C ball", "D can"], ["spheres", "not spheres"]))],
    "exit": [(S3("cone", "cube"), SO(["cone", "cone", "cube"], ["cones", "not a cone"])), ({"k": "objects", "items": [{"kind": "ball", "n": 1}, {"kind": "cube", "n": 1}, {"kind": "cup", "n": 1}]}, S3("sphere", "cube", "cylinder"))],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[10, 15, 20], answer=15, correct_when='Shows the 15 card: 15', tool={'k': 'hundred', 'window': [1, 20], 'multiples': 5}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 (fingers or the 10 card): 10', tool={'k': 'tenframe', 'count': 5, 'count2': 5}),
        dict(mode='point', prompt='Point to the cube.', at=2, correct_when='Points to B', tool={'k': 'shapes3d', 'shapes': ['sphere', 'cube', 'cone'], 'show': ['faces']}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[15, 51], answer=51, correct_when='Points to or taps 51: 51', tool={'k': 'bundles', 'tens': 5, 'ones': 1}),
    ],
    "prereq": [
        dict(mode='point', prompt='Point to the sphere.', at=2, correct_when='Points to B', tool={'k': 'shapes3d', 'shapes': ['sphere', 'cylinder'], 'show': ['faces']}),
        dict(mode='point', prompt='Point to the cylinder.', at=1, correct_when='Points to A', tool={'k': 'shapes3d', 'shapes': ['cylinder', 'cube'], 'show': ['faces']}),
        dict(mode='point', prompt='Point to the one that rolls.', at=2, correct_when='Points to B', tool={'k': 'shapes3d', 'shapes': ['cube', 'sphere'], 'show': ['faces']}),
    ],
    "ido": [
        dict(mode='sort', prompt='Move each one to its group.', groups={'only flat faces': ['B', 'D'], 'curved surface': ['A', 'C']}, correct_when='Sorts them: only flat faces: B, D · curved surface: A, C', tool={'k': 'sorter', 'items': ['A ball', 'B box', 'C can', 'D dice'], 'groups': ['only flat faces', 'curved surface']}),
    ],
    "wedo": [
        dict(mode='point', prompt='Point to the odd one out.', at=3, correct_when='Points to C, the sphere', tool={'k': 'sorter', 'items': ['cube', 'cube', 'sphere', 'cube'], 'groups': ['cubes', 'not a cube']}),
        dict(mode='point', prompt='Point to the objects that stack.', correct_when='Points to A and C', tool={'k': 'sorter', 'items': ['A box', 'B ball', 'C dice'], 'groups': ['stacks', 'does not stack']}),
        dict(mode='say', prompt='Tell me: what is the rule?', frame='by name: cones and ___.', correct_when='Says it (or points while the adult says it): b) by name: cones and cylinders', tool={'k': 'sorter', 'items': ['red cone', 'blue cone', 'red cylinder', 'blue cylinder'], 'groups': ['cones', 'cylinders']}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Khadija right?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): False. A turned cylinder is still a cylinder.', tool={'k': 'shapes3d', 'shapes': ['cylinder'], 'show': ['faces']}),
    ],
    "youdo": [
        dict(mode='point', prompt='Point to the odd one out.', at=2, correct_when='Points to B, the rectangular prism', tool={'k': 'sorter', 'items': ['cylinder', 'cuboid', 'cylinder'], 'groups': ['cylinders', 'not a cylinder']}),
        dict(mode='point', prompt='Point to the objects that roll.', correct_when='Points to A and C', tool={'k': 'sorter', 'items': ['A can', 'B box', 'C ball'], 'groups': ['rolls', 'does not roll']}),
        dict(mode='point', prompt='Point to the shape in the wrong group.', correct_when='Points to the cube in the spheres hoop', tool={'k': 'sorter', 'items': ['sphere', 'sphere', 'cube'], 'groups': ['spheres', 'not a sphere']}),
        dict(mode='sort', prompt='Move each one to its group.', groups={'only flat faces': ['B', 'D'], 'curved surface': ['A', 'C']}, correct_when='Sorts them: only flat faces: B, D · curved surface: A, C', tool={'k': 'sorter', 'items': ['A cone', 'B cube', 'C cylinder', 'D pyramid'], 'groups': ['only flat faces', 'curved surface']}),
        dict(mode='point', prompt='Point to the object that is a cone.', at=2, correct_when='Points to B (the party hat)', tool={'k': 'shapes3d', 'shapes': ['cone', 'square pyramid', 'cuboid'], 'show': ['faces']}),
        dict(mode='sort', prompt='Move each one to its group.', groups={'blue': ['A', 'C', 'E'], 'red': ['B', 'D', 'F']}, correct_when='Sorts them: Blue: A, C, E (flat). Red: B, D, F (solid).', tool={'k': 'sorter', 'items': ['circle', 'cube', 'triangle', 'cylinder', 'square', 'cone'], 'groups': ['flat', 'solid']}),
        dict(mode='say', prompt='Tell me: what is the rule?', frame='flat faces or curved ___.', correct_when='Says it (or points while the adult says it): b) flat faces or curved surface', tool={'k': 'sorter', 'items': ['cube', 'cuboid', 'pyramid', 'sphere', 'cone'], 'groups': ['only flat faces', 'curved surface']}),
        dict(mode='build', prompt='Use the sorting hoops to show a ring around all the spheres.', correct_when='Builds it: A and C (the balls)', tool={'k': 'sorter', 'items': ['A ball', 'B dice', 'C ball', 'D can'], 'groups': ['spheres', 'not spheres']}),
    ],
    "exit": [
        dict(mode='point', prompt='Point to the odd one out.', at=3, correct_when='Points to C, the cube', tool={'k': 'sorter', 'items': ['cone', 'cone', 'cube'], 'groups': ['cones', 'not a cone']}),
        dict(mode='point', prompt='Point to the objects that roll.', correct_when='Points to A and C', tool={'k': 'sorter', 'items': ['A ball', 'B dice', 'C can'], 'groups': ['rolls', 'does not roll']}),
    ],
})
