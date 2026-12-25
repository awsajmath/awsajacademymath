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
    calc("604 − 275 =", "329", "Column subtraction", "last term"),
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
        dict(q=wq("Find how many children chose banana.", fruit()) + big("{B} children"), a="12", slide="How many children chose banana?"),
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
        dict(prompt="Find how many people swim on Thursday.", svg=pool(ring=[(0, 5)], hide=6), work=big("{B} people"), a="37",
             notes="Finger on Swimmers. Slide across to the Thu column: 37."),
        dict(prompt="103 people swim on the weekend (Fri and Sat). Find how many swim on Friday.", svg=pool(hide=6), work=big("{B} people"),
             a="62", notes="Weekend = Fri + Sat. 103 − 41 = 62."),
        dict(prompt="Find how many more Grade 4 children than Grade 2 children chose Running.", svg=two_tables(ring=[(3, 1)]),
             work=big("{B} more children"), a="8", notes="Grade 4 Running: 11. Grade 2 Running: 3. 11 − 3 = 8."),
    ],
    wedo=[
        dict(prompt="Add both grades. Circle the most popular sport.", svg=sports3(),
             work=choices(["Football", "Swimming", "Basketball", "Running"]), a="Swimming (32 + 14 = 46)", multistep=True),
        dict(prompt="Find how many Grade 2 children are in the table.", svg=sports3(), work=big("{B} children"), a="58 (5 + 32 + 18 + 3)"),
        dict(prompt="Amal says: “Omar won the race. 12 is the greatest number.” Circle True or False. Write the winner.", svg=run_table(),
             work=TF + fr("The winner is {B}."), a="False. The smallest time wins: 8 seconds, Rami."),
        dict(prompt="The canteen sold 145 lunches from Sunday to Thursday. Find the lunches on Thursday.", svg=canteen(),
             work=big("{B} lunches"), a="51 (23 + 18 + 26 + 27 = 94; 145 − 94 = 51)", multistep=True),
    ],
    youdo=[
        dict(stars=1, prompt="Find the books on Tuesday.", svg=books(), work=big("{B} books"), a="17"),
        dict(stars=1, prompt="Circle the day with the most books.", svg=books(), work=mc(["Sunday", "Monday", "Wednesday", "Thursday"]),
             a="d) Thursday"),
        dict(stars=1, prompt="Find how many more books on Thursday than on Sunday.", svg=books(), work=big("{B} more books"), a="16 (30 − 14)"),
        dict(stars=2, prompt="Find how many children are in class 4B.", svg=classes(), work=big("{B} children"), a="25 (14 + 11)"),
        dict(stars=2, prompt="Circle all the classes with more girls than boys.", svg=classes(), work=choices(["4A", "4B", "4C"]),
             a="4A and 4C"),
        dict(stars=2, prompt="Find how many children saw more than 3 birds.", svg=birds(), work=big("{B} children"), a="5 (2 + 3)"),
        dict(stars=3, prompt="Ali buys 2 sandwiches and 1 juice. He pays with QR 20. Find his change.", svg=prices(),
             work=big("QR {B}"), a="QR 5 (6 + 6 + 3 = 15; 20 − 15 = 5)", multistep=True),
        dict(stars=3, prompt="Tamim says: “3 children saw exactly 5 birds.” Explain why Tamim is wrong.", svg=birds(),
             work=fr("“5 or more” means 5 birds or {B} birds.") + fr("We do not know the exact number."), a="more"),
    ],
    exit=[
        dict(wide=True, prompt="Find how many more children chose blue than red.", svg=colors(), work=big("{B} more children"), a="14 (17 − 3)"),
        dict(wide=True, prompt="Circle the winner of the 50 m run.", svg=run_table(), work=choices(["Amir", "Dana", "Rami", "Omar"]),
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
                "<b>Forgets a part in the total:</b> “Check off each number as you add it.”"],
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
        N("In this problem we add.", "Add the ones, then the tens: 5 + 7 = 12, exchange 10 ones for 1 ten: 72.", ["Add the ones: 12.", "Exchange 10 ones for 1 ten: write 2.", "Add the tens: 4 + 2 + 1 = 7."],
          "Frame: “45 + 27 = 72.”", "Use base ten blocks.", "Forgetting the exchanged ten. Response: “Write the 1 ten under the line.”",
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
        N("In this problem we find a column total.", "Add every number in the Grade 2 table: 58.", ["Check off each number.", "Add them: 5 + 32 + 18 + 3."],
          "Frame: “There are 58 Grade 2 children.”", "Add 2 numbers at a time.", "Missing one number. Response: “Check off each one as you add it.”",
          tools=[{"k": "column"}]),
        N("In this problem we check Amal's idea.", "The unit is seconds: less time means faster, so the smallest time, 8, wins.",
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
          "Act it out: 5 counters, 6 counters, 7 counters all fit “5 or more”.", "Agreeing with Tamim. Response: “Could a child see 6 birds?”",
          tell="“Read the label carefully.”", reveals="Reads an open category. Skip if overloaded.", tools=[TB]),
    ],
    "exit": [
        N("In this problem we find how many more.", "17 − 3 = 14.", ["Read both cells.", "Subtract."], "Read the question aloud.",
          "Read aloud; no prompting.", "Adding (20). Note it.", reveals="Reads 2 cells and finds the difference."),
        N("In this problem we read the units.", "Seconds: the smallest time, 8, wins: Rami.", ["Read the heading."], "Read the question aloud.",
          "Read aloud.", "Circling Omar. Note it.", reveals="Reasons with the units, not the size of the number."),
    ],
})


# ---------- QA qw5 b06 (27 Nov): tools pre-loaded with each problem's numbers, Visual / concrete support cards,
# warm-up teacher notes (Tim's requests 1, 2, 3, 9). Steps written "1. .. 2. .." become a numbered list.
import re as _re
from lessons import _gd as _g26


def _steps_ol(h):
    def fix(m):
        t = m.group(1)
        if not t.startswith("1. "): return m.group(0)
        parts, pos, i = [], 3, 1
        while True:
            j = t.find(f" {i + 1}. ", pos)
            if j < 0: parts.append(t[pos:].strip()); break
            parts.append(t[pos:j].strip()); pos = j + len(f" {i + 1}. "); i += 1
        if len(parts) < 2: return m.group(0)
        return "<h4>How to do it</h4><ol>" + "".join(f"<li>{x}</li>" for x in parts) + "</ol>"
    return _re.sub(r"<h4>How to do it</h4><p>(.*?)</p>", fix, h, flags=_re.S)


def _sup(p, tools, concrete, visual, say, ideas=None):
    """Set this problem's tools (pre-loaded with its numbers; replaces a generic Tools row) and add its Visual /
    concrete support card."""
    g = _re.sub(r'<div class="gtools" data-tools="[^"]*"></div>', "", _steps_ol(p.get("guide", "")))
    ol = lambda v: [_re.sub(r"^\d+\.\s+", "", x) for x in v] if isinstance(v, list) else v    # the card numbers its lists
    p["guide"] = g + _g26(tools=tools, support=dict(concrete=ol(concrete), visual=ol(visual), say=say, ideas=ideas, tools=tools))


def _warm(L, guides):
    """Teacher notes for the 4 warm-up boxes (the sheet view reads each box's own guide)."""
    L["warm4_guides"] = guides
    guides = [_re.sub(r"<li>\d+\.\s+", "<li>", g) for g in guides]          # the lists number themselves
    L["warm4_guides"] = guides
    for w, g in zip(L["warm4"], guides): w["guide"] = g

TT = lambda title, cols, rows, data, hl=None: {"k": "datatable", "title": title, "cols": cols, "rows": rows, "data": data,
                                               **({"highlight": hl} if hl else {})}
T_POOL = TT("Pool", ["Swimmers"], ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"], [[31], [16], [18], [22], [37], ["?"], [41]])
T_SP = TT("Favorite sports", ["Grade 2", "Grade 4"], ["Football", "Swimming", "Basketball", "Running"], [[5, 15], [32, 14], [18, 23], [3, 11]])
T_RUN = TT("50 m run", ["Time (seconds)"], ["Amir", "Dana", "Rami", "Omar"], [[9], [11], [8], [12]])
T_BOOKS = TT("Books", ["Books"], ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday"], [[14], [21], [17], [25], [30]])
T_CL = TT("Classes", ["Boys", "Girls"], ["4A", "4B", "4C"], [[12, 13], [14, 11], [10, 15]])
T_BIRD = TT("Birds seen", ["Children"], ["0", "1", "2", "3", "4", "5 or more"], [[4], [6], [7], [3], [2], [3]])
CMP = lambda a_l, a, b_l, b: {"k": "barmodel", "mode": "compare", "bars": [{"label": a_l, "value": a}, {"label": b_l, "value": b}], "diff": "?", "answer": a - b}
CARD = "Lay 2 paper strips on the table to hide the other rows. Only the row you need shows."

_sup(L["prereq"][0], [TT("Fruit", ["Children"], ["apple", "banana", "mango"], [[8], [12], [6]], [[1, 0]])],
     ["1. " + CARD, "2. Finger on banana. Slide across to Children: 12."], ["1. Color the banana row.", "2. Read the number in that row."],
     "“The row tells us what. The column tells us how many.”")
_sup(L["prereq"][1], [{"k": "column", "op": "-", "a": 32, "b": 14}, {"k": "numberline", "from": 14, "to": 32, "step": 1, "labels": [14, 20, 30, 32], "jumps": [[14, 20, "6"], [20, 30, "10"], [30, 32, "2"]]}],
     ["1. Make 32 with 3 tens and 2 ones.", "2. Exchange 1 ten for 10 ones: 2 tens, 12 ones.", "3. Take away 1 ten and 4 ones: 18."],
     ["1. Draw a number line from 14 to 32.", "2. Jump 6, 10, 2. Add the jumps: 18."], "“We need more ones, so we exchange a ten.”")
_sup(L["prereq"][2], [{"k": "column", "op": "+", "a": 45, "b": 27}, {"k": "pvchart", "cols": ["T", "O"], "digits": 45}],
     ["1. Make 45 and 27 with tens and ones.", "2. Put the ones together: 12. Exchange 10 ones for 1 ten.", "3. Count: 7 tens, 2 ones: 72."],
     ["1. Draw tens as sticks and ones as dots.", "2. Ring 10 dots: 1 more ten."], "“10 ones make 1 ten.”")
_sup(L["ido"][0], [T_POOL | {"highlight": [[4, 0]]}],
     ["1. " + CARD, "2. Finger on Thu. Slide across: 37."], ["1. Color the Thu row yellow.", "2. Read the number where the color meets Swimmers."],
     "“Find the row. Find the column. Read where they meet.”")
_sup(L["ido"][1], [T_POOL, {"k": "barmodel", "mode": "partwhole", "whole": 103, "parts": [41, "?"], "labels": ["Sat", "Fri"], "answer": 62}],
     ["1. Take 103 counters: the weekend.", "2. Take away 41 for Saturday.", "3. Count what is left: 62 for Friday."],
     ["1. Draw a bar of 103.", "2. Split it: 41 and ?.", "3. 103 − 41 = 62."], "“The total is both days. Take away the part we know.”")
_sup(L["ido"][2], [T_SP, CMP("Grade 4", 11, "Grade 2", 3)],
     ["1. Make a tower of 11 cubes and a tower of 3.", "2. Stand them side by side.", "3. Count the extra cubes: 8."],
     ["1. Draw 2 bars: 11 and 3.", "2. The gap is the difference: 8."], "“How many more means the difference. We subtract.”")
_sup(L["wedo"][0], [T_SP | {"totals": "rows"}],
     ["1. Write each sport on a card.", "2. Put both grades' numbers on the card and add: 20, 46, 41, 14.", "3. Find the greatest: Swimming."],
     ["1. Add a Total column to the table.", "2. Circle the biggest total."], "“Both grades means we add the 2 numbers in each row.”")
_sup(L["wedo"][1], [T_SP | {"totals": "cols"}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [5, 32, 18, 3], "answer": 58}],
     ["1. Check off each Grade 2 number as you add it.", "2. 5 + 32 = 37. 37 + 18 = 55. 55 + 3 = 58."],
     ["1. Draw a bar with 4 parts: 5, 32, 18, 3.", "2. The whole bar is 58."], "“The column total is every number in the column.”")
_sup(L["wedo"][2], [T_RUN, {"k": "numberline", "from": 0, "to": 12, "step": 1, "labels": "all", "marks": [8, 9, 11, 12]}],
     ["1. Act it out: count 8 seconds, then 12 seconds.", "2. Who stops first? The one with 8 seconds."],
     ["1. Put the 4 times on a number line.", "2. The smallest time is first to finish: Rami."], "“Seconds measure time. Less time means faster.”")
_sup(L["wedo"][3], [TT("Canteen", ["Lunches"], ["Sun", "Mon", "Tue", "Wed", "Thu"], [[23], [18], [26], [27], ["?"]]),
                    {"k": "barmodel", "mode": "partwhole", "whole": 145, "parts": [23, 18, 26, 27, "?"], "answer": 51}],
     ["1. Add Sunday to Wednesday: 23 + 18 + 26 + 27 = 94.", "2. Take 94 away from 145: 51."],
     ["1. Draw a bar of 145 with 5 parts.", "2. 4 parts are 94. The last part is 51."], "“145 is all 5 days. Take away the 4 days we know.”")
_sup(L["youdo"][0], [T_BOOKS | {"highlight": [[2, 0]]}], ["1. " + CARD, "2. Finger on Tuesday. Slide across: 17."],
     ["1. Color the Tuesday row.", "2. Read the number."], "“The row is Tuesday. The number in it is 17.”")
_sup(L["youdo"][1], [T_BOOKS, {"k": "barchart", "cats": ["Sun", "Mon", "Tue", "Wed", "Thu"], "vals": [14, 21, 17, 25, 30], "step": 5}],
     ["1. Make a cube tower for each day.", "2. Stand them in a line. The tallest is Thursday."],
     ["1. Draw a bar for each day.", "2. The longest bar is the most: Thursday."], "“Most means the greatest number.”")
_sup(L["youdo"][2], [T_BOOKS, CMP("Thursday", 30, "Sunday", 14)],
     ["1. Make towers of 30 and 14 cubes.", "2. Count the extra cubes on the 30 tower: 16."],
     ["1. Draw a number line from 14 to 30.", "2. Jump 6 to 20, then 10 to 30: 16."], "“How many more: find both, then subtract.”")
_sup(L["youdo"][3], [T_CL | {"highlight": [[1, 0], [1, 1]]}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [14, 11], "labels": ["boys", "girls"], "answer": 25}],
     ["1. " + CARD, "2. Take 14 red counters (boys) and 11 yellow (girls).", "3. Count them all: 25."],
     ["1. Draw a bar: 14 and 11.", "2. The whole is 25."], "“All the children means boys and girls together.”")
_sup(L["youdo"][4], [T_CL],
     ["1. For each class, make a tower for boys and for girls.", "2. Is the girls' tower taller? 4A yes, 4B no, 4C yes."],
     ["1. Write girls > boys? next to each row.", "2. 13 > 12, 11 < 14, 15 > 10."], "“We check every row. There can be more than 1 answer.”")
_sup(L["youdo"][5], [T_BIRD | {"highlight": [[4, 0], [5, 0]]}, {"k": "numberline", "from": 0, "to": 6, "step": 1, "labels": "all", "marks": [4, 5]}],
     ["1. Cover the rows 0, 1, 2 and 3.", "2. Add the children left: 2 + 3 = 5."],
     ["1. Draw a number line 0 to 6. Ring the numbers more than 3.", "2. Add those rows."], "“More than 3 starts at 4. 3 is not more than 3.”")
_sup(L["youdo"][6], [TT("Prices", ["Price (QR)"], ["sandwich", "juice", "fruit cup"], [[6], [3], [4]]),
                     {"k": "coins", "bills": [10, 10], "price": "QR 15", "grade": 4}],
     ["1. Put 2 QR 10 notes on the table: QR 20.", "2. Pay QR 6 + QR 6 + QR 3 = QR 15.", "3. Count what is left: QR 5."],
     ["1. Draw a bar of QR 20: QR 15 spent and ? change.", "2. 20 − 15 = 5."], "“Step 1: find the cost. Step 2: take it from the money we pay.”")
_sup(L["youdo"][7], [T_BIRD, {"k": "counters", "n": 6, "label": "6 counters"}],
     ["1. Put 5 counters out. Then 6. Then 7.", "2. All of them fit “5 or more”."],
     ["1. Draw a number line from 5 to 8.", "2. Shade from 5 and on: every one is “5 or more”."], "“5 or more means 5, 6, 7 ... We do not know the exact number.”")
_sup(L["exit"][0], [TT("Colors", ["Children"], ["blue", "red", "green"], [[17], [3], [9]]), CMP("blue", 17, "red", 3)],
     ["1. Make towers of 17 and 3 cubes.", "2. Count the extra cubes: 14."], ["1. Draw 2 bars: 17 and 3.", "2. 17 − 3 = 14."],
     "“How many more: find both, then subtract.”")
_sup(L["exit"][1], [T_RUN], ["1. Count 8 seconds aloud, then 12.", "2. The shortest time finishes first: Rami."],
     ["1. Order the times: 8, 9, 11, 12.", "2. The first is the winner."], "“Less time is faster.”")

_warm(L, [
    gd(intro="In this box we multiply 8 × 7.", point="8 × 7 is 8 groups of 7: 5 × 7 = 35 and 3 × 7 = 21 make 56.",
       steps=["Split 8 into 5 and 3.", "5 × 7 = 35. 3 × 7 = 21.", "35 + 21 = 56."], ell="Frame: “8 times 7 is ___.”",
       tier2="Multiplication chart: column 8, down to row 7.", watch="Writing 54. Response: “Check 5 × 7 and 3 × 7.”",
       tools=[{"k": "multchart", "col": 8, "row": 7}, {"k": "array", "rows": 8, "cols": 7, "split": 5, "showTotal": True}],
       support=dict(concrete=["Make 8 rows of 7 counters.", "Split after 5 rows. Count 35 and 21."], visual=["Draw an 8 by 7 array.", "Split it into 5 rows and 3 rows."],
                    say="“8 rows of 7 is 56.”", tools=[{"k": "array", "rows": 8, "cols": 7, "split": 5, "showTotal": True}])),
    gd(intro="In this box we find the perimeter of a rectangle.", point="Perimeter is the distance all the way around: 6 + 4 + 6 + 4 = 20 cm.",
       steps=["Write all 4 sides: 6, 4, 6, 4.", "Add them: 20 cm."], ell="Frame: “The perimeter is ___ cm.”",
       tier2="Trace around a 6 by 4 rectangle on cm grid paper.", watch="Writing 10 (2 sides) or 24 (area). Response: “Go all the way around.”",
       tools=[{"k": "grid", "cols": 8, "rows": 6}, {"k": "geoboard"}],
       support=dict(concrete=["Make a 6 by 4 rectangle with a string on a geoboard or cm grid.", "Measure the string: 20 cm."],
                    visual=["Draw the rectangle. Label all 4 sides.", "Add the 4 labels."], say="“Perimeter: we walk all the way around.”",
                    tools=[{"k": "grid", "cols": 8, "rows": 6}])),
    gd(intro="In this box we name an angle of 120°.", point="120° is more than a right angle (90°) and less than 180°, so it is obtuse.",
       steps=["Compare 120 with 90.", "120 is more: obtuse."], ell="Frame: “120° is ___ because ___.”",
       tier2="Hold a paper right angle against the angle.", watch="Circling acute. Response: “Is it more or less than a right angle?”",
       tools=[{"k": "angle", "deg": 120}],
       support=dict(concrete=["Make 120° with 2 strips and a pin.", "Put a paper square corner inside: the angle is bigger."],
                    visual=["Draw a right angle and the 120° angle.", "The 120° angle opens wider."], say="“Bigger than a right angle is obtuse.”",
                    tools=[{"k": "angle", "deg": 120}])),
    gd(intro="In this box we subtract 275 from 604.", point="0 tens: exchange 1 hundred for 10 tens, then 1 ten for 10 ones.",
       steps=["4 − 5: exchange. 600 = 5 hundreds, 9 tens, 10 ones.", "14 − 5 = 9.", "9 − 7 = 2.", "5 − 2 = 3: 329."], ell="Frame: “604 − 275 = ___.”",
       tier2="Place value counters on a column method mat.", watch="Writing 471 (5 − 4). Response: “Top digit first: 4 − 5. Exchange.”",
       tools=[{"k": "column", "op": "-", "a": 604, "b": 275}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 604}],
       support=dict(concrete=["Make 604 with counters.", "Exchange 1 hundred for 10 tens, 1 ten for 10 ones.", "Take away 275."],
                    visual=["Draw the column method.", "Show 5 hundreds, 9 tens, 14 ones."], say="“No tens to exchange, so we go to the hundreds first.”",
                    tools=[{"k": "pvchart", "cols": ["H", "T", "O"], "digits": 604}])),
])


# ---- best tools (BESTTOOLS.md, Tim 27 Nov): 2-3 ranked tools per problem, pre-loaded; support card concrete/visual tools ----
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "col": 8, "row": 7}, {"k": "array", "rows": 8, "cols": 7, "split": 5, "showTotal": True}, {"k": "countingstick", "step": 8}],
        [{"k": "grid", "cols": 8, "rows": 6}, {"k": "array", "rows": 6, "cols": 8, "showTotal": True}, {"k": "areatiles", "cols": 8, "rows": 6}],
        [{"k": "angle", "deg": 120}, {"k": "protractor", "deg": 120}],
        [{"k": "column", "op": "-", "a": 604, "b": 275}, {"k": "base10", "a": 604, "b": 275, "op": "-"}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 604}],
    ],
    "prereq": [
        [{"k": "datatable", "title": "Fruit", "cols": ["Children"], "rows": ["apple", "banana", "mango"], "data": [[8], [12], [6]], "highlight": [[1, 0]]}, {"k": "barchart", "cats": ["apple", "banana", "mango"], "vals": [8, 12, 6], "title": "Fruit"}],
        [{"k": "column", "op": "-", "a": 32, "b": 14}, {"k": "barmodel", "mode": "partwhole", "whole": 32, "parts": [14, "?"], "answer": 18}, {"k": "base10", "a": 32, "b": 14, "op": "-"}],
        [{"k": "column", "op": "+", "a": 45, "b": 27}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [45, 27], "answer": 72}, {"k": "base10", "a": 45, "b": 27, "op": "+"}],
    ],
    "ido": [
        [{"k": "datatable", "title": "Pool", "cols": ["Swimmers"], "rows": ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"], "data": [[31], [16], [18], [22], [37], ["?"], [41]], "highlight": [[4, 0]]}, {"k": "barchart", "cats": ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"], "vals": [31, 16, 18, 22, 37, "?", 41], "step": 5, "title": "Swimmers"}, {"k": "tally", "cats": ["Thu"], "counts": [37]}],
        [{"k": "datatable", "title": "Pool", "cols": ["Swimmers"], "rows": ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"], "data": [[31], [16], [18], [22], [37], ["?"], [41]]}, {"k": "barmodel", "mode": "partwhole", "whole": 103, "parts": [41, "?"], "labels": ["Sat", "Fri"], "answer": 62}],
        [{"k": "datatable", "title": "Favorite sports", "cols": ["Grade 2", "Grade 4"], "rows": ["Football", "Swimming", "Basketball", "Running"], "data": [[5, 15], [32, 14], [18, 23], [3, 11]]}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "Grade 4", "value": 11}, {"label": "Grade 2", "value": 3}], "diff": "?", "answer": 8}, {"k": "barchart", "cats": ["Football", "Swimming", "Basketball", "Running"], "vals": [5, 32, 18, 3], "vals2": [15, 14, 23, 11], "series": ["Grade 2", "Grade 4"]}],
    ],
    "wedo": [
        [{"k": "datatable", "title": "Favorite sports", "cols": ["Grade 2", "Grade 4"], "rows": ["Football", "Swimming", "Basketball", "Running"], "data": [[5, 15], [32, 14], [18, 23], [3, 11]], "totals": "rows"}, {"k": "barchart", "cats": ["Football", "Swimming", "Basketball", "Running"], "vals": [5, 32, 18, 3], "vals2": [15, 14, 23, 11], "series": ["Grade 2", "Grade 4"]}],
        [{"k": "datatable", "title": "Favorite sports", "cols": ["Grade 2", "Grade 4"], "rows": ["Football", "Swimming", "Basketball", "Running"], "data": [[5, 15], [32, 14], [18, 23], [3, 11]], "totals": "cols"}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [5, 32, 18, 3], "answer": 58}, {"k": "barchart", "cats": ["Football", "Swimming", "Basketball", "Running"], "vals": [5, 32, 18, 3], "vals2": [15, 14, 23, 11], "series": ["Grade 2", "Grade 4"]}],
        [{"k": "datatable", "title": "50 m run", "cols": ["Time (seconds)"], "rows": ["Amir", "Dana", "Rami", "Omar"], "data": [[9], [11], [8], [12]]}, {"k": "barchart", "cats": ["Amir", "Dana", "Rami", "Omar"], "vals": [9, 11, 8, 12], "title": "50 m run"}, {"k": "numberline", "from": 0, "to": 12, "step": 1, "labels": "all", "marks": [8, 9, 11, 12]}],
        [{"k": "datatable", "title": "Canteen", "cols": ["Lunches"], "rows": ["Sun", "Mon", "Tue", "Wed", "Thu"], "data": [[23], [18], [26], [27], ["?"]]}, {"k": "barmodel", "mode": "partwhole", "whole": 145, "parts": [23, 18, 26, 27, "?"], "answer": 51}],
    ],
    "youdo": [
        [{"k": "datatable", "title": "Books", "cols": ["Books"], "rows": ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday"], "data": [[14], [21], [17], [25], [30]], "highlight": [[2, 0]]}, {"k": "barchart", "cats": ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday"], "vals": [14, 21, 17, 25, 30], "title": "Books"}],
        [{"k": "datatable", "title": "Books", "cols": ["Books"], "rows": ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday"], "data": [[14], [21], [17], [25], [30]]}, {"k": "barchart", "cats": ["Sun", "Mon", "Tue", "Wed", "Thu"], "vals": [14, 21, 17, 25, 30], "step": 5}],
        [{"k": "datatable", "title": "Books", "cols": ["Books"], "rows": ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday"], "data": [[14], [21], [17], [25], [30]]}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "Thursday", "value": 30}, {"label": "Sunday", "value": 14}], "diff": "?", "answer": 16}, {"k": "barchart", "cats": ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday"], "vals": [14, 21, 17, 25, 30], "title": "Books"}],
        [{"k": "datatable", "title": "Classes", "cols": ["Boys", "Girls"], "rows": ["4A", "4B", "4C"], "data": [[12, 13], [14, 11], [10, 15]], "highlight": [[1, 0], [1, 1]]}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [14, 11], "labels": ["boys", "girls"], "answer": 25}, {"k": "barchart", "cats": ["4A", "4B", "4C"], "vals": [12, 14, 10], "vals2": [13, 11, 15], "series": ["Boys", "Girls"]}],
        [{"k": "datatable", "title": "Classes", "cols": ["Boys", "Girls"], "rows": ["4A", "4B", "4C"], "data": [[12, 13], [14, 11], [10, 15]]}, {"k": "barchart", "cats": ["4A", "4B", "4C"], "vals": [12, 14, 10], "vals2": [13, 11, 15], "series": ["Boys", "Girls"]}],
        [{"k": "datatable", "title": "Birds seen", "cols": ["Children"], "rows": ["0", "1", "2", "3", "4", "5 or more"], "data": [[4], [6], [7], [3], [2], [3]], "highlight": [[4, 0], [5, 0]]}, {"k": "barchart", "cats": ["0", "1", "2", "3", "4", "5 or more"], "vals": [4, 6, 7, 3, 2, 3], "title": "Birds seen"}, {"k": "numberline", "from": 0, "to": 6, "step": 1, "labels": "all", "marks": [4, 5]}],
        [{"k": "datatable", "title": "Prices", "cols": ["Price (QR)"], "rows": ["sandwich", "juice", "fruit cup"], "data": [[6], [3], [4]]}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [10, 10], "answer": 20}, {"k": "barchart", "cats": ["sandwich", "juice", "fruit cup"], "vals": [6, 3, 4], "title": "Prices"}],
        [{"k": "datatable", "title": "Birds seen", "cols": ["Children"], "rows": ["0", "1", "2", "3", "4", "5 or more"], "data": [[4], [6], [7], [3], [2], [3]]}, {"k": "barchart", "cats": ["0", "1", "2", "3", "4", "5 or more"], "vals": [4, 6, 7, 3, 2, 3], "title": "Birds seen"}, {"k": "counters", "n": 6, "label": "6 counters"}],
    ],
    "exit": [
        [{"k": "datatable", "title": "Colors", "cols": ["Children"], "rows": ["blue", "red", "green"], "data": [[17], [3], [9]]}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "blue", "value": 17}, {"label": "red", "value": 3}], "diff": "?", "answer": 14}, {"k": "barchart", "cats": ["blue", "red", "green"], "vals": [17, 3, 9], "title": "Colors"}],
        [{"k": "datatable", "title": "50 m run", "cols": ["Time (seconds)"], "rows": ["Amir", "Dana", "Rami", "Omar"], "data": [[9], [11], [8], [12]]}, {"k": "barchart", "cats": ["Amir", "Dana", "Rami", "Omar"], "vals": [9, 11, 8, 12], "title": "50 m run"}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "array", "rows": 8, "cols": 7, "split": 5, "showTotal": True}, {"k": "array", "rows": 8, "cols": 7, "split": 5, "showTotal": True}),
        ([{"k": "geoboard"}, {"k": "grid", "cols": 8, "rows": 6}], {"k": "grid", "cols": 8, "rows": 6}),
        ({"k": "angle", "deg": 120}, {"k": "angle", "deg": 120}),
        ({"k": "pvchart", "cols": ["H", "T", "O"], "digits": 604}, {"k": "column", "op": "-", "a": 604, "b": 275}),
    ],
    "prereq": [
        ({"k": "datatable", "title": "Fruit", "cols": ["Children"], "rows": ["apple", "banana", "mango"], "data": [[8], [12], [6]], "highlight": [[1, 0]]}, {"k": "barchart", "cats": ["apple", "banana", "mango"], "vals": [8, 12, 6], "title": "Fruit"}),
        ({"k": "column", "op": "-", "a": 32, "b": 14}, {"k": "numberline", "from": 14, "to": 32, "step": 1, "labels": [14, 20, 30, 32], "jumps": [[14, 20, "6"], [20, 30, "10"], [30, 32, "2"]]}),
        ({"k": "column", "op": "+", "a": 45, "b": 27}, {"k": "pvchart", "cols": ["T", "O"], "digits": 45}),
    ],
    "ido": [
        ({"k": "datatable", "title": "Pool", "cols": ["Swimmers"], "rows": ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"], "data": [[31], [16], [18], [22], [37], ["?"], [41]], "highlight": [[4, 0]]}, {"k": "datatable", "title": "Pool", "cols": ["Swimmers"], "rows": ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"], "data": [[31], [16], [18], [22], [37], ["?"], [41]], "highlight": [[4, 0]]}),
        ({"k": "datatable", "title": "Pool", "cols": ["Swimmers"], "rows": ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"], "data": [[31], [16], [18], [22], [37], ["?"], [41]]}, {"k": "barmodel", "mode": "partwhole", "whole": 103, "parts": [41, "?"], "labels": ["Sat", "Fri"], "answer": 62}),
        ({"k": "barmodel", "mode": "compare", "bars": [{"label": "Grade 4", "value": 11}, {"label": "Grade 2", "value": 3}], "diff": "?", "answer": 8}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "Grade 4", "value": 11}, {"label": "Grade 2", "value": 3}], "diff": "?", "answer": 8}),
    ],
    "wedo": [
        ({"k": "datatable", "title": "Favorite sports", "cols": ["Grade 2", "Grade 4"], "rows": ["Football", "Swimming", "Basketball", "Running"], "data": [[5, 15], [32, 14], [18, 23], [3, 11]], "totals": "rows"}, {"k": "datatable", "title": "Favorite sports", "cols": ["Grade 2", "Grade 4"], "rows": ["Football", "Swimming", "Basketball", "Running"], "data": [[5, 15], [32, 14], [18, 23], [3, 11]], "totals": "rows"}),
        ({"k": "datatable", "title": "Favorite sports", "cols": ["Grade 2", "Grade 4"], "rows": ["Football", "Swimming", "Basketball", "Running"], "data": [[5, 15], [32, 14], [18, 23], [3, 11]], "totals": "cols"}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [5, 32, 18, 3], "answer": 58}),
        ({"k": "datatable", "title": "50 m run", "cols": ["Time (seconds)"], "rows": ["Amir", "Dana", "Rami", "Omar"], "data": [[9], [11], [8], [12]]}, {"k": "numberline", "from": 0, "to": 12, "step": 1, "labels": "all", "marks": [8, 9, 11, 12]}),
        ({"k": "datatable", "title": "Canteen", "cols": ["Lunches"], "rows": ["Sun", "Mon", "Tue", "Wed", "Thu"], "data": [[23], [18], [26], [27], ["?"]]}, {"k": "barmodel", "mode": "partwhole", "whole": 145, "parts": [23, 18, 26, 27, "?"], "answer": 51}),
    ],
    "youdo": [
        ({"k": "datatable", "title": "Books", "cols": ["Books"], "rows": ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday"], "data": [[14], [21], [17], [25], [30]], "highlight": [[2, 0]]}, {"k": "barchart", "cats": ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday"], "vals": [14, 21, 17, 25, 30], "title": "Books"}),
        ({"k": "datatable", "title": "Books", "cols": ["Books"], "rows": ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday"], "data": [[14], [21], [17], [25], [30]]}, {"k": "barchart", "cats": ["Sun", "Mon", "Tue", "Wed", "Thu"], "vals": [14, 21, 17, 25, 30], "step": 5}),
        ({"k": "barmodel", "mode": "compare", "bars": [{"label": "Thursday", "value": 30}, {"label": "Sunday", "value": 14}], "diff": "?", "answer": 16}, {"k": "datatable", "title": "Books", "cols": ["Books"], "rows": ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday"], "data": [[14], [21], [17], [25], [30]]}),
        ({"k": "datatable", "title": "Classes", "cols": ["Boys", "Girls"], "rows": ["4A", "4B", "4C"], "data": [[12, 13], [14, 11], [10, 15]], "highlight": [[1, 0], [1, 1]]}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [14, 11], "labels": ["boys", "girls"], "answer": 25}),
        ({"k": "datatable", "title": "Classes", "cols": ["Boys", "Girls"], "rows": ["4A", "4B", "4C"], "data": [[12, 13], [14, 11], [10, 15]]}, {"k": "barchart", "cats": ["4A", "4B", "4C"], "vals": [12, 14, 10], "vals2": [13, 11, 15], "series": ["Boys", "Girls"]}),
        ({"k": "datatable", "title": "Birds seen", "cols": ["Children"], "rows": ["0", "1", "2", "3", "4", "5 or more"], "data": [[4], [6], [7], [3], [2], [3]], "highlight": [[4, 0], [5, 0]]}, {"k": "numberline", "from": 0, "to": 6, "step": 1, "labels": "all", "marks": [4, 5]}),
        ({"k": "coins", "bills": [10, 10], "price": "QR 15", "grade": 4}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [10, 10], "answer": 20}),
        ({"k": "counters", "n": 6, "label": "6 counters"}, {"k": "datatable", "title": "Birds seen", "cols": ["Children"], "rows": ["0", "1", "2", "3", "4", "5 or more"], "data": [[4], [6], [7], [3], [2], [3]]}),
    ],
    "exit": [
        ({"k": "barmodel", "mode": "compare", "bars": [{"label": "blue", "value": 17}, {"label": "red", "value": 3}], "diff": "?", "answer": 14}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "blue", "value": 17}, {"label": "red", "value": 3}], "diff": "?", "answer": 14}),
        ({"k": "datatable", "title": "50 m run", "cols": ["Time (seconds)"], "rows": ["Amir", "Dana", "Rami", "Omar"], "data": [[9], [11], [8], [12]]}, {"k": "barchart", "cats": ["Amir", "Dana", "Rami", "Omar"], "vals": [9, 11, 8, 12], "title": "50 m run"}),
    ],
})
# ---- end best tools ----
