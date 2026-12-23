"""Grade 3 · Multiply and divide by 7 (G3 W03).
Sources: WRM Y4 Autumn Block 4 (Multiplication and division A) Step 7 and its Guide D teaching guide (Curriculum Hub).
The 7s are new, so derive them: count groups of 7, write repeated addition as × 7, turn the array (5 × 7 = 7 × 5), and
split 7 = 5 + 2, so 7 × 6 = 5 × 6 + 2 × 6 = 30 + 12 = 42 (add the PRODUCTS, not 5 and 2). Divide by 7 with a known
7 fact (35 ÷ 7 = 5, one more row of 7: 42 ÷ 7 = 6). Context: 1 week = 7 days.
Test formats practised: 4-option multiple choice, True / False, missing numbers, a 2-step word problem with its own
working grid, "Explain". Year build yb75."""
from defs._yb75 import (N, attach, finish_warm, guide, gd, big, fr, frs, TF, wq, Wm, calc, mc, tf_rows, vis, arr, sarr, mtrack,
                        MC_T, ARR_T, EQG_T, NL_T, BAR_T)

SP = "&nbsp;&nbsp;&nbsp;"

WARM4 = [
    calc("6 × 5 =", "30", "5 times-table", "fluency"),
    Wm(wq("Write the time 15 minutes after 6:30.", None, "{B}"), "6:45", "15 minutes after 6:30 is ___", "Time", "last week"),
    Wm(wq("Find half of 18.", None, "Half of 18 = {B}"), "9", "Half of 18 = ___", "Fractions", "last term"),
    calc("72 − 30 =", "42", "Subtract", "last month"),
]

L = dict(
    id="G3_Multiply_and_divide_by_7", warm_h=30, check_h=46,
    tools=["array", "multchart", "equalgroups", "numberline", "barmodel"],
    grade="Grade 3",
    title="Multiply and divide by 7",
    ican="I can multiply and divide by 7 using 5s and 2s.",
    ccss="3.OA.B.5, 3.OA.C.7",
    wrm="WRM Year 4 · Autumn Block 4 · Step 7",
    prereq=[
        calc("4 × 5 =", "20", "5 times-table", "check"),
        calc("4 × 2 =", "8", "2 times-table", "check"),
        dict(q="Write as a multiplication." + fr("5 + 5 + 5 = {B} × 5"), a="3", slide="5 + 5 + 5 = ___ × 5"),
    ],
    intro=dict(
        vocab=[("groups of", "equal groups: 3 groups of 7"), ("repeated addition", "7 + 7 + 7 is 3 × 7"),
               ("commutative", "the order can change: 5 × 7 = 7 × 5")],
        svg=sarr(6, 5, 2, r=14, gap=8),
        rule="7 = 5 + 2. So 7 × 6 = 5 × 6 + 2 × 6 = 30 + 12 = 42.",
        stem="7 × ___ = (5 × ___) + (2 × ___).",
    ),
    ido=[
        dict(prompt="There are 4 groups of 7. Find the total.", svg=arr(4, 7, r=14, gap=8), work=frs("7 + 7 + 7 + 7 = {B}", "4 × 7 = {B}"), a="28; 28",
             notes="Each row is a group of 7. 4 rows: 7 + 7 + 7 + 7 = 28, so 4 × 7 = 28. Turn the array: 7 × 4 = 28 too."),
        dict(wide=True, prompt="Split 7 into 5 + 2.", work=vis(sarr(6, 5, 2, r=14, gap=8)) + frs("5 × 6 = {B}" + SP + "2 × 6 = {B}", "7 × 6 is 30 + 12.", "30 + 12 = {B}"),
             a="30; 12; 42", notes="Red: 6 rows of 5 = 30. Blue: 6 rows of 2 = 12. Add the 2 products: 42. Not 5 + 2."),
    ],
    wedo=[
        dict(prompt="1 week is 7 days. Find the days in 3 weeks.", work=fr("3 × 7 = {B} days"), a="21 days"),
        dict(prompt="Split 7 into 5 + 2.", svg=sarr(3, 5, 2, r=15, gap=9), work=frs("5 × 3 = {B}" + SP + "2 × 3 = {B}", "7 × 3 = {B}"), a="15; 6; 21"),
        dict(prompt="Use 35 ÷ 7 = 5. Add 1 row of 7.", svg=arr(6, 7, r=13, gap=7), work=fr("42 ÷ 7 = {B}"), a="6"),
        dict(prompt="Khadija says: “7 × 4 = 5 × 4 + 2 = 22.” Circle True or False.", work=TF, a="False. 5 × 4 + 2 × 4 = 20 + 8 = 28."),
    ],
    youdo=[
        dict(stars=1, wide=True, prompt="Count the groups of 7.", work=vis(arr(5, 7, r=14, gap=8)) + fr("5 × 7 = {B}" + SP + "7 × 5 = {B}"), a="35; 35"),
        dict(stars=1, prompt="Find the answers.", work=frs("2 × 7 = {B}", "10 × 7 = {B}"), a="14; 70"),
        dict(stars=1, wide=True, prompt="Count in 7s. Write the missing numbers.", svg=mtrack([7, 14, None, 28, None, 42], cell=88), a="21; 35"),
        dict(stars=2, prompt="Split 7 into 5 + 2.", work=frs("5 × 8 = {B}" + SP + "2 × 8 = {B}", "7 × 8 = {B}"), a="40; 16; 56"),
        dict(stars=2, prompt="Divide by 7.", work=frs("14 ÷ 7 = {B}", "63 ÷ 7 = {B}"), a="2; 9"),
        dict(stars=2, prompt="Which is the same as 7 × 9? Circle.", work=mc(["5 × 9 + 2", "5 × 9 + 2 × 9", "7 + 9", "5 + 2 × 9"]), a="b) 5 × 9 + 2 × 9"),
        dict(stars=3, prompt="A team has 7 players. There are 6 teams. 10 players go home. How many players are left?",
             work=frs("6 × 7 = {B}", "{B} − 10 = {B} players"), a="42; 42 − 10 = 32 players", multistep=True),
        dict(stars=3, prompt="Sara is 4 weeks old. Ali is 30 days old. Who is older? Explain.", work=frs("4 × 7 = {B} days", "{B} is older."),
             a="28 days; Ali is older (30 days is more than 28 days).", multistep=True),
    ],
    exit=[
        dict(prompt="Split 7 into 5 + 2.", work=fr(SP.join(["5 × 7 = {B}", "2 × 7 = {B}", "7 × 7 = {B}"])), a="35; 14; 49"),
        dict(prompt="Divide by 7.", work=fr("21 ÷ 7 = {B}" + SP + "56 ÷ 7 = {B}"), a="3; 8"),
    ],
)
L["student_intro"] = "In this lesson we will multiply and divide by 7. We split 7 into 5 and 2."

L["guide_src"] = "Guide D · WRM Y4 · Autumn · Block 4 · Step 7 · Multiply and divide by 7"
L["guide_url"] = "https://drive.google.com/file/d/17fNH5qbAVLQ5MR5IIx3h32TuArdpzogM/view"
L["guide"] = guide(
    one="Multiply and divide by 7 by seeing 7 as 5 + 2, so 7 × ___ = (5 × ___) + (2 × ___): “There are ___ groups of 7.”",
    dnm="add the two products (30 + 12), never 5 + 2. Divide by 7 from a known 7 fact.",
    model="An array split into 5 columns and 2 columns; a bar model in 7s; a number line in 7s.",
    avoid="Expecting instant 7s recall; column methods.",
    strands=["5 times-table (fluency)", "time (last week)", "fractions (last term)", "subtract (last month)"],
    checks=["4 × 5 = 20.", "4 × 2 = 8.", "5 + 5 + 5 = 3 × 5."],
    gate="if the 5 and 2 times-tables are not fluent, build towers of 5 and count in 5s first; the strategy needs them.",
    vocab=[("groups of", "equal groups"), ("repeated addition", "adding the same number again"), ("commutative", "the order can change")],
    words=["“How many groups of 7?”", "“What is 5 × ___? What is 2 × ___? Add them.”", "“Which 7 fact do you know? Add or take a row.”"],
    routine="Count the groups, write repeated addition, write × 7, split 5 + 2, add the products.",
    route=["Count groups of 7 in a picture.", "Repeated addition, then × 7.", "Turn the array: 7 × 5 = 5 × 7.", "Split: 7× = 5× + 2×.",
           "Say the stem.", "Divide by 7 from a known 7 fact.", "Then contexts: teams, weeks."],
    ido_watch=["<b>Adds 5 + 2:</b> “5 × 6 is 30. 2 × 6 is 12. Add those.”", "<b>Counts objects as groups:</b> “Point to 1 group of 7.”"],
    talk="Partner A says 5 × ___. Partner B says 2 × ___. Together say 7 × ___.",
    wedo_watch=["<b>Agrees with Khadija:</b> “Split the array: 2 columns of 4 is 8, not 2.”", "<b>Writes 7 for 42 ÷ 7:</b> “Count the rows.”"],
    stuck="Give counters to build the array; put a ruler after 5 columns. Use a multiplication chart for 5s and 2s.",
    indep="Check every student's first ★ problem within 2 minutes. Counters and multiplication charts on the tables.",
    skip="Protect: the 5 + 2 split (★★) and dividing by 7. Leave the word problems until secure.",
    exits=["35, 14, 49. Shows: the 5 + 2 split.", "3 and 8. Shows: divides by 7."],
    show="Show 7 × 4 = 5 × 4 + 2 = 22. “What mistake is here?”",
    stems="“There are ___ groups of 7.” “7 × ___ = (5 × ___) + (2 × ___).” “___ ÷ 7 = ___ because ___ × 7 = ___.”",
    support="Counters, a ruler to split arrays, a multiplication chart, a calendar for weeks.",
)
finish_warm(L, WARM4, "Multiplication chart for box 1; a clock for box 2; 18 counters for box 3; base 10 for box 4.")
L["learn_guide"] = gd(intro="In this part we learn 3 words: groups of, repeated addition and commutative.",
                      point="Each row has 7 = 5 red and 2 blue. So 6 rows of 7 is 6 rows of 5 and 6 rows of 2: 30 + 12 = 42.",
                      ell="Point to the red part: “5s”; the blue part: “2s”. Students echo the stem.",
                      student="“7 × 6 = 5 × 6 + 2 × 6 = 30 + 12 = 42.” Choral, partner, alone.",
                      tier2="Build 6 rows of 7 counters, 5 red and 2 blue in each row. Count the red, count the blue.",
                      watch="Students who add 5 + 2. Response: “Find each part's total first.”")

_NOTES = {
    "prereq": [
        N("In this problem we recall a 5s fact.", "4 × 5 = 20.", ["Count in 5s."], "Frame: “4 × 5 = 20.”", "Chart.", "Writing 9. Response: “4 groups of 5.”",
          stuck="Gate: if the 5s and 2s are not fluent, build towers of 5 first.", tools=[MC_T(5)]),
        N("In this problem we recall a 2s fact.", "4 × 2 = 8.", ["Count in 2s."], "Frame: “4 × 2 = 8.”", "Chart.", "Writing 6. Response: “4 groups of 2.”", tools=[MC_T(2)]),
        N("In this problem we link + and ×.", "3 fives: 3 × 5.", ["Count the 5s: 3."], "Frame: “5 + 5 + 5 = 3 × 5.”", "3 towers of 5.", "Writing 5. Response: “How many 5s?”",
          tools=[EQG_T(3, 5)]),
    ],
    "ido": [
        N("In this problem we count groups of 7.", "4 rows of 7: 28. Turned, 7 × 4 is also 28.", ["Add 7 four times.", "Write 4 × 7 = 28."], "Frame: “There are 4 groups of 7.”",
          "Counters.", "Writing 11 (4 + 7). Response: “4 groups of 7, not 4 add 7.”", say="“How many groups? How many in each group?”", tools=[ARR_T(4, 7)]),
        N("In this problem we split 7.", "Red 5 × 6 = 30, blue 2 × 6 = 12; 30 + 12 = 42.", ["Red total.", "Blue total.", "Add."], "Frame: “7 × 6 = 5 × 6 + 2 × 6.”",
          "Ruler after 5 columns.", "Writing 7 × 6 = 7. Response: “Add the products.”", tools=[ARR_T(6, 7)]),
    ],
    "wedo": [
        N("In this problem we use weeks.", "3 weeks = 3 groups of 7 days = 21.", ["3 × 7.", "21 days."], "Frame: “3 weeks is 21 days.”", "A calendar.",
          "Writing 10. Response: “Each week has 7 days.”", tools=[EQG_T(3, 7)]),
        N("In this problem we split 7.", "15 + 6 = 21.", ["5 × 3.", "2 × 3.", "Add."], "Partners say the stem.", "Counters.", "Writing 7 × 3 = 10. Response: “Add the products.”",
          tools=[ARR_T(3, 7)]),
        N("In this problem we divide from a known fact.", "35 ÷ 7 = 5; 1 more row of 7 makes 42, so 42 ÷ 7 = 6.", ["5 rows is 35.", "1 more row: 42.", "6 rows."],
          "Frame: “42 ÷ 7 = 6 because 6 × 7 = 42.”", "Counters: add a row.", "Writing 7. Response: “Count the rows.”", tools=[BAR_T(42, 7, 6)]),
        N("In this problem we check Khadija.", "Khadija added 2, not 2 × 4. 20 + 8 = 28. False.", ["5 × 4 = 20.", "2 × 4 = 8.", "28."], "Frame: “It is false because ___.”",
          "Array.", "Circling True. Response: “2 columns of 4 is how many?”", tools=[ARR_T(4, 7)]),
    ],
    "youdo": [
        N("In this problem we count groups.", "5 × 7 = 35 = 7 × 5.", ["5 rows of 7."], "Frame: “5 × 7 = 35.”", "Counters.", "Writing 12. Response: “Groups of 7.”",
          tell="“Count the groups.”", tools=[ARR_T(5, 7)]),
        N("In this problem we multiply.", "14; 70.", ["2 × 7.", "10 × 7."], "Frame: “___ × 7 = ___.”", "Chart.", "Writing 17. Response: “10 groups of 7.”",
          tell="“Use facts you know.”", tools=[MC_T(7)]),
        N("In this problem we count in 7s.", "21; 35.", ["Add 7."], "Frame: “+ 7.”", "Number line.", "Writing 20. Response: “14 + 7.”", tell="“Add 7 each time.”",
          tools=[NL_T(0, 42, 7)]),
        N("In this problem we split 7.", "40 + 16 = 56.", ["5 × 8.", "2 × 8.", "Add."], "Frame: “7 × 8 = 40 + 16.”", "Counters.", "Writing 15. Response: “Add products.”",
          tell="“5s then 2s.”", tools=[ARR_T(8, 7)]),
        N("In this problem we divide by 7.", "2; 7.", ["Think × 7."], "Frame: “___ ÷ 7 = ___.”", "Chart.", "Writing 8 for 63. Response: “Which × 7 fact makes 63? 9 × 7.”",
          tell="“Use a × fact.”", tools=[MC_T(7)]),
        N("In this problem we choose.", "7 × 9 = 5 × 9 + 2 × 9.", ["Split 7.", "Circle b)."], "Frame: “7 × 9 = 5 × 9 + 2 × 9.”", "Array.",
          "Circling a). Response: “2 what?”", tell="“Both parts × 9.”", tools=[ARR_T(9, 7)]),
        N("In this problem we solve a 2-step problem.", "42 players; 42 − 10 = 32.", ["Multiply.", "Subtract."], "Pre-teach “team”, “go home”.", "Bar model.",
          "Stopping at 42. Response: “Some go home.”", tell="“2 steps.”", reveals="× 7 in context. Skip if overloaded.", tools=[EQG_T(6, 7)]),
        N("In this problem we compare ages.", "4 weeks = 28 days. 30 > 28, so Ali is older.", ["Change weeks to days.", "Compare."],
          "Frame: “___ is older because ___.”", "A calendar.", "Saying Sara (4 > 30?). Response: “Change weeks to days first.”", tell="“Same unit first.”",
          reveals="Uses 1 week = 7 days. Skip if overloaded.", tools=[EQG_T(4, 7)]),
    ],
    "exit": [
        N("In this problem we split 7.", "5 × 7 = 35 and 2 × 7 = 14, so 7 × 7 = 49.", ["5s, 2s, add."], "Read aloud.", "Read aloud; no prompting.", "Writing 7 × 7 = 37 (35 + 2). Note it.", reveals="The 5 + 2 split."),
        N("In this problem we divide by 7.", "3; 8.", ["× facts."], "Read aloud.", "Read aloud.", "Writing 7. Note it.", reveals="Divides by 7."),
    ],
}

# 26 Nov: tools pre-loaded with the problem's values, a visual / concrete support card on every problem.
S = lambda concrete, visual, say, ideas, tools: dict(concrete=concrete, visual=visual, say=say, ideas=ideas, tools=tools)
SPL = lambda r: {"k": "array", "rows": r, "cols": 7, "split": 5, "showTotal": True}
_NOTES["ido"][1]["tools"] = [SPL(6)]
_NOTES["wedo"][1]["tools"] = [SPL(3)]
_NOTES["wedo"][3]["tools"] = [SPL(4)]
_NOTES["youdo"][3]["tools"] = [SPL(8)]
_NOTES["youdo"][5]["tools"] = [SPL(9)]
_NOTES["youdo"][1]["tools"] = [{"k": "multchart", "col": 7, "hit": [2, 7]}, EQG_T(10, 7)]
_NOTES["youdo"][4]["tools"] = [BAR_T(14, 7, 2), BAR_T(63, 7, 9)]
_NOTES["youdo"][6]["tools"] = [EQG_T(6, 7), {"k": "numberline", "from": 30, "to": 45, "step": 1, "labels": [30, 32, 35, 40, 42, 45], "marks": [42], "jumps": [[42, 32, "−10"]]}]
_NOTES["youdo"][7]["tools"] = [EQG_T(4, 7), {"k": "calendar", "month": "February", "start": "Sunday", "days": 28}]
_NOTES["exit"][0]["tools"] = [SPL(7)]
_NOTES["exit"][1]["tools"] = [BAR_T(21, 7, 3), BAR_T(56, 7, 8)]
SP7 = lambda r, a, b: S([f"Make {r} rows of 7 counters: 5 red and 2 blue in each row.", f"Count the red: {r} × 5 = {a}. Count the blue: {r} × 2 = {b}.", f"Add: {a} + {b} = {a + b}."],
                        [f"Draw {r} rows of 7 dots.", "Draw a line after 5 dots in each row.", "Find each part, then add."],
                        f"“7 is 5 and 2. So {r} sevens is {r} fives and {r} twos.”", "Count the red in 5s, then the blue in 2s.", [SPL(r)])
_SUP = {
    "prereq": [
        S(["Make 4 towers of 5 cubes.", "Count in 5s: 5, 10, 15, 20."], ["Draw 4 hands of 5 fingers.", "Count in 5s."], "“4 groups of 5 is 20.”", "Use the 5s column on the chart.", [EQG_T(4, 5)]),
        S(["Make 4 pairs of counters.", "Count in 2s: 2, 4, 6, 8."], ["Draw 4 pairs of dots."], "“4 groups of 2 is 8.”", "Double 4.", [EQG_T(4, 2)]),
        S(["Make 3 towers of 5 cubes.", "Count the towers: 3."], ["Draw 3 groups of 5 dots.", "Count the groups."], "“3 fives is 3 × 5.”", "Ring each 5 in the addition.", [EQG_T(3, 5)]),
    ],
    "ido": [
        S(["Make 4 rows of 7 counters.", "Count in 7s or add: 7 + 7 + 7 + 7 = 28."], ["Draw 4 circles with 7 dots each.", "Write 7 in each circle and add."],
          "“4 groups of 7. Repeated addition is the same as × 7.”", "Turn the array around: 7 × 4 is the same.", [ARR_T(4, 7), EQG_T(4, 7)]),
        SP7(6, 30, 12),
    ],
    "wedo": [
        S(["Use a calendar. Shade 3 weeks.", "Count the days: 7, 14, 21."], ["Draw 3 bars of 7 days.", "Count on in 7s."], "“1 week is 7 days. 3 weeks is 3 groups of 7.”",
          "Count the days in 1 week first.", [EQG_T(3, 7), {"k": "calendar", "month": "February", "start": "Sunday", "days": 28, "from": 1, "to": 21}]),
        SP7(3, 15, 6),
        S(["Make 5 rows of 7 counters: 35.", "Add 1 more row of 7: 42.", "Count the rows: 6."], ["Draw the array. Ring 5 rows: 35.", "The extra row makes 42. 6 rows."],
          "“42 is 1 row more than 35, so 42 ÷ 7 is 1 more than 5.”", "Count the rows with a finger.", [ARR_T(6, 7), BAR_T(42, 7, 6)]),
        SP7(4, 20, 8),
    ],
    "youdo": [
        S(["Make 5 rows of 7 counters.", "Count: 35.", "Turn the tray: 7 rows of 5. Still 35."], ["Draw the array.", "Count the rows in 7s."], "“5 × 7 and 7 × 5 are the same total.”",
          "Count in 5s 7 times to check.", [ARR_T(5, 7)]),
        S(["Make 2 groups of 7: 14.", "Make 10 groups of 7: 70."], ["Draw 2 rows of 7 dots.", "10 × 7: 7 tens."], "“10 × 7 is 7 tens: 70.”", "Use the 7s column on the chart.", [MC_T(7)]),
        S(["Count out cups of 7 counters.", "Add 1 cup each time and say the total."], ["Draw a number line in 7s.", "Write the missing numbers."], "“Each step adds 7.”",
          "Say the 7s with a partner.", [NL_T(0, 42, 7)]),
        SP7(8, 40, 16),
        S(["Share 14 counters into 7 rows: 2 in each.", "Share 63 counters into 7 rows: 9 in each."], ["Draw a bar of 63 with 7 equal parts.", "Use 9 × 7 = 63."],
          "“Divide by 7: how many groups of 7 make it?”", "Use the 7s on the chart: find 63.", [BAR_T(14, 7, 2), BAR_T(63, 7, 9)]),
        SP7(9, 45, 18),
        S(["Make 6 cups of 7 counters: 42.", "Take 10 away: 32."], ["Draw 6 groups of 7.", "Cross out 10. Count what is left."], "“First multiply, then subtract the players who go home.”",
          "Do step 1, check, then step 2.", [EQG_T(6, 7)]),
        S(["Shade 4 weeks on a calendar: 28 days.", "Count on to 30: 30 is more."], ["Draw 4 bars of 7: 28.", "Compare 28 and 30."], "“Change weeks to days, then compare.”",
          "1 week is 7 days: count in 7s 4 times.", [EQG_T(4, 7)]),
    ],
    "exit": [
        S(["Make 7 rows of 7 counters: 5 red and 2 blue in each row."], ["Draw a line after 5 columns."], "“Add the 2 products.”", "Exit ticket: support only after the student tries alone.", [SPL(7)]),
        S(["Share 21 counters into 7 rows; share 56 counters into 7 rows."], ["Use the 7s on the chart."], "“Think: what × 7 makes it?”", "Exit ticket: support only after the student tries alone.", [MC_T(7)]),
    ],
}
for _sec, _ss in _SUP.items():
    assert len(_ss) == len(_NOTES[_sec]), _sec
    for _n, _s in zip(_NOTES[_sec], _ss):
        _n["support"] = _s
attach(L, _NOTES)

L["warm4_guides"] = [
    gd(intro="In this box we multiply 6 by 5.", steps=["Read 6 × 5.", "Count in 5s 6 times.", "Write 30."], point="6 × 5 is 6 groups of 5.",
       ell="Frame: “6 × 5 = ___.”", tier2="Give a multiplication chart, 5s column.", watch="Writing 11. Response: “6 groups of 5.”", tools=[MC_T(5), EQG_T(6, 5)],
       support=S(["Make 6 towers of 5 cubes.", "Count in 5s."], ["Draw 6 hands of 5 fingers."], "“6 fives is 30.”", "Half of 6 × 10 = 60.", [EQG_T(6, 5)])),
    gd(intro="In this box we find a time 15 minutes later.", steps=["Show 6:30 on the clock.", "Move the minute hand 15 minutes.", "Write 6:45."],
       point="Count on in minutes: 30 + 15 = 45.", ell="Frame: “15 minutes after 6:30 is ___.”", tier2="Give a clock.", watch="Writing 7:15. Response: “Add 15 minutes, not 45.”",
       tools=[{"k": "clock", "time": "6:30", "to": "6:45"}],
       support=S(["Set a clock to 6:30. Move the minute hand 3 jumps of 5."], ["Draw a time line 6:30 to 6:45."], "“15 minutes later: 30 + 15 = 45.”", "Count in 5s from 30.", [{"k": "clock", "time": "6:30", "to": "6:45"}])),
    gd(intro="In this box we find half of 18.", steps=["Half means 2 equal groups.", "Share 18 into 2 groups.", "Write 9."], point="Half of 18 is one of 2 equal parts: 9 + 9 = 18.",
       ell="Frame: “Half of 18 is ___.”", tier2="Give 18 counters.", watch="Writing 36 (double). Response: “Half is smaller.”",
       tools=[{"k": "barmodel", "mode": "share", "total": 18, "groups": 2, "each": "?", "answer": 9}],
       support=S(["Share 18 counters into 2 groups, 1 at a time.", "Count 1 group: 9."], ["Draw a bar of 18 split into 2 equal parts."], "“Half means 2 equal parts.”", "Halve 10 and 8: 5 + 4.",
                 [{"k": "counters", "n": 18, "rows": 9}])),
    gd(intro="In this box we subtract 30 from 72.", steps=["72 is 7 tens and 2 ones.", "Take away 3 tens: 4 tens.", "Write 42."], point="Subtracting tens changes only the tens digit.",
       ell="Frame: “72 − 30 = ___.”", tier2="Give base 10 blocks.", watch="Writing 69 (taking 3 ones). Response: “30 is 3 tens.”",
       tools=[NL_T(40, 75, 5, marks=[72], jumps=[[72, 62, "−10"], [62, 52, "−10"], [52, 42, "−10"]])],
       support=S(["Make 72 with 7 ten rods and 2 ones.", "Take away 3 ten rods. Count: 42."], ["Jump back 10 three times from 72 on a number line."], "“30 is 3 tens.”", "Count back in 10s: 62, 52, 42.",
                 [{"k": "bundles", "tens": 7, "ones": 2}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g

# ---------- best tools (G3 best-tools wave, 27 Nov; handoff/team/BESTTOOLS.md) ----------
# Each problem's 2-3 best tools, best first, pre-loaded with its own numbers (rank 1 = the model that shows the
# problem's structure; planned tools show as coming soon, at least one built tool in every row), then the Visual /
# concrete support card's (concrete_tool, visual_tool). Called last, after any no_slash / post-processing.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "array", "rows": 6, "cols": 5, "showTotal": True}, {"k": "countingstick", "step": 5}, {"k": "multchart", "col": 5}],
        [{"k": "clock", "time": "6:30", "to": "6:45"}, {"k": "timeline", "start": "6:30", "end": "6:45", "ticks": 5, "clock": True}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "all", "marks": [{"at": 30, "show": "?", "answer": 30}], "label": "Minutes past the hour"}],
        [{"k": "barmodel", "mode": "share", "total": 18, "groups": 2, "each": "?", "answer": 9}, {"k": "array", "rows": 2, "cols": 9, "showTotal": True}, {"k": "sharemat", "total": 18, "groups": 2, "mode": "share", "answer": 9}],
        [{"k": "numberline", "from": 40, "to": 75, "step": 5, "marks": [72], "jumps": [[72, 62, "−10"], [62, 52, "−10"], [52, 42, "−10"]]}, {"k": "barmodel", "mode": "partwhole", "whole": 72, "parts": [30, "?"], "answer": 42}, {"k": "column", "op": "-", "a": 72, "b": 30, "mode": "steps"}],
    ],
    "prereq": [
        [{"k": "array", "rows": 4, "cols": 5, "showTotal": True}, {"k": "countingstick", "step": 5}, {"k": "multchart", "col": 5}],
        [{"k": "array", "rows": 4, "cols": 2, "showTotal": True}, {"k": "countingstick", "step": 2}, {"k": "multchart", "col": 2}],
        [{"k": "equalgroups", "groups": 3, "each": 5, "total": 15}, {"k": "array", "rows": 3, "cols": 5, "showTotal": True}, {"k": "countingstick", "step": 5}],
    ],
    "ido": [
        [{"k": "array", "rows": 4, "cols": 7, "showTotal": True}, {"k": "countingstick", "step": 7, "ask": [4]}, {"k": "multchart", "col": 7, "hit": [4, 7]}],
        [{"k": "array", "rows": 6, "cols": 7, "split": 5, "showTotal": True}, {"k": "countingstick", "step": 7, "ask": [6]}, {"k": "multchart", "col": 7, "hit": [6, 7]}],
    ],
    "wedo": [
        [{"k": "equalgroups", "groups": 3, "each": 7, "total": 21}, {"k": "array", "rows": 3, "cols": 7, "showTotal": True}, {"k": "countingstick", "step": 7}],
        [{"k": "array", "rows": 3, "cols": 7, "split": 5, "showTotal": True}, {"k": "countingstick", "step": 7, "ask": [3]}, {"k": "multchart", "col": 7, "hit": [3, 7]}],
        [{"k": "barmodel", "mode": "share", "total": 42, "groups": 7, "each": 6}, {"k": "array", "rows": 6, "cols": 7, "showTotal": True}, {"k": "multchart", "col": 7, "hit": [6, 7]}],
        [{"k": "array", "rows": 4, "cols": 7, "split": 5, "showTotal": True}, {"k": "countingstick", "step": 7, "ask": [4]}, {"k": "multchart", "col": 7, "hit": [4, 7]}],
    ],
    "youdo": [
        [{"k": "array", "rows": 5, "cols": 7, "showTotal": True}, {"k": "countingstick", "step": 7, "ask": [5]}, {"k": "multchart", "col": 7, "hit": [5, 7]}],
        [{"k": "array", "rows": 2, "cols": 7, "showTotal": True}, {"k": "countingstick", "step": 7, "ask": [2]}, {"k": "multchart", "col": 7, "hit": [2, 7]}],
        [{"k": "countingstick", "step": 7}, {"k": "numberline", "from": 0, "to": 42, "step": 7}, {"k": "hundred", "end": 100, "multiples": 7}],
        [{"k": "array", "rows": 8, "cols": 7, "split": 5, "showTotal": True}, {"k": "countingstick", "step": 7, "ask": [8]}, {"k": "multchart", "col": 7, "hit": [8, 7]}],
        [{"k": "array", "rows": 7, "cols": 2, "showTotal": True}, {"k": "equalgroups", "groups": 7, "each": 2, "total": 14}],
        [{"k": "array", "rows": 9, "cols": 7, "split": 5, "showTotal": True}, {"k": "countingstick", "step": 7, "ask": [9]}, {"k": "multchart", "col": 7, "hit": [9, 7]}],
        [{"k": "equalgroups", "groups": 6, "each": 7, "total": 42}, {"k": "array", "rows": 6, "cols": 7, "showTotal": True}, {"k": "countingstick", "step": 7}],
        [{"k": "equalgroups", "groups": 4, "each": 7, "total": 28}, {"k": "array", "rows": 4, "cols": 7, "showTotal": True}, {"k": "countingstick", "step": 7}],
    ],
    "exit": [
        [{"k": "array", "rows": 7, "cols": 7, "split": 5, "showTotal": True}, {"k": "countingstick", "step": 7, "ask": [7]}, {"k": "multchart", "col": 7, "hit": [7, 7]}],
        [{"k": "array", "rows": 7, "cols": 3, "showTotal": True}, {"k": "countingstick", "step": 7}, {"k": "multchart", "col": 7}],
    ],
})
set_support_tools(L, {
    "warm": [
        ({"k": "equalgroups", "groups": 6, "each": 5, "total": 30}, {"k": "array", "rows": 6, "cols": 5, "showTotal": True}),
        ({"k": "clock", "time": "6:30", "to": "6:45"}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "all", "marks": [{"at": 30, "show": "?", "answer": 30}], "label": "Minutes past the hour"}),
        ({"k": "sharemat", "total": 18, "groups": 2, "mode": "share", "answer": 9}, {"k": "barmodel", "mode": "share", "total": 18, "groups": 2, "each": "?", "answer": 9}),
        ({"k": "base10", "a": 72, "b": 30, "op": "-", "cols": ["T", "O"]}, {"k": "numberline", "from": 40, "to": 75, "step": 5, "marks": [72], "jumps": [[72, 62, "−10"], [62, 52, "−10"], [52, 42, "−10"]]}),
    ],
    "prereq": [
        ({"k": "equalgroups", "groups": 4, "each": 5, "total": 20}, {"k": "array", "rows": 4, "cols": 5, "showTotal": True}),
        ({"k": "equalgroups", "groups": 4, "each": 2, "total": 8}, {"k": "array", "rows": 4, "cols": 2, "showTotal": True}),
        ({"k": "equalgroups", "groups": 3, "each": 5, "total": 15}, {"k": "equalgroups", "groups": 3, "each": 5, "total": 15}),
    ],
    "ido": [
        ({"k": "array", "rows": 4, "cols": 7, "showTotal": True}, {"k": "equalgroups", "groups": 4, "each": 7, "total": 28}),
        ({"k": "array", "rows": 6, "cols": 7, "split": 5, "showTotal": True}, {"k": "array", "rows": 6, "cols": 7, "split": 5, "showTotal": True}),
    ],
    "wedo": [
        ({"k": "calendar", "month": "February", "start": "Sunday", "days": 28, "from": 1, "to": 21}, {"k": "barmodel", "mode": "group", "total": 21, "groups": 3, "each": 7}),
        ({"k": "array", "rows": 3, "cols": 7, "split": 5, "showTotal": True}, {"k": "array", "rows": 3, "cols": 7, "split": 5, "showTotal": True}),
        ({"k": "array", "rows": 6, "cols": 7, "showTotal": True}, {"k": "array", "rows": 6, "cols": 7, "showTotal": True}),
        ({"k": "array", "rows": 4, "cols": 7, "split": 5, "showTotal": True}, {"k": "array", "rows": 4, "cols": 7, "split": 5, "showTotal": True}),
    ],
    "youdo": [
        ({"k": "array", "rows": 5, "cols": 7, "showTotal": True}, {"k": "array", "rows": 5, "cols": 7, "showTotal": True}),
        ({"k": "equalgroups", "groups": 10, "each": 7, "total": 70}, {"k": "array", "rows": 2, "cols": 7, "showTotal": True}),
        ({"k": "numberline", "from": 0, "to": 42, "step": 7}, {"k": "numberline", "from": 0, "to": 42, "step": 7}),
        ({"k": "array", "rows": 8, "cols": 7, "split": 5, "showTotal": True}, {"k": "array", "rows": 8, "cols": 7, "split": 5, "showTotal": True}),
        ({"k": "equalgroups", "groups": 7, "each": 2, "total": 14}, {"k": "barmodel", "mode": "share", "total": 14, "groups": 7, "each": 2}),
        ({"k": "array", "rows": 9, "cols": 7, "split": 5, "showTotal": True}, {"k": "array", "rows": 9, "cols": 7, "split": 5, "showTotal": True}),
        ({"k": "equalgroups", "groups": 6, "each": 7, "total": 42}, {"k": "equalgroups", "groups": 6, "each": 7, "total": 42}),
        ({"k": "calendar", "month": "February", "start": "Sunday", "days": 28}, {"k": "barmodel", "mode": "group", "total": 28, "groups": 4, "each": 7}),
    ],
    "exit": [
        ({"k": "array", "rows": 7, "cols": 7, "split": 5, "showTotal": True}, {"k": "countingstick", "step": 7, "ask": [7]}),
        ({"k": "equalgroups", "groups": 7, "each": 3, "total": 21}, {"k": "array", "rows": 7, "cols": 3, "showTotal": True}),
    ],
})
