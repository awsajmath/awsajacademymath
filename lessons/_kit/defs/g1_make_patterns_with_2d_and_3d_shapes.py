"""G1 · Make patterns with 2D and 3D shapes (W15).
Sources: WRM Y2 Autumn Block 3 Step 12 teaching slides, worksheet, answers, TA pre-teach and TA worksheet, true or false,
and its Guide D teaching guide (Curriculum Hub). Slides → I Do / We Do (name a shape by its position, what comes next,
draw a pattern and find a later shape, missing shapes, Tiny's wrong shape, repeating or symmetrical, make a pattern),
worksheet → You Do (draw the next 2 shapes, name the 3rd shape, Tiny's pattern, which row shows the pattern, a later
shape, make your own), Guide D exit ticket → Exit (circle, triangle, square: next shape; cone, cuboid, pyramid: 10th).
Pattern rows are drawn by defs/_b011.prow: 2D shapes flat, 3D solids shaded, empty dashed boxes to draw in, position
numbers under each place and a blue box round each repeating part."""
import svg
from lessons import BOX, SBOX, yes_no, choices
from defs._cc_b1 import big, vis
from defs._cc_b5 import guide, P, finish5, warm_note
from defs._wk14g1 import frame, S3, AR, learn5
from defs._b011 import prow, rows, shp

GAP = '<span style="display:inline-block;min-width:34mm;border-bottom:1.5px solid #222"></span>'
NEXT = frame(f'The next shape is a {GAP}')


def PM(pattern, items, show, length=None, **kw):
    """pattern maker tool set up with the problem's own pattern."""
    d = {"k": "patternmaker", "kind": "shapes", "pattern": pattern, "items": items, "show": show}
    if length:
        d["length"] = length
    d.update(kw)
    return d


S2 = lambda *n: {"k": "shapes2d", "shapes": list(n)}

L = dict(
    id="G1_Make_patterns_with_2D_and_3D_shapes", warm_h=30, check_h=46,
    tools=["patternmaker", "shapes2d", "shapes3d", "timer"],
    grade="Grade 1",
    title="Make patterns with 2D and 3D shapes",
    ican="I can find the part that repeats and continue a shape pattern.",
    ccss="K.G.A.2",
    wrm="WRM Year 2 · Autumn Block 3 · Step 12",
    student_intro="In this lesson we will make patterns with 2D and 3D shapes. We find the part that repeats. Then we say what comes next.",
    warm4=[
        dict(q='<p class="big">8 + 5 =</p>', a="13", slide="8 + 5 = ___", strand="Add facts", when="fluency", calc=True),
        dict(q=f'Count the tens and ones. How many?{vis(svg.base10(6, 2))}{big("{B}")}', a="62",
             slide="Count the tens and ones. How many?", strand="Place value", when="last term"),
        dict(q=f'What is 10 less than 57?{big("{B}")}', a="47", slide="What is 10 less than 57?", strand="10 more, 10 less", when="last month"),
        dict(q='<p class="big">58 − 26 =</p>', a="32", slide="58 − 26 = ___", strand="Subtract", when="last month", calc=True),
    ],
    prereq=[
        dict(q=f'Name this 2D shape.{vis(shp("hexagon", "teal", 110))}{choices(["hexagon", "pentagon"])}', a="hexagon",
             slide="Name this 2D shape: hexagon or pentagon?"),
        dict(q=f'Name this 3D shape.{vis(shp("cone", "green", 110))}{choices(["cone", "pyramid"])}', a="cone",
             slide="Name this 3D shape: cone or pyramid?"),
        dict(q=f'Which word comes next?{big("up, down, up, down, ___")}{choices(["up", "down"])}', a="up",
             slide="Which word comes next? up, down, up, down, ___"),
    ],
    intro=dict(
        vocab=[("pattern", "shapes in an order that repeats"), ("repeat", "happen again, in the same order"), ("next", "the one that comes after")],
        svg=prow([("cube", "yellow"), ("sphere", "red"), ("cube", "yellow"), ("sphere", "red"), ("cube", "yellow"), ("sphere", "red")], size=86, unit=2, blanks=1, q=True),
        rule="Find the part that repeats. Say it. Then say what comes next.",
        stem="The next shape is a ___ because the pattern goes ___, ___.",
    ),
    ido=[
        dict(wide=True, prompt="Name the 2nd shape and the 4th shape.",
             svg=prow([("cube", "yellow"), ("sphere", "red"), ("prism", "pink"), ("cube", "yellow"), ("sphere", "red"), ("prism", "pink"), ("cube", "yellow")], size=84, nums=True),
             work=frame(f'2nd: {GAP} &nbsp; 4th: {GAP}'), a="2nd: sphere. 4th: cube."),
        dict(wide=True, prompt="Which shape comes next?",
             svg=prow([("sphere", "blue"), ("cuboid", "orange"), ("pyramid", "green")] * 2 + [("sphere", "blue"), ("cuboid", "orange")], size=78, unit=3, blanks=1, q=True),
             work=choices(["sphere", "cuboid", "pyramid"]), a="pyramid. The pattern goes sphere, cuboid, pyramid."),
        dict(wide=True, prompt="The pattern goes rectangle, square, triangle. Draw shapes 7, 8 and 9.",
             svg=prow([("rectangle", "blue"), ("square", "blue"), ("triangle", "blue")] * 2, size=80, nums=True, blanks=3),
             work=frame(f'The 9th shape is a {GAP}'), a="7 rectangle, 8 square, 9 triangle. The 9th shape is a triangle."),
    ],
    wedo=[
        dict(prompt="Draw the missing shapes.",
             svg=prow([("circle", "red"), ("triangle", "yellow"), ("circle", "red"), None, ("circle", "red"), None], size=80, per=3),
             a="triangle, triangle. The pattern goes circle, triangle."),
        dict(prompt="Tiny's pattern goes cube, cone, sphere, then repeats. Is Tiny right?",
             svg=prow([("cube", "yellow"), ("pyramid", "pink"), ("sphere", "red")] * 2, size=80, per=3),
             work=yes_no(), a="No. Tiny used a pyramid, not a cone."),
        dict(wide=True, prompt="Is this pattern repeating or symmetrical?",
             svg=prow([("cylinder", "blue"), ("cone", "green"), ("cube", "yellow"), ("cube", "yellow"), ("cone", "green"), ("cylinder", "blue")], size=84),
             work=choices(["repeating", "symmetrical"]), a="symmetrical. Both sides are the same: it does not repeat."),
        dict(prompt="Draw a pattern with 3 circles and 3 squares.",
             svg=prow([None] * 6, size=80, per=3),
             a="e.g. circle, square, circle, square, circle, square"),
    ],
    youdo=[
        dict(stars=1, prompt="Draw the next 2 shapes.",
             svg=prow([("circle", "blue"), ("rectangle", "green")] * 2, size=80, blanks=2, per=3), a="circle, rectangle"),
        dict(stars=1, prompt="Which shape comes next?",
             svg=prow([("cube", "purple"), ("pyramid", "red")] * 2 + [("cube", "purple")], size=80, blanks=1, q=True, per=3),
             work=choices(["cube", "pyramid"]), a="pyramid"),
        dict(stars=1, prompt="Name the 3rd shape.",
             svg=prow([("cylinder", "blue"), ("cube", "yellow"), ("cone", "green")] * 2, size=80, nums=True, per=3),
             work=choices(["cylinder", "cube", "cone"]), a="cone"),
        dict(stars=2, wide=True, prompt="Draw the next 2 shapes.",
             svg=prow([("triangle", "orange"), ("triangle", "orange"), ("circle", "green")] * 2, size=76, blanks=2),
             a="triangle, triangle. The pattern goes triangle, triangle, circle."),
        dict(stars=2, wide=True, prompt="The pattern goes cylinder, pyramid, pyramid. Which row shows it?",
             svg=rows(prow([("pyramid", "red"), ("cylinder", "blue"), ("cylinder", "blue")] * 2, size=62, letters="A"),
                      prow([("cylinder", "blue"), ("pyramid", "red"), ("pyramid", "red")] * 2, size=62, letters="B"),
                      prow([("cylinder", "blue"), ("pyramid", "red"), ("cylinder", "blue")] * 2, size=62, letters="C")),
             work=choices(["A", "B", "C"]), a="B"),
        dict(stars=2, prompt="Tiny's pattern goes circle, square, triangle, then repeats. Draw the first 6 shapes.",
             svg=prow([None] * 6, size=80, nums=True, per=3), a="circle, square, triangle, circle, square, triangle"),
        dict(stars=3, wide=True, prompt="The pattern goes circle, triangle, square. What is the 8th shape?",
             svg=prow([("circle", "pink"), ("triangle", "pink"), ("square", "pink")] * 2, size=72, nums=True, blanks=2),
             work=choices(["circle", "triangle", "square"]), a="triangle (7 circle, 8 triangle)"),
        dict(stars=3, prompt="Draw a repeating pattern. Use 4 squares and 4 triangles.",
             svg=prow([None] * 8, size=76, per=4),
             a="e.g. square, triangle, square, triangle, square, triangle, square, triangle (or square, square, triangle, triangle, twice)"),
    ],
    exit=[
        dict(wide=True, prompt="Draw the next shape.",
             svg=prow([("circle", "blue"), ("triangle", "orange"), ("square", "green")] * 2, size=60, blanks=1, write=False), a="circle"),
        dict(wide=True, prompt="The pattern goes cone, cuboid, pyramid, cone, cuboid, pyramid ... What is the 10th shape?",
             work=choices(["cone", "cuboid", "pyramid"]), a="cone (7 cone, 8 cuboid, 9 pyramid, 10 cone)"),
    ],
)

L["guide_src"] = "Guide D · WRM Y2 · Autumn · Block 3 · Step 12 · Make patterns with 2-D and 3-D shapes"
L["guide_url"] = "https://drive.google.com/file/d/1ZhOG4GLdqi7dD2hdmzKA54MtXE7e2BJ4/view"
L["guide"] = guide(
    one="A repeating pattern is a part that repeats in the same order. Find that part, then say what comes next: “The next shape is a ___ because the pattern goes ___, ___.”",
    dnm="find the repeating part first, then continue or find a later shape. Name the shape, not the color.",
    model="Real 2D shape tiles and 3D solids laid in a row. Put a box round the part that repeats.",
    avoid="Jumping to the 10th shape before the repeating part is named. Only ever making 2-shape patterns (circle, square, circle, square).",
    strands=["add facts", "place value", "10 more, 10 less", "subtract"],
    checks=["Name a 2D shape: hexagon.", "Name a 3D shape: cone.", "What comes next: up, down, up, down, up."],
    gate="if students cannot name the shapes, they cannot say the pattern. Secure the names first with real tiles and solids, then run the TA pre-teach (a pattern of only 2D or only 3D shapes: “What shape comes next?”).",
    vocab=[("pattern", "shapes in an order that repeats"), ("repeat", "happen again, in the same order"), ("next", "the one that comes after")],
    words=["“What shapes can you see? Which shapes repeat?”", "“What is the part that repeats? Show me.”",
           "“What is the next shape? And after that?”", "“What is the 10th shape? How do you know?”"],
    routine="See it, touch each shape, say the repeating part, build the next part.",
    route=["Name each shape in the row.", "Ask “What repeats?” Box the repeating part.", "Say the part aloud, then the next shape and why.",
           "Only then find a shape by position (9th, 10th)."],
    ido_watch=["<b>Copies by color, not shape:</b> “Name the shape, not the color. What repeats?”"],
    talk="A points to each shape and names it. B says the repeating part and the next shape. Swap.",
    wedo_watch=["<b>Thinks every pattern has 2 shapes:</b> “Make a pattern of 3 that repeats.”",
                "<b>Calls a symmetrical row repeating:</b> “Both sides are the same. That is symmetrical, not repeating.”"],
    stuck="Lay real tiles under the row. Say the shapes aloud and keep going, one part at a time.",
    indep="Check every student's first ★ problem within 2 minutes. Shape tiles and solids on every table.",
    skip="Protect: name the shapes, find the repeating part, continue the pattern. Leave the 8th shape and the make-your-own pattern until repeating is secure.",
    exits=["circle. Shows: finds the repeating part and continues it.", "cone. Shows: finds a later shape by position."],
    show="Show one repeating row and one symmetrical row. “Which is repeating? Which is symmetrical? How do you know?”",
    stems="“The next shape is a ___ because the pattern goes ___, ___.” “The part that repeats is ___, ___.” “The 10th shape is a ___.”",
    support="2D shape tiles, 3D solids, pattern strips, the pattern maker tool.",
)
L["warm_guide"] = warm_note(["add facts", "place value", "10 more, 10 less", "subtract"],
                            "Read every box aloud. Allow cubes for box 1, base 10 rods for box 2, a 100 square for box 3 and grid paper for box 4.")
L["learn_guide"] = learn5(
    ["pattern", "repeat", "next"], "A pattern has a part that repeats in the same order. Find the part, then say what comes next.",
    say="“Cube, sphere. Cube, sphere. What repeats?”", student="“The next shape is a cube because the pattern goes cube, sphere.”",
    tier2="Lay a real cube and a ball in a row. Students touch each one and say its name.",
    watch="Saying the colors, not the names. Response: “Name the shape. Is it a cube or a sphere?”")

finish5(L, {
    "prereq": [
        P("In this problem we name a 2D shape.", "A hexagon has 6 sides.", ["Count the sides: 6.", "6 sides is a hexagon.", "Circle hexagon."],
          "“Count the sides. What is the name?”", "“It is a hexagon.”", "Say both names. Students repeat. " + AR("hexagon", "pentagon"),
          "Give a hexagon tile. Trace each side with a finger.", "Circling pentagon. Response: “Count the sides again. 5 or 6?”",
          [S2("hexagon", "pentagon")], stuck="Gate: if shape names are shaky, run the TA pre-teach first."),
        P("In this problem we name a 3D shape.", "A cone has a curved surface and a point.", ["Look at the round bottom.", "Look at the point at the top.", "Circle cone."],
          "“Is the bottom round or square?”", "“It is a cone.”", "Gesture: point up for the top. " + AR("cone", "pyramid"),
          "Hold a real cone and a real pyramid.", "Circling pyramid. Response: “A pyramid has flat faces. This is round.”",
          [S3("cone", "square pyramid")]),
        P("In this problem we say which word comes next.", "Up, down repeats.", ["Read: up, down, up, down.", "Say the part that repeats: up, down.", "Circle up."],
          "“Say it with me. What repeats?”", "“Up comes next.”", "Act it: hands up, hands down. " + AR("repeat", "next"),
          "Act it out with the whole body.", "Circling down. Response: “Say it again with actions: up, down, up, down ...”",
          [{"k": "patternmaker", "kind": "pictures", "pattern": "AB", "show": 4}]),
    ],
    "ido": [
        P("In this problem we name shapes by their position.", "Count from the start to find the 2nd and 4th shape.",
          ["Point to shape 1, then shape 2.", "Name shape 2: sphere.", "Count on to shape 4.", "Name shape 4: cube."],
          "“Start at 1. Count to the 2nd shape.”", "“The 2nd shape is a ___.”", "Teach 2nd and 4th with the numbers. " + AR("cube", "sphere"),
          "Put a counter on each shape as you count.", "Counting from the wrong end. Response: “Start at shape 1, on the left.”",
          [S3("cube", "sphere", "triangular prism"), PM("ABC", ["square", "circle", "triangle"], 7)]),
        P("In this problem we find the shape that comes next.", "Box the part that repeats. Then say the next shape.",
          ["Name each shape.", "Find the part that repeats: sphere, cuboid, pyramid.", "Say the part again from the start.", "The next shape is a pyramid."],
          "“What is the part that repeats? Show me.”", "“The next shape is a pyramid because the pattern goes sphere, cuboid, pyramid.”",
          "Chant the part: choral, partner, alone. " + AR("pattern", "pyramid"),
          "Build it with real solids. Push each part together.", "Choosing sphere. Response: “Say the part: sphere, cuboid ... what is next?”",
          [S3("sphere", "cuboid", "square pyramid"), PM("ABC", ["circle", "rectangle", "triangle"], 8, length=9)]),
        P("In this problem we draw a pattern and find the 9th shape.", "Draw the repeating part again to reach a later shape.",
          ["Say the part: rectangle, square, triangle.", "Draw shape 7: rectangle.", "Draw shape 8: square. Draw shape 9: triangle.", "Say: “The 9th shape is a triangle.”"],
          "“Count on. Draw one part at a time.”", "“The 9th shape is a ___.”", "Point to each number as you say it. " + AR("rectangle", "square", "triangle"),
          "Lay out real tiles to 9 and count them.", "Using color: all the shapes are blue. Response: “Look at the shape, not the color.”",
          [PM("ABC", ["rectangle", "square", "triangle"], 6, length=9), S2("rectangle", "square", "triangle")]),
    ],
    "wedo": [
        P("In this problem we draw the missing shapes.", "Say the pattern aloud to find each gap.",
          ["Say: circle, triangle, circle ...", "What fits the first gap? Triangle.", "Keep going: circle, then triangle.", "Draw 2 triangles."],
          "“Say the pattern. What goes in the gap?”", "“The missing shape is a ___.”", "Choral chant, then partners. " + AR("circle", "triangle"),
          "Fill the gaps with real tiles first.", "Drawing a circle in a gap. Response: “What comes after circle?”",
          [PM("AB", ["circle", "triangle"], 6, missing=[4, 6]), S2("circle", "triangle")]),
        P("In this problem we check Tiny's pattern.", "Tiny wants cube, cone, sphere, but drew a pyramid.",
          ["Read Tiny's rule: cube, cone, sphere.", "Name each shape in the row.", "Shape 2 is a pyramid, not a cone.", "Circle No."],
          "“Does the row match Tiny's words?”", "“Tiny is wrong. Tiny used a ___, not a ___.”", "Frame: “Tiny used a pyramid, not a cone.” " + AR("cone", "pyramid"),
          "Hold up a real cone and a real pyramid. Compare.", "Circling Yes. Response: “A cone has a round bottom. Look again.”",
          [S3("cube", "cone", "sphere", "square pyramid")]),
        P("In this problem we decide: repeating or symmetrical.", "Symmetrical means both sides are the same.",
          ["Find the middle: between the 2 cubes.", "Look left and look right.", "Both sides are the same.", "Circle symmetrical."],
          "“Does it repeat, or are both sides the same?”", "“It is symmetrical because both sides are the same.”",
          "Gesture: hands meet in the middle. " + AR("symmetrical", "pattern"),
          "Fold a paper strip of the row in the middle.", "Circling repeating. Response: “Does cylinder, cone, cube come again in the same order?”",
          [S3("cylinder", "cone", "cube")]),
        P("In this problem we make our own pattern.", "Choose a part. Repeat it in the same order.",
          ["Choose a part: circle, square.", "Draw it.", "Draw the part again, and again.", "Check: 3 circles and 3 squares."],
          "“What is your part? Say it before you draw.”", "“My pattern goes ___, ___.”", "Partners say each other's pattern. " + AR("pattern", "repeat"),
          "Give 3 circle tiles and 3 square tiles to lay out first.", "Drawing a random order. Response: “Say your part. Does it repeat?”",
          [PM("AB", ["circle", "square"], 6), S2("circle", "square")]),
    ],
    "youdo": [
        P("In this problem we draw the next 2 shapes.", "★ Circle, rectangle repeats.", ["Say the part: circle, rectangle.", "Say it again from the start.", "Draw a circle, then a rectangle."],
          "“What repeats?”", "“The next shapes are a circle and a rectangle.”", "Point and say each name. " + AR("circle", "rectangle"),
          "Lay out tiles to copy.", "Drawing 2 circles. Response: “What comes after circle?”",
          [PM("AB", ["circle", "rectangle"], 4, length=6)], tell="“Say the pattern out loud before you draw.”"),
        P("In this problem we find the next 3D shape.", "★ Cube, pyramid repeats.", ["Name each shape.", "The last shape is a cube.", "After cube comes pyramid. Circle pyramid."],
          "“What comes after cube?”", "“The next shape is a pyramid.”", "Choral: cube, pyramid. " + AR("cube", "pyramid"),
          "Build it with real solids.", "Circling cube. Response: “Look at the last shape. What comes after it?”",
          [S3("cube", "square pyramid")], tell="“Look at the last shape. What comes after it?”"),
        P("In this problem we name the 3rd shape.", "★ Count to place 3.", ["Point to 1, 2, 3.", "Shape 3 is a cone.", "Circle cone."],
          "“Count to the 3rd shape.”", "“The 3rd shape is a ___.”", "Point to the numbers under the shapes. " + AR("cone", "cylinder"),
          "Put a counter on shapes 1, 2, 3.", "Circling the 3rd name in the list. Response: “Count the shapes, not the words.”",
          [S3("cylinder", "cube", "cone")], tell="“Use the numbers under the shapes.”"),
        P("In this problem we draw the next 2 shapes.", "★★ The part has 3 shapes: triangle, triangle, circle.",
          ["Box the part: triangle, triangle, circle.", "The row ends with circle.", "Next: triangle, triangle."],
          "“How many shapes are in the part?”", "“The pattern goes triangle, triangle, circle.”", "Chant the part 3 times. " + AR("triangle", "circle"),
          "Use real tiles. Push each part together.", "Drawing a triangle, then a circle. Response: “There are 2 triangles in the part.”",
          [PM("AAB", ["triangle", "circle"], 6, length=8)], tell="“The part that repeats has 3 shapes.”"),
        P("In this problem we find the row that shows the pattern.", "★★ Check each row against the words.",
          ["Read: cylinder, pyramid, pyramid.", "Check row A, then B, then C.", "Row B matches. Circle B."],
          "“Read the words. Which row matches?”", "“Row B shows cylinder, pyramid, pyramid.”", "Point to each word, then each shape. " + AR("cylinder", "pyramid"),
          "Cover rows A and C. Check one row at a time.", "Circling C. Response: “Is the 3rd shape a pyramid?”",
          [S3("cylinder", "square pyramid")], tell="“Check every shape in the row.”"),
        P("In this problem we draw Tiny's pattern.", "★★ Draw the part, then draw it again.",
          ["Read: circle, square, triangle.", "Draw shapes 1, 2, 3.", "Draw the part again: 4, 5, 6."],
          "“Draw one part. Then draw it again.”", "“My 6 shapes are ___.”", "Read Tiny's words together. " + AR("circle", "square", "triangle"),
          "Give 2 of each tile to lay out first.", "Drawing only 3 shapes. Response: “Draw the part again to fill 6 boxes.”",
          [PM("ABC", ["circle", "square", "triangle"], 0, length=6)], tell="“There are 6 boxes. The part has 3 shapes.”"),
        P("In this problem we find the 8th shape.", "★★★ Keep the pattern going to place 8.",
          ["Say the part: circle, triangle, square.", "Shape 7 is a circle.", "Shape 8 is a triangle. Circle triangle."],
          "“Count on. Draw shapes 7 and 8.”", "“The 8th shape is a ___.”", "Point to each number as you say it. " + AR("triangle", "next"),
          "Lay out tiles all the way to 8.", "Circling square. Response: “Draw shape 7 first. Then shape 8.”",
          [PM("ABC", ["circle", "triangle", "square"], 6, length=8)], tell="“Draw the shapes in the empty boxes first.”",
          reveals="Finds a later shape by position. Skip if overloaded."),
        P("In this problem we make a pattern with 4 squares and 4 triangles.", "★★★ Choose a part and repeat it.",
          ["Choose a part: square, triangle.", "Draw the part 4 times.", "Count: 4 squares, 4 triangles."],
          "“Say your part before you draw.”", "“My pattern goes ___, ___.”", "Partners say each other's pattern. " + AR("square", "triangle", "repeat"),
          "Give 4 square tiles and 4 triangle tiles.", "Not repeating in the same order. Response: “Say your part. Does it come again?”",
          [PM("AB", ["square", "triangle"], 0, length=8)], tell="“Check you used 4 squares and 4 triangles.”",
          reveals="Makes a repeating pattern of their own. Skip if overloaded."),
    ],
    "exit": [
        P("In this problem we draw the next shape.", "Circle, triangle, square repeats.", ["Say the part: circle, triangle, square.", "The row ends with square.", "Draw a circle."],
          "“What comes after square?”", "“The next shape is a circle.”", "Read the prompt aloud. " + AR("circle", "next"),
          "Allow real tiles.", "Drawing a triangle. Response: note it; tomorrow box the repeating part.",
          [PM("ABC", ["circle", "triangle", "square"], 6, length=7)], reveals="circle. Finds the repeating part and continues it."),
        P("In this problem we find the 10th shape.", "Cone, cuboid, pyramid repeats.", ["Say the part: cone, cuboid, pyramid.", "Draw or say shapes 7, 8, 9.", "Shape 10 is a cone."],
          "“Count on to the 10th shape.”", "“The 10th shape is a ___.”", "Read the prompt aloud. " + AR("cone", "cuboid", "pyramid"),
          "Allow real solids laid to 10.", "Circling pyramid. Response: note it; tomorrow lay solids to 10 and count.",
          [S3("cone", "cuboid", "square pyramid")], reveals="cone. Finds a shape by position."),
    ],
})
