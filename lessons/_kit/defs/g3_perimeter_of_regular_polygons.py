"""Grade 3 · Perimeter of regular polygons.
Sources: WRM Y4 Spring Block 2 (Length and perimeter) Step 8 teaching slides, worksheet, answers, true / false and its
Guide D teaching guide (Curriculum Hub). A regular polygon has all sides equal and all angles equal, so its perimeter is
the number of sides × one side; work back with ÷ (perimeter ÷ number of sides = one side). A rhombus has equal sides but
is not regular. Simplified for Grade 3 (SPED / ELL). CCSS test type added: octagon word problem in inches (You Do and
Exit). Test formats practised: word problems with their own working grid, 4-option multiple choice, "circle all that
apply", True / False, "Explain why". Year build yb48."""
from defs._yb48 import (N, attach, finish_warm, guide, gd, big, fr, frs, TF, wq, Wm, calc, mc, choices, rect, poly, regpoly,
                        lettered_row)

S = lambda n: {"k": "shapes2d", "shape": {3: "equilateral triangle", 4: "square", 5: "pentagon", 6: "hexagon", 8: "octagon"}[n], "show": ["sides"]}
EQ = lambda n, each: {"k": "equalgroups", "groups": n, "each": each, "total": n * each}
RHOMBUS = [(0, 0), (5, 0), (8, 4), (3, 4)]


def which_regular():
    return lettered_row([regpoly(3, ticks=False, R=90), rect(5, 2, labels="none"), regpoly(4, ticks=False, R=80),
                         regpoly(5, ticks=False, R=80, irregular=[1, 1.25, 0.8, 1.1, 0.7])], h=150)


WARM4 = [
    calc("7 × 8 =", "56", "Multiply", "fluency"),
    Wm(wq("Find the area. The rectangle is 6 cm by 3 cm.", rect(6, 3)) + big("{B} square cm"), "18 square cm",
       "Area = 6 × 3", "Area", "last week"),
    calc("96 ÷ 3 =", "32", "Divide 2-digit by 1-digit", "last month"),
    Wm(wq("Round 3,846 to the nearest 10.", None, "{B}"), "3,850", "Round 3,846 to the nearest 10.", "Rounding", "last term"),
]

L = dict(
    id="G3_Perimeter_of_regular_polygons", warm_h=30, check_h=46,
    tools=["shapes2d", "equalgroups", "multchart", "grid"],
    grade="Grade 3",
    title="Perimeter of regular polygons",
    ican="I can find the perimeter of a regular polygon: number of sides × one side.",
    ccss="3.MD.D.8",
    wrm="WRM Year 4 · Spring Block 2 · Step 8",
    prereq=[
        calc("5 × 6 =", "30", "Multiply", "check"),
        dict(q=wq("Count the sides.", regpoly(6, ticks=False, R=90)) + big("{B} sides"), a="6 sides", slide="Count the sides of the hexagon."),
        dict(q=wq("Find the perimeter.", rect(5, 2)) + big("{B} cm"), a="14 cm", slide="2 × (5 + 2) = ___"),
    ],
    intro=dict(
        vocab=[("polygon", "a flat shape with straight sides"), ("regular", "all sides equal and all angles equal"),
               ("perimeter", "the distance all the way around a shape")],
        svg=regpoly(5, 6),
        rule="A regular polygon has equal sides. Perimeter = number of sides × 1 side.",
        stem="All sides are equal, so the perimeter is ___ × ___ = ___ cm.",
    ),
    ido=[
        dict(prompt="Find the perimeter. The triangle is regular.", svg=regpoly(3, 5), work=fr("5 + 5 + 5 = {B} cm"), a="15 cm",
             notes="The marks show 3 equal sides. Add them: 15 cm."),
        dict(prompt="Find the perimeter of the regular pentagon.", svg=regpoly(5, 4, "m"),
             work=frs("4 + 4 + 4 + 4 + 4 = {B} m", "5 × 4 = {B} m"), a="20 m; 20 m",
             notes="Adding 5 equal sides is the same as 5 × 4. Multiplying is quicker."),
        dict(prompt="Find the perimeter of the regular hexagon.", svg=regpoly(6, 4),
             work=frs("The hexagon has {B} sides.", "{B} × 4 = {B} cm"), a="6 sides; 6 × 4 = 24 cm",
             notes="Count the sides, then multiply by 1 side."),
    ],
    wedo=[
        dict(prompt="Find the perimeter of the regular octagon.", svg=regpoly(8, 3), work=fr("8 × 3 = {B} cm"), a="24 cm"),
        dict(prompt="Circle all the regular polygons.", svg=which_regular(), work=choices(["A", "B", "C", "D"]), a="A and C"),
        dict(prompt="A regular hexagon has a perimeter of 24 cm. Find the length of 1 side.", svg=regpoly(6, "?"),
             work=fr("24 ÷ 6 = {B} cm"), a="4 cm"),
        dict(prompt="Tiny says: “This shape has 4 equal sides, so it is a regular polygon.” Circle True or False.",
             svg=poly(RHOMBUS, [5, None, None, None], "cm", 34, 30, ticks=[1, 1, 1, 1]), work=TF,
             a="False. The sides are equal but the angles are not."),
    ],
    youdo=[
        dict(stars=1, prompt="Find the perimeter of the regular triangle.", svg=regpoly(3, 7), work=fr("7 + 7 + 7 = {B} cm"), a="21 cm"),
        dict(stars=1, prompt="Find the perimeter of the square.", svg=regpoly(4, 9), work=fr("4 × 9 = {B} cm"), a="36 cm"),
        dict(stars=1, prompt="Find the perimeter of the regular pentagon.", svg=regpoly(5, 8), work=fr("The perimeter is {B} cm."), a="40 cm"),
        dict(stars=2, prompt="A sign is an octagon. It has 8 equal sides. Each side is 5 inches. Find the perimeter.",
             work=fr("The perimeter is {B} inches."), a="40 inches", multistep=True),
        dict(stars=2, prompt="A regular hexagon has sides of 5 cm. Circle the perimeter.", svg=regpoly(6, 5),
             work=mc(["11 cm", "25 cm", "30 cm", "35 cm"]), a="c) 30 cm"),
        dict(stars=2, prompt="A regular pentagon has a perimeter of 35 cm. Find the length of 1 side.", svg=regpoly(5, "?"),
             work=fr("35 ÷ 5 = {B} cm"), a="7 cm"),
        dict(stars=3, prompt="A square has a perimeter of 24 cm. A regular triangle has a perimeter of 24 cm. Find 1 side of each.",
             work=frs("Square: 24 ÷ 4 = {B} cm", "Triangle: 24 ÷ 3 = {B} cm"), a="6 cm; 8 cm", multistep=False),
        dict(stars=3, prompt="Tiny says: “A regular octagon with 2 cm sides has a greater perimeter than a square with 5 cm sides.” Explain why Tiny is wrong.",
             work=frs("Octagon: {B} cm", "Square: {B} cm"), a="Octagon 16 cm, square 20 cm. The square is greater.", multistep=True),
    ],
    exit=[
        dict(wide=True, prompt="An octagon has 8 equal sides. Each side is 4 inches. What is the perimeter?", svg=regpoly(8, 4, "in"),
             work=fr("The perimeter is {B} inches."), a="32 inches"),
        dict(wide=True, prompt="A regular hexagon has a perimeter of 30 cm. Find the length of 1 side.", svg=regpoly(6, "?"),
             work=fr("1 side is {B} cm."), a="5 cm"),
    ],
)
L["student_intro"] = "In this lesson we will find the perimeter of regular polygons. All the sides are equal."
finish_warm(L, WARM4, "Give a multiplication chart for box 1, grid paper for box 2, place value counters for box 3 and a number line for box 4.")

L["guide_src"] = "Guide D · WRM Y4 · Spring · Block 2 · Step 8 · Perimeter of regular polygons"
L["guide_url"] = "https://drive.google.com/file/d/1Lny8g5RfUJhOD64jteAVqfbMWG_PeMsV/view"
L["guide"] = guide(
    one="A regular polygon has all sides and all angles equal, so “perimeter = number of sides × 1 side”; work back with “perimeter ÷ number of sides”.",
    dnm="count the sides first (a hexagon has 6, an octagon 8). Equal sides alone are not enough: a rhombus is not regular.",
    model="A regular polygon with equal-side marks; repeated addition written under it, then the multiplication.",
    avoid="Multiplying by the wrong number of sides; irregular polygons without labels; angles in degrees.",
    strands=["multiply (fluency)", "area (last week)", "divide 2-digit by 1-digit (last month)", "rounding (last term)"],
    checks=["5 × 6 = 30.", "A hexagon has 6 sides.", "Perimeter of a 5 cm by 2 cm rectangle: 14 cm."],
    gate="if students cannot name the number of sides of pentagons, hexagons and octagons, count sides with a counter on each first.",
    vocab=[("polygon", "a flat shape with straight sides"), ("regular", "all sides equal and all angles equal"),
           ("perimeter", "the distance all the way around a shape")],
    words=["“Are all the sides equal? How do you know?”", "“How many sides? How long is 1 side?”",
           "“Number of sides × 1 side.”"],
    routine="Check it is regular, count the sides, multiply by 1 side, write the unit.",
    route=["Recall: perimeter is the distance around.", "Regular: the marks show equal sides.",
           "Add the equal sides, then show the same as a multiplication.", "Count the sides; multiply by 1 side.",
           "Work back: perimeter ÷ number of sides.", "Then word problems in inches and comparing."],
    ido_watch=["<b>Multiplies by the wrong number of sides:</b> “Count the sides first. Put a dot on each.”",
               "<b>Adds only the labeled side:</b> “The marks say every side is the same. How many sides?”"],
    talk="Partner A counts the sides; partner B says “___ × ___ = ___ cm”. Swap.",
    wedo_watch=["<b>Says the rhombus is regular:</b> “Look at the angles. Are they all the same?”",
                "<b>Multiplies 24 × 6:</b> “We know the perimeter. Share it into 6 equal sides.”"],
    stuck="Use straws of one length to build the shape; count the straws and multiply.",
    indep="Check every student's first ★ problem within 2 minutes. Read each word problem aloud.",
    skip="Protect: number of sides × 1 side with a picture. Leave the work-back and Explain items until it is secure.",
    exits=["32 inches: 8 × 4.", "5 cm: 30 ÷ 6."],
    show="Show a regular hexagon with 4 cm sides. “Find the perimeter 2 ways.” (4 + 4 + 4 + 4 + 4 + 4 and 6 × 4 = 24 cm.)",
    stems="“All sides are equal, so the perimeter is ___ × ___ = ___ cm.” “It has ___ sides.” “1 side is ___ ÷ ___ = ___ cm.”",
    support="Straws of equal length, a multiplication chart, shape cards.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: polygon, regular, perimeter.",
                      point="All sides of a regular polygon are equal, so adding them is equal groups: number of sides × 1 side.",
                      ell="Point to the little marks: “equal”. Trace the shape: “perimeter”. Students echo “regular polygon”.",
                      student="“All sides are equal, so the perimeter is 5 × 6 = 30 cm.” Rehearse: choral, partner, on your own.",
                      tier2="Students build a pentagon with 5 equal straws and count the straws.",
                      watch="Students who call every polygon regular. Response: “Are all sides equal? Are all angles equal?”")

attach(L, {
    "prereq": [
        N("In this problem we multiply.", "5 groups of 6 make 30.", ["Count in 5s 6 times.", "Write 30."], "Frame: “5 × 6 = 30.”",
          "Use a multiplication chart, read down the column.", "Writing 11. Response: “Is it add or times?”", tools=[{"k": "multchart", "col": 5}]),
        N("In this problem we count sides.", "Each straight edge is a side; a hexagon has 6.", ["Put a dot on each side.", "Count: 6."],
          "Frame: “A hexagon has 6 sides.”", "Put a counter on each side.", "Counting a side twice. Response: “Start at a dot.”", tools=[S(6)]),
        N("In this problem we find a rectangle's perimeter.", "2 × (5 + 2) = 14 cm.", ["5 + 2 = 7.", "Double: 14 cm."],
          "Frame: “The perimeter is 14 cm.”", "Label all 4 sides.", "Writing 7. Response: “That is half way.”", tools=[{"k": "grid", "cols": 5, "rows": 2}]),
    ],
    "ido": [
        N("In this problem the triangle is regular.", "The marks show 3 equal sides, so 5 + 5 + 5 = 15 cm.",
          ["See the marks: equal sides.", "Add 5 three times.", "Write 15 cm."], "Frame: “All sides are equal.”",
          "Build it with 3 equal straws.", "Writing 5 cm. Response: “How many sides?”", say="“Are all the sides equal? How do you know?”", tools=[S(3)]),
        N("In this problem we add, then multiply.", "5 equal sides of 4 m: 4 + 4 + 4 + 4 + 4 is 5 groups of 4, so 5 × 4 = 20.",
          ["Add 5 fours: 20.", "Write 5 × 4 = 20.", "Both are 20 m."], "Frame: “5 × 4 = 20 m.”",
          "Count in 4s on a number line.", "Writing 4 × 4. Response: “Count the sides: 5.”", tools=[S(5), EQ(5, 4)]),
        N("In this problem we count, then multiply.", "6 sides of 4 cm: 6 × 4 = 24 cm.", ["Count the sides: 6.", "6 × 4 = 24.", "Write 24 cm."],
          "Frame: “It has 6 sides. 6 × 4 = 24 cm.”", "Dot each side as you count.", "Using 5 sides. Response: “Count again.”",
          student="“Number of sides × 1 side.”", tools=[S(6), EQ(6, 4)]),
    ],
    "wedo": [
        N("In this problem the octagon is regular.", "8 sides of 3 cm: 8 × 3 = 24 cm.", ["Count the sides: 8.", "8 × 3 = 24 cm."],
          "Frame: “8 × 3 = 24 cm.”", "Count in 3s 8 times.", "Writing 6 × 3. Response: “An octagon has 8 sides.”", tools=[S(8), EQ(8, 3)]),
        N("In this problem we circle all regular polygons.", "A (triangle) and C (square) have equal sides and equal angles; B and D do not.",
          ["Check the sides.", "Check the angles.", "Circle A and C."], "Frame: “It is regular because ___.”",
          "Measure the sides with a strip of paper.", "Circling the rectangle. Response: “Are all 4 sides equal?”"),
        N("In this problem we work back.", "6 equal sides share 24 cm: 24 ÷ 6 = 4 cm.", ["It has 6 sides.", "24 ÷ 6 = 4.", "Write 4 cm."],
          "Frame: “1 side is 24 ÷ 6 = 4 cm.”", "Share 24 counters into 6 groups.", "Writing 144 (24 × 6). Response: “We know the total. Share it.”",
          tools=[{"k": "equalgroups", "groups": 6, "each": 4, "total": 24}]),
        N("In this problem we check Tiny's idea.", "A rhombus has 4 equal sides, but its angles are not all equal, so it is not regular.",
          ["Check the sides: equal.", "Check the angles: not equal.", "Circle False."], "Frame: “It is not regular because the angles are not equal.”",
          "Compare its angles with a square's corner.", "Circling True. Response: “Regular needs equal sides AND equal angles.”",
          tools=[{"k": "shapes2d", "shapes": ["rhombus", "square"], "show": ["angles"]}]),
    ],
    "youdo": [
        N("In this problem we add 3 equal sides.", "7 + 7 + 7 = 21 cm.", ["Add 7 three times.", "Write 21 cm."], "Frame: “The perimeter is 21 cm.”",
          "Count in 7s with fingers.", "Writing 14. Response: “How many sides?”", tell="“Count the sides first.”", tools=[S(3)]),
        N("In this problem we use a square.", "4 sides of 9 cm: 4 × 9 = 36 cm.", ["4 × 9 = 36.", "Write 36 cm."], "Frame: “4 × 9 = 36 cm.”",
          "Use a multiplication chart.", "Writing 18. Response: “A square has 4 sides.”", tell="“A square is regular.”", tools=[S(4)]),
        N("In this problem the pentagon is regular.", "5 × 8 = 40 cm.", ["Count the sides: 5.", "5 × 8 = 40 cm."], "Frame: “5 × 8 = 40 cm.”",
          "Count in 8s, or 5s.", "Writing 13 (5 + 8). Response: “Multiply, do not add the 2 numbers.”", tell="“Write the unit.”", tools=[S(5), EQ(5, 8)]),
        N("In this problem a sign is an octagon.", "8 equal sides of 5 inches: 8 × 5 = 40 inches.", ["Draw an octagon.", "Write 5 on each side.", "8 × 5 = 40 inches."],
          "Pre-teach “sign”, “inches”. Frame: “The perimeter is ___ inches.”", "Give an octagon picture to label.", "Writing 13. Response: “8 sides of 5.”",
          tell="“The unit is inches.”", tools=[S(8), EQ(8, 5)]),
        N("In this problem we choose the perimeter.", "6 × 5 = 30 cm.", ["6 sides.", "6 × 5 = 30.", "Circle c)."], "Frame: “6 × 5 = 30 cm.”",
          "Count in 5s 6 times.", "Circling 11 (6 + 5). Response: “Add 6 fives, not 6 and 5.”", tell="“Work it out first. Then circle.”", tools=[S(6)]),
        N("In this problem we work back.", "35 shared into 5 equal sides: 35 ÷ 5 = 7 cm.", ["5 sides.", "35 ÷ 5 = 7.", "Write 7 cm."],
          "Frame: “1 side is 35 ÷ 5 = 7 cm.”", "Share 35 counters into 5 groups.", "Writing 30 or 40. Response: “Share the perimeter.”",
          tell="“Divide by the number of sides.”", tools=[{"k": "equalgroups", "groups": 5, "each": 7, "total": 35}]),
        N("In this problem 2 shapes have the same perimeter.", "Square: 24 ÷ 4 = 6. Triangle: 24 ÷ 3 = 8. Fewer sides means longer sides.",
          ["Square: 24 ÷ 4 = 6 cm.", "Triangle: 24 ÷ 3 = 8 cm."], "Frame: “1 side of the square is ___ cm.”",
          "Use 24 counters: share into 4, then into 3.", "Using the same answer for both. Response: “How many sides does each have?”",
          tell="“Do the square first. Then the triangle.”", reveals="Works back with 2 shapes. Skip if overloaded."),
        N("In this problem we explain why Tiny is wrong.", "Octagon 8 × 2 = 16 cm; square 4 × 5 = 20 cm. More sides does not always mean more perimeter.",
          ["Octagon: 8 × 2 = 16 cm.", "Square: 4 × 5 = 20 cm.", "20 > 16, so Tiny is wrong."], "Frame: “The square is ___ cm, so Tiny is wrong.”",
          "Draw both and label the sides.", "Agreeing because the octagon has more sides. Response: “Work them out.”",
          tell="“Find both perimeters. Then compare.”", reveals="Reasons about perimeter. Skip if overloaded."),
    ],
    "exit": [
        N("In this problem an octagon has equal sides.", "8 × 4 = 32 inches.", ["8 sides.", "Multiply by 4."], "Read the question aloud.",
          "Read aloud; no prompting.", "Writing 12. Note it.", reveals="Number of sides × 1 side with the unit."),
        N("In this problem we work back.", "30 ÷ 6 = 5 cm.", ["6 sides.", "Divide."], "Read the question aloud.",
          "Read aloud.", "Writing 180 or 24. Note it.", reveals="Works back: perimeter ÷ number of sides."),
    ],
})
