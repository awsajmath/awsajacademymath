"""Grade 3 · 9 times-table and division facts (G3 W03).
Sources: WRM Y4 Autumn Block 4 (Multiplication and division A) Step 5 and its Guide D teaching guide (Curriculum Hub).
Derive the 9s from known facts, not by counting from 0: × 10 then take away 1 group (4 × 9 = 40 − 4 = 36), or treble
the 3s (4 × 9 = 3 × 12). The multiples of 9 make a diagonal on a hundred square (tens go up 1, ones go down 1). One
array gives the fact family (2 × 9, 9 × 2, 18 ÷ 9, 18 ÷ 2). Digit sums are a check, never the method.
Test formats practised: "circle all", True / False, missing numbers, a 2-step word problem with its own working grid,
"Explain". Year build yb75."""
from defs._yb75 import (N, attach, finish_warm, guide, gd, big, fr, frs, TF, wq, Wm, calc, mc, tf_rows, vis, arr, hsq, mtrack, table,
                        MC_T, ARR_T, EQG_T, HUND_T, NL_T, BAR_T)
from lessons import coins_svg

SP = "&nbsp;&nbsp;&nbsp;"

WARM4 = [
    calc("6 × 5 =", "30", "Multiply", "fluency"),
    calc("8 × 10 =", "80", "Multiply by 10", "fluency"),
    Wm(wq("Find the total.", coins_svg([100, 50, 25]), "QR 1 and {B} dh"), "QR 1 and 75 dh", "QR 1 + 50 dh + 25 dh = ___", "Money", "last term"),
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
        svg=table(["4 × 10", "− 1 group", "4 × 9"], [["40", "− 4", "36"]], cw=[190, 190, 190]),
        rule="× 9 is × 10, then take away 1 group. 4 × 10 = 40, so 4 × 9 = 40 − 4 = 36.",
        stem="___ × 10 = ___, so ___ × 9 = ___ − ___ = ___.",
    ),
    ido=[
        dict(wide=True, prompt="Look at the shaded multiples of 9. Write the next 3.", svg=hsq(9, cell=40, upto=60, fs=18),
             work=fr("9, 18, 27, {B}, {B}, {B}"), a="36, 45, 54",
             notes="The 9s make a diagonal. Each step the tens go up 1 and the ones go down 1, because + 9 is + 10 − 1."),
        dict(prompt="Use × 10. Take away 1 group.", work=frs("4 × 10 = {B}", "4 × 9 is 40 − 4.", "40 − 4 = {B}"), a="40; 36",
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
        dict(stars=1, prompt="Find the answers.", work=frs("10 × 9 = {B}", "5 × 9 = {B}"), a="90; 45"),
        dict(stars=1, prompt="Divide by 9.", work=frs("18 ÷ 9 = {B}", "45 ÷ 9 = {B}"), a="2; 5"),
        dict(stars=1, wide=True, prompt="Write the missing multiples of 9.", svg=mtrack([None, 18, 27, None, 45, None], cell=88), a="9; 36; 54"),
        dict(stars=2, prompt="Use × 10. Take away 1 group.", work=frs("6 × 10 = {B}", "6 × 9 = {B} − 6 = {B}"), a="60; 60 − 6 = 54"),
        dict(stars=2, prompt="Write the missing numbers.", work=frs("{B} × 9 = 81", "72 ÷ {B} = 8"), a="9; 9"),
        dict(stars=2, prompt="Circle True or False.", work=tf_rows("1 × 9 = 9", "9 × 6 = 56", "63 ÷ 9 = 7"), a="True; False (54); True"),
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

_NOTES = {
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
        N("In this problem we multiply by 9.", "10 × 9 = 90 (10 groups of 9); 50 − 5 = 45.", ["× 10.", "Take 1 group."], "Frame: “___ × 9 = ___.”", "Chart.",
          "Writing 50 for 5 × 9. Response: “Take 1 group of 5.”", tell="“× 10, then take 1 group.”", tools=[MC_T(9)]),
        N("In this problem we divide by 9.", "2 × 9 = 18; 5 × 9 = 45.", ["Think × 9."], "Frame: “___ ÷ 9 = ___ because ___ × 9 = ___.”", "Chart.",
          "Writing 9. Response: “How many 9s?”", tell="“Use the × fact.”", tools=[MC_T(9)]),
        N("In this problem we fill a track.", "9, 36, 54.", ["Count in 9s."], "Frame: “+ 9.”", "Number line.", "Writing 35. Response: “27 + 9.”",
          tell="“Add 9 each time.”", tools=[NL_T(0, 63, 9)]),
        N("In this problem we use × 10.", "60 − 6 = 54.", ["6 × 10 = 60.", "Take 6."], "Frame: “6 × 9 = 54.”", "Ten frames.",
          "Writing 59. Response: “Take a group of 6.”", tell="“Take 1 group.”", tools=[MC_T(9)]),
        N("In this problem we find missing numbers.", "9 × 9 = 81; 72 ÷ 9 = 8.", ["How many 9s make 81?", "72 ÷ what = 8?"], "Frame: “___ × 9 = 81.”",
          "Chart.", "Writing 8 for the first. Response: “8 × 9 = 72.”", tell="“Use the 9s.”", tools=[MC_T(9)]),
        N("In this problem we check facts.", "1 × 9 = 9 True; 9 × 6 = 54, False; 63 ÷ 9 = 7 True.", ["Check each.", "Circle."], "Frame: “This is false because ___.”",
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
          reveals="Recall and the inverse.", tools=[{"k": "multchart", "col": 9, "hit": [8, 9]}, EQG_T(4, 9)]),
        N("In this problem we use × 10.", "27.", ["30 − 3."], "Read aloud.", "Read aloud.", "Writing 29. Note it.", reveals="× 10 take 1 group.", tools=[EQG_T(3, 9), NL_T(20, 30, 1, marks=[30], jumps=[[30, 27, "−3"]])]),
    ],
}

# Visual / concrete support card for every problem (26 Nov), in the order of the lists above.
S = lambda concrete, visual, say, ideas, tools: dict(concrete=concrete, visual=visual, say=say, ideas=ideas, tools=tools)
SPLIT = lambda r, c, at: {"k": "array", "rows": r, "cols": c, "split": at, "showTotal": True}
HIT = lambda r: {"k": "multchart", "col": 9, "hit": [r, 9]}
EX = "Exit ticket: support only after the student tries alone."
_SUP = {
    "prereq": [
        S(["Make 4 bundles of 10 straws.", "Count in 10s: 10, 20, 30, 40."], ["Draw 4 ten sticks.", "Count in 10s."],
          "“4 × 10 is 4 groups of 10.”", "Count in 10s on fingers: 1 finger for each 10.", [EQG_T(4, 10), NL_T(0, 40, 10)]),
        S(["Make 3 groups of 9 counters.", "Count all: 27."], ["Draw 3 rows of 9 dots.", "Count in 9s: 9, 18, 27."],
          "“3 × 9 is 3 groups of 9. It is 3 less than 3 × 10.”", "Use 3 ten frames with 1 empty space each.", [EQG_T(3, 9), HIT(3)]),
        S(["Take 27 counters.", "Make groups of 9.", "Count the groups: 3."], ["Draw 27 dots.", "Ring groups of 9.", "Count the rings."],
          "“27 ÷ 9: how many 9s make 27?”", "Use the fact 3 × 9 = 27 from box B.", [{"k": "barmodel", "mode": "group", "total": 27, "each": 9, "groups": "?", "answer": 3}]),
    ],
    "ido": [
        S(["Put a counter on 9 on a hundred square.", "Count on 9 squares. Put a counter on 18.", "Keep going to 54."],
          ["Shade the 9s on a hundred square.", "Draw a line through the shaded squares.", "Read the tens and the ones."],
          "“+ 9 is + 10 then − 1. The tens go up 1. The ones go down 1.”", "Move down 1 row (+ 10), then left 1 (− 1).", [HUND_T(9), NL_T(0, 54, 9)]),
        S(["Fill 4 ten frames: 40.", "Take 1 counter from each frame.", "Count: 36."], ["Draw 4 rows of 10 dots.", "Cross out the last dot in each row.", "Count: 36."],
          "“Each group of 10 has 1 too many. Take 1 from each group: take away 4.”", "Start with 2 × 9 = 20 − 2.", [SPLIT(4, 10, 9), EQG_T(4, 9)]),
        S(["Make 2 rows of 9 counters.", "Count the rows, then the columns.", "Share 18 into 9 columns: 2 in each."], ["Draw 2 rows of 9 dots.", "Ring the rows, then the columns."],
          "“One array, 4 facts. The total 18 goes first in the ÷ facts.”", "Turn the array: 9 rows of 2 is still 18.", [ARR_T(2, 9), BAR_T(18, 2, 9)]),
    ],
    "wedo": [
        S(["Make cups of 9 counters.", "Add 1 cup each time and count."], ["Draw a number line from 0 to 63.", "Jump 9 each time.", "Write 36 and 54."],
          "“Each box is 9 more. + 9 is + 10 − 1.”", "Count 27 + 10 = 37, then 1 back: 36.", [NL_T(0, 63, 9, jumps=[[27, 36, "+9"], [45, 54, "+9"]])]),
        S(["Fill 7 ten frames: 70.", "Take 1 counter from each frame: 63.", "Share 63 into 9 cups: 7 in each."], ["Draw 7 rows of 10 dots.", "Cross out 1 dot in each row.", "Count: 63."],
          "“7 × 10 = 70. Take 1 group of 7: 63. So 63 ÷ 9 = 7.”", "Do 70 − 7 on a number line.", [SPLIT(7, 10, 9), NL_T(60, 70, 1, jumps=[[70, 63, "−7"]])]),
        S(["Make 4 groups of 3 counters: 12.", "Make it 3 times: 12, 12, 12.", "Count all: 36."], ["Draw 3 bars of 12.", "Add: 12 + 12 + 12."],
          "“9 is 3 threes. So 4 × 9 is 3 lots of 4 × 3.”", "Add 12 + 12 = 24 first, then 24 + 12.", [{"k": "barmodel", "mode": "equal", "groups": 3, "each": 12, "total": "?", "answer": 36}]),
        S(["Take each number of counters.", "Make groups of 9.", "None left over: a multiple."], ["Shade the 9s on a hundred square.", "Circle each number that is shaded."],
          "“A multiple of 9 is in the 9s count: 9, 18, 27 ... 72.”", "Check 49: 45 + 9 = 54. 49 is between.", [HUND_T(9)]),
    ],
    "youdo": [
        S(["Make 10 groups of 9 counters: 90.", "Fill 5 ten frames, take 1 from each: 45."], ["Draw 5 rows of 10 dots.", "Cross out 1 dot in each row.", "Count: 45."],
          "“10 × 9 is 10 groups of 9. 5 × 9 is 50 take 5.”", "Do 5 × 9 as half of 10 × 9.", [HIT(5), SPLIT(5, 10, 9)]),
        S(["Share 18 counters into 9 cups: 2 in each.", "Share 45 counters into 9 cups: 5 in each."], ["Draw a bar of 45 in 9 equal parts.", "Write 5 in each part."],
          "“÷ 9: how many 9s make the total? Use the × fact.”", "Find 18 and 45 in the 9s column of the chart.", [BAR_T(18, 9, 2), BAR_T(45, 9, 5)]),
        S(["Make cups of 9 counters.", "Add 1 cup each time and count."], ["Draw a number line from 0 to 54.", "Jump 9 each time.", "Write 9, 36 and 54."],
          "“Each box is 9 more than the box before.”", "Count back 9 from 18 for the first box.", [NL_T(0, 54, 9, jumps=[[0, 9, "+9"], [27, 36, "+9"], [45, 54, "+9"]])]),
        S(["Fill 6 ten frames: 60.", "Take 1 counter from each frame.", "Count: 54."], ["Draw 6 rows of 10 dots.", "Cross out 1 dot in each row."],
          "“6 groups of 10 is 60. Take 1 group of 6: 54.”", "Do 60 − 6 on a number line.", [SPLIT(6, 10, 9), NL_T(50, 60, 1, jumps=[[60, 54, "−6"]])]),
        S(["Take 81 counters. Make groups of 9. Count the groups: 9.", "Share 72 counters into 8 cups: 9 in each."], ["Find 81 and 72 in the 9s column of the chart.", "Read the row number."],
          "“The missing number makes both sides equal. Use the 9s facts.”", "Count in 9s on fingers to 72, then 81.", [HIT(9), BAR_T(72, 8, 9)]),
        S(["Make 9 counters (1 × 9).", "Make 6 rows of 9: count 54, not 56.", "Share 63 into 9 cups: 7 each."], ["Draw 6 rows of 10 dots. Cross out 1 in each row: 54."],
          "“True means both sides are equal. 9 × 6 = 60 − 6 = 54, so 56 is false.”", "Check one fact at a time on the chart.", [HIT(6), SPLIT(6, 10, 9)]),
        S(["Make 6 egg boxes of 9 counters: 54.", "Take away 10 counters.", "Count what is left: 44."], ["Draw a bar with 6 parts of 9: 54.", "Cross off 10.", "Write 44."],
          "“Step 1: how many eggs? Step 2: how many are left?”", "Act it out with real egg boxes and cubes.", [EQG_T(6, 9), NL_T(40, 54, 1, marks=[54], jumps=[[54, 44, "−10"]])]),
        S(["Make 10 groups of 5 counters: 50.", "Take away 1 group of 5.", "Count: 45."], ["Draw 10 rows of 5 dots.", "Cross out 1 row.", "Count: 45."],
          "“9 groups is 1 group less than 10 groups. Take 5, not 0.”", "Ask: “Is 9 × 5 more or less than 10 × 5?”", [SPLIT(10, 5, 5), EQG_T(9, 5)]),
    ],
    "exit": [
        S(["Fill 8 ten frames, take 1 from each: 72.", "Share 36 counters into 9 cups: 4 each."], ["Draw 8 rows of 10. Cross out 1 in each row."],
          "“× 10, take 1 group. Use the × fact for ÷.”", EX, [HIT(8), BAR_T(36, 9, 4)]),
        S(["Fill 3 ten frames: 30.", "Take 1 from each frame: 27."], ["Draw 3 rows of 10 dots.", "Cross out 1 in each row."],
          "“3 × 10 = 30. Take 1 group of 3.”", EX, [SPLIT(3, 10, 9)]),
    ],
}
for _sec, _ss in _SUP.items():
    assert len(_ss) == len(_NOTES[_sec]), _sec
    for _n, _s in zip(_NOTES[_sec], _ss):
        _n["support"] = _s
attach(L, _NOTES)

# Warm-up teacher wording, tools and support for each of the 4 boxes (26 Nov).
L["warm4_guides"] = [
    gd(intro="In this box we multiply by 5.", steps=["Read 6 × 5.", "Count in 5s 6 times.", "Write 30."],
       point="6 × 5 is 6 groups of 5. It is half of 6 × 10.", ell="Frame: “6 × 5 = ___.”", tier2="Give a multiplication chart, 5s column.",
       watch="Writing 11 (6 + 5). Response: “6 groups of 5, not 6 add 5.”", tools=[{"k": "multchart", "col": 5, "hit": [6, 5]}, EQG_T(6, 5)],
       support=S(["Make 6 groups of 5 counters.", "Count in 5s: 5, 10 ... 30."], ["Draw 6 hands of 5 fingers.", "Count in 5s."],
                 "“× 5: count in 5s. 6 fives is 30.”", "Use a clock face: 6 is 30 minutes.", [EQG_T(6, 5)])),
    gd(intro="In this box we multiply by 10.", steps=["Read 8 × 10.", "8 groups of 10 is 8 tens.", "Write 80."],
       point="8 × 10 is 8 tens. The digits move 1 place left.", ell="Frame: “8 × 10 = ___.”", tier2="Give 8 bundles of 10 straws.",
       watch="Writing 18 (8 + 10). Response: “8 groups of 10.”", tools=[{"k": "bundles", "tens": 8, "ones": 0}, NL_T(0, 80, 10)],
       support=S(["Make 8 bundles of 10 straws.", "Count in 10s: 10, 20 ... 80."], ["Draw 8 ten sticks.", "Count in 10s."],
                 "“8 tens is 80.”", "Count in 10s on fingers.", [{"k": "bundles", "tens": 8, "ones": 0}])),
    gd(intro="In this box we find the total of money.", steps=["Read the note: QR 1.", "Add the coins: 50 dh + 25 dh = 75 dh.", "Write QR 1 and 75 dh."],
       point="QR 1 is 100 dh. The coins make 75 dh, less than QR 1, so the total is QR 1 and 75 dh.", ell="Frame: “The total is QR 1 and ___ dh.”",
       tier2="Give real-size play coins: 50 dh and 25 dh.", watch="Writing 76 (counting the note as 1). Response: “QR 1 is 100 dh. Count the coins in dh.”",
       tools=[{"k": "coins", "coins": [50, 25], "bills": [1], "total": False}],
       support=S(["Put out a QR 1 note, a 50 dh coin and a 25 dh coin.", "Count the coins: 50, 75.", "Say: QR 1 and 75 dh."],
                 ["Draw the note and the 2 coins.", "Write 50 + 25 = 75 under the coins."],
                 "“Count the riyals, then the dirhams.”", "Count the coins first, then add the note.", [{"k": "coins", "coins": [50, 25], "bills": [1]}])),
    gd(intro="In this box we count in 6s.", steps=["Read 6, 12, 18.", "Add 6: 18 + 6.", "Write 24."],
       point="Each multiple of 6 is 6 more than the one before.", ell="Frame: “The next multiple of 6 is ___.”", tier2="Give a multiplication chart, 6s column.",
       watch="Writing 20 (+ 2). Response: “Each step adds 6.”", tools=[{"k": "multchart", "col": 6, "hit": [4, 6]}, NL_T(0, 24, 6)],
       support=S(["Make cups of 6 counters.", "Add a 4th cup.", "Count: 24."], ["Draw a number line 0 to 24.", "Jump 6 each time."],
                 "“+ 6 each time: 18 + 6 = 24.”", "Count on 6 fingers from 18.", [NL_T(0, 24, 6, jumps=[[18, 24, "+6"]])])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g

# ---------- best tools (G3 best-tools wave, 27 Nov; handoff/team/BESTTOOLS.md) ----------
# Each problem's 2-3 best tools, best first, pre-loaded with its own numbers (rank 1 = the model that shows the
# problem's structure; planned tools show as coming soon, at least one built tool in every row), then the Visual /
# concrete support card's (concrete_tool, visual_tool). Called last, after any no_slash / post-processing.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "array", "rows": 6, "cols": 5, "showTotal": True}, {"k": "countingstick", "step": 5, "ask": [6]}, {"k": "multchart", "col": 5, "hit": [6, 5]}],
        [{"k": "base10", "a": 80, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 8, "ones": 0}, {"k": "countingstick", "step": 10}],
        [{"k": "coins", "coins": [50, 25], "bills": [1], "total": False}, {"k": "numberline", "from": 0, "to": 180, "step": 10, "labels": "ends", "jumps": [[0, 100, "+100"], [100, 150, "+50"], [150, 175, "+25"]], "label": "dh"}, {"k": "doublenumberline", "top": {"from": 0, "to": 2, "step": 1, "label": "QR"}, "bottom": {"from": 0, "to": 200, "step": 100, "label": "dh"}, "pairs": [["QR 1 and 75 dh", "?"]], "answers": [175]}],
        [{"k": "array", "rows": 4, "cols": 6, "showTotal": True}, {"k": "countingstick", "step": 6, "ask": [4]}, {"k": "multchart", "col": 6, "hit": [4, 6]}],
    ],
    "prereq": [
        [{"k": "countingstick", "step": 10}, {"k": "numberline", "from": 0, "to": 100, "step": 10}, {"k": "hundred", "end": 100, "multiples": 10}],
        [{"k": "array", "rows": 3, "cols": 9, "showTotal": True}, {"k": "countingstick", "step": 9}, {"k": "multchart", "col": 9}],
        [{"k": "barmodel", "mode": "group", "total": 27, "each": 9, "groups": "?", "answer": 3}, {"k": "array", "rows": 3, "cols": 9, "showTotal": True}, {"k": "sharemat", "total": 27, "each": 9, "mode": "group", "answer": 3}],
    ],
    "ido": [
        [{"k": "countingstick", "step": 9}, {"k": "hundred", "multiples": 9}, {"k": "numberline", "from": 0, "to": 54, "step": 9}],
        [{"k": "array", "rows": 4, "cols": 10, "split": 9, "showTotal": True}, {"k": "countingstick", "step": 9}, {"k": "multchart", "col": 9}],
        [{"k": "array", "rows": 2, "cols": 9, "showTotal": True}, {"k": "countingstick", "step": 9, "ask": [2]}, {"k": "multchart", "col": 9, "hit": [2, 9]}],
    ],
    "wedo": [
        [{"k": "countingstick", "step": 9}, {"k": "numberline", "from": 0, "to": 90, "step": 9}, {"k": "hundred", "end": 100, "multiples": 9}],
        [{"k": "array", "rows": 7, "cols": 10, "split": 9, "showTotal": True}, {"k": "countingstick", "step": 9}, {"k": "multchart", "col": 9}],
        [{"k": "array", "rows": 3, "cols": 12, "showTotal": True}, {"k": "countingstick", "step": 3}, {"k": "multchart", "col": 3}],
        [{"k": "countingstick", "step": 9}, {"k": "hundred", "multiples": 9}],
    ],
    "youdo": [
        [{"k": "array", "rows": 5, "cols": 10, "split": 9, "showTotal": True}, {"k": "countingstick", "step": 9}, {"k": "multchart", "col": 9}],
        [{"k": "array", "rows": 9, "cols": 2, "showTotal": True}, {"k": "countingstick", "step": 9}, {"k": "multchart", "col": 9}],
        [{"k": "countingstick", "step": 9}, {"k": "numberline", "from": 0, "to": 63, "step": 9}, {"k": "hundred", "end": 100, "multiples": 9}],
        [{"k": "array", "rows": 6, "cols": 10, "split": 9, "showTotal": True}, {"k": "countingstick", "step": 9}, {"k": "multchart", "col": 9}],
        [{"k": "array", "rows": 9, "cols": 9, "showTotal": True}, {"k": "countingstick", "step": 9}, {"k": "multchart", "col": 9}],
        [{"k": "array", "rows": 6, "cols": 10, "split": 9, "showTotal": True}, {"k": "countingstick", "step": 9}, {"k": "multchart", "col": 9}],
        [{"k": "equalgroups", "groups": 6, "each": 9, "total": 54}, {"k": "array", "rows": 6, "cols": 9, "showTotal": True}, {"k": "countingstick", "step": 9}],
        [{"k": "equalgroups", "groups": 9, "each": 5, "total": 45}, {"k": "array", "rows": 10, "cols": 5, "split": 5, "showTotal": True}, {"k": "countingstick", "step": 5}],
    ],
    "exit": [
        [{"k": "array", "rows": 8, "cols": 9, "showTotal": True}, {"k": "countingstick", "step": 9, "ask": [8]}, {"k": "multchart", "col": 9, "hit": [8, 9]}],
        [{"k": "equalgroups", "groups": 3, "each": 9, "total": 27}, {"k": "array", "rows": 3, "cols": 10, "split": 9, "showTotal": True}, {"k": "countingstick", "step": 9}],
    ],
})
set_support_tools(L, {
    "warm": [
        ({"k": "equalgroups", "groups": 6, "each": 5, "total": 30}, {"k": "array", "rows": 6, "cols": 5, "showTotal": True}),
        ({"k": "bundles", "tens": 8, "ones": 0}, {"k": "base10", "a": 80, "op": "show", "cols": ["T", "O"]}),
        ({"k": "coins", "coins": [50, 25], "bills": [1], "total": False}, {"k": "numberline", "from": 0, "to": 180, "step": 10, "labels": "ends", "jumps": [[0, 100, "+100"], [100, 150, "+50"], [150, 175, "+25"]], "label": "dh"}),
        ({"k": "equalgroups", "groups": 4, "each": 6, "total": "?", "answer": 24}, {"k": "numberline", "from": 0, "to": 24, "step": 6}),
    ],
    "prereq": [
        ({"k": "equalgroups", "groups": 4, "each": 10, "total": 40}, {"k": "countingstick", "step": 10}),
        ({"k": "equalgroups", "groups": 3, "each": 9, "total": 27}, {"k": "array", "rows": 3, "cols": 9, "showTotal": True}),
        ({"k": "equalgroups", "groups": 3, "each": 9, "total": 27}, {"k": "equalgroups", "groups": 3, "each": 9, "total": 27}),
    ],
    "ido": [
        ({"k": "hundred", "multiples": 9}, {"k": "numberline", "from": 0, "to": 54, "step": 9}),
        ({"k": "array", "rows": 4, "cols": 10, "split": 9, "showTotal": True}, {"k": "array", "rows": 4, "cols": 10, "split": 9, "showTotal": True}),
        ({"k": "equalgroups", "groups": 2, "each": 9, "total": "?", "answer": 18}, {"k": "array", "rows": 2, "cols": 9, "showTotal": True}),
    ],
    "wedo": [
        ({"k": "numberline", "from": 0, "to": 63, "step": 9, "jumps": [[27, 36, "+9"], [45, 54, "+9"]]}, {"k": "numberline", "from": 0, "to": 90, "step": 9}),
        ({"k": "equalgroups", "groups": 7, "each": 10, "total": "?", "answer": 70}, {"k": "array", "rows": 7, "cols": 10, "split": 9, "showTotal": True}),
        ({"k": "equalgroups", "groups": 3, "each": 12, "total": "?", "answer": 36}, {"k": "barmodel", "mode": "equal", "groups": 3, "each": 12, "total": "?", "answer": 36}),
        ({"k": "hundred", "multiples": 9}, {"k": "countingstick", "step": 9}),
    ],
    "youdo": [
        ({"k": "equalgroups", "groups": 5, "each": 10, "total": "?", "answer": 50}, {"k": "array", "rows": 5, "cols": 10, "split": 9, "showTotal": True}),
        ({"k": "equalgroups", "groups": 9, "each": 2, "total": 18}, {"k": "barmodel", "mode": "share", "total": 18, "groups": 9, "each": 2}),
        ({"k": "numberline", "from": 0, "to": 54, "step": 9, "jumps": [[0, 9, "+9"], [27, 36, "+9"], [45, 54, "+9"]]}, {"k": "numberline", "from": 0, "to": 63, "step": 9}),
        ({"k": "array", "rows": 6, "cols": 10, "split": 9, "showTotal": True}, {"k": "array", "rows": 6, "cols": 10, "split": 9, "showTotal": True}),
        ({"k": "equalgroups", "groups": 8, "each": 9, "total": 72}, {"k": "array", "rows": 9, "cols": 9, "showTotal": True}),
        ({"k": "equalgroups", "groups": 6, "each": 10, "total": "?", "answer": 60}, {"k": "array", "rows": 6, "cols": 10, "split": 9, "showTotal": True}),
        ({"k": "equalgroups", "groups": 6, "each": 9, "total": 54}, {"k": "barmodel", "mode": "group", "total": 54, "groups": 6, "each": 9}),
        ({"k": "equalgroups", "groups": 9, "each": 5, "total": 45}, {"k": "array", "rows": 10, "cols": 5, "split": 5, "showTotal": True}),
    ],
    "exit": [
        ({"k": "equalgroups", "groups": 4, "each": 9, "total": 36}, {"k": "array", "rows": 8, "cols": 9, "showTotal": True}),
        ({"k": "array", "rows": 3, "cols": 10, "split": 9, "showTotal": True}, {"k": "array", "rows": 3, "cols": 10, "split": 9, "showTotal": True}),
    ],
})
