"""G2 · The 8 times-table.
Sources: WRM Y3 Autumn Block 3 (Multiplication and division) Step 14 teaching slides, worksheet, answers, true or
false, TA pre-teach and its Guide D teaching guide (Curriculum Hub). Count in 8s on a track and a number line (jumps
from 0), multiplication and division facts of the 8 times-table, arrays (fact families), derive a fact from a known
one (5 × 8 = 40, so 7 × 8 is 2 more 8s), the 4s and 8s tracks (8s are double 4s). CCSS test item added (3.OA.A.3): a
rows word problem with no picture (8 rows of 4 seeds). Test formats: missing-number facts, true or false, circle 1
answer, Explain, a 2-step word problem with its own working grid (work=True). Pictures are our own. Year build yb62."""
from lessons import yes_no, lines
from defs._yb43 import N, attach, finish_warm, guide, gd, fr, frs, wq, Wm, calc, mc, big, finish36
from defs._yb40 import tf_rows
from defs._yb62 import ring_groups, array, nl0, ctrack, track2, gurl

WARM4 = [
    calc("7 × 4 =", "28", "Multiply", "fluency"),
    calc("40 ÷ 8 =", "5", "Divide", "last week"),
    calc("3 × 8 =", "24", "Multiply", "last week"),
    calc("83 − 46 =", "37", "Subtract", "last term"),
]

L = dict(
    id="G2_The_8_times_table", warm_h=30, check_h=46,
    tools=["multchart", "numberline", "array", "equalgroups"],
    grade="Grade 2",
    title="The 8 times-table",
    ican="I can count in 8s. I can use the 8 times-table to multiply and divide.",
    ccss="3.OA.C.7, 3.OA.A.3",
    wrm="WRM Year 3 · Autumn Block 3 · Step 14",
    prereq=[
        dict(q='<p class="big">2 × 8 =</p>', a="16", slide="2 × 8 = ___", calc=True),
        dict(q='<p class="big">16 ÷ 8 =</p>', a="2", slide="16 ÷ 8 = ___", calc=True),
        dict(q='<p class="big">4 × 4 =</p>', a="16", slide="4 × 4 = ___", calc=True),
    ],
    intro=dict(
        vocab=[("times-table", "the facts for 1 number: 1 × 8, 2 × 8 …"), ("multiple", "a number in a times-table: 8, 16, 24 …"),
               ("fact family", "the × and ÷ facts made from 3 numbers")],
        svg=track2(4, 8, 6),
        rule="Count in 8s: 8, 16, 24, 32, 40. Each 8s number is double the 4s number above it.",
        stem="___ × 8 = ___. ___ ÷ 8 = ___. I know ___, so ___.",
    ),
    ido=[
        dict(wide=True, prompt="Count in 8s. Complete the track.", svg=ctrack([0, 8, 16, 24, None, None, None, None, None]), a="32, 40, 48, 56, 64",
             notes="Add 8 each time. Check with double the 4s: 4 × 4 = 16, so 4 × 8 = 32."),
        dict(prompt="Write 2 × and 2 ÷ facts.", svg=array(3, 8, r=12, gap=9), work=frs("3 × 8 = {B}", "8 × 3 = {B}", "24 ÷ 8 = {B}", "24 ÷ 3 = {B}"),
             a="24. 24. 3. 8.", notes="3 rows of 8 is 24. Turn it round: 8 × 3. Divide: 24 ÷ 8 = 3 rows, 24 ÷ 3 = 8 in each row."),
        dict(prompt="Use a fact you know.", work=frs("5 × 8 = 40", "7 × 8 = {B}"), a="56", notes="7 × 8 is 2 more 8s than 5 × 8: 40 + 8 + 8 = 56."),
    ],
    wedo=[
        dict(wide=True, prompt="Amir draws 7 jumps of 8. Where does he end?", svg=nl0(0, 56, 8, W_=520, fs=24, jumps=[(i, i + 8, "") for i in range(0, 56, 8)], blanks=(56,)),
             work=big("7 × 8 = {B}"), a="56"),
        dict(prompt="Complete.", work=frs("6 × 8 = {B}", "{B} × 8 = 56", "72 ÷ 8 = {B}"), a="48. 7. 9."),
        dict(prompt="5 boats. 8 people in each boat. How many people?", work=fr("{B} people") + big("5 × 8 = {B}"), a="40 people"),
        dict(prompt="Kim says: “32 is in the 4 times-table and the 8 times-table.” Is Kim right? Explain.", work=yes_no() + lines(1),
             a="Yes. 8 × 4 = 32 and 4 × 8 = 32."),
    ],
    youdo=[
        dict(stars=1, wide=True, prompt="Count back in 8s. Complete the track.", svg=ctrack([96, 88, 80, None, None, None, None]), a="72, 64, 56, 48"),
        dict(stars=1, prompt="Complete.", work=frs("4 × 8 = {B}", "8 × 8 = {B}"), a="32. 64."),
        dict(stars=1, prompt="How many?", svg=ring_groups(4, 8, r=12, per_row=2), work=big("4 × 8 = {B}"), a="32"),
        dict(stars=2, prompt="Complete.", work=frs("{B} ÷ 8 = 5", "8 × {B} = 80"), a="40. 10."),
        dict(stars=2, prompt="Ali plants 8 rows of seeds. Each row has 4 seeds. How many seeds does Ali plant?", work=fr("{B} seeds") + big("8 × 4 = {B}"),
             a="32 seeds"),
        dict(stars=2, prompt="Which number is in the 8 times-table? Circle 1.", work=mc(["36", "48", "60"]), a="b) 48"),
        dict(stars=3, wide=True, prompt="Circle True or False for each one.", work=tf_rows("9 × 8 = 72", "64 ÷ 8 = 7", "6 × 8 = 8 × 6"),
             a="True. False (64 ÷ 8 = 8). True."),
        dict(stars=3, wide=True, work=True,
             prompt="5 big boats hold 8 people each. 8 small boats hold 4 people each. How many people is that altogether?",
             a="5 × 8 = 40; 8 × 4 = 32; 40 + 32 = 72 people"),
    ],
    exit=[
        dict(wide=True, prompt="Complete.", work=frs("6 × 8 = {B}", "72 ÷ 8 = {B}"), a="48. 9."),
        dict(wide=True, prompt="5 × 8 = 40. Use it to find 7 × 8. Explain.", work=big("7 × 8 = {B}") + lines(1), a="56. 2 more 8s: 40 + 16 = 56."),
    ],
)
L["student_intro"] = "In this lesson we will learn the 8 times-table. We use it to multiply and divide."
finish_warm(L, WARM4, "Counters in groups of 4 for box 1; cube towers of 8 for boxes 2 and 3; a number line for box 4.")

L["guide_src"] = "Guide D · WRM Y3 · Autumn · Block 3 · Step 14 · The 8 times-table"
L["guide_url"] = gurl("G2", 3, 14)
L["guide"] = guide(
    one="The 8 times-table is counting in 8s from 0, and each fact gives a division too: “5 × 8 = 40, so 40 ÷ 8 = 5”; a known fact finds a new one (7 × 8 is 2 more 8s than 5 × 8).",
    dnm="count in 8s from 0 (not from 1). Every 8s fact is double the 4s fact. Each × fact has ÷ facts in its family.",
    model="A 4s track over an 8s track (double), a number line with jumps of 8, arrays with rows of 8.",
    avoid="Counting every 8s fact from 0 each time; use an anchor fact (5 × 8 = 40, 10 × 8 = 80).",
    strands=["multiply (fluency)", "divide by 8 (last week)", "multiply by 8 (last week)", "subtract (last term)"],
    checks=["2 × 8 = 16.", "16 ÷ 8 = 2.", "4 × 4 = 16."],
    gate="if × 8 and ÷ 8 are not secure, go back to the last 2 steps with cube towers of 8. Run the TA pre-teach: count in 8s on a track.",
    vocab=[("times-table", "the facts for 1 number: 1 × 8, 2 × 8 …"), ("multiple", "a number in a times-table: 8, 16, 24 …"),
           ("fact family", "the × and ÷ facts made from 3 numbers")],
    words=["“Count in 8s from 0.”", "“What fact do you know? How many more 8s?”", "“What is the double of the 4s fact?”", "“What division goes with it?”"],
    routine="Count in 8s, find the fact, say the family (×, ×, ÷, ÷), check with the 4s doubled.",
    route=["Count in 8s on a track (forwards and back).", "Arrays: the 4 facts in a family.", "Anchor facts: 5 × 8 = 40, 10 × 8 = 80.",
           "Derive: 7 × 8 = 40 + 16 = 56.", "Number line: 7 jumps of 8 from 0."],
    ido_watch=["<b>Adds 8 wrongly at the tens (24 → 31)</b>: “Make 10: 24 + 6 + 2.”", "<b>Starts the number line at 1</b>: “Jumps start at 0.”"],
    talk="Partner A says an 8s fact. Partner B says a division in the same family. Swap.",
    wedo_watch=["<b>Says Kim is wrong</b>: “Find 32 in the 4s track and in the 8s track.”", "<b>Writes 9 for 64 ÷ 8</b>: “What is 8 × 8?”"],
    stuck="Use the 4s track over the 8s track. Find the 4s fact, then double it.",
    indep="Check every student's first ★ problem within 2 minutes. A multiplication chart (read down the 8 column) on the tables. Read each question aloud. The ★★★ word problem has grid paper.",
    skip="Protect: count in 8s, the facts and their divisions. Leave the true or false and the 2-step problem until the facts are secure.",
    exits=["6 × 8 = 48 and 72 ÷ 8 = 9: recalls a fact and its inverse.", "7 × 8 from 5 × 8: derives a fact."],
    show="Show the 4s track over the 8s track. “What do you notice?” (Each 8s number is double the 4s number.)",
    stems="“___ × 8 = ___.” “___ ÷ 8 = ___.” “I know ___, so ___.”",
    support="A multiplication chart, cube towers of 8, a number line in 8s, a 4s and 8s track.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: times-table, multiple, fact family.",
                      point="The 8s are double the 4s, because a group of 8 is 2 groups of 4. Each × fact also gives ÷ facts.",
                      ell="Point down the 2 tracks: “4, double 8. 8, double 16.” Students chorus the 8s.",
                      student="“3 × 8 = 24. 24 ÷ 8 = 3.” Rehearse: choral, partner, on your own.",
                      tier2="Cube towers of 8: count in 8s as each tower is added.")

NL = lambda n: {"k": "numberline", "from": 0, "to": 8 * n, "step": 8, "labels": "all", "jumps": [[8 * i, 8 * i + 8, ""] for i in range(n)]}
AR = lambda r: {"k": "array", "rows": r, "cols": 8, "showTotal": True}
MC = {"k": "multchart", "col": 8}
attach(L, {
    "prereq": [
        N("In this problem we multiply by 8.", "2 groups of 8: 16.", ["8, 16.", "Write 16."], "Frame: “2 × 8 = 16.”", "2 cube towers of 8.", "Writing 10. Response: “2 groups of 8.”",
          tools=[AR(2)], stuck="Gate: if × 8 is not secure, go back to multiply by 8."),
        N("In this problem we divide by 8.", "16 in groups of 8: 2.", ["Count in 8s to 16.", "Count the 8s: 2."], "Frame: “16 ÷ 8 = 2.”", "Cube towers.",
          "Writing 8. Response: “How many groups?”", tools=[AR(2)]),
        N("In this problem we multiply by 4.", "4 groups of 4: 16.", ["4, 8, 12, 16.", "Write 16."], "Frame: “4 × 4 = 16.”", "Counters.", "Writing 8. Response: “4 groups of 4.”",
          tools=[{"k": "array", "rows": 4, "cols": 4}]),
    ],
    "ido": [
        N("In this problem we count in 8s.", "Each number is 8 more: 32, 40, 48, 56, 64. 8 more is 10 more, 2 less.",
          ["Start at 0.", "Add 8 each time.", "Check: 4 × 8 = double 16 = 32."], "Chorus the 8s with a clap.", "Add a cube tower of 8 each time.",
          "24 + 8 = 31. Response: “Make 10: 24 + 6 = 30, then 2 more.”", say="“Count in 8s from 0.”", tools=[NL(8)]),
        N("In this problem we find a fact family.", "3 rows of 8 is 24, so 3 × 8, 8 × 3, 24 ÷ 8 and 24 ÷ 3 all use the same 3 numbers.",
          ["Count the rows: 3.", "8 in each row: 24.", "Turn it round: 8 × 3.", "Divide: 24 ÷ 8 = 3, 24 ÷ 3 = 8."], "Frame: “3, 8 and 24 make a fact family.”",
          "Turn the array paper round.", "Writing 24 ÷ 8 = 8. Response: “How many rows of 8?”", say="“What division goes with it?”", tools=[AR(3)]),
        N("In this problem we use a fact we know.", "7 × 8 is 2 more 8s than 5 × 8: 40 + 16 = 56.", ["Start at 5 × 8 = 40.", "2 more 8s: 16.", "40 + 16 = 56."],
          "Frame: “I know 5 × 8 = 40, so 7 × 8 = 56.”", "5 towers, add 2 more.", "Adding 2, not 2 eights. Response: “2 more GROUPS of 8.”", tools=[AR(7)]),
    ],
    "wedo": [
        N("In this problem we jump in 8s from 0.", "7 jumps of 8 from 0 end on 56.", ["Start at 0.", "Count the jumps: 7.", "Write 56."], "Partner talk: “7 jumps of 8 is 56.”",
          "Point to each jump.", "Starting at 1 (57). Response: “Jumps start at 0.”", tools=[NL(7)]),
        N("In this problem we use 8s facts.", "48, 7 and 9.", ["6 × 8: double 24 = 48.", "Which × 8 is 56? 7.", "72 ÷ 8: 9 × 8 = 72."], "Frame: “___ × 8 = ___.”",
          "Multiplication chart down the 8 column.", "Writing 8 for 72 ÷ 8. Response: “What × 8 = 72?”", tools=[MC]),
        N("In this problem boats hold 8 people.", "5 groups of 8: 40.", ["5 boats.", "8 in each.", "5 × 8 = 40."], "Frame: “There are 40 people.”", "Count in 8s on fingers.",
          "Writing 13. Response: “5 groups of 8.”", tools=[AR(5)]),
        N("In this problem we check what Kim says.", "32 is 8 × 4 and 4 × 8, so it is in both tables. Kim is right.", ["Count in 4s to 32.", "Count in 8s to 32.", "Explain."],
          "Frame: “Kim is right because ___.”", "The 4s and 8s tracks.", "Saying no. Response: “Find 32 in both.”", tools=[MC]),
    ],
    "youdo": [
        N("In this problem we count back in 8s.", "★ 72, 64, 56, 48.", ["1. 8 less each time.", "2. Write each number."], "Chorus back.", "Multiplication chart.",
          "80 − 8 = 70. Response: “8 less is 10 less, 2 more.”", tell="“8 less each time.”", tools=[NL(12)]),
        N("In this problem we use 8s facts.", "★ 32 and 64.", ["1. Double 4 × 4: 32.", "2. Double 8 × 4: 64."], "Frame: “4 × 8 = 32.”", "Chart.",
          "Writing 60. Response: “Double 32.”", tell="“Double the 4s.”", tools=[MC]),
        N("In this problem we count groups of 8.", "★ 4 groups of 8: 32.", ["1. Count the groups: 4.", "2. 4 × 8 = 32."], "Frame: “4 × 8 = 32.”", "Cube towers.",
          "Writing 12. Response: “Count in 8s.”", tell="“Count in 8s.”", tools=[AR(4)]),
        N("In this problem numbers are missing.", "★★ 40 ÷ 8 = 5 and 8 × 10 = 80.", ["1. Which number ÷ 8 is 5? 5 × 8.", "2. 8 × what = 80? 10."], "Frame: “5 × 8 = 40, so 40 ÷ 8 = 5.”",
          "Chart.", "Writing 3 for the first box. Response: “What ÷ 8 = 5?”", tell="“Use the fact family.”", tools=[MC]),
        N("In this problem Ali plants rows of seeds.", "★★ 8 rows of 4: 32 seeds (a test item: rows with no picture).", ["1. 8 rows.", "2. 4 in each row.", "3. 8 × 4 = 32."],
          "Frame: “Ali plants 32 seeds.”", "Draw 8 rows of 4 dots.", "Writing 12. Response: “8 rows of 4, not 8 + 4.”", tell="“Rows are equal groups.”",
          tools=[{"k": "array", "rows": 8, "cols": 4, "showTotal": True}]),
        N("In this problem we find an 8s number.", "★★ 48 = 6 × 8 (a test format: circle 1 answer).", ["1. Count in 8s.", "2. 48 is there.", "3. Circle b."],
          "Read the 3 choices aloud.", "Chart.", "Circling 36. Response: “Is 36 in the 8s?”", tell="“Count in 8s.”", tools=[MC]),
        N("In this problem we check 3 sentences.", "★★★ True, false, true.", ["1. Check each fact.", "2. Circle True or False."], "Teach True = right, False = not right.",
          "Chart.", "Calling 64 ÷ 8 = 7 true. Response: “What is 7 × 8?”", tell="“Check with the 8s.”", reveals="Checks facts. Skip if overloaded.", tools=[MC]),
        N("In this problem we solve a 2-step problem.", "★★★ 5 × 8 = 40, 8 × 4 = 32, 40 + 32 = 72.", ["Step 1: 5 × 8 = 40.", "Step 2: 8 × 4 = 32.", "Step 3: 40 + 32 = 72."],
          "Frame: “First ___. Then ___.”", "Draw the boats on the grid.", "Only 1 kind of boat. Response: “Big AND small boats.”",
          tell="“Find each kind of boat. Then add.”", reveals="Solves a multi-step problem. Skip if overloaded.", tools=[AR(5)]),
    ],
    "exit": [
        N("In this problem we recall a fact and its inverse.", "48 and 9.", ["Double 24.", "9 × 8 = 72."], "Read the question aloud.", "Read aloud.", "Writing 8 for 72 ÷ 8. Note it.",
          reveals="Recalls a fact and its inverse."),
        N("In this problem we use 5 × 8 = 40.", "56.", ["2 more 8s."], "Read the question aloud.", "Read aloud.", "Writing 42. Note it.", reveals="Derives a fact from a known one."),
    ],
})
finish36(L)
