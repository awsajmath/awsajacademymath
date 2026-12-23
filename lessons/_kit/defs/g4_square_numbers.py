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
        dict(prompt="Khadija says: “4² = 8.” Circle True or False.", work=TF + fr(SQ(4) + " = 4 × 4 = {B}"), a="False. 4² = 16."),
    ],
    youdo=[
        dict(stars=1, prompt="Write the square number.", svg=sqgrid(5, cell=36), work=P2("5 × 5 = {B}", SQ(5) + " = {B}"), a="25; 25"),
        dict(stars=1, prompt="Find the square numbers.", work=P2(SQ(2) + " = {B}", SQ(7) + " = {B}"), a="4; 49"),
        dict(stars=1, prompt="Complete the square numbers.", work=fr("1, 4, 9, {B}, {B}, 36"), a="16, 25"),
        dict(stars=2, prompt="Which is 8²? Circle.", work=mc(["16", "64", "82", "88"]), a="b) 64"),
        dict(stars=2, prompt="Circle True or False.", work=tf_rows(SQ(9) + " = 81", SQ(10) + " = 20", SQ(1) + " = 1"), a="True, False (100), True"),
        dict(stars=2, prompt="Is 30 a square number? Circle.", work=YN + P2("5 × 5 = {B}", "6 × 6 = {B}"), a="No. 25 and 36: 30 is between them."),
        dict(stars=3, prompt="A square garden is 9 m long and 9 m wide. 1 tile covers 1 square meter. 50 tiles are already on the garden. How many more tiles are needed?",
             work=frs(SQ(9) + " = {B} tiles", "{B} − 50 = {B} tiles"), a="81; 31 tiles", multistep=True),
        dict(stars=3, prompt="Explain why 16 is a square number.", work=fr("{B} × {B} = 16"), a="4 × 4 = 16: 4 rows of 4 make a square.", multistep=True),
    ],
    exit=[
        dict(wide=True, prompt="Is 25 a square number? Complete.", work=fr("25 = {B} × {B} = {B}²"), a="5 × 5 = 5². Yes."),
        dict(wide=True, prompt="Find 6². Nasser says 12. Is Nasser right?", work=fr(SQ(6) + " = {B} × {B} = {B}"), a="6 × 6 = 36. No, Nasser did 6 × 2."),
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
    route=["Grow squares: 1, 4, 9, 16.", "3 × 3 = 9 = 3².", "12 makes rectangles: not square.", "5² = 25.", "Spot Khadija: 4² is 16, not 8."],
    ido_watch=["<b>Writes 3² = 6:</b> “The small 2 means 3 × 3.”", "<b>Says 12 is square (3 × 4):</b> “Same number of rows and columns?”"],
    talk="Partner A says a number 1 to 10; partner B says its square: “___ squared is ___.”",
    wedo_watch=["<b>Circles 20:</b> “Is 20 a number times itself?”", "<b>Agrees with Khadija:</b> “4² is 4 times 4.”"],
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
        N("In this problem we check Khadija.", "4² = 4 × 4 = 16. Khadija did 4 × 2 = 8.", ["4² = 4 × 4.", "16.", "Circle False."], "Frame: “Khadija did ___. It should be ___.”",
          "Grid paper: 4 by 4.", "Agreeing. Response: “What does the small 2 mean?”", tools=[ARR_T(4, 4)]),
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
        N("In this problem we check 3 facts.", "9² = 81 (True); 10² = 100, not 20 (False); 1² = 1 × 1 = 1 (True).", ["Work out each.", "Circle."],
          "Frame: “This is false because ___.”", "Multiplication chart.", "Circling True for 10² = 20. Response: “10 × 10?”", tell="“Check each line.”", tools=[MC_T(10)]),
        N("In this problem we test 30.", "5 × 5 = 25 and 6 × 6 = 36; 30 is between, so it is not square.", ["5 × 5 = 25.", "6 × 6 = 36.", "Circle No."],
          "Frame: “30 is between ___ and ___.”", "Grid paper.", "Saying Yes (5 × 6). Response: “Same number twice?”", tell="“Find the squares on each side.”",
          tools=[ARR_T(5, 6)]),
        N("In this problem we tile a garden.", "9² = 81 square meters, so 81 tiles; 81 − 50 = 31 more.", ["9 × 9 = 81.", "81 − 50 = 31.", "Write 31 tiles."],
          "Pre-teach “tile”, “square meter”. Frame: “___ more tiles are needed.”", "Grid paper: 9 by 9.", "Stopping at 81. Response: “50 tiles are already on the garden.”",
          tell="“2 steps: square, then subtract.”", reveals="Uses a square number in a story. Skip if overloaded.", tools=[GRID_T(9, 9)]),
        N("In this problem we explain 16.", "4 × 4 = 16: 4 rows of 4 make a square array.", ["Find the number times itself.", "4 × 4 = 16."],
          "Frame: “16 is ___ × ___, the same number twice.”", "Square tiles.", "Writing 2 × 8. Response: “That is a rectangle. Same number twice?”",
          tell="“Draw the square.”", reveals="Explains with an array. Skip if overloaded.", tools=[ARR_T(4, 4)]),
    ],
    "exit": [
        N("In this problem we test 25.", "5 × 5 = 5² = 25.", ["Same number twice."], "Read the question aloud.", "Read aloud; no prompting.",
          "Writing 5 × 2. Note it.", reveals="Links the array to the notation."),
        N("In this problem we find 6².", "6 × 6 = 36; Nasser did 6 × 2.", ["Times itself."], "Read the question aloud.", "Read aloud.",
          "Writing 12. Note it.", reveals="² is times itself."),
    ],
})


# ---------- QA qw5 b07 (27 Nov): tools pre-loaded, Visual / concrete support cards, warm-up teacher wording ----------
from lessons import _gd as _gd0


def _qa(p, tools, concrete, visual, say, ideas=None):
    """this problem's pre-loaded tools first in its note, then the Visual / concrete support card."""
    import re as _re
    g = _re.sub(r'^<div class="gtools"[^>]*></div>', '', str(p.get("guide", "")))
    p["guide"] = _gd0(tools=tools) + g + _gd0(support=dict(concrete=concrete, visual=visual, say=say, ideas=ideas, tools=tools))


def _sq(n):
    return (["Take square tiles.", f"Make {n} rows of {n}.", f"Count the tiles: {n * n}."],
            ["Draw a square on grid paper, " + f"{n} squares along each side.", f"Count {n} rows of {n}.", f"Write {n} × {n} = {n * n}."])


_SUP = {
    "prereq": [
        ([MC_T(6), ARR_T(6, 6)], *_sq(6), "“6 groups of 6. Count in 6s: 6, 12, 18, 24, 30, 36.”"),
        ([MC_T(3), ARR_T(3, 3)], *_sq(3), "“3 groups of 3 is 9.”"),
        ([ARR_T(4, 4)], ["Build the picture with 16 square tiles.", "Count one row: 4.", "Count the rows in 4s: 4, 8, 12, 16."],
         ["Ring each row in the picture.", "Write 4 next to each ring.", "4 + 4 + 4 + 4 = 16."], "“Count the rows, not one square at a time.”"),
    ],
    "ido": [
        ([ARR_T(3, 3)], *_sq(3), "“Same rows and columns: a square. 3² = 3 × 3 = 9.”"),
        ([ARR_T(3, 4), ARR_T(2, 6), ARR_T(4, 4)],
         ["Take 12 square tiles.", "Make 3 rows of 4, then 2 rows of 6.", "Try 3 rows of 3 (9) and 4 rows of 4 (16): no square uses exactly 12."],
         ["Draw the 3 by 3 square (9) and the 4 by 4 square (16).", "12 is between 9 and 16.", "So 12 makes no square."],
         "“A square needs the same number of rows and columns. 12 cannot do that.”"),
    ],
    "wedo": [
        ([ARR_T(5, 5)], *_sq(5), "“5² is 5 rows of 5: 25.”"),
        ([MC_T(5), ARR_T(4, 4), ARR_T(5, 5)],
         ["Take 16 tiles: make a 4 by 4 square.", "Take 20 tiles: try. 4 by 5 is a rectangle.", "Do the same for 25 and 30."],
         ["Shade the diagonal of a multiplication chart: 1, 4, 9, 16, 25, 36.", "Find 16, 20, 25, 30.", "Circle the ones on the diagonal."],
         "“Square numbers sit on the diagonal of the multiplication chart.”"),
        ([ARR_T(4, 4), ARR_T(4, 2)],
         ["Make 4 × 2 with tiles: 8. It is a rectangle.", "Make 4 × 4 with tiles: 16. It is a square.", "4² is the square: 16."],
         ["Draw 4 by 2 and 4 by 4 on grid paper.", "Which one is a square?", "4² = 16, so Khadija is false."],
         "“The small 2 means 4 times itself, not 4 times 2.”"),
    ],
    "youdo": [
        ([ARR_T(5, 5)], *_sq(5), "“5 rows of 5 is a square: 5² = 25.”"),
        ([ARR_T(2, 2), ARR_T(7, 7)], ["Make 2 rows of 2 tiles: 4.", "Make 7 rows of 7 tiles.", "Count in 7s: 49."],
         ["Draw 2 by 2 and 7 by 7 squares.", "Count rows: 7, 14, 21, 28, 35, 42, 49.", "Write 4 and 49."],
         "“Each number times itself.”"),
        ([ARR_T(4, 4), ARR_T(5, 5)], ["Build squares 1 by 1, 2 by 2, 3 by 3.", "Build the next: 4 by 4 = 16.", "Then 5 by 5 = 25."],
         ["Draw the growing squares: 1, 4, 9.", "Draw 4 by 4 and 5 by 5.", "Check: 6 by 6 = 36."],
         "“The squares grow by one row and one column each time.”"),
        ([MC_T(8), ARR_T(8, 8)], *_sq(8), "“8² is 8 × 8, not 8 × 2.”"),
        ([MC_T(10), ARR_T(10, 10), ARR_T(9, 9)],
         ["Build 9 by 9 on grid paper: 81.", "Build 10 by 10: 100, not 20.", "1 by 1 is one tile: 1."],
         ["Draw each square.", "Count the squares.", "Circle True or False for each."],
         "“10² is 10 rows of 10: 100.”"),
        ([ARR_T(5, 5), ARR_T(6, 6), ARR_T(5, 6)],
         ["Take 30 tiles.", "Try 5 by 5: 5 tiles left over. Try 6 by 6: 6 tiles short.", "5 by 6 is a rectangle: 30 is not square."],
         ["Draw 5 by 5 (25) and 6 by 6 (36).", "Mark 25, 30, 36 on a number line.", "30 is between two square numbers."],
         "“30 is between 25 and 36, so it is not a square number.”"),
        ([GRID_T(9, 9), {"k": "barmodel", "mode": "partwhole", "whole": 81, "parts": [50, "?"], "answer": 31}],
         ["Shade a 9 by 9 square on grid paper: 81 tiles.", "Cross out 50 tiles: they are already on.", "Count the rest: 31."],
         ["Draw a bar of 81.", "Split it: 50 and ?.", "81 − 50 = 31."],
         "“First the whole garden, 9 × 9. Then take away the 50 tiles already on.”"),
        ([ARR_T(4, 4), ARR_T(2, 8)], ["Take 16 tiles.", "Make 2 rows of 8: a rectangle.", "Make 4 rows of 4: a square."],
         ["Draw 4 by 4 on grid paper.", "Write 4 × 4 = 16.", "Same rows and columns: square."],
         "“16 makes a square array, 4 by 4.”"),
    ],
    "exit": [
        ([ARR_T(5, 5)], *_sq(5), "“25 is 5 × 5, so 25 = 5².”"),
        ([ARR_T(6, 6), ARR_T(6, 2)], ["Make 6 × 2 with tiles: 12, a rectangle.", "Make 6 × 6: 36, a square.", "6² is the square."],
         ["Draw 6 by 2 and 6 by 6.", "Count the square: 36.", "Nasser is wrong."],
         "“6² is 6 times itself: 36.”"),
    ],
}
for _k, _rows in _SUP.items():
    for _p, (_t, _c, _v, _s) in zip(L[_k], _rows):
        _qa(_p, _t, _c, _v, _s)

L["warm4_guides"] = [
    _gd0(intro="In this box we recall a multiplication fact.", steps=["Read 6 × 8.", "Use 5 × 8 = 40, then 1 more 8.", "Write 48."],
         point="6 × 8 is 6 groups of 8: 5 groups is 40, one more group is 48.",
         ell="Frame: “6 times 8 is ___.”", tier2="Multiplication chart: column 8, down to row 6.",
         watch="Writing 46 or 56. Response: “5 eights is 40. Add one more 8.”", tools=[{"k": "multchart", "col": 8, "row": 6}],
         support=dict(concrete=["Make 6 rows of 8 cubes.", "Count 5 rows: 40.", "Add 1 row: 48."],
                      visual=["Draw a 6 by 8 array.", "Split after 5 rows.", "40 + 8 = 48."],
                      say="“Use a fact you know: 5 eights, then one more 8.”", tools=[{"k": "array", "rows": 6, "cols": 8, "split": 5, "showTotal": True}])),
    _gd0(intro="In this box we convert quarts to pints.", steps=["1 quart = 2 pints.", "4 quarts = 4 × 2 pints.", "Write 8."],
         point="A pint is smaller, so there are more pints: 2 for each quart.",
         ell="Frame: “4 quarts equal ___ pints.”", tier2="Conversion table quarts and pints.",
         watch="Writing 2 or 6. Response: “Each quart is 2 pints. How many quarts?”", tools=[{"k": "convert", "pair": "qt-pt", "rows": [1, 2, 3, 4]}],
         support=dict(concrete=["Use 4 big cups for quarts.", "Put 2 small cups by each big cup.", "Count the small cups: 8."],
                      visual=["Draw 4 boxes for quarts.", "Split each box in 2: pints.", "Count the parts: 8."],
                      say="“1 quart is 2 pints. 4 quarts is 4 lots of 2.”", tools=[{"k": "convert", "pair": "qt-pt", "rows": [1, 2, 3, 4]}])),
    _gd0(intro="In this box we find the perimeter of a rectangle.", steps=["Sides: 5, 3, 5, 3.", "5 + 3 + 5 + 3 = 16.", "Write 16 cm."],
         point="Perimeter is the distance all the way around: add all 4 sides.",
         ell="Frame: “The perimeter is ___ cm.”", tier2="Draw the rectangle and label all 4 sides.",
         watch="Writing 8 (2 sides) or 15 (area). Response: “Go all the way around: 4 sides.”", tools=[{"k": "grid", "cols": 7, "rows": 5}],
         support=dict(concrete=["Make a 5 by 3 rectangle with cubes or on a geoboard.", "Walk a finger around the edge.", "Count the unit lengths: 16."],
                      visual=["Draw the rectangle on 1 cm grid paper.", "Label 5, 3, 5, 3.", "Add the sides: 16 cm."],
                      say="“Perimeter: all the way around, 4 sides.”", tools=[{"k": "grid", "cols": 7, "rows": 5}])),
    _gd0(intro="In this box we round to the nearest 100.", steps=["4,637 is between 4,600 and 4,700.", "Look at the tens: 3.", "Less than 5: round down to 4,600."],
         point="We find the 2 hundreds it is between and choose the closer one; 4,637 is closer to 4,600.",
         ell="Frame: “4,637 rounds to ___.”", tier2="Number line 4,600 to 4,700.",
         watch="Writing 4,700 or 4,640. Response: “Which hundred is closer?”",
         tools=[{"k": "numberline", "from": 4600, "to": 4700, "step": 10, "labels": [4600, 4650, 4700], "marks": [4637]}],
         support=dict(concrete=["Make 4,637 with place value counters.", "Look at the tens: 3 tens.", "3 tens is less than half of 100: round down."],
                      visual=["Draw a number line 4,600 to 4,700.", "Mark 4,650 halfway.", "Mark 4,637: closer to 4,600."],
                      say="“4,637 is closer to 4,600 than to 4,700.”",
                      tools=[{"k": "numberline", "from": 4600, "to": 4700, "step": 10, "labels": [4600, 4650, 4700], "marks": [4637]}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]):   # render_site.py reads each warm-up box's note from warm4[i]["guide"]
    _w["guide"] = _g

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 4 CCSS: Square numbers (exponents) are Grade 6 (6.EE.A.1)."
