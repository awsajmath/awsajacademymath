"""Grade 4 · Perimeter of polygons.
Sources: WRM Y5 Spring Block 4 (Perimeter and area) Step 3 teaching slides, worksheet, answers, TA pre-teach and its
Guide D teaching guide (Curriculum Hub). Perimeter is the distance all the way around a 2D shape: add every side once
(irregular polygons); for a regular polygon multiply one side by the number of sides; work back with a bar model
(perimeter ÷ number of sides = 1 side). No area in this step. CCSS 3.MD.D.8 (as the site lists it); the domain test
items on perimeter are practised: the regular octagon word problem and a labeled rectangle. Multi-step problems get
grid paper. Test formats practised: circle 1 answer (a, b, c), circle all, True / False with Explain why. Year build yb57."""
from defs._yb47 import N, attach, finish_warm, guide, gd, wq, fr, frs, big, calc, Wm, TF, pick
from defs._yb38 import mc
from defs._yb36 import finish
from defs._yb48 import bar_parts as barp
from defs._yb57 import pshape, shape_grid

SH = lambda *names: {"k": "shapes2d", "shapes": list(names)}
TILE = {"k": "areatiles"}
P = lambda: fr("Perimeter = {B} cm")

WARM4 = [
    calc("7 × 9 =", "63", "Times tables", "fluency"),
    Wm(wq("How many lines of symmetry?", pshape("square", 80)) + big("{B}"), "4", "How many lines of symmetry does a square have?", "Symmetry", "last week"),
    dict(q='<p class="big">2.5 + 3.5 =</p>', a="6", slide="2.5 + 3.5 = ___", strand="Decimals", when="last month", calc=True),
    dict(q='<p class="big">5,000 − 1,250 =</p>', a="3,750", slide="5,000 − 1,250 = ___ (column method)", strand="Subtract 4-digit numbers", when="last term", calc=True),
]

L = dict(
    id="G4_Perimeter_of_polygons", warm_h=30, check_h=46,
    tools=["shapes2d", "areatiles", "barmodel", "ruler"],
    grade="Grade 4",
    title="Perimeter of polygons",
    ican="I can find the perimeter of any polygon.",
    ccss="3.MD.D.8",
    wrm="WRM Year 5 · Spring Block 4 · Step 3",
    prereq=[
        dict(q=wq("Find the perimeter.", pshape("rectangle", 70, labels=[8, 3, None, None], fs=30)) + big("{B} cm"), a="22", slide="Perimeter of an 8 cm by 3 cm rectangle?"),
        dict(q=wq("Is it regular? Circle.", pshape("hexagon", 60, ticks=True)) + f'<p class="frame">{pick("regular", "irregular")}</p>', a="regular", slide="Is the hexagon regular?"),
        dict(q=big("90 ÷ 5 = {B}"), a="18", slide="90 ÷ 5 = ___", calc=True),
    ],
    intro=dict(
        vocab=[("perimeter", "the distance all the way around a 2D shape"), ("regular", "all sides equal and all angles equal"),
               ("irregular", "the sides are not all equal")],
        svg=pshape("pentagon", 90, ticks=True, labels=[6] + [None] * 4, fs=30),
        rule="Irregular: add every side once. Regular: multiply 1 side by the number of sides.",
        stem="Perimeter is the distance all the way around. I add every side: ___ + ___ + ___ = ___.",
    ),
    ido=[
        dict(prompt="Find the perimeter of the triangle.", svg=pshape("tri_scalene", 70, labels=[9, 7, 5], fs=30), work=P(), a="21",
             notes="Irregular: add every side once. Start at one vertex, tick each side: 5 + 9 + 7 = 21 cm."),
        dict(prompt="A regular octagon has sides of 3 cm. Find the perimeter.", svg=pshape("octagon", 70, ticks=True, labels=[3] + [None] * 7, fs=30), work=P(), a="24",
             notes="Regular: all 8 sides are 3 cm. Adding 3 eight times is 3 × 8 = 24 cm: multiplying is faster."),
    ],
    wedo=[
        dict(prompt="Find the perimeter of the rectangle.", svg=pshape("rectangle", 80, labels=[8, 3, None, None], unit="m", fs=30),
             work=fr("Perimeter = {B} m"), a="22"),
        dict(prompt="A regular pentagon has sides of 7 cm. Find the perimeter.", svg=pshape("pentagon", 70, ticks=True, labels=[7] + [None] * 4, fs=30), work=P(), a="35"),
        dict(prompt="A regular pentagon has a perimeter of 90 cm. How long is 1 side?", svg=barp("90 cm", ["", "", "", "", ""]), work=fr("1 side = {B} cm"), a="18",
             notes="Bar model: 90 cm split into 5 equal parts. 90 ÷ 5 = 18 cm."),
        dict(prompt="Find the perimeter.", svg=pshape("pent_irr", 70, labels=[3.5, 4, 3.5, 5, 6], fs=28), work=True, a="3.5 + 4 + 3.5 + 5 + 6 = 22 cm"),
    ],
    youdo=[
        dict(stars=1, prompt="Find the perimeter of the triangle.", svg=pshape("tri_scalene", 70, labels=[8, 6, 4], fs=30), work=P(), a="18"),
        dict(stars=1, prompt="A regular hexagon has sides of 4 cm. Find the perimeter.", svg=pshape("hexagon", 70, ticks=True, labels=[4] + [None] * 5, fs=30), work=P(), a="24"),
        dict(stars=1, prompt="A square has sides of 6 cm. Find the perimeter.", svg=pshape("square", 70, ticks=True, labels=[6, None, None, None], fs=30), work=P(), a="24"),
        dict(stars=2, prompt="A regular octagon has a perimeter of 56 cm. How long is 1 side?", svg=barp("56 cm", [""] * 8), work=fr("1 side = {B} cm"), a="7"),
        dict(stars=2, prompt="Circle all the shapes where you can multiply 1 side by the number of sides.", wide=True,
             svg=shape_grid(["square", "rectangle", "hexagon", "tri_scalene", "pentagon", "rhombus"], per=6, s=70, cw=190, ticks=True), work="",
             a="A, C and E (regular: all sides and angles equal)"),
        dict(stars=2, prompt="A rectangle is 12 cm long and 5 cm wide. What is its perimeter? Circle.", svg=pshape("rectangle", 80, labels=[12, 5, None, None], fs=30),
             work=mc(["17 cm", "34 cm", "60 cm"]), a="b) 34 cm"),
        dict(stars=3, prompt="2 squares with 5 cm sides are joined. Tiny says: “The perimeter is 40 cm.” Circle True or False. Explain why.",
             svg=pshape([(0, 0), (2, 0), (2, 1), (0, 1)], 90, labels=[10, 5, 10, 5], fs=30).replace("</svg>", '<line x1="182" y1="92" x2="182" y2="182" stroke="#222" stroke-width="3" stroke-dasharray="8 6"/></svg>'),
             work=True, a="False. 2 sides are inside now. 10 + 5 + 10 + 5 = 30 cm."),
        dict(stars=3, prompt="3 sides of a regular octagon measure 21 cm in all. Find the perimeter of the octagon.", svg=pshape("octagon", 60, ticks=True),
             work=True, a="21 ÷ 3 = 7 cm. 7 × 8 = 56 cm"),
    ],
    exit=[
        dict(wide=True, prompt="A regular pentagon has sides of 5 cm. Find the perimeter.", svg=pshape("pentagon", 60, ticks=True, labels=[5] + [None] * 4, fs=30),
             work=P(), a="25"),
        dict(wide=True, prompt="A triangle has sides of 6 cm, 10 cm and 8 cm. Find the perimeter.", svg=pshape("tri_scalene", 60, labels=[10, 8, 6], fs=30),
             work=P(), a="24"),
    ],
)
L["student_intro"] = "In this lesson we will find the perimeter of polygons. We add every side, or multiply for regular polygons."
finish_warm(L, WARM4, "Times table grid for box 1; a mirror and a paper square for box 2; a place value chart for boxes 3 and 4.")

L["guide_src"] = "Guide D · WRM Y5 · Spring · Block 4 · Step 3 · Perimeter of polygons"
L["guide_url"] = "https://drive.google.com/file/d/1qlwYzxQs0xwuqfuVEwXci-2bMp4r5w7k/view"
L["guide"] = guide(
    one="The perimeter of any polygon is the distance all the way around: add every side once, and for a regular polygon multiply one side by the number of sides.",
    dnm="decide first: regular or irregular? Regular: side × number of sides. Irregular: add every side, ticking each one. Every side once, none missed.",
    model="The shape with each side length written on it and ticked as it is added; a bar model split into equal sides to work back.",
    avoid="Any area. Using side × sides on an irregular shape. Adding the 2 labeled sides of a rectangle only.",
    strands=["times tables (fluency)", "symmetry (last week)", "decimals (last month)", "subtract 4-digit numbers (last term)"],
    checks=["Rectangle 8 cm by 3 cm: 22 cm.", "A hexagon with equal-side marks is regular.", "90 ÷ 5 = 18."],
    gate="if regular and irregular are unclear, students will multiply on irregular shapes: run the TA pre-teach sort first.",
    vocab=[("perimeter", "the distance all the way around a 2D shape"), ("regular", "all sides equal and all angles equal"),
           ("irregular", "the sides are not all equal")],
    words=["“Perimeter is the distance all the way around the outside.”", "“Is this polygon regular or irregular? How do you know?”",
           "“Have you used every side exactly once?”", "“It is regular: can you multiply one side by the number of sides?”"],
    routine="Trace the outside, decide regular or irregular, tick each side as you add (or multiply), say the stem, check no side is missed.",
    route=["Perimeter = around the outside: trace it.", "Regular or irregular?", "Irregular: add every side, ticking each.", "Regular: side × number of sides.",
           "Work back: perimeter ÷ number of sides = 1 side (bar model).", "Then joined shapes and missing sides."],
    ido_watch=["<b>Misses a side:</b> “Start at one vertex. Tick each side.”", "<b>Adds 3 + 8:</b> “How many sides of 3 cm are there?”"],
    talk="Partner A says “regular” or “irregular” and why; partner B chooses add or multiply. Swap.",
    wedo_watch=["<b>Rectangle 8 + 3 = 11:</b> “A rectangle has 4 sides: 8 + 3 + 8 + 3.”", "<b>90 × 5:</b> “We know the whole; split it into 5 equal parts.”"],
    stuck="Write each side length on its side and tick it as you add. Draw the bar for the perimeter.",
    indep="Check every student's first ★ problem within 2 minutes. Grid paper for the ★★★ problems. Read each question aloud.",
    skip="Protect: add all sides, then regular side × sides. Leave the joined squares and the 3-sides octagon until these are secure.",
    exits=["Regular pentagon, 5 cm: 5 × 5 = 25 cm.", "Triangle 6, 10, 8: 24 cm."],
    show="Show a regular hexagon (5 cm sides) and an uneven triangle (3.5, 4, 3.5 cm). “Which method for each?” (30 cm, 11 cm.)",
    stems="“Perimeter is the distance all the way around.” “All the sides are equal, so it is regular.” “1 side × number of sides = the perimeter.” “The perimeter ÷ number of sides = 1 side.”",
    support="Rulers, string to go around shapes, 2D shapes, grid paper, a bar model template.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: perimeter, regular, irregular.",
                      point="Perimeter adds lengths around the outside; when all sides are equal, adding the same length many times is multiplying.",
                      ell="Trace the outside of a desk: “perimeter”. Point to the equal-side marks: “regular”. Students echo.",
                      student="“The perimeter is 30 cm because 6 sides × 5 cm.” Rehearse: choral, partner, on your own.",
                      tier2="Lay string around the shape, then measure the string; tick each side as it is added.",
                      watch="Students who confuse perimeter with area. Response: “Perimeter is the fence, not the field.”")

TT = "“Tick each side as you add it.”"
TR = "“Regular or irregular first.”"
attach(L, {
    "prereq": [
        N("In this problem we find a rectangle's perimeter.", "4 sides: 8 + 3 + 8 + 3 = 22.", ["Label all 4 sides.", "Add: 22."], "Frame: “The perimeter is 22 cm.”",
          "Trace the outside.", "Writing 11. Response: “A rectangle has 4 sides.”", tools=[TILE], stuck="Gate: if regular and irregular are unclear, sort shape cards first."),
        N("In this problem we decide regular or irregular.", "The marks show all sides equal and the angles look equal: regular.", ["Look at the marks.", "Circle regular."],
          "Frame: “It is regular. All sides are equal.”", "Measure 2 sides.", "Circling irregular. Response: “What do the marks mean?”", tools=[SH("hexagon")]),
        N("In this problem we divide.", "90 ÷ 5 = 18 (10 × 5 = 50, 8 × 5 = 40).", ["50 + 40 = 90.", "10 + 8 = 18."], "Frame: “90 shared into 5 is 18.”", "Bar model of 90 in 5.",
          "Writing 450. Response: “Divide, not multiply.”", tools=[{"k": "barmodel", "mode": "share", "total": 90, "groups": 5, "each": "?"}]),
    ],
    "ido": [
        N("In this problem we add the sides of a triangle.", "Irregular: add every side once: 5 + 9 + 7 = 21 cm.", ["Start at a vertex.", "Tick each side as you add.", "5 + 9 + 7 = 21."],
          "Trace and tick together.", "String around the triangle.", "Writing 14 (2 sides). Response: " + TT, say="“Have you used every side exactly once?”",
          student="“I add every side once: 5 + 9 + 7 = 21.”", tools=[SH("triangle")]),
        N("In this problem we multiply for a regular octagon.", "All 8 sides are 3 cm; adding 3 eight times is 3 × 8 = 24 cm.",
          ["Regular: all sides 3 cm.", "Count the sides: 8.", "3 × 8 = 24."], "Frame: “1 side × number of sides = the perimeter.”",
          "Write 3 on every side; skip count in 3s.", "Writing 11 (3 + 8). Response: “8 sides of 3.”", tools=[SH("octagon")]),
    ],
    "wedo": [
        N("In this problem we find a rectangle's perimeter.", "Only 2 sides are labeled; opposite sides are equal: 8 + 3 + 8 + 3 = 22 m.",
          ["Label the other 2 sides.", "Add all 4: 22."], "Partners: A labels, B adds.", "Write the missing lengths first.", "Writing 11. Response: “4 sides.”", tools=[TILE]),
        N("In this problem we multiply for a regular pentagon.", "5 sides of 7 cm: 5 × 7 = 35 cm.", ["Regular? Yes.", "5 sides.", "5 × 7 = 35."],
          "Frame: “The perimeter is 35 cm because 5 sides × 7 cm.”", "Skip count in 7s.", "Writing 12. Response: " + TR, tools=[SH("pentagon")]),
        N("In this problem we work back to 1 side.", "The perimeter is split into 5 equal sides: 90 ÷ 5 = 18 cm.", ["Draw the bar: 90 cm.", "Split into 5.", "90 ÷ 5 = 18."],
          "Frame: “The perimeter ÷ number of sides gives 1 side.”", "Bar model with 5 equal parts.", "Writing 450. Response: “We know the whole.”",
          tools=[{"k": "barmodel", "mode": "share", "total": 90, "groups": 5, "each": "?"}]),
        N("In this problem we add decimal sides.", "Irregular: add all 5 sides: 3.5 + 3.5 = 7; 7 + 4 + 5 + 6 = 22 cm.", ["Tick each side.", "Pair 3.5 and 3.5: 7.", "7 + 4 + 5 + 6 = 22."],
          "Frame: “I add every side once.”", "Column addition on the grid.", "Multiplying 3.5 × 5. Response: " + TR, tools=[SH("pentagon")]),
    ],
    "youdo": [
        N("In this problem we add the sides of a triangle.", "4 + 8 + 6 = 18 cm.", ["1. Tick each side.", "2. Add: 18."], "Frame: “The perimeter is 18 cm.”", "String around it.",
          "Missing a side. Response: " + TT, tell=TT, tools=[SH("triangle")]),
        N("In this problem we multiply for a regular hexagon.", "6 × 4 = 24 cm.", ["1. Regular: all 4 cm.", "2. 6 sides.", "3. 6 × 4 = 24."], "Frame: “6 sides × 4 cm.”",
          "Skip count in 4s.", "Writing 10. Response: “6 sides of 4.”", tell=TR, tools=[SH("hexagon")]),
        N("In this problem we find a square's perimeter.", "4 sides of 6 cm: 24 cm.", ["1. 4 equal sides.", "2. 4 × 6 = 24."], "Frame: “4 sides × 6 cm.”",
          "Label all 4 sides.", "Writing 36 (area). Response: “Around the outside, not inside.”", tell="“Around the outside.”", tools=[TILE]),
        N("In this problem we work back to 1 side.", "★★ 56 ÷ 8 = 7 cm.", ["1. Bar: 56 in 8 parts.", "2. 56 ÷ 8 = 7."], "Frame: “1 side is 7 cm.”", "Bar model.",
          "Writing 448. Response: “Divide the whole.”", tell="“Perimeter ÷ number of sides.”", tools=[{"k": "barmodel", "mode": "share", "total": 56, "groups": 8, "each": "?"}]),
        N("In this problem we find regular polygons.", "★★ Only regular shapes (square, hexagon, pentagon) can use side × number of sides.",
          ["1. Check sides and angles.", "2. Circle A, C and E."], "Read “circle all”.", "Mark equal sides.", "Circling the rhombus. Response: “Are the angles equal?”",
          tell="“Regular: sides and angles equal.”", tools=[SH("square", "hexagon", "pentagon")]),
        N("In this problem we choose the perimeter.", "★★ 12 + 5 + 12 + 5 = 34 cm (a test format: circle 1 answer; 17 is 2 sides, 60 is the area).",
          ["1. Add all 4 sides.", "2. Circle b."], "Read the choices aloud.", "Label all 4 sides.", "Circling 60. Response: “That is the space inside.”",
          tell="“All 4 sides.”", tools=[TILE]),
        N("In this problem we check Tiny's idea.", "★★★ Joined, 2 sides are inside the new shape: the outside is 10 + 5 + 10 + 5 = 30 cm, not 40.",
          ["1. Trace the outside only.", "2. Add: 30.", "3. Circle False."], "Frame: “It is false. 2 sides are inside now.”",
          "Cut 2 paper squares, join them, trace the outside.", "Adding 20 + 20. Response: “Which sides are on the outside now?”",
          tell="“Trace only the outside.”", reveals="Finds the perimeter of a joined shape. Skip if overloaded.", tools=[TILE]),
        N("In this problem we solve 2 steps.", "★★★ 3 sides are 21 cm, so 1 side is 7 cm; 8 sides: 7 × 8 = 56 cm.", ["1. 21 ÷ 3 = 7.", "2. 7 × 8 = 56."],
          "Frame: “First 1 side, then the perimeter.”", "Bar model: 21 in 3 parts.", "Writing 168 (21 × 8). Response: “21 is 3 sides, not 1.”",
          tell="“Find 1 side first.”", reveals="Works back then forward. Skip if overloaded.", tools=[{"k": "barmodel", "mode": "share", "total": 21, "groups": 3, "each": "?"}]),
    ],
    "exit": [
        N("In this problem we multiply for a regular pentagon.", "5 × 5 = 25 cm.", ["Multiply."], "Read aloud.", "Read aloud; no prompting.", "Writing 10. Note it.",
          reveals="Uses side × sides."),
        N("In this problem we add 3 sides.", "6 + 10 + 8 = 24 cm.", ["Add every side."], "Read aloud.", "Read aloud.", "Missing a side. Note it.", reveals="Adds every side once."),
    ],
})
finish(L)
