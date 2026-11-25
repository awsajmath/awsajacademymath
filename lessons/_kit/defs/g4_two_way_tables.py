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
FRUIT = ttable(["", "Apple", "Banana", "Total"], [["Grade 3", 22, 18, 40], ["Grade 4", 16, 29, 45], ["Total", 38, 47, 85]], cw=[140, 110, 130, 100])
SWIM = ttable(["", "Can swim", "Cannot swim", "Total"], [["Boys", 21, "a", 30], ["Girls", "b", 6, 30], ["Total", 45, 15, 60]], cw=[110, 150, 180, 100])
GAMES = ttable(["", "Chess", "Puzzles", "Total"], [["Boys", None, None, 20], ["Girls", None, 8, None], ["Total", 19, None, 40]], cw=[105, 105, 120, 95])
SPORT = ttable(["", "Running", "Swimming", "Total"], [["Boys", 13, 7, 20], ["Girls", 9, "a", 22], ["Total", 22, "b", 42]], cw=[110, 150, 160, 100])
SMALL = ttable(["", "Red", "Blue"], [["Pens", 12, 8], ["Pencils", 5, 9]], cw=[150, 100, 100])

WARM4 = [
    calc("8 × 9 =", "72", "Multiply", "fluency"),
    Wm(wq("The bus leaves at 9:15. The trip takes 25 minutes. When does it arrive?", None, "{B}"), "9:40", "9:15 + 25 minutes?", "Timetables", "last week"),
    calc("180 − 95 =", "85", "Angles", "last week"),
    calc("2,450 + 1,375 =", "3,825", "Addition", "last term"),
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
        dict(prompt="Tiny says: “36 + 36 = 72 children go to clubs.” Circle True or False.", svg=CLUBS, work=TF,
             a="False. The grand total is 36. We count it once."),
        dict(prompt="Complete the table.", svg=TRIP_GAP, work="", a="Boys by car 7; girls by bus 13; car total 19"),
    ],
    youdo=[
        dict(stars=1, prompt="How many children in Grade 4 like bananas?", svg=FRUIT, work=fr("{B}"), a="29"),
        dict(stars=1, prompt="How many children like apples altogether?", svg=FRUIT, work=fr("{B}"), a="38"),
        dict(stars=1, prompt="Find the missing number a.", svg=SWIM, work=fr("a = 30 − 21 = {B}"), a="9"),
        dict(stars=2, prompt="Find the missing number b.", svg=SWIM, work=fr("b = {B}"), a="24"),
        dict(stars=2, prompt="Find a and b.", svg=SPORT, work=frs("a = {B}", "b = {B}"), a="13; 20"),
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
    strands=["multiply (fluency)", "timetables (last week)", "angles (last week)", "addition (last term)"],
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
    wedo_watch=["<b>Agrees with Tiny (72):</b> “The rows and the columns count the same children.”",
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
        N("In this problem we check Tiny.", "The row totals and the column totals count the same 36 children, so we do not add them twice.", ["Grand total: 36.", "Rows give 36. Columns give 36.", "Circle False."],
          "Frame: “False. The grand total is 36.”", "Count children in rows, then in columns: same children.", "Circling True. Response: “Are there new children in the columns?”", tools=[{"k": "grid", "cols": 4, "rows": 4}]),
        N("In this problem we complete a table.", "Start with a line that has only 1 gap: boys by car = 25 − 18 = 7; girls by bus = 31 − 18 = 13; car total = 7 + 12 = 19.", ["Boys row: 25 − 18 = 7.", "Bus column: 31 − 18 = 13.", "Car column: 7 + 12 = 19."],
          "Frame: “This row has 1 gap, so ___ − ___ = ___.”", "Tick each line when it adds up.", "Starting with a line with 2 gaps. Response: “Find a line with 1 gap.”",
          tools=[{"k": "barmodel", "mode": "partwhole", "whole": 25, "parts": [18, "?"]}]),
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
        N("In this problem we find a part and a total.", "Girls row: a = 22 − 9 = 13; Swimming column: b = 7 + 13 = 20.", ["a: 22 − 9.", "b: 7 + a.", "Check: 22 + 20 = 42."],
          "Frame: “a = 13, so b = 20.”", "Find a first.", "Writing b = 7. Response: “b is a total.”", tell="“Find a first, then b.”",
          tools=[{"k": "barmodel", "mode": "partwhole", "whole": 22, "parts": [9, "?"]}]),
        N("In this problem we compare 2 cells.", "Grade 4: bananas 29, apples 16; 29 − 16 = 13 more.", ["Read 29 and 16.", "29 − 16 = 13.", "Circle b."], "Frame: “13 more like bananas.”",
          "Compare bar model.", "Circling 29. Response: “How many more: subtract.”", tell="“How many more means subtract.”",
          tools=[{"k": "barmodel", "mode": "compare", "bars": [{"label": "Bananas", "value": 29}, {"label": "Apples", "value": 16}], "diff": "?"}]),
        N("In this problem we complete a table from clues.", "Write each clue in its cell, then fill lines with 1 gap: girls 40 − 20 = 20; girls chess 20 − 8 = 12; boys chess 19 − 12 = 7; boys puzzles 20 − 7 = 13; puzzles 13 + 8 = 21.",
          ["Write 40, 19, 20, 8 in the table.", "Girls total: 40 − 20.", "Girls chess: 20 − 8.", "Then boys chess and puzzles."],
          "Frame: “This line has 1 gap, so ___ − ___ = ___.”", "Tick each clue as you place it.", "Placing 19 in the wrong cell. Response: “19 play chess: the Chess total.”",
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
