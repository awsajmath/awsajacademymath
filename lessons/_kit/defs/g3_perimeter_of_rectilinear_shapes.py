"""Grade 3 · Perimeter of rectilinear shapes.
Sources: WRM Y4 Spring Block 2 (Length and perimeter) Step 5 teaching slides, worksheet, answers, TA pre-teach and its
Guide D teaching guide (Curriculum Hub). A rectilinear shape has straight sides and right angles. Its perimeter is the
total of ALL its sides: count the sides first, start at a corner, go around once, mark each side as you add it. Every
side is shown (missing lengths are the next step). Simplified for Grade 3 (SPED / ELL). Test formats practised: word
problem with its own working grid, 4-option multiple choice, "circle all that apply", True / False, "Explain".
Year build yb48."""
from defs._yb48 import (N, attach, finish_warm, guide, gd, big, fr, frs, TF, wq, Wm, calc, mc, choices, rect, gridshape, poly,
                        lettered_row, regpoly, raw_row)

G = lambda c, r: {"k": "grid", "cols": c, "rows": r}

L_A = [(0, 0), (3, 0), (3, 2), (5, 2), (5, 4), (0, 4)]                 # 3, 2, 2, 2, 5, 4 = 18
L_B = [(0, 0), (6, 0), (6, 2), (3, 2), (3, 5), (0, 5)]                 # 6, 2, 3, 3, 3, 5 = 22
U_C = [(0, 0), (7, 0), (7, 2), (5, 2), (5, 5), (2, 5), (2, 2), (0, 2)]  # 7, 2, 2, 3, 3, 3, 2, 2 = 24 (a T shape)
S_D = [(0, 0), (2, 0), (2, 2), (4, 2), (4, 4), (0, 4)]                 # 2, 2, 2, 2, 4, 4 = 16
L_E = [(0, 0), (8, 0), (8, 3), (5, 3), (5, 6), (0, 6)]                 # 8, 3, 3, 3, 5, 6 = 28
L_F = [(0, 0), (4, 0), (4, 2), (2, 2), (2, 5), (0, 5)]                 # 4, 2, 2, 3, 2, 5 = 18
L_G = [(0, 0), (5, 0), (5, 4), (3, 4), (3, 2), (0, 2)]                 # 5, 4, 2, 2, 3, 2 = 18
S_H = [(0, 0), (3, 0), (3, 1), (4, 1), (4, 3), (0, 3)]                 # 3, 1, 1, 2, 4, 3 = 14
L_I = [(0, 0), (5, 0), (5, 2), (2, 2), (2, 4), (0, 4)]                 # 5, 2, 3, 2, 2, 4 = 18
L_J = [(0, 0), (7, 0), (7, 4), (4, 4), (4, 6), (0, 6)]                 # 7, 4, 3, 2, 4, 6 = 26
L_K = [(0, 0), (4, 0), (4, 2), (2, 2), (2, 4), (0, 4)]                 # 4, 2, 2, 2, 2, 4 = 16
L_X = [(0, 0), (7, 0), (7, 3), (4, 3), (4, 5), (0, 5)]                 # 7, 3, 3, 2, 4, 5 = 24

lab = lambda pts, unit="cm", sc=60: poly(pts, "auto", unit, sc, 42, right=True)
plain = lambda pts, sc=50: poly(pts, None, "cm", sc, 30, right=True)


def which_shapes():
    tri = poly([(0, 4), (2, 0), (4, 4)], None, scale=36)
    return lettered_row([plain(L_K, 36), plain([(0, 0), (5, 0), (5, 3), (0, 3)], 36), tri, regpoly(6, ticks=False, R=80)])


def two_shapes():
    return raw_row([lab(L_K, sc=45), lab([(0, 0), (5, 0), (5, 2), (0, 2)], sc=45)])


WARM4 = [
    calc("8 × 4 =", "32", "Multiply", "fluency"),
    Wm(wq("Find the area. 1 square = 1 square cm.", gridshape([(0, 0), (5, 0), (5, 2), (0, 2)], fill="none")) + big("{B} square cm"), "10 square cm",
       "Count the squares: 2 rows of 5.", "Area", "last week"),
    calc("28 ÷ 4 =", "7", "Divide", "last month"),
    Wm(wq("Round 750 to the nearest 100.", None, "{B}"), "800", "Round 750 to the nearest 100.", "Rounding", "last term"),
]

L = dict(
    id="G3_Perimeter_of_rectilinear_shapes", warm_h=30, check_h=46,
    tools=["grid", "shapes2d", "barmodel"],
    grade="Grade 3",
    title="Perimeter of rectilinear shapes",
    ican="I can find the perimeter of a rectilinear shape by adding all its sides.",
    ccss="3.MD.D.8",
    wrm="WRM Year 4 · Spring Block 2 · Step 5",
    prereq=[
        dict(q=wq("Find the perimeter.", rect(6, 3)) + big("{B} cm"), a="18 cm", slide="Find the perimeter of a rectangle 6 cm long and 3 cm wide."),
        dict(q=wq("Count the sides.", plain(L_A)) + big("{B} sides"), a="6 sides", slide="Count the sides: touch each one."),
        calc("8 + 3 + 5 =", "16", "Add", "check"),
    ],
    intro=dict(
        vocab=[("rectilinear shape", "a shape with straight sides and only right angles"), ("side", "a straight edge of a shape"),
               ("perimeter", "the distance all the way around a shape")],
        svg=lab(L_B),
        rule="Count the sides. Start at a corner. Add every side once.",
        stem="The shape has ___ sides, so I add ___ lengths. The perimeter is ___ cm.",
    ),
    ido=[
        dict(prompt="Find the perimeter. 1 square = 1 cm.", svg=gridshape(L_A, 46, fill="none"),
             work=frs("The shape has {B} sides.", "The perimeter is {B} cm."), a="6 sides; 3 + 2 + 2 + 2 + 5 + 4 = 18 cm",
             notes="Count each side in squares, start at the top left corner, go around once."),
        dict(prompt="Find the perimeter.", svg=lab(L_B), work=fr("6 + 2 + 3 + 3 + 3 + 5 = {B} cm"), a="22 cm",
             notes="6 sides, so 6 numbers in the sum. Check off each side as you add it."),
        dict(prompt="Find the perimeter. Check off each side as you add it.", svg=lab(U_C, sc=50),
             work=frs("The shape has {B} sides.", "The perimeter is {B} cm."), a="8 sides; 24 cm",
             notes="8 sides: 7 + 2 + 2 + 3 + 3 + 3 + 2 + 2 = 24 cm. Count the numbers in your sum: 8."),
    ],
    wedo=[
        dict(prompt="Find the perimeter. 1 square = 1 cm.", svg=gridshape(S_D, 46, fill="none"), work=fr("The perimeter is {B} cm."), a="16 cm"),
        dict(prompt="Find the perimeter.", svg=lab(L_E, "m", 50), work=fr("The perimeter is {B} m."), a="28 m"),
        dict(prompt="Dana adds: 4 + 2 + 2 + 3 + 5 = 16 cm. Dana says: “The perimeter is 16 cm.” Circle True or False.", svg=lab(L_F),
             work=TF + fr("The perimeter is {B} cm."), a="False. Dana missed a 2 cm side: 18 cm."),
        dict(prompt="Circle the perimeter.", svg=lab(L_G), work=mc(["9 cm", "16 cm", "18 cm", "20 cm"]), a="c) 18 cm"),
    ],
    youdo=[
        dict(stars=1, prompt="Find the perimeter. 1 square = 1 cm.", svg=gridshape(S_H, 46, fill="none"), work=fr("The perimeter is {B} cm."), a="14 cm"),
        dict(stars=1, prompt="Find the perimeter.", svg=lab(L_I), work=fr("The perimeter is {B} cm."), a="18 cm"),
        dict(stars=1, prompt="Count the sides.", svg=plain(U_C), work=fr("The shape has {B} sides."), a="8 sides"),
        dict(stars=2, prompt="Find the perimeter.", svg=lab(L_J, "m", 50), work=fr("The perimeter is {B} m."), a="26 m"),
        dict(stars=2, prompt="Circle all the rectilinear shapes.", svg=which_shapes(), work=choices(["A", "B", "C", "D"]), a="A and B"),
        dict(stars=2, prompt="A rug has 6 sides. The sides are 4 m, 2 m, 2 m, 3 m, 2 m and 5 m. Find the perimeter.",
             work=fr("The perimeter is {B} m."), a="18 m", multistep=True),
        dict(stars=3, prompt="Saad says: “The perimeter is 21 cm.” Explain Saad's mistake.", svg=lab(U_C, sc=50),
             work=frs("Saad missed a side of {B} cm.", "The perimeter is {B} cm."), a="Saad missed a 3 cm side; 24 cm", multistep=False),
        dict(stars=3, wide=True, prompt="Which shape has the greater perimeter? Circle A or B.", svg=two_shapes(),
             work=frs("A: {B} cm", "B: {B} cm") + choices(["A", "B"]), a="A: 16 cm, B: 14 cm. A is greater.", multistep=False),
    ],
    exit=[
        dict(prompt="Find the perimeter.", svg=lab(L_X, sc=34), work=fr("The perimeter is {B} cm."),
             a="24 cm (6 sides)"),
        dict(prompt="Look at the shape in problem 1. Lulwa adds 5 of its sides. Lulwa says: “That is the perimeter.” Circle True or False.", svg=None,
             work=TF, a="False. The shape has 6 sides: add all 6."),
    ],
)
L["student_intro"] = "In this lesson we will find the perimeter of rectilinear shapes. We add every side."
finish_warm(L, WARM4, "Give a multiplication chart for box 1, a counter for each square in box 2, grid paper for box 3 and a number line for box 4.")

L["guide_src"] = "Guide D · WRM Y4 · Spring · Block 2 · Step 5 · Perimeter of rectilinear shapes"
L["guide_url"] = "https://drive.google.com/file/d/1q7dwCs3RjXLkY_gU1_ZdC0_G5p4H_2i5/view"
L["guide"] = guide(
    one="The perimeter of a rectilinear shape is the total of ALL its sides: “The shape has ___ sides, so I add ___ lengths.”",
    dnm="count the sides before adding, then check the sum has the same number of lengths. Missing a side is the biggest error.",
    model="A labeled L shape; a finger traces around from one corner, checking off each side.",
    avoid="Finding missing lengths (next step); area; adding a side twice.",
    strands=["multiply (fluency)", "area (last week)", "divide (last month)", "rounding (last term)"],
    checks=["Perimeter of a 6 cm by 3 cm rectangle: 18 cm.", "Counts the 6 sides of an L shape.", "Adds 3 numbers: 16."],
    gate="if students lose track of sides, give a colored pencil to check off each side as it is added.",
    vocab=[("rectilinear shape", "a shape with straight sides and only right angles"), ("side", "a straight edge of a shape"),
           ("perimeter", "the distance all the way around a shape")],
    words=["“How many sides does the shape have?”", "“Start at a corner. Go around once.”", "“How many numbers are in your sum?”"],
    routine="Count the sides, start at a corner, check and add each side, check the count, write the unit.",
    route=["Name it: straight sides, right angles.", "Count the sides.", "On a grid: count each side in squares.",
           "With labels: start at a corner, check off each side, add.", "Check: the sum has as many numbers as the shape has sides.",
           "Then 8-sided shapes and spotting a missed side."],
    ido_watch=["<b>Misses a side (often a short inner one):</b> “Count the numbers in your sum. Count the sides. Are they the same?”",
               "<b>Counts squares inside:</b> “Perimeter goes around the edge.”"],
    talk="Partner A traces and says each length; partner B writes the sum and counts the numbers.",
    wedo_watch=["<b>Agrees with Dana:</b> “Count Dana's numbers: 5. Count the sides: 6.”", "<b>Circles 9 cm:</b> “That is 2 sides. Add them all.”"],
    stuck="Give the shape on grid paper and a colored pencil to check off each side; use a smaller shape with 6 sides.",
    indep="Check every student's first ★ problem within 2 minutes. Read each word problem aloud.",
    skip="Protect: count the sides, check and add. Leave the Explain and compare items until it is secure.",
    exits=["6 sides; 24 cm.", "False: the shape has 6 sides."],
    show="Show the T shape. “How many sides? How many numbers must be in the sum? Why?” (8.)",
    stems="“The shape has ___ sides, so I add ___ lengths.” “The perimeter is ___ cm.” “Lulwa missed a side of ___ cm.”",
    support="Grid paper, colored pencils to check off sides, shapes cut from card.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: rectilinear shape, side, perimeter.",
                      point="Every side is part of the way around, so the perimeter needs every side once; counting the sides tells us how many numbers to add.",
                      ell="Trace the shape: “side, side, side ...”. Point to a right angle. Students echo “rectilinear shape”.",
                      student="“The shape has 6 sides, so I add 6 lengths.” Rehearse: choral, partner, on your own.",
                      tier2="Students check off each side with a colored pencil as they say its length.",
                      watch="Students who skip the short inner sides. Response: “Touch every side. Count them.”")

_NOTES = {
    "prereq": [
        N("In this problem we find a rectangle's perimeter.", "Opposite sides are equal: 2 × (6 + 3) = 18 cm.", ["6 + 3 = 9.", "Double: 18 cm."],
          "Frame: “The perimeter is 18 cm.”", "Label all 4 sides first.", "Writing 9. Response: “That is half way around.”", tools=[G(6, 3)]),
        N("In this problem we count sides.", "Each straight edge is one side; this L shape has 6.", ["Start at a corner.", "Touch and count each side.", "Write 6."],
          "Frame: “The shape has 6 sides.”", "Put a counter on each side.", "Counting 4. Response: “Count the short inside sides too.”", tools=[{"k": "shapes2d", "shape": "hexagon", "show": ["sides"]}]),
        N("In this problem we add 3 numbers.", "Add in any order: 8 + 3 + 5 = 16.", ["Add 8 + 3 = 11.", "Add 5 = 16."],
          "Frame: “The total is 16.”", "Use a number line for each jump.", "Missing a number. Response: “Check off each number.”",
          tools=[{"k": "numberline", "from": 0, "to": 20, "step": 1, "labels": "all", "jumps": [[0, 8, "+8"], [8, 11, "+3"], [11, 16, "+5"]]}]),
    ],
    "ido": [
        N("In this problem we find a perimeter on a grid.", "Each square edge is 1 cm, so the sides are 3, 2, 2, 2, 5, 4: 18 cm.",
          ["Count the sides: 6.", "Count each side in squares.", "Add: 18 cm."], "Frame: “The shape has 6 sides. The perimeter is 18 cm.”",
          "Trace with a finger; say each length.", "Counting squares inside. Response: “Count the edge.”",
          say="“Start at a corner. Go around once.”", tools=[G(6, 5)]),
        N("In this problem every side is labeled.", "6 sides means 6 numbers: 6 + 2 + 3 + 3 + 3 + 5 = 22 cm.",
          ["Count the sides: 6.", "Check off each side as you add.", "Write 22 cm."], "Frame: “I add 6 lengths.”",
          "Cover the sides already added with sticky notes.", "Adding 5 numbers. Response: “6 sides, 6 numbers.”", tools=[G(7, 6)]),
        N("In this problem the shape has 8 sides.", "8 sides means 8 numbers in the sum; 24 cm.",
          ["Count the sides: 8.", "Add each side once.", "Count the numbers: 8."], "Frame: “The shape has 8 sides, so I add 8 lengths.”",
          "Color each side after it is added.", "Missing an inside side. Response: “Count the numbers in your sum.”",
          student="“My sum has 8 numbers. That matches.”", tools=[G(7, 6)]),
    ],
    "wedo": [
        N("In this problem we count on a grid.", "Sides 2, 2, 2, 2, 4, 4 make 16 cm.", ["Count each side.", "Add: 16 cm."],
          "Frame: “The perimeter is 16 cm.”", "Number the sides 1 to 6.", "Writing 12. Response: “Did you count all 6 sides?”", tools=[G(5, 5)]),
        N("In this problem the unit is meters.", "8 + 3 + 3 + 3 + 5 + 6 = 28 m.", ["Count the sides: 6.", "Add each once.", "Write 28 m."],
          "Frame: “The perimeter is 28 m.”", "Check off each side.", "Writing cm. Response: “Check the unit.”", tools=[G(9, 7)]),
        N("In this problem we check Dana's sum.", "Dana added 5 numbers but the shape has 6 sides; the missed side is 2 cm, so 18 cm.",
          ["Count Dana's numbers: 5.", "Count the sides: 6.", "Add all: 18 cm. Circle False."], "Frame: “Dana missed a side.”",
          "Check Dana's numbers on the shape.", "Circling True. Response: “Count the sides.”", tools=[G(5, 6)]),
        N("In this problem we choose the perimeter.", "5 + 4 + 2 + 2 + 3 + 2 = 18.", ["Add all 6 sides.", "Circle c)."],
          "Frame: “The perimeter is 18 cm.”", "Check off each side.", "Circling 9 cm. Response: “That is only 2 sides.”", tools=[G(6, 5)]),
    ],
    "youdo": [
        N("In this problem we count on a grid.", "3 + 1 + 1 + 2 + 4 + 3 = 14 cm.", ["Count each side.", "Add: 14 cm."],
          "Frame: “The perimeter is 14 cm.”", "Number the sides.", "Missing a 1 cm side. Response: “Count the short sides.”",
          tell="“Count the edge, not the squares.”", tools=[G(5, 4)]),
        N("In this problem we add 6 sides.", "5 + 2 + 3 + 2 + 2 + 4 = 18 cm.", ["Count the sides: 6.", "Add: 18 cm."],
          "Frame: “I add 6 lengths.”", "Check off each side.", "Writing 14. Response: “How many numbers?”",
          tell="“Check off each side.”", tools=[G(6, 5)]),
        N("In this problem we count sides.", "The T shape has 8 sides.", ["Start at a corner.", "Count: 8."],
          "Frame: “The shape has 8 sides.”", "Put a counter on each side.", "Writing 6. Response: “Count the short sides too.”",
          tell="“Touch every side.”", tools=[{"k": "shapes2d", "shape": "octagon", "show": ["sides"]}]),
        N("In this problem the unit is meters.", "7 + 4 + 3 + 2 + 4 + 6 = 26 m.", ["Count the sides: 6.", "Add: 26 m."],
          "Frame: “The perimeter is 26 m.”", "Check off each side.", "Writing cm. Response: “Check the unit.”",
          tell="“Write m, not cm.”", tools=[G(8, 7)]),
        N("In this problem we circle all that work.", "A and B have straight sides and only right angles; C and D do not.",
          ["Look at each shape.", "Are all angles right angles?", "Circle A and B."], "Frame: “It is rectilinear because ___.”",
          "Check each corner with the corner of a card.", "Missing the rectangle. Response: “A rectangle has only right angles too.”",
          tell="“Circle all. There may be more than 1.”", tools=[{"k": "shapes2d", "shapes": ["rectangle", "triangle", "hexagon"], "show": ["angles"]}]),
        N("In this problem a rug has 6 sides.", "Add the 6 lengths: 4 + 2 + 2 + 3 + 2 + 5 = 18 m.", ["Write the 6 numbers.", "Add: 18 m."],
          "Pre-teach “rug”. Frame: “The perimeter is ___ m.”", "Give a picture of an L shape to label.", "Adding 5 numbers. Response: “6 sides, 6 numbers.”",
          tell="“Use the grid to add.”", tools=[G(6, 5), {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [4, 2, 2, 3, 2, 5], "unit": "m", "answer": 18}]),
        N("In this problem we find Saad's mistake.", "The real perimeter is 24 cm; 24 − 21 = 3, so Saad missed a 3 cm side.",
          ["Find the perimeter: 24 cm.", "24 − 21 = 3.", "Saad missed 3 cm."], "Frame: “Saad missed a side of ___ cm.”",
          "Check off each side as you add.", "Writing 21. Response: “Find the real perimeter first.”",
          tell="“Find the perimeter first. Then compare.”", reveals="Reasons about a missed side. Skip if overloaded.", tools=[G(7, 6)]),
        N("In this problem we compare 2 perimeters.", "A: 4 + 2 + 2 + 2 + 2 + 4 = 16. B: 2 × (5 + 2) = 14. A is greater.",
          ["Find A: 16 cm.", "Find B: 14 cm.", "Circle A."], "Frame: “A is greater because 16 > 14.”",
          "Do one shape at a time; cover the other.", "Choosing the bigger-looking shape. Response: “Work them out.”",
          tell="“Find both. Then compare.”", reveals="Compares perimeters. Skip if overloaded.", tools=[G(6, 5)]),
    ],
    "exit": [
        N("In this problem we find a perimeter.", "6 sides: 7 + 3 + 3 + 2 + 4 + 5 = 24 cm.", ["Count the sides.", "Add each once."],
          "Read the question aloud.", "Read aloud; no prompting.", "Writing 21 (missed a side). Note it.", reveals="Adds every side once.", tools=[G(8, 6)]),
        N("In this problem we check Lulwa.", "The shape has 6 sides; 5 is not enough.", ["Count the sides.", "Circle False."],
          "Read the question aloud.", "Read aloud.", "Circling True. Note it.", reveals="Reasons about a missed side.", tools=[G(8, 6)]),
    ],
}

# Visual / concrete support card for every problem (27 Nov), in the order of the lists above.
SP = lambda c, v, say, ideas, tools: dict(concrete=c, visual=v, say=say, ideas=ideas, tools=tools)
PW = lambda parts, unit="cm": {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": list(parts), "unit": unit, "answer": sum(parts)}


def SIDES(pts):
    return [abs(pts[(i + 1) % len(pts)][0] - pts[i][0]) + abs(pts[(i + 1) % len(pts)][1] - pts[i][1]) for i in range(len(pts))]


def PC(pts, unit="cm", grid=False, ideas="Cover each side with a sticky note after you add it.", say=None):
    s = SIDES(pts)
    n, tot = len(s), sum(s)
    conc = (["Make the shape on a geoboard or grid paper.", "Lay a string around the edge.", f"Count the edge squares on each side: {', '.join(map(str, s))}."] if grid else
            ["Make the shape with straws or strips cut to each length.", f"Count the straws: {n} sides.", f"Lay the straws end to end and measure: {tot} {unit}."])
    vis = [f"Number the sides 1 to {n} around the shape.", f"Write each length: {' + '.join(map(str, s))}.", f"Add: {tot} {unit}."]
    return SP(conc, vis, say or f"“The shape has {n} sides, so I add {n} lengths.”", ideas, [PW(s, unit), G(max(p[0] for p in pts) + 1, max(p[1] for p in pts) + 1)])


_SUP = {
    "prereq": [
        SP(["Make the rectangle with 4 strips: 6, 3, 6, 3 cm.", "Lay them in a line: 18 cm."], ["Label all 4 sides.", "Add: 6 + 3 + 6 + 3 = 18."],
           "“Opposite sides are equal. Go all the way around.”", "Walk around a rectangle on the floor.", [PW([6, 3, 6, 3]), G(6, 3)]),
        SP(["Put a counter on each side of the shape.", "Count the counters: 6."], ["Number each side 1 to 6 as you go around."],
           "“Each straight edge is one side.”", "Trace with a finger from one corner back to the start.", [G(6, 5)]),
        SP(["Make 8, 3 and 5 with cubes.", "Put them together and count: 16."], ["Draw a number line.", "Jump + 8, + 3, + 5."],
           "“Add one number at a time.”", "Make 10 first: 8 + 2, then 1 + 5.", [PW([8, 3, 5], "")]),
    ],
    "ido": [PC(L_A, grid=True), PC(L_B), PC(U_C, say="“8 sides, so 8 numbers in the sum.”")],
    "wedo": [PC(S_D, grid=True), PC(L_E, "m"), PC(L_F, say="“6 sides, 6 numbers. Dana added only 5.”"), PC(L_G)],
    "youdo": [
        PC(S_H, grid=True), PC(L_I),
        SP(["Put a counter on each side of the T shape.", "Count the counters: 8."], ["Number the sides 1 to 8."], "“Count the short sides too.”",
           "Trace with a finger from one corner back to the start.", [G(8, 6)]),
        PC(L_J, "m"),
        SP(["Test each corner with the corner of a card.", "All square corners and straight sides: rectilinear."], ["Draw a small square in each right angle.", "Cross out shapes with other angles."],
           "“Rectilinear: straight sides and only right angles.”", "Find rectilinear shapes in the room: a door, a book.", [{"k": "shapes2d", "shapes": ["rectangle", "triangle", "hexagon"], "show": ["angles"]}]),
        SP(["Cut 6 straws: 4, 2, 2, 3, 2 and 5 cm.", "Make the rug shape. Lay the straws end to end: 18."], ["Write the 6 numbers in a bar.", "Add: 18 m."],
           "“6 sides, so 6 numbers.”", "Check off each number as you add it.", [PW([4, 2, 2, 3, 2, 5], "m")]),
        PC(U_C, say="“The real perimeter is 24 cm. 24 − 21 = 3: Saad missed a 3 cm side.”", ideas="Find the real perimeter first, then compare."),
        SP(["Make A and B with straws.", "Lay each set end to end: 16 cm and 14 cm.", "The longer line is the greater perimeter."], ["Write each shape's sides.", "Add each: 16 and 14."],
           "“Find both perimeters. Then compare.”", "Do one shape at a time; cover the other.", [PW([4, 2, 2, 2, 2, 4]), PW([5, 2, 5, 2])]),
    ],
    "exit": [
        PC(L_X, ideas="Exit ticket: support only after the student tries alone."),
        SP(["Put a counter on each side: 6.", "Lulwa used 5: 1 is missing."], ["Number the sides 1 to 6."], "“The shape has 6 sides, so add all 6.”",
           "Exit ticket: support only after the student tries alone.", [G(8, 6)]),
    ],
}
for _sec, _ss in _SUP.items():
    assert len(_ss) == len(_NOTES[_sec]), _sec
    for _n, _s in zip(_NOTES[_sec], _ss):
        _n["support"] = _s
attach(L, _NOTES)

# Warm-up teacher wording, tools and support for each of the 4 boxes (27 Nov).
L["warm4_guides"] = [
    gd(intro="In this box we multiply by 4.", steps=["Read 8 × 4.", "Double 8: 16.", "Double 16: 32."],
       point="× 4 is double, then double again.", ell="Frame: “8 × 4 = ___.”", tier2="Give a multiplication chart, 4s column.",
       watch="Writing 12 (8 + 4). Response: “8 groups of 4.”", tools=[{"k": "multchart", "col": 4, "hit": [8, 4]}, {"k": "array", "rows": 8, "cols": 4, "showTotal": True}],
       support=SP(["Make 8 groups of 4 counters.", "Count in 4s: 4, 8 ... 32."], ["Draw 8 rows of 4 dots.", "Count in 4s."], "“8 × 4 is 8 groups of 4.”",
                  "Use 8 × 2 = 16, then double.", [{"k": "equalgroups", "groups": 8, "each": 4}])),
    gd(intro="In this box we find an area.", steps=["Count the squares in 1 row: 5.", "There are 2 rows.", "5 + 5 = 10 square cm."],
       point="Area is the number of squares that cover the shape.", ell="Frame: “The area is ___ square cm.”", tier2="Put a counter on each square.",
       watch="Writing 14 (the perimeter). Response: “Count the squares inside, not the edge.”", tools=[{"k": "array", "rows": 2, "cols": 5, "showTotal": True}, {"k": "grid", "cols": 5, "rows": 2}],
       support=SP(["Cover the rectangle with 10 square tiles.", "Count the tiles: 10."], ["Dot each square as you count.", "Count in rows: 5, 10."],
                  "“Area is the squares inside.”", "Count 1 row, then double.", [{"k": "array", "rows": 2, "cols": 5, "showTotal": True}])),
    gd(intro="In this box we divide by 4.", steps=["Read 28 ÷ 4.", "Think: 4 × ? = 28.", "4 × 7 = 28: write 7."],
       point="Division is the inverse of multiplication.", ell="Frame: “28 ÷ 4 = ___.”", tier2="Give a multiplication chart, 4s column.",
       watch="Writing 24 or 32. Response: “How many 4s make 28?”", tools=[{"k": "multchart", "col": 4, "hit": [7, 4]}, {"k": "barmodel", "mode": "share", "total": 28, "groups": 4, "each": "?", "answer": 7}],
       support=SP(["Take 28 counters.", "Share them into 4 groups.", "Count 1 group: 7."], ["Draw 4 circles.", "Share 28 dots, 1 at a time."],
                  "“28 shared into 4 equal groups.”", "Count in 4s to 28 on fingers.", [{"k": "equalgroups", "groups": 4, "each": 7, "total": 28}])),
    gd(intro="In this box we round to the nearest 100.", steps=["750 is between 700 and 800.", "750 is halfway.", "Halfway rounds up: 800."],
       point="Halfway (50) rounds up.", ell="Frame: “750 rounds to ___.”", tier2="Give a number line from 700 to 800.",
       watch="Writing 700. Response: “50 is halfway. Halfway rounds up.”", tools=[{"k": "numberline", "from": 700, "to": 800, "step": 10, "labels": "ends", "marks": [750]}],
       support=SP(["Walk a floor number line from 700 to 800.", "Stand on 750: the middle.", "The rule: the middle goes up to 800."], ["Draw a line from 700 to 800.", "Mark 750 in the middle."],
                  "“Halfway rounds up.”", "Round 75 to the nearest 10 first: 80.", [{"k": "numberline", "from": 700, "to": 800, "step": 10, "labels": "all", "marks": [750]}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g

# ---------- best tools (G3 best-tools wave, 27 Nov; handoff/team/BESTTOOLS.md) ----------
# Each problem's 2-3 best tools, best first, pre-loaded with its own numbers (rank 1 = the model that shows the
# problem's structure; planned tools show as coming soon, at least one built tool in every row), then the Visual /
# concrete support card's (concrete_tool, visual_tool). Called last, after any no_slash / post-processing.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "array", "rows": 8, "cols": 4, "showTotal": True}, {"k": "countingstick", "step": 4, "ask": [8]}, {"k": "multchart", "col": 4, "hit": [8, 4]}],
        [{"k": "array", "rows": 2, "cols": 5, "showTotal": True}, {"k": "countingstick", "step": 5, "ask": [2]}, {"k": "multchart", "col": 5, "hit": [2, 5]}],
        [{"k": "barmodel", "mode": "share", "total": 28, "groups": 4, "each": "?", "answer": 7}, {"k": "array", "rows": 7, "cols": 4, "showTotal": True}, {"k": "sharemat", "total": 28, "groups": 4, "mode": "share", "answer": 7}],
        [{"k": "numberline", "from": 700, "to": 800, "step": 10, "labels": "ends", "marks": [750]}, {"k": "zoomline", "n": 750, "from": 700, "to": 800, "showHalf": True}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 750}],
    ],
    "prereq": [
        [{"k": "perimeter", "sides": [6, 3, 6, 3], "show": "perimeter", "units": "cm"}, {"k": "grid", "cols": 6, "rows": 3}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [6, 3, 6, 3], "unit": "cm", "answer": 18}],
        [{"k": "shapes2d", "shape": "hexagon", "show": ["sides"]}, {"k": "geoboard", "size": 6, "shapes": [[[1, 0], [3, 0], [4, 2], [3, 4], [1, 4], [0, 2]]], "show": ["sides", "angles"]}, {"k": "areatiles", "cols": 6, "rows": 5}],
        [{"k": "numberline", "from": 0, "to": 20, "step": 1, "labels": "all", "jumps": [[0, 8, "+8"], [8, 11, "+3"], [11, 16, "+5"]]}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [8, 3, 5], "answer": 16}],
    ],
    "ido": [
        [{"k": "perimeter", "sides": [6, 5, 6, 5], "show": "perimeter", "units": "cm"}, {"k": "grid", "cols": 6, "rows": 5}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [3, 2, 2, 2, 5, 4], "unit": "cm", "answer": 18}],
        [{"k": "perimeter", "sides": [7, 6, 7, 6], "show": "perimeter", "units": "cm"}, {"k": "grid", "cols": 7, "rows": 6}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [6, 2, 3, 3, 3, 5], "unit": "cm", "answer": 22}],
        [{"k": "perimeter", "sides": [7, 6, 7, 6], "show": "perimeter", "units": "cm"}, {"k": "grid", "cols": 7, "rows": 6}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [7, 2, 2, 3, 3, 3, 2, 2], "unit": "cm", "answer": 24}],
    ],
    "wedo": [
        [{"k": "perimeter", "sides": [5, 5, 5, 5], "show": "perimeter", "units": "cm"}, {"k": "grid", "cols": 5, "rows": 5}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [2, 2, 2, 2, 4, 4], "unit": "cm", "answer": 16}],
        [{"k": "perimeter", "sides": [9, 7, 9, 7], "show": "perimeter", "units": "cm"}, {"k": "grid", "cols": 9, "rows": 7}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [8, 3, 3, 3, 5, 6], "unit": "m", "answer": 28}],
        [{"k": "perimeter", "sides": [5, 6, 5, 6], "show": "perimeter", "units": "cm"}, {"k": "grid", "cols": 5, "rows": 6}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [4, 2, 2, 3, 2, 5], "unit": "cm", "answer": 18}],
        [{"k": "perimeter", "sides": [6, 5, 6, 5], "show": "perimeter", "units": "cm"}, {"k": "grid", "cols": 6, "rows": 5}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [5, 4, 2, 2, 3, 2], "unit": "cm", "answer": 18}],
    ],
    "youdo": [
        [{"k": "perimeter", "sides": [5, 4, 5, 4], "show": "perimeter", "units": "cm"}, {"k": "grid", "cols": 5, "rows": 4}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [3, 1, 1, 2, 4, 3], "unit": "cm", "answer": 14}],
        [{"k": "perimeter", "sides": [6, 5, 6, 5], "show": "perimeter", "units": "cm"}, {"k": "grid", "cols": 6, "rows": 5}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [5, 2, 3, 2, 2, 4], "unit": "cm", "answer": 18}],
        [{"k": "shapes2d", "shape": "octagon", "show": ["sides"]}, {"k": "geoboard", "size": 6, "shapes": [[[1, 0], [3, 0], [4, 1], [4, 3], [3, 4], [1, 4], [0, 3], [0, 1]]], "show": ["sides", "angles"]}, {"k": "areatiles", "cols": 8, "rows": 6}],
        [{"k": "perimeter", "sides": [8, 7, 8, 7], "show": "perimeter", "units": "cm"}, {"k": "grid", "cols": 8, "rows": 7}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [7, 4, 3, 2, 4, 6], "unit": "m", "answer": 26}],
        [{"k": "shapes2d", "shapes": ["rectangle", "triangle", "hexagon"], "show": ["angles"]}, {"k": "geoboard", "size": 10, "shapes": [[[0, 0], [4, 0], [4, 2], [0, 2]], [[5, 0], [9, 0], [7, 3]]], "show": ["sides", "angles"]}],
        [{"k": "perimeter", "sides": [6, 5, 6, 5], "show": "perimeter", "units": "m"}, {"k": "grid", "cols": 6, "rows": 5}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [4, 2, 2, 3, 2, 5], "unit": "m", "answer": 18}],
        [{"k": "perimeter", "sides": [7, 6, 7, 6], "show": "perimeter", "units": "cm"}, {"k": "grid", "cols": 7, "rows": 6}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [7, 2, 2, 3, 3, 3, 2, 2], "unit": "cm", "answer": 24}],
        [{"k": "perimeter", "sides": [6, 5, 6, 5], "show": "perimeter", "units": "cm"}, {"k": "grid", "cols": 6, "rows": 5}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [4, 2, 2, 2, 2, 4], "unit": "cm", "answer": 16}],
    ],
    "exit": [
        [{"k": "perimeter", "sides": [8, 6, 8, 6], "show": "perimeter", "units": "cm"}, {"k": "grid", "cols": 8, "rows": 6}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [7, 3, 3, 2, 4, 5], "unit": "cm", "answer": 24}],
        [{"k": "perimeter", "sides": [8, 6, 8, 6], "show": "perimeter", "units": "cm"}, {"k": "grid", "cols": 8, "rows": 6}, {"k": "geoboard", "size": 9, "shapes": [[[0, 0], [8, 0], [8, 6], [0, 6]]], "show": ["area", "perimeter"]}],
    ],
})
set_support_tools(L, {
    "warm": [
        ({"k": "equalgroups", "groups": 8, "each": 4}, {"k": "array", "rows": 8, "cols": 4, "showTotal": True}),
        ({"k": "areatiles", "cols": 5, "rows": 2}, {"k": "array", "rows": 2, "cols": 5, "showTotal": True}),
        ({"k": "sharemat", "total": 28, "groups": 4, "mode": "share", "answer": 7}, {"k": "equalgroups", "groups": 4, "each": 7, "total": 28}),
        ({"k": "numberline", "from": 700, "to": 800, "step": 10, "labels": "ends", "marks": [750]}, {"k": "numberline", "from": 700, "to": 800, "step": 10, "labels": "ends", "marks": [750]}),
    ],
    "prereq": [
        ({"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [6, 3, 6, 3], "unit": "cm", "answer": 18}, {"k": "perimeter", "sides": [6, 3, 6, 3], "show": "perimeter", "units": "cm"}),
        ({"k": "grid", "cols": 6, "rows": 5}, {"k": "shapes2d", "shape": "hexagon", "show": ["sides"]}),
        ({"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [8, 3, 5], "unit": "", "answer": 16}, {"k": "numberline", "from": 0, "to": 20, "step": 1, "labels": "all", "jumps": [[0, 8, "+8"], [8, 11, "+3"], [11, 16, "+5"]]}),
    ],
    "ido": [
        ({"k": "geoboard", "size": 7, "shapes": [[[0, 0], [6, 0], [6, 5], [0, 5]]], "show": ["area", "perimeter"]}, {"k": "perimeter", "sides": [6, 5, 6, 5], "show": "perimeter", "units": "cm"}),
        ({"k": "geoboard", "size": 8, "shapes": [[[0, 0], [7, 0], [7, 6], [0, 6]]], "show": ["area", "perimeter"]}, {"k": "perimeter", "sides": [7, 6, 7, 6], "show": "perimeter", "units": "cm"}),
        ({"k": "geoboard", "size": 8, "shapes": [[[0, 0], [7, 0], [7, 6], [0, 6]]], "show": ["area", "perimeter"]}, {"k": "perimeter", "sides": [7, 6, 7, 6], "show": "perimeter", "units": "cm"}),
    ],
    "wedo": [
        ({"k": "geoboard", "size": 6, "shapes": [[[0, 0], [5, 0], [5, 5], [0, 5]]], "show": ["area", "perimeter"]}, {"k": "perimeter", "sides": [5, 5, 5, 5], "show": "perimeter", "units": "cm"}),
        ({"k": "geoboard", "size": 10, "shapes": [[[0, 0], [9, 0], [9, 7], [0, 7]]], "show": ["area", "perimeter"]}, {"k": "perimeter", "sides": [9, 7, 9, 7], "show": "perimeter", "units": "cm"}),
        ({"k": "geoboard", "size": 7, "shapes": [[[0, 0], [5, 0], [5, 6], [0, 6]]], "show": ["area", "perimeter"]}, {"k": "perimeter", "sides": [5, 6, 5, 6], "show": "perimeter", "units": "cm"}),
        ({"k": "geoboard", "size": 7, "shapes": [[[0, 0], [6, 0], [6, 5], [0, 5]]], "show": ["area", "perimeter"]}, {"k": "perimeter", "sides": [6, 5, 6, 5], "show": "perimeter", "units": "cm"}),
    ],
    "youdo": [
        ({"k": "geoboard", "size": 6, "shapes": [[[0, 0], [5, 0], [5, 4], [0, 4]]], "show": ["area", "perimeter"]}, {"k": "perimeter", "sides": [5, 4, 5, 4], "show": "perimeter", "units": "cm"}),
        ({"k": "geoboard", "size": 7, "shapes": [[[0, 0], [6, 0], [6, 5], [0, 5]]], "show": ["area", "perimeter"]}, {"k": "perimeter", "sides": [6, 5, 6, 5], "show": "perimeter", "units": "cm"}),
        ({"k": "grid", "cols": 8, "rows": 6}, {"k": "shapes2d", "shape": "octagon", "show": ["sides"]}),
        ({"k": "geoboard", "size": 9, "shapes": [[[0, 0], [8, 0], [8, 7], [0, 7]]], "show": ["area", "perimeter"]}, {"k": "perimeter", "sides": [8, 7, 8, 7], "show": "perimeter", "units": "cm"}),
        ({"k": "shapes2d", "shapes": ["rectangle", "triangle", "hexagon"], "show": ["angles"]}, {"k": "shapes2d", "shapes": ["rectangle", "triangle", "hexagon"], "show": ["angles"]}),
        ({"k": "geoboard", "size": 7, "shapes": [[[0, 0], [6, 0], [6, 5], [0, 5]]], "show": ["area", "perimeter"]}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [4, 2, 2, 3, 2, 5], "unit": "m", "answer": 18}),
        ({"k": "geoboard", "size": 8, "shapes": [[[0, 0], [7, 0], [7, 6], [0, 6]]], "show": ["area", "perimeter"]}, {"k": "perimeter", "sides": [7, 6, 7, 6], "show": "perimeter", "units": "cm"}),
        ({"k": "geoboard", "size": 7, "shapes": [[[0, 0], [6, 0], [6, 5], [0, 5]]], "show": ["area", "perimeter"]}, {"k": "perimeter", "sides": [6, 5, 6, 5], "show": "perimeter", "units": "cm"}),
    ],
    "exit": [
        ({"k": "geoboard", "size": 9, "shapes": [[[0, 0], [8, 0], [8, 6], [0, 6]]], "show": ["area", "perimeter"]}, {"k": "perimeter", "sides": [8, 6, 8, 6], "show": "perimeter", "units": "cm"}),
        ({"k": "grid", "cols": 8, "rows": 6}, {"k": "perimeter", "sides": [8, 6, 8, 6], "show": "perimeter", "units": "cm"}),
    ],
})
