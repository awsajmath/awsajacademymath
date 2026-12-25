"""Kindergarten · Patterns with 2D and 3D shapes.
Sources: WRM Y1 Autumn Block 3 (Shape) Step 5 teaching slides, worksheet, answers, true or false, TA pre-teach and TA
worksheet, and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn: rows of plain 2D shapes (circle,
square, triangle, rectangle) and clean 3D shapes (cube, rectangular prism, pyramid, sphere, cylinder, cone) with dashed empty
boxes where students draw the next shape, and lettered options (A, B, C) to choose from. Big and uncluttered for
SPED / ELL Kindergarten students. Year build yb31 (24 Nov): new design from the start."""
from lessons import yes_no
from defs._yb31 import (gd, N, attach, finish_warm, guide, vis, big, fr, pick, choices, wq, Wm, nc, W, done,
                        prow, shape, lens)
from defs._yb18 import labeled

_prow = prow


def prow(items, blanks=0, s=70, gap=14):
    """picture fixes (4 Dec): the empty boxes to draw in have well rounded corners and a soft fill, so a blank does not
    look like a square in the pattern (the next shape is not given away)."""
    return _prow(items, blanks=blanks, s=s, gap=gap).replace('rx="6" fill="white"', f'rx="{round(s * 0.28)}" fill="#f4f6f8"')
from defs._yb14_b import hstack
from defs._yb01 import group

PM = lambda pat, items="shapes", blanks=2: {"k": "patternmaker", "pattern": pat, "items": items, "blanks": blanks}
S2 = lambda *n: {"k": "shapes2d", "shapes": list(n)}
S3 = lambda *n: {"k": "shapes3d", "shapes": list(n)}


def opts(*pairs, s=58):
    """lettered options A, B, C: each a little row of shapes."""
    return nc(labeled([nc(hstack(*[shape(k, c, s) for k, c in p], gap=10, write=False)) for p in pairs], gap=46, fs=30))


SQ, TR, CI, RE = ("square", "blue"), ("tri", "yellow"), ("circle", "green"), ("rect", "orange")
CU, PY, SP, CY, CO = ("cube", "yellow"), ("pyramid", "purple"), ("sphere", "red"), ("cylinder", "blue"), ("cone", "orange")

WARM4 = [
    Wm(wq("Count the balls.", group("ball", 7, s=44), "{B}"), "7", "Count the balls.", "Counting", "fluency"),
    Wm(wq("Circle the <b>longer</b> pencil.", lens([("A", 240), ("B", 150)], kind="pencil", fs=34, h=40)), "A", "Which pencil is longer: A or B?", "Length", "last week"),
    Wm(big("7 + 2 = {B}"), "9", "Count on from 7. 7 + 2 = ___", "Count on", "last month"),   # qw7: within 10 (was 9 + 2 = 11)
    Wm(wq("Circle the <b>sphere</b>.", nc(hstack(shape(*CU, s=60), shape(*SP, s=60), shape(*CO, s=60), gap=22, write=False))),
       "the sphere (in the middle)", "Circle the sphere.", "3D shapes", "last term"),
]


def _room(s, more=8):
    """room under the letters A, B, C: the slide draws a choice box around each one."""
    import re
    w, h = re.search(r'viewBox="0 0 ([0-9.]+) ([0-9.]+)"', s).groups()
    n = round(float(h) + more, 1)
    return s.replace(f'viewBox="0 0 {w} {h}"', f'viewBox="0 0 {w} {n}"', 1).replace(f'height="{h}"', f'height="{n}"', 1)


L = dict(
    id="K_Patterns_with_2D_and_3D_shapes", warm_h=30, check_h=46,
    tools=["patternmaker", "shapes2d", "shapes3d", "cube"],
    grade="Kindergarten",
    title="Patterns with 2D and 3D shapes",
    ican="I can find the part of a pattern that repeats and say what comes next.",
    ccss="K.G.A.2",
    wrm="WRM Year 1 · Autumn Block 3 · Step 5",
    prereq=[
        dict(q=wq("Circle the <b>3D</b> shape.", nc(labeled([shape("tri", "purple", 70), shape("pyramid", "purple", 70)], gap=50, fs=30)))
             + choices(["A", "B"]), a="B (the pyramid)", slide="Which is a 3D shape: A or B?"),
        dict(q=wq("What shape is this?", shape(*CU, s=80)) + choices(["cube", "sphere", "cone"]), a="cube", slide="What shape is this: cube, sphere or cone?"),
        dict(q=f'What word comes next?<p class="frame">up, down, up, down, ___</p>{choices(["up", "down"])}', a="up",
             slide="up, down, up, down, ___. What word comes next?"),
    ],
    intro=dict(
        vocab=[("pattern", "shapes in an order"), ("repeat", "do it again"), ("next", "comes after")],
        svg=prow([SQ, TR] * 3, blanks=1, s=64),
        rule="Find the part that repeats. Say it. Then say what comes next.",
        stem="The repeating pattern is ___, ___. The next shape is a ___.",
    ),
    ido=[
        dict(prompt="Say the pattern. Circle the next shape.", svg=prow([SQ, TR] * 3, s=60), work=choices(["square", "triangle"]),
             a="square (square, triangle repeats)",
             notes="Point and say: “square, triangle, square, triangle.” “The repeating pattern is square, triangle. After a triangle comes a square.”"),
        dict(prompt="Draw the next 2 shapes.", svg=prow([CI, ("square", "green")] * 2 + [CI], blanks=2, s=54),
             a="square, circle",
             notes="Say it: “circle, square, circle, square, circle ...” “The next shape is a square. Then a circle.” Draw them in the boxes."),
        dict(prompt="Which 2 shapes come next? Circle A, B or C.",
             svg=nc(__import__("svg").stack(prow([CU, PY, SP, CU], blanks=2, s=56), opts([PY, SP], [CU, PY], [SP, CU], s=44), gap=34)), work=choices(["A", "B", "C"]),
             a="A (pyramid, sphere)",
             notes="Say the 3D pattern: “cube, pyramid, sphere.” It repeats. “After the cube comes a pyramid, then a sphere.” A fits."),
    ],
    wedo=[
        dict(prompt="Circle the next shape.", svg=prow([CY, CO, CY, CO, CY], s=56), work=choices(["cylinder", "cone"]), a="cone",
             notes="Partners say it: “cylinder, cone, cylinder, cone, cylinder ...” The next shape is a cone."),
        dict(prompt="Draw the next shape.", svg=prow([("circle", "red"), ("circle", "red"), ("square", "blue"), ("circle", "red")], blanks=1, s=56),
             a="circle (circle, circle, square repeats)",
             notes="ASK: “What repeats?” circle, circle, square. Ring each unit. After one circle comes another circle."),
        dict(prompt="Fatima says: “This is a repeating pattern.” Is Fatima correct?",
             svg=prow([CU, PY, SP, SP, PY, CU], s=56), work=yes_no(), a="No. cube, pyramid, sphere does not repeat in the same order.",
             notes="Say it: cube, pyramid, sphere ... then sphere, pyramid, cube. “The order changed. It does not repeat. Fatima is not correct.”"),
        dict(prompt="Draw a pattern: rectangle, square, triangle. Then it repeats.", svg=prow([], blanks=6, s=52, gap=10),
             a="rectangle, square, triangle, rectangle, square, triangle",
             notes="Partner A draws the first 3 shapes. Partner B draws the next 3: the same shapes in the same order."),
    ],
    youdo=[
        dict(stars=1, prompt="Draw the next 2 shapes.", svg=prow([("circle", "blue"), ("circle", "yellow")] * 2, blanks=2, s=54),
             a="blue circle, yellow circle"),
        dict(stars=1, prompt="Draw the next shape.", svg=prow([RE, ("square", "green"), RE], blanks=1, s=56), a="square"),
        dict(stars=1, prompt="Circle the next shape.", svg=nc(__import__("svg").stack(prow([("tri", "red"), ("square", "blue")] * 2 + [("tri", "red")], s=56),
                                                  _room(opts([("tri", "red")], [("square", "blue")], [("circle", "green")], s=60)), gap=34)), work=choices(["A", "B", "C"]), a="B (square)"),
        dict(stars=2, prompt="Which 2 shapes fit the gap? Circle A, B or C.",
             svg=nc(__import__("svg").stack(prow([TR, CI, TR, CI], blanks=2, s=54), _room(opts([TR, CI], [CI, TR], [TR, TR], s=50)), gap=34)),
             work=choices(["A", "B", "C"]), a="A (triangle, circle)"),
        dict(stars=2, prompt="Circle the next shape.", svg=prow([CU, CY, CU, CY, CU], s=56), work=choices(["cube", "cylinder"]), a="cylinder"),
        dict(stars=2, prompt="Joud's pattern is circle, circle, square. Then it repeats. Draw the first 6 shapes.",
             svg=prow([], blanks=6, s=52, gap=10), a="circle, circle, square, circle, circle, square"),
        dict(stars=3, prompt="Is this a repeating pattern?", svg=prow([TR, SQ, TR, SQ, SQ, TR], s=56), work=yes_no(),
             a="No. triangle, square repeats, then square, square breaks it."),
        dict(stars=3, prompt="Make your own repeating pattern with 2 shapes.", svg=prow([], blanks=6, s=52, gap=10),
             a="Any 2 shapes in a unit that repeats, for example circle, square, circle, square, circle, square."),
    ],
    exit=[
        dict(wide=True, prompt="Draw the next 2 shapes.", svg=prow([("circle", "red"), ("circle", "red"), ("square", "blue")] * 2, blanks=2, s=54),
             a="circle, circle"),
        dict(wide=True, prompt="The repeating pattern is ___, ___. Circle.", svg=prow([SQ, TR] * 2, s=54),
             work=choices(["square, triangle", "square, square"]), a="square, triangle"),
    ],
)
L["student_intro"] = "In this lesson we will find patterns with shapes. We say the part that repeats and what comes next."
finish_warm(L, WARM4, "Touch each ball as you count; line up 2 real pencils; count on with fingers from 7; hold a real ball (sphere).")

# ---------- Guide D (Y1 Aut B3 Step 5), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y1 · Autumn · Block 3 · Step 5 · Patterns with 2-D and 3-D shapes"
L["guide_url"] = "https://drive.google.com/file/d/1zhkjdS9vEg8grhR8E4qUk73K-5jPEzKT/view"
L["guide"] = guide(
    one="A repeating pattern is a group of shapes that repeats in the same order: “The repeating pattern is ___, ___. The next shape is a ___.”",
    dnm="find the unit that repeats and say it aloud before drawing. The same shapes in a different order is not the same pattern.",
    model="A row of real shapes or pictures; ring each repeating unit; dashed boxes for what comes next.",
    avoid="Calling any row a pattern. Changing two things at once (shape and color) at first.",
    strands=["counting (fluency)", "length (last week)", "count on (last month)", "3D shapes (last term)"],
    checks=["Pick the 3D shape (pyramid, not triangle).", "Name a cube.", "up, down, up, down: next is up."],
    gate="if a child cannot name circle, square, triangle, cube and sphere, stop. instructional assistant pre-teach: hold up real shapes and name each; build a red, yellow, red, yellow counter row.",
    vocab=[("pattern", "shapes in an order"), ("repeat", "do it again"), ("next", "comes after")],
    words=["“Say the shapes with me.”", "“Which shapes repeat?”", "“Ring the part that repeats.”", "“What comes next? How do you know?”"],
    routine="Say it → ring the repeating part → say what comes next → draw or circle it.",
    route=["square, triangle: say it, ring it, the next is a square.", "circle, square: draw the next 2.",
           "3D: cube, pyramid, sphere: choose the 2 shapes that come next.", "Then ABB patterns and spotting a row that is not a pattern."],
    ido_watch=["<b>Copies the last shape:</b> “Say the whole pattern. What comes after a triangle?”",
               "<b>Names 3D shapes as 2D (cube as square):</b> “Is it flat or solid? A solid square shape is a cube.”"],
    talk="Partner A says the pattern aloud and rings the unit. Partner B draws or circles what comes next. Swap.",
    wedo_watch=["<b>ABB read as AB:</b> “Ring circle, circle, square. Is it the same every time?”", "<b>Thinks any 3 shapes repeat (Fatima):</b> “Is the order the same?”"],
    stuck="Build the pattern with real shapes or cubes. Say it aloud and clap on each shape.",
    indep="Check every child's first ★ problem within 2 minutes. Real 2D and 3D shapes on the tables. Read each problem aloud.",
    skip="Protect: say the pattern, find the repeating part, the next shape. Leave the ★★★ problems (not a pattern, make your own) for later.",
    exits=["circle, circle, square: draws circle, circle: finds the unit and continues it.", "square, triangle: names the repeating part."],
    show="Show Fatima's row: cube, pyramid, sphere, sphere, pyramid, cube. “Is this a repeating pattern? How do you know?” (No: the order is not the same.)",
    stems="“The repeating pattern is ___, ___.” “The next shape is a ___.” “It is not a pattern because ___.”",
    support="Real 2D shapes and 3D shapes, colored cubes, a pattern strip with dashed boxes.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: pattern, repeat, next.",
                      point="A pattern has a part that repeats in the same order, so we can always say what comes next.",
                      ell="Pre-teach 3 words: pattern (point along the row), repeat (clap twice: do it again), next (point to the box).",
                      student="“The repeating pattern is square, triangle. The next shape is a square.” Choral, partner, alone.",
                      tier2="Build each pattern with real shapes first. Ring the repeating part with a finger.")

attach(L, {
    "prereq": [
        N("In this problem we find the 3D shape.", "A 3D shape is solid. We can hold it. A 2D shape is flat.",
          ["A is flat: a triangle.", "B is solid: a pyramid.", "Circle B."], "Gesture: flat hand for 2D, cupped hands for 3D.", "Real triangle and pyramid to hold.",
          "Circling A. Response: “Can you hold it like a ball? Which one is solid?”", tools=[S3("square pyramid")],
          stuck="Gate: if shape names are not secure, run the instructional assistant pre-teach first."),
        N("In this problem we name a 3D shape.", "A cube has 6 square faces.", ["Look at the faces: squares.", "It is a cube.", "Circle cube."],
          "Read the 3 names aloud with the teacher.", "Hold a real cube.", "Circling sphere. Response: “Can it roll? A sphere rolls.”", tools=[S3("cube")]),
        N("In this problem we say what comes next.", "up, down repeats, so after down comes up.",
          ["Say: up, down, up, down.", "up, down repeats.", "Next is up."], "Act it: hand up, hand down.", "Do the actions with the class.",
          "Circling down. Response: “What comes after down?”", tools=[PM("AB")]),
    ],
    "ido": [
        N("In this problem square and triangle repeat.", "square, triangle is the part that repeats, so after a triangle comes a square.",
          ["Say it: square, triangle, square, triangle.", "Ring the part that repeats.", "After triangle: square.", "Circle square."],
          "Frame: “The repeating pattern is square, triangle.”", "Real shapes in a row.",
          "Circling triangle (copies the last shape). Response: “What comes after a triangle?”", say="“The next shape is a square.”",
          student="“The repeating pattern is square, triangle.”", tools=[PM("AB"), S2("square", "triangle")]),
        N("In this problem we draw the next 2 shapes.", "circle, square repeats: after a circle comes a square, then a circle.",
          ["Say it: circle, square, circle, square, circle.", "Next: square.", "Then: circle.", "Draw them."],
          "Frame: “The next shape is a ___.”", "Clap on each shape.",
          "Drawing two circles. Response: “Say the pattern. What comes after circle?”", tools=[PM("AB")]),
        N("In this problem 3D shapes make a pattern.", "cube, pyramid, sphere repeats, so after the cube comes a pyramid, then a sphere.",
          ["Say: cube, pyramid, sphere, cube.", "It repeats.", "Next: pyramid, sphere.", "A fits."],
          "Name each 3D shape with the class.", "Real cube, pyramid and sphere in a row.",
          "Choosing B (cube, pyramid). Response: “What comes right after the cube?”", tools=[PM("ABC"), S3("cube", "square pyramid", "sphere")]),
    ],
    "wedo": [
        N("In this problem cylinder and cone repeat.", "cylinder, cone repeats: after a cylinder comes a cone.",
          ["Say: cylinder, cone, cylinder, cone, cylinder.", "Next: cone.", "Circle cone."], "Partners say it together.", "Real cylinder and cone.",
          "Circling cylinder. Response: “What comes after cylinder?”", tools=[PM("AB"), S3("cylinder", "cone")]),
        N("In this problem 2 circles and a square repeat.", "The unit is circle, circle, square, so after one circle comes another circle.",
          ["Ring circle, circle, square.", "Ring it again.", "Next: circle.", "Draw a circle."], "Clap twice for circle, circle; stamp for square.",
          "Real shapes; ring each unit with string.", "Drawing a square. Response: “How many circles before each square?”", tools=[PM("AAB")]),
        N("In this problem we check Fatima's pattern.", "The order changed, so it does not repeat: it is not a pattern.",
          ["Say: cube, pyramid, sphere.", "Then: sphere, pyramid, cube.", "The order changed.", "Fatima is not correct."],
          "Frame: “It is not a pattern because ___.”", "Real shapes; compare the two halves.",
          "Agreeing with Fatima. Response: “Is the order the same both times?”", tools=[S3("cube", "square pyramid", "sphere")]),
        N("In this problem we draw a pattern.", "rectangle, square, triangle is the unit; we draw it 2 times.",
          ["Draw rectangle, square, triangle.", "Draw them again in the same order."], "Partners say each shape as they draw.", "Shape cards to copy.",
          "Changing the order. Response: “Say the pattern. What comes first?”", tools=[PM("ABC"), S2("rectangle", "square", "triangle")]),
    ],
    "youdo": [
        N("In this problem blue and yellow circles repeat.", "★ blue, yellow repeats: next is blue, then yellow.",
          "1. Say the colors. 2. Next: blue. 3. Then: yellow. 4. Draw and color them.", "Frame: “The next one is ___.”", "Colored counters.",
          "Drawing two blue. Response: “What comes after blue?”", tell="“Say it before you draw.”", tools=[PM("AB", "colors")]),
        N("In this problem rectangle and square repeat.", "★ rectangle, square repeats: after a rectangle comes a square.",
          "1. Say: rectangle, square, rectangle. 2. Next: square. 3. Draw it.", "Name the 2 shapes first.", "Shape cards.",
          "Drawing a rectangle. Response: “What comes after a rectangle?”", tell="“Look at the last shape.”", tools=[PM("AB")]),
        N("In this problem we circle the next shape.", "★ triangle, square repeats: next is a square (B).",
          "1. Say: triangle, square, triangle, square, triangle. 2. Next: square. 3. Circle B.", "Read A, B, C aloud.", "Point to each option.",
          "Circling C. Response: “Is a circle in this pattern?”", tell="“Say the pattern first.”", tools=[PM("AB")]),
        N("In this problem 2 shapes are missing.", "★★ triangle, circle repeats: the gap is triangle, circle (A).",
          "1. Say: triangle, circle, triangle, circle. 2. Next: triangle, circle. 3. Circle A.", "Frame: “The next shapes are ___.”", "Real shapes.",
          "Circling B. Response: “What comes right after the circle?”", tell="“Say what comes next, then the one after.”", tools=[PM("AB")]),
        N("In this problem cube and cylinder repeat.", "★★ cube, cylinder repeats: next is a cylinder.",
          "1. Say: cube, cylinder, cube, cylinder, cube. 2. Next: cylinder. 3. Circle it.", "Name each 3D shape.", "Real cube and cylinder.",
          "Circling cube. Response: “What comes after a cube?”", tell="“Name each shape.”", tools=[PM("AB"), S3("cube", "cylinder")]),
        N("In this problem we draw Joud's pattern.", "★★ The unit is circle, circle, square; 6 shapes is the unit 2 times.",
          "1. Draw circle, circle, square. 2. Draw them again. 3. Check: 6 shapes.", "Frame: “circle, circle, square.”", "Shape cards to copy.",
          "Drawing circle, square, circle, square. Response: “How many circles before the square?”", tell="“Say the unit each time.”", tools=[PM("AAB")]),
        N("In this problem we check a row of shapes.", "★★★ triangle, square repeats, then square, square: it breaks the pattern.",
          "1. Say each shape. 2. triangle, square, triangle, square, square. 3. It breaks. 4. Circle No.", "Frame: “It is not a pattern because ___.”", "Real shapes.",
          "Circling Yes. Response: “Look at the end. Is the order the same?”", tell="“Check every shape.”",
          tools=[PM("AB")], reveals="Knows a pattern repeats in the same order. Skip if overloaded."),
        N("In this problem we make our own pattern.", "★★★ Choose 2 shapes, put them in an order, repeat it.",
          "1. Choose 2 shapes. 2. Draw them. 3. Draw them again. 4. And again.", "Frame: “My pattern is ___, ___.”", "Real shapes to build it first.",
          "Drawing shapes with no order. Response: “What is your repeating part?”", tell="“Say your pattern out loud.”",
          tools=[{"k": "patternmaker"}], reveals="Creates a pattern. Skip if overloaded."),
    ],
    "exit": [
        N("In this problem 2 circles and a square repeat.", "circle, circle, square repeats: next are circle, circle.",
          ["Ring circle, circle, square.", "Next: circle, circle.", "Draw them."], "Read it aloud once.", "No prompting.",
          "Drawing a square. Note it for tomorrow's warm-up.", reveals="Finds the unit and continues it.", tools=[PM("AAB"), S2("circle", "square")]),
        N("In this problem we name the repeating part.", "square, triangle is the part that repeats.",
          ["Say the shapes.", "square, triangle repeats.", "Circle square, triangle."], "Read both choices aloud once.", "No prompting.",
          "Circling square, square. Note who does not see the unit.", reveals="Names the repeating part.", tools=[PM("AB", blanks=0), S2("square", "triangle")]),
    ],
})
# K page cap 4 (Tim, Q5): 2 I Do problems share one row; "draw the next 2" is practised in You Do 1 and the exit.
L["ido"].pop(1)
done(L)

# R7 (page cap: the last I Do is taught on the slides only)
L["ido"][-1]["sheet"] = False


# ---- 26 Nov (qw7): Visual / concrete support card on every problem, warm-up teacher wording and tools
from lessons import _gd


def S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def add_support(L, cards):
    for sec, lst in cards.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            p["guide"] = str(p["guide"]) + _gd(support=s)


def NEXT(row, unit, nxt, pat, tools):
    """copy the row with real shapes, ring the unit, say what comes next."""
    return S([f"Lay real shapes in a row: {row}.", f"Put a hoop or string around each {unit}.", f"Say it again. The next one is {nxt}."],
             ["Draw the row as small shapes.", f"Ring each {unit}.", f"Draw {nxt} at the end."],
             f"“{unit[0].upper() + unit[1:]} repeats, so we can say what comes next: {nxt}.”", tools)


add_support(L, {
    "prereq": [
        S(["Hold a flat paper triangle and a solid pyramid.", "Lay them on the table. Only the pyramid stands up.", "The solid one is 3D: B."], ["Draw the triangle flat.", "Draw the pyramid with its back edges dashed."],
          "“A 3D shape is solid. We can hold it all around.”", [S3("square pyramid"), S2("triangle")]),
        S(["Hold a real cube.", "Touch its faces: all squares.", "Try to roll it: it does not roll."], ["Draw a square face.", "Count the faces on the tool: 6."],
          "“6 square faces: a cube.”", [{"k": "shapes3d", "shape": "cube", "show": ["faces"]}]),
        S(["Do the actions: hand up, hand down, up, down.", "Stop. What comes next? Hand up."], ["Draw arrows ↑ ↓ ↑ ↓.", "Draw the next arrow: ↑."],
          "“up, down repeats. After down comes up.”", [PM("AB", blanks=1)]),
    ],
    "ido": [
        NEXT("square, triangle, square, triangle, square, triangle", "square, triangle", "a square", "AB", [PM("AB"), S2("square", "triangle")]),
        NEXT("cube, pyramid, sphere, cube", "cube, pyramid, sphere", "a pyramid, then a sphere", "ABC", [PM("ABC"), S3("cube", "square pyramid", "sphere")]),
    ],
    "wedo": [
        NEXT("cylinder, cone, cylinder, cone, cylinder", "cylinder, cone", "a cone", "AB", [PM("AB", blanks=1), S3("cylinder", "cone")]),
        NEXT("circle, circle, square, circle", "circle, circle, square", "a circle", "AAB", [PM("AAB", blanks=1), S2("circle", "square")]),
        S(["Lay real shapes: cube, pyramid, sphere, sphere, pyramid, cube.", "Put the first 3 in a hoop.", "Put the last 3 under them. The order is not the same."],
          ["Draw the 2 groups of 3, one under the other.", "Draw lines to match. They do not match in order."], "“The order changed, so it does not repeat. Fatima is not correct.”",
          [S3("cube", "square pyramid", "sphere")]),
        S(["Lay a rectangle, a square and a triangle card.", "Lay the same 3 cards again in the same order."], ["Draw the 3 shapes.", "Draw them again in the same order."],
          "“A pattern repeats the same shapes in the same order.”", [PM("ABC", blanks=3), S2("rectangle", "square", "triangle")]),
    ],
    "youdo": [
        NEXT("blue, yellow, blue, yellow counters", "blue, yellow", "blue, then yellow", "AB", [PM("AB", "colors")]),
        NEXT("rectangle, square, rectangle", "rectangle, square", "a square", "AB", [PM("AB", blanks=1), S2("rectangle", "square")]),
        NEXT("triangle, square, triangle, square, triangle", "triangle, square", "a square", "AB", [PM("AB", blanks=1), S2("triangle", "square")]),
        NEXT("triangle, circle, triangle, circle", "triangle, circle", "a triangle, then a circle", "AB", [PM("AB"), S2("triangle", "circle")]),
        NEXT("cube, cylinder, cube, cylinder, cube", "cube, cylinder", "a cylinder", "AB", [PM("AB", blanks=1), S3("cube", "cylinder")]),
        S(["Lay circle, circle, square cards.", "Lay the same 3 cards again.", "Count: 6 cards."], ["Draw circle, circle, square.", "Draw it again. Count: 6."],
          "“The unit is circle, circle, square. We draw it 2 times.”", [PM("AAB", blanks=3), S2("circle", "square")]),
        S(["Lay real shapes: triangle, square, triangle, square, square, triangle.", "Ring each triangle, square.", "The square, square does not fit."], ["Draw the row.", "Ring each triangle, square. Cross the shape that breaks it."],
          "“The order breaks at the end, so it is not a repeating pattern.”", [PM("AB", blanks=0), S2("triangle", "square")]),
        S(["Choose 2 real shapes.", "Lay them in an order.", "Lay the same 2 again and again."], ["Draw your 2 shapes.", "Draw them again 2 more times. Ring each unit."],
          "“Choose a part, then repeat it in the same order.”", [PM("AB", blanks=4), S2("circle", "square", "triangle", "rectangle")]),
    ],
    "exit": [
        NEXT("circle, circle, square, circle, circle, square", "circle, circle, square", "circle, circle", "AAB", [PM("AAB"), S2("circle", "square")]),
        S(["Lay real shapes: square, triangle, square, triangle.", "Put a hoop around the first 2.", "The same 2 come again: square, triangle."], ["Draw the row.", "Ring square, triangle each time."],
          "“The part that repeats is square, triangle.”", [PM("AB", blanks=0), S2("square", "triangle")]),
    ],
})

L["warm4_guides"] = [
    _gd(intro="In this box we count balls.", steps=["Touch each ball once.", "Say one number for each ball.", "Write the last number: 7."],
        point="The last number we say tells how many: 7.", ell="Frame: “There are 7 balls.”", tier2="Put a counter on each ball as you count.",
        watch="Counting a ball twice. Response: “Touch each ball once.”", tools=[{"k": "objects", "kind": "ball", "n": 7}],
        support=S(["Put 7 counters in a line.", "Move each one as you count: 1 to 7."], ["Draw 7 dots.", "Check off each dot as you count."],
                  "“The last number tells how many: 7.”", [{"k": "objects", "kind": "ball", "n": 7}, {"k": "tenframe", "count": 7}])),
    _gd(intro="In this box we find the longer pencil.", steps=["Look at the left ends: they line up.", "Look at the right ends.", "Circle A: it goes further."],
        point="When the ends line up, the longer pencil goes further at the other end.", ell="Frame: “Pencil A is longer.”",
        tier2="Line up 2 real pencils.", watch="Circling B. Response: “Look at the ends.”",
        tools=[{"k": "unitmeasure", "mode": "length", "items": [{"name": "A", "len": 8, "color": "green"}, {"name": "B", "len": 5, "color": "blue"}], "unit": "cubes"}],
        support=S(["Lay 2 real pencils side by side.", "Line up the left ends.", "Touch the end that sticks out: longer."], ["Draw 2 lines from one start line.", "Ring the one that goes further."],
                  "“Line up the ends. The longer one goes further.”", [{"k": "unitmeasure", "mode": "length", "items": [{"name": "A", "len": 8, "color": "green"}, {"name": "B", "len": 5, "color": "blue"}], "unit": "cubes", "units": True}])),
    _gd(intro="In this box we count on from 7.", steps=["Say 7.", "Count on 2: 8, 9.", "Write 9."],
        point="Start at the bigger number and count on: 7, then 8, 9.", ell="Frame: “7 plus 2 is equal to 9.”", tier2="Show 7 fingers. Put up 2 more.",
        watch="Writing 8 (counts 7 again). Response: “Say 7 in your head. Count on: 8, 9.”", tools=[{"k": "numbertrack", "from": 5, "to": 10, "marker": 7}],
        support=S(["Put 7 counters on a ten frame.", "Add 2 more, counting on: 8, 9."], ["Draw a track 5 to 10.", "Ring 7. Draw 2 hops: 9."],
                  "“7 and 2 more is 9.”", [{"k": "tenframe", "count": 9}, {"k": "numbertrack", "from": 5, "to": 10, "marker": 7}])),
    _gd(intro="In this box we find the sphere.", steps=["Look at the 3 shapes.", "Find the round one, like a ball.", "Circle the sphere."],
        point="A sphere is round all over, like a ball. It has no flat faces.", ell="Frame: “This is a sphere. It is like a ball.”",
        tier2="Hold a real ball, a cube and a cone.", watch="Circling the cone. Response: “Is it round all over?”",
        tools=[S3("cube", "sphere", "cone")],
        support=S(["Hold a cube, a ball and a cone.", "Try to roll each one.", "The ball rolls every way: a sphere."], ["Draw a circle.", "Shade it like a ball: a sphere."],
                  "“Round all over, like a ball: a sphere.”", [{"k": "shapes3d", "shapes": ["cube", "sphere", "cone"], "show": ["faces"]}])),
]

# ---------- best tools (27 Nov; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# A repeating pattern has a unit that repeats: the pattern maker (the lesson's model: ring the unit, "?" for what comes
# next, or a mistake to spot) first; the real shapes of the pattern (2D tiles or 3D solids to lay in a row) second; the
# same unit as a colour cube train (patternmaker colours) or the shapes' names third.
from lessons import set_best, set_support_tools  # noqa: E402
PT = lambda p, b=2, **k: dict({"k": "patternmaker", "pattern": p, "items": "shapes", "blanks": b}, **k)
PC = lambda p, b=2: {"k": "patternmaker", "pattern": p, "items": "colors", "blanks": b}
S2 = lambda *s: {"k": "shapes2d", "shapes": list(s)}
S3 = lambda *s: {"k": "shapes3d", "shapes": list(s)}
PB = lambda *s: {"k": "patternblocks", "pieces": list(s)}
set_best(L, {
    "warm": [
        [{"k": "countmat", "n": 7, "kind": "ball", "layout": "line"}, {"k": "objects", "kind": "ball", "n": 7}, {"k": "tenframe", "count": 7}],
        [{"k": "unitmeasure", "mode": "length", "items": [{"name": "A", "len": 8, "color": "green"}, {"name": "B", "len": 5, "color": "blue"}], "unit": "cubes"}, {"k": "matchline", "a": 8, "b": 5, "mode": "lengths"}],
        [{"k": "numbertrack", "from": 5, "to": 10, "marker": 7, "hide": [9]}, {"k": "tenframe", "count": 7, "count2": 2}, {"k": "numberline", "from": 0, "to": 10, "jumps": [[7, 8, "+1"], [8, 9, "+1"]]}],
        [{"k": "shapes3d", "shapes": ["cube", "sphere", "cone"], "show": ["faces"]}, {"k": "shapes2d", "shape": "circle"}],
    ],
    "prereq": [
        [S3("square pyramid"), S2("triangle"), {"k": "sorter", "items": ["triangle", "pyramid", "square", "cube"], "groups": ["flat (2D)", "solid (3D)"]}],
        [{"k": "shapes3d", "shape": "cube", "show": ["faces", "faces2d"]}, S3("cube", "sphere", "cone")],
        [PT("AB", 1), {"k": "turns", "start": "up", "turn": "half"}, PC("AB", 1)],
    ],
    "ido": [[PT("AB"), PB("square", "triangle"), PC("AB")], [PT("ABC"), S3("cube", "square pyramid", "sphere"), PC("ABC")]],
    "wedo": [
        [PT("AB", 1), S3("cylinder", "cone"), PC("AB", 1)],
        [PT("AAB", 1), PB("square"), PC("AAB", 1)],
        [PT("ABC", 0, mistake=4), S3("cube", "square pyramid", "sphere")],
        [PT("ABC", 3), S2("rectangle", "square", "triangle"), PC("ABC", 3)],
    ],
    "youdo": [
        [PC("AB"), {"k": "counters", "n": 6, "rows": 6}, PT("AB")],
        [PT("AB", 1), S2("rectangle", "square"), PC("AB", 1)],
        [PT("AB", 1), PB("triangle", "square"), PC("AB", 1)],
        [PT("AB", 2), S2("triangle", "circle"), PC("AB", 2)],
        [PT("AB", 1), S3("cube", "cylinder"), PC("AB", 1)],
        [PT("AAB", 3), S2("circle", "square"), PC("AAB", 3)],
        [PT("AB", 0, mistake=5), PB("triangle", "square"), PC("AB", 0)],
        [PT("AB", 4), PB("square", "triangle", "hexagon"), PC("AB", 4)],
    ],
    "exit": [[PT("AAB", 2), S2("circle", "square"), PC("AAB", 2)], [PT("AB", 0), PB("square", "triangle"), PC("AB", 0)]],
})
set_support_tools(L, {
    "warm": [
        ({"k": "counters", "n": 7, "rows": 7}, {"k": "dotcards", "n": 7, "layout": "line"}),
        ({"k": "matchline", "a": 8, "b": 5, "mode": "lengths"}, {"k": "unitmeasure", "mode": "length", "items": [{"name": "A", "len": 8, "color": "green"}, {"name": "B", "len": 5, "color": "blue"}], "unit": "cubes", "units": True}),
        ({"k": "tenframe", "count": 7, "count2": 2}, {"k": "numbertrack", "from": 5, "to": 10, "marker": 7}),
        (S3("cube", "sphere", "cone"), {"k": "shapes2d", "shape": "circle"}),
    ],
    "prereq": [(S3("square pyramid"), S2("triangle")), ({"k": "shapes3d", "shape": "cube", "show": ["faces"]}, {"k": "shapes3d", "shape": "cube", "show": ["faces2d"]}),
               ({"k": "turns", "start": "up", "turn": "half"}, PT("AB", 1))],
    "ido": [(PB("square", "triangle"), PT("AB")), (S3("cube", "square pyramid", "sphere"), PT("ABC"))],
    "wedo": [(S3("cylinder", "cone"), PT("AB", 1)), (PB("square"), PT("AAB", 1)), (S3("cube", "square pyramid", "sphere"), PT("ABC", 0, mistake=4)), (S2("rectangle", "square", "triangle"), PT("ABC", 3))],
    "youdo": [({"k": "counters", "n": 6, "rows": 6}, PC("AB")), (S2("rectangle", "square"), PT("AB", 1)), (PB("triangle", "square"), PT("AB", 1)), (S2("triangle", "circle"), PT("AB", 2)),
              (S3("cube", "cylinder"), PT("AB", 1)), (S2("circle", "square"), PT("AAB", 3)), (PB("triangle", "square"), PT("AB", 0, mistake=5)), (PB("square", "triangle", "hexagon"), PT("AB", 4))],
    "exit": [(S2("circle", "square"), PT("AAB", 2)), (PB("square", "triangle"), PT("AB", 0))],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show how many balls with your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): 7', tool={'k': 'countmat', 'n': 7, 'kind': 'ball', 'layout': 'line'}),
        dict(mode='point', prompt='Point to the longer pencil.', at=1, correct_when='Points to A', tool={'k': 'unitmeasure', 'mode': 'length', 'items': [{'name': 'A', 'len': 8, 'color': 'green'}, {'name': 'B', 'len': 5, 'color': 'blue'}], 'unit': 'cubes'}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[8, 9, 10], answer=9, correct_when='Shows 9 (fingers or the 9 card): 9', tool={'k': 'numbertrack', 'from': 5, 'to': 10, 'marker': 7, 'hide': [9]}),
        dict(mode='point', prompt='Point to the sphere.', at='middle', correct_when='Points to the sphere (in the middle)', tool={'k': 'shapes3d', 'shapes': ['cube', 'sphere', 'cone'], 'show': ['faces']}),
    ],
    "prereq": [
        dict(mode='point', prompt='Point to the 3D shape.', at=2, correct_when='Points to B (the pyramid)', tool={'k': 'shapes3d', 'shapes': ['square pyramid']}),
        dict(mode='tap', card='picture', prompt='Point to the answer.', choices=['cube', 'sphere', 'cone'], answer='cube', correct_when='Points to or taps cube: cube', tool={'k': 'shapes3d', 'shape': 'cube', 'show': ['faces', 'faces2d']}),
        dict(mode='say', prompt='Tell me: what word comes next?', frame='up, down, up, down, ___ up down up, down, up, down, ___.', correct_when='Says it (or points while the adult says it): up', tool={'k': 'patternmaker', 'pattern': 'AB', 'items': 'shapes', 'blanks': 1}),
    ],
    "ido": [
        dict(mode='point', prompt='Point to the shape that comes next.', correct_when='Points to or says square (square, triangle repeats)', tool={'k': 'patternmaker', 'pattern': 'AB', 'items': 'shapes', 'blanks': 2}),
        dict(mode='point', prompt='Point to the answer.', at=1, correct_when='Points to A (pyramid, sphere)', tool={'k': 'patternmaker', 'pattern': 'ABC', 'items': 'shapes', 'blanks': 2}),
    ],
    "wedo": [
        dict(mode='point', prompt='Point to the next shape.', correct_when='Points to cone', tool={'k': 'patternmaker', 'pattern': 'AB', 'items': 'shapes', 'blanks': 1}),
        dict(mode='build', prompt='Use shape blocks to show the next shape.', correct_when='Builds it: circle (circle, circle, square repeats)', tool={'k': 'patternmaker', 'pattern': 'AAB', 'items': 'shapes', 'blanks': 1}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Fatima correct?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): No. cube, pyramid, sphere does not repeat in the same order.', tool={'k': 'patternmaker', 'pattern': 'ABC', 'items': 'shapes', 'blanks': 0, 'mistake': 4}),
        dict(mode='build', prompt='Use shape blocks to make the pattern rectangle, square, triangle, then repeat it.', correct_when='Builds it: rectangle, square, triangle, rectangle, square, triangle', tool={'k': 'patternmaker', 'pattern': 'ABC', 'items': 'shapes', 'blanks': 3}),
    ],
    "youdo": [
        dict(mode='build', prompt='Use shape blocks to show the next 2 shapes.', correct_when='Builds it: blue circle, yellow circle', tool={'k': 'patternmaker', 'pattern': 'AB', 'items': 'colors', 'blanks': 2}),
        dict(mode='build', prompt='Use shape blocks to show the next shape.', correct_when='Builds it: square', tool={'k': 'patternmaker', 'pattern': 'AB', 'items': 'shapes', 'blanks': 1}),
        dict(mode='point', prompt='Point to the next shape.', at=2, correct_when='Points to B (square)', tool={'k': 'patternmaker', 'pattern': 'AB', 'items': 'shapes', 'blanks': 1}),
        dict(mode='point', prompt='Point to the answer.', at=1, correct_when='Points to A (triangle, circle)', tool={'k': 'patternmaker', 'pattern': 'AB', 'items': 'shapes', 'blanks': 2}),
        dict(mode='point', prompt='Point to the next shape.', correct_when='Points to cylinder', tool={'k': 'patternmaker', 'pattern': 'AB', 'items': 'shapes', 'blanks': 1}),
        dict(mode='build', prompt='Use shape blocks to show the first 6 shapes.', correct_when='Builds it: circle, circle, square, circle, circle, square', tool={'k': 'patternmaker', 'pattern': 'AAB', 'items': 'shapes', 'blanks': 3}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is this a repeating pattern?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): No. triangle, square repeats, then square, square breaks it.', tool={'k': 'patternmaker', 'pattern': 'AB', 'items': 'shapes', 'blanks': 0, 'mistake': 5}),
        dict(mode='build', prompt='Make your own repeating pattern with 2 shapes.', correct_when='Builds it: Any 2 shapes in a unit that repeats, for example circle, square, circle, square, circle ...', tool={'k': 'patternmaker', 'pattern': 'AB', 'items': 'shapes', 'blanks': 4}),
    ],
    "exit": [
        dict(mode='build', prompt='Use shape blocks to show the next 2 shapes.', correct_when='Builds it: circle, circle', tool={'k': 'patternmaker', 'pattern': 'AAB', 'items': 'shapes', 'blanks': 2}),
        dict(mode='point', prompt='Point to the answer.', correct_when='Points to square, triangle', tool={'k': 'patternmaker', 'pattern': 'AB', 'items': 'shapes', 'blanks': 0}),
    ],
})
