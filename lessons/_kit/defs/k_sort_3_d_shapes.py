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

CURVED, FLAT = "curved surface", "flat faces"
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
        dict(wide=True, prompt="Sort the objects. " + LET, svg=OBJ(["ball", "box", "can", "dice"]),
             work=vis(hoops3([[], []], [FLAT, CURVED], w=250, h=150)), a=f"{FLAT}: B, D · {CURVED}: A, C",
             notes="Name each shape: ball is a sphere, box is a cuboid, can is a cylinder, dice is a cube. Feel for a curved surface. The can has a curved surface too."),
    ],
    wedo=[
        dict(prompt="Circle the odd one out.", svg=row3([("cube", "red"), ("cube", "blue"), ("sphere", "yellow"), ("cube", "green")], per=2, size=80),
             a="C, the sphere", notes="3 are cubes with flat faces. The sphere has a curved surface. Colors do not matter."),
        dict(prompt="Which objects stack? Circle all.", svg=OBJ(["box", "ball", "dice"]), work=choices(["A", "B", "C"]), a="A and C",
             notes="Flat faces stack. The ball rolls off."),
        dict(prompt="What is the rule? Circle 1 answer.", svg=hoops3([[("cone", "red"), ("cone", "blue")], [("cylinder", "green"), ("cylinder", "yellow")]], ["", ""], w=230, h=220, size=84, write=False),
             work=mc(["by color", "by name", "by size"]), a="b) by name: cones and cylinders",
             notes="Colors are mixed in each hoop, so the rule is not color. All cones here, all cylinders there."),
        dict(prompt="Tiny says: “The can is on its side, so it is not a cylinder.” Circle True or False.", svg=side_can(), work=TF,
             a="False. A turned cylinder is still a cylinder.", notes="Turn a real can. It has the same faces and the same curved surface."),
    ],
    youdo=[
        dict(stars=1, prompt="Circle the odd one out.", svg=row3([("cylinder", "teal"), ("cuboid", "teal"), ("cylinder", "teal")], size=86), a="B, the cuboid"),
        dict(stars=1, prompt="Which objects roll? Circle all.", svg=OBJ(["can", "box", "ball"]), work=choices(["A", "B", "C"]), a="A and C"),
        dict(stars=1, prompt="Circle the shape in the wrong group.", svg=hoops3([[("sphere", "red"), ("sphere", "blue"), ("cube", "red")], [("cone", "green"), ("cone", "yellow")]], ["spheres", "cones"], w=230, h=170, size=56),
             a="the cube in the spheres hoop"),
        dict(stars=2, wide=True, prompt="Sort the shapes. " + LET, svg=row3([("cone", "orange"), ("cube", "purple"), ("cylinder", "green"), ("pyramid", "yellow")], size=80),
             work=vis(hoops3([[], []], [FLAT, CURVED], w=250, h=150)), a=f"{FLAT}: B, D · {CURVED}: A, C"),
        dict(stars=2, prompt="Circle the object that is a cone.", svg=OBJ(["tent", "hat", "box"]), work=choices(["A", "B", "C"]), a="B (the party hat)"),
        dict(stars=2, wide=True, prompt="Color the flat shapes blue. Color the solid shapes red.",
             svg=mixrow([("flat", "circle"), ("solid", "cube"), ("flat", "triangle"), ("solid", "cylinder"), ("flat", "square"), ("solid", "sphere")], size=74, per=6),
             a="Blue: A, C, E (flat). Red: B, D, F (solid)."),
        dict(stars=3, prompt="What is the rule? Circle 1 answer.", svg=hoops3([[("cube", "red"), ("cuboid", "green"), ("pyramid", "blue")], [("sphere", "red"), ("cone", "yellow")]], ["", ""], w=240, h=230, size=70, write=False),
             work=mc(["by color", "flat or curved", "by size"]), a="b) flat faces or curved surface"),
        dict(stars=3, prompt="Draw a ring round all the spheres.", svg=OBJ(["ball", "dice", "ball", "can"], gap=24), a="A and C (the balls)"),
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
    ido_watch=["<b>Puts the can with flat faces:</b> “Run your finger round the side. Curved?”", "<b>Sorts by color:</b> “Look at the shape, not the color.”"],
    talk="Partner A chooses a rule and sorts; partner B guesses the rule. Swap.",
    wedo_watch=["<b>Agrees with Tiny:</b> “Turn it. Is it still a cylinder?”", "<b>Says the rule is color:</b> “Are all the colors the same in a hoop?”"],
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
        N("In this problem we check Tiny.", "A cylinder on its side is still a cylinder: same faces, same curved surface.", ["Turn a real can.", "Still a cylinder.", "Circle False."],
          "Frame: “It is still a cylinder.”", "Turn a real can in your hands.", "Circling True. Response: “Did the shape change?”", tools=[S3("cylinder")]),
    ],
    "youdo": [
        N("In this problem we find the odd one out.", "2 cylinders and a cuboid: the cuboid.", ["1. Name each shape.", "2. Find the different one.", "3. Circle B."],
          "Frame: “The cuboid is the odd one out.”", "Real solids.", "Circling a cylinder. Response: “Which is different?”", tell="“Look at the shape, not the color.”", tools=[S3("cylinder", "cuboid")]),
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
          tools=[{"k": "shapes2d", "shapes": ["circle", "triangle", "square"]}, S3("cube", "cylinder", "sphere")]),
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
