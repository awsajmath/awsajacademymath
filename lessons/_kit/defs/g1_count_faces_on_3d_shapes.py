"""G1 · Count faces on 3D shapes.
Sources: WRM Y2 Autumn Block 3 Step 8 teaching slides, worksheet, TA pre-teach and TA worksheet, answers, true or false,
and its Guide D teaching guide (Curriculum Hub). Solids are drawn from real 3D points (cube, rectangular prism, square-based pyramid,
triangular prism) with the visible faces shaded by the light and hidden edges dashed; cylinder, cone and sphere are drawn
with a flat face and a curved surface; nets show every face flat and numbered."""
import svg
from lessons import BOX, SBOX, yes_no, choices, _gd
from defs._g1_shapes import (pic, pics, solid, solids, net_cube, net_pyramid, frame, GAP, TRI, HEX, PENT)
from defs._yb11 import landscape


def mh(s, mm):
    return s.replace('<svg ', f'<svg style="min-height:{mm}mm" ', 1)


def faces(name):
    return frame(f'{BOX} faces')


def match_cards(labels, w=390):
    """description cards, each with a box for a letter."""
    from defs._g1_shapes import _F, INK
    body = ""
    for i, t in enumerate(labels):
        y = 6 + i * 70
        body += (f'<rect x="4" y="{y}" width="{w}" height="58" rx="8" fill="white" stroke="{INK}" stroke-width="2.4"/>'
                 f'<text x="18" y="{y+37}" {_F} font-size="23">{t}</text>'
                 f'<rect x="{w+22}" y="{y+2}" width="81" height="54" rx="6" fill="white" stroke="{INK}" stroke-width="2.6"/>')
    return svg._svg(w + 109, 6 + 70 * len(labels), body)


L = dict(
    id="G1_Count_faces_on_3D_shapes", warm_h=30, check_h=46,
    tools=["cube", "counters", "timer"],
    grade="Grade 1",
    title="Count faces on 3D shapes",
    ican="I can count the faces on a 3D shape.",
    ccss="1.G.A.1, 2.G.A.1",
    wrm="WRM Year 2 · Autumn Block 3 · Step 8",
    warm_domains=["Number", "Add", "Time", "Length"],
    warm=[
        dict(low=dict(q=f'<p class="big">7 tens 4 ones = {SBOX}</p>', a="74", slide="7 tens 4 ones = ___"),
             high=dict(q=f'Count in 5s.<p class="big">80, 85, 90, {SBOX}</p>', a="95", slide="Count in 5s: 80, 85, 90, ___")),
        dict(low=dict(q=f'<p class="big">5 + 5 = {SBOX}</p>', a="10", slide="5 + 5 = ___"),
             high=dict(q=f'<p class="big">48 + 21 = {SBOX}</p>', a="69", slide="48 + 21 = ___")),
        dict(low=dict(q=f'What day comes before <b>Sunday</b>?{choices(["Saturday", "Monday"])}', a="Saturday", slide="What day comes before Sunday? Saturday or Monday?"),
             high=dict(q=f'Play starts at 10 o’clock. It ends 2 hours later. When does it end?<p class="big">{SBOX} o’clock</p>', a="12 o’clock", slide="Play starts at 10 o’clock. It ends 2 hours later. When does it end? ___ o’clock")),
        dict(low=dict(q=f'The book is 9 cubes long. The pen is 6 cubes long. Which is <b>shorter</b>?{choices(["the book", "the pen"])}', a="the pen", slide="The book is 9 cubes long. The pen is 6 cubes long. Which is shorter?"),
             high=dict(q=f'Three towers are 14, 11 and 17 cubes tall. How tall is the <b>tallest</b>?<p class="big">{SBOX} cubes</p>', a="17 cubes", slide="Three towers are 14, 11 and 17 cubes tall. How tall is the tallest? ___ cubes")),
    ],
    prereq=[
        dict(q=f'Which is a cube? <div class="vis">{solids(["cube", "cuboid"], 80, ["orange", "blue"])}</div>{choices(["A", "B"])}', a="A", slide="Which is a cube: A or B?"),
        dict(q=f'Which is a hexagon? <div class="vis">{pics([(TRI, "yellow"), (HEX, "green")], 70, per=2)}</div>{choices(["A", "B"])}', a="B", slide="Which is a hexagon: A or B?"),
        dict(q=f'How many sides? <div class="vis">{pic(PENT, 90, "purple", write=False)}</div><p class="frame">{BOX} sides</p>', a="5", slide="How many sides does a pentagon have?"),
    ],
    intro=dict(
        vocab=[("face", "a flat surface on a 3D shape"), ("flat", "not curved"), ("curved surface", "a round surface, not a face")],
        svg=svg.side_by_side(solid("cube", 120, "yellow", nums=True), net_cube(40, "yellow"), gap=40),
        rule="Touch each flat face once. Mark it. Count. Do not forget the faces at the back.",
        stem="A ___ has ___ faces.",
    ),
    ido=[
        dict(prompt="Count the faces of a rectangular prism.", svg=svg.side_by_side(solid("cuboid", 190, "orange"), net_cube(44, "orange", kind="cuboid"), gap=40),
             work=faces("cuboid"), a="A rectangular prism has 6 faces.",
             notes="Hold a real rectangular prism (a box). SAY: 'A face is a flat surface.' Press each face and count: 1, 2, 3 at the front, then turn it: 4, 5, 6. Open a box out flat: the net shows all 6 faces. ASK: 'Which faces can we not see in the picture?' (The back, the bottom, the left side.)"),
        dict(prompt="Count the faces of a pyramid.", svg=svg.side_by_side(solid("pyramid", 150, "green"), net_pyramid(46, "green"), gap=40),
             work=faces("pyramid") + frame(f'{BOX} square') + frame(f'{BOX} triangles'), a="A square-based pyramid has 5 faces: 1 square and 4 triangles.",
             notes="Hold a square-based pyramid. Touch the square face on the bottom: 1. Then each triangle: 2, 3, 4, 5. SAY: 'Do not forget the face on the bottom.' Show the net: 1 square and 4 triangles."),
    ],
    wedo=[
        dict(prompt="Talal says a cube has 3 faces. Agree?", svg=mh(solid("cube", 150, "blue", nums=True), 28),
             work=yes_no() + faces("cube"), a="No. Talal only counted the faces in the picture. A cube has 6 faces.",
             notes="ASK: 'Do you agree with Talal?' Hand out real cubes. Put a sticky dot on each face as you count: 6. SAY: 'A picture can not show the faces at the back. Count on a real cube.'"),
        dict(prompt="Which 2D shapes are the faces?", svg=solid("prism", 160, "purple"),
             work=frame(f'{BOX} triangles and {BOX} rectangles'), a="2 triangles and 3 rectangles: 5 faces in all.",
             notes="Hold a triangular prism. ASK: 'What shape is this face?' (A triangle.) Turn it: 'And this one?' Print the faces in paint or press them in play dough. Count: 2 triangles and 3 rectangles."),
        dict(prompt="Flat or curved? Count.", svg=mh(solid("cylinder", 150, "teal"), 28),
             work=frame(f'{BOX} flat faces') + frame(f'{BOX} curved surface'), a="2 flat faces (circles) and 1 curved surface",
             notes="Feel a tin or a cylinder. ASK: 'Is this flat or curved?' The top and bottom are flat circles: 2 faces. The side is curved: a curved surface, not a face. SAY: 'A face must be flat.'"),
        dict(prompt="1 curved surface and 1 circle face. Which shape?", svg=mh(solids(["sphere", "cone", "cylinder"], 100, ["red", "green", "purple"]), 30),
             work=choices(["A", "B", "C"]), a="B, the cone",
             notes="ASK: 'How many flat faces on each shape?' Sphere: none. Cone: 1 circle. Cylinder: 2 circles. ASK: 'How did you work it out?'"),
    ],
    youdo=[
        dict(stars=1, prompt="How many faces?", svg=mh(solid("cube", 140, "yellow"), 28), work=faces("cube"), a="A cube has 6 faces."),
        dict(stars=1, prompt="How many faces?", svg=mh(solid("tall", 150, "blue"), 28), work=faces("cuboid"), a="A rectangular prism has 6 faces."),
        dict(stars=1, prompt="How many faces?", svg=mh(solid("tetra", 140, "orange"), 28), work=faces("pyramid"), a="A triangular pyramid has 4 faces."),
        dict(stars=2, prompt="Khadija says a cube is the only shape with 6 faces. Agree?", svg=solid("cuboid", 210, "green"),
             work=yes_no() + frame(f'A {GAP} has 6 faces too.'), a="No. A rectangular prism has 6 faces too."),
        dict(stars=2, wide=True, prompt="How many faces? Write the number.", svg=solids(["cuboid", "pyramid", "cube", "prism"], 120, ["pink", "blue", "purple", "green"], gap=50),
             work=frame(f'A {BOX} &nbsp; B {BOX} &nbsp; C {BOX} &nbsp; D {BOX}'),
             a="A 6 · B 5 · C 6 · D 5"),
        dict(stars=2, wide=True, prompt="Match. Write the letter.", svg=solids(["cylinder", "sphere", "cone"], 110, ["orange", "red", "purple"], gap=70),
             work=frame(f'1 circle face, 1 curved surface: {BOX}') + frame(f'2 circle faces, 1 curved surface: {BOX}') + frame(f'no faces, 1 curved surface: {BOX}'),
             a="1 circle face: C (cone) · 2 circle faces: A (cylinder) · no faces: B (sphere)"),
        dict(stars=3, prompt="Joud has 5 of the same shape. They have 10 circle faces in all. Which shape?", svg=solids(["cylinder", "cone", "sphere"], 80, ["teal", "green", "red"]),
             work=frame(f'Joud has 5 {GAP}'), a="cylinders (2 circle faces each: 2, 4, 6, 8, 10)"),
        dict(stars=3, prompt="Dawood has 18 stickers. Dawood puts 1 on each face of some cubes. How many cubes?", svg=solid("cube", 110, "orange"),
             work=frame(f'Dawood can cover {BOX} cubes.'), a="3 cubes (6 + 6 + 6 = 18)"),
    ],
    exit=[
        dict(wide=True, prompt="How many faces on each?", svg=solids(["cuboid", "cylinder"], 190, ["blue", "orange"], label_text=["rectangular prism", "cylinder"], gap=90),
             work=frame(f'A {BOX} faces &nbsp; B {BOX} faces'), a="rectangular prism 6 faces · cylinder 2 faces (and 1 curved surface)"),
        dict(wide=True, prompt="True or false? A square-based pyramid has 4 faces.", svg=solid("pyramid", 140, "green"),
             work=choices(["True", "False"]), a="False. It has 5 faces: 1 square and 4 triangles."),
    ],
)

# ---------- Guide D (Y2 Aut B3 Step 8), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y2 · Autumn · Block 3 · Step 8 · Count faces on 3-D shapes"
L["guide_url"] = "https://drive.google.com/file/d/1kB52LXv0nrCkVY2o-f3n-TJeqN3SICIL/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>A face is a flat surface on a 3D shape. Count the faces by touching each one once: “A ___ has ___ faces. The 2D shapes that make the faces are ___.”</p>
<div class="dnm"><b>Do not miss:</b> a face is flat; count each one once (touch, mark or turn the solid). A curved surface is not a face. A picture hides the faces at the back.</div>
<h4>Key model</h4><p>Hold the real solid; touch and count each face; a net shows all the faces flat.</p>
<h4>Avoid</h4><p>Counting hidden faces from a picture with no solid or net to check. Edges and vertices of 3D shapes come in later steps.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Review only: add facts, tens and ones, add in a story, compare numbers.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Name a 3D shape: cube.</li><li>Name a 2D shape: hexagon.</li><li>Count sides: a pentagon has 5.</li></ul>
<div class="dnm"><b>Gate:</b> if naming 3D or 2D shapes is not secure, run the whole instructional assistant pre-teach first: “Hold up a cube. What 3D shape is this?” then name the 2D faces on each solid.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>face</b> = a flat surface on a 3D shape</li><li><b>flat</b> = not curved</li><li><b>curved surface</b> = a round surface, not a face</li></ul>
<h4>Teacher words</h4><ul><li>“What is a face? Show me one.”</li><li>“Touch each face once. How many?”</li><li>“Which 2D shape makes this face?”</li><li>“Is that flat or curved? A face must be flat.”</li></ul>
<h4>Routine</h4><p>Hold it, touch each face (mark or turn), count, say “___ faces”.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Define a face: a flat surface (not a vertex, not an edge).</li><li>Count the faces of a cube, touching each once.</li><li>Use a net to see all 6 faces of a rectangular prism.</li><li>Name the 2D shape of each face.</li><li>Contrast a curved surface: not a face.</li><li>Then reason about totals.</li></ol>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A touches each face, partner B counts aloud and says the stem; swap.</p>
<h4>Watch for</h4><ul><li><b>Only the faces in the picture (Talal: 3):</b> hand them a real cube, count all 6.</li><li><b>A curved surface counted as a face:</b> “Is it flat? A face must be flat.”</li><li><b>A 3D shape named by a face (“a square”):</b> “The face is a square; the whole shape is a cube.”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Real solids on every table: cube, rectangular prism, pyramid, prism, cylinder, cone, sphere. Sticky dots to mark counted faces.</p>
<h4>Skip if overloaded</h4><p>Protect: count the faces of a cube and a rectangular prism with a solid, and Khadija's “only shape with 6 faces”. Leave Joud's 10 circle faces and Dawood's stickers until face counting is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>Rectangular prism 6 faces, cylinder 2 faces and 1 curved surface. Shows: separates a face from a curved surface.</li><li>A square-based pyramid has 4 faces: false, 5. Shows: the base face is not forgotten.</li></ul>
<h4>Show call</h4><p>Hold up a real cube with a sticky dot on the 3 faces you can see: “How many faces have no dot? Prove it by touching each one.” (3: the back, the bottom and one side. 3 + 3 = 6.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (4 boxes) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stem</h4><p>“A ___ has ___ faces.” “The 2D shapes that make the faces of a ___ are ___.”</p><h4>Support</h4><p>Real solids, nets, sticky dots, paint or play dough to print faces.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    tier2="Read every box aloud. Allow cubes, base 10 blocks and a hundred square.")
for p, g in zip(L["prereq"], [
    _gd(intro="In this problem we find the cube.", point="Name a cube: all its faces are squares.", say="“Which is a cube? How do you know?”", ell="Forced choice: point to A and B as you say “cube”.",
        tier2="Hold a real cube and a real rectangular prism side by side.", watch="Choosing the rectangular prism. Response: “Are all the faces the same square?”",
        stuck="Gate: if naming 3D shapes is not secure, run the instructional assistant pre-teach before the lesson."),
    _gd(intro="In this problem we find the hexagon.", point="Name a 2D shape: hexagon.", say="“Which is a hexagon?”", ell="Word and picture card for hexagon.",
        tier2="Count the sides: 6 means hexagon.", watch="Guessing. Response: “Count the sides first.”"),
    _gd(intro="In this problem we count the sides of a pentagon.", point="Count reliably: a pentagon has 5 sides.", say="“Touch and count each side.”", ell="Count aloud together.",
        tier2="Mark a start dot.", watch="Counting a side twice. Response: “Stop at your start dot.”"),
]): p["guide"] = g
L["learn_guide"] = _gd(intro="In this part we learn 3 words: face, flat, curved surface.", point="A face is a flat surface on a 3D shape. A curved surface is not a face.",
                       ell="Pre-teach 3 words only: face, flat, curved surface. Press a face and chorus “flat = face”.",
                       student="“A ___ has ___ faces.” Rehearse: choral, partner, on your own.",
                       tier2="Every student holds a real solid. Put a sticky dot on each face as it is counted.")
for p, g in zip(L["ido"], [
    _gd(intro="In this problem we count the faces of a rectangular prism.", point="A rectangular prism has 6 faces; the net shows them all flat.", steps="1. Touch a face: 1. 2. Turn the solid. 3. Touch and count each new face. 4. Check with the net: 6.",
        say="“Touch each face once. How many?”", student="“A rectangular prism has 6 faces.”",
        ell="Point to each face on the net and count together.", tier2="Open a real cereal box flat and count the 6 faces.",
        watch="Counting only the 3 faces in the picture. Response: “Turn it round. Where are the others?”"),
    _gd(intro="In this problem we count the faces of a pyramid.", point="A square-based pyramid has 5 faces: 1 square and 4 triangles.", say="“Do not forget the face on the bottom.”", student="“The 2D shapes that make the faces are a square and triangles.”",
        ell="Frame: “___ square and ___ triangles.”", tier2="Print each face in paint or play dough.",
        watch="Saying 4 (missing the base). Response: “Turn it over. Is there a flat face underneath?”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="In this problem we check if Talal is right about a cube.", point="A picture shows only 3 faces; a cube has 6.", say="“Do you agree with Talal? Count on a real cube.”", student="“Talal is wrong. A cube has 6 faces.”",
        ell="Teach “hidden” = at the back, we can not see it.", tier2="Put a sticky dot on each face of a real cube.",
        watch="Agreeing with Talal. Response: hand them a cube and count all 6.", reveals="Whether students count hidden faces."),
    _gd(intro="In this problem we name the 2D shapes on a prism.", point="Name the 2D shape of each face: 2 triangles and 3 rectangles.", say="“Which 2D shape makes this face?”", student="“The faces are triangles and rectangles.”",
        ell="Word bank: triangle, rectangle, square, circle.", tier2="Press each face into play dough and look at the print.",
        watch="Naming the solid “a triangle”. Response: “The face is a triangle; the whole shape is a prism.”"),
    _gd(intro="In this problem we find flat faces and a curved surface.", point="A cylinder has 2 flat faces and 1 curved surface.", say="“Is that flat or curved? A face must be flat.”", student="“The side is curved, so it is not a face.”",
        ell="Gesture: flat hand for flat, round hand for curved.", tier2="Roll a real tin: the curved surface rolls, the flat faces do not.",
        watch="Counting 3 faces. Response: “Feel the side. Is it flat?”"),
    _gd(intro="In this problem we find the shape with 1 circle face.", point="Match a description to a solid by counting flat faces.", say="“How many flat faces on each shape?”", student="“The cone has 1 circle face and 1 curved surface.”",
        ell="Forced choice per shape: “flat face or no flat face?”", tier2="Hold the three real solids and feel each surface.",
        watch="Choosing the cylinder. Response: “How many circle faces does a cylinder have?”"),
]): p["guide"] = g
_count = "1. Hold the real solid. 2. Touch a face, put a dot on it. 3. Turn it and keep counting. 4. Stop when every face has a dot. 5. Say “A ___ has ___ faces.”"
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem we count the faces of a cube.", point="A cube has 6 faces.", steps=_count, tell="“The picture hides 3 faces. Count them too.”",
        ell="Frame on the board: “A cube has ___ faces.”", tier2="Real cube and 6 sticky dots.",
        watch="Writing 3. Response: “What about the back, the bottom and the side you can not see?”"),
    _gd(intro="In this problem we count the faces of a rectangular prism.", point="An upright rectangular prism still has 6 faces.", steps=_count, tell="“Standing up or lying down, count every face.”",
        ell="Students say the stem aloud before writing.", tier2="Use a real box.",
        watch="Writing 4 (only the long faces). Response: “Count the top and the bottom too.”"),
    _gd(intro="In this problem we count the faces of a pyramid.", point="A triangular pyramid has 4 faces: all triangles.", steps=_count, tell="“Look out for the triangle face on the bottom.”",
        ell="Word bank: triangle, pyramid.", tier2="Real triangular pyramid; turn it over to see the base.",
        watch="Writing 3 (missing the base) or 5 (thinking every pyramid has 5). Response: “Turn it over. Touch and count each face.”"),
    _gd(intro="In this problem we check if Khadija is right.", point="★★ A rectangular prism has 6 faces too, so Khadija is wrong.", steps="1. Count the faces of the rectangular prism. 2. Compare with a cube: 6. 3. Say who is right.", tell="“Count the faces of the shape in the picture.”",
        ell="Frame: “A ___ has 6 faces too.”", tier2="Hold a cube and a box together.",
        watch="Agreeing with Khadija. Response: “Count the box. How many faces?”"),
    _gd(intro="In this problem we count the faces of 4 shapes.", point="★★ Count the faces of four solids.", steps="1. Pick a solid. 2. Count its faces with a real one. 3. Write the number in its box. 4. Next solid.", tell="“Check the faces at the back of every shape.”",
        ell="Students say each name and number: “rectangular prism, 6”.", tier2="Do one solid at a time with the real solid in hand.",
        watch="Writing only the faces in view (3, 2, 3, 3). Response: “Turn the real one round.”"),
    _gd(intro="In this problem we match each shape to its faces.", point="★★ Match descriptions: cone, cylinder, sphere.", steps="1. Count the circle faces on each solid. 2. Is there a curved surface? 3. Write the letter.", tell="“A face must be flat. The curved part is not a face.”",
        ell="Read each label aloud together first.", tier2="Feel each real solid: flat or curved?",
        watch="Calling the curved surface a face. Response: “Is it flat? Then it is not a face.”"),
    _gd(intro="In this problem we find Joud's shape.", point="★★★ 10 circle faces from 5 shapes: 2 each, so cylinders.", steps="1. Which shape has circle faces? 2. How many each? 3. Count in 2s five times: 10.", tell="“Each shape has the same number of circle faces.”",
        ell="Frame: “A cylinder has 2 circle faces.”", tier2="Use 5 real cylinders or cubes for counting: 2, 4, 6, 8, 10.",
        watch="Choosing cones (1 face each, only 5). Response: “Count in 1s for cones. Do you get 10?”", reveals="Skip if overloaded."),
    _gd(intro="In this problem we find how many cubes Dawood can cover.", point="★★★ 6 stickers per cube: 6, 12, 18, so 3 cubes.", steps="1. A cube has 6 faces. 2. Count on in 6s: 6, 12, 18. 3. Count how many 6s.", tell="“One cube uses 6 stickers.”",
        ell="Frame: “1 cube needs ___ stickers.”", tier2="Use 18 counters; put them in groups of 6.",
        watch="Answering 18 or 6. Response: “How many cubes? Count the groups.”", reveals="Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="In this problem we count the faces of 2 shapes.", point="Count faces of key solids; a curved surface is not a face.", ell="Read the two labels aloud.", tier2="Allow real solids on the desk.",
        watch="Writing 3 for the cylinder. Response tomorrow: feel the curved side, “not flat, not a face”.", reveals="Separates a face from a curved surface."),
    _gd(intro="In this problem we check: true or false?", point="A square-based pyramid has 5 faces, so false.", ell="Teach true and false: right and wrong.", tier2="Allow a real pyramid.",
        watch="Choosing true (missing the base). Response: “Turn it over.”", reveals="Counts and justifies; the base face is not forgotten."),
]): p["guide"] = g

# ---------- Spaced warm-up: 4 boxes, 1-2 easier, 3-4 harder (Tim, 24 Nov). Never today's skill.
L["warm4"] = [
    dict(q='<p class="big">8 + 2 =</p>', a="10", slide="8 + 2 = ___", strand="Add", when="fluency", calc=True),
    dict(q=f'Count the tens and ones.<div class="vis">{svg.base10(4, 6)}</div><p class="frame">The number is {BOX}</p>', a="46",
         slide="Count the tens and ones. The number is ___.", strand="Place value", when="last month", calc=False),
    dict(q=f'Ali has 14 stickers. Ali gets 5 more. How many now?<p class="frame">{BOX} stickers</p>', a="19 stickers",
         slide="Ali has 14 stickers. Ali gets 5 more. How many now?", strand="Add", when="last week", calc=False),
    dict(q=f'Write &lt;, &gt; or =.<p class="big">67 {BOX} 76</p>', a="67 < 76", slide="Write <, > or =: 67 ___ 76", strand="Compare", when="last term", calc=False),
]
L["student_intro"] = "In this lesson we will count the faces on 3D shapes."

# ---- 26 Nov: visual / concrete support card on every problem, warm-up guides, tools pre-loaded (def-only) ----
def S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def add_support(L, sups):
    """the notes here are plain html strings: put the problem's tools on top and the support card at the end."""
    for sec, lst in sups.items():
        assert len(lst) == len(L[sec]), (sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            p["guide"] = _gd(tools=s["tools"]) + p["guide"] + _gd(support=s)


def S3(*names, show=("faces",)):
    return {"k": "shapes3d", "shapes": list(names), "show": list(show)}


DOT = ["Hold the real {0}.", "Put a sticky dot on each face.", "Turn it and keep going.", "Count the dots: {1}."]
dots = lambda name, n: [x.format(name, n) for x in DOT]
add_support(L, {
    "prereq": [
        S(["Hold a cube and a box.", "Put one face of each on paper and draw round it.", "Cube: every face is the same square."], ["Draw the faces of each shape.", "Circle the shape with all squares."],
          "“All the faces of a cube are the same square.”", [S3("cube", "cuboid", show=("faces2d",))]),
        S(["Make a triangle and a hexagon with straws.", "Count the straws: 3 and 6.", "6 sides is a hexagon."], ["Draw each shape.", "Number the sides."],
          "“A hexagon has 6 sides.”", [{"k": "shapes2d", "shapes": ["triangle", "hexagon"], "show": ["sides"]}]),
        S(["Make a pentagon with 5 straws.", "Put a counter on each straw.", "Count the counters: 5."], ["Draw the pentagon.", "Number the sides 1 to 5."],
          "“1, 2, 3, 4, 5 sides. A pentagon has 5 sides.”", [{"k": "shapes2d", "shape": "pentagon", "show": ["sides"]}]),
    ],
    "ido": [
        S(dots("box", 6), ["Open a box out flat.", "Number each face of the net 1 to 6."],
          "“The net shows every face flat. 6 faces.”", [S3("cuboid", show=("faces", "net"))]),
        S(["Hold a square-based pyramid.", "Stand it on a paper and draw round the base: a square.", "Draw round each side face: 4 triangles.", "Count: 1 + 4 = 5."], ["Draw the net: 1 square, 4 triangles.", "Number the faces 1 to 5."],
          "“1 square at the bottom and 4 triangles: 5 faces.”", [S3("square pyramid", show=("faces", "net"))]),
    ],
    "wedo": [
        S(dots("cube", 6), ["Draw the cube net (a cross of 6 squares).", "Color the 3 faces we can see.", "Count the faces we can not see: 3 more."],
          "“The picture hides 3 faces. 3 + 3 = 6.”", [S3("cube", show=("faces", "net"))]),
        S(["Press each face of a prism into play dough.", "Look at the prints: 2 triangles, 3 rectangles.", "Count all the prints: 5."], ["Draw the faces as 2D shapes.", "Tally the triangles and rectangles."],
          "“The faces are 2 triangles and 3 rectangles.”", [S3("triangular prism", show=("faces", "faces2d"))]),
        S(["Hold a tin.", "Put a flat hand on the top and bottom: flat.", "Roll the tin: the side is curved."], ["Draw 2 circles for the flat faces.", "Draw the side as a curved strip."],
          "“2 flat faces. The side is curved, so it is not a face.”", [S3("cylinder", show=("faces", "faces2d"))]),
        S(["Hold a ball, a cone and a tin.", "Stand each on paper and draw round the flat faces.", "Ball: 0. Cone: 1 circle. Tin: 2 circles."], ["Draw a table: shape and circle faces.", "Write 0, 1, 2."],
          "“The cone has 1 circle face and 1 curved surface.”", [S3("sphere", "cone", "cylinder", show=("faces", "faces2d"))]),
    ],
    "youdo": [
        S(dots("cube", 6), ["Draw the cube net.", "Number the 6 squares."], "“3 faces at the front, 3 at the back: 6.”", [S3("cube")]),
        S(dots("tall box", 6), ["Draw the net of the tall box.", "Count the rectangles and squares: 6."], "“Standing up or lying down, a rectangular prism has 6 faces.”", [S3("cuboid")]),
        S(dots("triangular pyramid", 4), ["Draw the net: 1 triangle in the middle, 3 around it.", "Number the faces 1 to 4."],
          "“The base is a triangle too. 4 faces.”", [S3("triangular pyramid", show=("faces", "net"))]),
        S(["Put a sticky dot on each face of a box.", "Count: 6.", "Put a cube next to it: 6 too."], ["Draw the box net and the cube net.", "Count the faces of each."],
          "“A rectangular prism has 6 faces too. Khadija is wrong.”", [S3("cube", "cuboid")]),
        S(["Put the 4 real solids in a row.", "Dot and count the faces of each.", "Write the number under each."], ["Draw a table: A, B, C, D.", "Write 6, 5, 6, 5."],
          "“Count every face, also the hidden ones.”", [S3("cuboid", "square pyramid", "cube", "triangular prism")]),
        S(["Hold a tin, a ball and a cone.", "Draw round each flat face on paper.", "Match each to its card."], ["Draw the circle faces of each shape.", "Write A, B or C next to each card."],
          "“Tin: 2 circle faces. Cone: 1. Ball: none.”", [S3("cylinder", "sphere", "cone", show=("faces", "faces2d"))]),
        S(["Get 5 tins.", "Put a counter on each circle face: 2 on each tin.", "Count the counters in 2s: 10."], ["Draw 5 tins.", "Draw 2 circles on each and count in 2s."],
          "“Each tin has 2 circle faces. 5 twos make 10.”", [{"k": "equalgroups", "groups": 5, "each": 2, "total": 10, "item": "circle faces"}, S3("cylinder", "cone", "sphere")]),
        S(["Count out 18 counters.", "Put 6 counters on each cube, 1 on each face.", "Count the cubes: 3."], ["Draw groups of 6 dots.", "Count on in 6s: 6, 12, 18."],
          "“1 cube uses 6 stickers. 3 cubes use 18.”", [{"k": "equalgroups", "groups": 3, "each": 6, "total": 18, "item": "stickers"}, {"k": "counters", "n": 18, "rows": 6}]),
    ],
    "exit": [
        S(["Hold a box and a tin.", "Dot each flat face.", "Box: 6. Tin: 2 (the side is curved)."], ["Draw the box net and the 2 tin circles."],
          "“The curved side is not a face.”", [S3("cuboid", "cylinder")]),
        S(dots("square-based pyramid", 5), ["Draw the net: 1 square and 4 triangles.", "Count: 5, not 4."],
          "“Do not forget the square face on the bottom. False: it has 5.”", [S3("square pyramid", show=("faces", "net"))]),
    ],
})

L["warm4_guides"] = [
    _gd(intro="In this box we add 8 and 2.", steps=["Show 8 in a ten frame.", "Add 2 more.", "The frame is full: 10."],
        point="8 and 2 is a bond to 10: the 2 fill the 2 empty squares.", ell="Frame: “8 + 2 = 10.”", tier2="Give a ten frame and 10 counters.",
        watch="Writing 9 (counting 8 again). Response: “Start at 8. Count on 2.”", tools=[{"k": "tenframe", "count": 8}],
        support=S(["Put 8 counters in a ten frame.", "Add 2 counters.", "No empty squares: 10."], ["Draw a ten frame with 8 dots.", "Draw 2 more dots in the gaps."],
                  "“8 and 2 make 10. The frame is full.”", [{"k": "tenframe", "count": 8}])),
    _gd(intro="In this box we count tens and ones.", steps=["Count the rods in tens: 10, 20, 30, 40.", "Count on the cubes: 41 to 46.", "Write 46."],
        point="Each rod is 10 ones bundled, so 4 rods are 40 and 6 cubes make 46.", ell="Frame: “4 tens and 6 ones is 46.”", tier2="Give real rods and cubes.",
        watch="Writing 64. Response: “Tens digit first.”", tools=[{"k": "bundles", "tens": 4, "ones": 6}],
        support=S(["Make 4 bundles of 10 straws and 6 single straws.", "Count the bundles in tens, then the ones."], ["Draw 4 long sticks and 6 dots.", "Write 46."],
                  "“10, 20, 30, 40, 41, 42 ... 46.”", [{"k": "pvchart", "cols": ["T", "O"], "digits": 46}])),
    _gd(intro="In this box we add 5 more stickers.", steps=["Start at 14.", "Count on 5: 15, 16, 17, 18, 19.", "Write 19."],
        point="We count on from 14 because the 14 stickers are already there.", ell="Frame: “14 and 5 more is 19.”", tier2="Count on with a number track.",
        watch="Counting all from 1. Response: “Start at 14.”", tools=[{"k": "numberline", "from": 10, "to": 20, "marks": [14], "jumps": [[14, 19, "+5"]]}],
        support=S(["Show 14 with 1 ten frame full and 4 counters.", "Add 5 counters.", "Count: 10 and 9 is 19."], ["Draw a number line from 10 to 20.", "Jump 5 from 14."],
                  "“14, then 15, 16, 17, 18, 19.”", [{"k": "tenframe", "count": 10, "count2": 4}])),
    _gd(intro="In this box we compare 67 and 76.", steps=["Look at the tens first.", "67 has 6 tens. 76 has 7 tens.", "Write &lt;."],
        point="The tens are worth more than the ones, so 6 tens is less than 7 tens: 67 &lt; 76.", ell="Frame: “67 is less than 76.”", tier2="Build both with rods and cubes.",
        watch="Writing &gt; because 7 ones is more. Response: “Compare the tens first.”", tools=[{"k": "compare", "a": 67, "b": 76}],
        support=S(["Build 67 and 76 with rods and cubes.", "Line up the rods.", "76 has 1 more rod."], ["Draw both as tens and ones.", "Circle the number with more tens."],
                  "“7 tens is more than 6 tens. 67 &lt; 76.”", [{"k": "bundles", "tens": 6, "ones": 7}, {"k": "compare", "a": 67, "b": 76}])),
]

# warm-up notes: render_site reads each warm4 box guide
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g


# ---- 27 Nov (best tools, G1 wave): every problem's 2-3 best tools, ranked (lesson model first), pre-loaded with its
# values, and each Visual / concrete support card's concrete + visual tool (handoff/team/BESTTOOLS.md). Keep this LAST.
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "tenframe", "count": 8}, {"k": "numberline", "from": 0, "to": 10, "jumps": [[8, 10, "+2"]]}, {"k": "partwhole", "whole": "?", "parts": [8, 2], "answer": 10}],
        [{"k": "bundles", "tens": 4, "ones": 6}, {"k": "pvchart", "cols": ["T", "O"], "digits": 46}, {"k": "base10", "a": 46, "op": "show", "cols": ["T", "O"]}],
        [{"k": "numberline", "from": 10, "to": 20, "marks": [14], "jumps": [[14, 19, "+5"]]}, {"k": "tenframe", "count": 10, "count2": 4}, {"k": "numbertrack", "from": 10, "to": 20, "marker": 14}],
        [{"k": "compare", "a": 67, "b": 76}, {"k": "bundles", "tens": 6, "ones": 7}, {"k": "base10", "a": 67, "b": 76, "op": "show", "cols": ["T", "O"]}],
    ],
    "prereq": [
        [{"k": "shapes3d", "shapes": ["cube", "cuboid"], "show": ["faces2d"]}, {"k": "nets", "shape": "cube"}, {"k": "shapes2d", "shapes": ["square", "circle", "triangle"], "show": ["sides"]}],
        [{"k": "shapes2d", "shapes": ["triangle", "hexagon"], "show": ["sides"]}, {"k": "shapehunt", "mode": "2d", "shapes": ["triangle", "hexagon"]}, {"k": "geoboard", "size": 5, "shapes": [[[0, 4], [4, 4], [2, 0]], [[1, 0], [3, 0], [4, 2], [3, 4], [1, 4], [0, 2]]], "show": ["sides"]}],
        [{"k": "shapes2d", "shape": "pentagon", "show": ["sides"]}, {"k": "shapehunt", "mode": "2d", "shapes": ["pentagon"]}, {"k": "geoboard", "size": 5, "shapes": [[[2, 0], [4, 1], [3, 4], [1, 4], [0, 1]]], "show": ["sides"]}],
    ],
    "ido": [
        [{"k": "shapes3d", "shapes": ["cuboid"], "show": ["faces", "net"]}, {"k": "nets", "shape": "cuboid"}, {"k": "shapes2d", "shapes": ["square", "circle", "triangle"], "show": ["sides"]}],
        [{"k": "shapes3d", "shapes": ["square pyramid"], "show": ["faces", "net"]}, {"k": "nets", "shape": "square pyramid"}, {"k": "shapes2d", "shapes": ["square", "circle", "triangle"], "show": ["sides"]}],
    ],
    "wedo": [
        [{"k": "shapes3d", "shapes": ["cube"], "show": ["faces", "net"]}, {"k": "nets", "shape": "cube"}, {"k": "shapes2d", "shapes": ["square", "circle", "triangle"], "show": ["sides"]}],
        [{"k": "shapes3d", "shapes": ["triangular prism"], "show": ["faces", "faces2d"]}, {"k": "nets", "shape": "triangular prism"}, {"k": "shapes2d", "shapes": ["square", "circle", "triangle"], "show": ["sides"]}],
        [{"k": "shapes3d", "shapes": ["cylinder"], "show": ["faces", "faces2d"]}, {"k": "shapes2d", "shapes": ["square", "circle", "triangle"], "show": ["sides"]}, {"k": "shapehunt", "mode": "3d", "shapes": ["cylinder"], "objects": ["tin"]}],
        [{"k": "shapes3d", "shapes": ["sphere", "cone", "cylinder"], "show": ["faces", "faces2d"]}, {"k": "shapes2d", "shapes": ["square", "circle", "triangle"], "show": ["sides"]}, {"k": "shapehunt", "mode": "3d", "shapes": ["sphere", "cone", "cylinder"], "objects": ["ball", "party hat", "tin"]}],
    ],
    "youdo": [
        [{"k": "shapes3d", "shapes": ["cube"], "show": ["faces"]}, {"k": "nets", "shape": "cube"}, {"k": "shapes2d", "shapes": ["square", "circle", "triangle"], "show": ["sides"]}],
        [{"k": "shapes3d", "shapes": ["cuboid"], "show": ["faces"]}, {"k": "nets", "shape": "cuboid"}, {"k": "shapes2d", "shapes": ["square", "circle", "triangle"], "show": ["sides"]}],
        [{"k": "shapes3d", "shapes": ["triangular pyramid"], "show": ["faces", "net"]}, {"k": "shapes2d", "shapes": ["square", "circle", "triangle"], "show": ["sides"]}, {"k": "shapehunt", "mode": "3d", "shapes": ["triangular pyramid"], "objects": ["box"]}],
        [{"k": "shapes3d", "shapes": ["cube", "cuboid"], "show": ["faces"]}, {"k": "nets", "shape": "cube"}, {"k": "shapes2d", "shapes": ["square", "circle", "triangle"], "show": ["sides"]}],
        [{"k": "shapes3d", "shapes": ["cuboid", "square pyramid", "cube", "triangular prism"], "show": ["faces"]}, {"k": "nets", "shape": "cuboid"}, {"k": "shapes2d", "shapes": ["square", "circle", "triangle"], "show": ["sides"]}],
        [{"k": "shapes3d", "shapes": ["cylinder", "sphere", "cone"], "show": ["faces", "faces2d"]}, {"k": "shapes2d", "shapes": ["square", "circle", "triangle"], "show": ["sides"]}, {"k": "shapehunt", "mode": "3d", "shapes": ["cylinder", "sphere", "cone"], "objects": ["ball", "party hat", "tin"]}],
        [{"k": "shapes3d", "shapes": ["cylinder", "cone", "sphere"], "show": ["faces"]}, {"k": "shapes2d", "shapes": ["square", "circle", "triangle"], "show": ["sides"]}, {"k": "shapehunt", "mode": "3d", "shapes": ["cylinder", "cone", "sphere"], "objects": ["ball", "party hat", "tin"]}],
        [{"k": "counters", "n": 18, "rows": 6}, {"k": "equalgroups", "groups": 3, "each": 6, "total": 18, "item": "stickers"}, {"k": "tenframe", "count": 18, "frames": 2}],
    ],
    "exit": [
        [{"k": "shapes3d", "shapes": ["cuboid", "cylinder"], "show": ["faces"]}, {"k": "nets", "shape": "cuboid"}, {"k": "shapes2d", "shapes": ["square", "circle", "triangle"], "show": ["sides"]}],
        [{"k": "shapes3d", "shapes": ["square pyramid"], "show": ["faces", "net"]}, {"k": "nets", "shape": "square pyramid"}, {"k": "shapes2d", "shapes": ["square", "circle", "triangle"], "show": ["sides"]}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "tenframe", "count": 8}, {"k": "tenframe", "count": 8, "count2": 2}),
        ({"k": "bundles", "tens": 4, "ones": 6}, {"k": "pvchart", "cols": ["T", "O"], "digits": 46}),
        ({"k": "tenframe", "count": 10, "count2": 4}, {"k": "numberline", "from": 10, "to": 20, "marks": [14], "jumps": [[14, 19, "+5"]]}),
        ({"k": "base10", "a": 67, "b": 76, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 6, "ones": 7}),
    ],
    "prereq": [
        ({"k": "shapes3d", "shapes": ["cube", "cuboid"], "show": ["faces2d"]}, {"k": "shapes2d", "shapes": ["square", "circle", "triangle"], "show": ["sides"]}),
        ({"k": "shapes2d", "shapes": ["triangle", "hexagon"], "show": ["sides"]}, {"k": "geoboard", "size": 5, "shapes": [[[0, 4], [4, 4], [2, 0]], [[1, 0], [3, 0], [4, 2], [3, 4], [1, 4], [0, 2]]], "show": ["sides"]}),
        ({"k": "shapes2d", "shape": "pentagon", "show": ["sides"]}, {"k": "geoboard", "size": 5, "shapes": [[[2, 0], [4, 1], [3, 4], [1, 4], [0, 1]]], "show": ["sides"]}),
    ],
    "ido": [
        ({"k": "shapes3d", "shapes": ["cuboid"], "show": ["faces", "net"]}, {"k": "shapehunt", "mode": "3d", "shapes": ["cuboid"], "objects": ["box"]}),
        ({"k": "shapes3d", "shapes": ["square pyramid"], "show": ["faces", "net"]}, {"k": "shapes2d", "shapes": ["square", "circle", "triangle"], "show": ["sides"]}),
    ],
    "wedo": [
        ({"k": "shapes3d", "shapes": ["cube"], "show": ["faces", "net"]}, {"k": "shapes2d", "shapes": ["square", "circle", "triangle"], "show": ["sides"]}),
        ({"k": "shapes3d", "shapes": ["triangular prism"], "show": ["faces", "faces2d"]}, {"k": "shapes2d", "shapes": ["square", "circle", "triangle"], "show": ["sides"]}),
        ({"k": "shapes3d", "shapes": ["cylinder"], "show": ["faces", "faces2d"]}, {"k": "shapes2d", "shapes": ["square", "circle", "triangle"], "show": ["sides"]}),
        ({"k": "shapes3d", "shapes": ["sphere", "cone", "cylinder"], "show": ["faces", "faces2d"]}, {"k": "shapes2d", "shapes": ["square", "circle", "triangle"], "show": ["sides"]}),
    ],
    "youdo": [
        ({"k": "shapes3d", "shapes": ["cube"], "show": ["faces"]}, {"k": "shapehunt", "mode": "3d", "shapes": ["cube"], "objects": ["dice"]}),
        ({"k": "shapes3d", "shapes": ["cuboid"], "show": ["faces"]}, {"k": "shapehunt", "mode": "3d", "shapes": ["cuboid"], "objects": ["box"]}),
        ({"k": "shapes3d", "shapes": ["triangular pyramid"], "show": ["faces", "net"]}, {"k": "shapes2d", "shapes": ["square", "circle", "triangle"], "show": ["sides"]}),
        ({"k": "shapes3d", "shapes": ["cube", "cuboid"], "show": ["faces"]}, {"k": "shapes2d", "shapes": ["square", "circle", "triangle"], "show": ["sides"]}),
        ({"k": "shapes3d", "shapes": ["cuboid", "square pyramid", "cube", "triangular prism"], "show": ["faces"]}, {"k": "shapehunt", "mode": "3d", "shapes": ["cuboid", "square pyramid", "cube"], "objects": ["box", "dice"]}),
        ({"k": "shapes3d", "shapes": ["cylinder", "sphere", "cone"], "show": ["faces", "faces2d"]}, {"k": "shapes2d", "shapes": ["square", "circle", "triangle"], "show": ["sides"]}),
        ({"k": "shapes3d", "shapes": ["cylinder", "cone", "sphere"], "show": ["faces"]}, {"k": "equalgroups", "groups": 5, "each": 2, "total": 10, "item": "circle faces"}),
        ({"k": "counters", "n": 18, "rows": 6}, {"k": "equalgroups", "groups": 3, "each": 6, "total": 18, "item": "stickers"}),
    ],
    "exit": [
        ({"k": "shapes3d", "shapes": ["cuboid", "cylinder"], "show": ["faces"]}, {"k": "shapehunt", "mode": "3d", "shapes": ["cuboid", "cylinder"], "objects": ["box", "tin"]}),
        ({"k": "shapes3d", "shapes": ["square pyramid"], "show": ["faces", "net"]}, {"k": "shapehunt", "mode": "3d", "shapes": ["square pyramid"], "objects": ["box"]}),
    ],
})

# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 8 + 2 on your fingers or a card.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 (fingers or the 10 card): 10', tool={'k': 'tenframe', 'count': 8}),
        dict(mode='hold_up', card='number', prompt='Show how many with your number cards.', choices=[45, 46, 47], answer=46, correct_when='Shows 46 (the number cards): 46', tool={'k': 'bundles', 'tens': 4, 'ones': 6}),
        dict(mode='hold_up', card='number', prompt='Show how many now with your number cards.', choices=[18, 19, 20], answer=19, correct_when='Shows 19 (the number cards): 19 stickers', tool={'k': 'numberline', 'from': 10, 'to': 20, 'marks': [14], 'jumps': [[14, 19, '+5']]}),
        dict(mode='hold_up', card='word', prompt='Show the sign card: greater than, less than or equal to.', choices=['<', '=', '>'], answer='<', correct_when='Shows <: 67 < 76', tool={'k': 'compare', 'a': 67, 'b': 76}),
    ],
    "prereq": [
        dict(mode='point', prompt='Point to a cube.', at=1, correct_when='Points to A', tool={'k': 'shapes3d', 'shapes': ['cube', 'cuboid'], 'show': ['faces2d']}),
        dict(mode='point', prompt='Point to a hexagon.', at=2, correct_when='Points to B', tool={'k': 'shapes2d', 'shapes': ['triangle', 'hexagon'], 'show': ['sides']}),
        dict(mode='hold_up', card='fingers', prompt='Show how many sides on your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'shapes2d', 'shape': 'pentagon', 'show': ['sides']}),
    ],
    "ido": [
        dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): A rectangular prism has 6 faces.', tool={'k': 'shapes3d', 'shapes': ['cuboid'], 'show': ['faces', 'net']}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ faces.', 'choices': [4, 5, 6], 'answer': 5, 'card': 'fingers'}, {'prompt': '___ square.', 'choices': [0, 1, 2], 'answer': 1, 'card': 'fingers'}, {'prompt': '___ triangles.', 'choices': [3, 4, 5], 'answer': 4, 'card': 'fingers'}], correct_when='Says 5, 1 and 4 (or holds up the cards): A square-based pyramid has 5 faces: 1 square and 4 triangles.', tool={'k': 'shapes3d', 'shapes': ['square pyramid'], 'show': ['faces', 'net']}),
    ],
    "wedo": [
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Talal right?', choices=['yes', 'no'], answer='no', correct_when='Shows no: No. Talal only counted the faces in the picture. A cube has 6 faces.', tool={'k': 'shapes3d', 'shapes': ['cube'], 'show': ['faces', 'net']}),
        dict(mode='say', prompt='Tell me the answers, then show each number with your cards.', frame='___ triangles and ___ rectangles', correct_when='Says 2, 3 and 5 (or holds up the cards): 2 triangles and 3 rectangles: 5 faces in all.', tool={'k': 'shapes3d', 'shapes': ['triangular prism'], 'show': ['faces', 'faces2d']}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ flat faces.', 'choices': [1, 2, 3], 'answer': 2, 'card': 'fingers'}, {'prompt': '___ curved surface.', 'choices': [0, 1, 2], 'answer': 1, 'card': 'fingers'}], correct_when='Says 2 and 1 (or holds up the cards): 2 flat faces (circles) and 1 curved surface', tool={'k': 'shapes3d', 'shapes': ['cylinder'], 'show': ['faces', 'faces2d']}),
        dict(mode='point', prompt='Point to the shape.', at=2, correct_when='Points to B, the cone', tool={'k': 'shapes3d', 'shapes': ['sphere', 'cone', 'cylinder'], 'show': ['faces', 'faces2d']}),
    ],
    "youdo": [
        dict(mode='hold_up', card='fingers', prompt='Show how many faces on your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): A cube has 6 faces.', tool={'k': 'shapes3d', 'shapes': ['cube'], 'show': ['faces']}),
        dict(mode='hold_up', card='fingers', prompt='Show how many faces on your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): A rectangular prism has 6 faces.', tool={'k': 'shapes3d', 'shapes': ['cuboid'], 'show': ['faces']}),
        dict(mode='hold_up', card='fingers', prompt='Show how many faces on your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): A triangular pyramid has 4 faces.', tool={'k': 'shapes3d', 'shapes': ['triangular pyramid'], 'show': ['faces', 'net']}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Khadija right?', choices=['yes', 'no'], answer='no', correct_when='Shows no: No. A rectangular prism has 6 faces too.', tool={'k': 'shapes3d', 'shapes': ['cube', 'cuboid'], 'show': ['faces']}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'A ___ B ... C ... D ...', 'choices': [5, 6, 7], 'answer': 6, 'card': 'fingers'}, {'prompt': 'A 6 B ___ C ... D ...', 'choices': [4, 5, 6], 'answer': 5, 'card': 'fingers'}, {'prompt': 'A 6 B 5 C ___ D ...', 'choices': [5, 6, 7], 'answer': 6, 'card': 'fingers'}, {'prompt': 'A 6 B 5 C 6 D ___.', 'choices': [4, 5, 6], 'answer': 5, 'card': 'fingers'}], correct_when='Says 6, 5, 6 and 5 (or holds up the cards): A 6 · B 5 · C 6 · D 5', tool={'k': 'shapes3d', 'shapes': ['cuboid', 'square pyramid', 'cube', 'triangular prism'], 'show': ['faces']}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '1 curved surface: ___.', 'choices': [0, 1, 2], 'answer': 1, 'card': 'fingers'}, {'prompt': '1 curved surface: ___.', 'choices': [1, 2, 3], 'answer': 2, 'card': 'fingers'}], correct_when='Says 1 and 2 (or holds up the cards): 1 circle face: C (cone) · 2 circle faces: A (cylinder) · no faces: B ...', tool={'k': 'shapes3d', 'shapes': ['cylinder', 'sphere', 'cone'], 'show': ['faces', 'faces2d']}),
        dict(mode='say', prompt='Tell me the answer.', frame='It is ___.', correct_when='Says it (or points while the adult says it): cylinders (2 circle faces each: 2, 4, 6, 8, 10)', tool={'k': 'shapes3d', 'shapes': ['cylinder', 'cone', 'sphere'], 'show': ['faces']}),
        dict(mode='hold_up', card='fingers', prompt='Show how many cubes on your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 after the steps: 3 cubes (6 + 6 + 6 = 18)', tool={'k': 'counters', 'n': 18, 'rows': 6}),
    ],
    "exit": [
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'A ___ faces B ... faces.', 'choices': [5, 6, 7], 'answer': 6, 'card': 'fingers'}, {'prompt': 'A 6 faces B ___ faces.', 'choices': [1, 2, 3], 'answer': 2, 'card': 'fingers'}], correct_when='Says 6, 2 and 1 (or holds up the cards): rectangular prism 6 faces · cylinder 2 faces (and 1 curved surface)', tool={'k': 'shapes3d', 'shapes': ['cuboid', 'cylinder'], 'show': ['faces']}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='false', correct_when='Shows false: False. It has 5 faces: 1 square and 4 triangles.', tool={'k': 'shapes3d', 'shapes': ['square pyramid'], 'show': ['faces', 'net']}),
    ],
})
