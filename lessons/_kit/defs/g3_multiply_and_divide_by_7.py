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
    calc("6 × 2 =", "12", "2 times-table", "fluency"),
    calc("4 × 9 =", "36", "9 times-table", "last week"),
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
        dict(wide=True, prompt="Split 7 into 5 + 2.", work=vis(sarr(6, 5, 2, r=14, gap=8)) + frs("5 × 6 = {B}" + SP + "2 × 6 = {B}", "7 × 6 = 30 + 12 = {B}"),
             a="30; 12; 42", notes="Red: 6 rows of 5 = 30. Blue: 6 rows of 2 = 12. Add the 2 products: 42. Not 5 + 2."),
    ],
    wedo=[
        dict(prompt="1 week is 7 days. Find the days in 3 weeks.", work=fr("3 × 7 = {B} days"), a="21 days"),
        dict(prompt="Split 7 into 5 + 2.", svg=sarr(3, 5, 2, r=15, gap=9), work=frs("5 × 3 = {B}" + SP + "2 × 3 = {B}", "7 × 3 = {B}"), a="15; 6; 21"),
        dict(prompt="Use 35 ÷ 7 = 5. Add 1 row of 7.", svg=arr(6, 7, r=13, gap=7), work=fr("42 ÷ 7 = {B}"), a="6"),
        dict(prompt="Tiny says: “7 × 4 = 5 × 4 + 2 = 22.” Circle True or False.", work=TF, a="False. 5 × 4 + 2 × 4 = 20 + 8 = 28."),
    ],
    youdo=[
        dict(stars=1, wide=True, prompt="Count the groups of 7.", work=vis(arr(5, 7, r=14, gap=8)) + fr("5 × 7 = {B}" + SP + "7 × 5 = {B}"), a="35; 35"),
        dict(stars=1, prompt="Find the answers.", work=frs("2 × 7 = {B}", "10 × 7 = {B}"), a="14; 70"),
        dict(stars=1, wide=True, prompt="Count in 7s. Write the missing numbers.", svg=mtrack([7, 14, None, 28, None, 42], cell=88), a="21; 35"),
        dict(stars=2, prompt="Split 7 into 5 + 2.", work=frs("5 × 8 = {B}" + SP + "2 × 8 = {B}", "7 × 8 = {B}"), a="40; 16; 56"),
        dict(stars=2, prompt="Divide by 7.", work=frs("14 ÷ 7 = {B}", "49 ÷ 7 = {B}"), a="2; 7"),
        dict(stars=2, prompt="Which is the same as 7 × 9? Circle.", work=mc(["5 × 9 + 2", "5 × 9 + 2 × 9", "7 + 9", "5 + 2 × 9"]), a="b) 5 × 9 + 2 × 9"),
        dict(stars=3, prompt="A team has 7 players. There are 6 teams. 10 players go home. How many players are left?",
             work=frs("6 × 7 = {B}", "{B} − 10 = {B} players"), a="42; 42 − 10 = 32 players", multistep=True),
        dict(stars=3, prompt="Sara is 4 weeks old. Ali is 30 days old. Who is older? Explain.", work=frs("4 × 7 = {B} days", "{B} is older."),
             a="28 days; Ali is older (30 days is more than 28 days).", multistep=True),
    ],
    exit=[
        dict(wide=True, prompt="Split 7 into 5 + 2.", work=fr(SP.join(["5 × 4 = {B}", "2 × 4 = {B}", "7 × 4 = {B}"])), a="20; 8; 28"),
        dict(wide=True, prompt="Divide by 7.", work=fr("21 ÷ 7 = {B}" + SP + "56 ÷ 7 = {B}"), a="3; 8"),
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
    strands=["5 times-table (fluency)", "2 times-table (fluency)", "9 times-table (last week)", "subtract (last month)"],
    checks=["4 × 5 = 20.", "4 × 2 = 8.", "5 + 5 + 5 = 3 × 5."],
    gate="if the 5 and 2 times-tables are not fluent, build towers of 5 and count in 5s first; the strategy needs them.",
    vocab=[("groups of", "equal groups"), ("repeated addition", "adding the same number again"), ("commutative", "the order can change")],
    words=["“How many groups of 7?”", "“What is 5 × ___? What is 2 × ___? Add them.”", "“Which 7 fact do you know? Add or take a row.”"],
    routine="Count the groups, write repeated addition, write × 7, split 5 + 2, add the products.",
    route=["Count groups of 7 in a picture.", "Repeated addition, then × 7.", "Turn the array: 7 × 5 = 5 × 7.", "Split: 7× = 5× + 2×.",
           "Say the stem.", "Divide by 7 from a known 7 fact.", "Then contexts: teams, weeks."],
    ido_watch=["<b>Adds 5 + 2:</b> “5 × 6 is 30. 2 × 6 is 12. Add those.”", "<b>Counts objects as groups:</b> “Point to 1 group of 7.”"],
    talk="Partner A says 5 × ___. Partner B says 2 × ___. Together say 7 × ___.",
    wedo_watch=["<b>Agrees with Tiny:</b> “Split the array: 2 columns of 4 is 8, not 2.”", "<b>Writes 7 for 42 ÷ 7:</b> “Count the rows.”"],
    stuck="Give counters to build the array; put a ruler after 5 columns. Use a multiplication chart for 5s and 2s.",
    indep="Check every student's first ★ problem within 2 minutes. Counters and multiplication charts on the tables.",
    skip="Protect: the 5 + 2 split (★★) and dividing by 7. Leave the word problems until secure.",
    exits=["20, 8, 28. Shows: the 5 + 2 split.", "3 and 8. Shows: divides by 7."],
    show="Show 7 × 4 = 5 × 4 + 2 = 22. “What mistake is here?”",
    stems="“There are ___ groups of 7.” “7 × ___ = (5 × ___) + (2 × ___).” “___ ÷ 7 = ___ because ___ × 7 = ___.”",
    support="Counters, a ruler to split arrays, a multiplication chart, a calendar for weeks.",
)
finish_warm(L, WARM4, "Multiplication chart for boxes 1 to 3; base 10 for box 4.")
L["learn_guide"] = gd(intro="In this part we learn 3 words: groups of, repeated addition and commutative.",
                      point="Each row has 7 = 5 red and 2 blue. So 6 rows of 7 is 6 rows of 5 and 6 rows of 2: 30 + 12 = 42.",
                      ell="Point to the red part: “5s”; the blue part: “2s”. Students echo the stem.",
                      student="“7 × 6 = 5 × 6 + 2 × 6 = 30 + 12 = 42.” Choral, partner, alone.",
                      tier2="Build 6 rows of 7 counters, 5 red and 2 blue in each row. Count the red, count the blue.",
                      watch="Students who add 5 + 2. Response: “Find each part's total first.”")

attach(L, {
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
        N("In this problem we check Tiny.", "Tiny added 2, not 2 × 4. 20 + 8 = 28. False.", ["5 × 4 = 20.", "2 × 4 = 8.", "28."], "Frame: “It is false because ___.”",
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
        N("In this problem we divide by 7.", "2; 7.", ["Think × 7."], "Frame: “___ ÷ 7 = ___.”", "Chart.", "Writing 6 for 49. Response: “7 × 7.”",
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
        N("In this problem we split 7.", "20; 8; 28.", ["5s, 2s, add."], "Read aloud.", "Read aloud; no prompting.", "Writing 7 × 4 = 22. Note it.", reveals="The 5 + 2 split."),
        N("In this problem we divide by 7.", "3; 8.", ["× facts."], "Read aloud.", "Read aloud.", "Writing 7. Note it.", reveals="Divides by 7."),
    ],
})
