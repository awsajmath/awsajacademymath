"""Grade 3 · 9 times-table and division facts (G3 W03).
Sources: WRM Y4 Autumn Block 4 (Multiplication and division A) Step 5 and its Guide D teaching guide (Curriculum Hub).
Derive the 9s from known facts, not by counting from 0: × 10 then take away 1 group (4 × 9 = 40 − 4 = 36), or treble
the 3s (4 × 9 = 3 × 12). The multiples of 9 make a diagonal on a hundred square (tens go up 1, ones go down 1). One
array gives the fact family (2 × 9, 9 × 2, 18 ÷ 9, 18 ÷ 2). Digit sums are a check, never the method.
Test formats practised: "circle all", True / False, missing numbers, a 2-step word problem with its own working grid,
"Explain". Year build yb75."""
from defs._yb75 import (N, attach, finish_warm, guide, gd, big, fr, frs, TF, wq, Wm, calc, mc, tf_rows, vis, arr, hsq, mtrack, table,
                        MC_T, ARR_T, EQG_T, HUND_T, NL_T)
from lessons import coins_svg

SP = "&nbsp;&nbsp;&nbsp;"

WARM4 = [
    calc("6 × 5 =", "30", "Multiply", "fluency"),
    calc("8 × 10 =", "80", "Multiply by 10", "fluency"),
    Wm(wq("Find the total.", coins_svg([100, 50, 25], grade="Grade 3"), "QR {B} and {B} dh"), "QR 1 and 75 dh", "Find the total: QR 1, 50 dh and 25 dh.", "Money", "last term"),
    Wm(wq("Write the next multiple of 6.", mtrack([6, 12, 18, None], cell=76)), "24", "6, 12, 18, ___", "6 times-table", "last week"),
]

L = dict(
    id="G3_9_times_table_and_division_facts", warm_h=30, check_h=46,
    tools=["multchart", "hundred", "array", "numberline"],
    grade="Grade 3",
    title="9 times-table and division facts",
    ican="I can use known facts to find 9 times-table and division facts.",
    ccss="3.OA.B.6, 3.OA.C.7",
    wrm="WRM Year 4 · Autumn Block 4 · Step 5",
    prereq=[
        calc("4 × 10 =", "40", "Multiply by 10", "check"),
        calc("3 × 9 =", "27", "Multiply by 9", "check"),
        calc("27 ÷ 9 =", "3", "Divide by 9", "check"),
    ],
    intro=dict(
        vocab=[("multiple", "a number in the 9s count: 9, 18, 27"), ("digit", "each figure in a number: 36 has 3 and 6"),
               ("pattern", "something that repeats in the same way")],
        svg=table(["4 × 10", "take 1 group", "4 × 9"], [["40", "− 4", "36"]], cw=[190, 190, 190]),
        rule="× 9 is × 10, then take away 1 group. 4 × 10 = 40, so 4 × 9 = 40 − 4 = 36.",
        stem="___ × 10 = ___, so ___ × 9 = ___ − ___ = ___.",
    ),
    ido=[
        dict(wide=True, prompt="Look at the shaded multiples of 9. Write the next 3.", svg=hsq(9, cell=40, upto=60, fs=18),
             work=fr("9, 18, 27, {B}, {B}, {B}"), a="36, 45, 54",
             notes="The 9s make a diagonal. Each step the tens go up 1 and the ones go down 1, because + 9 is + 10 − 1."),
        dict(prompt="Use × 10. Take away 1 group.", work=frs("4 × 10 = {B}", "4 × 9 = 40 − 4 = {B}"), a="40; 36",
             notes="4 × 10 = 40 is 4 groups of 10. Each group has 1 too many, so take away 4: 36."),
        dict(prompt="Write the fact family.", svg=arr(2, 9, r=15, gap=8), work=frs("2 × 9 = {B}" + SP + "9 × 2 = {B}", "18 ÷ 9 = {B}" + SP + "18 ÷ 2 = {B}"),
             a="18; 18; 2; 9", notes="2 rows of 9 is 18. 9 columns of 2 is 18. Share 18 into 9 columns: 2. Into 2 rows: 9."),
    ],
    wedo=[
        dict(wide=True, prompt="Count in 9s. Write the missing multiples.", svg=mtrack([9, 18, 27, None, 45, None, 63], cell=80), a="36; 54"),
        dict(prompt="Find 7 × 9. Then divide.", work=frs("7 × 10 = {B}", "7 × 9 = {B} − 7 = {B}", "63 ÷ 9 = {B}"), a="70; 70 − 7 = 63; 7"),
        dict(prompt="Treble the 3s fact. 4 × 3 = 12.", work=fr("4 × 9 = 12 + 12 + 12 = {B}"), a="36"),
        dict(prompt="Circle all the multiples of 9.", work=mc(["27", "36", "49", "72"]), a="a) 27, b) 36 and d) 72"),
    ],
    youdo=[
        dict(stars=1, prompt="Find the answers.", work=frs("3 × 9 = {B}", "5 × 9 = {B}"), a="27; 45"),
        dict(stars=1, prompt="Divide by 9.", work=frs("18 ÷ 9 = {B}", "45 ÷ 9 = {B}"), a="2; 5"),
        dict(stars=1, wide=True, prompt="Write the missing multiples of 9.", svg=mtrack([None, 18, 27, None, 45, None], cell=88), a="9; 36; 54"),
        dict(stars=2, prompt="Use × 10. Take away 1 group.", work=frs("6 × 10 = {B}", "6 × 9 = {B} − 6 = {B}"), a="60; 60 − 6 = 54"),
        dict(stars=2, prompt="Write the missing numbers.", work=frs("{B} × 9 = 81", "72 ÷ {B} = 8"), a="9; 9"),
        dict(stars=2, prompt="Circle True or False.", work=tf_rows("8 × 9 = 72", "9 × 6 = 56", "63 ÷ 9 = 7"), a="True; False (54); True"),
        dict(stars=3, prompt="A box holds 9 eggs. Ali has 6 boxes. He uses 10 eggs. How many eggs are left?",
             work=frs("6 × 9 = {B}", "{B} − 10 = {B} eggs"), a="54; 54 − 10 = 44 eggs", multistep=True),
        dict(stars=3, prompt="Tiny says: “9 × 5 = 50.” Explain why Tiny is wrong. Use 10 × 5.", work=frs("10 × 5 = {B}", "9 × 5 = {B} − 5 = {B}"),
             a="50; 50 − 5 = 45. 9 × 5 is 1 group of 5 less than 10 × 5, so it is 45, not 50.", multistep=True),
    ],
    exit=[
        dict(wide=True, prompt="Find the answers.", work=fr("8 × 9 = {B}" + SP + "36 ÷ 9 = {B}"), a="72; 4"),
        dict(wide=True, prompt="Use 3 × 10 = 30. Find 3 × 9.", work=fr("3 × 9 = 30 − 3 = {B}"), a="27"),
    ],
)
L["student_intro"] = "In this lesson we will learn the 9 times-table. We use × 10 and take away 1 group."

L["guide_src"] = "Guide D · WRM Y4 · Autumn · Block 4 · Step 5 · 9 times-table and division facts"
L["guide_url"] = "https://drive.google.com/file/d/1qFjEyjeLBMBzr4GoDjFA15DB1T66rsAz/view"
L["guide"] = guide(
    one="Recall 9s facts from known facts, not by counting from 0: “___ × 10 = ___, so ___ × 9 = ___ − ___ = ___.” One fact gives its division facts.",
    dnm="× 10 then take away 1 group (not 1): 6 × 9 = 60 − 6. Digit sums are a check, never the method.",
    model="A 9s number track and a hundred square (the diagonal), an array for the fact family, a × 10 / × 9 table.",
    avoid="The finger trick or digit sum as the method; counting in 9s from 0 for every fact.",
    strands=["multiply (fluency)", "multiply by 10 (fluency)", "money (last term)", "6 times-table (last week)"],
    checks=["4 × 10 = 40.", "3 × 9 = 27.", "27 ÷ 9 = 3."],
    gate="if × 10 facts are not secure, count in 10s on a number line first; the whole strategy uses them.",
    vocab=[("multiple", "a number in the 9s count"), ("digit", "each figure in a number"), ("pattern", "something that repeats")],
    words=["“What is ___ × 10? Take away 1 group of ___.”", "“What pattern do you see in the 9s?”", "“If you know ___ × 9, what division fact do you know?”"],
    routine="Find × 10, take away 1 group, check on the chart, say the division fact.",
    route=["Recall the 9s on a number track.", "Shade the hundred square: see the diagonal.", "× 10 then take away 1 group.",
           "Treble the 3s: 4 × 9 = 3 × 12.", "Read a fact family from an array.", "Use the digit sum only to check."],
    ido_watch=["<b>Takes away 1, not 1 group (4 × 9 = 39):</b> “4 groups of 10 is 40. Each group has 1 too many: take 4.”",
               "<b>Counts from 0:</b> “Start from × 10.”"],
    talk="Partner A says a × 10 fact. Partner B takes away 1 group and says the × 9 fact. Swap.",
    wedo_watch=["<b>Circles 49:</b> “Count in 9s: 45, 54. Is 49 there?”", "<b>Adds 12 only twice:</b> “Treble: 3 lots of 12.”"],
    stuck="Give a multiplication chart and counters. Build 10 groups, then remove 1 from each.",
    indep="Check every student's first ★ problem within 2 minutes. Multiplication charts on the tables.",
    skip="Protect: × 10 take 1 group (★★) and division facts. Leave the word problem and Explain until secure.",
    exits=["72 and 4. Shows: recall and the inverse.", "27. Shows: × 10 take 1 group."],
    show="Show 4 × 9 = 39. “What mistake is here? How do you know?”",
    stems="“___ × 10 = ___, so ___ × 9 = ___.” “___ × 9 = ___, so ___ ÷ 9 = ___.”",
    support="Counters, a hundred square, a multiplication chart, a 9s number track.",
)
finish_warm(L, WARM4, "Multiplication chart for boxes 1 and 2, coins for box 3 and a 6s track for box 4.")
L["learn_guide"] = gd(intro="In this part we learn 3 words: multiple, digit and pattern.",
                      point="9 is 1 less than 10, so 4 nines is 4 tens with 1 taken from each ten: 40 − 4 = 36.",
                      ell="Show 10 fingers, fold 1: “9 is 10 take 1.” Students echo the stem.",
                      student="“4 × 10 = 40, so 4 × 9 = 40 − 4 = 36.” Choral, partner, alone.",
                      tier2="4 ten frames full; remove 1 counter from each frame; count 36.",
                      watch="Students who take away 1. Response: “1 from each group.”")

attach(L, {
    "prereq": [
        N("In this problem we multiply by 10.", "4 × 10 = 40.", ["4 tens."], "Frame: “4 × 10 = 40.”", "Count in 10s.",
          "Writing 14. Response: “4 groups of 10.”", stuck="Gate: if × 10 is not secure, count in 10s first.", tools=[NL_T(0, 100, 10)]),
        N("In this problem we recall a 9s fact.", "3 × 9 = 27.", ["30 − 3 = 27."], "Frame: “3 × 9 = 27.”", "Multiplication chart.",
          "Writing 36. Response: “3 groups of 9.”", tools=[MC_T(9)]),
        N("In this problem we divide by 9.", "3 × 9 = 27, so 27 ÷ 9 = 3.", ["Think: ___ × 9 = 27."], "Frame: “27 ÷ 9 = 3.”", "Counters in 9s.",
          "Writing 18. Response: “How many 9s make 27?”", tools=[EQG_T(3, 9)]),
    ],
    "ido": [
        N("In this problem we see the 9s pattern.", "+ 9 is + 10 − 1, so the tens go up 1 and the ones go down 1: a diagonal.", ["Read 9, 18, 27.", "Tens up 1, ones down 1.", "Write 36, 45, 54."],
          "Frame: “The tens go up. The ones go down.”", "Shade a real hundred square.", "Writing 35. Response: “27 + 10 − 1.”", say="“What line do you see?”",
          tools=[HUND_T(9)]),
        N("In this problem we use × 10.", "4 × 10 = 40. Each of the 4 tens has 1 too many, so take away 4: 36.", ["4 × 10 = 40.", "Take 1 group of 4.", "36."],
          "Frame: “4 × 10 = 40, so 4 × 9 = 36.”", "4 ten frames: remove 1 from each.", "Writing 39. Response: “Take 1 from each group.”", tools=[MC_T(9)]),
        N("In this problem we write a fact family.", "One array, 4 facts: 2 × 9 = 18, 9 × 2 = 18, 18 ÷ 9 = 2, 18 ÷ 2 = 9.", ["Count the rows and columns.", "Write × facts.", "Write ÷ facts."],
          "Frame: “2 × 9 = 18, so 18 ÷ 9 = 2.”", "Build the array with counters.", "Writing 18 ÷ 9 = 9. Response: “How many in each column?”", tools=[ARR_T(2, 9)]),
    ],
    "wedo": [
        N("In this problem we count in 9s.", "27 + 9 = 36; 45 + 9 = 54.", ["Add 9: + 10 − 1.", "Write 36 and 54."], "Partners count in 9s.", "Number line.",
          "Writing 46. Response: “+ 10 then − 1.”", tools=[NL_T(0, 90, 9)]),
        N("In this problem we find 7 × 9 and divide.", "70 − 7 = 63, so 63 ÷ 9 = 7.", ["7 × 10 = 70.", "Take 7.", "63 ÷ 9 = 7."], "Frame: “7 × 9 = 63, so 63 ÷ 9 = 7.”",
          "Multiplication chart.", "Writing 69. Response: “Take 1 group of 7.”", tools=[MC_T(9)]),
        N("In this problem we treble the 3s.", "9 is 3 × 3, so 4 × 9 is 3 lots of 4 × 3: 12 + 12 + 12 = 36.", ["4 × 3 = 12.", "Treble: 36."], "Frame: “Treble 12 is 36.”",
          "3 bars of 12.", "Adding 12 twice. Response: “Treble means 3 times.”", tools=[MC_T(3)]),
        N("In this problem we find multiples of 9.", "27, 36, 72 are in the 9s. 49 is not.", ["Count in 9s.", "Circle."], "Frame: “___ is a multiple of 9.”",
          "Hundred square.", "Circling 49. Response: “45, 54: where is 49?”", tools=[HUND_T(9)]),
    ],
    "youdo": [
        N("In this problem we multiply by 9.", "30 − 3 = 27; 50 − 5 = 45.", ["× 10.", "Take 1 group."], "Frame: “___ × 9 = ___.”", "Chart.",
          "Writing 29. Response: “Take 1 group.”", tell="“× 10, then take 1 group.”", tools=[MC_T(9)]),
        N("In this problem we divide by 9.", "2 × 9 = 18; 5 × 9 = 45.", ["Think × 9."], "Frame: “___ ÷ 9 = ___ because ___ × 9 = ___.”", "Chart.",
          "Writing 9. Response: “How many 9s?”", tell="“Use the × fact.”", tools=[MC_T(9)]),
        N("In this problem we fill a track.", "9, 36, 54.", ["Count in 9s."], "Frame: “+ 9.”", "Number line.", "Writing 35. Response: “27 + 9.”",
          tell="“Add 9 each time.”", tools=[NL_T(0, 63, 9)]),
        N("In this problem we use × 10.", "60 − 6 = 54.", ["6 × 10 = 60.", "Take 6."], "Frame: “6 × 9 = 54.”", "Ten frames.",
          "Writing 59. Response: “Take a group of 6.”", tell="“Take 1 group.”", tools=[MC_T(9)]),
        N("In this problem we find missing numbers.", "9 × 9 = 81; 72 ÷ 9 = 8.", ["How many 9s make 81?", "72 ÷ what = 8?"], "Frame: “___ × 9 = 81.”",
          "Chart.", "Writing 8 for the first. Response: “8 × 9 = 72.”", tell="“Use the 9s.”", tools=[MC_T(9)]),
        N("In this problem we check facts.", "72 True; 9 × 6 = 54, False; 7 True.", ["Check each.", "Circle."], "Frame: “This is false because ___.”",
          "Chart.", "Circling True for 56. Response: “60 − 6.”", tell="“Check each line.”", tools=[MC_T(9)]),
        N("In this problem we solve a 2-step problem.", "6 × 9 = 54 eggs; 54 − 10 = 44 left.", ["Multiply.", "Subtract."], "Pre-teach “holds”, “left”.",
          "Bar model: 6 parts of 9.", "Stopping at 54. Response: “He uses some.”", tell="“2 steps.”", reveals="Uses × 9 in context. Skip if overloaded.",
          tools=[EQG_T(6, 9)]),
        N("In this problem we explain Tiny's mistake.", "10 × 5 = 50; 9 × 5 is 1 group of 5 less: 45.", ["10 × 5.", "Take 5."], "Frame: “9 × 5 is ___ because ___.”",
          "Counters: 10 groups of 5, remove 1 group.", "Agreeing. Response: “Is 9 groups the same as 10?”", tell="“Use × 10.”",
          reveals="Explains × 10 take 1 group. Skip if overloaded.", tools=[EQG_T(9, 5)]),
    ],
    "exit": [
        N("In this problem we recall and divide.", "72; 4.", ["Recall."], "Read aloud.", "Read aloud; no prompting.", "Writing 81. Note it.",
          reveals="Recall and the inverse."),
        N("In this problem we use × 10.", "27.", ["30 − 3."], "Read aloud.", "Read aloud.", "Writing 29. Note it.", reveals="× 10 take 1 group."),
    ],
})
