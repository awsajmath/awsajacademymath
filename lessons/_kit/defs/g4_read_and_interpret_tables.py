"""Grade 4 · Read and interpret tables.
Sources: WRM Y5 Spring Block 5 (Statistics) Step 3 teaching slides, worksheet, answers, true / false and its Guide D
teaching guide (Curriculum Hub). A table puts data in rows (across) and columns (down): put a finger on the row label,
slide across to the column, read the cell. Then use the data: find a total, a difference ("how many more"), a
missing value from a total (total minus the parts), and read the headings and units (a smaller time wins a race;
"5 or more" is not exactly 5). CCSS 4.OA.A.3: multi-step word problems from table data (multistep=True, working grid).
Qatar contexts: a school pool, the school canteen in QR, Grade 2 and Grade 4 favorite sports. Test formats:
4-option multiple choice, "circle all that apply", True / False with "Explain", "Explain why". Simplified for
Grade 4 (SPED / ELL). Pictures are our own. Year build yb59. The site lists this title in G4 W27."""
from defs._yb59 import N, attach, finish_warm, guide, gd, big, fr, choices, TF, wq, Wm, calc, mc
from defs._yb59_tab import pool, two_tables, sports3, run_table, canteen, books, classes, birds, prices, colors, fruit

TB = {"k": "grid"}

WARM4 = [
    calc("8 × 7 =", "56", "Multiplication facts", "fluency"),
    Wm(wq("A rectangle is 6 cm long and 4 cm wide. Find the perimeter.") + big("{B} cm"), "20 cm",
       "6 cm by 4 cm rectangle: perimeter?", "Perimeter", "last week"),
    Wm(wq("An angle is 120°. Circle its type.") + choices(["acute", "right", "obtuse"]), "obtuse", "120°: acute, right or obtuse?",
       "Angles", "last month"),
    calc("4,302 − 1,275 =", "3,027", "Column subtraction", "last term"),
]

L = dict(
    id="G4_Read_and_interpret_tables", warm_h=30, check_h=46,
    tools=["grid", "column", "numberline"],
    grade="Grade 4",
    title="Read and interpret tables",
    ican="I can read a table and use the data to solve problems.",
    ccss="4.OA.A.3",
    wrm="WRM Year 5 · Spring Block 5 · Step 3",
    prereq=[
        dict(q=wq("How many children chose banana?", fruit()) + big("{B} children"), a="12", slide="How many children chose banana?"),
        dict(q='<p class="big">32 − 14 =</p>', a="18", slide="32 − 14 = ___", calc=True),
        dict(q='<p class="big">45 + 27 =</p>', a="72", slide="45 + 27 = ___", calc=True),
    ],
    intro=dict(
        vocab=[("table", "data in rows and columns"), ("row", "goes across"), ("column", "goes down")],
        svg=pool(ring=[(0, 6)]),
        rule="Find the row. Find the column. Read the cell where they meet.",
        stem="The table shows ___. On ___ there were ___.",
    ),
    ido=[
        dict(prompt="How many people swim on Thursday?", svg=pool(ring=[(0, 5)]), work=big("{B} people"), a="37",
             notes="Finger on Swimmers. Slide across to the Thu column: 37."),
        dict(prompt="103 people swim on the weekend (Fri and Sat). How many swim on Friday?", svg=pool(hide=6), work=big("{B} people"),
             a="62", notes="Weekend = Fri + Sat. 103 − 41 = 62."),
        dict(prompt="How many more Grade 4 children than Grade 2 children chose Running?", svg=two_tables(ring=[(3, 1)]),
             work=big("{B} more children"), a="8", notes="Grade 4 Running: 11. Grade 2 Running: 3. 11 − 3 = 8."),
    ],
    wedo=[
        dict(prompt="Add both grades. Which sport is the most popular?", svg=sports3(),
             work=choices(["Football", "Swimming", "Basketball", "Running"]), a="Swimming (32 + 14 = 46)", multistep=True),
        dict(prompt="How many Grade 2 children are in the table?", svg=sports3(), work=big("{B} children"), a="58 (5 + 32 + 18 + 3)"),
        dict(prompt="Tiny says: “Omar won the race. 12 is the greatest number.” Circle True or False. Explain.", svg=run_table(),
             work=TF + fr("The winner is {B}."), a="False. The smallest time wins: 8 seconds, Rami."),
        dict(prompt="The canteen sold 145 lunches from Sunday to Thursday. How many lunches on Thursday?", svg=canteen(),
             work=big("{B} lunches"), a="51 (23 + 18 + 26 + 27 = 94; 145 − 94 = 51)", multistep=True),
    ],
    youdo=[
        dict(stars=1, prompt="How many books on Tuesday?", svg=books(), work=big("{B} books"), a="17"),
        dict(stars=1, prompt="Circle the day with the most books.", svg=books(), work=mc(["Sunday", "Monday", "Wednesday", "Thursday"]),
             a="d) Thursday"),
        dict(stars=1, prompt="How many more books on Thursday than on Sunday?", svg=books(), work=big("{B} more books"), a="16 (30 − 14)"),
        dict(stars=2, prompt="How many children are in class 4B?", svg=classes(), work=big("{B} children"), a="25 (14 + 11)"),
        dict(stars=2, prompt="Circle all the classes with more girls than boys.", svg=classes(), work=choices(["4A", "4B", "4C"]),
             a="4A and 4C"),
        dict(stars=2, prompt="How many children saw more than 3 birds?", svg=birds(), work=big("{B} children"), a="5 (2 + 3)"),
        dict(stars=3, prompt="Ali buys 2 sandwiches and 1 juice. He pays with QR 20. How much change does he get?", svg=prices(),
             work=big("QR {B}"), a="QR 5 (6 + 6 + 3 = 15; 20 − 15 = 5)", multistep=True),
        dict(stars=3, prompt="Tiny says: “3 children saw exactly 5 birds.” Explain why Tiny is wrong.", svg=birds(),
             work=fr("“5 or more” means 5 birds or {B} birds.") + fr("We do not know the exact number."), a="more"),
    ],
    exit=[
        dict(wide=True, prompt="How many more children chose blue than red?", svg=colors(), work=big("{B} more children"), a="14 (17 − 3)"),
        dict(wide=True, prompt="Who won the 50 m run? Circle the name.", svg=run_table(), work=choices(["Amir", "Dana", "Rami", "Omar"]),
             a="Rami (8 seconds: the smallest time)"),
    ],
)
L["student_intro"] = "In this lesson we will read tables. We use the data to solve problems."
finish_warm(L, WARM4, "Give a multiplication chart for box 1, a rectangle drawn on cm grid paper for box 2, an angle card with a right angle "
                      "for box 3 and place value counters for box 4.")

L["guide_src"] = "Guide D · WRM Y5 · Spring · Block 5 · Step 3 · Read and interpret tables"
L["guide_url"] = "https://drive.google.com/file/d/1a8p8t0uFQHjCgG5toO3lFX7FyaJzGzIg/view"
L["guide"] = guide(
    one="A table shows data in rows and columns: “finger on the row, slide to the column, read the cell”, then use the numbers to add, "
        "find a difference or find a missing value.",
    dnm="read the headings and units before you compare: in a race the SMALLEST time wins, and “5 or more” is not exactly 5.",
    model="A big table with the row and column highlighted and the cell ringed in red. A bar model for total minus a part.",
    avoid="Drawing graphs from the table (another step); decimals in the data.",
    strands=["multiplication facts (fluency)", "perimeter (last week)", "angles (last month)", "column subtraction (last term)"],
    checks=["Reads one cell of a small table.", "Subtracts 2-digit numbers.", "Adds 2-digit numbers."],
    gate="if reading one cell is not secure, use a ruler or card under the row before any problem solving.",
    vocab=[("table", "data in rows and columns"), ("row", "goes across"), ("column", "goes down")],
    words=["“Find the row. Find the column. Read where they meet.”", "“How many more? Find both, then subtract.”",
           "“Read the heading and the unit first.”"],
    routine="Read the title, read the headings, finger on the row, slide to the column, read the cell, then decide: add or subtract.",
    route=["Read one cell (pool: Thursday).", "Missing value: total minus the part we know.", "Two tables: find the same row in each, then subtract.",
           "Totals across a whole row or column.", "Read the units: smaller time wins.", "Open categories: “5 or more”.",
           "Multi-step: read, then calculate in 2 steps."],
    ido_watch=["<b>Reads the wrong cell:</b> “Finger on the label, slide across.”",
               "<b>Adds for “how many more”:</b> “Find both numbers, then subtract.”"],
    talk="Partner A says the row and column; partner B reads the cell and says the number sentence.",
    wedo_watch=["<b>Picks the greatest time as the winner:</b> “Is a bigger time faster or slower?”",
                "<b>Forgets a part in the total:</b> “Tick each number as you add it.”"],
    stuck="Cover the table with 2 cards so only one row and one column show. Draw a bar model for the total.",
    indep="Check every student's first ★ problem within 2 minutes. Give a ruler to slide along the rows.",
    skip="Protect: read a cell, how many more, a total. Leave the change problem and the “5 or more” item until it is secure.",
    exits=["14 more children (17 − 3).", "Rami: 8 seconds is the smallest time."],
    show="Show the pool table with Friday hidden. “The weekend is 103. Saturday is 41. How do you find Friday?” (103 − 41 = 62.)",
    stems="“The table shows ___. On ___ there were ___.” “___ is ___ more than ___.”",
    support="A ruler or card to slide along a row, highlighters, grid paper for the working, a bar model frame.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: table, row, column.",
                      point="A table sorts data: each row is one thing, each column is one kind of information, so every cell has one meaning.",
                      ell="Sweep a hand across: “row”. Sweep a hand down: “column”. Point to one cell: “where they meet”.",
                      student="“The table shows swimmers. On Friday there were 62.” Rehearse: choral, partner, on your own.",
                      tier2="Give the table on a card and 2 strips of paper to cover the other rows and columns.",
                      watch="Students who mix up row and column. Response: “A row is like a row of chairs: across.”")

attach(L, {
    "prereq": [
        N("In this problem we read a table.", "Find banana in the first column, read across: 12.", ["Find banana.", "Slide across.", "Read 12."],
          "Frame: “12 children chose banana.”", "Put a ruler under the banana row.", "Reading 8 (the top row). Response: “Finger on banana first.”",
          tools=[TB]),
        N("In this problem we subtract.", "32 − 14: the difference between 2 numbers.", ["Write it in columns.", "Exchange a ten.", "12 − 4 = 8, 2 − 1 = 1."],
          "Frame: “32 − 14 = 18.”", "Use base ten blocks.", "Writing 22 (4 − 2). Response: “Can we take 4 from 2? Exchange.”", tools=[{"k": "column"}]),
        N("In this problem we add.", "Add the ones, then the tens: 5 + 7 = 12, exchange 10 ones for 1 ten: 72.", ["Add the ones: 12.", "Exchange: write 2, carry 1 ten.", "Add the tens: 7."],
          "Frame: “45 + 27 = 72.”", "Use base ten blocks.", "Forgetting the carried ten. Response: “Write the 1 under the line.”",
          tools=[{"k": "column"}]),
    ],
    "ido": [
        N("In this problem we read one cell.", "The Swimmers row and the Thu column meet at 37.", ["Finger on Swimmers.", "Slide to Thu.", "Read 37."],
          "Frame: “On Thursday 37 people swim.”", "Use a ruler along the row.", "Reading Tue. Response: “Say the day you need: Thu.”",
          say="“Find the row. Find the column. Read where they meet.”", tools=[TB]),
        N("In this problem a cell is missing.", "Fri + Sat = 103, so Fri = 103 − 41 = 62 (total minus the part we know).",
          ["Find Sat: 41.", "Total is 103.", "103 − 41 = 62."], "Frame: “Friday is 103 − 41 = 62.”", "Draw a bar: 103 on top, 41 and ? below.",
          "Adding 103 + 41. Response: “103 is the total. Is Friday bigger or smaller than 103?”", tools=[{"k": "partwhole"}]),
        N("In this problem we use 2 tables.", "Running is in both tables: Grade 4 11, Grade 2 3. How many more: 11 − 3 = 8.",
          ["Find Running in Grade 4: 11.", "Find Running in Grade 2: 3.", "Subtract: 8."], "Frame: “8 more Grade 4 children chose Running.”",
          "Ring both cells with a finger.", "Adding (14). Response: “More means the difference: subtract.”", student="“11 − 3 = 8.”", tools=[TB]),
    ],
    "wedo": [
        N("In this problem we add 2 tables.", "Add each sport across both grades: Swimming 46 is the most.",
          ["Add Football: 20.", "Swimming: 46.", "Basketball: 41.", "Running: 14."], "Frame: “Swimming is the most popular: 46.”",
          "Write each total next to the sport.", "Choosing Swimming from Grade 2 only. Response: “Combined means both grades.”", tools=[TB]),
        N("In this problem we find a column total.", "Add every number in the Grade 2 table: 58.", ["Tick each number.", "Add them: 5 + 32 + 18 + 3."],
          "Frame: “There are 58 Grade 2 children.”", "Add 2 numbers at a time.", "Missing one number. Response: “Tick each one as you add it.”",
          tools=[{"k": "column"}]),
        N("In this problem we check Tiny's idea.", "The unit is seconds: less time means faster, so the smallest time, 8, wins.",
          ["Read the heading: seconds.", "Find the smallest time.", "Circle False."], "Frame: “It is false. The smallest time wins.”",
          "Act it out: who finishes first, 8 or 12 seconds?", "Circling True. Response: “Is 12 seconds fast or slow?”", tools=[TB]),
        N("In this problem the total is given.", "Add the 4 days, then subtract from 145: 145 − 94 = 51.",
          ["Add Sun to Wed: 94.", "145 − 94 = 51."], "Frame: “Thursday is 145 − 94 = 51.”", "Bar model: 145 on top, 94 and ? below.",
          "Adding 145 too. Response: “145 is the total of all 5 days.”", tools=[{"k": "partwhole"}]),
    ],
    "youdo": [
        N("In this problem we read one cell.", "Tuesday row, Books column: 17.", ["1. Find Tuesday.", "2. Slide across.", "3. Read the number."],
          "Frame: “17 books on Tuesday.”", "Use a ruler under the row.", "Reading Monday. Response: “Finger on Tuesday.”",
          tell="“Find the row first.”", tools=[TB]),
        N("In this problem we find the most.", "Compare all the numbers: 30 is the greatest, so Thursday.",
          ["1. Read every number.", "2. Find the greatest.", "3. Circle the day."], "Frame: “Thursday has the most books.”",
          "Point to each number and say it.", "Circling d without checking. Response: “Which number is the greatest?”",
          tell="“Circle the day, not the number.”", tools=[TB]),
        N("In this problem we find how many more.", "Thursday 30, Sunday 14: 30 − 14 = 16.", ["1. Read Thursday.", "2. Read Sunday.", "3. Subtract."],
          "Frame: “16 more books on Thursday.”", "Count on from 14 to 30 on a number line.", "Adding (44). Response: “More means subtract.”",
          tell="“Find both numbers. Then subtract.”", tools=[{"k": "numberline"}]),
        N("In this problem we add a row.", "4B has 14 boys and 11 girls: 25 children.", ["1. Find the 4B row.", "2. Add boys and girls."],
          "Frame: “4B has 25 children.”", "Cover the other rows.", "Using 4A. Response: “Finger on 4B.”", tell="“All children: boys and girls.”",
          tools=[TB]),
        N("In this problem we circle all.", "Compare in each row: 4A 13 > 12, 4C 15 > 10; 4B has more boys.",
          ["1. Read each row.", "2. Is girls more than boys?", "3. Circle all that fit."], "Frame: “4A has more girls than boys.”",
          "Use > between the 2 numbers.", "Circling only one. Response: “Check every class.”", tell="“There can be more than 1 answer.”", tools=[TB]),
        N("In this problem we add 2 rows.", "More than 3 is 4 and 5 or more: 2 + 3 = 5.", ["1. Find the rows more than 3.", "2. Add the children."],
          "Frame: “5 children saw more than 3 birds.”", "Highlight the rows 4 and 5 or more.", "Including 3. Response: “More than 3 does not include 3.”",
          tell="“More than 3 starts at 4.”", tools=[TB]),
        N("In this problem there are 2 steps.", "Cost: 6 + 6 + 3 = QR 15. Change: 20 − 15 = QR 5.",
          ["1. Read the prices.", "2. Add the cost: QR 15.", "3. Subtract from QR 20."], "Frame: “The cost is QR 15. The change is QR 5.”",
          "Use play riyal notes.", "Adding only 1 sandwich. Response: “He buys 2 sandwiches.”", tell="“Find the cost first. Then the change.”",
          reveals="Solves a 2-step problem from a table. Skip if overloaded.", tools=[{"k": "money"}]),
        N("In this problem we explain.", "“5 or more” means 5, 6, 7 or more birds: we do not know the exact number.",
          ["1. Read the last row label.", "2. Say what “or more” means.", "3. Write “more”."], "Frame: “5 or more means 5 or more than 5.”",
          "Act it out: 5 counters, 6 counters, 7 counters all fit “5 or more”.", "Agreeing with Tiny. Response: “Could a child see 6 birds?”",
          tell="“Read the label carefully.”", reveals="Reads an open category. Skip if overloaded.", tools=[TB]),
    ],
    "exit": [
        N("In this problem we find how many more.", "17 − 3 = 14.", ["Read both cells.", "Subtract."], "Read the question aloud.",
          "Read aloud; no prompting.", "Adding (20). Note it.", reveals="Reads 2 cells and finds the difference."),
        N("In this problem we read the units.", "Seconds: the smallest time, 8, wins: Rami.", ["Read the heading."], "Read the question aloud.",
          "Read aloud.", "Circling Omar. Note it.", reveals="Reasons with the units, not the size of the number."),
    ],
})
