"""Grade 3 · 11 times-table and division facts (G3 W03).
Sources: WRM Y4 Autumn Block 4 (Multiplication and division A) Step 9 and its Guide D teaching guide (Curriculum Hub).
11 is one 10 and one 1, so 11 × n = 10 × n + 1 × n (11 × 7 = 70 + 7 = 77): ten groups and one more group. Model: an
array with each row split 10 red + 1 blue. Divide by grouping into 11s and with the inverse (33 ÷ 11 = 3). The
"repeated digits" pattern works to 99 but breaks at 110, 121, 132: test the claim, do not teach it as a rule.
Test formats practised: "circle all", True / False, missing numbers, a 2-step word problem with its own working grid,
"Explain". Year build yb75."""
from defs._yb75 import (N, attach, finish_warm, guide, gd, big, fr, frs, TF, wq, Wm, calc, mc, tf_rows, vis, sarr, mtrack, table,
                        MC_T, ARR_T, EQG_T, NL_T, BAR_T)

SP = "&nbsp;&nbsp;&nbsp;"
HUND11 = {"k": "hundred", "multiples": 11}
SPLIT = lambda n, a10, a1, a11: table([f"10 × {n}", f"1 × {n}", f"11 × {n}"], [[a10, a1, a11]], cw=[170, 170, 170])

WARM4 = [
    calc("6 × 10 =", "60", "Multiply by 10", "fluency"),
    calc("60 + 6 =", "66", "Add", "fluency"),
    Wm(wq("Round to the nearest 10.", None, "67 rounds to {B}"), "70", "Round 67 to the nearest 10: ___", "Place value", "last month"),
    calc("54 ÷ 6 =", "9", "6 times-table", "last week"),
]

L = dict(
    id="G3_11_times_table_and_division_facts", warm_h=30, check_h=46,
    tools=["array", "multchart", "pvchart", "numberline"],
    grade="Grade 3",
    title="11 times-table and division facts",
    ican="I can use × 10 and × 1 to find 11 times-table facts.",
    ccss="3.OA.B.6, 3.OA.C.7",
    wrm="WRM Year 4 · Autumn Block 4 · Step 9",
    prereq=[
        calc("10 × 7 =", "70", "Multiply by 10", "check"),
        calc("1 × 7 =", "7", "Multiply by 1", "check"),
        dict(q="Break apart 44." + fr("44 = {B} + {B}"), a="40 + 4", slide="44 = ___ + ___"),
    ],
    intro=dict(
        vocab=[("partition", "split into parts: 11 = 10 + 1"), ("multiple", "a number in the 11s: 11, 22, 33"),
               ("pattern", "something that repeats in the same way")],
        svg=sarr(4, 10, 1, r=13, gap=7),
        rule="11 = 10 + 1. So 11 × 4 = 10 × 4 + 1 × 4 = 40 + 4 = 44.",
        stem="11 lots of ___ is 10 lots of ___ add 1 lot of ___.",
    ),
    ido=[
        dict(wide=True, prompt="Split each row into 10 and 1.", work=vis(sarr(7, 10, 1, r=12, gap=6)) + fr(SP.join(["10 × 7 = {B}", "1 × 7 = {B}", "11 × 7 = {B}"])),
             a="70; 7; 77", notes="7 rows of 11. Red: 7 rows of 10 = 70. Blue: 7 rows of 1 = 7. 70 + 7 = 77."),
        dict(prompt="Group into 11s.", svg=mtrack([11, 22, 33], cell=96), work=fr("33 ÷ 11 = {B}"), a="3",
             notes="33 is 3 groups of 11: 11, 22, 33. So 33 ÷ 11 = 3 and 3 × 11 = 33."),
    ],
    wedo=[
        dict(prompt="Complete the table.", svg=SPLIT(5, "50", "5", "?"), work=fr("11 × 5 = {B}"), a="55"),
        dict(prompt="Find 11 × 12. Split 11 into 10 + 1.", work=frs("10 × 12 = {B}" + SP + "1 × 12 = {B}", "11 × 12 = {B}"), a="120; 12; 132"),
        dict(prompt="Divide by 11.", work=frs("88 ÷ 11 = {B}", "66 ÷ 11 = {B}"), a="8; 6"),
        dict(prompt="Fatima says: “The 11s always have 2 digits the same.” Circle True or False.", svg=mtrack([99, 110, 132], cell=110), work=TF,
             a="False. 12 × 11 = 132. The digits 1, 3 and 2 are all different."),
    ],
    youdo=[
        dict(stars=1, prompt="Use 10 and 1.", work=fr("10 × 3 = {B}" + SP + "1 × 3 = {B}" + SP + "11 × 3 = {B}"), a="30; 3; 33"),
        dict(stars=1, prompt="Find the answers.", work=frs("6 × 11 = {B}", "2 × 11 = {B}"), a="66; 22"),
        dict(stars=1, wide=True, prompt="Count in 11s. Write the missing multiples.", svg=mtrack([11, None, 33, None, 55, None], cell=88), a="22; 44; 66"),
        dict(stars=2, prompt="Fill in each blank.", work=frs("11 × {B} = 77", "{B} ÷ 11 = 4"), a="7; 44"),
        dict(stars=2, prompt="Circle all the multiples of 11.", work=mc(["22", "45", "88", "121"]), a="a) 22, c) 88 and d) 121"),
        dict(stars=2, prompt="Circle True or False.", work=tf_rows("11 × 8 = 88", "11 × 10 = 1,010", "99 ÷ 11 = 9"), a="True; False (110); True"),
        dict(stars=3, prompt="A team has 11 players. 4 teams play. 2 players are hurt. How many players can still play?",
             work=frs("4 × 11 = {B}", "{B} − 2 = {B} players"), a="44; 44 − 2 = 42 players", multistep=True),
        dict(stars=3, wide=True, prompt="Explain how 10 × 11 helps you find 11 × 11.", work=frs("10 × 11 = {B}", "{B} + 11 = {B}"),
             a="110; 110 + 11 = 121. 11 lots of 11 is 10 lots of 11 add 1 more 11.", multistep=True),
    ],
    exit=[
        dict(prompt="Use 10 and 1.", work=fr("10 × 9 = {B}" + SP + "11 × 9 = {B}"), a="90; 99"),
        dict(prompt="Divide by 11.", work=fr("55 ÷ 11 = {B}" + SP + "44 ÷ 11 = {B}"), a="5; 4"),
    ],
)
L["student_intro"] = "In this lesson we will learn the 11 times-table. 11 is 10 and 1 more."

L["guide_src"] = "Guide D · WRM Y4 · Autumn · Block 4 · Step 9 · 11 times-table and division facts"
L["guide_url"] = "https://drive.google.com/file/d/1Z3MkNHpF-JZoz_5_Wxqlu6ZAHhD6GnIv/view"
L["guide"] = guide(
    one="11 × n = 10 × n + 1 × n, ten groups and one more group: “11 lots of ___ is 10 lots of ___ add 1 lot of ___.” Divide by grouping into 11s.",
    dnm="add the extra group (11 × 7 = 70 + 7). The repeated digits pattern breaks at 110, 121, 132: it is not a rule.",
    model="An array with each row split 10 red + 1 blue; a 10 × / 1 × / 11 × table; place value counters (one 10 and one 1).",
    avoid="Teaching “just double the digit” as a rule.",
    strands=["multiply by 10 (fluency)", "add (fluency)", "place value (last month)", "6 times-table (last week)"],
    checks=["10 × 7 = 70.", "1 × 7 = 7.", "44 = 40 + 4."],
    gate="if × 10 and × 1 are not secure, recall them with place value counters first.",
    vocab=[("partition", "split into parts"), ("multiple", "a number in the 11s"), ("pattern", "something that repeats")],
    words=["“What is 10 × ___? Add 1 more group.”", "“How many 11s are in ___?”", "“Does the pattern always work? Test it.”"],
    routine="× 10, add 1 group, say the stem, check with the inverse.",
    route=["Recall × 10 and × 1.", "11 is one 10 and one 1.", "Add the 2 groups: 10 × n + 1 × n.", "See it in the split array.",
           "Divide by grouping into 11s.", "Test the digit pattern: where does it break?"],
    ido_watch=["<b>Forgets the extra group (11 × 7 = 70):</b> “Point to the blue column. Add it.”", "<b>Writes 11 × 7 = 711:</b> “70 + 7.”"],
    talk="Partner A says 10 × ___. Partner B adds 1 group and says 11 × ___. Swap.",
    wedo_watch=["<b>11 × 12 = 1212:</b> “120 + 12.”", "<b>Says True for Fatima:</b> “Look at 110.”"],
    stuck="Give counters in rows of 10 + 1 and a multiplication chart.",
    indep="Check every student's first ★ problem within 2 minutes. Multiplication charts on the tables.",
    skip="Protect: × 10 + × 1 (★) and dividing by 11. Leave the word problem and Explain until secure.",
    exits=["90 and 99. Shows: 10 groups and 1 more.", "5 and 4. Shows: divides by 11 and finds the missing factor."],
    show="Show 11 × 7 = 70. “What is missing? How do you know?”",
    stems="“11 lots of ___ is 10 lots of ___ add 1 lot of ___.” “___ ÷ 11 = ___ because ___ × 11 = ___.”",
    support="Counters, place value counters, a multiplication chart, an 11s number track.",
)
finish_warm(L, WARM4, "Multiplication chart for boxes 1 and 4; base 10 for box 2; a number line in 10s for box 3.")
L["learn_guide"] = gd(intro="In this part we learn 3 words: break apart, multiple and pattern.",
                      point="Each row of 11 is 10 red and 1 blue. 4 rows is 4 tens and 4 ones: 40 + 4 = 44.",
                      ell="Point to red: “10 lots”. Point to blue: “1 lot”. Students echo the stem.",
                      student="“11 × 4 = 10 × 4 + 1 × 4 = 44.” Choral, partner, alone.",
                      tier2="Build rows of 10 red and 1 blue counter. Count the red in 10s, then add the blue.",
                      watch="Students who forget the 1 group. Response: “Point to the blue counters.”")

S = lambda concrete, visual, say, ideas, tools: dict(concrete=concrete, visual=visual, say=say, ideas=ideas, tools=tools)
SPL = lambda r, c=11, at=10: {"k": "array", "rows": r, "cols": c, "split": at, "showTotal": True}

_NOTES = {
    "prereq": [
        N("In this problem we multiply by 10.", "10 × 7 is 10 groups of 7, or 7 tens. 7 tens is 70.", ["Say 7 tens.", "Write 70."], "Frame: “10 × 7 = 70.”",
          "Place value counters.", "Writing 17. Response: “7 tens.”", stuck="Gate: if × 10 is not secure, use place value counters first.", tools=[MC_T(10), {"k": "bundles", "tens": 7, "ones": 0}]),
        N("In this problem we multiply by 1.", "1 group of 7 is 7. × 1 keeps the number the same.", ["1 group of 7.", "Write 7."], "Frame: “1 × 7 = 7.”", "7 counters.",
          "Writing 8. Response: “1 group of 7.”", tools=[EQG_T(1, 7)]),
        N("In this problem we break apart.", "44 is 4 tens and 4 ones: 44 = 40 + 4. 11 × 4 makes the same parts.", ["Tens: 40.", "Ones: 4."], "Frame: “44 = 40 + 4.”",
          "Base 10.", "Writing 4 + 4. Response: “4 tens is 40.”", tools=[{"k": "partwhole", "whole": 44, "parts": [40, 4]}, {"k": "pvchart", "digits": 44}]),
    ],
    "ido": [
        N("In this problem we split an array.", "Each row of 11 is 10 and 1. Red 10 × 7 = 70, blue 1 × 7 = 7, together 77.", ["Red: 10 × 7 = 70.", "Blue: 1 × 7 = 7.", "Add: 70 + 7 = 77."],
          "Frame: “11 lots of 7 is 10 lots of 7 add 1 lot of 7.”", "Counters in rows of 10 + 1.", "Writing 70. Response: “Add the blue.”", say="“10 groups and 1 more group.”",
          tools=[SPL(7), MC_T(11)]),
        N("In this problem we divide by grouping.", "Dividing by 11 asks: how many groups of 11? 11, 22, 33: 3 groups. So 33 ÷ 11 = 3 and 3 × 11 = 33.",
          ["Count in 11s to 33.", "Count the groups: 3."], "Frame: “33 ÷ 11 = 3.”", "33 counters in 11s.", "Writing 11. Response: “How many groups?”",
          tools=[EQG_T(3, 11), NL_T(0, 33, 11, jumps=[[0, 11, "+11"], [11, 22, "+11"], [22, 33, "+11"]])]),
    ],
    "wedo": [
        N("In this problem we complete a table.", "11 × 5 is 10 × 5 and 1 × 5: 50 + 5 = 55.", ["Read 10 × 5 = 50.", "Read 1 × 5 = 5.", "Add: 55."], "Partners say the stem.",
          "Counters.", "Writing 50. Response: “Add 1 lot.”", tools=[SPL(5), MC_T(11)]),
        N("In this problem we find 11 × 12.", "11 is 10 + 1, so 11 × 12 is 10 × 12 and 1 × 12: 120 + 12 = 132.", ["10 × 12 = 120.", "1 × 12 = 12.", "Add: 132."],
          "Frame: “11 × 12 = 120 + 12.”", "Base 10.", "Writing 1212. Response: “Add the 2 parts.”", tools=[SPL(12), MC_T(11)]),
        N("In this problem we divide by 11.", "Division undoes ×: 8 × 11 = 88, so 88 ÷ 11 = 8. 6 × 11 = 66, so 66 ÷ 11 = 6.", ["Think: 11 × what is 88?", "Think: 11 × what is 66?"],
          "Frame: “88 ÷ 11 = 8.”", "Chart.", "Writing 11. Response: “How many 11s?”", tools=[MC_T(11), EQG_T(8, 11)]),
        N("In this problem we check a pattern.", "110 and 121 have 2 digits the same, but 12 × 11 = 132 does not. One example that breaks it makes it False.", ["Look at 132: 1, 3 and 2.", "No 2 digits are the same. Circle False."],
          "Frame: “It is false because ___.”", "Count on in 11s past 99.", "Saying True. Response: “Look at 132. Are 2 digits the same?”",
          tools=[NL_T(88, 132, 11, jumps=[[88, 99, "+11"], [99, 110, "+11"], [110, 121, "+11"], [121, 132, "+11"]])]),
    ],
    "youdo": [
        N("In this problem we use 10 and 1.", "11 × 3 is 10 groups of 3 and 1 more group: 30 + 3 = 33.", ["10 × 3 = 30.", "1 × 3 = 3.", "Add: 33."], "Frame: “11 × 3 = 33.”",
          "Counters.", "Writing 30. Response: “Add 1 group.”", tell="“10 groups, then 1 more.”", tools=[SPL(3)]),
        N("In this problem we multiply.", "6 × 11 is 6 × 10 and 6 more: 60 + 6 = 66. 2 × 11 is 20 + 2 = 22.", ["× 10.", "Add 1 more group.", "Write it."],
          "Frame: “___ × 11 = ___.”", "Chart.", "Writing 60. Response: “Add the extra group.”", tell="“× 10, add 1 group.”", tools=[MC_T(11), SPL(6)]),
        N("In this problem we count in 11s.", "Each multiple is 11 more: 1 ten and 1 one more. 22; 44; 66.", ["Add 11 each time.", "Write the missing numbers."],
          "Frame: “+ 11.”", "Number line.", "Writing 43. Response: “33 + 11.”", tell="“Add 11 each time.”",
          tools=[NL_T(0, 66, 11, jumps=[[0, 11, "+11"], [11, 22, "+11"], [22, 33, "+11"], [33, 44, "+11"], [44, 55, "+11"], [55, 66, "+11"]])]),
        N("In this problem we find unknown numbers.", "× and ÷ are inverses. 11 × 7 = 77, so the blank is 7. 4 × 11 = 44, so 44 ÷ 11 = 4.", ["11 × what is 77?", "4 × 11 = 44."],
          "Frame: “___ ÷ 11 = 4 because 4 × 11 = ___.”", "Chart.", "Writing 15 (11 + 4). Response: “4 groups of 11.”", tell="“Use the inverse.”", tools=[MC_T(11), EQG_T(4, 11)]),
        N("In this problem we find multiples of 11.", "A multiple of 11 is in the 11s count: 22, 88 and 121 (11 × 11). 45 is not: 44 then 55.", ["Count in 11s.", "Circle each one."],
          "Frame: “___ is a multiple of 11.”", "Chart.", "Missing 121. Response: “11 × 11.”", tell="“Keep counting past 99.”", tools=[MC_T(11), HUND11]),
        N("In this problem we check facts.", "11 × 8 = 80 + 8 = 88, True. 11 × 10 = 110 (10 tens and 1 ten), not 1,010: False. 9 × 11 = 99, so 99 ÷ 11 = 9: True.",
          ["Work out each side.", "Same? Circle True."], "Frame: “It is false because ___.”", "Place value chart.",
          "Circling True for 1,010. Response: “10 × 11 = 110.”", tell="“Check each line.”", tools=[MC_T(11), {"k": "pvchart", "digits": 110}]),
        N("In this problem we solve a 2-step problem.", "First the total: 4 teams of 11 is 44. Then take away the 2 who are hurt: 42.", ["Multiply: 4 × 11 = 44.", "Subtract: 44 − 2 = 42."],
          "Pre-teach “team”, “hurt”.", "Bar model.", "Stopping at 44. Response: “Some are hurt.”", tell="“2 steps.”", reveals="× 11 in context. Skip if overloaded.",
          tools=[EQG_T(4, 11), {"k": "barmodel", "mode": "partwhole", "whole": 44, "parts": [2, "?"], "answer": 42}]),
        N("In this problem we explain.", "11 lots of 11 is 10 lots of 11 and 1 more 11: 110 + 11 = 121.", ["10 × 11 = 110.", "Add 11: 121."], "Frame: “11 × 11 is 10 × 11 add ___.”",
          "Array.", "Writing 111. Response: “Add 11, not 1.”", tell="“1 more group of 11.”", reveals="Explains 10 groups + 1 group. Skip if overloaded.", tools=[SPL(11)]),
    ],
    "exit": [
        N("In this problem we use 10 and 1.", "11 × 9 is 10 groups of 9 and 1 more group: 90 + 9 = 99.", ["10 × 9 = 90.", "Add 1 more 9: 99."], "Read aloud.",
          "Read aloud; no prompting.", "Writing 90 for 11 × 9. Note it.", reveals="10 groups and 1 more.", tools=[SPL(9)]),
        N("In this problem we divide by 11.", "55 is 5 groups of 11, so 55 ÷ 11 = 5. 4 × 11 = 44, so 44 ÷ 11 = 4.", ["How many 11s in 55?", "How many 11s in 44?"], "Read aloud.",
          "Read aloud.", "Writing 11. Note it.", reveals="Divides by 11.", tools=[EQG_T(5, 11), MC_T(11)]),
    ],
}

_SUP = {
    "prereq": [
        S(["Take 10 cups. Put 7 counters in each.", "Or make 7 bundles of 10 straws.", "Count in 10s: 70."], ["Draw 7 rods.", "Count in 10s: 10, 20 ... 70."],
          "“10 × 7 is 7 tens. 7 tens is 70.”", "Count 7 fingers, saying 10 for each.", [{"k": "bundles", "tens": 7, "ones": 0}]),
        S(["Put 7 counters in 1 cup.", "Count them: 7."], ["Draw 1 circle.", "Draw 7 dots in it."], "“1 group of 7 is just 7.”", "Try 1 × 3 and 1 × 5 first.", [EQG_T(1, 7)]),
        S(["Make 44 with base 10: 4 rods and 4 cubes.", "Put the rods in one pile and the cubes in another."], ["Draw a part-whole model.", "Write 44 at the top, 40 and 4 below."],
          "“44 is 4 tens and 4 ones: 40 and 4.”", "Use a place value chart.", [{"k": "partwhole", "whole": 44, "parts": [40, 4]}]),
    ],
    "ido": [
        S(["Make 7 rows of 10 red counters.", "Put 1 blue counter at the end of each row.", "Count red in 10s: 70. Add the 7 blue: 77."],
          ["Draw 7 rows of 11 dots.", "Draw a line after 10 dots.", "Write 70 and 7 under the parts."], "“11 is 10 and 1. 7 rows of 10 and 7 rows of 1.”",
          "Start with 2 rows: 20 + 2 = 22.", [SPL(7)]),
        S(["Take 33 counters.", "Make groups of 11.", "Count the groups: 3."], ["Draw a number line from 0 to 33.", "Draw jumps of 11.", "Count the jumps: 3."],
          "“How many 11s make 33? Count the groups.”", "Use 22 counters first: 2 groups.", [EQG_T(3, 11)]),
    ],
    "wedo": [
        S(["Make 5 rows of 10 red counters and 1 blue at each end.", "Count red: 50. Count blue: 5. Add: 55."], ["Draw 5 rows of 11 dots, split after 10.", "Write 50 + 5."],
          "“10 lots of 5 add 1 lot of 5.”", "Say the stem with the table.", [SPL(5)]),
        S(["Make 12 bundles of 10 straws: 120.", "Add 12 single straws.", "Count: 132."], ["Draw 2 boxes: 10 × 12 and 1 × 12.", "Write 120 and 12.", "Add."],
          "“11 × 12 is 10 twelves and 1 more twelve.”", "Use place value counters: 1 hundred, 3 tens, 2 ones.", [SPL(12), {"k": "pvchart", "digits": 132}]),
        S(["Take 88 counters. Make groups of 11. Count the groups: 8.", "Do the same with 66: 6 groups."], ["Find 88 in the 11s column of the chart.", "Read the row number: 8."],
          "“Division asks how many groups of 11.”", "Count in 11s on fingers.", [EQG_T(8, 11), EQG_T(6, 11)]),
        S(["Count in 11s with a partner past 99.", "Write 99, 110, 132 on cards."], ["Draw a number line from 88 to 132 in jumps of 11.", "Circle the numbers with 2 same digits."],
          "“Find one that does not fit. Then it is False.”", "Look only at 99 and 132 first.", [NL_T(88, 132, 11)]),
    ],
    "youdo": [
        S(["Make 3 rows of 10 red counters and 1 blue at each end.", "Count red: 30. Blue: 3. Add: 33."], ["Draw 3 rows of 11 dots, split after 10.", "Write 30 + 3."],
          "“10 groups of 3, then 1 more group of 3.”", "Say the stem aloud first.", [SPL(3)]),
        S(["Make 6 bundles of 10 and 6 ones: 66.", "Make 2 bundles of 10 and 2 ones: 22."], ["Draw 6 rows of 11 dots, split after 10.", "Write 60 + 6."],
          "“× 10, then add 1 more group.”", "Use the chart, 11s column.", [SPL(6), SPL(2)]),
        S(["Put 11 counters in each cup.", "Add 1 cup each time and count."], ["Draw a number line from 0 to 66.", "Draw jumps of 11.", "Write the missing numbers."],
          "“Each jump is 11: 1 ten and 1 one.”", "Say the 11s with a partner first.", [NL_T(0, 66, 11)]),
        S(["Make rows of 11 counters until you have 77: 7 rows.", "Make 4 cups of 11: count 44."], ["Find 77 in the 11s column.", "Draw 4 groups of 11 dots."],
          "“Use the inverse: ÷ undoes ×.”", "Do 11 × ___ = 77 with the chart first.", [MC_T(11), EQG_T(4, 11)]),
        S(["Build each number with counters in rows of 11.", "None left over: circle it."], ["Shade the 11s on a hundred square.", "Circle each number that is shaded."],
          "“A multiple of 11 is in the 11s count.”", "Count in 11s to 121 together first.", [HUND11]),
        S(["Make 11 × 8 with 8 bundles of 10 and 8 ones: 88.", "Make 10 × 11 with 11 bundles of 10: 110."], ["Draw a place value chart.", "Write 110: 1 hundred, 1 ten, 0 ones."],
          "“Work out each side. Same: True. Not the same: False.”", "Check one line at a time.", [{"k": "pvchart", "digits": 110}]),
        S(["Make 4 cups of 11 counters: 44.", "Take 2 counters away.", "Count: 42."], ["Draw 4 bars of 11.", "Cross out 2.", "Write 44 − 2 = 42."],
          "“Step 1: how many players? Step 2: take away the hurt players.”", "Act it out with 4 teams.", [EQG_T(4, 11)]),
        S(["Make 10 rows of 11 counters: 110.", "Add 1 more row of 11: 121."], ["Draw an array of 11 rows of 11.", "Draw a line under 10 rows.", "Write 110 + 11."],
          "“10 lots of 11 add 1 more 11 is 11 lots of 11.”", "Do 11 × 2 = 10 × 2 + 2 first.", [SPL(11)]),
    ],
    "exit": [
        S(["Make 9 rows of 10 red counters and 1 blue at each end.", "Count: 90 + 9 = 99."], ["Draw 9 rows of 11 dots, split after 10.", "Write 90 + 9."],
          "“10 groups and 1 more group.”", "Exit ticket: support only after the student tries alone.", [SPL(9)]),
        S(["Take 55 counters. Make groups of 11: 5 groups.", "Take 44 counters. Make groups of 11: 4 groups."], ["Draw a number line in 11s to 55.", "Count the jumps."],
          "“How many groups of 11?”", "Exit ticket: support only after the student tries alone.", [EQG_T(5, 11), EQG_T(4, 11)]),
    ],
}
for _sec, _ss in _SUP.items():
    assert len(_ss) == len(_NOTES[_sec]), _sec
    for _n, _s in zip(_NOTES[_sec], _ss):
        _n["support"] = _s
attach(L, _NOTES)

# Warm-up teacher wording, tools and support for each of the 4 boxes (26 Nov).
L["warm4_guides"] = [
    gd(intro="In this box we multiply by 10.", steps=["Read 6 × 10.", "6 tens.", "Write 60."], point="× 10 makes each digit worth 10 times more: 6 ones become 6 tens.",
       ell="Frame: “6 × 10 = ___.”", tier2="Give 6 bundles of 10 straws.", watch="Writing 16 (6 + 10). Response: “6 groups of 10.”", tools=[MC_T(10), {"k": "bundles", "tens": 6, "ones": 0}],
       support=S(["Make 6 bundles of 10 straws.", "Count in 10s: 60."], ["Draw 6 rods.", "Count in 10s."], "“6 tens is 60.”", "Count 6 fingers in 10s.", [{"k": "bundles", "tens": 6, "ones": 0}])),
    gd(intro="In this box we add.", steps=["Read 60 + 6.", "6 tens and 6 ones.", "Write 66."], point="60 is 6 tens and 6 is 6 ones. Put them together: 66.",
       ell="Frame: “60 + 6 = ___.”", tier2="Give base 10: 6 rods and 6 cubes.", watch="Writing 606. Response: “6 tens and 6 ones is 66.”",
       tools=[{"k": "pvchart", "digits": 66}, {"k": "partwhole", "whole": 66, "parts": [60, 6]}],
       support=S(["Make 60 with 6 rods.", "Add 6 cubes.", "Count: 66."], ["Draw 6 rods and 6 cubes.", "Count tens, then ones."], "“Tens and ones together make 66.”",
                 "Use a place value chart.", [{"k": "pvchart", "digits": 66}])),
    gd(intro="In this box we round to the nearest 10.", steps=["67 is between 60 and 70.", "Look at the ones digit: 7.", "7 is 5 or more: round up.", "Write 70."],
       point="67 is closer to 70 than to 60, so it rounds to 70.", ell="Frame: “67 rounds to ___.”", tier2="Give a number line from 60 to 70.",
       watch="Writing 60. Response: “Is 67 closer to 60 or 70?”", tools=[NL_T(60, 70, 1, marks=[67])],
       support=S(["Walk on a floor number line from 60 to 70.", "Stand on 67.", "Which end is closer? 70."], ["Draw a number line from 60 to 70.", "Mark 67.", "Count steps to 60 and to 70."],
                 "“The closer ten is 70: only 3 steps away.”", "Try 62 first: it rounds to 60.", [NL_T(60, 70, 1, marks=[67])])),
    gd(intro="In this box we divide by 6.", steps=["Read 54 ÷ 6.", "Think: 6 × what is 54?", "6 × 9 = 54.", "Write 9."], point="Division undoes ×: 6 × 9 = 54, so 54 ÷ 6 = 9.",
       ell="Frame: “54 ÷ 6 = ___.”", tier2="Give a multiplication chart, 6s column.", watch="Writing 8. Response: “Count in 6s to 54.”", tools=[MC_T(6), EQG_T(6, 9)],
       support=S(["Share 54 counters into 6 cups.", "Count 1 cup: 9."], ["Draw 6 circles.", "Share 54 dots, 1 at a time.", "Count 1 circle."], "“54 shared into 6 equal groups is 9 in each.”",
                 "Count in 6s on fingers: 6, 12 ... 54.", [{"k": "barmodel", "mode": "share", "total": 54, "groups": 6, "each": "?", "answer": 9}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g

# ---------- best tools (G3 best-tools wave, 27 Nov; handoff/team/BESTTOOLS.md) ----------
# Each problem's 2-3 best tools, best first, pre-loaded with its own numbers (rank 1 = the model that shows the
# problem's structure; planned tools show as coming soon, at least one built tool in every row), then the Visual /
# concrete support card's (concrete_tool, visual_tool). Called last, after any no_slash / post-processing.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "countingstick", "step": 10}, {"k": "multchart", "col": 10}, {"k": "hundred", "end": 100, "multiples": 10}],
        [{"k": "pvchart", "digits": 66}, {"k": "base10", "a": 66, "op": "show", "cols": ["T", "O"]}, {"k": "arrowcards", "n": 66, "split": True}],
        [{"k": "numberline", "from": 60, "to": 70, "step": 1, "marks": [67]}, {"k": "zoomline", "n": 67, "from": 60, "to": 70, "showHalf": True}, {"k": "pvchart", "cols": ["T", "O"], "digits": 67}],
        [{"k": "barmodel", "mode": "share", "total": 54, "groups": 6, "each": "?", "answer": 9}, {"k": "array", "rows": 6, "cols": 9, "showTotal": True}, {"k": "sharemat", "total": 54, "groups": 6, "mode": "share", "answer": 9}],
    ],
    "prereq": [
        [{"k": "countingstick", "step": 10}, {"k": "multchart", "col": 10}, {"k": "hundred", "end": 100, "multiples": 10}],
        [{"k": "equalgroups", "groups": 1, "each": 7, "total": 7}, {"k": "array", "rows": 1, "cols": 7, "showTotal": True}, {"k": "countingstick", "step": 7}],
        [{"k": "partwhole", "whole": 44, "parts": [40, 4]}, {"k": "barmodel", "mode": "partwhole", "whole": 44, "parts": [40, 4]}, {"k": "base10", "a": 44, "op": "show", "cols": ["T", "O"]}],
    ],
    "ido": [
        [{"k": "array", "rows": 7, "cols": 11, "split": 10, "showTotal": True}, {"k": "countingstick", "step": 11, "ask": [7]}, {"k": "multchart", "col": 11}],
        [{"k": "equalgroups", "groups": 3, "each": 11, "total": 33}, {"k": "array", "rows": 3, "cols": 11, "showTotal": True}, {"k": "countingstick", "step": 11}],
    ],
    "wedo": [
        [{"k": "array", "rows": 5, "cols": 11, "split": 10, "showTotal": True}, {"k": "countingstick", "step": 11, "ask": [5]}, {"k": "multchart", "col": 11}],
        [{"k": "array", "rows": 12, "cols": 11, "split": 10, "showTotal": True}, {"k": "countingstick", "step": 11}, {"k": "multchart", "col": 11}],
        [{"k": "array", "rows": 8, "cols": 11, "showTotal": True}, {"k": "countingstick", "step": 11}, {"k": "multchart", "col": 11}],
        [{"k": "numberline", "from": 88, "to": 132, "step": 11, "jumps": [[88, 99, "+11"], [99, 110, "+11"], [110, 121, "+11"], [121, 132, "+11"]]}, {"k": "countingstick", "step": 11}, {"k": "barmodel", "mode": "partwhole", "whole": 132, "parts": [88, "?"], "answer": 44}],
    ],
    "youdo": [
        [{"k": "array", "rows": 3, "cols": 11, "split": 10, "showTotal": True}, {"k": "countingstick", "step": 11, "ask": [3]}, {"k": "multchart", "col": 11, "hit": [3, 11]}],
        [{"k": "array", "rows": 6, "cols": 11, "split": 10, "showTotal": True}, {"k": "countingstick", "step": 11}, {"k": "multchart", "col": 11}],
        [{"k": "countingstick", "step": 11}, {"k": "numberline", "from": 0, "to": 66, "step": 11, "jumps": [[0, 11, "+11"], [11, 22, "+11"], [22, 33, "+11"], [33, 44, "+11"], [44, 55, "+11"], [55, 66, "+11"]]}, {"k": "hundred", "end": 100, "multiples": 11}],
        [{"k": "array", "rows": 4, "cols": 11, "showTotal": True}, {"k": "countingstick", "step": 11}, {"k": "multchart", "col": 11}],
        [{"k": "countingstick", "step": 11}, {"k": "multchart", "col": 11}, {"k": "hundred", "multiples": 11}],
        [{"k": "countingstick", "step": 11}, {"k": "multchart", "col": 11}, {"k": "base10", "a": 110, "op": "show", "cols": ["H", "T", "O"]}],
        [{"k": "barmodel", "mode": "partwhole", "whole": 44, "parts": [2, "?"], "answer": 42}, {"k": "barbuilder", "story": "A team has 11 players. 4 teams play. 2 players are hurt. How many players can still play?", "target": {"mode": "partwhole", "whole": 44, "parts": [2, "?"], "answer": 42}}, {"k": "array", "rows": 4, "cols": 11, "showTotal": True}],
        [{"k": "array", "rows": 11, "cols": 11, "split": 10, "showTotal": True}, {"k": "countingstick", "step": 11}, {"k": "multchart", "col": 11, "hit": [11, 11]}],
    ],
    "exit": [
        [{"k": "array", "rows": 9, "cols": 11, "split": 10, "showTotal": True}, {"k": "countingstick", "step": 11, "ask": [9]}, {"k": "multchart", "col": 11, "hit": [9, 11]}],
        [{"k": "equalgroups", "groups": 5, "each": 11, "total": 55}, {"k": "array", "rows": 5, "cols": 11, "showTotal": True}, {"k": "countingstick", "step": 11}],
    ],
})
set_support_tools(L, {
    "warm": [
        ({"k": "bundles", "tens": 6, "ones": 0}, {"k": "countingstick", "step": 10}),
        ({"k": "base10", "a": 66, "op": "show", "cols": ["T", "O"]}, {"k": "pvchart", "digits": 66}),
        ({"k": "numberline", "from": 60, "to": 70, "step": 1, "marks": [67]}, {"k": "numberline", "from": 60, "to": 70, "step": 1, "marks": [67]}),
        ({"k": "sharemat", "total": 54, "groups": 6, "mode": "share", "answer": 9}, {"k": "equalgroups", "groups": 6, "each": 9, "total": 54}),
    ],
    "prereq": [
        ({"k": "bundles", "tens": 7, "ones": 0}, {"k": "countingstick", "step": 10}),
        ({"k": "equalgroups", "groups": 1, "each": 7, "total": 7}, {"k": "array", "rows": 1, "cols": 7, "showTotal": True}),
        ({"k": "base10", "a": 44, "op": "show", "cols": ["T", "O"]}, {"k": "partwhole", "whole": 44, "parts": [40, 4]}),
    ],
    "ido": [
        ({"k": "array", "rows": 7, "cols": 11, "split": 10, "showTotal": True}, {"k": "array", "rows": 7, "cols": 11, "split": 10, "showTotal": True}),
        ({"k": "equalgroups", "groups": 3, "each": 11, "total": 33}, {"k": "numberline", "from": 0, "to": 33, "step": 11, "jumps": [[0, 11, "+11"], [11, 22, "+11"], [22, 33, "+11"]]}),
    ],
    "wedo": [
        ({"k": "array", "rows": 5, "cols": 11, "split": 10, "showTotal": True}, {"k": "array", "rows": 5, "cols": 11, "split": 10, "showTotal": True}),
        ({"k": "array", "rows": 12, "cols": 11, "split": 10, "showTotal": True}, {"k": "countingstick", "step": 11}),
        ({"k": "equalgroups", "groups": 8, "each": 11, "total": 88}, {"k": "array", "rows": 8, "cols": 11, "showTotal": True}),
        ({"k": "numberline", "from": 88, "to": 132, "step": 11}, {"k": "numberline", "from": 88, "to": 132, "step": 11, "jumps": [[88, 99, "+11"], [99, 110, "+11"], [110, 121, "+11"], [121, 132, "+11"]]}),
    ],
    "youdo": [
        ({"k": "array", "rows": 3, "cols": 11, "split": 10, "showTotal": True}, {"k": "array", "rows": 3, "cols": 11, "split": 10, "showTotal": True}),
        ({"k": "array", "rows": 6, "cols": 11, "split": 10, "showTotal": True}, {"k": "array", "rows": 6, "cols": 11, "split": 10, "showTotal": True}),
        ({"k": "numberline", "from": 0, "to": 66, "step": 11}, {"k": "numberline", "from": 0, "to": 66, "step": 11, "jumps": [[0, 11, "+11"], [11, 22, "+11"], [22, 33, "+11"], [33, 44, "+11"], [44, 55, "+11"], [55, 66, "+11"]]}),
        ({"k": "equalgroups", "groups": 4, "each": 11, "total": 44}, {"k": "equalgroups", "groups": 4, "each": 11, "total": 44}),
        ({"k": "hundred", "multiples": 11}, {"k": "countingstick", "step": 11}),
        ({"k": "pvchart", "digits": 110}, {"k": "pvchart", "digits": 110}),
        ({"k": "equalgroups", "groups": 4, "each": 11, "total": 44}, {"k": "barmodel", "mode": "partwhole", "whole": 44, "parts": [2, "?"], "answer": 42}),
        ({"k": "array", "rows": 11, "cols": 11, "split": 10, "showTotal": True}, {"k": "array", "rows": 11, "cols": 11, "split": 10, "showTotal": True}),
    ],
    "exit": [
        ({"k": "array", "rows": 9, "cols": 11, "split": 10, "showTotal": True}, {"k": "array", "rows": 9, "cols": 11, "split": 10, "showTotal": True}),
        ({"k": "equalgroups", "groups": 5, "each": 11, "total": 55}, {"k": "array", "rows": 5, "cols": 11, "showTotal": True}),
    ],
})
