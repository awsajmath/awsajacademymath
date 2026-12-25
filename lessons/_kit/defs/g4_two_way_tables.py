"""Grade 4 · Two-way tables.
Sources: WRM Y5 Spring Block 5 (Statistics) Step 4 teaching slides and its Guide D teaching guide (Curriculum Hub).
A two-way table shows 2 things about each item: every cell has a row label AND a column heading ("Where the ___
column meets the ___ row, it shows ___."). The Total row and column check the parts: a missing part = total − the
known parts; a missing total = add along the row or down the column. The grand total is counted once. Multi-step
problems (4.OA.A.3): read 2 cells, then add or subtract. Test formats: 3-option multiple choice, True / False,
"Explain why", multi-step problems with their own working grid. Pictures are our own. Year build yb60."""
from defs._yb60 import (N, attach, finish_warm, guide, gd, big, fr, frs, choices, TF, wq, Wm, calc, mc, ttable)

HB = ["", "Boys", "Girls", "Total"]
CLUBS = ttable(HB, [["Football", 14, 6, 20], ["Art", 5, 11, 16], ["Total", 19, 17, 36]])
CLUBS_A = ttable(HB, [["Football", 14, "a", 20], ["Art", 5, 11, 16], ["Total", 19, 17, 36]])
CLUBS_B = ttable(HB, [["Football", 14, 6, 20], ["Art", 5, 11, 16], ["Total", "b", 17, 36]])
LUNCH = ttable(["", "Rice", "Pasta", "Total"], [["Class 4A", 15, 9, 24], ["Class 4B", "a", 12, 25], ["Total", "b", 21, 49]], cw=[150, 100, 110, 100])
TRIP = ttable(["", "Bus", "Car", "Total"], [["Boys", 18, 7, 25], ["Girls", 13, 12, 25], ["Total", 31, 19, 50]], cw=[110, 100, 100, 100])
TRIP_GAP = ttable(["", "Bus", "Car", "Total"], [["Boys", 18, None, 25], ["Girls", None, 12, 25], ["Total", 31, None, 50]], cw=[110, 100, 100, 100])
FRUIT = ttable(["", "Apple", "Banana", "Total"], [["Grade 3", 22, 18, 40], ["Grade 4", 16, 29, 45], ["Total", 38, 47, 85]], cw=[130, 105, 145, 100])
SWIM = ttable(["", "Can swim", "Cannot swim", "Total"], [["Boys", 21, "a", 30], ["Girls", "b", 6, 30], ["Total", 45, 15, 60]], cw=[110, 150, 180, 100])
GAMES = ttable(["", "Chess", "Puzzles", "Total"], [["Boys", None, None, 20], ["Girls", None, 8, None], ["Total", 19, None, 40]], cw=[105, 105, 120, 95])
SPORT = ttable(["", "Running", "Swimming", "Total"], [["Boys", 13, 7, 20], ["Girls", 9, "a", 22], ["Total", 22, "b", 42]], cw=[110, 150, 160, 100])
PETS = ttable(["", "Cat", "Dog", "Total"], [["Class 4A", 11, 8, 19], ["Class 4B", "a", 10, 26], ["Total", "b", 18, 45]], cw=[150, 100, 100, 100])
WALK = ttable(["", "Bus", "Walk", "Total"], [["Boys", 16, None, 24], ["Girls", None, 11, 26], ["Total", 31, None, 50]], cw=[110, 100, 100, 100])
SMALL = ttable(["", "Red", "Blue"], [["Pens", 12, 8], ["Pencils", 5, 9]], cw=[150, 100, 100])

WARM4 = [
    calc("8 × 9 =", "72", "Multiply", "fluency"),
    Wm(wq("The bus leaves at 9:15. The trip takes 25 minutes. When does it arrive?", None, "{B}"), "9:40", "9:15 + 25 minutes?", "Schedules", "last week"),
    calc("180° − 95° =", "85°", "Angles", "last week"),
    calc("450 + 375 =", "825", "Addition", "last term"),
]

L = dict(
    id="G4_Two_way_tables", warm_h=30, check_h=46,
    tools=["barmodel", "column", "grid"],
    grade="Grade 4",
    title="Two-way tables",
    ican="I can read and complete two-way tables.",
    ccss="4.OA.A.3",
    wrm="WRM Year 5 · Spring Block 5 · Step 4",
    prereq=[
        dict(q=wq("How many blue pencils?", SMALL, "{B}"), a="9", slide="Blue pencils: ___"),
        dict(q='<p class="big">100 − 66 =</p>', a="34", slide="100 − 66 = ___", calc=True),
        dict(q='<p class="big">14 + 5 =</p>', a="19", slide="14 + 5 = ___", calc=True),
    ],
    intro=dict(
        vocab=[("two-way table", "a table that shows 2 things about each item"), ("row", "it goes across"), ("column", "it goes down")],
        svg=CLUBS,
        rule="Find the row. Find the column. Read the cell where they meet. Total − the known parts = the missing part.",
        stem="Where the ___ column meets the ___ row, it shows ___.",
    ),
    ido=[
        dict(prompt="How many girls go to Art club?", svg=CLUBS, work=fr("{B} girls"), a="11",
             notes="Find the Girls column. Find the Art row. Where they meet: 11. 11 girls go to Art club."),
        dict(prompt="Find the missing number a.", svg=CLUBS_A, work=fr("a = 20 − 14 = {B}"), a="6",
             notes="The Football row: 14 boys and a girls make 20. a = 20 − 14 = 6. Check: 14 + 6 = 20."),
        dict(prompt="Find the missing total b.", svg=CLUBS_B, work=fr("b = 14 + 5 = {B}"), a="19",
             notes="b is the total of the Boys column: 14 + 5 = 19. Check the grand total: 19 + 17 = 36."),
    ],
    wedo=[
        dict(prompt="How many girls go by car?", svg=TRIP, work=fr("{B} girls"), a="12"),
        dict(prompt="Find a and b.", svg=LUNCH, work=frs("a = 25 − 12 = {B}", "b = 15 + {B} = {B}"), a="13; 13, 28",
             notes="Class 4B row: a = 25 − 12 = 13. Rice column: 15 + 13 = 28. Check: 28 + 21 = 49."),
        dict(prompt="Asma says: “36 + 36 = 72 children go to clubs.” Circle True or False.", svg=CLUBS, work=TF,
             a="False. The grand total is 36. We count it once."),
        dict(prompt="Complete the table.", svg=WALK, work="", a="Boys walk 8; girls by bus 15; walk total 19"),
    ],
    youdo=[
        dict(stars=1, prompt="How many children in Grade 4 like bananas?", svg=FRUIT, work=fr("{B}"), a="29"),
        dict(stars=1, prompt="How many children like apples altogether?", svg=FRUIT, work=fr("{B}"), a="38"),
        dict(stars=1, prompt="Find the missing number a.", svg=SWIM, work=fr("a = 30 − 21 = {B}"), a="9"),
        dict(stars=2, prompt="Find the missing number b.", svg=SWIM, work=fr("b = {B}"), a="24"),
        dict(stars=2, prompt="Find a and b.", svg=PETS, work=frs("a = {B}", "b = {B}"), a="16; 27"),
        dict(stars=2, prompt="How many more Grade 4 children like bananas than apples? Circle.", svg=FRUIT, work=mc(["7", "13", "29"]), a="b) 13"),
        dict(stars=3, prompt="Complete the table. 40 children play games. 19 play chess. 20 are boys. 8 girls do puzzles.", svg=GAMES,
             work=True, multistep=True, a="Girls total 20; girls chess 12; boys chess 7; boys puzzles 13; puzzles total 21"),
        dict(stars=3, prompt="Mo says: “The table shows 72 children.” Explain why Mo is wrong.", svg=CLUBS,
             work=frs("The grand total is {B}.", "Mo added the totals {B} times."), a="36; 2"),
    ],
    exit=[
        dict(wide=True, prompt="How many boys go by bus?", svg=TRIP, work=fr("{B} boys"), a="18"),
        dict(wide=True, prompt="Find a and b.", svg=SPORT, work=frs("a = {B}", "b = {B}"), a="13; 20"),
    ],
)
L["student_intro"] = "In this lesson we will read two-way tables. We will find missing numbers with the totals."
finish_warm(L, WARM4, "Give a multiplication chart for box 1, a clock for box 2, a number line to 180 for box 3 and column paper for box 4.")

L["guide_src"] = "Guide D · WRM Y5 · Spring · Block 5 · Step 4 · Two-way tables"
L["guide_url"] = "https://drive.google.com/file/d/1RX7iO_yMlH80iUdOM4Br8CvIWi8I_-59/view"
L["guide"] = guide(
    one="A two-way table shows 2 things about each item, so every cell is fixed by its row AND its column: “Where the ___ column meets the ___ row, it shows ___.”",
    dnm="Point to both labels before reading a cell. Missing part = total − known parts. The grand total is counted once, not twice.",
    model="Shade the row and the column; read the cell where they meet. The Total row and column check the parts.",
    avoid="Adding the row totals AND the column totals (that doubles the grand total). Reading the wrong row.",
    strands=["multiply (fluency)", "schedules (last week)", "angles (last week)", "addition (last term)"],
    checks=["Read 1 cell: 9 blue pencils.", "100 − 66 = 34.", "14 + 5 = 19."],
    gate="if students cannot name the row and the column of a cell, practice with a finger on the row, sliding to the column, first.",
    vocab=[("two-way table", "a table that shows 2 things about each item"), ("row", "it goes across"), ("column", "it goes down")],
    words=["“Which row? Which column? Read the cell where they meet.”", "“What does 11 mean here?”", "“The parts add up to the total.”",
           "“Total take away the part you know.”"],
    routine="Name the headings, put one finger on the row and one on the column, slide to meet, say the stem, then use the totals for missing cells.",
    route=["Name the column headings and row labels.", "Read one cell: column meets row.", "Show the Total row and column: parts add to the total.",
           "Missing part: total − known parts.", "Missing total: add along a row or down a column.", "Then complete a table from clues and reason."],
    ido_watch=["<b>Reads the Boys column for girls:</b> “Put one finger on Girls. Slide down to Art.”",
               "<b>Adds 20 + 14 for a:</b> “20 is the total. Is a bigger or smaller than the total?”"],
    talk="Partner A says the row and column; partner B reads the cell and says the full stem.",
    wedo_watch=["<b>Agrees with Asma (72):</b> “The rows and the columns count the same children.”",
                "<b>Fills a blank before its row has 2 numbers:</b> “Find a row or column with only 1 gap first.”"],
    stuck="Give a card to slide along the row; color the row and the column; use a bar model: total on top, parts below.",
    indep="Check every student's first ★ problem within 2 minutes. Read each question aloud. Rulers out to follow rows.",
    skip="Protect: read a cell and find a missing part. Leave the clues table and the explaining ★★★ problems until reading is secure.",
    exits=["18: reads the Boys row, Bus column.", "a = 22 − 9 = 13, b = 7 + 13 = 20: uses the totals."],
    show="“A student wrote b = 42 − 22 = 20. Is that right too?” (Yes: the Total row gives the same answer.)",
    stems="“Where the ___ column meets the ___ row, it shows ___.” “The total is ___, so the missing part is ___ − ___ = ___.”",
    support="A card or ruler to follow rows, colored pencils, a bar model, the column tool.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: two-way table, row, column.",
                      point="Each number in a two-way table answers 2 questions at once (who and what), so we need both labels to know what it means.",
                      ell="Sweep a hand across: “row”. Sweep a hand down: “column”. Students copy the gestures and say the words.",
                      student="“Where the Girls column meets the Art row, it shows 11.” Rehearse: choral, partner, on your own.",
                      tier2="Sort shape cards by 2 things (color and shape) into a 2 by 2 grid; count each box. That is a two-way table.",
                      watch="Students who read only the row. Response: “Which column? Both labels tell us what it means.”")

attach(L, {
    "prereq": [
        N("In this problem we read a table.", "Blue column, Pencils row: 9.", ["Find Blue.", "Find Pencils.", "Read 9."], "Frame: “There are 9 blue pencils.”",
          "Slide a finger along the row.", "Writing 8. Response: “Is that pens or pencils?”", tools=[{"k": "grid", "cols": 3, "rows": 3}]),
        N("In this problem we subtract from 100.", "66 + 4 = 70, 70 + 30 = 100: 34.", ["66 to 70: 4.", "70 to 100: 30.", "4 + 30 = 34."], "Frame: “100 − 66 = 34.”",
          "Count on with a number line.", "Writing 44. Response: “Count on to 70 first.”", tools=[{"k": "numberline", "from": 60, "to": 100, "step": 2}]),
        N("In this problem we add.", "14 + 5 = 19.", ["14 + 5.", "Write 19."], "Frame: “14 + 5 = 19.”", "Count on 5 from 14.", "Writing 18. Response: “Count on again.”",
          tools=[{"k": "numberline", "from": 10, "to": 20}]),
    ],
    "ido": [
        N("In this problem we read a cell.", "The Girls column and the Art row meet at 11, so 11 girls go to Art.", ["Find the Girls column.", "Find the Art row.", "Read where they meet: 11."],
          "Frame: “Where the Girls column meets the Art row, it shows 11.”", "Two fingers: one on Girls, one on Art; slide them to meet.", "Reading 5. Response: “That is the Boys column.”",
          say="“Which row? Which column?”", tools=[{"k": "grid", "cols": 4, "rows": 4}]),
        N("In this problem we find a missing part.", "In the Football row, 14 boys and a girls make 20, so a = 20 − 14 = 6.", ["Find the row with a.", "Total 20, part 14.", "20 − 14 = 6."],
          "Frame: “The total is 20, so a = 20 − 14 = 6.”", "Bar model: whole 20, parts 14 and ?.", "Writing 34 (20 + 14). Response: “Is a part bigger than its total?”",
          tools=[{"k": "barmodel", "mode": "partwhole", "whole": 20, "parts": [14, "?"]}]),
        N("In this problem we find a missing total.", "b is the Boys total: 14 + 5 = 19; check 19 + 17 = 36.", ["b is in the Total row, Boys column.", "Add the boys: 14 + 5.", "Check with 36."],
          "Frame: “b = 14 + 5 = 19.”", "Color the Boys column.", "Writing 20 (row total). Response: “Which column is b in?”",
          tools=[{"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [14, 5]}]),
    ],
    "wedo": [
        N("In this problem we read a cell.", "Girls row, Car column: 12.", ["Find Girls.", "Find Car.", "Read 12."], "Frame: “Where the Car column meets the Girls row, it shows 12.”",
          "Two fingers to meet.", "Reading 13. Response: “Bus or car?”", tools=[{"k": "grid", "cols": 4, "rows": 4}]),
        N("In this problem we find a part, then a total.", "First a = 25 − 12 = 13 from the row; then the Rice total b = 15 + 13 = 28.", ["a: row total − 12.", "b: 15 + a.", "Check: 28 + 21 = 49."],
          "Frame: “a = 13, so b = 15 + 13 = 28.”", "Find b only after a.", "Writing b = 15. Response: “b is a total: add the column.”",
          tools=[{"k": "barmodel", "mode": "partwhole", "whole": 25, "parts": ["?", 12]}]),
        N("In this problem we check Asma.", "The row totals and the column totals count the same 36 children, so we do not add them twice.", ["Grand total: 36.", "Rows give 36. Columns give 36.", "Circle False."],
          "Frame: “False. The grand total is 36.”", "Count children in rows, then in columns: same children.", "Circling True. Response: “Are there new children in the columns?”", tools=[{"k": "grid", "cols": 4, "rows": 4}]),
        N("In this problem we complete a table.", "Start with a line that has only 1 gap: boys walk = 24 − 16 = 8; girls by bus = 31 − 16 = 15; walk total = 8 + 11 = 19.", ["Boys row: 24 − 16 = 8.", "Bus column: 31 − 16 = 15.", "Walk column: 8 + 11 = 19."],
          "Frame: “This row has 1 gap, so ___ − ___ = ___.”", "Check off each line when it adds up.", "Starting with a line with 2 gaps. Response: “Find a line with 1 gap.”",
          tools=[{"k": "barmodel", "mode": "partwhole", "whole": 24, "parts": [16, "?"]}]),
    ],
    "youdo": [
        N("In this problem we read a cell.", "Grade 4 row, Banana column: 29.", ["Grade 4 row.", "Banana column.", "Read 29."], "Frame: “It shows 29.”",
          "Slide a ruler along the row.", "Reading 18. Response: “Which grade?”", tell="“Find the row and the column.”", tools=[{"k": "grid", "cols": 4, "rows": 4}]),
        N("In this problem we read a total.", "Apple column, Total row: 38.", ["Apple column.", "Total row.", "Read 38."], "Frame: “38 children like apples.”",
          "Color the Total row.", "Reading 22. Response: “Altogether means the total.”", tell="“Altogether: use the Total row.”", tools=[{"k": "grid", "cols": 4, "rows": 4}]),
        N("In this problem we find a missing part.", "Boys row: 30 − 21 = 9.", ["Total 30.", "Part 21.", "30 − 21 = 9."], "Frame: “a = 30 − 21 = 9.”", "Bar model.",
          "Writing 51. Response: “a is a part, so it is smaller.”", tell="“Total take away the part.”", tools=[{"k": "barmodel", "mode": "partwhole", "whole": 30, "parts": [21, "?"]}]),
        N("In this problem we find a missing part.", "Can swim column: 45 − 21 = 24 (or girls row 30 − 6 = 24).", ["Use the column: 45 − 21.", "Write 24.", "Check: 24 + 6 = 30."],
          "Frame: “b = 45 − 21 = 24.”", "Bar model.", "Writing 15. Response: “Check the girls row adds to 30.”", tell="“Check with the other total.”",
          tools=[{"k": "barmodel", "mode": "partwhole", "whole": 45, "parts": [21, "?"]}]),
        N("In this problem we find a part and a total.", "Class 4B row: a = 26 − 10 = 16; Cat column: b = 11 + 16 = 27.", ["a: 26 − 10.", "b: 11 + a.", "Check: 27 + 18 = 45."],
          "Frame: “a = 16, so b = 27.”", "Find a first.", "Writing b = 11. Response: “b is a total: add the Cat column.”", tell="“Find a first, then b.”",
          tools=[{"k": "barmodel", "mode": "partwhole", "whole": 22, "parts": [9, "?"]}]),
        N("In this problem we compare 2 cells.", "Grade 4: bananas 29, apples 16; 29 − 16 = 13 more.", ["Read 29 and 16.", "29 − 16 = 13.", "Circle b."], "Frame: “13 more like bananas.”",
          "Compare bar model.", "Circling 29. Response: “How many more: subtract.”", tell="“How many more means subtract.”",
          tools=[{"k": "barmodel", "mode": "compare", "bars": [{"label": "Bananas", "value": 29}, {"label": "Apples", "value": 16}], "diff": "?"}]),
        N("In this problem we complete a table from clues.", "Write each clue in its cell, then fill lines with 1 gap: girls 40 − 20 = 20; girls chess 20 − 8 = 12; boys chess 19 − 12 = 7; boys puzzles 20 − 7 = 13; puzzles 13 + 8 = 21.",
          ["Write 40, 19, 20, 8 in the table.", "Girls total: 40 − 20.", "Girls chess: 20 − 8.", "Then boys chess and puzzles."],
          "Frame: “This line has 1 gap, so ___ − ___ = ___.”", "Check off each clue as you place it.", "Placing 19 in the wrong cell. Response: “19 play chess: the Chess total.”",
          tell="“Place every clue first.”", reveals="Multi-step reasoning with totals. Skip if overloaded.", tools=[{"k": "barmodel", "mode": "partwhole", "whole": 40, "parts": [20, "?"]}]),
        N("In this problem Mo is wrong.", "The rows and the columns count the same 36 children; Mo added the totals 2 times: 36 + 36.", ["Grand total: 36.", "Mo added it twice.", "Write 36 and 2."],
          "Frame: “The grand total is 36. Mo counted the children 2 times.”", "Count the children by row, then by column.", "Writing 72. Response: “Are there 72 different children?”",
          tell="“Find the grand total first.”", reveals="Explains the grand total. Skip if overloaded.", tools=[{"k": "grid", "cols": 4, "rows": 4}]),
    ],
    "exit": [
        N("In this problem we read a cell.", "Boys row, Bus column: 18.", ["Row, then column."], "Read the question aloud.", "Read aloud; no prompting.", "Reading 13. Note it.",
          reveals="Reads a cell with 2 labels."),
        N("In this problem we use the totals.", "a = 22 − 9 = 13; b = 7 + 13 = 20.", ["Part, then total."], "Read the question aloud.", "Read aloud.", "Writing a = 31. Note it.",
          reveals="Finds a missing part and total."),
    ],
})


# ---------- QA qw5 b07 (27 Nov): tools pre-loaded, Visual / concrete support cards, warm-up teacher wording ----------
from lessons import _gd as _gd0


def _qa(p, tools, concrete, visual, say, ideas=None):
    """this problem's pre-loaded tools first in its note, then the Visual / concrete support card."""
    import re as _re
    g = _re.sub(r'^<div class="gtools"[^>]*></div>', '', str(p.get("guide", "")))
    p["guide"] = _gd0(tools=tools) + g + _gd0(support=dict(concrete=concrete, visual=visual, say=say, ideas=ideas, tools=tools))


def _dt(cols, rows, data, hl=None, answers=None):
    t = {"k": "datatable", "cols": cols, "rows": rows, "data": data}
    if hl: t["highlight"] = hl
    if answers: t["answers"] = answers
    return t


def _pw(whole, part, ans):
    return {"k": "barmodel", "mode": "partwhole", "whole": whole, "parts": [part, "?"], "answer": ans}


T_CLUBS = lambda **k: _dt(["Boys", "Girls", "Total"], ["Football", "Art", "Total"], [[14, 6, 20], [5, 11, 16], [19, 17, 36]], **k)
T_TRIP = lambda **k: _dt(["Bus", "Car", "Total"], ["Boys", "Girls", "Total"], [[18, 7, 25], [13, 12, 25], [31, 19, 50]], **k)
T_FRUIT = lambda **k: _dt(["Apple", "Banana", "Total"], ["Grade 3", "Grade 4", "Total"], [[22, 18, 40], [16, 29, 45], [38, 47, 85]], **k)
READ = lambda row, col, n: (
    [f"Lay a ruler along the {row} row.", f"Lay a second ruler down the {col} column.", f"Read the number where they cross: {n}."],
    [f"Color the {row} row yellow.", f"Color the {col} column blue.", f"The green cell is the answer: {n}."],
    f"“Where the {col} column meets the {row} row, it shows {n}.”")

_SUP = {
    "prereq": [
        ([_dt(["Red", "Blue"], ["Pens", "Pencils"], [[12, 8], [5, 9]], hl=[[1, 1]])], *READ("Pencils", "Blue", 9)),
        ([{"k": "numberline", "from": 60, "to": 100, "step": 2, "labels": [66, 70, 100], "open": True, "jumps": [[66, 70, "+ 4"], [70, 100, "+ 30"]]}],
         ["Make 100 with 10 ten rods.", "Exchange 1 ten for 10 ones. Take away 66.", "Count what is left: 34."],
         ["Draw an open number line from 66 to 100.", "Jump + 4 to 70, then + 30 to 100.", "4 + 30 = 34."],
         "“Count on from 66 to 100. The jumps make the difference.”"),
        ([{"k": "numberline", "from": 10, "to": 20, "step": 1, "labels": "all", "jumps": [[14, 19, "+ 5"]]}],
         ["Make 14 with 1 ten and 4 ones.", "Add 5 ones.", "Count: 19."],
         ["Draw a number line 10 to 20.", "Start at 14. Jump on 5.", "Land on 19."],
         "“14 and 5 more is 19.”"),
    ],
    "ido": [
        ([T_CLUBS(hl=[[1, 1]])], *READ("Art", "Girls", 11)),
        ([T_CLUBS(hl=[[0, 1]]), _pw(20, 14, 6)],
         ["Take 20 counters for the Football row.", "Move 14 to one side for the boys.", "The rest are girls: 6."],
         ["Draw a bar of 20.", "Split it: 14 and a.", "20 − 14 = 6."],
         "“The parts make the total. Total take away the part we know.”"),
        ([T_CLUBS(hl=[[2, 0]]), {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [14, 5], "answer": 19}],
         ["Take 14 counters (Football boys) and 5 counters (Art boys).", "Put them together.", "Count: 19 boys."],
         ["Color the Boys column.", "Draw a bar: parts 14 and 5.", "14 + 5 = 19. Check: 19 + 17 = 36."],
         "“A total is the parts added together.”"),
    ],
    "wedo": [
        ([T_TRIP(hl=[[1, 1]])], *READ("Girls", "Car", 12)),
        ([_dt(["Rice", "Pasta", "Total"], ["Class 4A", "Class 4B", "Total"], [[15, 9, 24], ["?", 12, 25], ["?", 21, 49]], answers=[13, 28]), _pw(25, 12, 13)],
         ["Take 25 counters for Class 4B.", "Move 12 away for pasta. 13 are left: rice.", "Add the rice: 15 + 13 = 28."],
         ["Draw a bar of 25: parts 12 and a. a = 13.", "Draw a bar for rice: parts 15 and 13.", "b = 28. Check: 28 + 21 = 49."],
         "“Find the gap in a line that has only 1 gap first.”"),
        ([T_CLUBS(hl=[[2, 2]])],
         ["Use 36 counters in 4 groups: 14, 6, 5, 11.", "Count them by rows: 20 + 16 = 36.", "Count the same counters by columns: 19 + 17 = 36."],
         ["Ring the row totals: 36.", "Ring the column totals: 36.", "The same children: 36, not 72."],
         "“The rows and the columns count the same children. The grand total is 36.”"),
        ([_dt(["Bus", "Walk", "Total"], ["Boys", "Girls", "Total"], [[16, "?", 24], ["?", 11, 26], [31, "?", 50]], answers=[8, 15, 19]), _pw(24, 16, 8)],
         ["Find a line with 1 gap: Boys row. 24 counters, take away 16: 8.", "Bus column: 31 take away 16: 15.", "Walk column: 8 + 11 = 19."],
         ["Draw a bar for each line with 1 gap.", "Write the missing part.", "Check every row and column adds up."],
         "“A line with only 1 gap tells us the missing number.”"),
    ],
    "youdo": [
        ([T_FRUIT(hl=[[1, 1]])], *READ("Grade 4", "Banana", 29)),
        ([T_FRUIT(hl=[[2, 0]])], *READ("Total", "Apple", 38)),
        ([_dt(["Can swim", "Cannot swim", "Total"], ["Boys", "Girls", "Total"], [[21, "?", 30], ["?", 6, 30], [45, 15, 60]], answers=[9, 24]), _pw(30, 21, 9)],
         ["Take 30 counters for the boys.", "Move 21 away: they can swim.", "9 are left: a = 9."],
         ["Draw a bar of 30: parts 21 and a.", "30 − 21 = 9.", "Check: 21 + 9 = 30."],
         "“Total take away the part we know.”"),
        ([_dt(["Can swim", "Cannot swim", "Total"], ["Boys", "Girls", "Total"], [[21, 9, 30], ["?", 6, 30], [45, 15, 60]], answers=[24]), _pw(45, 21, 24)],
         ["Take 45 counters: all who can swim.", "Move 21 away: the boys.", "24 are left: the girls who can swim."],
         ["Draw a bar of 45: parts 21 and b.", "45 − 21 = 24.", "Check the girls row: 24 + 6 = 30."],
         "“We can use the column or the row. Both must agree.”"),
        ([_dt(["Cat", "Dog", "Total"], ["Class 4A", "Class 4B", "Total"], [[11, 8, 19], ["?", 10, 26], ["?", 18, 45]], answers=[16, 27]), _pw(26, 10, 16)],
         ["Take 26 counters for Class 4B. Move 10 away: dogs.", "16 are left: a = 16.", "Add the cats: 11 + 16 = 27."],
         ["Draw a bar of 26: parts 10 and a.", "Then a bar for cats: 11 and 16.", "b = 27. Check: 27 + 18 = 45."],
         "“Find a first. Then b is a total: add.”"),
        ([T_FRUIT(hl=[[1, 0], [1, 1]]), {"k": "barmodel", "mode": "compare", "bars": [{"label": "Bananas", "value": 29}, {"label": "Apples", "value": 16}], "diff": "?", "answer": 13}],
         ["Make a tower of 29 cubes and a tower of 16.", "Stand them side by side.", "Count the extra cubes: 13."],
         ["Draw 2 bars: 29 and 16.", "Mark the difference.", "29 − 16 = 13."],
         "“How many more: compare and find the difference.”"),
        ([_dt(["Chess", "Puzzles", "Total"], ["Boys", "Girls", "Total"], [["?", "?", 20], ["?", 8, "?"], [19, "?", 40]], answers=[7, 13, 12, 20, 21]), _pw(40, 20, 20)],
         ["Write each clue on a sticky note.", "Put each note in its cell.", "Fill a line with 1 gap, then the next."],
         ["Draw the table big.", "Girls total: 40 − 20 = 20. Girls chess: 20 − 8 = 12.", "Boys chess: 19 − 12 = 7. Boys puzzles: 20 − 7 = 13. Puzzles: 21."],
         "“Place every clue first. Then look for a line with only 1 gap.”"),
        ([T_CLUBS(hl=[[2, 2]])],
         ["Use 36 counters for the club children.", "Count them in rows, then in columns.", "Still 36 counters: Mo counted them 2 times."],
         ["Ring the grand total 36.", "Write 36 + 36 = 72 and cross it out.", "Write: the grand total is 36."],
         "“Each child is in 1 row and 1 column. We count them once.”"),
    ],
    "exit": [
        ([T_TRIP(hl=[[0, 0]])], *READ("Boys", "Bus", 18)),
        ([_dt(["Running", "Swimming", "Total"], ["Boys", "Girls", "Total"], [[13, 7, 20], [9, "?", 22], [22, "?", 42]], answers=[13, 20]), _pw(22, 9, 13)],
         ["Take 22 counters for the girls. Move 9 away: running.", "13 are left: a = 13.", "Add swimming: 7 + 13 = 20."],
         ["Draw a bar of 22: parts 9 and a.", "Then a bar for swimming: 7 and 13.", "b = 20. Check: 22 + 20 = 42."],
         "“Find the part first, then the total.”"),
    ],
}
for _k, _rows in _SUP.items():
    for _p_, (_t, _c, _v, _s) in zip(L[_k], _rows):
        _qa(_p_, _t, _c, _v, _s)

L["warm4_guides"] = [
    _gd0(intro="In this box we recall a multiplication fact.", steps=["Read 8 × 9.", "Use 8 × 10 = 80, then take away 8.", "Write 72."],
         point="8 groups of 9 is 8 groups of 10 take away 8 ones: 80 − 8 = 72.",
         ell="Frame: “8 times 9 is ___.”", tier2="Multiplication chart: column 9, down to row 8.",
         watch="Writing 63 or 81. Response: “8 tens is 80. Take away 8.”", tools=[{"k": "multchart", "col": 9, "row": 8}],
         support=dict(concrete=["Make 8 rows of 10 cubes: 80.", "Take 1 cube off each row.", "Count: 72."],
                      visual=["Draw an 8 by 10 array.", "Cross out the last column.", "80 − 8 = 72."],
                      say="“9 is 1 less than 10, so 8 × 9 is 8 less than 80.”", tools=[{"k": "array", "rows": 8, "cols": 9, "showTotal": True}])),
    _gd0(intro="In this box we find an end time.", steps=["Start at 9:15.", "Count on 25 minutes: 9:25, 9:35, 9:40.", "Write 9:40."],
         point="Counting on minutes moves the minute hand forward; 9:15 + 25 minutes stays in the same hour.",
         ell="Frame: “The bus arrives at ___.”", tier2="Geared clock to move.",
         watch="Writing 9:30 or 9:45. Response: “Count on 10, 10, then 5.”", tools=[{"k": "clock", "time": "9:15", "to": "9:40"}],
         support=dict(concrete=["Set a clock to 9:15.", "Move the minute hand on 10, 10, then 5 minutes.", "Read the time: 9:40."],
                      visual=["Draw a time line from 9:15.", "Jumps of 10, 10 and 5 minutes.", "Write 9:40 at the end."],
                      say="“25 minutes is 10 and 10 and 5.”", tools=[{"k": "clock", "time": "9:15", "to": "9:40"}])),
    _gd0(intro="In this box we subtract degrees.", steps=["180 − 100 = 80.", "We took 5 too many: 80 + 5 = 85.", "Write 85°."],
         point="Angles on a straight line make 180°; the missing angle is 180° − 95°.",
         ell="Frame: “180 subtract 95 is ___.”", tier2="Number line 80 to 180.",
         watch="Writing 95 or 75. Response: “Count on from 95 to 180.”",
         tools=[{"k": "numberline", "from": 90, "to": 180, "step": 5, "labels": [95, 100, 180], "open": True, "jumps": [[95, 100, "+ 5"], [100, 180, "+ 80"]]}],
         support=dict(concrete=["Make 95° with the angle maker.", "Open it to a straight line: 180°.", "Read the other angle: 85°."],
                      visual=["Draw an open number line from 95 to 180.", "Jump + 5 to 100, + 80 to 180.", "5 + 80 = 85."],
                      say="“A straight line is 180°. 95° and 85° make 180°.”", tools=[{"k": "angle", "deg": 180, "split": 95}])),
    _gd0(intro="In this box we add with the column method.", steps=["Ones: 0 + 5 = 5.", "Tens: 5 + 7 = 12. Exchange 10 tens for 1 hundred.", "Hundreds: 4 + 3 + 1 = 8. Answer 825."],
         point="Add each place. 10 tens make 1 hundred, so we exchange.",
         ell="Frame: “450 plus 375 is ___.”", tier2="Grid paper with place value headings.",
         watch="Writing 7,125 (no exchange). Response: “12 tens. Exchange 10 tens for 1 hundred.”",
         tools=[{"k": "column", "op": "+", "a": "450", "b": "375"}],
         support=dict(concrete=["Make 450 and 375 with base 10.", "Put the tens together: 12 tens.", "Exchange 10 tens for 1 hundred: 825."],
                      visual=["Draw a number line from 450.", "Jump + 300 to 750, + 75 to 825.", "Write 825."],
                      say="“12 tens is 1 hundred and 2 tens.”", tools=[{"k": "pvchart", "digits": 450, "cols": ["H", "T", "O"]}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]):   # render_site.py reads each warm-up box's note from warm4[i]["guide"]
    _w["guide"] = _g


# ---- best tools (BESTTOOLS.md, Tim 27 Nov): 2-3 ranked tools per problem, pre-loaded; support card concrete/visual tools ----
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "col": 9, "row": 8}, {"k": "array", "rows": 8, "cols": 9, "showTotal": True}, {"k": "countingstick", "step": 9}],
        [{"k": "clock", "time": "9:15", "to": "9:40"}, {"k": "timeline", "start": "9:15", "end": "9:40", "ticks": 5}],
        [{"k": "numberline", "from": 90, "to": 180, "step": 5, "labels": [95, 100, 180], "open": True, "jumps": [[95, 100, "+ 5"], [100, 180, "+ 80"]]}, {"k": "angle", "deg": 180, "split": 95}, {"k": "protractor", "deg": 180}],
        [{"k": "column", "op": "+", "a": "450", "b": "375"}, {"k": "base10", "a": 450, "b": 375, "op": "+"}, {"k": "pvchart", "digits": 450, "cols": ["H", "T", "O"]}],
    ],
    "prereq": [
        [{"k": "datatable", "cols": ["Red", "Blue"], "rows": ["Pens", "Pencils"], "data": [[12, 8], [5, 9]], "highlight": [[1, 1]]}, {"k": "barchart", "cats": ["Pens", "Pencils"], "vals": [12, 5], "vals2": [8, 9], "series": ["Red", "Blue"]}],
        [{"k": "numberline", "from": 60, "to": 100, "step": 2, "labels": [66, 70, 100], "open": True, "jumps": [[66, 70, "+ 4"], [70, 100, "+ 30"]]}, {"k": "barmodel", "mode": "partwhole", "whole": 100, "parts": [66, "?"], "answer": 34}, {"k": "column", "op": "-", "a": "100", "b": "66"}],
        [{"k": "numberline", "from": 10, "to": 20, "step": 1, "labels": "all", "jumps": [[14, 19, "+ 5"]]}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [14, 5], "answer": 19}, {"k": "column", "op": "+", "a": "14", "b": "5"}],
    ],
    "ido": [
        [{"k": "datatable", "cols": ["Boys", "Girls", "Total"], "rows": ["Football", "Art", "Total"], "data": [[14, 6, 20], [5, 11, 16], [19, 17, 36]], "highlight": [[1, 1]]}, {"k": "barchart", "cats": ["Football", "Art", "Total"], "vals": [14, 5, 19], "vals2": [6, 11, 17], "series": ["Boys", "Girls"]}],
        [{"k": "datatable", "cols": ["Boys", "Girls", "Total"], "rows": ["Football", "Art", "Total"], "data": [[14, 6, 20], [5, 11, 16], [19, 17, 36]], "highlight": [[0, 1]]}, {"k": "barmodel", "mode": "partwhole", "whole": 20, "parts": [14, "?"], "answer": 6}, {"k": "barchart", "cats": ["Football", "Art", "Total"], "vals": [14, 5, 19], "vals2": [6, 11, 17], "series": ["Boys", "Girls"]}],
        [{"k": "datatable", "cols": ["Boys", "Girls", "Total"], "rows": ["Football", "Art", "Total"], "data": [[14, 6, 20], [5, 11, 16], [19, 17, 36]], "highlight": [[2, 0]]}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [14, 5], "answer": 19}, {"k": "barchart", "cats": ["Football", "Art", "Total"], "vals": [14, 5, 19], "vals2": [6, 11, 17], "series": ["Boys", "Girls"]}],
    ],
    "wedo": [
        [{"k": "datatable", "cols": ["Bus", "Car", "Total"], "rows": ["Boys", "Girls", "Total"], "data": [[18, 7, 25], [13, 12, 25], [31, 19, 50]], "highlight": [[1, 1]]}, {"k": "barchart", "cats": ["Boys", "Girls", "Total"], "vals": [18, 13, 31], "vals2": [7, 12, 19], "series": ["Bus", "Car"]}],
        [{"k": "datatable", "cols": ["Rice", "Pasta", "Total"], "rows": ["Class 4A", "Class 4B", "Total"], "data": [[15, 9, 24], ["?", 12, 25], ["?", 21, 49]], "answers": [13, 28]}, {"k": "barmodel", "mode": "partwhole", "whole": 25, "parts": [12, "?"], "answer": 13}],
        [{"k": "datatable", "cols": ["Boys", "Girls", "Total"], "rows": ["Football", "Art", "Total"], "data": [[14, 6, 20], [5, 11, 16], [19, 17, 36]], "highlight": [[2, 2]]}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [36, 36], "answer": 72}, {"k": "barchart", "cats": ["Football", "Art", "Total"], "vals": [14, 5, 19], "vals2": [6, 11, 17], "series": ["Boys", "Girls"]}],
        [{"k": "datatable", "cols": ["Bus", "Walk", "Total"], "rows": ["Boys", "Girls", "Total"], "data": [[16, "?", 24], ["?", 11, 26], [31, "?", 50]], "answers": [8, 15, 19]}, {"k": "barmodel", "mode": "partwhole", "whole": 24, "parts": [16, "?"], "answer": 8}],
    ],
    "youdo": [
        [{"k": "datatable", "cols": ["Apple", "Banana", "Total"], "rows": ["Grade 3", "Grade 4", "Total"], "data": [[22, 18, 40], [16, 29, 45], [38, 47, 85]], "highlight": [[1, 1]]}, {"k": "barchart", "cats": ["Grade 3", "Grade 4", "Total"], "vals": [22, 16, 38], "vals2": [18, 29, 47], "series": ["Apple", "Banana"]}],
        [{"k": "datatable", "cols": ["Apple", "Banana", "Total"], "rows": ["Grade 3", "Grade 4", "Total"], "data": [[22, 18, 40], [16, 29, 45], [38, 47, 85]], "highlight": [[2, 0]]}, {"k": "barchart", "cats": ["Grade 3", "Grade 4", "Total"], "vals": [22, 16, 38], "vals2": [18, 29, 47], "series": ["Apple", "Banana"]}],
        [{"k": "datatable", "cols": ["Can swim", "Cannot swim", "Total"], "rows": ["Boys", "Girls", "Total"], "data": [[21, "?", 30], ["?", 6, 30], [45, 15, 60]], "answers": [9, 24]}, {"k": "barmodel", "mode": "partwhole", "whole": 30, "parts": [21, "?"], "answer": 9}],
        [{"k": "datatable", "cols": ["Can swim", "Cannot swim", "Total"], "rows": ["Boys", "Girls", "Total"], "data": [[21, 9, 30], ["?", 6, 30], [45, 15, 60]], "answers": [24]}, {"k": "barmodel", "mode": "partwhole", "whole": 45, "parts": [21, "?"], "answer": 24}],
        [{"k": "datatable", "cols": ["Cat", "Dog", "Total"], "rows": ["Class 4A", "Class 4B", "Total"], "data": [[11, 8, 19], ["?", 10, 26], ["?", 18, 45]], "answers": [16, 27]}, {"k": "barmodel", "mode": "partwhole", "whole": 26, "parts": [10, "?"], "answer": 16}],
        [{"k": "datatable", "cols": ["Apple", "Banana", "Total"], "rows": ["Grade 3", "Grade 4", "Total"], "data": [[22, 18, 40], [16, 29, 45], [38, 47, 85]], "highlight": [[1, 0], [1, 1]]}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "Bananas", "value": 29}, {"label": "Apples", "value": 16}], "diff": "?", "answer": 13}, {"k": "barchart", "cats": ["Grade 3", "Grade 4", "Total"], "vals": [22, 16, 38], "vals2": [18, 29, 47], "series": ["Apple", "Banana"]}],
        [{"k": "datatable", "cols": ["Chess", "Puzzles", "Total"], "rows": ["Boys", "Girls", "Total"], "data": [["?", "?", 20], ["?", 8, "?"], [19, "?", 40]], "answers": [7, 13, 12, 20, 21]}, {"k": "barmodel", "mode": "partwhole", "whole": 40, "parts": [20, "?"], "answer": 20}],
        [{"k": "datatable", "cols": ["Boys", "Girls", "Total"], "rows": ["Football", "Art", "Total"], "data": [[14, 6, 20], [5, 11, 16], [19, 17, 36]], "highlight": [[2, 2]]}, {"k": "barchart", "cats": ["Football", "Art", "Total"], "vals": [14, 5, 19], "vals2": [6, 11, 17], "series": ["Boys", "Girls"]}],
    ],
    "exit": [
        [{"k": "datatable", "cols": ["Bus", "Car", "Total"], "rows": ["Boys", "Girls", "Total"], "data": [[18, 7, 25], [13, 12, 25], [31, 19, 50]], "highlight": [[0, 0]]}, {"k": "barchart", "cats": ["Boys", "Girls", "Total"], "vals": [18, 13, 31], "vals2": [7, 12, 19], "series": ["Bus", "Car"]}],
        [{"k": "datatable", "cols": ["Running", "Swimming", "Total"], "rows": ["Boys", "Girls", "Total"], "data": [[13, 7, 20], [9, "?", 22], [22, "?", 42]], "answers": [13, 20]}, {"k": "barmodel", "mode": "partwhole", "whole": 22, "parts": [9, "?"], "answer": 13}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "array", "rows": 8, "cols": 9, "showTotal": True}, {"k": "array", "rows": 8, "cols": 9, "showTotal": True}),
        ({"k": "clock", "time": "9:15", "to": "9:40"}, [{"k": "timeline", "start": "9:15", "end": "9:40", "ticks": 5}, {"k": "clock", "time": "9:15", "to": "9:40"}]),
        ({"k": "angle", "deg": 180, "split": 95}, {"k": "numberline", "from": 90, "to": 180, "step": 5, "labels": [95, 100, 180], "open": True, "jumps": [[95, 100, "+ 5"], [100, 180, "+ 80"]]}),
        ([{"k": "base10", "a": 450, "b": 375, "op": "+"}, {"k": "pvchart", "digits": 450, "cols": ["H", "T", "O"]}], {"k": "numberline", "from": 450, "to": 825, "open": True, "jumps": [[450, 825, "+375"]]}),
    ],
    "prereq": [
        ({"k": "datatable", "cols": ["Red", "Blue"], "rows": ["Pens", "Pencils"], "data": [[12, 8], [5, 9]], "highlight": [[1, 1]]}, {"k": "barchart", "cats": ["Pens", "Pencils"], "vals": [12, 5], "vals2": [8, 9], "series": ["Red", "Blue"]}),
        ([{"k": "base10", "a": 100, "b": 66, "op": "-"}, {"k": "pvchart", "digits": "100"}], {"k": "numberline", "from": 60, "to": 100, "step": 2, "labels": [66, 70, 100], "open": True, "jumps": [[66, 70, "+ 4"], [70, 100, "+ 30"]]}),
        ({"k": "numberline", "from": 10, "to": 20, "step": 1, "labels": "all", "jumps": [[14, 19, "+ 5"]]}, {"k": "numberline", "from": 10, "to": 20, "step": 1, "labels": "all", "jumps": [[14, 19, "+ 5"]]}),
    ],
    "ido": [
        ({"k": "datatable", "cols": ["Boys", "Girls", "Total"], "rows": ["Football", "Art", "Total"], "data": [[14, 6, 20], [5, 11, 16], [19, 17, 36]], "highlight": [[1, 1]]}, {"k": "barchart", "cats": ["Football", "Art", "Total"], "vals": [14, 5, 19], "vals2": [6, 11, 17], "series": ["Boys", "Girls"]}),
        ({"k": "datatable", "cols": ["Boys", "Girls", "Total"], "rows": ["Football", "Art", "Total"], "data": [[14, 6, 20], [5, 11, 16], [19, 17, 36]], "highlight": [[0, 1]]}, {"k": "barmodel", "mode": "partwhole", "whole": 20, "parts": [14, "?"], "answer": 6}),
        ({"k": "datatable", "cols": ["Boys", "Girls", "Total"], "rows": ["Football", "Art", "Total"], "data": [[14, 6, 20], [5, 11, 16], [19, 17, 36]], "highlight": [[2, 0]]}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [14, 5], "answer": 19}),
    ],
    "wedo": [
        ({"k": "datatable", "cols": ["Bus", "Car", "Total"], "rows": ["Boys", "Girls", "Total"], "data": [[18, 7, 25], [13, 12, 25], [31, 19, 50]], "highlight": [[1, 1]]}, {"k": "barchart", "cats": ["Boys", "Girls", "Total"], "vals": [18, 13, 31], "vals2": [7, 12, 19], "series": ["Bus", "Car"]}),
        ({"k": "datatable", "cols": ["Rice", "Pasta", "Total"], "rows": ["Class 4A", "Class 4B", "Total"], "data": [[15, 9, 24], ["?", 12, 25], ["?", 21, 49]], "answers": [13, 28]}, {"k": "barmodel", "mode": "partwhole", "whole": 25, "parts": [12, "?"], "answer": 13}),
        ({"k": "pvchart", "digits": "36"}, {"k": "column", "op": "+", "a": "36", "b": "36"}),
        ({"k": "datatable", "cols": ["Bus", "Walk", "Total"], "rows": ["Boys", "Girls", "Total"], "data": [[16, "?", 24], ["?", 11, 26], [31, "?", 50]], "answers": [8, 15, 19]}, {"k": "barmodel", "mode": "partwhole", "whole": 24, "parts": [16, "?"], "answer": 8}),
    ],
    "youdo": [
        ({"k": "datatable", "cols": ["Apple", "Banana", "Total"], "rows": ["Grade 3", "Grade 4", "Total"], "data": [[22, 18, 40], [16, 29, 45], [38, 47, 85]], "highlight": [[1, 1]]}, {"k": "barchart", "cats": ["Grade 3", "Grade 4", "Total"], "vals": [22, 16, 38], "vals2": [18, 29, 47], "series": ["Apple", "Banana"]}),
        ({"k": "datatable", "cols": ["Apple", "Banana", "Total"], "rows": ["Grade 3", "Grade 4", "Total"], "data": [[22, 18, 40], [16, 29, 45], [38, 47, 85]], "highlight": [[2, 0]]}, {"k": "barchart", "cats": ["Grade 3", "Grade 4", "Total"], "vals": [22, 16, 38], "vals2": [18, 29, 47], "series": ["Apple", "Banana"]}),
        ({"k": "datatable", "cols": ["Can swim", "Cannot swim", "Total"], "rows": ["Boys", "Girls", "Total"], "data": [[21, "?", 30], ["?", 6, 30], [45, 15, 60]], "answers": [9, 24]}, {"k": "barmodel", "mode": "partwhole", "whole": 30, "parts": [21, "?"], "answer": 9}),
        ({"k": "datatable", "cols": ["Can swim", "Cannot swim", "Total"], "rows": ["Boys", "Girls", "Total"], "data": [[21, 9, 30], ["?", 6, 30], [45, 15, 60]], "answers": [24]}, {"k": "barmodel", "mode": "partwhole", "whole": 45, "parts": [21, "?"], "answer": 24}),
        ({"k": "datatable", "cols": ["Cat", "Dog", "Total"], "rows": ["Class 4A", "Class 4B", "Total"], "data": [[11, 8, 19], ["?", 10, 26], ["?", 18, 45]], "answers": [16, 27]}, {"k": "barmodel", "mode": "partwhole", "whole": 26, "parts": [10, "?"], "answer": 16}),
        ({"k": "barmodel", "mode": "compare", "bars": [{"label": "Bananas", "value": 29}, {"label": "Apples", "value": 16}], "diff": "?", "answer": 13}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "Bananas", "value": 29}, {"label": "Apples", "value": 16}], "diff": "?", "answer": 13}),
        ({"k": "datatable", "cols": ["Chess", "Puzzles", "Total"], "rows": ["Boys", "Girls", "Total"], "data": [["?", "?", 20], ["?", 8, "?"], [19, "?", 40]], "answers": [7, 13, 12, 20, 21]}, {"k": "datatable", "cols": ["Chess", "Puzzles", "Total"], "rows": ["Boys", "Girls", "Total"], "data": [["?", "?", 20], ["?", 8, "?"], [19, "?", 40]], "answers": [7, 13, 12, 20, 21]}),
        ({"k": "datatable", "cols": ["Boys", "Girls", "Total"], "rows": ["Football", "Art", "Total"], "data": [[14, 6, 20], [5, 11, 16], [19, 17, 36]], "highlight": [[2, 2]]}, {"k": "barchart", "cats": ["Football", "Art", "Total"], "vals": [14, 5, 19], "vals2": [6, 11, 17], "series": ["Boys", "Girls"]}),
    ],
    "exit": [
        ({"k": "datatable", "cols": ["Bus", "Car", "Total"], "rows": ["Boys", "Girls", "Total"], "data": [[18, 7, 25], [13, 12, 25], [31, 19, 50]], "highlight": [[0, 0]]}, {"k": "barchart", "cats": ["Boys", "Girls", "Total"], "vals": [18, 13, 31], "vals2": [7, 12, 19], "series": ["Bus", "Car"]}),
        ({"k": "datatable", "cols": ["Running", "Swimming", "Total"], "rows": ["Boys", "Girls", "Total"], "data": [[13, 7, 20], [9, "?", 22], [22, "?", 42]], "answers": [13, 20]}, {"k": "barmodel", "mode": "partwhole", "whole": 22, "parts": [9, "?"], "answer": 13}),
    ],
})
# ---- end best tools ----
