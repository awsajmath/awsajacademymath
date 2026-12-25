"""Grade 4 · Perimeter of rectilinear shapes.
Sources: WRM Y5 Spring Block 4 (Perimeter and area) Step 2 teaching slides, worksheet, answers, TA pre-teach and its
Guide D teaching guide (Curriculum Hub). A rectilinear shape has straight sides and right angles. Its perimeter is the
total of ALL its sides: mark each side as you count it. Unknown sides come from the sides opposite them: the two shorter
sides together are as long as the long side across from them (find the part: subtract). Simplified for Grade 4
(SPED / ELL). Test formats practised: 4-option multiple choice, True / False with "Explain", area AND perimeter of a
labeled rectangle (CCSS 4.MD.A.3 test item), 2-step problems with their own working grid (multistep=True).
Year build yb58."""
from defs._yb58 import (N, attach, finish_warm, guide, gd, big, fr, frs, TF, wq, Wm, calc, mc, rect, poly, gridshape,
                        bar_parts, red, choices)
from defs._yb48 import angles_row

G = lambda c, r: {"k": "grid", "cols": c, "rows": r}
BAR = lambda whole, part: {"k": "barmodel", "mode": "partwhole", "whole": whole, "parts": [part, "?"]}


def lab(pts, labels="auto", unit="cm", sc=50, fs=36):
    """a labeled rectilinear shape; letters a and b are the unknown sides (red)."""
    return red(poly(pts, labels, unit, sc, fs, right=True), "a", "b")


S1 = [(0, 0), (2, 0), (2, 4), (5, 4), (5, 6), (0, 6)]                     # 2, 4, 3, 2, 5, 6 = 22
S2 = [(0, 0), (4, 0), (4, 3), (10, 3), (10, 8), (0, 8)]                   # 4, a=3, b=6, 5, 10, 8 = 36
S3 = [(0, 0), (9, 0), (9, 6), (5, 6), (5, 3), (0, 3)]                     # 9, 6, a=4, b=3, 5, 3 = 30
W1 = [(0, 0), (6, 0), (6, 2), (4, 2), (4, 5), (2, 5), (2, 2), (0, 2)]     # T: 6, 2, 2, 3, 2, 3, 2, 2 = 22
W2 = [(0, 0), (9, 0), (9, 6), (4, 6), (4, 2), (0, 2)]                     # 9, 6, a=5, 4, 4, 2
W3 = [(0, 0), (7, 0), (7, 6), (3, 6), (3, 2), (0, 2)]                     # 7, 6, (4), (4), 3, 2 = 26
W4 = [(0, 0), (5, 0), (5, 7), (2, 7), (2, 3), (0, 3)]                     # 5, 7, 3, 4, 2, 3 = 24
Y1 = [(0, 0), (4, 0), (4, 1), (5, 1), (5, 4), (0, 4)]                     # 4, 1, 1, 3, 5, 4 = 18
Y2 = [(0, 0), (6, 0), (6, 2), (3, 2), (3, 6), (0, 6)]                     # 6, 2, 3, 4, 3, 6 = 24
Y3 = [(0, 0), (3, 0), (3, 4), (7, 4), (7, 7), (0, 7)]                     # 3, a=4, 4, 3, 7, 7
Y4 = [(0, 0), (5, 0), (5, 3), (9, 3), (9, 8), (0, 8)]                     # 5, a=3, b=4, 5, 9, 8 = 34
Y5 = [(0, 0), (3, 0), (3, 4), (7, 4), (7, 0), (10, 0), (10, 7), (0, 7)]   # U: 3, 4, a=4, 4, 3, 7, 10, 7 = 42
Y6 = [(0, 0), (6, 0), (6, 3), (2, 3), (2, 6), (0, 6)]                     # 6, 3, 4, 3, 2, 6 = 24
Y8 = [(0, 0), (4, 0), (4, 1), (6, 1), (6, 4), (0, 4)]                     # 4, 1, 2, 3, 6, 4 = 20
E1 = [(0, 0), (4, 0), (4, 5), (7, 5), (7, 8), (0, 8)]                     # 4, 5, 3, 3, 7, 8 = 30
E2 = [(0, 0), (10, 0), (10, 4), (3, 4), (3, 7), (0, 7)]                   # 10, 4, a=7, 3, 3, 7


def two_rects():
    from defs._yb48 import raw_row
    return raw_row([lab(Y8, sc=40, fs=32), lab([(0, 0), (6, 0), (6, 4), (0, 4)], [6, 4, None, None], sc=40, fs=32)])


WARM4 = [
    calc("8 × 7 =", "56", "Multiplication facts", "fluency"),
    Wm(wq("Round 6,250 to the nearest 1,000.") + big("{B}"), "6,000",
       "Round 6,250 to the nearest 1,000.", "Rounding", "last week"),   # off-grade audit 27 Nov: was a translation with coordinates (5.G.A.1, 8.G.A.1)
    Wm(wq("Circle the obtuse angle.", angles_row([40, 90, 130], R=80)), "C", "Which angle is obtuse: A, B or C?", "Classify angles", "last month"),
    Wm(wq("Circle the greater fraction.") + choices(["3/8", "5/8"]), "5/8", "Which is greater: 3/8 or 5/8?", "Compare fractions", "earlier grade"),
]

L = dict(
    id="G4_Perimeter_of_rectilinear_shapes", warm_h=30, check_h=46,
    tools=["grid", "barmodel", "shapes2d"],
    grade="Grade 4",
    title="Perimeter of rectilinear shapes",
    ican="I can find the perimeter of a rectilinear shape, and find the sides I am not given.",
    ccss="3.MD.D.8",
    wrm="WRM Year 5 · Spring Block 4 · Step 2",
    prereq=[
        dict(q=wq("Find the perimeter.", rect(6, 4)) + big("{B} cm"), a="20 cm", slide="A rectangle is 6 cm by 4 cm. Find the perimeter."),
        dict(q=wq("Find the missing part.", bar_parts("17", ["9", "?"], w=420, blank=1)) + big("? = {B}"), a="8",
             slide="17 is 9 and ___"),
        calc("5 + 2 + 3 + 4 + 8 + 6 =", "28", "Add", "check"),
    ],
    intro=dict(
        vocab=[("rectilinear shape", "a shape with straight sides and only right angles"), ("perimeter", "the distance all the way around a shape"),
               ("unknown side", "a side with no number: we work it out")],
        svg=lab(S2, [4, "a", "b", 5, 10, 8]),
        rule="Find the unknown sides first. Then add every side once. Mark each side as you add it.",
        stem="The 2 short sides make the long side, so a = ___ − ___ = ___. The perimeter is ___ cm.",
    ),
    ido=[
        dict(prompt="Find the perimeter. 1 square = 1 cm.", svg=gridshape(S1, 46),
             work=frs("The shape has {B} sides.", "Perimeter = {B} cm"), a="6 sides; 2 + 4 + 3 + 2 + 5 + 6 = 22 cm",
             notes="Count each side in squares. Start at the top left corner. Mark each side as you count it."),
        dict(prompt="Find a and b. Write them on the shape. Then find the perimeter.", svg=lab(S2, [4, "a", "b", 5, 10, 8]),
             work=fr("Perimeter = {B} cm"), a="a = 8 − 5 = 3 cm; b = 10 − 4 = 6 cm; 36 cm",
             notes="a and 5 make the left side, 8: a = 8 − 5 = 3. 4 and b make the bottom, 10: b = 10 − 4 = 6. Then add all 6 sides: 36 cm.",
             multistep=True),
        dict(prompt="Find a and b. Write them on the shape. Then find the perimeter.", svg=lab(S3, [9, 6, "a", "b", 5, 3]),
             work=fr("Perimeter = {B} cm"), a="a = 9 − 5 = 4 cm; b = 6 − 3 = 3 cm; 30 cm",
             notes="a and 5 make the top, 9: a = 4. b and 3 make the right side, 6: b = 3. 9 + 6 + 4 + 3 + 5 + 3 = 30 cm.",
             multistep=True),
    ],
    wedo=[
        dict(prompt="Find the perimeter. 1 square = 1 cm.", svg=gridshape(W1, 44), work=fr("Perimeter = {B} cm"), a="22 cm"),
        dict(prompt="Find a.", svg=lab(W2, [9, 6, "a", None, 4, 2]), work=fr("a = {B} cm"), a="a = 9 − 4 = 5 cm"),
        dict(prompt="Jassim adds 7 + 6 + 3 + 2 = 18. Jassim says: “The perimeter is 18 cm.” Circle True or False.",
             svg=lab(W3, [7, 6, None, None, 3, 2]), work=TF + fr("Perimeter = {B} cm"), a="False. Jassim left out 2 sides of 4 cm: 26 cm."),
        dict(prompt="Circle the perimeter.", svg=lab(W4), work=mc(["12 cm", "20 cm", "24 cm", "27 cm"]), a="c) 24 cm"),
    ],
    youdo=[
        dict(stars=1, prompt="Find the perimeter. 1 square = 1 cm.", svg=gridshape(Y1, 46), work=fr("Perimeter = {B} cm"), a="18 cm"),
        dict(stars=1, prompt="Find the perimeter.", svg=lab(Y2, unit="m"), work=fr("Perimeter = {B} m"), a="24 m"),
        dict(stars=1, prompt="Find a.", svg=lab(Y3, [3, "a", 4, 3, 7, 7]), work=fr("a = {B} cm"), a="a = 7 − 3 = 4 cm"),
        dict(stars=2, prompt="Find a and b. Write them on the shape. Then find the perimeter.", svg=lab(Y4, [5, "a", "b", 5, 9, 8]),
             work=fr("Perimeter = {B} cm"), a="a = 3 cm, b = 4 cm; 34 cm", multistep=True),
        dict(stars=2, prompt="Find a. Write it on the shape. Then find the perimeter.", svg=lab(Y5, [3, 4, "a", 4, 3, 7, 10, 7], unit="m", sc=44),
             work=fr("Perimeter = {B} m"), a="a = 10 − 3 − 3 = 4 m; 42 m", multistep=True),
        dict(stars=2, prompt="Which sum gives the perimeter? Circle it.", svg=lab(Y6),
             work=mc(["6 + 6", "6 + 3 + 4 + 3 + 2 + 6", "6 + 3 + 2 + 6", "6 × 6"]), a="b) 6 + 3 + 4 + 3 + 2 + 6 = 24 cm"),
        dict(stars=3, prompt="1. Find the area. 2. Find the perimeter.", svg=rect(9, 3),
             work=frs("Area = {B} square cm", "Perimeter = {B} cm"), a="Area 27 square cm; perimeter 24 cm", multistep=True),
        dict(stars=3, prompt="Asma says: “A and B have the same perimeter.” Circle True or False. Explain.", svg=two_rects(),
             work=frs("A: {B} cm&nbsp;&nbsp; B: {B} cm") + TF, a="True. A: 4 + 1 + 2 + 3 + 6 + 4 = 20 cm. B: 6 + 4 + 6 + 4 = 20 cm.",
             multistep=True),
    ],
    exit=[
        dict(wide=True, prompt="Find the perimeter.", svg=lab(E1, sc=36, fs=32), work=fr("Perimeter = {B} cm"), a="30 cm"),
        dict(wide=True, prompt="Find a.", svg=lab(E2, [10, 4, "a", 3, 3, 7], sc=36, fs=32), work=fr("a = {B} cm"), a="a = 10 − 3 = 7 cm"),
    ],
)
L["student_intro"] = "In this lesson we will find the perimeter of rectilinear shapes. We find the unknown sides first."
finish_warm(L, WARM4, "Give a multiplication chart for box 1, a number line from 6,000 to 7,000 for box 2, a paper right angle for box 3 and a fraction bar for box 4.")

L["guide_src"] = "Guide D · WRM Y5 · Spring · Block 4 · Step 2 · Perimeter of rectilinear shapes"
L["guide_url"] = "https://drive.google.com/file/d/1fgCtyl2mE5HGpmKeCiLNFL7rk2GgMPnn/view"
L["guide"] = guide(
    one="The perimeter of a rectilinear shape is the total of every side; unknown sides come from the opposite sides: “The 2 short sides make the long side.”",
    dnm="mark each side as you count it, and find every unknown side before adding. Leaving out an unlabeled side is the biggest error.",
    model="A labeled L shape; the 2 short sides lined up under the long side, a bar model to find the part, then a tick mark on each side as it is added.",
    avoid="Mixing in area (only the last ★★★ item asks for area, and says so); adding only the labeled numbers.",
    strands=["multiplication facts (fluency)", "rounding (last week)", "classify angles (last month)", "compare fractions (earlier grade)"],
    checks=["Perimeter of a 6 cm by 4 cm rectangle: 20 cm.", "17 = 9 + ?: 8.", "Adds 6 lengths: 28."],
    gate="if finding a missing part (17 = 9 + ?) is not secure, students cannot find unknown sides. Model it with a bar model first.",
    vocab=[("rectilinear shape", "a shape with straight sides and only right angles"), ("perimeter", "the distance all the way around a shape"),
           ("unknown side", "a side with no number: we work it out")],
    words=["“Mark each side as you count it. How do you know you have them all?”", "“Which 2 short sides make this long side?”",
           "“Add or subtract to find the unknown side?”"],
    routine="Count the sides, find each unknown side (long side − short side), mark and add every side, check the count, write the unit.",
    route=["Recap: the perimeter of a rectangle; add many lengths.", "On a grid: count each side, mark it.",
           "Show: the 2 short sides line up under the long side.", "Find a and b by subtracting, then add all 6 sides.",
           "Practice: one unknown side, then two.", "Then reasoning: are all sides included? Same perimeter?"],
    ido_watch=["<b>Adds only the labeled sides:</b> “Count the sides. Count the numbers in your sum.”",
               "<b>Adds to find a:</b> “Is a bigger or smaller than the long side? So subtract.”"],
    talk="Partner A points to the 2 short sides and the long side; partner B says the subtraction and the answer.",
    wedo_watch=["<b>Agrees with Jassim:</b> “The shape has 6 sides. Jassim added 4 numbers.”", "<b>Circles 27 cm:</b> “That counts squares inside. Perimeter goes around.”"],
    stuck="Give the shape on grid paper; color the 2 short sides and the long side the same color; use a bar model.",
    indep="Check every student's first ★ problem within 2 minutes. Read each problem aloud. The 2-step problems have a grid to work on.",
    skip="Protect: one unknown side, then add every side. Leave the area and perimeter item and the find-the-mistake item until it is secure.",
    exits=["30 cm.", "a = 7 cm."],
    show="Show the L shape with a and b. “Which 2 sides make the long side? How do you know you added every side?”",
    stems="“The 2 short sides make the long side, so a = ___ − ___ = ___.” “The shape has ___ sides, so I add ___ lengths.” “The perimeter is ___ cm.”",
    support="Grid paper, colored pencils to mark sides, a bar model strip, shapes cut from card.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: rectilinear shape, perimeter, unknown side.",
                      point="The 2 short sides line up under the long side, so they add to it: the unknown side is the long side minus the short side.",
                      ell="Trace the shape. Point to a right angle. Students echo “unknown side”. Gesture: 2 short hands make 1 long hand.",
                      student="“The 2 short sides make the long side, so a = 8 − 5 = 3.” Rehearse: choral, partner, on your own.",
                      tier2="Cut the shape from grid paper. Lay the 2 short sides along the long side to see they match.",
                      watch="Students who add the unknown side's neighbors. Response: “Which sides are across from it?”")

NOTES = {
    "prereq": [
        N("In this problem we find a rectangle's perimeter.", "Opposite sides are equal: 6 + 4 + 6 + 4 = 20 cm.", ["Label all 4 sides.", "Add: 20 cm."],
          "Frame: “The perimeter is 20 cm.”", "Write the 2 missing labels first.", "Writing 10. Response: “That is half way around.”", tools=[G(6, 4)]),
        N("In this problem we find a missing part.", "The whole is 17 and one part is 9, so the other part is 17 − 9 = 8.",
          ["Find the whole: 17.", "Find the part: 9.", "Subtract: 8."], "Frame: “17 − 9 = 8.”", "Count on from 9 to 17 on a number line.",
          "Adding: 26. Response: “Is the part bigger than the whole?”", tools=[BAR(17, 9)]),
        N("In this problem we add 6 numbers.", "Add in pairs: 5 + 2 = 7, 3 + 4 = 7, 8 + 6 = 14; 7 + 7 + 14 = 28.",
          ["Add 2 at a time.", "Check off each number.", "Write 28."], "Frame: “The total is 28.”", "Use a number line for each jump.",
          "Missing a number. Response: “Check off each number as you add it.”", tools=[{"k": "numberline", "from": 0, "to": 30, "step": 1, "labels": [0, 5, 7, 10, 14, 20, 28, 30], "jumps": [[0, 7, "5 + 2"], [7, 14, "3 + 4"], [14, 28, "8 + 6"]]}]),
    ],
    "ido": [
        N("In this problem we find a perimeter on a grid.", "Each square edge is 1 cm, so the sides are 2, 4, 3, 2, 5, 6: 22 cm.",
          ["Count the sides: 6.", "Count each side in squares.", "Mark and add: 22 cm."], "Frame: “The shape has 6 sides. The perimeter is 22 cm.”",
          "Trace with a finger; say each length.", "Counting squares inside. Response: “Perimeter goes around the edge.”",
          say="“Start at a corner. Mark each side as you count it.”", tools=[G(6, 7)]),
        N("In this problem 2 sides have no number.", "The 2 short sides line up with the long side across from them, so a = 8 − 5 = 3 and b = 10 − 4 = 6.",
          ["Find a: 8 − 5 = 3.", "Find b: 10 − 4 = 6.", "Add all 6 sides: 36 cm."], "Frame: “a and 5 make 8, so a = 3.”",
          "Color a and 5 the same as the long side 8.", "Adding 8 + 5. Response: “a is part of 8. Part = whole − part.”",
          student="“The 2 short sides make the long side.”", tools=[BAR(8, 5), G(10, 8)]),
        N("In this problem we find a and b again.", "Top: a + 5 = 9, so a = 4. Right: b + 3 = 6, so b = 3. Perimeter 30 cm.",
          ["Find a: 9 − 5 = 4.", "Find b: 6 − 3 = 3.", "Add all 6 sides: 30 cm."], "Frame: “a = ___ − ___ = ___.”",
          "Use a bar model for each unknown side.", "Using the wrong long side. Response: “Which side is across from a?”", tools=[BAR(9, 5), G(9, 6)]),
    ],
    "wedo": [
        N("In this problem we count on a grid.", "The T shape has 8 sides: 6, 2, 2, 3, 2, 3, 2, 2 = 22 cm.", ["Count the sides: 8.", "Mark and add: 22 cm."],
          "Frame: “The shape has 8 sides.”", "Number the sides 1 to 8.", "Writing 18. Response: “Did you count all 8 sides?”", tools=[G(6, 5)]),
        N("In this problem we find one unknown side.", "a and 4 make the top, 9, so a = 9 − 4 = 5.", ["Find the long side: 9.", "Find the short side: 4.", "Subtract: 5."],
          "Frame: “a and 4 make 9, so a = 5.”", "Bar model: 9 split into 4 and a.", "Writing 13. Response: “a is shorter than 9.”", tools=[BAR(9, 4)]),
        N("In this problem we check Jassim's sum.", "Jassim added only the labeled sides. The 2 unknown sides are 7 − 3 = 4 and 6 − 2 = 4, so the perimeter is 26 cm.",
          ["Count the sides: 6.", "Find the 2 unknown sides: 4 and 4.", "Add all 6: 26 cm. Circle False."], "Frame: “Jassim left out 2 sides.”",
          "Check Jassim's numbers on the shape.", "Circling True. Response: “Count Jassim's numbers: 4. Count the sides: 6.”", tools=[G(7, 6)]),
        N("In this problem we choose the perimeter.", "5 + 7 + 3 + 4 + 2 + 3 = 24 cm.", ["Add all 6 sides.", "Circle c)."],
          "Frame: “The perimeter is 24 cm.”", "Mark each side.", "Circling 27 cm (the squares inside). Response: “Perimeter goes around.”", tools=[G(5, 7)]),
    ],
    "youdo": [
        N("In this problem we count on a grid.", "4 + 1 + 1 + 3 + 5 + 4 = 18 cm.", ["Count each side in squares.", "Mark and add: 18 cm."],
          "Frame: “The perimeter is 18 cm.”", "Number the sides.", "Missing a 1 cm side. Response: “Count the short sides.”",
          tell="“Count the edge, not the squares inside.”", tools=[G(5, 4)]),
        N("In this problem the unit is meters.", "6 + 2 + 3 + 4 + 3 + 6 = 24 m.", ["Count the sides: 6.", "Mark and add: 24 m."],
          "Frame: “The perimeter is 24 m.”", "Check off each side.", "Writing cm. Response: “Check the unit.”",
          tell="“Write m, not cm.”", tools=[G(6, 6)]),
        N("In this problem we find one unknown side.", "a and 3 make the right-hand long side, 7, so a = 7 − 3 = 4.", ["Find the long side: 7.", "Subtract the short side: 3.", "a = 4."],
          "Frame: “a and 3 make 7, so a = 4.”", "Bar model: 7 split into 3 and a.", "Writing 10. Response: “a is part of 7.”",
          tell="“Find the long side across from a.”", tools=[BAR(7, 3)]),
        N("In this problem we find 2 sides, then the perimeter.", "a = 8 − 5 = 3, b = 9 − 5 = 4; 5 + 3 + 4 + 5 + 9 + 8 = 34 cm.",
          ["Find a.", "Find b.", "Add all 6 sides on the grid."], "Frame: “a = ___, b = ___, the perimeter is ___ cm.”",
          "Write a and b on the shape before adding.", "Adding only 4 numbers. Response: “6 sides, 6 numbers.”",
          tell="“Find a and b first. Then add every side.”", tools=[BAR(8, 5), BAR(9, 5)]),
        N("In this problem the shape has 8 sides.", "The 3 bottom parts make the top, 10: a = 10 − 3 − 3 = 4 m; perimeter 42 m.",
          ["Find a: 10 − 3 − 3 = 4.", "Count the sides: 8.", "Add all 8: 42 m."], "Frame: “3 and a and 3 make 10.”",
          "Cover the shape and show 1 side at a time.", "a = 7. Response: “Take away both 3s.”",
          tell="“The bottom has 3 parts. They make the top.”", tools=[BAR(10, 6), G(10, 7)]),
        N("In this problem we choose the right sum.", "The perimeter needs all 6 sides: 6 + 3 + 4 + 3 + 2 + 6 = 24 cm.",
          ["Count the sides: 6.", "Find the sum with 6 numbers.", "Circle b)."], "Frame: “The sum has 6 numbers, so it is b.”",
          "Cross out sums with too few numbers.", "Circling d). Response: “× gives area squares, not the way around.”",
          tell="“Count the numbers in each sum.”", tools=[G(6, 6)]),
        N("In this problem we find area and perimeter.", "Area counts squares inside: 9 × 3 = 27 square cm. Perimeter goes around: 9 + 3 + 9 + 3 = 24 cm.",
          ["Area: 9 × 3 = 27.", "Perimeter: 9 + 3 + 9 + 3 = 24.", "Write the units."], "Frame: “Area is inside. Perimeter is around.”",
          "Draw the rectangle on grid paper; shade inside, trace around.", "Swapping the two. Response: “Which one counts squares?”",
          tell="“Area: square cm. Perimeter: cm.”", reveals="Separates area and perimeter (CCSS assessment item). Skip if overloaded.", tools=[G(9, 3)]),
        N("In this problem we test Asma's idea.", "A has a corner cut out, but the 2 cut sides move out to match: both are 20 cm.",
          ["Find A: 20 cm.", "Find B: 20 cm.", "Circle True. Explain: both are 20 cm."], "Frame: “A is ___ cm. B is ___ cm. So Asma is ___.”",
          "Do one shape at a time; cover the other.", "Saying A is smaller. Response: “Work them out, then compare.”",
          tell="“Find both. Then decide.”", reveals="Reasons about perimeter, not looks. Skip if overloaded.", tools=[G(6, 4)]),
    ],
    "exit": [
        N("In this problem we find a perimeter.", "4 + 5 + 3 + 3 + 7 + 8 = 30 cm.", ["Count the sides.", "Add each once."],
          "Read the question aloud.", "Read aloud; no prompting.", "Writing 27 (missed a side). Note it.", reveals="Adds every side once.", tools=[G(7, 8)]),
        N("In this problem we find a.", "a and 3 make 10, so a = 7.", ["Find the long side.", "Subtract."],
          "Read the question aloud.", "Read aloud.", "Writing 13. Note it.", tools=[BAR(10, 3)], reveals="Uses “the short sides make the long side”."),
    ],
}


# ---- 26 Nov (QA qw7): Visual / concrete support card on every problem; warm-up wording and tools (pre-loaded)
def S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def GS(pts):
    """grid paper big enough for the shape (1 square = 1 unit)."""
    return G(max(x for x, y in pts) + 1, max(y for x, y in pts) + 1)


SUP = {
    "prereq": [
        S(["Make a 6 by 4 rectangle with cm cubes or on a geoboard.", "Walk a finger around the edge. Count each cm: 20."], ["Draw it on grid paper.", "Write 6, 4, 6, 4 on the sides. Add."],
          "“Opposite sides are equal. Go all the way around.”", [G(6, 4)]),
        S(["Make a train of 17 cubes.", "Break off 9. Count what is left: 8."], ["Bar model: 17 on top, 9 and ? below.", "17 − 9 = 8."],
          "“The whole is 17. One part is 9. The other part is 17 − 9.”", [BAR(17, 9)]),
        S(["Write each number on a card.", "Pair cards that are easy to add: 5 + 2, 3 + 4, 8 + 6.", "Add the pairs: 7 + 7 + 14 = 28."], ["Number line: jump 7, then 7, then 14."],
          "“Check off each number as you add it.”", [{"k": "numberline", "from": 0, "to": 30, "step": 1, "labels": [0, 7, 14, 28, 30], "jumps": [[0, 7, "7"], [7, 14, "7"], [14, 28, "14"]]}]),
    ],
    "ido": [
        S(["Make the shape with string round pegs on a geoboard.", "Lay cm cubes along each side and count: 2, 4, 3, 2, 5, 6.", "Add: 22 cm."],
          ["Copy the shape on grid paper.", "Number the sides 1 to 6. Write each length."], "“Each square edge is 1 cm. Count the edge, not the squares inside.”", [GS(S1)]),
        S(["Cut the shape from grid paper (10 by 8).", "Lay a strip 5 long under the left side 8: the gap a is 3.", "Lay a strip 4 long on the bottom 10: the gap b is 6."],
          ["Bar model: 8 split into 5 and a.", "Bar model: 10 split into 4 and b.", "Then check all 6 sides as you add: 36 cm."], "“The 2 short sides make the long side.”",
          [BAR(8, 5), BAR(10, 4), GS(S2)]),
        S(["Cut the shape from grid paper (9 by 6).", "Lay a strip 5 long under the top 9: the gap a is 4.", "Lay a strip 3 long on the right side 6: the gap b is 3."],
          ["Bar model: 9 split into 5 and a; 6 split into 3 and b.", "Check all 6 sides as you add: 30 cm."], "“Which long side is across from a?”",
          [BAR(9, 5), BAR(6, 3), GS(S3)]),
    ],
    "wedo": [
        S(["Make the T shape with cubes on a grid.", "Put a counter on each side as you count it: 8 sides.", "Add: 22 cm."], ["Copy it on grid paper. Number the 8 sides."],
          "“Count the sides first: 8 sides, 8 numbers.”", [GS(W1)]),
        S(["Make a 9 cube train for the top.", "Break off 4 for the short side.", "Count what is left: a = 5."], ["Bar model: 9 split into 4 and a."],
          "“a and 4 make 9.”", [BAR(9, 4), GS(W2)]),
        S(["Cut the shape from grid paper (7 by 6).", "Put a counter on each of Jassim's 4 sides.", "2 sides have no counter: 4 cm and 4 cm."],
          ["Check Jassim's numbers on the shape.", "Find the 2 missing sides: 7 − 3 = 4 and 6 − 2 = 4.", "18 + 4 + 4 = 26 cm."], "“6 sides need 6 numbers.”",
          [GS(W3), BAR(7, 3)]),
        S(["Copy the shape on grid paper (5 by 7).", "Walk around it, counting each cm: 24."], ["Write all 6 sides: 5, 7, 3, 4, 2, 3.", "Add: 24 cm."],
          "“Perimeter goes around. 27 counts the squares inside.”", [GS(W4)]),
    ],
    "youdo": [
        S(["Copy the shape with cubes.", "Walk a finger around the edge, counting each square edge: 18."], ["Number the sides 1 to 6 and write each length."],
          "“Count the short 1 cm sides too.”", [GS(Y1)]),
        S(["Make the shape with string on a geoboard (1 peg gap = 1 m).", "Count each side: 6, 2, 3, 4, 3, 6."], ["Check off each side as you add: 24 m."],
          "“The unit is meters.”", [GS(Y2)]),
        S(["Make a 7 cube train for the long side.", "Break off 3.", "Count what is left: a = 4."], ["Bar model: 7 split into 3 and a."],
          "“a and 3 make 7.”", [BAR(7, 3), GS(Y3)]),
        S(["Cut the shape from grid paper (9 by 8).", "Lay strips on the 2 long sides to find the gaps: a = 3, b = 4."],
          ["Bar models: 8 split into 5 and a; 9 split into 5 and b.", "Check all 6 sides: 34 cm."], "“Find a and b first. Then add every side.”",
          [BAR(8, 5), BAR(9, 5), GS(Y4)]),
        S(["Make a 10 cube train for the top.", "Break off 3 and 3 for the 2 bottom parts.", "Count what is left: a = 4."],
          ["Bar model: 10 split into 3, a and 3.", "Number the 8 sides. Add: 42 m."], "“The 3 bottom parts make the top.”",
          [{"k": "barmodel", "mode": "partwhole", "whole": 10, "parts": [3, "?", 3], "answer": 4}, GS(Y5)]),
        S(["Copy the shape on grid paper.", "Put a counter on each side: 6 counters.", "Find the sum with 6 numbers."], ["Number the sides. Match each number in sum b) to a side."],
          "“The sum needs one number for every side.”", [GS(Y6)]),
        S(["Make a 9 by 3 rectangle with cm squares.", "Count the squares inside: 27 (area).", "Walk around the edge: 24 cm (perimeter)."],
          ["Shade the inside on grid paper: 9 × 3 = 27.", "Trace the edge in a color: 9 + 3 + 9 + 3 = 24."], "“Area is the inside. Perimeter is the way around.”",
          [G(9, 3), {"k": "array", "rows": 3, "cols": 9, "showTotal": True}]),
        S(["Cut shape A and rectangle B from grid paper.", "Lay string around each and compare the lengths: the same."],
          ["Find A: 4 + 1 + 2 + 3 + 6 + 4 = 20.", "Find B: 6 + 4 + 6 + 4 = 20."], "“The cut corner moves the sides in, not away. Both are 20 cm.”",
          [GS(Y8), G(6, 4)]),
    ],
    "exit": [
        S(["Copy the shape on grid paper.", "Walk around it, checking off each side: 4, 5, 3, 3, 7, 8."], ["Add the 6 sides: 30 cm."],
          "“Every side once.”", [GS(E1)]),
        S(["Make a 10 cube train for the top.", "Break off 3.", "Count what is left: a = 7."], ["Bar model: 10 split into 3 and a."],
          "“a and 3 make 10.”", [BAR(10, 3), GS(E2)]),
    ],
}
for _sec, _l in SUP.items():
    for _d, _s in zip(NOTES[_sec], _l): _d["support"] = _s
attach(L, NOTES)

L["warm4_guides"] = [
    gd(intro="In this box we multiply 8 × 7.", steps=["Find column 8 on the chart.", "Go down to row 7.", "Write 56."],
       point="8 × 7 is 8 groups of 7. Double 4 × 7: 28 + 28 = 56.", ell="Frame: “8 times 7 is 56.”",
       tier2="Count on in 7s from 35 (5 × 7): 42, 49, 56.", watch="Writing 54 or 48. Response: “Check: 8 groups of 7.”",
       tools=[{"k": "multchart", "col": 8, "hit": [7, 8]}, {"k": "array", "rows": 8, "cols": 7, "showTotal": True}],
       support=S(["Make 8 rows of 7 counters.", "Count 4 rows: 28. 4 more rows: 28. Total 56."], ["Draw an 8 by 7 array. Split after 4 rows: 28 + 28."],
                 "“8 sevens is double 4 sevens.”", [{"k": "array", "rows": 8, "cols": 7, "split": 4, "showTotal": True}])),
    gd(intro="In this box we round 6,250 to the nearest 1,000.", steps=["6,250 is between 6,000 and 7,000.", "Halfway is 6,500. 6,250 is before halfway.", "Write 6,000."],
       point="Nearest 1,000: look at the hundreds digit. 2 is less than 5, so round down.", ell="Frame: “6,250 is nearer ___.”",
       tier2="Use a number line from 6,000 to 7,000.", watch="Writing 7,000 or 6,300. Response: “Is 6,250 past 6,500?”",
       tools=[{"k": "numberline", "from": 6000, "to": 7000, "step": 100, "labels": [6000, 6500, 7000], "marks": [6250]}],
       support=S(["Make a floor line from 6,000 to 7,000. Stand on 6,250.", "Walk to the nearer end: 6,000."], ["Draw the line. Mark halfway, 6,500."],
                 "“6,250 is before halfway, so 6,000.”", [{"k": "numberline", "from": 6000, "to": 7000, "step": 100, "labels": [6000, 6500, 7000], "marks": [6250]}])),
    gd(intro="In this box we find the obtuse angle.", steps=["Compare each angle with a right angle.", "A is smaller, B is a right angle.", "C is bigger: circle C."],
       point="An obtuse angle is bigger than a right angle and smaller than a straight line.", ell="Frame: “C is obtuse. It is bigger than a right angle.”",
       tier2="Hold a paper right angle (a folded corner) on each angle.", watch="Circling B. Response: “B is exactly a right angle.”",
       tools=[{"k": "angle", "deg": 130}],
       support=S(["Fold a paper corner: a right angle.", "Put it on each angle. C opens wider."], ["Draw a right angle next to C. C is wider."],
                 "“Obtuse: more than a right angle.”", [{"k": "angle", "deg": 130}, {"k": "angle", "deg": 90}])),
    gd(intro="In this box we compare 3 eighths and 5 eighths.", steps=["The parts are the same size: eighths.", "5 parts is more than 3 parts.", "Circle 5 eighths."],
       point="Same denominator means same-size parts, so the fraction with more parts is greater.", ell="Frame: “5 eighths is greater than 3 eighths.”",
       tier2="Shade both on fraction strips and compare.", watch="Circling 3 eighths. Response: “Count the shaded parts.”",
       tools=[{"k": "fractionbar", "den": 8, "shaded": 5}],
       support=S(["Lay 3 eighth strips and 5 eighth strips in 2 rows.", "The 5 eighths row is longer."], ["Draw 2 bars in 8 parts. Shade 3 and 5."],
                 "“Same-size parts: more parts is greater.”", [{"k": "fractionbar", "den": 8, "shaded": 3}, {"k": "fractionbar", "den": 8, "shaded": 5}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g


# ---- best tools (BESTTOOLS.md, Tim 27 Nov): 2-3 ranked tools per problem, pre-loaded; support card concrete/visual tools ----
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "col": 8, "hit": [7, 8]}, {"k": "array", "rows": 8, "cols": 7, "showTotal": True}, {"k": "countingstick", "step": 8}],
        [{"k": "numberline", "from": 6000, "to": 7000, "step": 100, "labels": [6000, 6500, 7000], "marks": [6250]}, {"k": "pvchart", "digits": 6250}],
        [{"k": "angle", "deg": 130}, {"k": "protractor", "deg": 130}, {"k": "turns", "start": "up", "turn": "quarter", "dir": "clockwise"}],
        [{"k": "fractionbar", "den": 8, "shaded": 5}, {"k": "numberline", "from": 0, "to": 1, "den": 8, "labels": "ends", "marks": [{"at": "5/8"}]}, {"k": "fractionstrips", "dens": [1, 8], "shade": {"8": 5}}],
    ],
    "prereq": [
        [{"k": "grid", "cols": 6, "rows": 4}, {"k": "array", "rows": 4, "cols": 6, "showTotal": True}, {"k": "areatiles", "cols": 6, "rows": 4}],
        [{"k": "barmodel", "mode": "partwhole", "whole": 17, "parts": [9, "?"]}, {"k": "barbuilder", "story": "Find the missing part.  ? =", "target": {"mode": "partwhole", "whole": 17, "parts": [9, "?"]}}],
        [{"k": "numberline", "from": 0, "to": 30, "step": 1, "labels": [0, 5, 7, 10, 14, 20, 28, 30], "jumps": [[0, 7, "5 + 2"], [7, 14, "3 + 4"], [14, 28, "8 + 6"]]}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [5, 2], "answer": 7}, {"k": "pvchart", "digits": "5"}],
    ],
    "ido": [
        [{"k": "grid", "cols": 6, "rows": 7}, {"k": "array", "rows": 7, "cols": 6, "showTotal": True}, {"k": "areatiles", "cols": 6, "rows": 7}],
        [{"k": "barmodel", "mode": "partwhole", "whole": 8, "parts": [5, "?"]}, {"k": "grid", "cols": 10, "rows": 8}, {"k": "array", "rows": 8, "cols": 10, "showTotal": True}],
        [{"k": "barmodel", "mode": "partwhole", "whole": 9, "parts": [5, "?"]}, {"k": "grid", "cols": 9, "rows": 6}, {"k": "array", "rows": 6, "cols": 9, "showTotal": True}],
    ],
    "wedo": [
        [{"k": "grid", "cols": 6, "rows": 5}, {"k": "array", "rows": 5, "cols": 6, "showTotal": True}, {"k": "areatiles", "cols": 6, "rows": 5}],
        [{"k": "barmodel", "mode": "partwhole", "whole": 9, "parts": [4, "?"]}, {"k": "grid", "cols": 10, "rows": 7}, {"k": "array", "rows": 7, "cols": 10, "showTotal": True}],
        [{"k": "grid", "cols": 7, "rows": 6}, {"k": "array", "rows": 6, "cols": 7, "showTotal": True}, {"k": "barmodel", "mode": "partwhole", "whole": 7, "parts": [3, "?"]}],
        [{"k": "grid", "cols": 5, "rows": 7}, {"k": "array", "rows": 7, "cols": 5, "showTotal": True}, {"k": "areatiles", "cols": 5, "rows": 7}],
    ],
    "youdo": [
        [{"k": "grid", "cols": 5, "rows": 4}, {"k": "array", "rows": 4, "cols": 5, "showTotal": True}, {"k": "areatiles", "cols": 5, "rows": 4}],
        [{"k": "grid", "cols": 6, "rows": 6}, {"k": "array", "rows": 6, "cols": 6, "showTotal": True}, {"k": "areatiles", "cols": 6, "rows": 6}],
        [{"k": "barmodel", "mode": "partwhole", "whole": 7, "parts": [3, "?"]}, {"k": "grid", "cols": 8, "rows": 8}, {"k": "array", "rows": 8, "cols": 8, "showTotal": True}],
        [{"k": "barmodel", "mode": "partwhole", "whole": 8, "parts": [5, "?"]}, {"k": "grid", "cols": 10, "rows": 9}, {"k": "array", "rows": 9, "cols": 10, "showTotal": True}],
        [{"k": "barmodel", "mode": "partwhole", "whole": 10, "parts": [6, "?"]}, {"k": "grid", "cols": 10, "rows": 7}, {"k": "array", "rows": 7, "cols": 10, "showTotal": True}],
        [{"k": "grid", "cols": 6, "rows": 6}, {"k": "array", "rows": 6, "cols": 6, "showTotal": True}, {"k": "areatiles", "cols": 6, "rows": 6}],
        [{"k": "grid", "cols": 9, "rows": 3}, {"k": "array", "rows": 3, "cols": 9, "showTotal": True}, {"k": "areatiles", "cols": 9, "rows": 3}],
        [{"k": "grid", "cols": 6, "rows": 4}, {"k": "array", "rows": 4, "cols": 6, "showTotal": True}, {"k": "areatiles", "cols": 6, "rows": 4}],
    ],
    "exit": [
        [{"k": "grid", "cols": 7, "rows": 8}, {"k": "array", "rows": 8, "cols": 7, "showTotal": True}, {"k": "areatiles", "cols": 7, "rows": 8}],
        [{"k": "barmodel", "mode": "partwhole", "whole": 10, "parts": [3, "?"]}, {"k": "grid", "cols": 11, "rows": 8}, {"k": "array", "rows": 8, "cols": 11, "showTotal": True}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "array", "rows": 8, "cols": 7, "split": 4, "showTotal": True}, {"k": "array", "rows": 8, "cols": 7, "split": 4, "showTotal": True}),
        ({"k": "numberline", "from": 6000, "to": 7000, "step": 100, "labels": [6000, 6500, 7000], "marks": [6250]}, {"k": "numberline", "from": 6000, "to": 7000, "step": 100, "labels": [6000, 6500, 7000], "marks": [6250]}),
        ({"k": "angle", "deg": 130}, {"k": "angle", "deg": 130}),
        ([{"k": "fractionstrips", "dens": [1, 8], "shade": {"8": 5}}, {"k": "fractionbar", "den": 8, "shaded": 5}], {"k": "fractionbar", "den": 8, "shaded": 3}),
    ],
    "prereq": [
        ({"k": "grid", "cols": 6, "rows": 4}, {"k": "grid", "cols": 6, "rows": 4}),
        ({"k": "barmodel", "mode": "partwhole", "whole": 17, "parts": [9, "?"]}, {"k": "barmodel", "mode": "partwhole", "whole": 17, "parts": [9, "?"]}),
        ({"k": "numberline", "from": 0, "to": 30, "step": 1, "labels": [0, 7, 14, 28, 30], "jumps": [[0, 7, "7"], [7, 14, "7"], [14, 28, "14"]]}, {"k": "numberline", "from": 0, "to": 30, "step": 1, "labels": [0, 7, 14, 28, 30], "jumps": [[0, 7, "7"], [7, 14, "7"], [14, 28, "14"]]}),
    ],
    "ido": [
        ({"k": "grid", "cols": 6, "rows": 7}, {"k": "grid", "cols": 6, "rows": 7}),
        ({"k": "grid", "cols": 11, "rows": 9}, {"k": "barmodel", "mode": "partwhole", "whole": 8, "parts": [5, "?"]}),
        ({"k": "grid", "cols": 10, "rows": 7}, {"k": "barmodel", "mode": "partwhole", "whole": 9, "parts": [5, "?"]}),
    ],
    "wedo": [
        ({"k": "array", "rows": 5, "cols": 6, "showTotal": True}, {"k": "grid", "cols": 7, "rows": 6}),
        ({"k": "barmodel", "mode": "partwhole", "whole": 9, "parts": [4, "?"]}, {"k": "barmodel", "mode": "partwhole", "whole": 9, "parts": [4, "?"]}),
        ({"k": "grid", "cols": 8, "rows": 7}, {"k": "grid", "cols": 8, "rows": 7}),
        ({"k": "grid", "cols": 6, "rows": 8}, {"k": "grid", "cols": 6, "rows": 8}),
    ],
    "youdo": [
        ({"k": "grid", "cols": 6, "rows": 5}, {"k": "grid", "cols": 6, "rows": 5}),
        ({"k": "grid", "cols": 7, "rows": 7}, {"k": "grid", "cols": 6, "rows": 6}),
        ({"k": "barmodel", "mode": "partwhole", "whole": 7, "parts": [3, "?"]}, {"k": "barmodel", "mode": "partwhole", "whole": 7, "parts": [3, "?"]}),
        ({"k": "grid", "cols": 10, "rows": 9}, {"k": "barmodel", "mode": "partwhole", "whole": 8, "parts": [5, "?"]}),
        ({"k": "barmodel", "mode": "partwhole", "whole": 10, "parts": [3, "?", 3], "answer": 4}, {"k": "barmodel", "mode": "partwhole", "whole": 10, "parts": [3, "?", 3], "answer": 4}),
        ({"k": "grid", "cols": 7, "rows": 7}, {"k": "grid", "cols": 7, "rows": 7}),
        ({"k": "grid", "cols": 9, "rows": 3}, {"k": "grid", "cols": 9, "rows": 3}),
        ({"k": "grid", "cols": 7, "rows": 5}, {"k": "grid", "cols": 6, "rows": 4}),
    ],
    "exit": [
        ({"k": "grid", "cols": 8, "rows": 9}, {"k": "grid", "cols": 8, "rows": 9}),
        ({"k": "barmodel", "mode": "partwhole", "whole": 10, "parts": [3, "?"]}, {"k": "barmodel", "mode": "partwhole", "whole": 10, "parts": [3, "?"]}),
    ],
})
# ---- end best tools ----
