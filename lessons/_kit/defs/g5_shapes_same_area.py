"""Grade 5 · Shapes - same area.
Sources: WRM Y6 Spring Block 5 (Area, perimeter and volume) Step 1 teaching slides, worksheet, answers, TA pre-teach and
its Guide D teaching guide (Curriculum Hub). Area is the number of 1 cm squares inside a shape: count them, or for a
rectangle multiply length × width. Shapes can look different and have the same area (3 × 4 and 2 × 6 are both 12 cm²);
the factor pairs of a number give every rectangle with that area; rectilinear shapes are counted (or split), never
found by multiplying the 2 longest sides. Area only (perimeter is the next step). Simplified for Grade 5 (SPED / ELL).
CCSS 3.MD.D.8 as listed on the site. Test formats practised: "circle all that apply", True / False with "Explain why",
draw on squared paper, factor pairs. Pictures are our own: shapes on 1 cm squared paper with side labels. Year build yb49."""
from defs._yb49 import (N, attach, finish_warm, guide, gd, big, fr, choices, TF, wq, Wm, calc, mc, finish, W,
                        labmap, maps_row, blank)

AR = lambda r, c: {"k": "array", "rows": r, "cols": c, "showTotal": True}
GR = {"k": "grid", "cols": 12, "rows": 8}
RECT = lambda c, r, cell=40: labmap(["#" * c] * r, top=f"{c} cm", left=f"{r} cm", cell=cell)
DRAW = lambda c=14, r=7: blank(c, r, cell=34)

WARM4 = [
    calc("7 × 8 =", "56", "Multiply", "fluency"),
    Wm(wq("Complete.", None, None) + fr("1 foot = {B} inches"), "12", "1 foot = ___ inches", "Imperial measures", "last week"),
    calc("0.6 + 0.25 =", "0.85", "Decimals", "last month"),
    Wm(wq("Circle all the factors of 12.", None, None) + choices(["3", "5", "6", "8"]), "3 and 6", "Which are factors of 12: 3, 5, 6, 8?", "Factors", "last term"),
]

L = dict(
    id="G5_Shapes_same_area", warm_h=30, check_h=46,
    tools=["grid", "array", "multchart"],
    grade="Grade 5",
    title="Shapes - same area",
    ican="I can find the area of shapes and draw shapes with the same area.",
    ccss="3.MD.D.8",
    wrm="WRM Year 6 · Spring Block 5 · Step 1",
    prereq=[
        dict(q=wq("Count the squares.", labmap(["###", "###"], cell=36)) + fr("{B} squares"), a="6", slide="Count the squares: 2 rows of 3."),
        calc("6 × 4 =", "24", "Multiply", "check"),
        dict(q=wq("Circle all the factor pairs of 8.", None, None) + choices(["1 × 8", "2 × 4", "3 × 3"]), a="1 × 8 and 2 × 4",
             slide="Which are factor pairs of 8: 1 × 8, 2 × 4, 3 × 3?"),
    ],
    intro=dict(
        vocab=[("area", "the space inside a shape, counted in squares"), ("cm² (square centimeter)", "a square 1 cm by 1 cm"),
               ("rectilinear shape", "a shape with straight sides and square corners")],
        svg=maps_row([["###", "###", "###", "###"], ["######", "######"]], cell=26),
        rule="Count the squares, or for a rectangle multiply length × width. Shapes can look different and have the same area.",
        stem="The area of the shape is ___ cm². The length is ___ cm and the width is ___ cm.",
    ),
    ido=[
        dict(prompt="Find the area. Each square is 1 cm².", svg=RECT(5, 4), work=fr("5 × 4 = {B} cm²"), a="20 cm²",
             notes="4 rows of 5 squares: 5 × 4 = 20. Counting all the squares gives 20 too."),
        dict(prompt="A and B look different. Circle True or False. A and B have the same area.", wide=True,
             svg=maps_row([["###", "###", "###", "###"], ["######", "######"]], cell=34), work=TF + fr("A: {B} cm² &nbsp; B: {B} cm²"), a="True; 12; 12",
             notes="A is 3 × 4 = 12 squares. B is 6 × 2 = 12 squares. Different shapes, the same area."),
        dict(prompt="Use the factor pairs of 12. Write every rectangle with area 12 cm².", wide=True, svg=None,
             work=fr("1 × {B} &nbsp; 2 × {B} &nbsp; 3 × {B}"), a="1 × 12, 2 × 6, 3 × 4",
             notes="Each factor pair is a rectangle: 1 by 12, 2 by 6, 3 by 4. 4 × 3 is the same rectangle turned."),
    ],
    wedo=[
        dict(prompt="Huda says: “3 × 8 = 24, so the area is 24 cm².” Circle True or False. Find the area.", wide=True,
             svg=labmap(["##......", "##......", "########"], top="8 cm", left="3 cm", cell=36), work=TF + fr("The area is {B} cm²."),
             a="False: the shape is not a rectangle; count: 2 + 2 + 8 = 12 cm²"),
        dict(prompt="Circle all the shapes with an area of 8 cm².", wide=True,
             svg=maps_row([["####", "####"], ["###", "###", "###"], ["##..", "##..", "####"], ["########"]], cell=28),
             work=choices(["A", "B", "C", "D"]), a="A, C and D (B is 9 cm²)"),
        dict(prompt="Draw a rectangle with an area of 6 cm².", wide=True, svg=DRAW(14, 5), a="1 by 6 or 2 by 3"),
        dict(prompt="Write the factors of 8. Then circle True or False: each factor pair makes a rectangle with area 8 cm².", wide=True, svg=None,
             work=fr("{B}, {B}, {B}, {B}") + TF, a="1, 2, 4, 8; True (1 × 8 and 2 × 4)"),
    ],
    youdo=[
        dict(stars=1, prompt="Find the area. Each square is 1 cm².", svg=RECT(4, 3), work=fr("{B} cm²"), a="12 cm²"),
        dict(stars=1, prompt="Find the area. Each square is 1 cm².", svg=RECT(6, 2), work=fr("{B} cm²"), a="12 cm²"),
        dict(stars=1, prompt="A rectangle is 7 cm by 2 cm. Find its area.", svg=None, work=fr("7 × 2 = {B} cm²"), a="14 cm²"),
        dict(stars=2, prompt="Circle all the shapes with an area of 10 cm².", wide=True,
             svg=maps_row([["#####", "#####"], ["###", "###", "###", "#.."], ["####", "####"], ["#####", "####."]], cell=28),
             work=choices(["A", "B", "C", "D"]), a="A and B"),
        dict(stars=2, prompt="Find the area of the rectilinear shape.", svg=labmap(["###...", "######", "######"], cell=36), work=fr("{B} cm²"), a="15 cm² (3 + 6 + 6)"),
        dict(stars=2, prompt="Draw 2 different rectangles with an area of 12 cm².", wide=True, svg=DRAW(16, 7), a="2 of: 1 by 12, 2 by 6, 3 by 4"),
        dict(stars=3, prompt="A rectangle is 6 cm by 4 cm. 1. Find its area. 2. Draw a different rectilinear shape with the same area.", wide=True,
             svg=DRAW(16, 8), work=fr("Area = {B} cm²"), a="24 cm²; any rectilinear shape of 24 squares"),
        dict(stars=3, prompt="Find all the rectangles with an area of 24 cm². Write the factor pairs.", wide=True, svg=None,
             work=fr("1 × {B} &nbsp; 2 × {B} &nbsp; 3 × {B} &nbsp; 4 × {B}"), a="1 × 24, 2 × 12, 3 × 8, 4 × 6"),
    ],
    exit=[
        dict(wide=True, prompt="A rectangle is 7 cm by 3 cm. Find its area.", svg=None, work=fr("{B} cm²"), a="21 cm²"),
        dict(wide=True, prompt="Draw 2 different rectangles with an area of 12 cm².", svg=DRAW(16, 5), a="2 of: 1 by 12, 2 by 6, 3 by 4"),
    ],
)
L["student_intro"] = "In this lesson we will find the area of shapes. We will see that different shapes can have the same area."
finish_warm(L, WARM4, "Give a multiplication chart for box 1, a ruler in inches for box 2, a place value chart for box 3 and 12 cubes for box 4.")

L["guide_src"] = "Guide D · WRM Y6 · Spring · Block 5 · Step 1 · Shapes - same area"
L["guide_url"] = "https://drive.google.com/file/d/1OVPUFNsZPqE3bnoxCclQj3aJ1J5LLBON/view"
L["guide"] = guide(
    one="Area is the number of unit squares inside a shape, found by counting or, for a rectangle, length × width; shapes can look different and have the same area: “The area of the rectangle is ___ cm²; the length is ___ cm and the width is ___ cm.”",
    dnm="the same area does not mean the same shape. Multiply length × width only for rectangles; count (or split) rectilinear shapes.",
    model="Shapes on 1 cm squared paper; rectangles from the factor pairs of the area (12: 1 × 12, 2 × 6, 3 × 4).",
    avoid="Perimeter (next step); mixing cm and cm².",
    strands=["multiply (fluency)", "imperial measures (last week)", "decimals (last month)", "factors (last term)"],
    checks=["6 squares.", "6 × 4 = 24.", "1 × 8 and 2 × 4 are factor pairs of 8."],
    gate="if students confuse area and perimeter, stop: shade the inside (area) and trace the edge (perimeter) of one rectangle first.",
    vocab=[("area", "the space inside, in squares"), ("cm²", "a 1 cm square"), ("rectilinear shape", "straight sides, square corners")],
    words=["“How many squares are inside?”", "“Do they look the same? Do they have the same area?”", "“Which factor pairs make this area?”"],
    routine="Read it, count or multiply, write cm², check by counting.",
    route=["Area is the space inside: count the squares.", "Rectangles: rows × columns = length × width.",
           "Same area, different shape: 3 × 4 and 2 × 6.", "Rectilinear shapes: count, or split into rectangles.",
           "Factor pairs give all the rectangles with one area.", "Draw shapes with a given area; check by counting."],
    ido_watch=["<b>Counts the edges, not the squares:</b> “Area is inside. Shade each square as you count.”",
               "<b>Writes cm, not cm²:</b> “Squares: cm² (square centimeters).”"],
    talk="Partner A draws a shape with 12 squares, partner B checks by counting and says “The area is 12 cm².” Swap.",
    wedo_watch=["<b>Multiplies 3 × 8 for the L shape:</b> “Is it a full rectangle? Count the squares.”",
                "<b>Circles only 1 shape:</b> “Circle all that have 8 squares.”"],
    stuck="Give squared paper and square tiles. Build the rectangle with tiles, then count.",
    indep="Check every student's first ★ problem within 2 minutes. Square tiles and squared paper on every desk. Read each question aloud.",
    skip="Protect: area by counting and by length × width, and same area, different shape. Leave the 24 cm² factor pairs and drawing items until counting is secure.",
    exits=["21 cm²: length × width.", "Draws 2 different 12 cm² rectangles: uses factor pairs."],
    show="Show a 2 by 6 and a 3 by 4. “Same area? Same shape? How do you know?”",
    stems="“The area is ___ cm².” “The length is ___ cm and the width is ___ cm.” “They look different but have the same area.”",
    support="1 cm squared paper, square tiles, a multiplication chart, factor pair lists.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: area, square centimeter, rectilinear shape.",
                      point="Area counts the squares inside, so a long thin rectangle and a short wide one can both cover 12 squares.",
                      ell="Shade the inside with a hand: “area”. Show one 1 cm square: “square centimeter”. Students echo.",
                      student="“The area of the rectangle is 12 cm².” Rehearse: choral, partner, on your own.",
                      tier2="Build 12 with square tiles as 3 × 4, then move them into 2 × 6.",
                      watch="Students who think a different shape means a different area. Response: “Count the squares in both.”")

attach(L, {
    "prereq": [
        N("In this problem we count squares.", "2 rows of 3 squares: 6 squares.", ["Count row 1: 3.", "Count row 2: 3.", "Write 6."],
          "Frame: “There are 6 squares.”", "Touch each square.", "Writing 5. Response: “Touch each one.”", tools=[AR(2, 3)]),
        N("In this problem we multiply 6 by 4.", "4 groups of 6 is 24.", ["Count in 6s 4 times.", "Write 24."], "Frame: “6 × 4 = 24.”",
          "Use an array.", "Writing 10. Response: “4 groups of 6.”", tools=[AR(4, 6)]),
        N("In this problem we find factor pairs.", "1 × 8 = 8 and 2 × 4 = 8; 3 × 3 = 9.", ["Check 1 × 8.", "Check 2 × 4.", "Check 3 × 3: 9, not 8."],
          "Frame: “2 × 4 is a factor pair of 8.”", "Build 8 tiles in rectangles.", "Circling 3 × 3. Response: “What is 3 × 3?”"),
    ],
    "ido": [
        N("In this problem we find the area of a rectangle.", "4 rows of 5 squares: 5 × 4 = 20 cm².", ["Count the squares in 1 row: 5.", "Count the rows: 4.", "5 × 4 = 20."],
          "Frame: “The area is 20 cm². The length is 5 cm and the width is 4 cm.”", "Count all 20 with a finger.", "Writing 18 (the edge). Response: “Area is inside.”",
          say="“How many squares in 1 row? How many rows?”", tools=[AR(4, 5)]),
        N("In this problem we compare 2 shapes.", "A: 3 × 4 = 12. B: 6 × 2 = 12. They look different but have the same area.",
          ["Find A: 12.", "Find B: 12.", "Circle True."], "Frame: “A and B look different but have the same area.”",
          "Move 12 tiles from A to B.", "Circling False (they look different). Response: “Count the squares.”", tools=[AR(4, 3), AR(2, 6)]),
        N("In this problem we use factor pairs.", "Each factor pair of 12 is a rectangle with 12 squares.", ["1 × 12.", "2 × 6.", "3 × 4."],
          "Frame: “A 2 by 6 rectangle has an area of 12 cm².”", "Build each with 12 tiles.", "Writing 4 × 3 as new. Response: “It is 3 × 4 turned.”",
          tools=[AR(1, 12), AR(2, 6), AR(3, 4)]),
    ],
    "wedo": [
        N("In this problem we check Huda’s idea.", "The shape is not a full 3 by 8 rectangle; count: 2 + 2 + 8 = 12.", ["Is it a rectangle? No.", "Count each row: 2, 2, 8.", "12 cm²: circle False."],
          "Frame: “Huda is wrong because some squares are missing.”", "Shade the missing part of the 3 by 8 rectangle.", "Agreeing with 24. Response: “Count the squares.”",
          tools=[GR]),
        N("In this problem we circle all that fit.", "A: 2 × 4 = 8. B: 3 × 3 = 9. C: 2 + 2 + 4 = 8. D: 8.", ["Find each area.", "Which are 8?", "Circle A, C, D."],
          "Frame: “A, C and D have an area of 8 cm².”", "Count with a finger.", "Circling only A. Response: “Circle all that fit.”", tell="“There can be more than 1 answer.”"),
        N("In this problem we draw a rectangle.", "6 = 1 × 6 = 2 × 3: draw 1 by 6 or 2 by 3.", ["Find a factor pair of 6.", "Draw the length.", "Draw the width.", "Count: 6."],
          "Frame: “My rectangle is 2 cm by 3 cm.”", "Use 6 tiles first.", "Drawing a 6 by 6 square. Response: “Count the squares inside.”", tools=[GR]),
        N("In this problem we link factors and rectangles.", "Factors of 8: 1, 2, 4, 8; pairs 1 × 8 and 2 × 4 each make a rectangle.",
          ["List the factors.", "Pair them: 1 and 8, 2 and 4.", "Circle True."], "Frame: “Each factor pair makes a rectangle.”",
          "Build with 8 tiles.", "Missing 1 or 8. Response: “Start with 1 × 8.”", tools=[AR(2, 4)]),
    ],
    "youdo": [
        N("In this problem we find the area.", "3 rows of 4: 12 cm².", ["Count 1 row.", "Count the rows.", "Multiply."], "Frame: “The area is 12 cm².”",
          "Touch each square.", "Writing 14 (the edge). Response: “Inside.”", tell="“Count the squares inside.”", tools=[AR(3, 4)]),
        N("In this problem we find the area.", "2 rows of 6: 12 cm².", ["Count 1 row: 6.", "2 rows.", "6 × 2 = 12."], "Frame: “The area is 12 cm².”",
          "Touch each square.", "Writing 8. Response: “Count all the squares.”", tell="“Same area as problem 1?”", tools=[AR(2, 6)]),
        N("In this problem we multiply length × width.", "7 × 2 = 14 cm².", ["Length 7.", "Width 2.", "7 × 2 = 14."], "Frame: “The area is 14 cm².”",
          "Draw it on squared paper.", "Writing 9 (7 + 2). Response: “Multiply.”", tell="“Area: length × width.”", tools=[AR(2, 7)]),
        N("In this problem we circle all that fit.", "A: 10. B: 9 + 1 = 10. C: 8. D: 5 + 4 = 9.", ["Find each area.", "Which are 10?", "Circle A and B."],
          "Frame: “A and B have an area of 10 cm².”", "Count each shape.", "Circling only A. Response: “Check B too.”", tell="“There can be more than 1 answer.”"),
        N("In this problem we count a rectilinear shape.", "Row by row: 3 + 6 + 6 = 15.", ["Count row 1: 3.", "Rows 2 and 3: 6 each.", "Add: 15."],
          "Frame: “The area is 15 cm².”", "Split it into 2 rectangles.", "Writing 18 (6 × 3). Response: “Some squares are missing.”", tell="“Count row by row.”"),
        N("In this problem we draw 2 rectangles.", "Factor pairs of 12: 1 × 12, 2 × 6, 3 × 4.", ["Choose 2 factor pairs.", "Draw each.", "Count: 12."],
          "Frame: “My rectangles are 2 by 6 and 3 by 4.”", "Use 12 tiles.", "Drawing 2 the same. Response: “Different lengths and widths.”",
          tell="“Count to check: 12 squares.”", tools=[GR]),
        N("In this problem we do 2 steps.", "6 × 4 = 24; any rectilinear shape with 24 squares.", ["Find the area: 24.", "Draw 24 squares in a new shape.", "Count to check."],
          "Frame: “My shape has an area of 24 cm².”", "Move 24 tiles.", "Drawing 23 squares. Response: “Count again.”", tell="“Do step 1, then step 2.”",
          reveals="Same area, different shape. Skip if overloaded.", tools=[AR(4, 6), GR]),
        N("In this problem we find all the factor pairs.", "24: 1 × 24, 2 × 12, 3 × 8, 4 × 6.", ["Start at 1.", "Try 2, 3, 4.", "Stop when the pairs repeat."],
          "Frame: “4 by 6 has an area of 24 cm².”", "Use a multiplication chart.", "Missing 3 × 8. Response: “Try each number in order.”",
          tell="“Work in order: 1, 2, 3, 4.”", reveals="Factor pairs give all the rectangles.", tools=[AR(4, 6)]),
    ],
    "exit": [
        N("In this problem we find the area.", "7 × 3 = 21 cm².", ["Multiply length × width."], "Read the question aloud.",
          "Read aloud; no prompting.", "Writing 10. Note it.", reveals="Area by length × width."),
        N("In this problem we draw 2 rectangles.", "12 = 1 × 12 = 2 × 6 = 3 × 4.", ["Use factor pairs.", "Draw 2."], "Read the question aloud.",
          "Read aloud.", "Drawing the same rectangle twice. Note it.", reveals="Same area, different shape."),
    ],
})
finish(L)
