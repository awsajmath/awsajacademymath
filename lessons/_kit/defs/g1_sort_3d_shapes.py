"""G1 · Sort 3D shapes.
Sources: WRM Y2 Autumn Block 3 Step 11 teaching slides, worksheet, TA pre-teach, answers, true or false, and its Guide D
teaching guide (Curriculum Hub). Students sort by a property (curved surface, rolls, number of faces or vertices), find
the odd one out and say why. Pictures: lettered solids and labeled sorting hoops; students write the letters in the hoops
(bigger and calmer than drawing lines). Vertex counts follow WRM: cone 1, sphere and cylinder 0."""
import svg
from lessons import BOX, SBOX, yes_no, choices, _gd
from defs._g1_shapes import pic, frame, GAP, ISO, _F, INK
from defs._cc_b1 import w4
from defs.g1_count_vertices_on_3d_shapes import vsolid, vsolids, place, _dims, W, S3, S3s


def mh(s, mm):
    """keep a picture big on the sheet (min-height beats the sheet's picture cap)."""
    return s.replace("<svg ", f"<svg style=\"min-height:{mm}mm\" ", 1)

COLS = ["blue", "orange", "green", "purple", "yellow", "pink", "red", "teal"]


def shoops(labels, groups=None, w=300, h=210, gap=30, size=70, per=3, colors=None, write=None):
    """labeled sorting hoops. labels: text or None (a blank label to write on).
    groups: one list of solid kinds per hoop (or None: empty hoops to write letters in)."""
    pad, top = 8, 28
    body = ""
    k = 0
    for n, lab in enumerate(labels):
        cx = pad + w / 2 + n * (w + gap)
        cy = top + h / 2 + 6
        body += f'<ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="{w/2:.1f}" ry="{h/2:.1f}" fill="white" stroke="{INK}" stroke-width="3"/>'
        tw = max(130, 14 * len(lab or "") + 30)
        body += f'<rect x="{cx-tw/2:.1f}" y="{top-20:.1f}" width="{tw}" height="42" rx="10" fill="white" stroke="{INK}" stroke-width="2.4"/>'
        if lab:
            body += f'<text x="{cx:.1f}" y="{top+9:.1f}" {_F} font-size="25" font-weight="700" text-anchor="middle">{lab}</text>'
        if groups and groups[n]:
            g = groups[n]
            rows = (len(g) + per - 1) // per
            cs = size + 14
            for i, kind in enumerate(g):
                c, r = i % per, i // per
                inrow = min(per, len(g) - r * per)
                s = vsolid(kind, size, (colors or COLS)[k % len(colors or COLS)], pad=4)
                k += 1
                sw, sh = _dims(s)
                f = min(1, (size + 8) / max(sw, sh))
                gx = cx - inrow * cs / 2 + c * cs + (cs - sw * f) / 2
                gy = cy - rows * cs / 2 + r * cs + 14 + (cs - sh * f) / 2
                body += place(s, gx, gy, sw * f, sh * f)
    Wd = pad * 2 + len(labels) * w + (len(labels) - 1) * gap
    s = svg._svg(round(Wd), round(top + h + 16), body)
    if write is None:
        write = not groups or any(l is None for l in labels)
    return W(s) if write else s


def sortpic(kinds, labels, colors=None, size=125):
    """lettered solids (rows of 3) on the left and two labeled empty hoops on the right:
    students write the letters in the hoops. Use on a wide problem."""
    colors = colors or COLS
    rows = [vsolids(kinds[i:i + 3], size, colors[i:i + 3], gap=22, start=i, cw_min=size + 20) for i in range(0, len(kinds), 3)]
    left = svg.stack(*rows, gap=6) if len(rows) > 1 else rows[0]
    s = W(svg.side_by_side(left, shoops(labels, None, w=250, h=270, gap=24, write=False), gap=30))
    return s.replace('<svg ', '<svg style="min-height:58mm" ', 1)


S3all = lambda *k: {"k": "shapes3d", "shapes": list(k)}
NM = {"cube": "cube", "cuboid": "cuboid", "tall": "cuboid", "pyramid": "square pyramid", "tetra": "triangular pyramid",
      "prism": "triangular prism", "cylinder": "cylinder", "cone": "cone", "sphere": "sphere", "hexprism": "hexagonal prism"}
T3 = lambda *k: {"k": "shapes3d", "shapes": [NM[x] for x in k]}

W4, WARM = w4([
    dict(q='<p class="big">10 − 4 =</p>', a="6", slide="10 − 4 = ___", strand="Subtract facts", when="fluency", calc=True),
    dict(q=f'Is this shape a triangle?<div class="vis">{pic(ISO, 110, "yellow", write=False)}</div>{yes_no()}', a="Yes",
         slide="Is this shape a triangle? Yes or no?", strand="Shape", when="last week"),   # off-grade audit 27 Nov: was a line of symmetry (4.G.A.3)
    dict(q=f'Count in fives.<p class="big">30, 35, {SBOX}</p>', a="40", slide="Count in 5s: 30, 35, ___", strand="Counting", when="last term"),
    dict(q='<p class="big">8 + 5 =</p>', a="13", slide="8 + 5 = ___", strand="Add within 20", when="last month", calc=True),   # 27 Nov: was 58 − 23 (2-digit, not a review item)
])

L = dict(
    id="G1_Sort_3D_shapes", warm_h=30, check_h=46,
    tools=["shapes3d", "objects", "counters", "timer"],
    grade="Grade 1",
    title="Sort 3D shapes",
    ican="I can sort 3D shapes into groups and say the rule.",
    ccss="1.G.A.1, K.G.B.4",
    wrm="WRM Year 2 · Autumn Block 3 · Step 11",
    warm_domains=["Subtract facts", "Shape", "Counting", "Subtract 2-digit numbers"],
    warm4=W4, warm=WARM,
    prereq=[
        dict(q=f'Which is a cone? <div class="vis">{vsolids(["cylinder", "cone", "pyramid"], 60, ["orange", "green", "blue"])}</div>{choices(["A", "B", "C"])}', a="B", slide="Which is a cone: A, B or C?"),
        dict(q=f'How many faces? <div class="vis">{vsolid("cube", 70, "yellow")}</div><p class="big">{SBOX}</p>', a="6", slide="How many faces does a cube have?"),
        dict(q=f'How many vertices? <div class="vis">{vsolid("pyramid", 70, "purple")}</div><p class="big">{SBOX}</p>', a="5", slide="How many vertices does a square-based pyramid have?"),
    ],
    intro=dict(
        vocab=[("sort", "put shapes into groups by a rule"), ("curved surface", "a round surface, not flat"), ("odd one out", "the one that is different")],
        svg=shoops(["curved surface", "no curved surface"], [["sphere", "cylinder", "cone"], ["cube", "pyramid", "prism"]], write=False),
        rule="Pick a rule. Look at each shape: count or feel. Put it in the group that fits.",
        stem="The ___ goes in this group because it has ___.",
    ),
    ido=[
        dict(prompt="Sort: curved surface or no curved surface.", wide=True,
             svg=sortpic(["cube", "cylinder", "sphere", "cuboid", "cone"], ["curved surface", "no curved surface"]),
             a="curved surface: B, C, E · no curved surface: A, D",
             notes="SAY: 'Our rule: does the shape have a curved surface?' Feel a real can: the side is curved. Point to A, the cube: all faces flat, so no curved surface. Write A in that hoop. Do B to E. Students say: 'The cone goes in this group because it has a curved surface.'"),
        dict(prompt="Circle the odd one out.", svg=vsolids(["cylinder", "tall", "cylinder", "cylinder"], 90, ["green", "green", "green", "green"]),
             work=choices(["A", "B", "C", "D"]) + frame(f'The odd one out is the {GAP}.'), a="B. The odd one out is the rectangular prism. It is the only one with no curved surface.",
             notes="ASK: 'What is the same about 3 of the shapes?' They are cylinders: they have a curved surface. SAY: 'The rectangular prism is the odd one out because it is the only one with no curved surface.' ASK: 'Is there another answer?' (D is lying down, but it is still a cylinder.)"),
    ],
    wedo=[
        dict(prompt="Check off the shape that can go in the group.", svg=svg.side_by_side(shoops(["has a curved surface"], [["sphere", "cylinder"]], w=280, h=200, write=False),
                                                                         vsolids(["pyramid", "cone", "tetra"], 80, ["red", "yellow", "blue"]), gap=30),
             work=choices(["A", "B", "C"]), a="B, the cone",
             notes="ASK: 'What is the rule for this group?' A curved surface. Feel each shape: the pyramids have flat faces only. The cone has a curved surface, so it goes in the group."),
        dict(prompt="Are all the shapes in the right group?", wide=True,
             svg=mh(shoops(["fewer than 6 vertices", "6 or more vertices"], [["sphere", "cylinder"], ["cube", "pyramid", "prism"]], w=310, h=200, size=72, write=False), 50),
             work=yes_no() + frame(f'The {GAP} is in the wrong group.'), a="No. The square-based pyramid has 5 vertices. It goes in fewer than 6 vertices.",
             notes="Count the vertices of every shape: sphere 0, cylinder 0, cube 8, pyramid 5, prism 6. ASK: 'Is 5 fewer than 6?' Yes, so the pyramid is in the wrong group. SAY: 'Count, do not guess by the look.'"),
        dict(prompt="Sort: fewer than 6 faces or 6 faces.", wide=True,
             svg=sortpic(["cube", "pyramid", "cuboid", "tetra", "prism"], ["fewer than 6 faces", "6 faces"]),
             a="fewer than 6 faces: B, D, E · 6 faces: A, C",
             notes="Count the faces of each shape with a real one: cube 6, pyramid 5, rectangular prism 6, triangle-based pyramid 4, prism 5. ASK: 'Why are the cube and the rectangular prism in the same group again?' They both have 6 faces, 12 edges and 8 vertices."),
        dict(prompt="Sort: rolls or does not roll.", wide=True,
             svg=sortpic(["cube", "sphere", "pyramid", "cylinder", "cuboid", "cone"], ["rolls", "does not roll"]),
             a="rolls: B, D, F · does not roll: A, C, E",
             notes="Try it with real shapes on a tray. SAY: 'A shape rolls on its curved surface.' Sphere, cylinder and cone roll. Cube, pyramid and rectangular prism only slide: all their faces are flat. ASK: 'Which shapes can also stack?' (The cylinder: on its flat face.)"),
    ],
    youdo=[
        dict(stars=1, prompt="Circle the odd one out.", svg=mh(vsolids(["pyramid", "pyramid", "pyramid", "cone"], 90, ["blue", "blue", "blue", "blue"]), 30),
             work=choices(["A", "B", "C", "D"]), a="D, the cone"),
        dict(stars=1, prompt="Circle the odd one out.", svg=mh(vsolids(["cube", "cube", "sphere"], 100, ["purple", "purple", "purple"]), 32),
             work=choices(["A", "B", "C"]), a="C, the sphere"),
        dict(stars=1, wide=True, prompt="Circle the shapes with a curved surface.", svg=vsolids(["cylinder", "cube", "cone", "pyramid"], 90, ["orange", "blue", "green", "pink"], gap=24),
             work=choices(["A", "B", "C", "D"]), a="A (cylinder) and C (cone)"),
        dict(stars=2, prompt="How have the shapes been sorted? Circle the rule.", svg=mh(shoops([None], [["cylinder", "sphere", "cone"]], w=320, h=200, write=False), 40),
             work=choices(["curved surface", "8 vertices", "6 faces"]), a="curved surface"),
        dict(stars=2, wide=True, prompt="Khawla sorted these. Is Khawla right?",
             svg=mh(shoops(["rolls", "does not roll"], [["sphere", "cylinder", "cube"], ["pyramid", "cuboid"]], w=270, h=190, size=64, write=False), 42),
             work=yes_no() + frame(f'The {GAP} is in the wrong group.'), a="No. The cube does not roll."),
        dict(stars=2, prompt="Which group does this prism go in? Circle it.", svg=vsolid("prism", 150, "teal"),
             work=choices(["fewer than 6 vertices", "6 or more vertices"]), a="6 or more vertices (a triangular prism has 6)"),
        dict(stars=3, wide=True, prompt="Make your own rule. Write the labels. Sort.",
             svg=sortpic(["cube", "pyramid", "sphere", "prism", "tetra", "cuboid"], [None, None]),
             a="e.g. has a triangle face: B, D, E · no triangle face: A, C, F (or curved surface: C · no curved surface: A, B, D, E, F)"),
        dict(wide=True, stars=3, prompt="Khadija asks: “Why are the cube and the rectangular prism always in the same group?” Complete.",
             svg=vsolids(["cube", "cuboid"], 110, ["yellow", "blue"], letters=False, names=True),
             work=frame(f'They both have {BOX} faces.') + frame(f'They both have {BOX} vertices.'), a="They both have 6 faces and 8 vertices (and 12 edges)."),
    ],
    exit=[
        dict(wide=True, prompt="Circle the odd one out.", svg=vsolids(["cube", "cuboid", "sphere"], 110, ["blue", "green", "red"], names=True),
             work=choices(["A", "B", "C"]) + frame(f'It is the only one with a {GAP}.'), a="C, the sphere. It is the only one with a curved surface."),
        dict(wide=True, prompt="Circle the shape that rolls.", svg=vsolids(["cuboid", "cylinder", "pyramid"], 110, ["orange", "purple", "green"]),
             work=choices(["A", "B", "C"]), a="B, the cylinder (it has a curved surface)"),
    ],
)

# ---------- Guide D (Y2 Aut B3 Step 11), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y2 · Autumn · Block 3 · Step 11 · Sort 3-D shapes"
L["guide_url"] = "https://drive.google.com/file/d/1bmj6Nfw-Bu_OQDZmM2E1jotzYgByaGE_/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>3D shapes can be sorted by a rule about the shape (curved surface, rolls, number of faces or vertices), and we say why: “The ___ goes in this group because it has ___.”</p>
<div class="dnm"><b>Do not miss:</b> sort by what you can feel or count, never by color or name alone. Count to check: the square-based pyramid has 5 vertices, not 6 or more.</div>
<h4>Key model</h4><p>Real 3D shapes placed in 2 labeled sorting hoops; the rule card stays on view.</p>
<h4>Avoid</h4><p>Sorting by color or size. A group with no rule. Formal Venn or Carroll diagrams.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Subtract facts, name a shape, count in 5s, subtract 2-digit numbers.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Name a cone.</li><li>Faces of a cube: 6.</li><li>Vertices of a square-based pyramid: 5.</li></ul>
<div class="dnm"><b>Gate:</b> if a student cannot name cube, rectangular prism, sphere, cylinder, cone and pyramid, or point to a face and a vertex, re-teach with real shapes first (instructional assistant pre-teach: 3 rectangular prisms and a cone, find the odd one out).</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>sort</b> = put shapes into groups by a rule</li><li><b>curved surface</b> = a round surface, not flat</li><li><b>odd one out</b> = the one that is different</li></ul>
<h4>Teacher words</h4><ul><li>“How can you sort these shapes?”</li><li>“Which group does this shape go in? How do you know?”</li><li>“Which shape is the odd one out? Why?”</li><li>“Is there another way to sort them?”</li></ul>
<h4>Routine</h4><p>Hold it, feel or count, place it, say the rule, check.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Sort by one clear rule: curved surface or no curved surface.</li><li>Odd one out: name the rule that makes it different.</li></ol>
<h4>Watch for</h4><ul><li><b>Sorting by color:</b> “Color is not about the shape. Feel it: flat or curved?”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A places a shape in a hoop, partner B says the rule with the stem; swap.</p>
<h4>Watch for</h4><ul><li><b>The pyramid in 6 or more vertices:</b> “Count: 4 at the bottom and 1 at the top. 5.”</li><li><b>Cube and rectangular prism in different groups:</b> “Count the faces of both: 6.”</li><li><b>The cube rolls (like a die):</b> “It tips over. No curved surface, so it does not roll.”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Real shapes and 2 hoops on every table. Check every student's first ★ problem within 2 minutes. Read each question aloud.</p>
<h4>Skip if overloaded</h4><p>Protect: odd one out and the curved surface sort, said with the stem. Leave the vertex sort, “make your own rule” and Khadija until one-rule sorting is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>Cube, rectangular prism, sphere: the sphere is the odd one out, the only one with a curved surface. Shows: sorts by a property and says why.</li></ul>
<h4>Show call</h4><p>Show a cube, a sphere and a cylinder. “Sort these into curved surface and no curved surface. Which is the odd one out, and why?” (The cube: the only one with no curved surface.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“The ___ goes in this group because it has ___.” “The ___ is the odd one out because it is the only one that ___.” “I sorted the shapes by ___.”</p><h4>Support</h4><p>Real 3D shapes, 2 hoops or string circles, rule cards, a feely bag.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    tier2="Read every box aloud. Allow cubes, a mirror and a hundred square.")
for p, g in zip(L["prereq"], [
    _gd(intro="In this problem we find the cone.", steps=["Look at A, B and C.", "A cone has 1 circle face and a point.", "Circle B."],
        tools=[T3("cylinder", "cone", "pyramid")],
        point="Name a cone.", say="“Which is a cone? How do you know?”", ell="Point to each shape as you say its name.",
        tier2="Hold a real cone, can and pyramid.", watch="Choosing the pyramid (it has a point too). Response: “Is the bottom a circle or a square?”",
        stuck="Gate: if naming 3D shapes is not secure, run the instructional assistant pre-teach first."),
    _gd(intro="In this problem we count the faces of a cube.", steps=["Touch a face.", "Turn the cube and touch each new face.", "Count: 6."],
        tools=[S3("cube", ["faces"])],
        point="A cube has 6 faces.", say="“Touch each face once.”", ell="Frame: “A cube has ___ faces.”",
        tier2="Put a sticky dot on each face of a real cube.", watch="Writing 3. Response: “Turn it. Count the faces at the back.”"),
    _gd(intro="In this problem we count the vertices of a square-based pyramid.", steps=["Count the bottom: 4.", "Count the top point: 1.", "Write 5."],
        tools=[S3("square pyramid")],
        point="A square-based pyramid has 5 vertices.", say="“Count the bottom, then the top.”", ell="Frame: “A pyramid has ___ vertices.”",
        tier2="Real pyramid and 5 stickers.", watch="Writing 4. Response: “Touch the point at the top.”"),
]): p["guide"] = g
L["learn_guide"] = _gd(intro="In this part we learn 3 words: sort, curved surface, odd one out.",
                       point="We sort by a rule about the shape: something we can feel or count.",
                       ell="Pre-teach 3 words: sort, curved surface, odd one out. Run a finger over a can (curved) and a box (flat); chorus each word.",
                       student="“The ___ goes in this group because it has ___.” Rehearse: choral, partner, on your own.",
                       tier2="Real shapes and 2 labeled hoops on the table; place, then say.")
for p, g in zip(L["ido"], [
    _gd(intro="In this problem we sort shapes by curved surface.",
        steps=["Read the 2 labels.", "Feel shape A: flat or curved?", "Write A in its hoop.", "Do B, C, D and E."],
        tools=[T3("cube", "cylinder", "sphere", "cuboid", "cone")],
        point="Sort by one rule: a curved surface or only flat faces.", say="“Does it have a curved surface?”", student="“The cone goes in this group because it has a curved surface.”",
        ell="Gesture: flat hand for flat, round hand for curved.", tier2="Move real shapes into real hoops first.",
        watch="Putting the cone in no curved surface because of its flat face. Response: “Does it have any curved surface? Then it goes in curved.”"),
    _gd(intro="In this problem we find the odd one out.",
        steps=["Look at all 4 shapes.", "What is the same about 3 of them?", "Find the one that is different.", "Say why."],
        tools=[T3("cylinder", "cuboid")],
        point="The odd one out is the only one that is different: the rectangular prism has no curved surface.", say="“What is the same about 3 of the shapes?”",
        student="“The rectangular prism is the odd one out because it is the only one with no curved surface.”",
        ell="Teach “odd one out” = the one that is different.", tier2="Real cylinders and one box; feel each.",
        watch="Choosing D because it lies down. Response: “Turn it up. Is it still a cylinder?”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="In this problem we find a shape for the curved surface group.",
        steps=["Read the rule.", "Feel A, B and C.", "Which one has a curved surface?", "Circle B."],
        tools=[T3("pyramid", "cone", "tetra")],
        point="Check each shape against the rule.", say="“What is the rule for this group?”", student="“The cone goes in this group because it has a curved surface.”",
        ell="Forced choice: “flat or curved?”", tier2="Feel each real shape.",
        watch="Choosing a pyramid because it looks like a cone. Response: “Feel it. Is any part curved?”"),
    _gd(intro="In this problem we check a sort by vertices.",
        steps=["Count the vertices of each shape.", "Write the number beside it.", "Check each number fits its label.", "Find the one in the wrong group."],
        tools=[T3("sphere", "cylinder", "cube", "pyramid", "prism")],
        point="Count to check a group: the pyramid has 5, fewer than 6.", say="“Is 5 fewer than 6?”", student="“The pyramid is in the wrong group. It has 5 vertices.”",
        ell="Teach “fewer than 6” on a number track.", tier2="Write the count by each shape first.",
        watch="Saying yes without counting. Response: “Count the pyramid's vertices.”"),
    _gd(intro="In this problem we sort shapes by faces.",
        steps=["Count the faces of each shape.", "Is it 6? Write it in 6 faces.", "Fewer? Write it in fewer than 6 faces."],
        tools=[T3("cube", "pyramid", "cuboid", "tetra", "prism")],
        point="Sort by counting faces; the cube and the rectangular prism both have 6.", say="“Why are the cube and the rectangular prism together again?”", student="“They both have 6 faces.”",
        ell="Frame: “The ___ has ___ faces.”", tier2="Sticky dots on each face of real shapes.",
        watch="Putting the prism in 6 faces. Response: “Count: 2 triangles and 3 rectangles. 5.”"),
    _gd(intro="In this problem we sort shapes: rolls or does not roll.",
        steps=["Push each real shape gently.", "Does it roll?", "Write the letter in its hoop."],
        tools=[T3("cube", "sphere", "pyramid", "cylinder", "cuboid", "cone")],
        point="A shape rolls on a curved surface; flat faces only slide.", say="“Why does it roll?”", student="“The sphere rolls because it has a curved surface.”",
        ell="Act out “roll” and “slide” with real shapes.", tier2="Test every shape on a tray.",
        watch="Saying the cube rolls (like a die in a game). Response: “It tips over. It does not roll: no curved surface.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem we find the odd one out.", steps=["Look at all 4 shapes.", "What is the same about 3?", "Circle the one that is different."],
        tools=[T3("pyramid", "cone")],
        point="The cone is the only one with a curved surface.", tell="“Look at the bottom of each shape.”",
        ell="Frame: “The ___ is the odd one out.”", tier2="Feel a real pyramid and a real cone.",
        watch="Thinking all 4 are the same. Response: “Is the bottom a square or a circle?”"),
    _gd(intro="In this problem we find the odd one out.", steps=["Look at all 3 shapes.", "What is the same about 2?", "Circle the one that is different."],
        tools=[T3("cube", "sphere")],
        point="The sphere is the only one with a curved surface.", tell="“All 3 are purple. Color is not the rule.”",
        ell="Frame: “The ___ is the odd one out because ___.”", tier2="Forced choice: “flat faces or curved?”",
        watch="Saying none (same color). Response: “Look at the shape, not the color.”"),
    _gd(intro="In this problem we find the shapes with a curved surface.", steps=["Look at each shape.", "Flat faces only, or a curved surface?", "Circle each one with a curved surface."],
        tools=[T3("cylinder", "cube", "cone", "pyramid")],
        point="The cylinder and the cone have a curved surface.", tell="“The cone has a flat face too, but it has a curved surface. There are 2 answers.”",
        ell="Students say “curved” or “flat” for each letter.", tier2="Do one shape at a time with the real shape.",
        watch="Putting the cylinder in no curved surface. Response: “Feel the side.”"),
    _gd(intro="In this problem we find the rule for a group.", steps=["Look at every shape in the hoop.", "What is the same about all of them?", "Circle the rule."],
        tools=[T3("cylinder", "sphere", "cone")],
        point="★★ Read a sort: all 3 have a curved surface.", tell="“The rule must fit every shape.”",
        ell="Read the 3 rules aloud.", tier2="Test each rule on one shape at a time.",
        watch="Circling 6 faces. Response: “Does a sphere have 6 faces?”"),
    _gd(intro="In this problem we check Khawla's sort.", steps=["Read the labels.", "Test each shape: does it roll?", "Find the shape in the wrong group."],
        tools=[T3("sphere", "cylinder", "cube", "pyramid", "cuboid")],
        point="★★ The cube does not roll: no curved surface.", tell="“Check every shape, even the ones that look right.”",
        ell="Frame: “The ___ is in the wrong group.”", tier2="Roll real shapes on a tray.",
        watch="Saying yes. Response: “Push a real cube. Does it roll?”"),
    _gd(intro="In this problem we choose a group for a triangular prism.", steps=["Count the front triangle: 3.", "Count the back triangle: 3.", "3 and 3 make 6.", "Is 6 fewer than 6? No. Circle 6 or more."],
        tools=[T3("prism")],
        point="★★ Count, then choose the group: 6 vertices goes in 6 or more.", tell="“6 goes in 6 or more.”",
        ell="Teach “6 or more” on a number track.", tier2="Write each count first, then sort the numbers.",
        watch="Putting the prism (6) in fewer than 6. Response: “Is 6 fewer than 6?”"),
    _gd(intro="In this problem we make our own rule.", steps=["Look at all the shapes.", "Pick a rule about the shape.", "Write the 2 labels.", "Sort the letters."],
        tools=[T3("cube", "pyramid", "sphere", "prism", "tetra", "cuboid")],
        point="★★★ Choose a rule, label the hoops, sort.", tell="“Pick a rule you can feel or count.”",
        ell="Frame: “I sorted the shapes by ___.”", tier2="Offer 2 rule cards: curved surface, triangle face.",
        watch="Sorting by color. Response: “Now sort by a rule about the shape.”", reveals="More than one answer. Skip if overloaded."),
    _gd(intro="In this problem we explain why the cube and rectangular prism go together.", steps=["Count the faces of each: 6.", "Count the vertices of each: 8.", "Write the numbers."],
        tools=[T3("cube", "cuboid")],
        point="★★★ A cube and a rectangular prism have the same number of faces, edges and vertices.", tell="“Count both shapes. Are the numbers the same?”",
        ell="Frame: “They both have ___ faces.”", tier2="Hold a real cube and a box together.",
        watch="Saying “they are the same shape”. Response: “Not the same shape. What numbers are the same?”", reveals="Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="In this problem we find the odd one out and say why.", steps=["Look at the 3 shapes.", "Circle the odd one out.", "Write why."],
        tools=[T3("cube", "cuboid", "sphere")],
        point="The sphere is the only one with a curved surface.", reveals="C. Sorts by a property and says why.", ell="Read the words aloud.",
        tier2="Allow real shapes on the desk.", watch="Choosing the cube or rectangular prism by size. Note it for tomorrow."),
    _gd(intro="In this problem we find the shape that rolls.", steps=["Look at each shape.", "Which has a curved surface?", "Circle it."],
        tools=[T3("cuboid", "cylinder", "pyramid")],
        point="A shape with a curved surface rolls.", reveals="B. Links rolling to a curved surface.", ell="Act out “roll”.",
        tier2="Allow real shapes.", watch="Choosing the pyramid. Note it; do not correct during the exit ticket."),
]): p["guide"] = g

L["student_intro"] = "In this lesson we will sort 3D shapes into groups. We will say the rule for each group."

# The sheet keeps 2 We Do (the renderer moves the rest to Extra Practice): keep the rolls sort and the vertex check.
L["wedo"] = [L["wedo"][i] for i in (3, 1, 2, 0)]


# ---- 27 Nov (content gaps): Visual / concrete support on every problem, warm-up box notes
from defs._gapg1 import S, add_support, warm_guides, W, TF, NL, BUN, HUND, COL, SH2, SH3  # noqa: E402
_SORTER = lambda a, b: {"k": "sorter", "mode": "venn", "labels": [a, b]}


def _hoops(rule_yes, rule_no, test, shapes, show=(), say=None):
    return S(["Put out real solid shapes.", f"Test each one: {test}", f"Put it in a hoop: {rule_yes} or {rule_no}."],
             [f"Draw 2 hoops. Label them {rule_yes} and {rule_no}.", "Write each letter in its hoop."],
             say or f"“Test it. Then sort it: {rule_yes} or {rule_no}.”", [SH3(shapes, show=show)])


def _odd(shapes, odd, why, show=()):
    return S(["Put out the real shapes.", f"Look at what they have the same. {why}", f"The {odd} is different: it is the odd one out."],
             ["Write what each shape has under it.", "Circle the one that does not match."], f"“{why}”", [SH3(shapes, show=show)])


add_support(L, {
    "prereq": [
        S(["Hold a cylinder, a cone and a pyramid.", "Feel for 1 point and 1 round face: the cone."], ["Draw a circle at the bottom and a point at the top."], "“A cone has 1 point and a round face.”",
          [SH3(["cylinder", "cone", "square pyramid"])]),
        S(["Hold a cube.", "Put a sticky note on each face.", "Count the notes: 6."], ["Draw the cube. Number the faces you see.", "3 more are at the back: 6."], "“A cube has 6 faces.”",
          [SH3("cube", show=["faces"])]),
        S(["Hold a square-based pyramid.", "Put a dot sticker on each corner (vertex).", "Count: 4 at the bottom, 1 at the top: 5."], ["Draw the pyramid.", "Dot each vertex. Count."],
          "“4 vertices at the bottom and 1 on top: 5.”", [SH3("square pyramid", show=["vertices"])]),
    ],
    "ido": [
        _hoops("curved surface", "no curved surface", "can it roll? Feel for a curved part.", ["cube", "cylinder", "sphere", "cuboid", "cone"], ["faces"]),
        _odd(["cylinder", "cuboid"], "cuboid", "3 have a curved surface. The rectangular prism has only flat faces."),
    ],
    "wedo": [
        _hoops("rolls", "does not roll", "push it gently on the table.", ["cube", "sphere", "square pyramid", "cylinder", "cuboid", "cone"]),
        S(["Put out the shapes in their groups.", "Count the vertices of each shape again.", "The pyramid has 5: it moves to fewer than 6."], ["Write the vertices under each shape.", "Check each one with the rule."],
          "“Check every shape with the rule.”", [SH3(["sphere", "cylinder", "cube", "square pyramid", "triangular prism"], show=["vertices"])]),
        _hoops("fewer than 6 faces", "6 faces", "put a sticky note on each face and count.", ["cube", "square pyramid", "cuboid", "triangular pyramid", "triangular prism"], ["faces"]),
        S(["Look at the group: what is the same?", "Each one has a point at the top.", "Test A, B and C: the cone has a point."], ["Write the rule under the group.", "Check off the shape that follows it."],
          "“Find the rule first.”", [SH3(["square pyramid", "cone", "triangular pyramid"], show=["vertices"])]),
    ],
    "youdo": [
        _odd(["square pyramid", "cone"], "cone", "3 are pyramids with flat faces. The cone has a curved surface."),
        _odd(["cube", "sphere"], "sphere", "2 are cubes. The sphere is round."),
        S(["Hold each shape.", "Try to roll it. Feel for a curved part.", "The cylinder and cone have one."], ["Color the curved parts on the pictures."], "“A curved surface can roll.”",
          [SH3(["cylinder", "cube", "cone", "square pyramid"], show=["faces"])]),
        S(["Hold the 3 shapes: cylinder, sphere, cone.", "What is the same? They all roll.", "They all have a curved surface."], ["Write what each one has under it."], "“They all have a curved surface.”",
          [SH3(["cylinder", "sphere", "cone"])]),
        S(["Put out the shapes in Khawla's groups.", "Push each one: does it roll?", "The cube does not roll: it is in the wrong group."], ["Write rolls or does not roll under each.", "Find the one in the wrong hoop."],
          "“Test each shape with the rule.”", [SH3(["sphere", "cylinder", "cube", "square pyramid", "cuboid"])]),
        S(["Hold a triangular prism (a tent shape).", "Put a dot on each vertex: 3 at the front, 3 at the back: 6."], ["Draw the prism. Dot each vertex."], "“6 vertices: 6 or more.”",
          [SH3("triangular prism", show=["vertices"])]),
        S(["Put out the 6 shapes.", "Pick a rule: a triangle face? A curved surface?", "Test each shape and sort it."], ["Draw 2 hoops. Write your rule on one, “not” on the other."],
          "“Choose a rule. Test every shape.”", [SH3(["cube", "square pyramid", "sphere", "triangular prism", "triangular pyramid", "cuboid"], show=["faces"])]),
        S(["Hold a cube and a rectangular prism.", "Count the faces: 6 and 6.", "Count the vertices: 8 and 8."], ["Draw both. Write faces and vertices under each."], "“Both have 6 faces and 8 vertices.”",
          [SH3(["cube", "cuboid"], show=["faces", "vertices"])]),
    ],
    "exit": [
        _odd(["cube", "cuboid", "sphere"], "sphere", "2 have flat faces. The sphere has a curved surface."),
        S(["Push each shape on the table.", "The cylinder rolls: it has a curved surface."], ["Color the curved part."], "“A curved surface rolls.”", [SH3(["cuboid", "cylinder", "square pyramid"])]),
    ],
})

warm_guides(L, [
    W("In this box we take 4 from 10.", ["Show 10 on a ten frame.", "Take away 4.", "Count what is left: 6."], "10 − 4 = 6, because 4 and 6 make 10.",
      "Frame: “10 − 4 = ___.”", "Use a ten frame and counters.", "Writing 14 (added). Response: “Take away means fewer.”", [TF(10), NL(0, 10, [10, 6, "−4"])],
      S(["Fill a ten frame with 10 counters.", "Take 4 off. Count: 6."], ["Draw a ten frame with 10 dots.", "Cross out 4."], "“4 and 6 make 10.”", [TF(10), NL(0, 10, [10, 6, "−4"])])),
    W("In this box we name a shape.", ["Count the straight sides: 3.", "Count the corners: 3.", "3 sides and 3 corners: a triangle. Yes."], "A triangle has 3 straight sides and 3 corners.",
      "Frame: “It has 3 sides. It is a triangle.”", "Trace each side with a finger and count.", "Saying no (it looks tall and thin). Response: “Count the sides. Is it 3?”", [SH2("isosceles triangle", show=["sides"])],
      S(["Hold a paper triangle like it.", "Run a finger along each side: 1, 2, 3."], ["Draw the shape.", "Number its 3 sides."], "“3 straight sides: a triangle, even when it is tall and thin.”",
        [SH2("isosceles triangle", show=["sides"])])),
    W("In this box we count in 5s.", ["Say 30, 35.", "Add 5 each time.", "Next is 40."], "Counting in 5s: 5 more each time.",
      "Frame: “After 35 comes ___.”", "Use a hundred square.", "Writing 36. Response: “We count in 5s.”", [NL(25, 45, [30, 35, "+5"], [35, 40, "+5"], step=5, labels="all"), HUND([30, 35, 40])],
      S(["Hold up hands: count in 5s from 30.", "35, 40."], ["Draw jumps of 5 on a number line."], "“5 more each time.”", [NL(25, 45, [30, 35, "+5"], [35, 40, "+5"], step=5, labels="all")])),
    W("In this box we add 8 and 5.", ["Show 8 on a ten frame.", "Move 2 of the 5 to fill it: 10.", "10 and 3 is 13."], "Make 10 first: 5 is 2 and 3.",
      "Frame: “8 + 5 = ___.”", "Use two ten frames and counters.", "Writing 12 or 14. Response: “Fill the frame. How many are left?”",
      [{"k": "tenframe", "count": 8, "count2": 5, "frames": 2}, NL(0, 20, [8, 10, "+2"], [10, 13, "+3"])],
      S(["Put 8 red and 5 yellow counters on two ten frames.", "Move 2 yellow to fill the first frame.", "10 and 3 is 13."], ["Draw a number line 0 to 20.", "Jump 2 to 10, then 3 more to 13."],
        "“Make 10. 10 and 3 is 13.”", [{"k": "tenframe", "count": 8, "count2": 5, "frames": 2}, NL(0, 20, [8, 10, "+2"], [10, 13, "+3"])])),
])


# ---- 27 Nov (best tools, G1 wave): every problem's 2-3 best tools, ranked (lesson model first), pre-loaded with its
# values, and each Visual / concrete support card's concrete + visual tool (handoff/team/BESTTOOLS.md). Keep this LAST.
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "tenframe", "count": 10, "frames": 2}, {"k": "numberline", "from": 0, "to": 10, "jumps": [[10, 6, "−4"]]}, {"k": "partwhole", "whole": 10, "parts": [4, "?"], "answer": 6}],
        [{"k": "shapes2d", "shapes": ["isosceles triangle"], "show": ["sides"]}, {"k": "geoboard", "size": 5, "shapes": [[[0, 4], [4, 4], [2, 0]]], "show": ["sides"]}, {"k": "shapehunt", "mode": "2d", "shapes": ["isosceles triangle"]}],
        [{"k": "numberline", "from": 25, "to": 45, "step": 5, "labels": "all", "jumps": [[30, 35, "+5"], [35, 40, "+5"]]}, {"k": "hundred", "shade": [30, 35, 40]}, {"k": "numbertrack", "from": 25, "to": 45}],
        [{"k": "tenframe", "count": 8, "count2": 5, "frames": 2}, {"k": "numberline", "from": 0, "to": 20, "jumps": [[8, 10, "+2"], [10, 13, "+3"]]}, {"k": "partwhole", "whole": "?", "parts": [8, 5], "answer": 13}],
    ],
    "prereq": [
        [{"k": "shapes3d", "shapes": ["cylinder", "cone", "square pyramid"]}, {"k": "shapehunt", "mode": "3d", "shapes": ["cylinder", "cone", "square pyramid"], "objects": ["box", "party hat", "tin"]}],
        [{"k": "shapes3d", "shape": "cube", "show": ["faces"]}, {"k": "shapehunt", "mode": "3d", "shapes": ["cube"], "objects": ["dice"]}, {"k": "shapes2d", "shapes": ["square", "circle", "triangle"], "show": ["sides"]}],
        [{"k": "shapes3d", "shape": "square pyramid", "show": ["vertices"]}, {"k": "shapehunt", "mode": "3d", "shapes": ["square pyramid"], "objects": ["box"]}],
    ],
    "ido": [
        [{"k": "shapes3d", "shapes": ["cube", "cylinder", "sphere", "cuboid", "cone"]}, {"k": "shapehunt", "mode": "3d", "shapes": ["cube", "cylinder", "sphere"], "objects": ["ball", "box", "dice", "party hat", "tin"]}, {"k": "venn", "rules": ["curved surface"], "items": ["cube", "cylinder", "sphere", "cuboid", "cone"], "type": "carroll"}],
        [{"k": "shapes3d", "shapes": ["cylinder", "cuboid"]}, {"k": "shapehunt", "mode": "3d", "shapes": ["cylinder", "cuboid"], "objects": ["box", "tin"]}],
    ],
    "wedo": [
        [{"k": "shapes3d", "shapes": ["cube", "sphere", "square pyramid", "cylinder", "cuboid", "cone"]}, {"k": "shapehunt", "mode": "3d", "shapes": ["cube", "sphere", "square pyramid"], "objects": ["ball", "box", "dice", "party hat", "tin"]}, {"k": "sorter", "items": ["cube", "sphere", "square pyramid", "cylinder", "cuboid", "cone"], "groups": ["rolls", "does not roll"]}],
        [{"k": "shapes3d", "shapes": ["sphere", "cylinder", "cube", "square pyramid", "triangular prism"]}, {"k": "shapehunt", "mode": "3d", "shapes": ["sphere", "cylinder", "cube"], "objects": ["ball", "box", "dice", "tin"]}],
        [{"k": "shapes3d", "shapes": ["cube", "square pyramid", "cuboid", "triangular pyramid", "triangular prism"]}, {"k": "shapehunt", "mode": "3d", "shapes": ["cube", "square pyramid", "cuboid"], "objects": ["box", "dice"]}, {"k": "sorter", "items": ["cube", "square pyramid", "cuboid", "triangular pyramid", "triangular prism"], "groups": ["fewer than 6 faces", "6 faces"]}],
        [{"k": "shapes3d", "shapes": ["square pyramid", "cone", "triangular pyramid"]}, {"k": "shapehunt", "mode": "3d", "shapes": ["square pyramid", "cone", "triangular pyramid"], "objects": ["box", "party hat"]}],
    ],
    "youdo": [
        [{"k": "shapes3d", "shapes": ["square pyramid", "cone"]}, {"k": "shapehunt", "mode": "3d", "shapes": ["square pyramid", "cone"], "objects": ["box", "party hat"]}],
        [{"k": "shapes3d", "shapes": ["cube", "sphere"]}, {"k": "shapehunt", "mode": "3d", "shapes": ["cube", "sphere"], "objects": ["ball", "dice"]}],
        [{"k": "shapes3d", "shapes": ["cylinder", "cube", "cone", "square pyramid"]}, {"k": "shapehunt", "mode": "3d", "shapes": ["cylinder", "cube", "cone"], "objects": ["box", "dice", "party hat", "tin"]}, {"k": "shapes2d", "shapes": ["square", "circle", "triangle"], "show": ["sides"]}],
        [{"k": "shapes3d", "shapes": ["cylinder", "sphere", "cone"]}, {"k": "shapehunt", "mode": "3d", "shapes": ["cylinder", "sphere", "cone"], "objects": ["ball", "party hat", "tin"]}],
        [{"k": "shapes3d", "shapes": ["sphere", "cylinder", "cube", "square pyramid", "cuboid"]}, {"k": "shapehunt", "mode": "3d", "shapes": ["sphere", "cylinder", "cube"], "objects": ["ball", "box", "dice", "tin"]}],
        [{"k": "shapes3d", "shapes": ["triangular prism"]}, {"k": "shapehunt", "mode": "3d", "shapes": ["triangular prism"], "objects": ["box"]}],
        [{"k": "shapes3d", "shapes": ["cube", "square pyramid", "sphere", "triangular prism", "triangular pyramid", "cuboid"]}, {"k": "shapehunt", "mode": "3d", "shapes": ["cube", "square pyramid", "sphere"], "objects": ["ball", "box", "dice"]}, {"k": "shapes2d", "shapes": ["square", "circle", "triangle"], "show": ["sides"]}],
        [{"k": "shapes3d", "shapes": ["cube", "cuboid"]}, {"k": "shapehunt", "mode": "3d", "shapes": ["cube", "cuboid"], "objects": ["box", "dice"]}, {"k": "shapes2d", "shapes": ["square", "circle", "triangle"], "show": ["sides"]}],
    ],
    "exit": [
        [{"k": "shapes3d", "shapes": ["cube", "cuboid", "sphere"]}, {"k": "shapehunt", "mode": "3d", "shapes": ["cube", "cuboid", "sphere"], "objects": ["ball", "box", "dice"]}],
        [{"k": "shapes3d", "shapes": ["cuboid", "cylinder", "square pyramid"]}, {"k": "shapehunt", "mode": "3d", "shapes": ["cuboid", "cylinder", "square pyramid"], "objects": ["box", "tin"]}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "tenframe", "count": 10, "frames": 2}, {"k": "tenframe", "count": 10}),
        ({"k": "shapes2d", "shapes": ["isosceles triangle"], "show": ["sides"]}, {"k": "geoboard", "size": 5, "shapes": [[[0, 4], [4, 4], [2, 0]]], "show": ["sides"]}),
        ({"k": "numberline", "from": 25, "to": 45, "step": 5, "labels": "all", "jumps": [[30, 35, "+5"], [35, 40, "+5"]]}, {"k": "hundred", "shade": [30, 35, 40]}),
        ({"k": "tenframe", "count": 8, "count2": 5, "frames": 2}, {"k": "numberline", "from": 0, "to": 20, "jumps": [[8, 10, "+2"], [10, 13, "+3"]]}),
    ],
    "prereq": [
        ({"k": "shapes3d", "shapes": ["cylinder", "cone", "square pyramid"]}, {"k": "shapehunt", "mode": "3d", "shapes": ["cylinder", "cone", "square pyramid"], "objects": ["box", "party hat", "tin"]}),
        ({"k": "shapes3d", "shapes": ["cube"], "show": ["faces"]}, {"k": "shapes2d", "shapes": ["square", "circle", "triangle"], "show": ["sides"]}),
        ({"k": "shapes3d", "shapes": ["square pyramid"], "show": ["vertices"]}, {"k": "shapes3d", "shape": "square pyramid", "show": ["vertices"]}),
    ],
    "ido": [
        ({"k": "shapes3d", "shapes": ["cube", "cylinder", "sphere", "cuboid", "cone"], "show": ["faces"]}, {"k": "shapes3d", "shapes": ["cube", "cylinder", "sphere", "cuboid", "cone"]}),
        ({"k": "shapes3d", "shapes": ["cylinder", "cuboid"]}, {"k": "shapehunt", "mode": "3d", "shapes": ["cylinder", "cuboid"], "objects": ["box", "tin"]}),
    ],
    "wedo": [
        ({"k": "shapes3d", "shapes": ["cube", "sphere", "square pyramid", "cylinder", "cuboid", "cone"]}, {"k": "sorter", "items": ["cube", "sphere", "square pyramid", "cylinder", "cuboid", "cone"], "groups": ["rolls", "does not roll"]}),
        ({"k": "shapes3d", "shapes": ["sphere", "cylinder", "cube", "square pyramid", "triangular prism"], "show": ["vertices"]}, {"k": "shapes3d", "shapes": ["sphere", "cylinder", "cube", "square pyramid", "triangular prism"]}),
        ({"k": "shapes3d", "shapes": ["cube", "square pyramid", "cuboid", "triangular pyramid", "triangular prism"], "show": ["faces"]}, {"k": "shapes2d", "shapes": ["square", "circle", "triangle"], "show": ["sides"]}),
        ({"k": "shapes3d", "shapes": ["square pyramid", "cone", "triangular pyramid"], "show": ["vertices"]}, {"k": "shapes3d", "shapes": ["square pyramid", "cone", "triangular pyramid"]}),
    ],
    "youdo": [
        ({"k": "shapes3d", "shapes": ["square pyramid", "cone"]}, {"k": "shapehunt", "mode": "3d", "shapes": ["square pyramid", "cone"], "objects": ["box", "party hat"]}),
        ({"k": "shapes3d", "shapes": ["cube", "sphere"]}, {"k": "shapehunt", "mode": "3d", "shapes": ["cube", "sphere"], "objects": ["ball", "dice"]}),
        ({"k": "shapes3d", "shapes": ["cylinder", "cube", "cone", "square pyramid"], "show": ["faces"]}, {"k": "shapes3d", "shapes": ["cylinder", "cube", "cone", "square pyramid"]}),
        ({"k": "shapes3d", "shapes": ["cylinder", "sphere", "cone"]}, {"k": "shapehunt", "mode": "3d", "shapes": ["cylinder", "sphere", "cone"], "objects": ["ball", "party hat", "tin"]}),
        ({"k": "shapes3d", "shapes": ["sphere", "cylinder", "cube", "square pyramid", "cuboid"]}, {"k": "shapehunt", "mode": "3d", "shapes": ["sphere", "cylinder", "cube"], "objects": ["ball", "box", "dice", "tin"]}),
        ({"k": "shapes3d", "shapes": ["triangular prism"], "show": ["vertices"]}, {"k": "shapes3d", "shapes": ["triangular prism"]}),
        ({"k": "shapes3d", "shapes": ["cube", "square pyramid", "sphere", "triangular prism", "triangular pyramid", "cuboid"], "show": ["faces"]}, {"k": "shapes3d", "shapes": ["cube", "square pyramid", "sphere", "triangular prism", "triangular pyramid", "cuboid"]}),
        ({"k": "shapes3d", "shapes": ["cube", "cuboid"], "show": ["faces", "vertices"]}, {"k": "shapes2d", "shapes": ["square", "circle", "triangle"], "show": ["sides"]}),
    ],
    "exit": [
        ({"k": "shapes3d", "shapes": ["cube", "cuboid", "sphere"]}, {"k": "shapehunt", "mode": "3d", "shapes": ["cube", "cuboid", "sphere"], "objects": ["ball", "box", "dice"]}),
        ({"k": "shapes3d", "shapes": ["cuboid", "cylinder", "square pyramid"]}, {"k": "shapehunt", "mode": "3d", "shapes": ["cuboid", "cylinder", "square pyramid"], "objects": ["box", "tin"]}),
    ],
})

# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 10 − 4 on your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'tenframe', 'count': 10, 'frames': 2}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is this shape a triangle?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes: Yes', tool={'k': 'shapes2d', 'shapes': ['isosceles triangle'], 'show': ['sides']}),
        dict(mode='hold_up', card='number', prompt='Show the next number with your number cards.', choices=[35, 40, 45], answer=40, correct_when='Shows 40 (the number cards): 40', tool={'k': 'numberline', 'from': 25, 'to': 45, 'step': 5, 'labels': 'all', 'jumps': [[30, 35, '+5'], [35, 40, '+5']]}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 8 + 5 with your number cards.', choices=[12, 13, 14], answer=13, correct_when='Shows 13 (the number cards): 13', tool={'k': 'tenframe', 'count': 8, 'count2': 5, 'frames': 2}),
    ],
    "prereq": [
        dict(mode='point', prompt='Point to a cone.', at=2, correct_when='Points to B', tool={'k': 'shapes3d', 'shapes': ['cylinder', 'cone', 'square pyramid']}),
        dict(mode='hold_up', card='fingers', prompt='Show how many faces on your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'shapes3d', 'shape': 'cube', 'show': ['faces']}),
        dict(mode='hold_up', card='fingers', prompt='Show how many vertices on your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'shapes3d', 'shape': 'square pyramid', 'show': ['vertices']}),
    ],
    "ido": [
        dict(mode='sort', prompt='Sort the shapes into the groups.', groups={'curved surface': ['B', 'C', 'E'], 'no curved surface': ['A', 'D']}, correct_when='Sorts: curved surface: B, C, E · no curved surface: A, D', tool={'k': 'shapes3d', 'shapes': ['cube', 'cylinder', 'sphere', 'cuboid', 'cone']}),
        dict(mode='point', prompt='Point to the odd one out.', at=2, correct_when='Points to B. The odd one out is the rectangular prism. It is the only one with no curved surface.', tool={'k': 'shapes3d', 'shapes': ['cylinder', 'cuboid']}),
    ],
    "wedo": [
        dict(mode='sort', prompt='Sort the shapes into the groups.', groups={'rolls': ['B', 'D', 'F'], 'does not roll': ['A', 'C', 'E']}, correct_when='Sorts: rolls: B, D, F · does not roll: A, C, E', tool={'k': 'shapes3d', 'shapes': ['cube', 'sphere', 'square pyramid', 'cylinder', 'cuboid', 'cone']}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: are all the shapes in the right group?', choices=['yes', 'no'], answer='no', correct_when='Shows no: No. The square-based pyramid has 5 vertices. It goes in fewer than 6 vertices.', tool={'k': 'shapes3d', 'shapes': ['sphere', 'cylinder', 'cube', 'square pyramid', 'triangular prism']}),
        dict(mode='sort', prompt='Sort the shapes into the groups.', groups={'fewer than 6 faces': ['B', 'D', 'E'], '6 faces': ['A', 'C']}, correct_when='Sorts: fewer than 6 faces: B, D, E · 6 faces: A, C', tool={'k': 'shapes3d', 'shapes': ['cube', 'square pyramid', 'cuboid', 'triangular pyramid', 'triangular prism']}),
        dict(mode='point', prompt='Point to the shape that can go in the group.', at=2, correct_when='Points to B, the cone', tool={'k': 'shapes3d', 'shapes': ['square pyramid', 'cone', 'triangular pyramid']}),
    ],
    "youdo": [
        dict(mode='point', prompt='Point to the odd one out.', at=4, correct_when='Points to D, the cone', tool={'k': 'shapes3d', 'shapes': ['square pyramid', 'cone']}),
        dict(mode='point', prompt='Point to the odd one out.', at=3, correct_when='Points to C, the sphere', tool={'k': 'shapes3d', 'shapes': ['cube', 'sphere']}),
        dict(mode='point', prompt='Point to the shapes with a curved surface.', correct_when='Points to A (cylinder) and C (cone)', tool={'k': 'shapes3d', 'shapes': ['cylinder', 'cube', 'cone', 'square pyramid']}),
        dict(mode='tap', card='word', prompt='Point to the right one.', choices=['curved surface', '8 vertices', '6 faces'], answer='curved surface', correct_when='Points to or taps curved surface: curved surface', tool={'k': 'shapes3d', 'shapes': ['cylinder', 'sphere', 'cone']}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Khawla right?', choices=['yes', 'no'], answer='no', correct_when='Shows no: No. The cube does not roll.', tool={'k': 'shapes3d', 'shapes': ['sphere', 'cylinder', 'cube', 'square pyramid', 'cuboid']}),
        dict(mode='tap', card='word', prompt='Point to the right one.', choices=['fewer than 6 vertices', '6 or more vertices'], answer='6 or more vertices', correct_when='Points to or taps 6 or more vertices: 6 or more vertices (a triangular prism has 6)', tool={'k': 'shapes3d', 'shapes': ['triangular prism']}),
        dict(mode='say', prompt='Sort them, then tell me your rule.', frame='I sorted by ___.', correct_when='Says a rule that fits: e.g. has a triangle face: B, D, E · no triangle face: A, C, F (or curved surface: C · ...', tool={'k': 'shapes3d', 'shapes': ['cube', 'square pyramid', 'sphere', 'triangular prism', 'triangular pyramid', 'cuboid']}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'They both have ___ faces.', 'choices': [5, 6, 7], 'answer': 6, 'card': 'fingers'}, {'prompt': 'They both have ___ vertices.', 'choices': [7, 8, 9], 'answer': 8, 'card': 'fingers'}], correct_when='Says 6, 8 and 12 (or holds up the cards): They both have 6 faces and 8 vertices (and 12 edges).', tool={'k': 'shapes3d', 'shapes': ['cube', 'cuboid']}),
    ],
    "exit": [
        dict(mode='point', prompt='Point to the odd one out.', at=3, correct_when='Points to C, the sphere. It is the only one with a curved surface.', tool={'k': 'shapes3d', 'shapes': ['cube', 'cuboid', 'sphere']}),
        dict(mode='point', prompt='Point to the shape that rolls.', at=2, correct_when='Points to B, the cylinder (it has a curved surface)', tool={'k': 'shapes3d', 'shapes': ['cuboid', 'cylinder', 'square pyramid']}),
    ],
})
