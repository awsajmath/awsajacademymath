"""Grade 4 · Area of compound shapes (support block).
Sources: WRM Y5 Spring Block 4 (Perimeter and area) Step 5 teaching slides, worksheet, answers, true or false, TA
pre-teach and its Guide D teaching guide (Curriculum Hub). Find the area of a compound (rectilinear) shape by splitting
it into rectangles, finding each area and adding, or by subtracting a cut-out from a whole rectangle; find missing
lengths first. Pictures redrawn: L shapes and cut-corner rectangles with lengths, dashed split lines and region letters,
shapes on a 1 cm grid. Test formats added: 3-option multiple choice, circle all that apply, true or false with
"Explain why", multi-step problems with their own grid. Year build yb53 (24 Nov)."""
from defs._yb53 import (gd, N, attach, finish_warm, guide, big, fr, pick, wq, Wm, calc, TF, choices, keep_amounts,
                        mc, lines, tri)
from defs._yb48 import poly

L8 = [(0, 0), (2, 0), (2, 3), (8, 3), (8, 8), (0, 8)]
L8L = ["2 cm", "3 cm", "6 cm", "5 cm", "8 cm", "8 cm"]
CUT = [(0, 0), (5, 0), (5, 4), (8, 4), (8, 6), (0, 6)]
CUTL = ["5 m", "4 m", "3 m", "2 m", "8 m", "6 m"]
T6 = [(0, 0), (6, 0), (6, 2), (4, 2), (4, 5), (2, 5), (2, 2), (0, 2)]
L10 = [(0, 0), (4, 0), (4, 6), (10, 6), (10, 9), (0, 9)]
L10L = ["4 m", "6 m", "6 m", "3 m", "10 m", "9 m"]
LQ = [(0, 0), (3, 0), (3, 4), (7, 4), (7, 7), (0, 7)]
Y1 = [(0, 0), (3, 0), (3, 5), (7, 5), (7, 8), (0, 8)]
Y1L = ["3 cm", "5 cm", "4 cm", "3 cm", "7 cm", "8 cm"]
LG = [(0, 0), (2, 0), (2, 3), (5, 3), (5, 5), (0, 5)]
C10 = [(0, 0), (6, 0), (6, 3), (10, 3), (10, 7), (0, 7)]
Y5 = [(0, 0), (5, 0), (5, 3), (9, 3), (9, 7), (0, 7)]
AREA = fr("A = {S} cm²") + fr("B = {S} cm²") + fr("total = {S} cm²")
GRID = lambda c=10, r=6: {"k": "grid", "cols": c, "rows": r}
ARR = lambda r, c: {"k": "array", "rows": r, "cols": c, "showTotal": True}

WARM4 = [
    calc("8 × 12 =", "96", "Multiplication", "fluency"),
    Wm(wq("Is a rectangle a regular polygon?", None, pick("yes", "no")), "no", "Is a rectangle a regular polygon?", "Shape", "last week"),
    calc("5/10 + 27/100 =", "77/100", "Fractions", "last month"),
    Wm(wq("Find the perimeter.", tri([(0, 0), (6, 0), (6, 4), (0, 4)], s=30, fs=26, labels=["6 cm", "4 cm", None, None]), "{B} cm"), "20 cm",
       "Find the perimeter of a 6 cm by 4 cm rectangle.", "Perimeter", "last term"),
]

L = dict(
    id="G4_Area_of_compound_shapes", warm_h=30, check_h=46,
    tools=["grid", "array"],
    grade="Grade 4",
    title="Area of compound shapes",
    ican="I can find the area of a compound shape.",
    ccss="",
    wrm="WRM Year 5 · Spring Block 4 · Step 5",
    prereq=[
        dict(q=wq("Find the area.", poly([(0, 0), (5, 0), (5, 3), (0, 3)], None, scale=26, grid=True), "{B} cm²"), a="15 cm²", slide="Find the area of a 5 by 3 rectangle on a cm grid."),
        dict(q=big("6 × 7 = {B}"), a="42", slide="6 × 7 = ___", calc=True),
        dict(q=wq("Find the area.", tri([(0, 0), (9, 0), (9, 4), (0, 4)], s=24, fs=26, labels=["9 m", "4 m", None, None]), "{B} m²"), a="36 m²", slide="Find the area of a 9 m by 4 m rectangle."),
    ],
    intro=dict(
        vocab=[("area", "the space inside a shape, in square units"), ("compound shape", "a shape made of 2 or more rectangles"),
               ("split", "cut a shape into parts")],
        svg=tri(L8, s=40, fs=34, labels=L8L, dash=[((2, 3), (2, 8))], marks=[(1, 5.5, "A"), (5, 5.5, "B")]),
        rule="Split the shape into 2 rectangles. A = 2 × 8 = 16 cm². B = 6 × 5 = 30 cm². Total: 16 + 30 = 46 cm².",
        stem="I split the shape into rectangles. A = ___, B = ___, so the total area = ___ cm².",
    ),
    ido=[
        dict(prompt="Find the area. Split the shape into A and B.", svg=tri(L8, s=40, fs=34, labels=L8L, dash=[((2, 3), (2, 8))], marks=[(1, 5.5, "A"), (5, 5.5, "B")]),
             work=AREA, a="A 16, B 30, total 46 cm²", notes="A is 2 cm by 8 cm: 16. B is 6 cm by 5 cm: 30. 16 + 30 = 46 cm²."),
        dict(prompt="Split it another way. Is the area the same?", svg=tri(L8, s=40, fs=34, labels=L8L, dash=[((0, 3), (2, 3))], marks=[(1, 1.5, "A"), (4, 5.5, "B")]),
             work=AREA, a="A 6, B 40, total 46 cm²: the same", notes="A is 2 by 3: 6. B is 8 by 5: 40. 6 + 40 = 46 cm². Any split gives the same area."),
        dict(prompt="Find the area. Whole rectangle − cut-out.", svg=tri(CUT, s=40, fs=34, labels=CUTL, dash=[((5, 0), (8, 0)), ((8, 0), (8, 4))]),
             work=fr("whole = {S} m²") + fr("cut-out = {S} m²") + fr("area = {S} m²"), a="48 − 12 = 36 m²",
             notes="The whole rectangle is 8 m by 6 m: 48. The missing corner is 3 m by 4 m: 12. 48 − 12 = 36 m²."),
    ],
    wedo=[
        dict(prompt="Find the area. Each square is 1 cm².", svg=poly(T6, None, scale=34, grid=True), work=fr("{S} cm²"), a="18 cm²",
             notes="Split: the top bar is 6 by 2: 12. The stem is 2 by 3: 6. 12 + 6 = 18 cm². Count the squares to check."),
        dict(prompt="Find the area of the shape.", svg=tri(L10, s=40, fs=34, labels=L10L), work=fr("{S} m²"), a="54 m²",
             notes="Split down at 4 m: A is 4 by 9: 36. B is 6 by 3: 18. 36 + 18 = 54 m²."),
        dict(prompt="1. Find the missing length. 2. Find the area.", svg=tri(LQ, s=40, fs=34, labels=["3 cm", "4 cm", "?", "3 cm", "7 cm", "7 cm"]),
             work=fr("? = {S} cm") + fr("area = {S} cm²"), a="4 cm; 33 cm²", multistep=True,
             notes="Bottom 7 cm − top 3 cm = 4 cm. A: 3 by 7 = 21. B: 4 by 3 = 12. 21 + 12 = 33 cm²."),
        dict(prompt="Which calculation finds the area of the shape in problem 2? Circle it.", work=mc(["4 × 9 + 6 × 3", "4 × 9 + 10 × 3", "10 × 9"]),
             a="a) 4 × 9 + 6 × 3", notes="A is 4 by 9. B is only 6 m wide (10 − 4), 3 m tall. 10 × 9 counts the empty corner."),
    ],
    youdo=[
        dict(stars=1, prompt="Find the area. Split the shape into A and B.", svg=tri(Y1, s=40, fs=34, labels=Y1L, dash=[((3, 5), (3, 8))], marks=[(1.5, 4, "A"), (5, 6.5, "B")]),
             work=AREA, a="A 24, B 12, total 36 cm²"),
        dict(stars=1, prompt="Find the area. Each square is 1 cm².", svg=poly(LG, None, scale=36, grid=True), work=fr("{S} cm²"), a="16 cm²"),
        dict(stars=1, prompt="Find the area. Whole − cut-out.", svg=tri(C10, s=40, fs=34, labels=["6 m", "3 m", "4 m", "4 m", "10 m", "7 m"], dash=[((6, 0), (10, 0)), ((10, 0), (10, 3))]),
             work=fr("{S} m²"), a="70 − 12 = 58 m²"),
        dict(stars=2, prompt="True or false? The area of this shape is 8 × 8 = 64 cm². Explain why.", svg=tri(L8, s=40, fs=34, labels=L8L),
             work=TF + fr("because") + lines(1), a="False. A corner is missing. The area is 16 + 30 = 46 cm²."),
        dict(stars=2, prompt="1. Find the missing length. 2. Find the area.", svg=tri(Y5, s=40, fs=34, labels=["5 cm", "3 cm", "?", "4 cm", "9 cm", "7 cm"]),
             work=fr("? = {S} cm") + fr("area = {S} cm²"), a="4 cm; 51 cm²", multistep=True),
        dict(stars=2, prompt="Circle all the calculations that give the area of the shape in problem 1.",
             work=choices(["3 × 8 + 4 × 3", "7 × 3 + 3 × 5", "7 × 8 − 4 × 5", "7 × 8"]), a="3 × 8 + 4 × 3, 7 × 3 + 3 × 5, 7 × 8 − 4 × 5 (all 36)"),
        dict(stars=3, prompt="A garden is 12 m long and 8 m wide. A pond in it is 4 m by 3 m. Find the area of the grass.", work=fr("{S} m²"), a="96 − 12 = 84 m²", multistep=True),
        dict(stars=3, prompt="Draw a compound shape with an area of 20 squares.", multistep=True, a="any rectilinear shape of 20 squares (e.g. 4 × 4 + 2 × 2)"),
    ],
    exit=[
        dict(wide=True, prompt="Find the area. Split it into rectangles.", svg=tri(L8, s=40, fs=34, labels=L8L), work=fr("{S} cm²"), a="46 cm²"),
        dict(wide=True, prompt="A rectangle is 8 m by 6 m. A 3 m by 4 m corner is cut out. Find the area.", work=fr("{S} m²"), a="36 m²", multistep=False),
    ],
)
L["student_intro"] = "In this lesson we will find the area of compound shapes. We split them into rectangles."
finish_warm(L, WARM4, "Split 8 × 12 into 8 × 10 + 8 × 2; check sides and angles; add the ones, then the tenths; add all 4 sides.")

L["guide_src"] = "Guide D · WRM Y5 · Spring · Block 4 · Step 5 · Area of compound shapes"
L["guide_url"] = "https://drive.google.com/file/d/1P9GEzZmX92Vc-porHeupxlyornyDnrFn/view"
L["guide"] = guide(
    one="We find the area of a compound shape by splitting it into rectangles, finding each area and adding, or by subtracting a cut-out from a whole rectangle: “I split the shape into rectangles. A = ___, B = ___, so the total area = ___ cm².”",
    dnm="use the right 2 lengths for each rectangle (not the whole shape's sides), find missing lengths first, and write square units (cm², m²).",
    model="An L shape with a dashed split line and letters A and B; the same shape on a 1 cm grid to count and check; a whole rectangle with a cut-out corner.",
    avoid="Multiplying the 2 longest sides (8 × 8). Adding lengths instead of areas. Leaving off the square units.",
    strands=["multiplication (fluency)", "shape (last week)", "fractions (last month)", "perimeter (last term)"],
    checks=["5 by 3 rectangle: 15 cm².", "6 × 7 = 42.", "9 m by 4 m: 36 m²."],
    gate="if the area of a rectangle is not automatic, run the TA pre-teach (draw 3 by 5 on a cm grid, count, then 5 × 3) first.",
    vocab=[("area", "the space inside a shape, in square units"), ("compound shape", "a shape made of 2 or more rectangles"), ("split", "cut a shape into parts")],
    words=["“Where can we split it into rectangles?”", "“Which 2 lengths belong to rectangle A?”",
           "“Is a length missing? Use the opposite sides.”", "“Add the areas. What are the units?”"],
    routine="Draw the split line, label A and B, find each rectangle's length and width (missing lengths first), find each area, add, write the units.",
    route=["Recall: area of a rectangle = length × width, in square units.", "Split an L shape: A + B.", "Split another way: the same total.",
           "Subtract: whole rectangle − cut-out.", "Missing lengths: opposite sides.", "Shapes on a grid: count to check."],
    ido_watch=["<b>Multiplies 8 × 8 for the L:</b> “Is the whole square filled? Split it.”",
               "<b>Uses 8 cm for B's width:</b> “Trace B's top side. How long is it?”"],
    talk="Partner A draws the split and labels A and B. Partner B says each area. Together: “So the total area = ___.” Swap.",
    wedo_watch=["<b>Forgets the missing length:</b> “Is every side of B known?”", "<b>Circles 10 × 9:</b> “Does the shape fill the whole 10 by 9?”"],
    stuck="Draw the shape on cm grid paper, cut it out, and cut along the split line: find each rectangle's area, then add.",
    indep="Check every student's first ★ problem within 2 minutes. Grid paper and colored pencils on the tables. Read each question aloud.",
    skip="Protect: split and add with all lengths given. Leave the ★★★ garden and drawing until splitting is secure.",
    exits=["46 cm²: splits and adds.", "36 m²: whole − cut-out."],
    show="Show the L shape with 8 × 8 = 64 cm². “Is this right? Why not?” (A corner is missing: 16 + 30 = 46 cm².)",
    stems="“I split the shape into rectangles. A = ___, B = ___, so the total area = ___ cm².” “The missing length is ___ because ___.”",
    support="cm grid paper, scissors, colored pencils for A and B.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: area, compound shape, split.",
                      point="A compound shape is made of rectangles. We split it, find the area of each rectangle and add. Any split gives the same total.",
                      ell="Shade inside: “area”. Show 2 rectangles together: “compound shape”. Draw the dashed line: “split”. Students echo.",
                      student="“A = 16 cm², B = 30 cm², so the total area = 46 cm².” Choral, partner, alone.",
                      tier2="Cut the L shape out of grid paper and cut along the split. Find each piece's area.")

attach(L, {
    "prereq": [
        N("In this problem we find the area of a rectangle.", "5 squares in each row, 3 rows: 5 × 3 = 15 squares.", ["Count 1 row: 5.", "3 rows.", "15 cm²."],
          "Frame: “The area is 15 cm².”", "Count the squares.", "Writing 16 (perimeter). Response: “Count the squares inside.”", tools=[ARR(3, 5)]),
        N("In this problem we multiply.", "6 × 7 = 42.", ["6 × 7 = 42."], "Frame: “6 × 7 = 42.”", "Use the 7s.", "Writing 48. Response: “6 × 8 is 48. One less 6.”", tools=[ARR(6, 7)]),
        N("In this problem we multiply lengths.", "9 m by 4 m: 9 × 4 = 36 m².", ["9 × 4 = 36.", "36 m²."], "Frame: “The area is 36 m².”", "Draw a 9 by 4 array.",
          "Writing 26 m (perimeter). Response: “Area: multiply.”", stuck="Gate: if this is not secure, run the TA pre-teach first.", tools=[ARR(4, 9)]),
    ],
    "ido": [
        N("In this problem we split an L shape.", "The dashed line makes 2 rectangles. Each has its own length and width.",
          ["A: 2 cm by 8 cm = 16.", "B: 6 cm by 5 cm = 30.", "16 + 30 = 46 cm²."], "Point: “split”, “A”, “B”.", "Shade A and B in 2 colors.",
          "Multiplying 8 × 8. Response: “Is the corner filled?”", say="“Which 2 lengths belong to A?”", student="“The total area is 46 cm².”", tools=[GRID(8, 8)]),
        N("In this problem we split another way.", "A different split gives the same total, because the shape has not changed.",
          ["A: 2 by 3 = 6.", "B: 8 by 5 = 40.", "6 + 40 = 46 cm²."], "Frame: “The area is the same because ___.”", "Cut a paper L both ways.",
          "Expecting a new area. Response: “Same shape, same area.”", tools=[GRID(8, 8)]),
        N("In this problem we subtract.", "Think of the whole rectangle, then take away the missing corner.",
          ["Whole: 8 × 6 = 48.", "Cut-out: 3 × 4 = 12.", "48 − 12 = 36 m²."], "Frame: “The whole is ___. The cut-out is ___.”", "Draw the whole and shade the cut-out.",
          "Adding 12. Response: “It is missing: take away.”", tools=[GRID(8, 6)]),
    ],
    "wedo": [
        N("In this problem we use a grid.", "Split into a top bar and a stem, then count to check.", ["Top: 6 × 2 = 12.", "Stem: 2 × 3 = 6.", "18 cm²."],
          "Frame: “The area is ___ cm².”", "Count every square.", "Counting the stem's top row twice. Response: “Mark each square once.”", tools=[GRID(6, 5)]),
        N("In this problem we split an L shape.", "Split down at 4 m: A 4 by 9, B 6 by 3.", ["A: 4 × 9 = 36.", "B: 6 × 3 = 18.", "54 m²."],
          "Frame: “A = ___, B = ___.”", "Draw the split line.", "Using 10 for B's width. Response: “B starts after A: 10 − 4.”", tools=[GRID(10, 9)]),
        N("In this problem a length is missing.", "Opposite sides: the bottom (7 cm) = the top (3 cm) + the step, so the step is 4 cm.",
          ["7 − 3 = 4 cm.", "A: 3 × 7 = 21.", "B: 4 × 3 = 12.", "33 cm²."], "Frame: “The missing length is 4 cm because ___.”",
          "Color matching sides.", "Adding 7 + 3. Response: “The bottom is the top plus the step.”", tools=[GRID(7, 7)]),
        N("In this problem we choose the calculation.", "A is 4 by 9; B is 6 by 3. 10 × 9 includes the empty corner.", ["A: 4 × 9.", "B: 6 × 3.", "Circle a)."],
          "Read each choice aloud.", "Match each part to the picture.", "Circling c). Response: “Is the corner filled?”"),
    ],
    "youdo": [
        N("In this problem we split and add.", "A: 3 by 8. B: 4 by 3.", ["A: 3 × 8 = 24.", "B: 4 × 3 = 12.", "36 cm²."], "Frame: “A = ___, B = ___.”",
          "Shade A and B.", "Using 7 for A's width. Response: “Trace A's top.”", tell="“Find each rectangle's 2 sides.”", tools=[GRID(7, 8)]),
        N("In this problem we use a grid.", "Split into 2 rectangles: 2 by 5 and 3 by 2.", ["2 × 5 = 10.", "3 × 2 = 6.", "16 cm²."], "Frame: “The area is 16 cm².”",
          "Count to check.", "Counting a square twice. Response: “Mark each one.”", tell="“Split, multiply, add. Count to check.”", tools=[GRID(5, 5)]),
        N("In this problem we subtract.", "Whole 10 by 7 = 70; cut-out 4 by 3 = 12.", ["70.", "12.", "70 − 12 = 58 m²."], "Frame: “The whole is ___.”",
          "Shade the cut-out.", "Adding 12. Response: “Missing: take away.”", tell="“Whole, then take away the cut-out.”", tools=[GRID(10, 6)]),
        N("In this problem we check a statement.", "8 × 8 counts the missing corner too. Split: 16 + 30 = 46 cm².", ["The corner is empty.", "16 + 30 = 46.", "False."],
          "Frame: “It is false because ___.”", "Draw the 8 by 8 square around it.", "Circling true. Response: “Is the whole square filled?”", tell="“Look for missing corners.”"),
        N("In this problem a length is missing.", "Bottom 9 cm = top 5 cm + step: 4 cm.", ["9 − 5 = 4.", "A: 5 × 7 = 35.", "B: 4 × 4 = 16.", "51 cm²."],
          "Frame: “The missing length is ___.”", "Color matching sides.", "Using 9 for B. Response: “B is only the step.”", tell="“Find the missing side first.”", tools=[GRID(9, 7)]),
        N("In this problem we circle all that apply.", "Any correct split or whole − cut-out gives 36.", ["24 + 12 = 36.", "21 + 15 = 36.", "56 − 20 = 36.", "7 × 8 = 56: no."],
          "Frame: “___ gives 36.”", "Work out each one.", "Circling only 1. Response: “Check every calculation.”", tell="“Work out each one. Circle all that give 36.”"),
        N("In this problem we find the grass.", "Grass = garden − pond: 12 × 8 − 4 × 3.", ["Garden: 96 m².", "Pond: 12 m².", "96 − 12 = 84 m²."],
          "Frame: “Step 1: garden. Step 2: pond. Step 3: take away.”", "Draw it on the grid.", "Adding the pond. Response: “The pond is not grass.”",
          tell="“3 steps. Use the grid.”", reveals="Applies whole − cut-out in context.", tools=[GRID(12, 8)]),
        N("In this problem we draw a shape.", "Make 2 rectangles whose areas add to 20: 4 × 4 + 2 × 2.", ["Draw a 4 by 4 square: 16.", "Add a 2 by 2: 4.", "Count: 20."],
          "Frame: “My shape is ___ + ___ = 20 squares.”", "Count squares as you shade.", "Drawing 1 rectangle. Response: “Compound: 2 or more rectangles.”",
          tell="“Plan 2 rectangles first.”", reveals="Reverses the idea. Skip if overloaded.", tools=[GRID(10, 6)]),
    ],
    "exit": [
        N("In this problem we split and add.", "46 cm².", ["16 + 30."], "Read the question aloud.", "Read aloud.",
          "Writing 64. Note it; do not correct now.", reveals="Splits and adds."),
        N("In this problem we subtract a cut-out.", "36 m².", ["48 − 12."], "Read the question aloud.", "Read aloud.",
          "Writing 60 (adds). Note it for tomorrow.", reveals="Whole − cut-out."),
    ],
})
keep_amounts(L)
