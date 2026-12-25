"""G1 · Count edges on 3D shapes.
Sources: WRM Y2 Autumn Block 3 Step 9 teaching slides, worksheet, TA pre-teach and TA worksheet, answers, true or false,
lesson notes and its Guide D teaching guide (Curriculum Hub). Solids come from defs/_g1_shapes.solid() (hidden edges dashed,
so every edge can be seen and counted); defs/_yb14_d.py marks the edges on top: one edge traced, edges colored by group
(top, bottom, sides) and numbered stickers (Mo's method). Curved edges follow WRM: cylinder 2, cone 1, sphere 0."""
import svg
from lessons import BOX, SBOX, yes_no, choices, _gd
from defs._g1_shapes import pic, solid, solids, frame, HEX
from defs._cc_b1 import w4, big, vis
from defs._yb14_d import edged, key3, row_pics, RED, BLUE, GREEN


def mh(s, mm):
    return s.replace('<svg ', f'<svg style="min-height:{mm}mm" ', 1)


def edges(name):
    return frame(f'A {name} has {BOX} edges.')


W4, WARM = w4([
    dict(q=big("8 + 5 = {B}"), a="13", slide="8 + 5 = ___", strand="Add", when="fluency", calc=True),
    dict(q=f'Count the vertices.{vis(pic(HEX, 80, "green", write=False))}{big("{B}")}', a="6",
         slide="Count the vertices of the hexagon.", strand="Shape", when="last week"),
    dict(q=big("6 tens and 3 ones = {B}"), a="63", slide="6 tens and 3 ones = ___", strand="Place value", when="last term"),
    dict(q=f'Count on in tens.{big("35, 45, {B}")}', a="55", slide="Count in 10s: 35, 45, ___", strand="Counting", when="last month"),
])

L = dict(
    id="G1_Count_edges_on_3D_shapes", warm_h=30, check_h=46,
    tools=["cube", "counters", "timer"],
    grade="Grade 1",
    title="Count edges on 3D shapes",
    ican="I can count the edges on a 3D shape.",
    ccss="1.G.A.1, 2.G.A.1",
    wrm="WRM Year 2 · Autumn Block 3 · Step 9",
    warm_domains=["Add", "Shape", "Place value", "Counting"],
    warm4=W4, warm=WARM,
    prereq=[
        dict(q=f'How many faces? <div class="vis">{solid("cuboid", 120, "blue")}</div>{frame(f"A rectangular prism has {SBOX} faces.")}', a="6",
             slide="How many faces does a rectangular prism have?"),
        dict(q=f'Which is a cone? <div class="vis">{solids(["cylinder", "cone"], 80, ["purple", "green"])}</div>{choices(["A", "B"])}', a="B",
             slide="Which is a cone: A or B?"),
        dict(q=f'Which shape has a curved surface? <div class="vis">{solids(["cube", "cylinder"], 80, ["yellow", "teal"])}</div>{choices(["A", "B"])}',
             a="B", slide="Which shape has a curved surface: A or B?"),
    ],
    intro=dict(
        vocab=[("edge", "where 2 surfaces meet"), ("face", "a flat surface on a 3D shape"), ("vertex", "a corner point")],
        svg=svg.side_by_side(edged("cube", 130, "yellow", "one"), edged("cube", 130, "pale", "groups"), gap=50),
        rule="An edge is where 2 surfaces meet. Count each edge once. Count the dashed edges at the back too.",
        stem="A ___ has ___ edges.",
    ),
    ido=[
        dict(prompt="Count the edges of a rectangular prism: the top, the bottom, then the sides.",
             svg=mh(svg.side_by_side(edged("cuboid", 190, "pale", "groups"), key3(), gap=40), 34),
             a="top 4 + bottom 4 + sides 4 = 12. A rectangular prism has 12 edges.",
             notes="Hold a real box. SAY: 'An edge is where 2 surfaces meet.' Run a finger along the top edges: 1, 2, 3, 4 (red). "
                   "Then the bottom: 4 more (blue). Then the edges going up and down: 4 more (green). 4 + 4 + 4 = 12. "
                   "ASK: 'Which edges are dashed?' (The ones at the back. We count them too.)"),
        dict(prompt="Put a sticker on each edge. Count the stickers.", svg=mh(edged("pyramid", 170, "yellow", "stickers"), 28),
             work=edges("square-based pyramid"), a="A square-based pyramid has 8 edges: 4 on the bottom and 4 going up to the top.",
             notes="Put a sticker on each edge of a real pyramid as you count. SAY: 'A sticker means I counted it. I will not count it again.' "
                   "4 edges around the bottom square, 4 edges up to the top: 8."),
    ],
    wedo=[
        dict(wide=True, prompt="Which cube shows its edges?", svg=mh(row_pics([edged("cube", 120, "yellow", "vertices"), edged("cube", 120, "yellow", "all"),
                                                                     edged("cube", 120, "yellow", "faces")]), 30),
             work=choices(["A", "B", "C"]), a="B. The red lines are the edges. A shows the vertices. C shows faces.",
             notes="ASK: 'What is an edge?' A: the circles are corners (vertices). B: the red lines are where 2 surfaces meet (edges). "
                   "C: the crosses are on faces. SAY: 'An edge is a line. A vertex is a point. A face is flat.'"),
        dict(prompt="Luay says a cube has 9 edges. Agree?", svg=mh(solid("cube", 160, "blue"), 30),
             work=yes_no() + edges("cube"), a="No. Luay did not count the 3 dashed edges at the back. A cube has 12 edges.",
             notes="ASK: 'Do you agree with Luay?' Count the solid lines together: 9. Point to the dashed lines: 'These edges are at the back.' "
                   "9 + 3 = 12. Check on a real cube: top 4, bottom 4, sides 4."),
        dict(prompt="Count the edges of a triangle-based pyramid.",
             svg=mh(svg.side_by_side(edged("tetra", 170, "pale", "groups"), key3(("bottom", "sides"), (BLUE, GREEN)), gap=40), 32),
             a="bottom 3 + sides 3 = 6. A triangle-based pyramid has 6 edges.",
             notes="Hold a real triangle-based pyramid. Count the bottom edges (blue): 3. Then the edges going up to the top (green): 3. "
                   "3 + 3 = 6. ASK: 'Did we count the dashed edge?'"),
        dict(prompt="How many edges does a cylinder have?", svg=mh(solid("cylinder", 150, "teal"), 30),
             work=frame(f'A cylinder has {BOX} curved edges.'), a="2 curved edges: one around the top, one around the bottom.",
             notes="Give each pair a can. Run a finger around the top circle: 'A flat face meets the curved surface. That is an edge.' "
                   "Then the bottom: 2. ASK: 'Are the lines at the sides edges?' (No. Only the outline of the picture. No surfaces meet there.)"),
    ],
    youdo=[
        dict(stars=1, prompt="How many edges?", svg=mh(solid("cube", 140, "orange"), 28), work=edges("cube"), a="A cube has 12 edges."),
        dict(stars=1, prompt="How many edges?", svg=mh(solid("tall", 150, "green"), 28), work=edges("cuboid"), a="A rectangular prism has 12 edges."),
        dict(stars=1, prompt="How many edges?", svg=mh(solid("sphere", 130, "red"), 28), work=edges("sphere"), a="A sphere has 0 edges."),
        dict(stars=2, prompt="Huda says a cube and a rectangular prism have the same number of edges. Agree?",
             svg=solids(["cube", "cuboid"], 90, ["purple", "pink"], letters=False), work=yes_no(), a="Yes. Both have 12 edges."),
        dict(stars=2, wide=True, prompt="How many edges? Write in the box.",
             svg=mh(solids(["pyramid", "cone", "cylinder", "cuboid"], 120, ["blue", "green", "orange", "purple"], box=True), 36),
             a="A 8 · B 1 · C 2 · D 12"),
        dict(stars=2, prompt="Which shape has more edges?", svg=mh(solids(["cube", "tetra"], 110, ["yellow", "orange"]), 28),
             work=choices(["A", "B"]), a="A. The cube has 12 edges. The pyramid has 6."),
        dict(stars=3, prompt="Yousef says this shape has 5 faces, so it has 10 edges. Agree?", svg=solid("pyramid", 110, "pink"),
             work=yes_no() + frame(f'It has {BOX} edges.'), a="No. A square-based pyramid has 8 edges."),
        dict(stars=3, wide=True, prompt="Order the shapes by number of edges. Start with the smallest.",
             svg=mh(solids(["cube", "sphere", "pyramid", "cone"], 110, ["blue", "red", "yellow", "green"]), 32),
             work=frame(f'{SBOX} {SBOX} {SBOX} {SBOX}'), a="B (0), D (1), C (8), A (12)"),
    ],
    exit=[
        dict(wide=True, prompt="How many edges?", svg=mh(solid("prism", 160, "purple"), 32),
             work=edges("triangular prism"), a="A triangular prism has 9 edges."),
        dict(wide=True, prompt="True or false? All 3D shapes have an even number of edges.",
             svg=solids(["cube", "prism"], 110, ["yellow", "green"], letters=False, label_text=["cube", "triangular prism"]),
             work=choices(["True", "False"]), a="False. A triangular prism has 9 edges. 9 is odd."),
    ],
)

# ---------- Guide D (Y2 Aut B3 Step 9), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y2 · Autumn · Block 3 · Step 9 · Count edges on 3-D shapes"
L["guide_url"] = "https://drive.google.com/file/d/1a0SMCT1L1cNrgOkqq0uF_ScdMldhtIta/view"
L["student_intro"] = "In this lesson we will count the edges on 3D shapes. An edge is where 2 surfaces meet."
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>An edge is where 2 surfaces meet. Count edges with a system so each edge is counted once: “A ___ has ___ edges. I count each edge once so I do not miss any.”</p>
<div class="dnm"><b>Do not miss:</b> count the hidden (dashed) edges at the back; mark each edge as you count it (sticker or color); count the top, the bottom, then the sides.</div>
<h4>Key model</h4><p>A real solid in the hand: run a finger along each edge and put a sticker on it. The picture is checked against the solid.</p>
<h4>Avoid</h4><p>The false rule “edges = double the faces”: a square-based pyramid has 5 faces and 8 edges. Vertices of 3D shapes come in the next step.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes, easy to hard: add (fluency), vertices of a hexagon, tens and ones, count in 10s. 4 minutes.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Count faces: a rectangular prism has 6.</li><li>Name a 3D shape: cone.</li><li>Face or curved surface: the cylinder has a curved surface.</li></ul>
<div class="dnm"><b>Gate:</b> an edge is where 2 surfaces meet, so counting faces must be secure. If not, run the instructional assistant pre-teach first: “How many faces does a rectangular prism have? How do you know?”</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>edge</b> = where 2 surfaces meet</li><li><b>face</b> = a flat surface</li><li><b>vertex</b> = a corner point</li></ul>
<h4>Teacher words</h4><ul><li>“Run your finger along an edge. 2 surfaces meet here.”</li><li>“Start at the top and work down.”</li><li>“Put a sticker on each edge you count.”</li><li>“Turn the shape. Are there edges you cannot see?”</li></ul>
<h4>Routine</h4><p>Touch it, sticker it, say it, write it.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Recap faces: a rectangular prism has 6.</li><li>Define an edge: trace where 2 surfaces meet.</li><li>Count a rectangular prism top, bottom, sides: 12.</li><li>Sticker each edge of a pyramid: 8.</li><li>Then reason: dashed edges, curved edges, a sphere has 0.</li></ol>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A traces each edge, partner B puts on a sticker and counts aloud; swap.</p>
<h4>Watch for</h4><ul><li><b>Only the edges in front (Luay: 9):</b> “Count the dashed edges too.”</li><li><b>Counting an edge twice:</b> sticker each edge, or count top, bottom, sides.</li><li><b>The outline taken for an edge (“a cylinder has 4 edges”):</b> “Do 2 surfaces meet there?”</li><li><b>Edge, face, vertex mixed up:</b> “An edge is a line. A vertex is a point. A face is flat.”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Real solids on every table: cube, rectangular prism, square-based and triangle-based pyramid, cylinder, cone, sphere. Stickers or small dots of play dough to mark edges.</p>
<h4>Skip if overloaded</h4><p>Protect: count a cube and a rectangular prism with a system, the sphere (0) and Huda's cube and rectangular prism. Leave Yousef's rule and the ordering task until counting is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>A triangular prism has 9 edges. Shows: counts with a system, including the dashed edges.</li></ul>
<h4>Show call</h4><p>Hold up a real cylinder and a real cube with stickers on the front edges only: “How many edges have no sticker yet? Prove it.”</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stem</h4><p>“A ___ has ___ edges.” “A ___ and a ___ have the same number of edges.”</p><h4>Support</h4><p>Real solids, stickers, colored pencils to mark top, bottom and sides.</p>""",
}
L["warm_guide"] = _gd(intro="Review before we learn: 4 boxes, easy to hard.", point="Warm-up is review, not new learning: adding, 2D vertices, tens and ones, counting in 10s.",
                      tier2="Read each box aloud. Let students use cubes or a hundred square for boxes 1, 3 and 4.")
L["learn_guide"] = _gd(intro="An edge is where 2 surfaces meet.", point="An edge is the line where 2 surfaces meet. Count each edge once, the dashed ones too.",
                       say="“Run your finger along an edge. 2 surfaces meet here.”",
                       ell="Pre-teach 3 words only: edge, face, vertex. Point: line = edge, point = vertex, flat = face. Chorus each word.",
                       student="“A ___ has ___ edges.” Rehearse: choral, partner, on your own.",
                       tier2="Every student holds a real cube. Trace one edge with a finger, then the colored groups: 4 + 4 + 4.",
                       watch="Calling a face an edge. Response: “Is it flat or a line? An edge is a line.”")
for p, g in zip(L["prereq"], [
    _gd(intro="Count the faces of a rectangular prism.", point="Count faces: a rectangular prism has 6. Edges are where these faces meet.", say="“Touch each face once. How many?”",
        ell="Frame: “A rectangular prism has ___ faces.”", tier2="Hold a real box. Put a sticker on each face.",
        watch="Writing 3 (only the faces in the picture). Response: “Turn it. Where are the others?”",
        stuck="Gate: if face counting is not secure, run the instructional assistant pre-teach before the lesson."),
    _gd(intro="Find the cone.", point="Name 3D shapes: a cone has 1 circle face and a point.", say="“Which is a cone? How do you know?”",
        ell="Forced choice: point to A and B as you say “cone”.", tier2="Hold a real cone and a real cylinder.",
        watch="Choosing the cylinder. Response: “Which one has a point at the top?”"),
    _gd(intro="Find the shape with a curved surface.", point="A curved surface is not flat, so it is not a face.", say="“Is it flat or curved?”",
        ell="Gesture: flat hand for flat, round hand for curved.", tier2="Roll the real shapes: the curved one rolls.",
        watch="Choosing the cube. Response: “Feel the faces. Are they flat?”"),
]): p["guide"] = g
for p, g in zip(L["ido"], [
    _gd(intro="Count the top, the bottom, then the sides.", point="Count with a system: top 4, bottom 4, sides 4, so a rectangular prism has 12 edges.",
        steps="1. Trace the top edges: 4. 2. Trace the bottom edges: 4. 3. Trace the up and down edges: 4. 4. 4 + 4 + 4 = 12.",
        say="“Start at the top and work down. Then I do not miss any.”", student="“A rectangular prism has 12 edges.”",
        ell="Point to each color and say “top, bottom, sides”.", tier2="Real box with colored tape: red top, blue bottom, green sides.",
        watch="Counting the sides twice. Response: “The green edges go up and down. Count them once.”"),
    _gd(intro="Put a sticker on each edge.", point="A sticker marks each edge once: a square-based pyramid has 8 edges.",
        steps="1. Put a sticker on an edge: 1. 2. Next edge, next sticker. 3. Stop when every edge has a sticker. 4. Count the stickers.",
        say="“A sticker means I counted it.”", student="“A square-based pyramid has 8 edges.”",
        ell="Frame: “4 on the bottom and 4 going up.”", tier2="Real pyramid and 8 stickers.",
        watch="Saying 5 or 6 (missing the dashed bottom edges). Response: “Turn it over. Count the bottom edges.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="Find the cube that shows its edges.", point="Edges are lines, vertices are points, faces are flat.", say="“What is an edge? Is it a line, a point or a flat face?”",
        student="“B shows the edges. The red lines are where 2 surfaces meet.”", ell="Word cards: edge (line), vertex (point), face (flat). Match them to A, B, C.",
        tier2="Trace an edge, tap a vertex and press a face on a real cube.", watch="Choosing A (vertices). Response: “Is a circle on a corner a line?”"),
    _gd(intro="Is Luay right? Count all the edges.", point="The dashed edges are at the back: 9 + 3 = 12.", say="“Do you agree with Luay? Count the dashed edges too.”",
        student="“Luay is wrong. A cube has 12 edges.”", ell="Teach “dashed” and “at the back”: trace a dashed line with a finger.",
        tier2="Real cube: sticker each edge, turn it around.", watch="Agreeing with Luay. Response: “Turn the real cube. Count the back edges.”",
        reveals="Whether students count hidden edges."),
    _gd(intro="Count the bottom, then the sides.", point="A triangle-based pyramid has 3 + 3 = 6 edges.", say="“Count the bottom edges. Then the edges going up.”",
        student="“A triangle-based pyramid has 6 edges.”", ell="Frame: “___ on the bottom and ___ going up.”",
        tier2="Real triangle-based pyramid; trace with a finger.", watch="Saying 5 (missing the dashed edge). Response: “Did you count the dashed one?”"),
    _gd(intro="Find the edges of a cylinder.", point="A cylinder has 2 curved edges, where the flat faces meet the curved surface.",
        say="“Do 2 surfaces meet here? Then it is an edge.”", student="“A cylinder has 2 curved edges.”",
        ell="Gesture: run a finger around the top, then the bottom: “1, 2”.", tier2="Real can: trace around the top and bottom.",
        watch="Saying 4 (counting the side lines of the picture). Response: “Feel the side. No surfaces meet there.”"),
]): p["guide"] = g
_count = "1. Hold the real shape. 2. Count the top edges. 3. Count the bottom edges. 4. Count the sides. 5. Add them and say “A ___ has ___ edges.”"
for p, g in zip(L["youdo"], [
    _gd(intro="Count the edges of a cube.", point="A cube has 12 edges: 4 + 4 + 4.", steps=_count, tell="“Count the dashed edges too.”",
        ell="Frame on the board: “A cube has ___ edges.”", tier2="Real cube; color the top red, bottom blue, sides green on the picture.",
        watch="Writing 9. Response: “What about the 3 dashed edges at the back?”"),
    _gd(intro="Count the edges of a rectangular prism.", point="A tall rectangular prism still has 12 edges.", steps=_count, tell="“Tall or long, count every edge.”",
        ell="Students say the stem aloud before writing.", tier2="Real tall box with stickers.",
        watch="Writing 8 (missing the sides). Response: “Count the edges going up and down too.”"),
    _gd(intro="Count the edges of a sphere.", point="A sphere has 0 edges: no surfaces meet.", steps="1. Feel the sphere. 2. Is there a flat face? 3. Do 2 surfaces meet? 4. Write 0.",
        tell="“An edge is where 2 surfaces meet. Look for flat faces first.”", ell="Frame: “A sphere has 0 edges.”", tier2="Real ball: run a finger all over it.",
        watch="Writing 1 (the outline). Response: “The circle is the outline of the picture. Do surfaces meet there?”"),
    _gd(intro="Is Huda right?", point="★★ A cube and a rectangular prism both have 12 edges.", steps="1. Count the cube: 12. 2. Count the rectangular prism: 12. 3. Same? Circle Yes or No.",
        tell="“Count both shapes before you decide.”", ell="Frame: “A cube and a rectangular prism have the same number of edges.”",
        tier2="Real cube and box side by side.", watch="Saying No (the rectangular prism looks bigger). Response: “Bigger is not more edges. Count them.”"),
    _gd(intro="Count the edges of each shape.", point="★★ Pyramid 8, cone 1, cylinder 2, rectangular prism 12.",
        steps="1. Pick a shape. 2. Count its edges, dashed ones too. 3. Write the number in its box. 4. Next shape.",
        tell="“Curved edges count too. The outline is not an edge.”", ell="Students say each name and number: “cone, 1”.",
        tier2="One shape at a time with the real shape in hand.", watch="Writing 3 for the cone (the outline). Response: “Where do the flat face and the curved surface meet?”"),
    _gd(intro="Which shape has more edges?", point="★★ The cube has 12 edges, the pyramid has 6, so the cube has more.",
        steps="1. Count the cube. 2. Count the pyramid. 3. Compare the numbers. 4. Circle the letter.",
        tell="“Count each shape. Then compare.”", ell="Frame: “A ___ has more edges than a ___.”",
        tier2="Real shapes; stickers in two lines to compare.", watch="Choosing by size. Response: “Count, then compare 12 and 6.”"),
    _gd(intro="Is Yousef right?", point="★★★ Edges are not always double the faces: the pyramid has 5 faces but 8 edges.",
        steps="1. Count the edges: bottom 4, going up 4. 2. Is it 10? 3. Circle Yes or No. 4. Write the number.",
        tell="“Do not use Yousef's rule. Count the edges.”", ell="Frame: “Yousef is wrong. It has ___ edges.”",
        tier2="Real pyramid with stickers.", watch="Agreeing (10). Response: “Count the stickers. Is it 10?”", reveals="Skip if overloaded."),
    _gd(intro="Order the shapes by edges.", point="★★★ Sphere 0, cone 1, pyramid 8, cube 12.",
        steps="1. Count the edges of each shape. 2. Write the number under it. 3. Find the smallest. 4. Write the letters in order.",
        tell="“Write each number first. Then order.”", ell="Frame: “___ has the fewest edges.”",
        tier2="Real shapes; line them up from 0 to 12.", watch="Ordering by size. Response: “Count the edges, not how big it looks.”",
        reveals="Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="Count the edges of a triangular prism.", point="A triangular prism has 9 edges: 3 at the front, 3 at the back, 3 long edges.",
        ell="Read the stem aloud together.", tier2="Allow a real prism on the desk.",
        watch="Writing 8 (missing the dashed edge). Response tomorrow: count front, back, then the long edges.",
        reveals="Counts with a system, including hidden edges."),
    _gd(intro="True or false? Explain with a shape.", point="False: a triangular prism has 9 edges, and 9 is odd.",
        ell="Teach true and false: right and wrong. Read the labels aloud.", tier2="Allow a real prism.",
        watch="Choosing true (cube and rectangular prism have 12). Response: “Is 9 even? Count in 2s.”", reveals="Reasons with an example."),
]): p["guide"] = g


# ---- 27 Nov (content gaps): Visual / concrete support and tools on every problem, warm-up box notes
from defs._gapg1 import S, add_support, warm_guides, W, TF, NL, BUN, PV, HUND, SH2, SH3  # noqa: E402
_E = lambda *s: SH3(list(s), show=["edges"])

add_support(L, {
    "prereq": [
        S(["Hold a box (a rectangular prism).", "Put a sticky note on each flat face.", "Count the notes: 6."], ["Draw the box. Number each face you can see.", "Turn it: 3 more at the back."],
          "“A face is a flat surface. A rectangular prism has 6.”", [SH3("cuboid", show=["faces"])]),
        S(["Hold a cone and a cylinder.", "Roll them. Feel the point.", "The one with a point is the cone."], ["Draw a circle at the bottom and a point at the top.", "That is a cone."],
          "“A cone has 1 point and 1 circle face.”", [SH3(["cylinder", "cone"])]),
        S(["Hold a cube and a cylinder.", "Try to roll each one.", "The cylinder rolls: it has a curved surface."], ["Draw both shapes.", "Color the part that is curved."],
          "“Curved surfaces can roll.”", [SH3(["cube", "cylinder"], show=["faces"])]),
    ],
    "ido": [
        S(["Hold a box.", "Run a finger along each edge on the top: 4.", "The bottom: 4. The sides: 4. 12 edges."], ["Draw the rectangular prism.", "Color the top edges, then the bottom, then the sides."],
          "“An edge is where 2 surfaces meet. Top, bottom, sides.”", [_E("cuboid")]),
        S(["Put a small sticker on each edge of a pyramid.", "Bottom: 4. Going up: 4.", "Count the stickers: 8."], ["Draw the pyramid.", "Check off each edge as you count it."],
          "“Count the bottom, then the edges going up.”", [_E("square pyramid")]),
    ],
    "wedo": [
        S(["Hold a cube.", "Point to a corner (vertex), a flat face, a line (edge).", "Find the picture with the lines marked."], ["Look at the red marks.", "Lines are edges. Dots are vertices."],
          "“Edges are the lines where surfaces meet.”", [SH3("cube", show=["edges", "vertices"])]),
        S(["Hold a cube. Count the edges you can see: 9.", "Turn it around: 3 more at the back.", "12 edges."], ["Draw the cube with dashed back edges.", "Count the solid and the dashed lines."],
          "“Turn it. Count the hidden edges too.”", [_E("cube")]),
        S(["Put a sticker on each edge of a triangle-based pyramid.", "Bottom: 3. Going up: 3.", "6 edges."], ["Draw the pyramid.", "Check off each edge as you count it."],
          "“Bottom first, then up to the top.”", [_E("triangular pyramid")]),
        S(["Hold a can (a cylinder).", "Run a finger around the top rim, then the bottom rim.", "2 curved edges."], ["Draw the cylinder.", "Color the top circle and the bottom circle."],
          "“An edge can be curved.”", [_E("cylinder")]),
    ],
    "youdo": [
        S(["Hold a cube. Count the top edges: 4.", "The bottom: 4. The sides: 4.", "12 edges."], ["Draw the cube.", "Color top, bottom, then sides."], "“Top, bottom, sides: 12.”", [_E("cube")]),
        S(["Hold a tall box (rectangular prism).", "Count the top: 4, the bottom: 4, the sides: 4.", "12 edges."], ["Draw the box.", "Color top, bottom, then sides."], "“Top, bottom, sides: 12.”",
          [_E("cuboid")]),
        S(["Hold a ball (sphere).", "Feel all round it. Is there a line where surfaces meet?", "No: 0 edges."], ["Draw a circle.", "There are no lines to color."],
          "“A sphere has 0 edges.”", [_E("sphere")]),
        S(["Hold a cube and a box.", "Count the edges of each: 12 and 12."], ["Draw both.", "Color top, bottom, sides on each."], "“Both have 12 edges.”", [_E("cube", "cuboid")]),
        S(["Hold each shape: pyramid, cone, cylinder, box.", "Run a finger on each edge and count."], ["Draw each shape.", "Color each edge as you count."],
          "“Edges can be straight or curved.”", [_E("square pyramid", "cone", "cylinder", "cuboid")]),
        S(["Hold a cube and a triangle-based pyramid.", "Count the edges: 12 and 6.", "The cube has more."], ["Draw both.", "Write the number of edges under each."],
          "“12 is more than 6.”", [_E("cube", "triangular pyramid")]),
        S(["Hold a square-based pyramid.", "Count the faces: 5.", "Count the edges: 4 at the bottom and 4 going up: 8."], ["Draw the pyramid.", "Check off each edge: 8, not 10."],
          "“Faces and edges are not the same. Count the edges.”", [SH3("square pyramid", show=["faces", "edges"])]),
        S(["Hold a cube, ball, pyramid and cone.", "Count the edges of each.", "Line them up: 0, 1, 8, 12."], ["Write the edges under each picture.", "Order the numbers, smallest first."],
          "“Smallest first: B, D, C, A.”", [_E("cube", "sphere", "square pyramid", "cone"), NL(0, 12, marks=[0, 1, 8, 12])]),
    ],
    "exit": [
        S(["Hold a triangular prism (a tent shape).", "Count the front triangle: 3. The back: 3. The long edges: 3.", "9 edges."], ["Draw the prism.", "Color front, back, then the long edges."],
          "“Front, back, long edges: 9.”", [_E("triangular prism")]),
        S(["Hold a cube and a triangular prism.", "Count the edges: 12 and 9.", "9 is odd: so it is False."], ["Write 12 and 9.", "Make pairs with counters. 9 has 1 left over."],
          "“One shape with odd edges makes it False.”", [_E("cube", "triangular prism")]),
    ],
})

warm_guides(L, [
    W("In this box we add 8 and 5.", ["Show 8 on a ten frame.", "Move 2 from the 5 to fill it.", "10 and 3 is 13."], "Make 10 first: 5 is 2 and 3.",
      "Frame: “8 + 5 = ___.”", "Use two ten frames.", "Writing 12 or 14. Response: “Fill the frame. How many are left?”", [TF(8, 5)],
      S(["Put 8 and 5 counters on two ten frames.", "Move 2 to fill the first frame.", "10 and 3 is 13."], ["Draw a number line 0 to 20.", "Jump 2 to 10, then 3 more."],
        "“Make 10. 10 and 3 is 13.”", [TF(8, 5), NL(0, 20, [8, 10, "+2"], [10, 13, "+3"])])),
    W("In this box we count the vertices of a hexagon.", ["A vertex is a corner.", "Put a finger on each corner and count.", "Write 6."], "A hexagon has 6 vertices.",
      "Frame: “A hexagon has ___ vertices.”", "Give a card hexagon. Touch each corner.", "Counting a corner twice. Response: “Start at the dot. Stop when you get back.”",
      [SH2("hexagon", show=["vertices"])],
      S(["Put a counter on each corner of a card hexagon.", "Count the counters: 6."], ["Dot each corner on the picture.", "Count the dots."], "“A vertex is a corner. 6 corners.”",
        [SH2("hexagon", show=["vertices"])])),
    W("In this box we find 6 tens and 3 ones.", ["6 tens is 60.", "3 ones is 3.", "Write 63."], "Tens digit first, then the ones digit.",
      "Frame: “6 tens and 3 ones is ___.”", "Build it with rods and cubes.", "Writing 36. Response: “Which digit tells the tens?”", [BUN(63), PV(63)],
      S(["Build 6 rods and 3 cubes.", "Count in 10s, then on: 63."], ["Write 6 under T and 3 under O.", "Read it: 63."], "“6 tens and 3 ones is 63.”", [BUN(63), PV(63)])),
    W("In this box we count in 10s from 35.", ["Say 35, 45.", "Add 1 ten each time.", "Next is 55."], "Counting in 10s: the tens digit goes up 1, the ones stay 5.",
      "Frame: “After 45 comes ___.”", "Use a hundred square: go down a row.", "Writing 46. Response: “10 more, not 1 more.”", [HUND([35, 45, 55]), BUN(35)],
      S(["Build 35 with rods and cubes.", "Add 1 rod: 45. Add 1 more: 55."], ["Find 35 on a hundred square.", "Go down 1 row each time: 45, 55."], "“10 more each time.”",
        [HUND([35, 45, 55]), BUN(55)])),
])


# ---- 27 Nov (best tools, G1 wave): every problem's 2-3 best tools, ranked (lesson model first), pre-loaded with its
# values, and each Visual / concrete support card's concrete + visual tool (handoff/team/BESTTOOLS.md). Keep this LAST.
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "tenframe", "count": 8, "frames": 2, "count2": 5}, {"k": "numberline", "from": 0, "to": 20, "jumps": [[8, 10, "+2"], [10, 13, "+3"]]}, {"k": "partwhole", "whole": "?", "parts": [8, 5], "answer": 13}],
        [{"k": "shapes2d", "shapes": ["hexagon"], "show": ["vertices"]}, {"k": "geoboard", "size": 5, "shapes": [[[1, 0], [3, 0], [4, 2], [3, 4], [1, 4], [0, 2]]], "show": ["vertices"]}, {"k": "patternblocks", "pieces": ["hexagon"]}],
        [{"k": "bundles", "tens": 6, "ones": 3}, {"k": "pvchart", "digits": 63, "cols": ["T", "O"]}, {"k": "base10", "a": 63, "op": "show", "cols": ["T", "O"]}],
        [{"k": "hundred", "shade": [35, 45, 55]}, {"k": "bundles", "tens": 3, "ones": 5}, {"k": "base10", "a": 35, "op": "show", "cols": ["T", "O"]}],
    ],
    "prereq": [
        [{"k": "shapes3d", "shapes": ["cuboid"], "show": ["faces"]}, {"k": "nets", "shape": "cuboid"}, {"k": "shapehunt", "mode": "3d", "shapes": ["cuboid"], "objects": ["box"]}],
        [{"k": "shapes3d", "shapes": ["cylinder", "cone"]}, {"k": "shapehunt", "mode": "3d", "shapes": ["cylinder", "cone"], "objects": ["party hat", "tin"]}],
        [{"k": "shapes3d", "shapes": ["cube", "cylinder"], "show": ["faces"]}, {"k": "nets", "shape": "cube"}, {"k": "shapehunt", "mode": "3d", "shapes": ["cube", "cylinder"], "objects": ["dice", "tin"]}],
    ],
    "ido": [
        [{"k": "shapes3d", "shapes": ["cuboid"], "show": ["edges"]}, {"k": "nets", "shape": "cuboid"}, {"k": "shapehunt", "mode": "3d", "shapes": ["cuboid"], "objects": ["box"]}],
        [{"k": "shapes3d", "shapes": ["square pyramid"], "show": ["edges"]}, {"k": "nets", "shape": "square pyramid"}, {"k": "shapehunt", "mode": "3d", "shapes": ["square pyramid"], "objects": ["box"]}],
    ],
    "wedo": [
        [{"k": "shapes3d", "shapes": ["cube"], "show": ["edges", "vertices"]}, {"k": "nets", "shape": "cube"}, {"k": "shapehunt", "mode": "3d", "shapes": ["cube"], "objects": ["dice"]}],
        [{"k": "shapes3d", "shapes": ["cube"], "show": ["edges"]}, {"k": "nets", "shape": "cube"}, {"k": "shapehunt", "mode": "3d", "shapes": ["cube"], "objects": ["dice"]}],
        [{"k": "shapes3d", "shapes": ["triangular pyramid"], "show": ["edges"]}, {"k": "shapehunt", "mode": "3d", "shapes": ["triangular pyramid"], "objects": ["box"]}],
        [{"k": "shapes3d", "shapes": ["cylinder"], "show": ["edges"]}, {"k": "shapehunt", "mode": "3d", "shapes": ["cylinder"], "objects": ["tin"]}],
    ],
    "youdo": [
        [{"k": "shapes3d", "shapes": ["cube"], "show": ["edges"]}, {"k": "nets", "shape": "cube"}, {"k": "shapehunt", "mode": "3d", "shapes": ["cube"], "objects": ["dice"]}],
        [{"k": "shapes3d", "shapes": ["cuboid"], "show": ["edges"]}, {"k": "nets", "shape": "cuboid"}, {"k": "shapehunt", "mode": "3d", "shapes": ["cuboid"], "objects": ["box"]}],
        [{"k": "shapes3d", "shapes": ["sphere"], "show": ["edges"]}, {"k": "shapehunt", "mode": "3d", "shapes": ["sphere"], "objects": ["ball"]}],
        [{"k": "shapes3d", "shapes": ["cube", "cuboid"], "show": ["edges"]}, {"k": "nets", "shape": "cube"}, {"k": "shapehunt", "mode": "3d", "shapes": ["cube", "cuboid"], "objects": ["box", "dice"]}],
        [{"k": "shapes3d", "shapes": ["square pyramid", "cone", "cylinder", "cuboid"], "show": ["edges"]}, {"k": "nets", "shape": "square pyramid"}, {"k": "shapehunt", "mode": "3d", "shapes": ["square pyramid", "cone", "cylinder"], "objects": ["box", "party hat", "tin"]}],
        [{"k": "shapes3d", "shapes": ["cube", "triangular pyramid"], "show": ["edges"]}, {"k": "nets", "shape": "cube"}, {"k": "shapehunt", "mode": "3d", "shapes": ["cube", "triangular pyramid"], "objects": ["box", "dice"]}],
        [{"k": "shapes3d", "shapes": ["square pyramid"], "show": ["faces", "edges"]}, {"k": "nets", "shape": "square pyramid"}, {"k": "shapehunt", "mode": "3d", "shapes": ["square pyramid"], "objects": ["box"]}],
        [{"k": "shapes3d", "shapes": ["cube", "sphere", "square pyramid", "cone"], "show": ["edges"]}, {"k": "nets", "shape": "cube"}, {"k": "shapehunt", "mode": "3d", "shapes": ["cube", "sphere", "square pyramid"], "objects": ["ball", "box", "dice", "party hat"]}],
    ],
    "exit": [
        [{"k": "shapes3d", "shapes": ["triangular prism"], "show": ["edges"]}, {"k": "nets", "shape": "triangular prism"}, {"k": "shapehunt", "mode": "3d", "shapes": ["triangular prism"], "objects": ["box"]}],
        [{"k": "shapes3d", "shapes": ["cube", "triangular prism"], "show": ["edges"]}, {"k": "nets", "shape": "cube"}, {"k": "shapehunt", "mode": "3d", "shapes": ["cube", "triangular prism"], "objects": ["box", "dice"]}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "tenframe", "count": 8, "frames": 2, "count2": 5}, {"k": "numberline", "from": 0, "to": 20, "jumps": [[8, 10, "+2"], [10, 13, "+3"]]}),
        ({"k": "shapes2d", "shapes": ["hexagon"], "show": ["vertices"]}, {"k": "geoboard", "size": 5, "shapes": [[[1, 0], [3, 0], [4, 2], [3, 4], [1, 4], [0, 2]]], "show": ["vertices"]}),
        ({"k": "base10", "a": 63, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 6, "ones": 3}),
        ({"k": "base10", "a": 35, "op": "show", "cols": ["T", "O"]}, {"k": "hundred", "shade": [35, 45, 55]}),
    ],
    "prereq": [
        ({"k": "shapes3d", "shapes": ["cuboid"], "show": ["faces"]}, {"k": "shapehunt", "mode": "3d", "shapes": ["cuboid"], "objects": ["box"]}),
        ({"k": "shapes3d", "shapes": ["cylinder", "cone"]}, {"k": "shapehunt", "mode": "3d", "shapes": ["cylinder", "cone"], "objects": ["party hat", "tin"]}),
        ({"k": "shapes3d", "shapes": ["cube", "cylinder"], "show": ["faces"]}, {"k": "shapes2d", "shapes": ["square", "circle", "triangle"], "show": ["sides"]}),
    ],
    "ido": [
        ({"k": "shapes3d", "shapes": ["cuboid"], "show": ["edges"]}, {"k": "shapehunt", "mode": "3d", "shapes": ["cuboid"], "objects": ["box"]}),
        ({"k": "shapes3d", "shapes": ["square pyramid"], "show": ["edges"]}, {"k": "shapehunt", "mode": "3d", "shapes": ["square pyramid"], "objects": ["box"]}),
    ],
    "wedo": [
        ({"k": "shapes3d", "shapes": ["cube"], "show": ["edges", "vertices"]}, {"k": "shapehunt", "mode": "3d", "shapes": ["cube"], "objects": ["dice"]}),
        ({"k": "shapes3d", "shapes": ["cube"], "show": ["edges"]}, {"k": "shapehunt", "mode": "3d", "shapes": ["cube"], "objects": ["dice"]}),
        ({"k": "shapes3d", "shapes": ["triangular pyramid"], "show": ["edges"]}, {"k": "shapehunt", "mode": "3d", "shapes": ["triangular pyramid"], "objects": ["box"]}),
        ({"k": "shapes3d", "shapes": ["cylinder"], "show": ["edges"]}, {"k": "shapehunt", "mode": "3d", "shapes": ["cylinder"], "objects": ["tin"]}),
    ],
    "youdo": [
        ({"k": "shapes3d", "shapes": ["cube"], "show": ["edges"]}, {"k": "shapehunt", "mode": "3d", "shapes": ["cube"], "objects": ["dice"]}),
        ({"k": "shapes3d", "shapes": ["cuboid"], "show": ["edges"]}, {"k": "shapehunt", "mode": "3d", "shapes": ["cuboid"], "objects": ["box"]}),
        ({"k": "shapes3d", "shapes": ["sphere"], "show": ["edges"]}, {"k": "shapehunt", "mode": "3d", "shapes": ["sphere"], "objects": ["ball"]}),
        ({"k": "shapes3d", "shapes": ["cube", "cuboid"], "show": ["edges"]}, {"k": "shapehunt", "mode": "3d", "shapes": ["cube", "cuboid"], "objects": ["box", "dice"]}),
        ({"k": "shapes3d", "shapes": ["square pyramid", "cone", "cylinder", "cuboid"], "show": ["edges"]}, {"k": "shapehunt", "mode": "3d", "shapes": ["square pyramid", "cone", "cylinder"], "objects": ["box", "party hat", "tin"]}),
        ({"k": "shapes3d", "shapes": ["cube", "triangular pyramid"], "show": ["edges"]}, {"k": "shapehunt", "mode": "3d", "shapes": ["cube", "triangular pyramid"], "objects": ["box", "dice"]}),
        ({"k": "shapes3d", "shapes": ["square pyramid"], "show": ["faces", "edges"]}, {"k": "shapehunt", "mode": "3d", "shapes": ["square pyramid"], "objects": ["box"]}),
        ({"k": "shapes3d", "shapes": ["cube", "sphere", "square pyramid", "cone"], "show": ["edges"]}, {"k": "numberline", "from": 0, "to": 12, "marks": [0, 1, 8, 12]}),
    ],
    "exit": [
        ({"k": "shapes3d", "shapes": ["triangular prism"], "show": ["edges"]}, {"k": "shapehunt", "mode": "3d", "shapes": ["triangular prism"], "objects": ["box"]}),
        ({"k": "shapes3d", "shapes": ["cube", "triangular prism"], "show": ["edges"]}, {"k": "shapehunt", "mode": "3d", "shapes": ["cube", "triangular prism"], "objects": ["box", "dice"]}),
    ],
})

# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 8 + 5 with your number cards.', choices=[12, 13, 14], answer=13, correct_when='Shows 13 (the number cards): 13', tool={'k': 'tenframe', 'count': 8, 'frames': 2, 'count2': 5}),
        dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'shapes2d', 'shapes': ['hexagon'], 'show': ['vertices']}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[62, 63, 64], answer=63, correct_when='Shows 63 (the number cards): 63', tool={'k': 'bundles', 'tens': 6, 'ones': 3}),
        dict(mode='hold_up', card='number', prompt='Show the next number with your number cards.', choices=[45, 55, 65], answer=55, correct_when='Shows 55 (the number cards): 55', tool={'k': 'hundred', 'shade': [35, 45, 55]}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show how many faces on your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'shapes3d', 'shapes': ['cuboid'], 'show': ['faces']}),
        dict(mode='point', prompt='Point to a cone.', at=2, correct_when='Points to B', tool={'k': 'shapes3d', 'shapes': ['cylinder', 'cone']}),
        dict(mode='point', prompt='Point to the shape that has a curved surface.', at=2, correct_when='Points to B', tool={'k': 'shapes3d', 'shapes': ['cube', 'cylinder'], 'show': ['faces']}),
    ],
    "ido": [
        dict(mode='hold_up', card='number', prompt='Show how many with your number cards.', choices=[11, 12, 13], answer=12, correct_when='Shows 12 after the steps: top 4 + bottom 4 + sides 4 = 12. A rectangular prism has 12 edges.', tool={'k': 'shapes3d', 'shapes': ['cuboid'], 'show': ['edges']}),
        dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): A square-based pyramid has 8 edges: 4 on the bottom and 4 going up to the ...', tool={'k': 'shapes3d', 'shapes': ['square pyramid'], 'show': ['edges']}),
    ],
    "wedo": [
        dict(mode='point', prompt='Point to the cube that shows its edges.', at=2, correct_when='Points to B. The red lines are the edges. A shows the vertices. C shows faces.', tool={'k': 'shapes3d', 'shapes': ['cube'], 'show': ['edges', 'vertices']}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Luay right?', choices=['yes', 'no'], answer='no', correct_when='Shows no: No. Luay did not count the 3 dashed edges at the back. A cube has 12 edges.', tool={'k': 'shapes3d', 'shapes': ['cube'], 'show': ['edges']}),
        dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 after the steps: bottom 3 + sides 3 = 6. A triangle-based pyramid has 6 edges.', tool={'k': 'shapes3d', 'shapes': ['triangular pyramid'], 'show': ['edges']}),
        dict(mode='hold_up', card='fingers', prompt='Show how many edges on your fingers or a card.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 (fingers or the 2 card): 2 curved edges: one around the top, one around the bottom.', tool={'k': 'shapes3d', 'shapes': ['cylinder'], 'show': ['edges']}),
    ],
    "youdo": [
        dict(mode='hold_up', card='number', prompt='Show how many edges with your number cards.', choices=[11, 12, 13], answer=12, correct_when='Shows 12 (the number cards): A cube has 12 edges.', tool={'k': 'shapes3d', 'shapes': ['cube'], 'show': ['edges']}),
        dict(mode='hold_up', card='number', prompt='Show how many edges with your number cards.', choices=[11, 12, 13], answer=12, correct_when='Shows 12 (the number cards): A rectangular prism has 12 edges.', tool={'k': 'shapes3d', 'shapes': ['cuboid'], 'show': ['edges']}),
        dict(mode='hold_up', card='number', prompt='Show how many edges with your number cards.', choices=[0, 1, 2], answer=0, correct_when='Shows 0 (the number cards): A sphere has 0 edges.', tool={'k': 'shapes3d', 'shapes': ['sphere'], 'show': ['edges']}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Huda right?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes: Yes. Both have 12 edges.', tool={'k': 'shapes3d', 'shapes': ['cube', 'cuboid'], 'show': ['edges']}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'A ___.', 'choices': [7, 8, 9], 'answer': 8, 'card': 'fingers'}, {'prompt': 'B ___.', 'choices': [0, 1, 2], 'answer': 1, 'card': 'fingers'}, {'prompt': 'C ___.', 'choices': [1, 2, 3], 'answer': 2, 'card': 'fingers'}, {'prompt': 'D ___.', 'choices': [11, 12, 13], 'answer': 12, 'card': 'number'}], correct_when='Says 8, 1, 2 and 12 (or holds up the cards): A 8 · B 1 · C 2 · D 12', tool={'k': 'shapes3d', 'shapes': ['square pyramid', 'cone', 'cylinder', 'cuboid'], 'show': ['edges']}),
        dict(mode='point', prompt='Point to the shape that has more edges.', at=1, correct_when='Points to A. The cube has 12 edges. The pyramid has 6.', tool={'k': 'shapes3d', 'shapes': ['cube', 'triangular pyramid'], 'show': ['edges']}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Yousef right?', choices=['yes', 'no'], answer='no', correct_when='Shows no: No. A square-based pyramid has 8 edges.', tool={'k': 'shapes3d', 'shapes': ['square pyramid'], 'show': ['faces', 'edges']}),
        dict(mode='tap', card='word', prompt='Point to them in order.', steps=[{'prompt': 'Point to the first one.', 'choices': ['A', 'B', 'C', 'D'], 'answer': 'B', 'card': 'word'}, {'prompt': 'Point to the second one.', 'choices': ['A', 'B', 'C', 'D'], 'answer': 'D', 'card': 'word'}, {'prompt': 'Point to the third one.', 'choices': ['A', 'B', 'C', 'D'], 'answer': 'C', 'card': 'word'}, {'prompt': 'Point to the fourth one.', 'choices': ['A', 'B', 'C', 'D'], 'answer': 'A', 'card': 'word'}], correct_when='Points to them in order: B (0), D (1), C (8), A (12)', tool={'k': 'shapes3d', 'shapes': ['cube', 'sphere', 'square pyramid', 'cone'], 'show': ['edges']}),
    ],
    "exit": [
        dict(mode='hold_up', card='fingers', prompt='Show how many edges on your fingers or a card.', choices=[8, 9, 10], answer=9, correct_when='Shows 9 (fingers or the 9 card): A triangular prism has 9 edges.', tool={'k': 'shapes3d', 'shapes': ['triangular prism'], 'show': ['edges']}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='false', correct_when='Shows false: False. A triangular prism has 9 edges. 9 is odd.', tool={'k': 'shapes3d', 'shapes': ['cube', 'triangular prism'], 'show': ['edges']}),
    ],
})
