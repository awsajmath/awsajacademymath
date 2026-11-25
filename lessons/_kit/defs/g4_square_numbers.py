"""Grade 4 · Square numbers (G4 W32).
Sources: WRM Year 5 Autumn Block 3 (Multiplication and division A) Step 6 teaching slides, worksheet, answers, true or
false and its Guide D teaching guide (Curriculum Hub). A square number is a number multiplied by itself; its array is
a square (4 × 4 = 16). The notation 4² means 4 × 4 (not 4 × 2). 12 makes only rectangles, so it is not a square
number. Pictures: square grids that grow (1, 4, 9, 16) and rectangles for non-examples. Cube numbers are not taught
yet. Simplified for Grade 4 (SPED / ELL). Test formats practised: 4-option multiple choice, "circle all", True / False,
a 2-step area word problem with its own working grid, "Explain". Year build yb64."""
from defs._yb64 import (N, attach, finish_warm, guide, gd, big, fr, frs, TF, wq, Wm, calc, mc, tf_rows, vis, sqgrid, sqrow,
                        pick, ARR_T, MC_T, GRID_T, BOX)

SP = "&nbsp;&nbsp;&nbsp;"
P2 = lambda *x: fr(SP.join(x))
SQ = lambda n: f"{n}²"
YN = f'<p class="frame">{pick("Yes", "No")}</p>'

WARM4 = [
    calc("6 × 8 =", "48", "Multiply", "fluency"),
    Wm(wq("Convert.", None, "4 quarts = {B} pints"), "8", "4 quarts = ___ pints", "Customary units", "last week"),
    Wm(wq("A rectangle is 5 cm by 3 cm. Find the perimeter.", None, "{B} cm"), "16", "Perimeter of a 5 cm by 3 cm rectangle = ___ cm", "Perimeter", "last month"),
    Wm(wq("Round 4,637 to the nearest 100.", None, "{B}"), "4,600", "Round 4,637 to the nearest 100.", "Rounding", "last term"),
]

L = dict(
    id="G4_Square_numbers", warm_h=30, check_h=46,
    tools=["array", "grid", "multchart"],
    grade="Grade 4",
    title="Square numbers",
    ican="I can find square numbers and use the ² sign: 4² = 4 × 4 = 16.",
    ccss="6.EE.A.1",
    wrm="WRM Year 5 · Autumn Block 3 · Step 6",
    prereq=[
        calc("6 × 6 =", "36", "Multiply", "check"),
        calc("3 × 3 =", "9", "Multiply", "check"),
        dict(q=wq("Count the squares.", sqgrid(4, cell=26), "{B} squares"), a="16", slide="Count the squares: 4 rows of 4."),
    ],
    intro=dict(
        vocab=[("square number", "a number times itself: 4 × 4 = 16"), ("squared (²)", "times itself: 4² = 4 × 4"),
               ("array", "equal rows and columns")],
        svg=sqrow([(1, 1), (2, 2), (3, 3), (4, 4)], labels=["1", "4", "9", "16"], cell=34),
        rule="A square number is a number times itself. Its array is a square. 4² means 4 × 4.",
        stem="___ × ___ = ___, so ___ is a square number. ___² = ___.",
    ),
    ido=[
        dict(prompt="Write the square number.", svg=sqgrid(3, cell=48), work=P2("3 × 3 = {B}", SQ(3) + " = {B}"), a="9; 9",
             notes="3 rows of 3 make a square: 9. 3² means 3 × 3 = 9, NOT 3 × 2."),
        dict(prompt="12 makes these arrays. Is 12 a square number? Circle.", svg=sqrow([(3, 4), (2, 6)], labels=["3 × 4", "2 × 6"], cell=32),
             work=YN, a="No. 12 makes only rectangles, never a square.", notes="3 × 4 and 2 × 6 are rectangles. No number times itself makes 12: 3 × 3 = 9, 4 × 4 = 16."),
    ],
    wedo=[
        dict(prompt="Find 5².", svg=sqgrid(5, cell=30), work=fr(SQ(5) + " = 5 × 5 = {B}"), a="25"),
        dict(prompt="Circle all the square numbers.", work=mc(["16", "20", "25", "30"]), a="a) 16 and c) 25"),
        dict(prompt="Tiny says: “6² = 12.” Circle True or False.", work=TF + fr(SQ(6) + " = 6 × 6 = {B}"), a="False. 6² = 36."),
    ],
    youdo=[
        dict(stars=1, prompt="Write the square number.", svg=sqgrid(5, cell=36), work=P2("5 × 5 = {B}", SQ(5) + " = {B}"), a="25; 25"),
        dict(stars=1, prompt="Find the square numbers.", work=P2(SQ(2) + " = {B}", SQ(7) + " = {B}"), a="4; 49"),
        dict(stars=1, prompt="Complete the square numbers.", work=fr("1, 4, 9, {B}, {B}, 36"), a="16, 25"),
        dict(stars=2, prompt="Which is 8²? Circle.", work=mc(["16", "64", "82", "88"]), a="b) 64"),
        dict(stars=2, prompt="Circle True or False.", work=tf_rows(SQ(9) + " = 81", SQ(10) + " = 20", SQ(4) + " = 16"), a="True, False (100), True"),
        dict(stars=2, prompt="Is 30 a square number? Circle.", work=YN + P2("5 × 5 = {B}", "6 × 6 = {B}"), a="No. 25 and 36: 30 is between them."),
        dict(stars=3, prompt="A square garden is 9 m long and 9 m wide. 1 tile covers 1 square meter. 50 tiles are down. How many more tiles are needed?",
             work=frs(SQ(9) + " = {B} tiles", "{B} − 50 = {B} tiles"), a="81; 31 tiles", multistep=True),
        dict(stars=3, prompt="Explain why 16 is a square number.", work=fr("{B} × {B} = 16"), a="4 × 4 = 16: 4 rows of 4 make a square.", multistep=True),
    ],
    exit=[
        dict(wide=True, prompt="Is 25 a square number? Complete.", work=fr("25 = {B} × {B} = {B}²"), a="5 × 5 = 5². Yes."),
        dict(wide=True, prompt="Find 6². Tiny says 12. Who is right?", work=fr(SQ(6) + " = {B} × {B} = {B}"), a="6 × 6 = 36. Tiny did 6 × 2."),
    ],
)
L["student_intro"] = "In this lesson we will find square numbers. A square number is a number times itself."
finish_warm(L, WARM4, "Give a multiplication chart for box 1, a conversion card for box 2, a ruler for box 3 and a number line for box 4.")

L["guide_src"] = "Guide D · WRM Y5 · Autumn · Block 3 · Step 6 · Square numbers"
L["guide"] = guide(
    one="A square number is a number multiplied by itself, and its array makes a square: “___ × ___ = ___, so ___ is a square number; ___² = ___.”",
    dnm="4² means 4 × 4 = 16, NOT 4 × 2 = 8. A square number makes a square array; 12 makes only rectangles.",
    model="Square grids that grow (1, 4, 9, 16) beside rectangles that are not squares.",
    avoid="Reading ² as × 2; cube numbers and powers above 2 (not yet).",
    strands=["multiply (fluency)", "customary units (last week)", "perimeter (last month)", "rounding (last term)"],
    checks=["6 × 6 = 36.", "3 × 3 = 9.", "4 rows of 4 is 16 squares."],
    gate="if times-tables facts like 6 × 6 are not secure, give a multiplication chart (read down the columns).",
    vocab=[("square number", "a number times itself"), ("squared (²)", "times itself"), ("array", "equal rows and columns")],
    words=["“Can you make a square with this many?”", "“The small 2 means times itself.”", "“Same number of rows and columns?”"],
    routine="Build or draw the array, check rows = columns, write ___ × ___ = ___, then ___².",
    route=["Grow squares: 1, 4, 9, 16.", "3 × 3 = 9 = 3².", "12 makes rectangles: not square.", "5² = 25.", "Spot Tiny: 6² is 36, not 12."],
    ido_watch=["<b>Writes 3² = 6:</b> “The small 2 means 3 × 3.”", "<b>Says 12 is square (3 × 4):</b> “Same number of rows and columns?”"],
    talk="Partner A says a number 1 to 10; partner B says its square: “___ squared is ___.”",
    wedo_watch=["<b>Circles 20:</b> “Is 20 a number times itself?”", "<b>Agrees with Tiny:</b> “6² is 6 times 6.”"],
    stuck="Give square tiles or grid paper: build the square, count the tiles.",
    indep="Check every student's first ★ problem within 2 minutes. Grid paper and multiplication charts on the tables.",
    skip="Protect: square numbers to 10² and the ² sign (★). Leave the garden problem and Explain until secure.",
    exits=["5 × 5 = 5². Shows: links the array to the notation.", "36. Shows: ² is times itself, not × 2."],
    show="True / False: “The array shows 16 is not a square number.” (False: 16 also makes a 4 × 4 square: 4² = 16.)",
    stems="“___ × ___ = ___, so ___ is a square number.” “___ squared is ___.” “___ is not square because ___.”",
    support="Square tiles, grid paper, a multiplication chart (the square numbers run down the diagonal).",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: square number, squared, array.",
                      point="A number times itself makes an array with the same rows and columns: a square. That is why we call 16 a square number.",
                      ell="Trace the square with a finger: same rows, same columns. Students echo “4 squared is 16”.",
                      student="“4 × 4 = 16, so 16 is a square number.” Rehearse: choral, partner, on your own.",
                      tier2="Build 1, 4, 9, 16 with square tiles.",
                      watch="Students who read 4² as 4 × 2. Response: “The small 2 means times itself.”")

attach(L, {
    "prereq": [
        N("In this problem we recall a fact.", "6 × 6 = 36.", ["Count in 6s: 6, 12, 18, 24, 30, 36."], "Frame: “6 × 6 = ___.”", "Multiplication chart.",
          "Writing 12. Response: “6 groups of 6.”", stuck="Gate: if facts are not secure, give a multiplication chart.", tools=[MC_T(6)]),
        N("In this problem we recall a fact.", "3 × 3 = 9.", ["3 groups of 3."], "Frame: “3 × 3 = ___.”", "Counters.", "Writing 6. Response: “3 groups of 3.”",
          tools=[MC_T(3)]),
        N("In this problem we count squares.", "4 rows of 4: 4 × 4 = 16.", ["Count the rows: 4.", "4 in each row.", "4 × 4 = 16."], "Frame: “___ rows of ___.”",
          "Point to each row.", "Counting the outside only (12). Response: “Count every square.”", tools=[ARR_T(4, 4)]),
    ],
    "ido": [
        N("In this problem we write a square number.", "3 rows of 3 is a square: 3 × 3 = 9, written 3².", ["Rows: 3. Columns: 3.", "3 × 3 = 9.", "3² = 9."],
          "Point to the small 2: “times itself”.", "Square tiles.", "Writing 3² = 6. Response: “The small 2 means 3 × 3.”", say="“Same number of rows and columns?”",
          tools=[ARR_T(3, 3)]),
        N("In this problem we test 12.", "12 makes 3 × 4 and 2 × 6: rectangles. 3 × 3 = 9 and 4 × 4 = 16 jump over 12, so 12 is not square.",
          ["Try arrays of 12.", "None is a square.", "Circle No."], "Frame: “12 is not square because ___.”", "12 square tiles: try to make a square.",
          "Saying Yes (3 × 4). Response: “Are the rows and columns the same?”", student="“A square has the same rows and columns.”", tools=[ARR_T(3, 4)]),
    ],
    "wedo": [
        N("In this problem we find 5².", "5 × 5 = 25.", ["5² = 5 × 5.", "25."], "Partners say “5 squared is 25.”", "Grid paper.",
          "Writing 10. Response: “5 times itself.”", tools=[ARR_T(5, 5)]),
        N("In this problem we circle all the square numbers.", "16 = 4 × 4 and 25 = 5 × 5. 20 and 30 are not.", ["Check each one.", "Circle 16 and 25."],
          "Frame: “___ is ___ × ___.”", "Multiplication chart diagonal.", "Circling 20 (even). Response: “Is 20 a number times itself?”", tools=[MC_T(5)]),
        N("In this problem we check Tiny.", "6² = 6 × 6 = 36. Tiny did 6 × 2 = 12.", ["6² = 6 × 6.", "36.", "Circle False."], "Frame: “Tiny did ___. It should be ___.”",
          "Grid paper: 6 by 6.", "Agreeing. Response: “What does the small 2 mean?”", tools=[ARR_T(6, 6)]),
    ],
    "youdo": [
        N("In this problem we write a square number.", "5 × 5 = 25 = 5².", ["Count rows and columns.", "Multiply."], "Frame: “5 × 5 = ___.”", "Grid.",
          "Writing 10. Response: “5 rows of 5.”", tell="“Same rows and columns.”", tools=[ARR_T(5, 5)]),
        N("In this problem we find 2 squares.", "2² = 4; 7² = 49.", ["2 × 2.", "7 × 7."], "Frame: “___ squared is ___.”", "Multiplication chart.",
          "Writing 14 for 7². Response: “7 times itself.”", tell="“The small 2 means times itself.”", tools=[MC_T(7)]),
        N("In this problem we continue the pattern.", "4² = 16, 5² = 25.", ["1², 2², 3², 4², 5², 6².", "Write 16 and 25."], "Frame: “Next is ___ × ___.”",
          "Square tiles.", "Adding 5 each time. Response: “Which square comes next?”", tell="“1 × 1, 2 × 2, 3 × 3 ...”", tools=[MC_T(4)]),
        N("In this problem we choose 8².", "8 × 8 = 64.", ["8² = 8 × 8.", "Circle b)."], "Frame: “8² = ___.”", "Multiplication chart.",
          "Circling 16 (8 × 2). Response: “8 times itself.”", tell="“Not × 2.”", tools=[MC_T(8)]),
        N("In this problem we check 3 facts.", "9² = 81 (True); 10² = 100, not 20 (False); 4² = 16 (True).", ["Work out each.", "Circle."],
          "Frame: “This is false because ___.”", "Multiplication chart.", "Circling True for 10² = 20. Response: “10 × 10?”", tell="“Check each line.”", tools=[MC_T(10)]),
        N("In this problem we test 30.", "5 × 5 = 25 and 6 × 6 = 36; 30 is between, so it is not square.", ["5 × 5 = 25.", "6 × 6 = 36.", "Circle No."],
          "Frame: “30 is between ___ and ___.”", "Grid paper.", "Saying Yes (5 × 6). Response: “Same number twice?”", tell="“Find the squares on each side.”",
          tools=[ARR_T(5, 6)]),
        N("In this problem we tile a garden.", "9² = 81 square meters, so 81 tiles; 81 − 50 = 31 more.", ["9 × 9 = 81.", "81 − 50 = 31.", "Write 31 tiles."],
          "Pre-teach “tile”, “square meter”. Frame: “___ more tiles are needed.”", "Grid paper: 9 by 9.", "Stopping at 81. Response: “50 are already down.”",
          tell="“2 steps: square, then subtract.”", reveals="Uses a square number in a story. Skip if overloaded.", tools=[GRID_T(9, 9)]),
        N("In this problem we explain 16.", "4 × 4 = 16: 4 rows of 4 make a square array.", ["Find the number times itself.", "4 × 4 = 16."],
          "Frame: “16 is ___ × ___, the same number twice.”", "Square tiles.", "Writing 2 × 8. Response: “That is a rectangle. Same number twice?”",
          tell="“Draw the square.”", reveals="Explains with an array. Skip if overloaded.", tools=[ARR_T(4, 4)]),
    ],
    "exit": [
        N("In this problem we test 25.", "5 × 5 = 5² = 25.", ["Same number twice."], "Read the question aloud.", "Read aloud; no prompting.",
          "Writing 5 × 2. Note it.", reveals="Links the array to the notation."),
        N("In this problem we find 6².", "6 × 6 = 36; Tiny did 6 × 2.", ["Times itself."], "Read the question aloud.", "Read aloud.",
          "Writing 12. Note it.", reveals="² is times itself."),
    ],
})
