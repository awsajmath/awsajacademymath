"""Grade 1 · Make patterns with 2D and 3D shapes.
Sources: WRM Y2 Autumn Block 3 Step 12 (Make patterns with 2-D and 3-D shapes): teaching slides, worksheet, TA
pre-teach, true or false, and its Guide D teaching guide (Curriculum Hub). Slides give the I Do / We Do (what repeats,
the next shape, the shape in a position, draw a pattern, Laith's mistake), the worksheet gives the You Do (draw the next
shape, the missing shape, the 10th shape, choose the row that shows a pattern), the Guide D exit ticket gives the Exit.
Simplified for SPED / ELL: repeating patterns only (AB, AAB, ABB, ABC) with 2D shapes and 3D solids, and patterns that
change color, size or turn. Symmetrical patterns (WRM slides 14 to 17) are left for later."""
import svg
from lessons import _gd
from defs._cc_b1 import w4, choices, vis, big
from defs._g1_shapes import SQUARE, TRI, RECT, HEX, turn
from defs._yb14_c import S, mh, strip, rows

TRI_DN = turn(TRI, 180)
PM = lambda pat, items="shapes", **k: dict({"k": "patternmaker", "pattern": pat, "items": items}, **k)
SH = lambda *n: {"k": "shapes2d", "shapes": list(n)}
S3 = lambda *n: {"k": "shapes3d", "shapes": list(n)}

# pattern items
CIR_B, CIR_Y = S("circle", "blue"), S("circle", "yellow")
SQ_B = S(SQUARE, "blue")
TRI_Y = S(TRI, "yellow")
RECT_G = S(RECT, "green")


W4, WARM = w4([
    dict(q=big("10 − 4 = {B}"), a="6", slide="10 − 4 = ___", strand="Subtract facts", when="fluency", calc=True),
    dict(q=f'Count in twos.{big("14, 16, {B}")}', a="18", slide="Count in twos: 14, 16, ___", strand="Counting", when="last term"),
    dict(q=f'Count. How many?{vis(svg.base10(2, 6, s=11))}{big("{B}")}', a="26", slide="2 tens and 6 ones. How many?", strand="Place value", when="last month"),
    dict(q=big("32 + 40 = {B}"), a="72", slide="32 + 40 = ___", strand="Add tens", when="last month", calc=True),
])

L = dict(
    id="G1_Make_patterns_with_2D_and_3D_shapes", warm_h=30, check_h=46,
    tools=["patternmaker", "shapes2d", "shapes3d"],
    grade="Grade 1",
    title="Make patterns with 2D and 3D shapes",
    ican="I can find the repeating part of a pattern and say what comes next.",
    ccss="K.G.A.2",
    wrm="WRM Year 2 · Autumn Block 3 · Step 12",
    warm_domains=["Subtract facts", "Counting", "Place value", "Add tens"],
    warm4=W4, warm=WARM,
    prereq=[
        dict(q=f'Circle the <b>2D shape</b>.{vis(strip([S(TRI, "green"), ("pyramid", "green")], size=70, letters=True))}{choices(["A", "B"])}',
             a="A", slide="Circle the 2D shape: A or B?"),
        dict(q=f'Circle the <b>cone</b>.{vis(strip([("cylinder", "blue"), ("cone", "orange"), ("pyramid", "green")], size=64, letters=True))}{choices(["A", "B", "C"])}',
             a="B", slide="Circle the cone: A, B or C?"),
        dict(q=f'What comes next?<p class="big">up, down, up, down, ...</p>{choices(["up", "down"])}', a="up", slide="What comes next? up, down, up, down, ___"),
    ],
    intro=dict(
        vocab=[("pattern", "shapes that repeat in the same order"), ("repeat", "happen again and again"), ("repeating part", "the part that repeats")],
        svg=strip([CIR_B, TRI_Y, CIR_B, TRI_Y, CIR_B, TRI_Y], size=72, unit=2),
        rule="Find the repeating part. Say it. Then say what comes next.",
        stem="The next shape is a ___ because the pattern goes ___, ___.",
    ),
    ido=[
        dict(prompt="Circle the repeating part. Draw the next shape.", wide=True, svg=strip([SQ_B, CIR_Y, SQ_B, CIR_Y, SQ_B, "?"], size=84),
             a="repeating part: square, circle · next: circle",
             notes="Point and name each shape: “square, circle, square, circle, square.” Loop the first square and circle: “This part repeats.” SAY: “After a square comes a circle. The next shape is a circle.”"),
        dict(prompt="What is the next shape? Circle its name.", wide=True,
             svg=strip([("cone", "green"), ("cuboid", "pink"), ("pyramid", "yellow"), ("cone", "green"), ("cuboid", "pink"), ("pyramid", "yellow"), ("cone", "green"), "?"], size=72),
             work=choices(["cone", "rectangular prism", "pyramid"]), a="rectangular prism",
             notes="Name each solid aloud. Loop cone, rectangular prism, pyramid: 3 shapes repeat. SAY: “The next shape is a rectangular prism because the pattern goes cone, rectangular prism, pyramid.”"),
    ],
    wedo=[
        dict(prompt="Count to the 4th shape. Circle its name.", wide=True,
             svg=strip([("cube", "yellow"), ("sphere", "red"), ("cylinder", "purple"), ("cube", "yellow"), ("sphere", "red"), ("cylinder", "purple")], size=74, nums=True),
             work=choices(["cube", "sphere", "cylinder"]), a="cube",
             notes="Touch each solid and count: 1st, 2nd, 3rd, 4th. ASK: “What is the 4th shape?” (a cube) “What repeats?” (cube, sphere, cylinder)"),
        dict(prompt="Draw the next 2 shapes.", wide=True, svg=strip([S(RECT, "blue"), SQ_B, S(TRI, "blue"), S(RECT, "blue"), SQ_B, S(TRI, "blue"), S(RECT, "blue"), "?", "?"], size=66),
             a="square, triangle",
             notes="All shapes are blue, so look at the shape, not the color. Say the pattern together: “rectangle, square, triangle.” ASK: “What comes after a rectangle?”"),
        dict(prompt="Laith's pattern goes cube, cone, sphere, then repeats. Circle the mistake.", wide=True,
             svg=strip([("cube", "yellow"), ("cone", "pink"), ("sphere", "red"), ("cube", "yellow"), ("pyramid", "pink"), ("sphere", "red")], size=72, letters=True),
             work=choices(["A", "B", "C", "D", "E", "F"]), a="E: a pyramid, not a cone.",
             notes="Say Laith's pattern aloud. Touch each solid: “cube, cone, sphere, cube, ...” ASK: “Is that a cone?” (No, it is a pyramid.)"),
        dict(prompt="What is the next shape? Circle it.", wide=True,
             svg=strip([CIR_B, S("circle", "blue", s=0.5), S("circle", "blue", s=0.5), CIR_B, S("circle", "blue", s=0.5), S("circle", "blue", s=0.5), "?"], size=72),
             work=choices(["big circle", "small circle"]), a="big circle",
             notes="All circles: here the size changes. Say it: “big, small, small, big, small, small.” ASK: “What comes after small, small?”"),
    ],
    youdo=[
        dict(stars=1, prompt="Draw the next shape.", svg=strip([S("circle", "blue"), RECT_G, S("circle", "blue"), RECT_G, S("circle", "blue"), "?"], size=58),
             a="rectangle"),
        dict(stars=1, prompt="What is the next shape? Circle its name.",
             svg=strip([("cube", "orange"), ("sphere", "blue"), ("cube", "orange"), ("sphere", "blue"), "?"], size=62),
             work=choices(["cube", "sphere"]), a="cube"),
        dict(stars=1, wide=True, prompt="Circle the repeating part.", svg=strip([TRI_Y, TRI_Y, S(SQUARE, "pink"), TRI_Y, TRI_Y, S(SQUARE, "pink")], size=60),
             a="triangle, triangle, square"),
        dict(stars=2, prompt="Find the missing shape. Circle its name.",
             svg=strip([("cylinder", "purple"), "?", ("cone", "orange"), ("cylinder", "purple"), ("sphere", "teal")], size=62),
             work=choices(["cylinder", "sphere", "cone"]), a="sphere"),
        dict(stars=2, prompt="Draw the next shape.", svg=strip([S(TRI, "green"), S(TRI_DN, "green"), S(TRI, "green"), S(TRI_DN, "green"), S(TRI, "green"), "?"], size=58),
             a="a triangle pointing down"),
        dict(stars=2, prompt="What color is the next square? Circle it.",
             svg=strip([S(SQUARE, "red"), S(SQUARE, "blue"), S(SQUARE, "yellow"), S(SQUARE, "red"), S(SQUARE, "blue"), S(SQUARE, "yellow"), S(SQUARE, "red"), "?"], size=52),
             work=choices(["red", "blue", "yellow"]), a="blue"),
        dict(stars=3, prompt="What is the 10th shape? Circle its name.",
             svg=strip([S(HEX, "orange"), S("circle", "teal"), S(HEX, "orange"), S("circle", "teal")], size=62, nums=True),
             work=choices(["hexagon", "circle"]), a="circle (hexagons are 1st, 3rd, 5th...; circles are 2nd, 4th, 6th, 8th, 10th)"),
        dict(stars=3, wide=True, prompt="Circle the pattern that goes cylinder, pyramid, pyramid.",
             svg=rows([[("pyramid", "red"), ("cylinder", "blue"), ("cylinder", "blue"), ("pyramid", "red"), ("cylinder", "blue"), ("cylinder", "blue")],
                       [("cylinder", "blue"), ("pyramid", "red"), ("pyramid", "red"), ("cylinder", "blue"), ("pyramid", "red"), ("pyramid", "red")],
                       [("cylinder", "blue"), ("pyramid", "red"), ("cylinder", "blue"), ("pyramid", "red"), ("cylinder", "blue"), ("pyramid", "red")]], size=56),
             work=choices(["A", "B", "C"]), a="B"),
    ],
    exit=[
        dict(wide=True, prompt="Draw the next shape.", svg=strip([CIR_B, TRI_Y, S(SQUARE, "green"), CIR_B, TRI_Y, S(SQUARE, "green"), "?"], size=62),
             a="circle"),
        dict(wide=True, prompt="What is the 10th shape? Circle its name.",
             svg=strip([("cone", "green"), ("cuboid", "pink"), ("pyramid", "yellow"), ("cone", "green"), ("cuboid", "pink"), ("pyramid", "yellow")], size=58),
             work=choices(["cone", "rectangular prism", "pyramid"]), a="cone (positions 1, 4, 7, 10 are cones)"),
    ],
)
L["student_intro"] = "In this lesson we will find the repeating part of a pattern and say what comes next."

L["guide_src"] = "Guide D · WRM Y2 · Autumn · Block 3 · Step 12 · Make patterns with 2-D and 3-D shapes"
L["guide_url"] = "https://drive.google.com/file/d/1ZhOG4GLdqi7dD2hdmzKA54MtXE7e2BJ4/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>A repeating pattern has a part that repeats in the same order. Find the repeating part, then say what comes next: “The next shape is a ___ because the pattern goes ___, ___.”</p>
<div class="dnm"><b>Do not miss:</b> name the repeating part first, then continue or predict. Patterns can have 2 or 3 shapes in the repeating part (not only ABAB). Look at the shape, not only the color.</div>
<h4>Key model</h4><p>Real shape tiles and solids laid in a row; loop the repeating part.</p>
<h4>Avoid</h4><p>Jumping to the 10th shape before the repeating part is named. Symmetrical patterns (WRM slides 14 to 17) are left for later.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: subtract facts, counting, place value, add tens.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Find a 2D shape.</li><li>Name a cone.</li><li>Continue a word pattern: up, down.</li></ul>
<div class="dnm"><b>Gate:</b> if students cannot name the shapes, they cannot say the pattern. Name the tiles and solids first, then run the instructional assistant pre-teach: a row of shapes, “What shape comes next?”</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>pattern</b> = shapes that repeat in the same order</li><li><b>repeat</b> = happen again and again</li><li><b>repeating part</b> = the part that repeats</li></ul>
<h4>Teacher words</h4><ul><li>“What shapes can you see?”</li><li>“What is the repeating part? Show me.”</li><li>“What is the next shape? How do you know?”</li><li>“What is the 10th shape? How do you know?”</li></ul>
<h4>Routine</h4><p>See it, touch each shape, say the repeating part, build the next part. Chant the repeating part: choral, partner, alone.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Name each shape in a 2-shape pattern; loop the repeating part; say the next shape.</li><li>A 3-shape pattern of solids: the repeating part is cone, rectangular prism, pyramid.</li></ol>
<h4>Watch for</h4><ul><li><b>Starts the pattern again from the wrong shape:</b> “Say the pattern from the start. What comes after a square?”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>A makes a pattern with 4 tiles or solids. B says the repeating part and adds the next shape. Swap.</p>
<h4>Watch for</h4><ul><li><b>Copies by color, not shape:</b> “Name the shape, not the color.”</li><li><b>Only makes ABAB:</b> “Make a pattern of 3 that repeats.”</li><li><b>Names a pyramid as a cone:</b> “A cone has a round face and a point.”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Shape tiles and solids on every table. Check every student's first ★ problem within 2 minutes. Read each question aloud.</p>
<h4>Skip if overloaded</h4><p>Protect: draw the next shape, circle the repeating part, the missing shape. Leave the 10th shape and the row choice until the repeating part is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>circle, triangle, square, ...: the next shape is a circle. Shows: finds the repeating part and continues.</li><li>cone, rectangular prism, pyramid, ...: the 10th shape is a cone. Shows: finds a shape by position.</li></ul>
<h4>Show call</h4><p>Show square, circle, circle, square, circle, ___ with a student's answer “square”. “Is it right? Say the repeating part.” (No: square, circle, circle, so the next shape is a circle.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“The repeating part is ___, ___.” “The next shape is a ___ because the pattern goes ___, ___.” “The 10th shape is a ___ because ...”</p><h4>Support</h4><p>Shape tiles, solids, pattern strips; a finger to point to each shape.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    tier2="Read every box aloud. Help: count back 4 from 10 on fingers; count in twos on a hundred square; count the rods as 10s; add 4 tens to 32 on a hundred square.")
for p, g in zip(L["prereq"], [
    _gd(intro="In this problem we find the flat shape.", steps=["Look at A and B.", "Which is flat?", "Circle A: the triangle."], tools=[SH("triangle"), S3("square pyramid")],
        point="A 2D shape is flat; a 3D shape is solid.", say="“Which one is flat?”", ell="Gesture: flat hand for 2D, two hands round a solid for 3D.",
        tier2="Hold a triangle tile and a real pyramid.", watch="Circling the pyramid (same color). Response: “Is it flat or solid?”",
        stuck="Gate: if naming is not secure, run the instructional assistant pre-teach first."),
    _gd(intro="In this problem we find the cone.", steps=["Name each solid.", "Find the one with a point and a round face.", "Circle B."], tools=[S3("cylinder", "cone", "square pyramid")],
        point="Name 3D shapes: a cone has a round face and a point.", say="“Which is the cone?”", ell="Word cards: cylinder, cone, pyramid.",
        tier2="Hold the real cone and pyramid.", watch="Choosing the pyramid. Response: “Is the bottom round or square?”"),
    _gd(intro="In this problem we say what comes next.", steps=["Say the words: up, down, up, down.", "What comes after down?", "Circle up."], tools=[PM("AB", "colors")],
        point="A pattern repeats: up, down.", say="“Say it with me and move your arm.”", ell="Act it out: hand up, hand down.",
        tier2="Stand up and sit down for each word.", watch="Saying down. Response: “Say it again from the start.”"),
]): p["guide"] = g
L["learn_guide"] = _gd(intro="In this part we learn 3 words: pattern, repeat and repeating part.",
                       point="A pattern has a part that repeats in the same order. Find it first, then say what comes next.",
                       ell="Pre-teach 3 words. Chant the repeating part and clap on each shape.",
                       student="“The next shape is a ___ because the pattern goes ___, ___.” Rehearse: choral, partner, on your own.",
                       tier2="Build the pattern with real tiles. Put a hoop or a loop of string round the repeating part.")
for p, g in zip(L["ido"], [
    _gd(intro="In this problem we find the repeating part of square, circle.", steps=["Name each shape.", "Loop square, circle: it repeats.", "Say the pattern: square, circle, square, circle.", "Draw the next shape: a circle."],
        tools=[PM("AB")], point="The repeating part is square, circle; after a square comes a circle.", say="“What is the repeating part? Show me.”",
        student="“The next shape is a circle because the pattern goes square, circle.”", ell="Point and name each shape together.",
        tier2="Lay real square and circle tiles in a row.", watch="Drawing a square. Response: “What comes after a square?”"),
    _gd(intro="In this problem 3 solids repeat.", steps=["Name each solid.", "Loop cone, rectangular prism, pyramid.", "The last shape is a cone.", "After a cone comes a rectangular prism."],
        tools=[S3("cone", "cuboid", "square pyramid"), PM("ABC")], point="A repeating part can have 3 shapes.", say="“How many shapes repeat?”",
        student="“The next shape is a rectangular prism because the pattern goes cone, rectangular prism, pyramid.”", ell="Chant: “cone, rectangular prism, pyramid”.",
        tier2="Build it with real solids.", watch="Choosing pyramid (thinks AB). Response: “How many shapes in the repeating part?”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="In this problem we find the 4th shape.", steps=["Put a finger on shape 1.", "Count: 1st, 2nd, 3rd, 4th.", "The 4th shape is a cube.", "Circle cube."],
        tools=[S3("cube", "sphere", "cylinder"), PM("ABC")], point="Count each shape in order to find a position.", say="“Touch and count to the 4th.”",
        student="“The 4th shape is a cube.”", ell="Teach 1st, 2nd, 3rd, 4th with the numbers under the shapes.", tier2="Put a counter on each shape as you count.",
        watch="Counting from the wrong end. Response: “Start at 1 on the left.”"),
    _gd(intro="In this problem the shapes are all blue.", steps=["Say the pattern: rectangle, square, triangle.", "The last shape is a rectangle.", "Draw a square.", "Then draw a triangle."],
        tools=[PM("ABC", "shape"), SH("rectangle", "square", "triangle")], point="Same color: look at the shape.", say="“What comes after a rectangle?”",
        student="“The next shapes are a square and a triangle.”", ell="Frame: “After a ___ comes a ___.”", tier2="Build it with blue tiles and add the next 2.",
        watch="Drawing a rectangle again. Response: “Say the repeating part. What comes after a rectangle?”"),
    _gd(intro="In this problem we check Laith's pattern.", steps=["Say Laith's pattern: cube, cone, sphere.", "Check each solid.", "E is a pyramid, not a cone.", "Circle E."],
        tools=[S3("cube", "cone", "sphere", "square pyramid"), PM("ABC", mistake=5)], point="Check each shape against the repeating part.", say="“Is that a cone?”",
        student="“E is wrong. It should be a cone.”", ell="Frame: “___ is wrong. It should be a ___.”", tier2="Hold the real cone and pyramid side by side.",
        watch="Thinking the pattern is right (pink like the cone). Response: “Look at the shape, not the color.”"),
    _gd(intro="In this problem the size changes.", steps=["Say it: big, small, small.", "Again: big, small, small.", "The next shape is big.", "Circle big circle."],
        tools=[PM("ABB", "shape")], point="A pattern can change size.", say="“What comes after small, small?”", student="“The next shape is a big circle.”",
        ell="Gesture: arms wide for big, hands close for small.", tier2="Use big and small circle tiles.", watch="Choosing small. Response: “Say the repeating part: big, small, small.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem circle and rectangle repeat.", steps=["Name each shape.", "Say the repeating part: circle, rectangle.", "The last shape is a circle.", "Draw a rectangle."],
        tools=[PM("AB")], point="★ Continue an AB pattern.", tell="“Say the pattern aloud before you draw.”", ell="Frame: “After a circle comes a ___.”",
        tier2="Build it with tiles and add the next one.", watch="Drawing a circle. Response: “What comes after a circle?”"),
    _gd(intro="In this problem cube and sphere repeat.", steps=["Name each solid.", "Say: cube, sphere, cube, sphere.", "Next is a cube.", "Circle cube."],
        tools=[S3("cube", "sphere"), PM("AB")], point="★ Continue an AB pattern of solids.", tell="“Point to each solid as you say it.”",
        ell="Name the 2 solids first: cube, sphere.", tier2="Build it with a real cube and sphere.", watch="Circling sphere. Response: “What was the last shape? What comes after it?”"),
    _gd(intro="In this problem we find the repeating part.", steps=["Name each shape.", "Find where it starts again.", "Draw a loop round triangle, triangle, square."],
        tools=[PM("AAB")], point="★ The repeating part is triangle, triangle, square.", tell="“Find where the pattern starts again.”",
        ell="Frame: “The repeating part is ___, ___, ___.”", tier2="Cover the shapes after the first square.",
        watch="Looping only triangle, square. Response: “Does the pattern start with 1 triangle or 2?”"),
    _gd(intro="In this problem a shape is missing.", steps=["Look at the end: cylinder, sphere.", "The repeating part is cylinder, sphere, cone.", "Say the pattern from the start.", "The box is a sphere. Circle sphere."],
        tools=[S3("cylinder", "sphere", "cone"), PM("ABC")], point="★★ Use the repeating part to find a missing shape.", tell="“Say the pattern. What fits in the box?”",
        ell="Frame: “The missing shape is a ___.”", tier2="Build it with real solids and leave a gap.", watch="Circling cone (copies the next shape). Response: “Look at the end. What comes after a cylinder?”"),
    _gd(intro="In this problem the triangle turns.", steps=["Say: up, down, up, down, up.", "The last triangle points up.", "Draw a triangle pointing down."],
        tools=[PM("AB", "shape"), SH("triangle", {"name": "triangle", "rotate": 180})], point="★★ A pattern can change turn.", tell="“Look at which way the triangle points.”",
        ell="Gesture: point up, point down.", tier2="Turn a real triangle tile up and down.", watch="Drawing a triangle pointing up. Response: “Say it: up, down, up, down, up, ...”"),
    _gd(intro="In this problem the color changes.", steps=["Say the colors: red, blue, yellow.", "Again: red, blue, yellow, red.", "Next is blue.", "Circle blue."],
        tools=[PM("ABC", "colors")], point="★★ A pattern can change color.", tell="“All squares: look at the color.”", ell="Name the 3 colors first.",
        tier2="Build it with red, blue and yellow cubes.", watch="Circling yellow (thinks AB). Response: “How many colors repeat?”"),
    _gd(intro="In this problem we find the 10th shape.", steps=["The repeating part is hexagon, circle.", "Hexagons are 1st, 3rd, 5th, 7th, 9th.", "Circles are 2nd, 4th, 6th, 8th, 10th.", "Circle circle."],
        tools=[PM("AB", repeats=5, blanks=0), {"k": "numbertrack", "from": 1, "to": 10}], point="★★★ Find a shape by position: circles are in the even places.",
        tell="“Keep the pattern going in your head to the 10th.”", ell="Frame: “The 10th shape is a ___ because ...”",
        tier2="Lay tiles all the way to the 10th and count.", watch="Answering hexagon. Response: “Point to each one to the 10th.”", reveals="Finds a far position. Skip if overloaded."),
    _gd(intro="In this problem we match words to a pattern.", steps=["Read: cylinder, pyramid, pyramid.", "Say each row aloud.", "Row B goes cylinder, pyramid, pyramid.", "Circle B."],
        tools=[S3("cylinder", "square pyramid"), PM("ABB")], point="★★★ Match a written pattern to a picture.", tell="“Check the whole row, not just the start.”",
        ell="Read the 3 words together, pointing to a solid each time.", tier2="Cover all but one row at a time.",
        watch="Choosing C (starts with a cylinder). Response: “Is the next shape 1 pyramid or 2?”", reveals="Reads an ABB pattern. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="In this problem circle, triangle, square repeat.", steps=["Say the repeating part: circle, triangle, square.", "The last shape is a square.", "Draw a circle."],
        tools=[PM("ABC")], point="Find the repeating part and continue.", reveals="Continues an ABC pattern.", ell="Read the prompt aloud.", tier2="Allow tiles.",
        watch="Drawing a triangle. Note it; chant the repeating part tomorrow."),
    _gd(intro="In this problem we find the 10th shape.", steps=["The repeating part is cone, rectangular prism, pyramid.", "Cones are 1st, 4th, 7th, 10th.", "Circle cone."],
        tools=[PM("ABC", repeats=3, blanks=1), {"k": "numbertrack", "from": 1, "to": 10}], point="Find a shape by position.", reveals="Uses the repeating part to find the 10th shape.",
        ell="Read the prompt aloud.", tier2="Allow solids to lay out to 10.", watch="Answering pyramid. Note it; lay out shapes to the 10th tomorrow."),
]): p["guide"] = g


# ---- 27 Nov (content gaps): Visual / concrete support on every problem, warm-up box notes
from defs._gapg1 import S, add_support, warm_guides, W, TF, NL, BUN, PV, HUND, SH2, SH3  # noqa: E402
_PM = lambda p, items="shapes", **k: dict({"k": "patternmaker", "pattern": p, "items": items}, **k)


def _pat(unit, nxt, tools, say=None, real="card shapes"):
    """a repeating pattern: build it, say it, ring the repeating part, find what comes next."""
    return S([f"Lay out the pattern with {real}.", f"Say it aloud: {unit}, {unit} ...", f"Ring the part that repeats. The next one is a {nxt}."],
             ["Draw the pattern as simple shapes.", f"Draw a loop round each “{unit}”.", f"Draw the next: a {nxt}."],
             say or f"“The pattern goes {unit}. Next is a {nxt}.”", tools)


add_support(L, {
    "prereq": [
        S(["Hold a flat card triangle and a solid pyramid.", "The flat one lies flat on the table: 2D."], ["Trace round the flat shape.", "A 2D shape is flat, like a drawing."],
          "“2D shapes are flat.”", [SH2("triangle"), SH3("square pyramid")]),
        S(["Hold a cylinder, a cone and a pyramid.", "Feel for 1 point and 1 circle face: the cone."], ["Draw a circle at the bottom and a point at the top.", "Find the one that matches."],
          "“A cone has 1 point and a round face.”", [SH3(["cylinder", "cone", "square pyramid"])]),
        S(["Act it out: arm up, arm down, up, down.", "What comes next? Up."], ["Draw arrows: up, down, up, down.", "Loop each “up, down”."], "“Up, down repeats. Next is up.”",
          [_PM("AB", "colors")]),
    ],
    "ido": [
        _pat("square, circle", "circle", [_PM("AB")]),
        _pat("cone, rectangular prism, pyramid", "rectangular prism", [SH3(["cone", "cuboid", "square pyramid"]), _PM("ABC")], real="solid shapes"),
    ],
    "wedo": [
        S(["Lay out the solids: cube, sphere, cylinder, cube ...", "Touch and count: 1st, 2nd, 3rd, 4th.", "The 4th is a cube."], ["Number each shape in the picture.", "Point to number 4."],
          "“Count from the first. The 4th is a cube.”", [SH3(["cube", "sphere", "cylinder"]), {"k": "numbertrack", "from": 1, "to": 6}]),
        _pat("rectangle, square, triangle", "square, then a triangle", [_PM("ABC", "shape"), SH2(["rectangle", "square", "triangle"])]),
        S(["Lay out the solids: cube, cone, sphere, cube, pyramid, sphere.", "Say Laith's rule as you touch each one.", "The 5th does not match: a pyramid."], ["Write the rule under each shape: cube, cone, sphere ...", "Circle the one that does not match."],
          "“Say the rule. Find the one that breaks it.”", [SH3(["cube", "cone", "sphere", "square pyramid"]), _PM("ABC", mistake=5)]),
        _pat("big, small, small", "big circle", [_PM("ABB", "shape")], real="big and small paper circles"),
    ],
    "youdo": [
        _pat("circle, rectangle", "rectangle", [_PM("AB")]),
        _pat("cube, sphere", "cube", [SH3(["cube", "sphere"]), _PM("AB")], real="solid shapes"),
        _pat("triangle, triangle, square", "triangle", [_PM("AAB")], say="“Triangle, triangle, square repeats. That is the part to ring.”"),
        S(["Lay out the solids with a gap: cylinder, ?, cone, cylinder, sphere.", "The pattern is cylinder, sphere, cone.", "The gap is a sphere."], ["Write the names under the pictures.", "Look at the next group to see what is missing."],
          "“Use the next group to find the missing shape.”", [SH3(["cylinder", "sphere", "cone"]), _PM("ABC")]),
        _pat("up, down", "triangle pointing down", [_PM("AB", "shape"), SH2(["triangle", {"name": "triangle", "rotate": 180}])], real="a card triangle you turn"),
        _pat("red, blue, yellow", "blue square", [_PM("ABC", "colors")], real="colored cubes", say="“Red, blue, yellow repeats. After red is blue.”"),
        S(["Lay out hexagon, circle, hexagon, circle ... to 10.", "Count along: the 10th is a circle.", "Even places are circles."], ["Write 1 to 10 under the shapes.", "Circles are on 2, 4, 6, 8, 10."],
          "“Keep the pattern going to the 10th.”", [_PM("AB", repeats=5, blanks=0), {"k": "numbertrack", "from": 1, "to": 10}]),
        S(["Build each row with solids.", "Say each row aloud.", "Find the row that says cylinder, pyramid, pyramid."], ["Write the names under each row.", "Loop the repeating part."],
          "“Say each pattern. Which one matches?”", [SH3(["cylinder", "square pyramid"]), _PM("ABB")]),
    ],
    "exit": [
        _pat("circle, triangle, square", "circle", [_PM("ABC")]),
        S(["Lay out cone, rectangular prism, pyramid ... to 10 shapes.", "Count along: the 10th is a cone.", "Cones are on 1, 4, 7, 10."], ["Write 1 to 10 under the shapes.", "Loop each group of 3."],
          "“Keep the pattern going to the 10th.”", [_PM("ABC", repeats=3, blanks=1), {"k": "numbertrack", "from": 1, "to": 10}]),
    ],
})

warm_guides(L, [
    W("In this box we take 4 from 10.", ["Show 10 on a ten frame.", "Take away 4.", "Count what is left: 6."], "10 − 4 = 6, because 4 and 6 make 10.",
      "Frame: “10 − 4 = ___.”", "Use a ten frame and counters.", "Writing 14 (added). Response: “Take away means fewer.”", [TF(10), NL(0, 10, [10, 6, "−4"])],
      S(["Fill a ten frame with 10 counters.", "Take 4 off. Count: 6."], ["Draw a ten frame with 10 dots.", "Cross out 4."], "“4 and 6 make 10.”", [TF(10), NL(0, 10, [10, 6, "−4"])])),
    W("In this box we count in 2s.", ["Say 14, 16.", "Add 2 each time.", "Next is 18."], "Counting in 2s: 2 more each time.",
      "Frame: “After 16 comes ___.”", "Count pairs of cubes.", "Writing 17. Response: “We count in 2s.”", [NL(12, 20, [14, 16, "+2"], [16, 18, "+2"]), HUND([14, 16, 18])],
      S(["Put out pairs of cubes.", "Count on in 2s from 14: 16, 18."], ["Draw jumps of 2 on a number line."], "“2 more each time.”", [NL(12, 20, [14, 16, "+2"], [16, 18, "+2"])])),
    W("In this box we find 2 tens and 6 ones.", ["Count the rods in 10s: 10, 20.", "Count on the cubes: 21 to 26.", "Write 26."], "2 tens and 6 ones is 26.",
      "Frame: “2 tens and 6 ones is ___.”", "Build it with rods and cubes.", "Writing 62 or 8. Response: “Tens digit first.”", [BUN(26), PV(26)],
      S(["Build 2 rods and 6 cubes.", "Count in 10s, then on: 26."], ["Write 2 under T and 6 under O.", "Read it: 26."], "“2 tens and 6 ones is 26.”", [BUN(26), PV(26)])),
    W("In this box we add 4 tens to 32.", ["32 is 3 tens and 2 ones.", "Add 4 tens: 7 tens.", "The ones stay 2: 72."], "Adding tens changes only the tens digit.",
      "Frame: “3 tens and 4 tens is 7 tens.”", "Build 32 and add 4 rods.", "Writing 36 (added 4 ones). Response: “40 is 4 tens.”", [BUN(32), HUND([32, 42, 52, 62, 72])],
      S(["Build 32 with rods and cubes.", "Add 4 rods. Count in 10s from 32: 42, 52, 62, 72."], ["Find 32 on a hundred square.", "Go down 4 rows: 72."], "“Only the tens change.”",
        [BUN(72), HUND([32, 42, 52, 62, 72])])),
])


# ---- 27 Nov (best tools, G1 wave): every problem's 2-3 best tools, ranked (lesson model first), pre-loaded with its
# values, and each Visual / concrete support card's concrete + visual tool (handoff/team/BESTTOOLS.md). Keep this LAST.
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "tenframe", "count": 10, "frames": 2}, {"k": "numberline", "from": 0, "to": 10, "jumps": [[10, 6, "−4"]]}, {"k": "partwhole", "whole": 10, "parts": [4, "?"], "answer": 6}],
        [{"k": "numberline", "from": 12, "to": 20, "jumps": [[14, 16, "+2"], [16, 18, "+2"]]}, {"k": "hundred", "shade": [14, 16, 18]}, {"k": "numbertrack", "from": 12, "to": 20}],
        [{"k": "bundles", "tens": 2, "ones": 6}, {"k": "pvchart", "digits": 26, "cols": ["T", "O"]}, {"k": "base10", "a": 26, "op": "show", "cols": ["T", "O"]}],
        [{"k": "bundles", "tens": 3, "ones": 2}, {"k": "hundred", "shade": [32, 42, 52, 62, 72]}, {"k": "base10", "a": 32, "b": 40, "op": "+", "cols": ["T", "O"], "answer": 72}],
    ],
    "prereq": [
        [{"k": "shapes2d", "shapes": ["triangle"]}, {"k": "shapes3d", "shapes": ["square pyramid"]}, {"k": "patternblocks", "pieces": ["triangle"]}],
        [{"k": "shapes3d", "shapes": ["cylinder", "cone", "square pyramid"]}, {"k": "shapehunt", "mode": "3d", "shapes": ["cylinder", "cone", "square pyramid"], "objects": ["box", "party hat", "tin"]}],
        [{"k": "patternmaker", "pattern": "AB", "items": "colors"}, {"k": "actionpattern", "pattern": "AB", "actions": ["clap", "stamp"], "repeats": 2}],
    ],
    "ido": [
        [{"k": "patternmaker", "pattern": "AB", "items": "shapes"}, {"k": "actionpattern", "pattern": "AB", "actions": ["clap", "stamp"], "repeats": 2}],
        [{"k": "patternmaker", "pattern": "ABC", "items": "shapes"}, {"k": "shapes3d", "shapes": ["cone", "cuboid", "square pyramid"]}, {"k": "actionpattern", "pattern": "ABC", "actions": ["clap", "stamp", "tap"], "repeats": 2}],
    ],
    "wedo": [
        [{"k": "patternmaker", "pattern": "ABC", "items": "shapes"}, {"k": "shapes3d", "shapes": ["cube", "sphere", "cylinder"]}, {"k": "actionpattern", "pattern": "ABC", "actions": ["clap", "stamp", "tap"], "repeats": 2}],
        [{"k": "patternmaker", "pattern": "ABC", "items": "shape"}, {"k": "shapes2d", "shapes": ["rectangle", "square", "triangle"]}, {"k": "patternblocks", "pieces": ["square", "triangle"]}],
        [{"k": "patternmaker", "pattern": "ABC", "items": "shapes", "mistake": 5}, {"k": "shapes3d", "shapes": ["cube", "cone", "sphere", "square pyramid"]}, {"k": "actionpattern", "pattern": "ABC", "actions": ["clap", "stamp", "tap"], "repeats": 2}],
        [{"k": "patternmaker", "pattern": "ABB", "items": "shape"}, {"k": "actionpattern", "pattern": "ABB", "actions": ["clap", "stamp"], "repeats": 2}],
    ],
    "youdo": [
        [{"k": "patternmaker", "pattern": "AB", "items": "shapes"}, {"k": "actionpattern", "pattern": "AB", "actions": ["clap", "stamp"], "repeats": 2}],
        [{"k": "patternmaker", "pattern": "AB", "items": "shapes"}, {"k": "shapes3d", "shapes": ["cube", "sphere"]}, {"k": "actionpattern", "pattern": "AB", "actions": ["clap", "stamp"], "repeats": 2}],
        [{"k": "patternmaker", "pattern": "AAB", "items": "shapes"}, {"k": "actionpattern", "pattern": "AAB", "actions": ["clap", "stamp"], "repeats": 2}],
        [{"k": "patternmaker", "pattern": "ABC", "items": "shapes"}, {"k": "shapes3d", "shapes": ["cylinder", "sphere", "cone"]}, {"k": "actionpattern", "pattern": "ABC", "actions": ["clap", "stamp", "tap"], "repeats": 2}],
        [{"k": "patternmaker", "pattern": "AB", "items": "shape"}, {"k": "shapes2d", "shapes": ["triangle", {"name": "triangle", "rotate": 180}]}, {"k": "patternblocks", "pieces": ["triangle", "triangle"]}],
        [{"k": "patternmaker", "pattern": "ABC", "items": "colors"}, {"k": "actionpattern", "pattern": "ABC", "actions": ["clap", "stamp", "tap"], "repeats": 2}],
        [{"k": "patternmaker", "pattern": "AB", "items": "shapes", "repeats": 5, "blanks": 0}, {"k": "actionpattern", "pattern": "AB", "actions": ["clap", "stamp"], "repeats": 2}, {"k": "numbertrack", "from": 1, "to": 10}],
        [{"k": "patternmaker", "pattern": "ABB", "items": "shapes"}, {"k": "shapes3d", "shapes": ["cylinder", "square pyramid"]}, {"k": "actionpattern", "pattern": "ABB", "actions": ["clap", "stamp"], "repeats": 2}],
    ],
    "exit": [
        [{"k": "patternmaker", "pattern": "ABC", "items": "shapes"}, {"k": "actionpattern", "pattern": "ABC", "actions": ["clap", "stamp", "tap"], "repeats": 2}],
        [{"k": "patternmaker", "pattern": "ABC", "items": "shapes", "repeats": 3, "blanks": 1}, {"k": "actionpattern", "pattern": "ABC", "actions": ["clap", "stamp", "tap"], "repeats": 2}, {"k": "numbertrack", "from": 1, "to": 10}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "tenframe", "count": 10, "frames": 2}, {"k": "tenframe", "count": 10}),
        ({"k": "numberline", "from": 12, "to": 20, "jumps": [[14, 16, "+2"], [16, 18, "+2"]]}, {"k": "hundred", "shade": [14, 16, 18]}),
        ({"k": "base10", "a": 26, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 2, "ones": 6}),
        ({"k": "base10", "a": 32, "b": 40, "op": "+", "cols": ["T", "O"], "answer": 72}, {"k": "hundred", "shade": [32, 42, 52, 62, 72]}),
    ],
    "prereq": [
        ({"k": "shapes3d", "shapes": ["square pyramid"]}, {"k": "shapes2d", "shapes": ["triangle"]}),
        ({"k": "shapes3d", "shapes": ["cylinder", "cone", "square pyramid"]}, {"k": "shapehunt", "mode": "3d", "shapes": ["cylinder", "cone", "square pyramid"], "objects": ["box", "party hat", "tin"]}),
        ({"k": "patternmaker", "pattern": "AB", "items": "colors"}, {"k": "actionpattern", "pattern": "AB", "actions": ["clap", "stamp"], "repeats": 2}),
    ],
    "ido": [
        ({"k": "patternmaker", "pattern": "AB", "items": "shapes"}, {"k": "actionpattern", "pattern": "AB", "actions": ["clap", "stamp"], "repeats": 2}),
        ({"k": "shapes3d", "shapes": ["cone", "cuboid", "square pyramid"]}, {"k": "patternmaker", "pattern": "ABC", "items": "shapes"}),
    ],
    "wedo": [
        ({"k": "shapes3d", "shapes": ["cube", "sphere", "cylinder"]}, {"k": "numbertrack", "from": 1, "to": 6}),
        ({"k": "shapes2d", "shapes": ["rectangle", "square", "triangle"]}, {"k": "geoboard", "size": 5, "shapes": [[[0, 0], [4, 0], [4, 2], [0, 2]], [[0, 0], [3, 0], [3, 3], [0, 3]], [[0, 4], [4, 4], [2, 0]]], "show": ["sides"]}),
        ({"k": "shapes3d", "shapes": ["cube", "cone", "sphere", "square pyramid"]}, {"k": "patternmaker", "pattern": "ABC", "items": "shapes", "mistake": 5}),
        ({"k": "patternmaker", "pattern": "ABB", "items": "shape"}, {"k": "actionpattern", "pattern": "ABB", "actions": ["clap", "stamp"], "repeats": 2}),
    ],
    "youdo": [
        ({"k": "patternmaker", "pattern": "AB", "items": "shapes"}, {"k": "actionpattern", "pattern": "AB", "actions": ["clap", "stamp"], "repeats": 2}),
        ({"k": "shapes3d", "shapes": ["cube", "sphere"]}, {"k": "patternmaker", "pattern": "AB", "items": "shapes"}),
        ({"k": "patternmaker", "pattern": "AAB", "items": "shapes"}, {"k": "actionpattern", "pattern": "AAB", "actions": ["clap", "stamp"], "repeats": 2}),
        ({"k": "shapes3d", "shapes": ["cylinder", "sphere", "cone"]}, {"k": "patternmaker", "pattern": "ABC", "items": "shapes"}),
        ({"k": "patternmaker", "pattern": "AB", "items": "shape"}, {"k": "shapes2d", "shapes": ["triangle", {"name": "triangle", "rotate": 180}]}),
        ({"k": "patternmaker", "pattern": "ABC", "items": "colors"}, {"k": "actionpattern", "pattern": "ABC", "actions": ["clap", "stamp", "tap"], "repeats": 2}),
        ({"k": "patternmaker", "pattern": "AB", "items": "shapes", "repeats": 5, "blanks": 0}, {"k": "numbertrack", "from": 1, "to": 10}),
        ({"k": "shapes3d", "shapes": ["cylinder", "square pyramid"]}, {"k": "patternmaker", "pattern": "ABB", "items": "shapes"}),
    ],
    "exit": [
        ({"k": "patternmaker", "pattern": "ABC", "items": "shapes"}, {"k": "actionpattern", "pattern": "ABC", "actions": ["clap", "stamp", "tap"], "repeats": 2}),
        ({"k": "patternmaker", "pattern": "ABC", "items": "shapes", "repeats": 3, "blanks": 1}, {"k": "numbertrack", "from": 1, "to": 10}),
    ],
})

# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 10 − 4 on your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'tenframe', 'count': 10, 'frames': 2}),
        dict(mode='hold_up', card='number', prompt='Show the next number with your number cards.', choices=[16, 18, 20], answer=18, correct_when='Shows 18 (the number cards): 18', tool={'k': 'numberline', 'from': 12, 'to': 20, 'jumps': [[14, 16, '+2'], [16, 18, '+2']]}),
        dict(mode='hold_up', card='number', prompt='Show how many with your number cards.', choices=[25, 26, 27], answer=26, correct_when='Shows 26 (the number cards): 26', tool={'k': 'bundles', 'tens': 2, 'ones': 6}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 32 + 40 with your number cards.', choices=[71, 72, 73], answer=72, correct_when='Shows 72 (the number cards): 72', tool={'k': 'bundles', 'tens': 3, 'ones': 2}),
    ],
    "prereq": [
        dict(mode='point', prompt='Point to the 2D shape.', at=1, correct_when='Points to A', tool={'k': 'shapes2d', 'shapes': ['triangle']}),
        dict(mode='point', prompt='Point to the cone.', at=2, correct_when='Points to B', tool={'k': 'shapes3d', 'shapes': ['cylinder', 'cone', 'square pyramid']}),
        dict(mode='hold_up', card='word', prompt='Show the right word card.', choices=['up', 'down'], answer='up', correct_when='Shows up: up', tool={'k': 'patternmaker', 'pattern': 'AB', 'items': 'colors'}),
    ],
    "ido": [
        dict(mode='build', prompt='Use shape blocks to show the next shape.', correct_when='Builds it: repeating part: square, circle · next: circle', tool={'k': 'patternmaker', 'pattern': 'AB', 'items': 'shapes'}),
        dict(mode='tap', card='word', prompt='Point to the right one.', choices=['cone', 'rectangular prism', 'pyramid'], answer='rectangular prism', correct_when='Points to or taps rectangular prism: rectangular prism', tool={'k': 'patternmaker', 'pattern': 'ABC', 'items': 'shapes'}),
    ],
    "wedo": [
        dict(mode='tap', card='word', prompt='Point to the right one.', choices=['cube', 'sphere', 'cylinder'], answer='cube', correct_when='Points to or taps cube: cube', tool={'k': 'patternmaker', 'pattern': 'ABC', 'items': 'shapes'}),
        dict(mode='build', prompt='Use shape blocks to show the next 2 shapes.', correct_when='Builds it: square, triangle', tool={'k': 'patternmaker', 'pattern': 'ABC', 'items': 'shape'}),
        dict(mode='point', prompt='Point to the mistake.', at=5, correct_when='Points to E: a pyramid, not a cone.', tool={'k': 'patternmaker', 'pattern': 'ABC', 'items': 'shapes', 'mistake': 5}),
        dict(mode='tap', card='word', prompt='Point to the right one.', choices=['big circle', 'small circle'], answer='big circle', correct_when='Points to or taps big circle: big circle', tool={'k': 'patternmaker', 'pattern': 'ABB', 'items': 'shape'}),
    ],
    "youdo": [
        dict(mode='build', prompt='Use shape blocks to show the next shape.', correct_when='Builds it: rectangle', tool={'k': 'patternmaker', 'pattern': 'AB', 'items': 'shapes'}),
        dict(mode='tap', card='word', prompt='Point to the right one.', choices=['cube', 'sphere'], answer='cube', correct_when='Points to or taps cube: cube', tool={'k': 'patternmaker', 'pattern': 'AB', 'items': 'shapes'}),
        dict(mode='point', prompt='Point to the repeating part.', correct_when='Points to triangle, triangle, square', tool={'k': 'patternmaker', 'pattern': 'AAB', 'items': 'shapes'}),
        dict(mode='tap', card='word', prompt='Point to the right one.', choices=['cylinder', 'sphere', 'cone'], answer='sphere', correct_when='Points to or taps sphere: sphere', tool={'k': 'patternmaker', 'pattern': 'ABC', 'items': 'shapes'}),
        dict(mode='build', prompt='Use shape blocks to show the next shape.', correct_when='Builds it: a triangle pointing down', tool={'k': 'patternmaker', 'pattern': 'AB', 'items': 'shape'}),
        dict(mode='tap', card='word', prompt='Point to the right one.', choices=['red', 'blue', 'yellow'], answer='blue', correct_when='Points to or taps blue: blue', tool={'k': 'patternmaker', 'pattern': 'ABC', 'items': 'colors'}),
        dict(mode='tap', card='word', prompt='Point to the right one.', choices=['hexagon', 'circle'], answer='circle', correct_when='Points to or taps circle: circle (hexagons are 1st, 3rd, 5th...; circles are 2nd, 4th, 6th, 8th, 10th)', tool={'k': 'patternmaker', 'pattern': 'AB', 'items': 'shapes', 'repeats': 5, 'blanks': 0}),
        dict(mode='point', prompt='Point to the pattern that goes cylinder, pyramid, pyramid.', at=2, correct_when='Points to B', tool={'k': 'patternmaker', 'pattern': 'ABB', 'items': 'shapes'}),
    ],
    "exit": [
        dict(mode='build', prompt='Use shape blocks to show the next shape.', correct_when='Builds it: circle', tool={'k': 'patternmaker', 'pattern': 'ABC', 'items': 'shapes'}),
        dict(mode='tap', card='word', prompt='Point to the right one.', choices=['cone', 'rectangular prism', 'pyramid'], answer='cone', correct_when='Points to or taps cone: cone (positions 1, 4, 7, 10 are cones)', tool={'k': 'patternmaker', 'pattern': 'ABC', 'items': 'shapes', 'repeats': 3, 'blanks': 1}),
    ],
})
