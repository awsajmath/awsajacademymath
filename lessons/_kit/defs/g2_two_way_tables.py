"""Grade 2 · Two-way tables.
Sources: WRM Y3 Summer Block 5 (Statistics) Step 6 teaching slides, worksheet, answers, true / false and its Guide D
teaching guide (Curriculum Hub). A two-way table shows 2 things at once: one set of choices down the rows, another across
the columns. Every box needs its row AND its column. A total is the whole row or column; a missing box is the whole
minus the known part. Simplified for Grade 2 (SPED / ELL), numbers within 100. Test formats: True / False, "Explain",
2-step questions with a working grid (multistep=True). Year build yb55. The site lists this title in G2 W25."""
from defs._yb55 import (N, attach, finish_warm, guide, gd, big, fr, frs, pick, TF, wq, Wm, calc, ttable, bar_graph, clock, pic_graph)

NL = lambda a, b, s=1: {"k": "numberline", "from": a, "to": b, "step": s, "labels": "ends"}
PW = lambda w, a: {"k": "partwhole", "whole": w, "parts": [a, None]}
GRID = lambda c=10, r=4: {"k": "grid", "cols": c, "rows": r}
BM = lambda a, b: {"k": "barmodel", "mode": "compare", "bars": [{"label": "A", "value": a}, {"label": "B", "value": b}], "diff": "?"}

SPORT = ttable(["", "Boys", "Girls"], [["Swim", 5, 4], ["Run", 3, 6]])
BALL = lambda tot: ttable(["", "Boys", "Girls", "Total"], [["Football", 12, 8, tot[0]], ["Tennis", 5, 9, tot[1]]], w0=160, w=100)

WARM4 = [
    calc("7 + 8 =", "15", "Addition facts", "fluency"),
    Wm(wq("How many more chose blue than red?", pic_graph(["Red", "Blue"], [5, 8], per=8)) + big("{B} more"), "3", "Compare the 2 rows.", "Picture graphs", "last week"),
    calc("100 dh − 40 dh =", "60 dh", "Money", "last month"),
    calc("65 − 30 =", "35", "Subtract tens", "last term"),
]

L = dict(
    id="G2_Two_way_tables", warm_h=30, check_h=46,
    tools=["datatable", "partwhole", "numberline", "barmodel"],
    grade="Grade 2",
    title="Two-way tables",
    ican="I can read a two-way table and find totals.",
    ccss="2.MD.D.10",
    wrm="WRM Year 3 · Summer Block 5 · Step 6",
    prereq=[
        dict(q=wq("How many chose apple?", ttable(["Fruit", "Children"], [["Apple", 6], ["Pear", 4]])) + big("{B}"), a="6", slide="Read the table."),
        dict(q=big("12 + 7 = {B}"), a="19", slide="12 + 7 = ___", calc=True),
        dict(q=big("10 − 5 = {B}"), a="5", slide="10 − 5 = ___", calc=True),
    ],
    intro=dict(
        vocab=[("row", "goes across"), ("column", "goes down"), ("total", "a whole row or column added")],
        svg=SPORT,
        rule="Find the row. Find the column. Read the box where they meet.",
        stem="The rows tell me ___. The columns tell me ___.",
    ),
    ido=[
        dict(prompt="How many girls chose Run?", svg=SPORT, work=big("{B} girls"), a="6", notes="Row: Run. Column: Girls. They meet at 6."),
        dict(prompt="Find the total for Swim.", svg=ttable(["", "Boys", "Girls", "Total"], [["Swim", 5, 4, None], ["Run", 3, 6, 9]], w0=130, w=100),
             work="", a="9", notes="The total is the whole row: 5 + 4 = 9."),
        dict(prompt="Find the missing number.", svg=ttable(["", "Class A", "Class B", "Total"], [["Car", 5, None, 10]], w0=110, w=120),
             work="", a="5", notes="The total is the whole. 10 − 5 = 5."),
    ],
    wedo=[
        dict(prompt="How many boys chose Football?", svg=BALL([20, 14]), work=big("{B} boys"), a="12"),
        dict(prompt="Find the totals.", svg=BALL([None, None]), work="", a="20; 14"),
        dict(prompt="Tiny says: “42 people came on Saturday.” Circle True or False.",
             svg=ttable(["", "Adults", "Children"], [["Saturday", 42, 13], ["Sunday", 30, 20]], w0=160, w=130), work=TF,
             a="False. 42 is only the adults. 42 + 13 = 55."),
        dict(prompt="How many more chose Football than Tennis?", svg=BALL([20, 14]), work=big("{B} more"), a="6"),
    ],
    youdo=[
        dict(stars=1, prompt="How many girls chose Blue?", svg=ttable(["", "Boys", "Girls"], [["Red", 4, 3], ["Blue", 2, 6]]), work=big("{B} girls"), a="6"),
        dict(stars=1, prompt="How many children in Class 2 chose Banana?", svg=ttable(["", "Class 1", "Class 2"], [["Apple", 7, 5], ["Banana", 3, 8]], w0=150, w=120),
             work=big("{B} children"), a="8"),
        dict(stars=1, prompt="Find the total for Apple.", svg=ttable(["", "Class 1", "Class 2", "Total"], [["Apple", 7, 5, None], ["Banana", 3, 8, 11]], w0=140, w=110),
             work="", a="12"),
        dict(stars=2, prompt="Complete the table.", svg=ttable(["", "Class A", "Class B", "Total"], [["Walk", 6, 4, None], ["Bus", None, 5, 8]], w0=110, w=115),
             work="", a="Walk total 10; Bus Class A 3"),
        dict(stars=2, prompt="Find the missing number.", svg=ttable(["", "Class 1", "Class 2", "Total"], [["Bike", None, 3, 7]], w0=110, w=115),
             work="", a="4"),
        dict(stars=2, prompt="1. How many children chose Swim? 2. How many more chose Swim than Run?",
             svg=ttable(["", "Boys", "Girls"], [["Swim", 8, 7], ["Run", 3, 6]]), work=frs("1. {B} children", "2. {B} more"), a="15; 6", multistep=True),
        dict(stars=3, wide=True, prompt="Complete the table. Use the totals.",
             svg=ttable(["", "Boys", "Girls", "Total"], [["Cats", 4, None, 9], ["Dogs", None, 4, 7], ["Total", 7, None, 16]], w0=130, w=110, rh=58, fs=28),
             work="", a="Cats girls 5; Dogs boys 3; Girls total 9", multistep=False),
        dict(stars=3, prompt="Circle True or False. The Girls total is 9. Explain.",
             svg=ttable(["", "Boys", "Girls"], [["Red", 4, 3], ["Blue", 2, 6]]), work=TF + fr("{B} + {B} = 9"), a="True. 3 + 6 = 9."),
    ],
    exit=[
        dict(wide=True, prompt="How many more children chose Football than Rugby?",
             svg=ttable(["", "Class 3", "Class 4", "Total"], [["Football", 22, 18, 40], ["Rugby", 12, 8, 20]], w0=150, w=110), work=big("{B} more"), a="20"),
        dict(wide=True, prompt="A row total is 10. One part is 5. Find the missing part.", work=big("10 − 5 = {B}"), a="5"),
    ],
)
L["student_intro"] = "In this lesson we will read two-way tables. We find a row, a column and the totals."
finish_warm(L, WARM4, "Give counters for box 1 and box 2, dirham coins for box 3 and a number line for box 4.")

L["guide_src"] = "Guide D · WRM Y3 · Summer · Block 5 · Step 6 · Two-way tables"
L["guide_url"] = "https://drive.google.com/file/d/1DrVL3rnErnhC1oVjcGZFFIgV1uB0V8di/view"
L["guide"] = guide(
    one="A two-way table shows 2 things at once: every box is fixed by its row and its column. “The rows tell me ___. The columns tell me ___.”",
    dnm="every box needs a row AND a column. One box is not the total. A missing box is the whole minus the part.",
    model="The table itself, one row and one column shaded so the box where they meet stands out; a part-whole model for missing numbers.",
    avoid="Re-counting when the total is already there; guessing a missing box.",
    strands=["addition facts (fluency)", "picture graphs (last week)", "money (last month)", "subtract tens (last term)"],
    checks=["Reads a simple table.", "12 + 7 = 19.", "10 − 5 = 5."],
    gate="if reading a one-column table is not secure, read simple tables first, finger on the label.",
    vocab=[("row", "goes across"), ("column", "goes down"), ("total", "the whole row or column")],
    words=["“Point to the row. Now point to the column. What is in that box?”", "“What is the total for this row?”", "“The total is the whole. Whole minus part.”"],
    routine="Find the row, find the column, read the box, check with the total.",
    route=["Name the rows and the columns.", "Read one box: finger across the row, then down the column.", "Find a row or column total: add the boxes.",
           "Compare with totals: how many more.", "Find a missing box: whole − part.", "Complete a table, then explain."],
    ido_watch=["<b>Reads the wrong box:</b> “Finger on the row label, slide across. Finger on the column label, slide down.”",
               "<b>Adds for a missing box:</b> “The total is the whole. Take away the part.”"],
    talk="Partner A says a row and a column; partner B finds the box and says the number. Swap.",
    wedo_watch=["<b>Agrees with Tiny:</b> “42 is adults only. Who else came on Saturday?”", "<b>Re-counts instead of using the total:</b> “The total is there. Use it.”"],
    stuck="Cover the other rows with paper; give the whole and one part: “10 − 5 = ?”",
    indep="Check every student's first ★ problem within 2 minutes. Give a ruler or strip to cover rows.",
    skip="Protect: read a box and find a row total. Leave completing the full table and the Explain until it is secure.",
    exits=["40 − 20 = 20 more.", "5."],
    show="Show the Saturday table. “Tiny says 42 people came on Saturday. Do you agree? How do you know?” (No: 42 + 13 = 55.)",
    stems="“The rows tell me ___. The columns tell me ___.” “___ ___ chose ___.” “The total is ___ because ___ + ___ = ___.”",
    support="Rulers or strips to cover rows, highlighters, part-whole mats, number lines.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: row, column, total.",
                      point="Each box belongs to one row and one column, so we need both labels to know what the number means.",
                      ell="Gesture: a flat hand moving across for “row”, a hand moving down for “column”. Students copy and say it.",
                      student="“The rows tell me the sport. The columns tell me boys or girls.” Rehearse: choral, partner, on your own.",
                      tier2="Give 2 strips of paper: one across the row, one down the column; read the box they show.",
                      watch="Students who mix up row and column. Response: “Row goes across. Column goes down.”")

attach(L, {
    "prereq": [
        N("In this problem we read a table.", "Find the Apple row and read across: 6.", ["Find Apple.", "Read across: 6."], "Frame: “6 children chose apple.”",
          "Finger on Apple, slide across.", "Reading 4. Response: “Which row says Apple?”", tools=[{"k": "datatable", "cols": ["Children"], "rows": ["Apple", "Pear"], "data": [[6], [4]], "corner": "Fruit"}, NL(0, 10)]),
        N("In this problem we add.", "12 + 7: 2 + 7 = 9, so 19.", ["Add the ones: 2 + 7 = 9.", "Keep the ten: 19."], "Frame: “12 + 7 = 19.”",
          "Count on 7 from 12.", "Writing 91. Response: “1 ten, 9 ones.”", tools=[NL(10, 20)]),
        N("In this problem we find a part.", "Whole 10, one part 5: the other part is 5.", ["Start at 10.", "Take away 5."], "Frame: “10 − 5 = 5.”",
          "Use a part-whole model.", "Writing 15. Response: “Take away.”", tools=[PW(10, 5)]),
    ],
    "ido": [
        N("In this problem we read one box.", "Row Run, column Girls: they meet at 6.", ["Finger on Run, slide across.", "Finger on Girls, slide down.", "Read where they meet: 6."],
          "Frame: “6 girls chose run.”", "Use 2 strips of paper to show the row and the column.", "Reading 3 (boys). Response: “Check the column label.”",
          say="“Point to the row. Now point to the column. What is in that box?”", tools=[{"k": "datatable", "cols": ["Boys", "Girls"], "rows": ["Swim", "Run"], "data": [[5, 4], [3, 6]]}, NL(0, 10)]),
        N("In this problem we find a total.", "The Swim row is 5 boys and 4 girls: 5 + 4 = 9.", ["Find the Swim row.", "Add the boxes: 5 + 4.", "Write 9 in Total."],
          "Frame: “The total for Swim is 9.”", "Count on from 5.", "Writing 5 or 4. Response: “The total is the whole row.”", tools=[{"k": "datatable", "cols": ["Boys", "Girls"], "rows": ["Swim", "Run"], "data": [[5, 4], [3, 6]], "totals": "rows", "hideTotals": True}, PW(9, 5)]),
        N("In this problem a box is missing.", "Total 10 is the whole; Class A 5 is a part: 10 − 5 = 5.", ["Find the total: 10.", "Find the part: 5.", "10 − 5 = 5."],
          "Frame: “The missing number is 5 because 5 + 5 = 10.”", "Use a part-whole model.", "Adding 10 + 5. Response: “The total is the whole.”",
          student="“The total is the whole. Whole minus part.”", tools=[{"k": "datatable", "cols": ["Class A", "Class B"], "rows": ["Car"], "data": [[5, ""]], "totals": "rows"}, PW(10, 5)]),
    ],
    "wedo": [
        N("In this problem we read one box.", "Row Football, column Boys: 12.", ["Find the row.", "Find the column.", "Read 12."], "Frame: “12 boys chose football.”",
          "Use 2 strips of paper.", "Reading 20 (the total). Response: “Boys only.”", tools=[{"k": "datatable", "cols": ["Boys", "Girls"], "rows": ["Football", "Tennis"], "data": [[12, 8], [5, 9]], "totals": "rows"}, NL(0, 20)]),
        N("In this problem we find totals.", "Football 12 + 8 = 20. Tennis 5 + 9 = 14.", ["Add the Football row.", "Add the Tennis row.", "Write each total."],
          "Frame: “The total for Football is 20.”", "Use a number line to add.", "Adding down the column. Response: “Total is at the end of the row.”",
          tools=[{"k": "datatable", "cols": ["Boys", "Girls"], "rows": ["Football", "Tennis"], "data": [[12, 8], [5, 9]], "totals": "rows", "hideTotals": True}, NL(0, 20)]),
        N("In this problem we check Tiny's idea.", "42 is only the adults. Saturday is 42 + 13 = 55.", ["Find the Saturday row.", "Add both boxes.", "Circle False."],
          "Frame: “Tiny is not right. 55 people came.”", "Cover Sunday with paper.", "Circling True. Response: “Did children come too?”", tools=[{"k": "datatable", "cols": ["Adults", "Children"], "rows": ["Saturday", "Sunday"], "data": [[42, 13], [30, 20]]}, NL(40, 60)]),
        N("In this problem we compare totals.", "Football 20, Tennis 14: 20 − 14 = 6.", ["Read the 2 totals.", "Find the difference: 6."], "Frame: “6 more chose football.”",
          "Use a bar model: 20 and 14.", "Adding 20 + 14. Response: “How many more: compare.”", tools=[{"k": "datatable", "cols": ["Boys", "Girls"], "rows": ["Football", "Tennis"], "data": [[12, 8], [5, 9]], "totals": "rows"}, BM(20, 14)]),
    ],
    "youdo": [
        N("In this problem we read one box.", "Row Blue, column Girls: 6.", ["1. Find Blue.", "2. Find Girls.", "3. Read the box."], "Frame: “6 girls chose blue.”",
          "Use 2 strips.", "Reading 2. Response: “Check the column.”", tell="“Row first, then column.”", tools=[{"k": "datatable", "cols": ["Boys", "Girls"], "rows": ["Red", "Blue"], "data": [[4, 3], [2, 6]]}, NL(0, 10)]),
        N("In this problem we read one box.", "Row Banana, column Class 2: 8.", ["1. Find Banana.", "2. Find Class 2.", "3. Read the box."], "Frame: “8 children chose banana.”",
          "Use 2 strips.", "Reading 3. Response: “Class 2 is the second column.”", tell="“Read both labels.”", tools=[{"k": "datatable", "cols": ["Class 1", "Class 2"], "rows": ["Apple", "Banana"], "data": [[7, 5], [3, 8]]}, NL(0, 10)]),
        N("In this problem we find a total.", "Apple row: 7 + 5 = 12.", ["1. Find the Apple row.", "2. Add the boxes."], "Frame: “The total for Apple is 12.”",
          "Count on 5 from 7.", "Writing 7. Response: “Add the whole row.”", tell="“Total: add the row.”", tools=[{"k": "datatable", "cols": ["Class 1", "Class 2"], "rows": ["Apple", "Banana"], "data": [[7, 5], [3, 8]], "totals": "rows", "hideTotals": True}, NL(0, 15)]),
        N("In this problem we complete a table.", "Walk total 6 + 4 = 10. Bus Class A: 8 − 5 = 3.", ["1. Add the Walk row.", "2. Bus: total minus the part.", "3. Write both."],
          "Frame: “The missing number is 3 because 3 + 5 = 8.”", "Use a part-whole model for Bus.", "Writing 13 for Bus. Response: “The total is the whole.”",
          tell="“Some boxes add. Some boxes take away.”", tools=[{"k": "datatable", "cols": ["Class A", "Class B"], "rows": ["Walk", "Bus"], "data": [[6, 4], ["", 5]], "totals": "rows", "hideTotals": True}, PW(8, 5)]),
        N("In this problem a box is missing.", "Total 7, Class 2 is 3: 7 − 3 = 4.", ["1. Find the total.", "2. Take away the part."], "Frame: “The missing number is 4.”",
          "Use a part-whole model.", "Writing 10. Response: “Whole minus part.”", tell="“Check: 4 + 3 = 7.”", tools=[{"k": "datatable", "cols": ["Class 1", "Class 2"], "rows": ["Bike"], "data": [["", 3]], "totals": "rows"}, PW(7, 3)]),
        N("In this problem there are 2 steps.", "Swim: 8 + 7 = 15. Run: 3 + 6 = 9. 15 − 9 = 6.", ["1. Add the Swim row: 15.", "2. Add the Run row: 9.", "3. Compare: 15 − 9 = 6."],
          "Frame: “6 more chose swim.”", "Write each row total at the side of the table first.", "Comparing one box only. Response: “Use the whole rows.”",
          tell="“Find both totals first.”", tools=[{"k": "datatable", "cols": ["Boys", "Girls"], "rows": ["Swim", "Run"], "data": [[8, 7], [3, 6]]}, BM(15, 9)]),
        N("In this problem we use the totals.", "Cats: 9 − 4 = 5 girls. Dogs: 7 − 4 = 3 boys. Girls: 5 + 4 = 9 (or 16 − 7).",
          ["1. Cats row: 9 − 4.", "2. Dogs row: 7 − 4.", "3. Girls column: 5 + 4. Check with 16."], "Frame: “The missing number is ___ because ___.”",
          "Do one box at a time; write the number sentence on the grid.", "Guessing. Response: “Which total helps?”",
          tell="“Find a row or column with only 1 box missing.”", reveals="Uses row and column totals. Skip if overloaded.", tools=[{"k": "datatable", "cols": ["Boys", "Girls"], "rows": ["Cats", "Dogs"], "data": [[4, ""], ["", 4]], "totals": "both", "hideTotals": True}, PW(9, 4)]),
        N("In this problem we explain.", "Girls column: 3 + 6 = 9, so True.", ["1. Find the Girls column.", "2. Add down: 3 + 6.", "3. Circle True."],
          "Frame: “It is true because 3 + 6 = 9.”", "Run a finger down the column.", "Adding the row. Response: “Girls is a column. Go down.”",
          tell="“Check with adding.”", reveals="Adds a column to check a total. Skip if overloaded.", tools=[{"k": "datatable", "cols": ["Boys", "Girls"], "rows": ["Red", "Blue"], "data": [[4, 3], [2, 6]]}, NL(0, 10)]),
    ],
    "exit": [
        N("In this problem we compare totals.", "40 − 20 = 20.", ["Use the Total column."], "Read the question aloud.", "Read aloud; no prompting.",
          "Comparing one class only. Note it.", reveals="Uses row totals to compare.", tools=[{"k": "datatable", "cols": ["Class 3", "Class 4"], "rows": ["Football", "Rugby"], "data": [[22, 18], [12, 8]], "totals": "rows"}]),
        N("In this problem a part is missing.", "10 − 5 = 5.", ["Whole minus part."], "Read the question aloud.", "Read aloud.",
          "Adding. Note it.", reveals="Finds a missing value from the total."),
    ],
})
