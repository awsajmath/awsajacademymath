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
SPLIT = lambda n, a10, a1, a11: table([f"10 × {n}", f"1 × {n}", f"11 × {n}"], [[a10, a1, a11]], cw=[170, 170, 170])

WARM4 = [
    calc("6 × 10 =", "60", "Multiply by 10", "fluency"),
    calc("60 + 6 =", "66", "Add", "fluency"),
    calc("8 × 7 =", "56", "7 times-table", "last week"),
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
        dict(q="Partition 44." + fr("44 = {B} + {B}"), a="40 + 4", slide="44 = ___ + ___"),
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
        dict(prompt="Tiny says: “The 11s always have 2 digits the same.” Circle True or False.", svg=mtrack([99, 110, 121], cell=110), work=TF,
             a="False. 110 and 121 do not repeat the digits."),
    ],
    youdo=[
        dict(stars=1, prompt="Use 10 and 1.", work=fr("10 × 3 = {B}" + SP + "1 × 3 = {B}" + SP + "11 × 3 = {B}"), a="30; 3; 33"),
        dict(stars=1, prompt="Find the answers.", work=frs("6 × 11 = {B}", "9 × 11 = {B}"), a="66; 99"),
        dict(stars=1, wide=True, prompt="Count in 11s. Write the missing multiples.", svg=mtrack([11, None, 33, None, 55, None], cell=88), a="22; 44; 66"),
        dict(stars=2, prompt="Fill in each blank.", work=frs("11 × {B} = 77", "{B} ÷ 11 = 4"), a="7; 44"),
        dict(stars=2, prompt="Circle all the multiples of 11.", work=mc(["22", "45", "88", "121"]), a="a) 22, c) 88 and d) 121"),
        dict(stars=2, prompt="Circle True or False.", work=tf_rows("11 × 8 = 88", "11 × 10 = 1,010", "99 ÷ 11 = 9"), a="True; False (110); True"),
        dict(stars=3, prompt="A team has 11 players. 4 teams play. 2 players are hurt. How many players can still play?",
             work=frs("4 × 11 = {B}", "{B} − 2 = {B} players"), a="44; 44 − 2 = 42 players", multistep=True),
        dict(stars=3, prompt="Explain how 10 × 11 helps you find 11 × 11.", work=frs("10 × 11 = {B}", "{B} + 11 = {B}"),
             a="110; 110 + 11 = 121. 11 lots of 11 is 10 lots of 11 add 1 more 11.", multistep=True),
    ],
    exit=[
        dict(wide=True, prompt="Use 10 and 1.", work=fr("10 × 6 = {B}" + SP + "1 × 6 = {B}" + SP + "11 × 6 = {B}"), a="60; 6; 66"),
        dict(wide=True, prompt="Divide by 11.", work=fr("55 ÷ 11 = {B}" + SP + "{B} × 11 = 99"), a="5; 9"),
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
    strands=["multiply by 10 (fluency)", "add (fluency)", "7 times-table (last week)", "6 times-table (last week)"],
    checks=["10 × 7 = 70.", "1 × 7 = 7.", "44 = 40 + 4."],
    gate="if × 10 and × 1 are not secure, recall them with place value counters first.",
    vocab=[("partition", "split into parts"), ("multiple", "a number in the 11s"), ("pattern", "something that repeats")],
    words=["“What is 10 × ___? Add 1 more group.”", "“How many 11s are in ___?”", "“Does the pattern always work? Test it.”"],
    routine="× 10, add 1 group, say the stem, check with the inverse.",
    route=["Recall × 10 and × 1.", "11 is one 10 and one 1.", "Add the 2 groups: 10 × n + 1 × n.", "See it in the split array.",
           "Divide by grouping into 11s.", "Test the digit pattern: where does it break?"],
    ido_watch=["<b>Forgets the extra group (11 × 7 = 70):</b> “Point to the blue column. Add it.”", "<b>Writes 11 × 7 = 711:</b> “70 + 7.”"],
    talk="Partner A says 10 × ___. Partner B adds 1 group and says 11 × ___. Swap.",
    wedo_watch=["<b>11 × 12 = 1212:</b> “120 + 12.”", "<b>Says True for Tiny:</b> “Look at 110.”"],
    stuck="Give counters in rows of 10 + 1 and a multiplication chart.",
    indep="Check every student's first ★ problem within 2 minutes. Multiplication charts on the tables.",
    skip="Protect: × 10 + × 1 (★) and dividing by 11. Leave the word problem and Explain until secure.",
    exits=["60, 6, 66. Shows: 10 groups and 1 more.", "5 and 9. Shows: divides by 11."],
    show="Show 11 × 7 = 70. “What is missing? How do you know?”",
    stems="“11 lots of ___ is 10 lots of ___ add 1 lot of ___.” “___ ÷ 11 = ___ because ___ × 11 = ___.”",
    support="Counters, place value counters, a multiplication chart, an 11s number track.",
)
finish_warm(L, WARM4, "Multiplication chart for boxes 1, 3 and 4; base 10 for box 2.")
L["learn_guide"] = gd(intro="In this part we learn 3 words: partition, multiple and pattern.",
                      point="Each row of 11 is 10 red and 1 blue. 4 rows is 4 tens and 4 ones: 40 + 4 = 44.",
                      ell="Point to red: “10 lots”. Point to blue: “1 lot”. Students echo the stem.",
                      student="“11 × 4 = 10 × 4 + 1 × 4 = 44.” Choral, partner, alone.",
                      tier2="Build rows of 10 red and 1 blue counter. Count the red in 10s, then add the blue.",
                      watch="Students who forget the 1 group. Response: “Point to the blue counters.”")

attach(L, {
    "prereq": [
        N("In this problem we multiply by 10.", "10 × 7 = 70.", ["7 tens."], "Frame: “10 × 7 = 70.”", "Place value counters.", "Writing 17. Response: “7 tens.”",
          stuck="Gate: if × 10 is not secure, use place value counters first.", tools=[MC_T(10)]),
        N("In this problem we multiply by 1.", "1 group of 7 is 7.", ["1 group."], "Frame: “1 × 7 = 7.”", "7 counters.", "Writing 8. Response: “1 group of 7.”",
          tools=[EQG_T(1, 7)]),
        N("In this problem we partition.", "44 = 40 + 4.", ["Tens and ones."], "Frame: “44 = 40 + 4.”", "Base 10.", "Writing 4 + 4. Response: “4 tens is 40.”",
          tools=[{"k": "partwhole", "whole": 44, "parts": [40, 4]}]),
    ],
    "ido": [
        N("In this problem we split an array.", "Red 10 × 7 = 70, blue 1 × 7 = 7, together 77.", ["Red.", "Blue.", "Add."], "Frame: “11 lots of 7 is 10 lots of 7 add 1 lot of 7.”",
          "Counters in rows of 10 + 1.", "Writing 70. Response: “Add the blue.”", say="“10 groups and 1 more group.”", tools=[ARR_T(7, 11)]),
        N("In this problem we divide by grouping.", "11, 22, 33: 3 groups of 11.", ["Count in 11s to 33.", "3 groups."], "Frame: “33 ÷ 11 = 3.”",
          "33 counters in 11s.", "Writing 11. Response: “How many groups?”", tools=[EQG_T(3, 11)]),
    ],
    "wedo": [
        N("In this problem we complete a table.", "50 + 5 = 55.", ["Add."], "Partners say the stem.", "Counters.", "Writing 50. Response: “Add 1 lot.”", tools=[ARR_T(5, 11)]),
        N("In this problem we find 11 × 12.", "120 + 12 = 132.", ["10 × 12.", "1 × 12.", "Add."], "Frame: “11 × 12 = 120 + 12.”", "Base 10.", "Writing 1212. Response: “Add the 2 parts.”",
          tools=[MC_T(11)]),
        N("In this problem we divide by 11.", "8 × 11 = 88; 6 × 11 = 66.", ["Think 11 × what."], "Frame: “88 ÷ 11 = 8.”", "Chart.", "Writing 11. Response: “How many 11s?”",
          tools=[MC_T(11)]),
        N("In this problem we test a pattern.", "11 to 99 repeat digits, 110 and 121 do not. False.", ["Look at 110.", "Circle False."], "Frame: “It is false because ___.”",
          "Count on in 11s past 99.", "Saying True. Response: “Is 110 two same digits?”", tools=[NL_T(0, 132, 11)]),
    ],
    "youdo": [
        N("In this problem we use 10 and 1.", "30 + 3 = 33.", ["10 × 3.", "Add 3."], "Frame: “11 × 3 = 33.”", "Counters.", "Writing 30. Response: “Add 1 group.”",
          tell="“10 groups, then 1 more.”", tools=[ARR_T(3, 11)]),
        N("In this problem we multiply.", "66; 99.", ["10 × n + n."], "Frame: “___ × 11 = ___.”", "Chart.", "Writing 60. Response: “Add the extra group.”",
          tell="“× 10, add 1 group.”", tools=[MC_T(11)]),
        N("In this problem we count in 11s.", "22; 44; 66.", ["Add 11."], "Frame: “+ 11.”", "Number line.", "Writing 43. Response: “33 + 11.”", tell="“Add 11 each time.”",
          tools=[NL_T(0, 66, 11)]),
        N("In this problem we find unknown numbers.", "7; 44.", ["11 × 7 = 77.", "4 × 11 = 44."], "Frame: “___ ÷ 11 = 4 because 4 × 11 = ___.”", "Chart.",
          "Writing 15 (11 + 4). Response: “4 groups of 11.”", tell="“Use the inverse.”", tools=[MC_T(11)]),
        N("In this problem we find multiples of 11.", "22, 88, 121 yes; 45 no.", ["Count in 11s.", "Circle."], "Frame: “___ is a multiple of 11.”", "Chart.",
          "Missing 121. Response: “11 × 11.”", tell="“Keep counting past 99.”", tools=[MC_T(11)]),
        N("In this problem we check facts.", "88 True; 11 × 10 = 110 False; 9 True.", ["Check each."], "Frame: “It is false because ___.”", "Place value chart.",
          "Circling True for 1,010. Response: “10 × 11 = 110.”", tell="“Check each line.”", tools=[MC_T(11)]),
        N("In this problem we solve a 2-step problem.", "44; 42 can play.", ["Multiply.", "Subtract."], "Pre-teach “team”, “hurt”.", "Bar model.",
          "Stopping at 44. Response: “Some are hurt.”", tell="“2 steps.”", reveals="× 11 in context. Skip if overloaded.", tools=[EQG_T(4, 11)]),
        N("In this problem we explain.", "110 + 11 = 121: 1 more group of 11.", ["10 × 11.", "Add 11."], "Frame: “11 × 11 is 10 × 11 add ___.”", "Array.",
          "Writing 111. Response: “Add 11, not 1.”", tell="“1 more group of 11.”", reveals="Explains 10 groups + 1 group. Skip if overloaded.", tools=[ARR_T(11, 11)]),
    ],
    "exit": [
        N("In this problem we use 10 and 1.", "60; 6; 66.", ["Add."], "Read aloud.", "Read aloud; no prompting.", "Writing 60 for 11 × 6. Note it.", reveals="10 groups and 1 more."),
        N("In this problem we divide by 11.", "5; 9.", ["Inverse."], "Read aloud.", "Read aloud.", "Writing 11. Note it.", reveals="Divides by 11."),
    ],
})
