"""Grade 3 · The 3, 6 and 9 times-tables (G3 W03).
Sources: WRM Y4 Autumn Block 4 (Multiplication and division A) Step 6 and its Guide D teaching guide (Curriculum Hub).
The 6s are double the 3s and the 9s are treble (3 times) the 3s: 4 × 3 = 12, 4 × 6 = 24, 4 × 9 = 36. Stacked number
tracks show it; an array split 9 × 4 = 6 × 4 + 3 × 4. Every multiple of 6 or 9 is also a multiple of 3, not the reverse.
Divide with the related table: 48 ÷ 6 = 8 because 8 × 6 = 48. Patterns in the tables (3.OA.D.9).
Test formats practised: "circle all", 4-option multiple choice, True / False, a 2-step word problem with its own working
grid, "Explain". Year build yb75."""
from defs._yb75 import (N, attach, finish_warm, guide, gd, big, fr, frs, TF, wq, Wm, calc, mc, tf_rows, vis, sarr, stracks, table,
                        MC_T, ARR_T, EQG_T, HUND_T, NL_T)
from lessons import coins_svg

SP = "&nbsp;&nbsp;&nbsp;"
S = lambda concrete, visual, say, ideas, tools: dict(concrete=concrete, visual=visual, say=say, ideas=ideas, tools=tools)
TRIO = lambda n, a3, a6, a9: table([f"{n} × 3", f"{n} × 6", f"{n} × 9"], [[a3, a6, a9]], cw=[170, 170, 170])

WARM4 = [
    calc("7 × 10 =", "70", "Multiply by 10", "fluency"),
    calc("62 − 28 =", "34", "Subtract", "last week"),
    Wm(wq("Find the total.", coins_svg([100, 25, 10], grade="Grade 2"), "QR {B} and {B} dh"), "QR 1 and 35 dh", "Find the total: QR 1, 25 dh and 10 dh.", "Money", "last term"),
    calc("45 + 30 =", "75", "Add", "last month"),
]

L = dict(
    id="G3_The_3_6_and_9_times_tables", warm_h=30, check_h=46,
    tools=["multchart", "hundred", "array", "numberline"],
    grade="Grade 3",
    title="The 3, 6 and 9 times-tables",
    ican="I can use the 3 times-table to find 6 and 9 times-table facts.",
    ccss="3.OA.C.7, 3.OA.D.9",
    wrm="WRM Year 4 · Autumn Block 4 · Step 6",
    prereq=[
        calc("5 × 3 =", "15", "3 times-table", "check"),
        calc("12 × 2 =", "24", "Double", "check"),
        dict(q=wq("Is 18 a multiple of 3? Circle.", None, '<span class="pick">Yes</span> <span class="pick">No</span>'), a="Yes",
             slide="Is 18 a multiple of 3?"),
    ],
    intro=dict(
        vocab=[("multiple", "a number in a times-table: 6, 12, 18"), ("double", "2 times as many"), ("treble", "3 times as many")],
        svg=stracks([("3s", [3, 6, 9, 12, 15]), ("6s", [6, 12, 18, 24, 30]), ("9s", [9, 18, 27, 36, 45])]),
        rule="The 6s are double the 3s. The 9s are treble the 3s.",
        stem="Double ___ × 3 = ___ × 6. Treble ___ × 3 = ___ × 9.",
    ),
    ido=[
        dict(wide=True, prompt="Use the tracks. Find the facts for 4.", svg=stracks([("3s", [3, 6, 9, 12]), ("6s", [6, 12, 18, 24]), ("9s", [9, 18, 27, 36])], cell=80, h=60, fs=30),
             work=fr(SP.join(["4 × 3 = {B}", "4 × 6 = {B}", "4 × 9 = {B}"])), a="12; 24; 36",
             notes="Read down the 4th column. 12, double is 24, treble is 36. 6 is 2 threes and 9 is 3 threes."),
        dict(wide=True, prompt="Split the array. 9 = 6 + 3.", work=vis(sarr(4, 6, 3, r=14, gap=8)) + frs("6 × 4 = {B}", "3 × 4 = {B}", "9 × 4 = {B}"),
             a="24; 12; 36", notes="4 rows of 9. The red part is 4 rows of 6: 24. The blue part is 4 rows of 3: 12. Together 36."),
    ],
    wedo=[
        dict(prompt="Complete the table.", svg=TRIO(5, "15", "?", "?"), work=fr("5 × 6 = {B}" + SP + "5 × 9 = {B}"), a="30; 45"),
        dict(prompt="Divide. Use the 6s.", work=frs("8 × 6 = {B}", "48 ÷ 6 = {B}"), a="48; 8", calc=False),
        dict(prompt="Circle all the multiples of 6.", work=mc(["12", "15", "24", "27"]), a="a) 12 and c) 24"),
        dict(prompt="Tamim says: “All multiples of 3 are multiples of 6.” Circle True or False.", work=TF,
             a="False. 9 is a multiple of 3 but not of 6."),
    ],
    youdo=[
        dict(stars=1, prompt="Use 2 × 3 = 6.", work=fr("2 × 6 = {B}" + SP + "2 × 9 = {B}"), a="12; 18"),
        dict(stars=1, prompt="Find the answers.", work=frs("7 × 6 = {B}", "3 × 9 = {B}"), a="42; 27", calc=False),
        dict(stars=1, prompt="Complete the table.", svg=TRIO(10, "30", "?", "?"), work=fr("10 × 6 = {B}" + SP + "10 × 9 = {B}"), a="60; 90"),
        dict(stars=2, prompt="Divide.", work=frs("36 ÷ 6 = {B}", "63 ÷ 9 = {B}"), a="6; 7", calc=False),
        dict(stars=2, prompt="Which fact is double 6 × 3? Circle.", work=mc(["6 × 9", "6 × 6", "12 × 6", "3 × 3"]), a="b) 6 × 6"),
        dict(stars=2, prompt="Circle True or False.", work=tf_rows("6 × 6 = 36", "4 × 9 = 32", "27 is a multiple of 3 and 9"),
             a="True; False (36); True"),
        dict(stars=3, prompt="Muffins come in boxes of 6. Mona buys 7 boxes. She gives away 12 muffins. How many are left?",
             work=frs("7 × 6 = {B}", "{B} − 12 = {B} muffins"), a="42; 42 − 12 = 30 muffins", multistep=True),
        dict(stars=3, prompt="Esraa says: “3 × 8 = 24, so 6 × 8 = 12.” Explain why Esraa is wrong.", work=fr("6 × 8 = double 24 = {B}"),
             a="48. The 6s are double the 3s, so double 24, not half.", multistep=True),
    ],
    exit=[
        dict(prompt="Use 9 × 3 = 27.", work=frs("9 × 6 = {B}", "9 × 9 = {B}"), a="54; 81", calc=False),
        dict(prompt="Divide.", work=frs("18 ÷ 6 = {B}", "72 ÷ 9 = {B}"), a="3; 8", calc=False),
    ],
)
L["student_intro"] = "In this lesson we will link the 3, 6 and 9 times-tables. We double and treble the 3s."

L["guide_src"] = "Guide D · WRM Y4 · Autumn · Block 4 · Step 6 · The 3, 6 and 9 times-tables"
L["guide_url"] = "https://drive.google.com/file/d/1HpZn7yBpwHUChrQ_vUAdo9MrrlRAxvrB/view"
L["guide"] = guide(
    one="The 6s are double the 3s and the 9s are treble the 3s, so we derive 6 and 9 facts from the 3s: “Double ___ × 3 = ___ × 6.” “___ is a multiple of 3 and of 6.”",
    dnm="double (not halve) the 3s fact for the 6s; every multiple of 6 or 9 is a multiple of 3, not the reverse.",
    model="Stacked number tracks (3s over 6s over 9s); an array split 9 × 4 = 6 × 4 + 3 × 4.",
    avoid="Teaching each table on its own; column methods.",
    strands=["multiply by 10 (fluency)", "subtract (last week)", "money (last term)", "add (last month)"],
    checks=["5 × 3 = 15.", "Double 12 = 24.", "18 is a multiple of 3."],
    gate="if the 3 times-table is not fluent, stay there: recite the 3s and write the multiples first.",
    vocab=[("multiple", "a number in a times-table"), ("double", "2 times as many"), ("treble", "3 times as many")],
    words=["“What is the 3s fact? Double it. Treble it.”", "“Is ___ a multiple of 3? Of 6? Of 9?”", "“How can the × fact help you divide?”"],
    routine="Find the 3s fact, double it for 6, treble it for 9, say the division fact.",
    route=["Recall the 3s.", "Track below: double gives the 6s.", "Track again: treble gives the 9s.", "Say the stem.",
           "Array: 9 × 4 = 6 × 4 + 3 × 4.", "Turn × facts into ÷ facts.", "Then sort and reason about multiples."],
    ido_watch=["<b>Halves for the 6s:</b> “6 is more than 3. Is the answer bigger or smaller?”", "<b>Adds 6 + 3 (not the products):</b> “Find each part of the array.”"],
    talk="Partner A says a 3s fact. Partner B doubles it for 6. Partner A trebles it for 9.",
    wedo_watch=["<b>Circles 15 or 27:</b> “Count in 6s: 6, 12, 18, 24, 30.”", "<b>Says True:</b> “Is 9 in the 6s?”"],
    stuck="Give stacked tracks and a multiplication chart. Build the 3s fact with counters and copy it.",
    indep="Check every student's first ★ problem within 2 minutes. Multiplication charts and counters on the tables.",
    skip="Protect: double and treble the 3s (★) and division facts. Leave the word problem and Explain until secure.",
    exits=["54 and 81. Shows: doubles and trebles 9 × 3.", "3 and 8. Shows: divides with the related table."],
    show="Show 4 × 6 = 12. “What mistake is here? How do you know?”",
    stems="“Double ___ × 3 = ___ × 6.” “Treble ___ × 3 = ___ × 9.” “___ ÷ 6 = ___ because ___ × 6 = ___.”",
    support="Counters, stacked number tracks, a multiplication chart, a hundred square.",
)
finish_warm(L, WARM4, "Multiplication chart for box 1, base 10 for boxes 2 and 4, play money for box 3.")
L["learn_guide"] = gd(intro="In this part we learn 3 words: multiple, double and treble.",
                      point="6 is 2 threes, so 4 sixes is double 4 threes. 9 is 3 threes, so 4 nines is treble 4 threes.",
                      ell="Show 2 hands for double, 3 fingers for treble. Students echo the stem.",
                      student="“4 × 3 = 12. Double is 24, so 4 × 6 = 24. Treble is 36, so 4 × 9 = 36.”",
                      tier2="Build 4 groups of 3 counters; copy them once (6s), then twice (9s).",
                      watch="Students who halve. Response: “The 6s are bigger than the 3s.”")

_NOTES = {
    "prereq": [
        N("In this problem we recall a 3s fact.", "5 × 3 = 15.", ["Count in 3s."], "Frame: “5 × 3 = 15.”", "Chart.", "Writing 8. Response: “5 groups of 3.”",
          stuck="Gate: if the 3s are not fluent, recite them first.", tools=[MC_T(3)]),
        N("In this problem we double.", "12 + 12 = 24.", ["Add 12 to itself."], "Frame: “Double 12 is 24.”", "Base 10.", "Writing 14. Response: “Double means 2 times.”",
          tools=[EQG_T(2, 12)]),
        N("In this problem we spot a multiple.", "3, 6, 9, 12, 15, 18: yes.", ["Count in 3s to 18."], "Frame: “18 is a multiple of 3.”", "Hundred square.",
          "Saying no. Response: “Count in 3s.”", tools=[HUND_T(3)]),
    ],
    "ido": [
        N("In this problem we read stacked tracks.", "Each 6s box is double the 3s box above; each 9s box is treble.", ["4 × 3 = 12.", "Double: 24.", "Treble: 36."],
          "Frame: “Double 12 is 24. Treble 12 is 36.”", "Counters: copy the 3s.", "Writing 4 × 6 = 6. Response: “Double the answer, not the 4.”",
          say="“What do you notice down each column?”", tools=[MC_T(6)]),
        N("In this problem we split an array.", "9 columns = 6 + 3, so 9 × 4 = 6 × 4 + 3 × 4 = 24 + 12 = 36.", ["Red: 24.", "Blue: 12.", "Add: 36."],
          "Frame: “9 × 4 = 6 × 4 + 3 × 4.”", "Counters, a ruler to split.", "Adding 6 + 3. Response: “Find each part's total.”", tools=[ARR_T(4, 9)]),
    ],
    "wedo": [
        N("In this problem we complete a table.", "15, double 30, treble 45.", ["Double 15.", "Treble 15."], "Partners: double, treble.", "Counters.",
          "Writing 45 for × 6. Response: “Double is 2 times.”", tools=[MC_T(9)]),
        N("In this problem we divide.", "8 × 6 = 48, so 48 ÷ 6 = 8.", ["8 × 3 = 24, double 48.", "48 ÷ 6 = 8."], "Frame: “48 ÷ 6 = 8 because 8 × 6 = 48.”",
          "Chart.", "Writing 6. Response: “How many 6s make 48?”", tools=[MC_T(6)]),
        N("In this problem we find multiples of 6.", "12 and 24 are in the 6s. 15 and 27 are only in the 3s.", ["Count in 6s.", "Circle."], "Frame: “___ is a multiple of 6.”",
          "Hundred square.", "Circling 15. Response: “Count in 6s.”", tools=[HUND_T(6)]),
        N("In this problem we check a claim.", "9 is in the 3s but not the 6s. False.", ["Find a 3s number not in the 6s."], "Frame: “It is false because ___.”",
          "Stacked tracks.", "Saying True. Response: “Is 9 in the 6s?”", tools=[HUND_T(3)]),
    ],
    "youdo": [
        N("In this problem we double and treble.", "12; 18.", ["Double 6.", "Treble 6."], "Frame: “Double 6 is 12.”", "Counters.", "Writing 3. Response: “Double, not halve.”",
          tell="“Double, then treble.”", tools=[MC_T(6)]),
        N("In this problem we multiply.", "7 × 3 = 21, double 42. 3 × 3 = 9, treble 27.", ["3s fact.", "Double or treble."], "Frame: “___ × 6 = ___.”", "Chart.",
          "Writing 21. Response: “Double it.”", tell="“Start with the 3s.”", tools=[MC_T(6)]),
        N("In this problem we complete a table.", "30, 60, 90.", ["Double 30.", "Treble 30."], "Frame: “Treble 30 is 90.”", "Tens rods.", "Writing 70. Response: “3 groups of 30.”",
          tell="“Double, then treble.”", tools=[MC_T(9)]),
        N("In this problem we divide.", "6 × 6 = 36, so 36 ÷ 6 = 6. 7 × 9 = 63, so 63 ÷ 9 = 7.", ["Think the × fact.", "How many 6s make 36? How many 9s make 63?"], "Frame: “___ ÷ 6 = ___.”", "Chart.", "Writing 7 for 36 ÷ 6. Response: “7 × 6 is 42.”",
          tell="“Use the × fact.”", tools=[MC_T(6)]),
        N("In this problem we choose a double.", "6 × 6 is double 6 × 3.", ["Keep 6.", "Double 3: 6."], "Frame: “6 × 6 is double 6 × 3.”", "Arrays.",
          "Circling 12 × 6. Response: “Double only 1 number.”", tell="“Double 1 number.”", tools=[ARR_T(6, 6)]),
        N("In this problem we check facts.", "36 True; 4 × 9 = 36 False; 27 True.", ["Check each."], "Frame: “This is false because ___.”", "Chart.",
          "Circling True for 32. Response: “Treble 12.”", tell="“Check each line.”", tools=[MC_T(9)]),
        N("In this problem we solve a 2-step problem.", "7 × 6 = 42; 42 − 12 = 30 left.", ["Multiply.", "Subtract."], "Pre-teach “boxes of”, “gives away”.",
          "Bar model: 7 parts of 6.", "Stopping at 42. Response: “She gave some away.”", tell="“2 steps.”", reveals="× 6 in context. Skip if overloaded.",
          tools=[EQG_T(7, 6)]),
        N("In this problem we explain Esraa's mistake.", "The 6s are double the 3s: double 24 is 48. Esraa halved.", ["3 × 8 = 24.", "Double: 48."],
          "Frame: “6 × 8 is double 24, so it is 48.”", "Counters.", "Agreeing. Response: “Is 6 × 8 smaller than 3 × 8?”", tell="“Double, not halve.”",
          reveals="Explains the double link. Skip if overloaded.", tools=[MC_T(6)]),
    ],
    "exit": [
        N("In this problem we double and treble 27.", "6 is 2 threes, so 9 × 6 is double 27 = 54. 9 is 3 threes, so 9 × 9 is treble 27 = 81.",
          ["Start with 9 × 3 = 27.", "Double 27: 54.", "Treble 27: 81."], "Read aloud.", "Read aloud; no prompting.", "Writing 30 or 36 (adds 3 or 9). Note it.",
          reveals="Derives 6s and 9s from 3s.", tools=[MC_T(6), MC_T(9)]),
        N("In this problem we divide.", "÷ undoes ×: 3 × 6 = 18, so 18 ÷ 6 = 3. 8 × 9 = 72, so 72 ÷ 9 = 8.", ["Think the × fact.", "How many 6s make 18? How many 9s make 72?", "Write 3 and 8."],
          "Read aloud.", "Read aloud.", "Writing 12 (18 − 6). Note it.", reveals="Division with the related table.", tools=[MC_T(6), MC_T(9)]),
    ],
}

# Visual / concrete support card for every problem (27 Nov), in the order of the lists above.
_DT = lambda n, ideas: S([f"Make {n} groups of 3 counters: {n * 3}.", f"Make the same again beside it: {n} groups of 6 = {n * 6}.", f"Make it a third time: {n} groups of 9 = {n * 9}."],
                         ["Draw the 3s, 6s and 9s tracks.", f"Find column {n}.", f"Read down: {n * 3}, {n * 6}, {n * 9}."],
                         f"“6 is 2 threes and 9 is 3 threes. So {n} × 6 is double {n} × 3 and {n} × 9 is treble.”", ideas, [EQG_T(n, 3), MC_T(6)])
_DV = lambda t, d, ideas: S([f"Take {t} counters.", f"Make groups of {d}.", f"Count the groups: {t // d}."],
                            [f"Use the multiplication chart: go down the {d}s column to {t}.", f"Read the row: {t // d}."],
                            f"“÷ undoes ×. {t // d} × {d} = {t}, so {t} ÷ {d} = {t // d}.”", ideas, [MC_T(d), EQG_T(t // d, d)])
_SUP = {
    "prereq": [
        S(["Make 5 groups of 3 counters.", "Count in 3s: 15."], ["Draw 5 rows of 3 dots."], "“5 × 3 is 5 groups of 3.”", "Count in 3s on fingers.", [EQG_T(5, 3)]),
        S(["Make 12 with 1 ten and 2 ones. Make it again.", "Put them together: 24."], ["Draw a bar with 2 parts of 12."], "“Double means 2 times as many.”", "Double 10, double 2, add.",
          [EQG_T(2, 12)]),
        S(["Take 18 counters.", "Make groups of 3: 6 groups, none left."], ["Shade the 3s on a hundred square.", "Is 18 shaded?"], "“A multiple of 3 makes groups of 3 with none left.”",
          "Count in 3s to 18.", [HUND_T(3)]),
    ],
    "ido": [
        _DT(4, "Build 4 groups of 3 first."),
        S(["Make an array: 4 rows of 9 counters.", "Put a ruler after 6 columns.", "Count each part: 24 and 12. Add: 36."], ["Draw 4 rows of 9 dots.", "Draw a line after 6 columns.", "Write 6 × 4 and 3 × 4."],
          "“9 is 6 and 3. So 9 × 4 is 6 × 4 and 3 × 4.”", "Find 3 × 4 = 12 first.", [ARR_T(4, 9)]),
    ],
    "wedo": [
        _DT(5, "Count in 5s on the table: 15, 30, 45."),
        _DV(48, 6, "Find 8 × 3 = 24 and double it first."),
        S(["Take 12, 15, 24 and 27 counters.", "Make groups of 6 with each.", "None left over: a multiple of 6."], ["Shade the 6s on a hundred square.", "Circle the shaded numbers."],
          "“Multiples of 6 are in the 6s count: 6, 12, 18, 24, 30.”", "15 and 27 are odd: multiples of 6 are always even.", [HUND_T(6)]),
        S(["Take 9 counters.", "Make groups of 3: yes. Make groups of 6: 3 left over."], ["Shade the 3s and circle the 6s on a hundred square.", "Find a 3s number that is not a 6s number."],
          "“Every 6s number is a 3s number, but not every 3s number is a 6s number.”", "Look at 9: it is in the 3s, not the 6s.", [HUND_T(3), HUND_T(6)]),
    ],
    "youdo": [
        _DT(2, "Start from 2 × 3 = 6."),
        S(["Make 7 groups of 3: 21. Double: 42.", "Make 3 groups of 3: 9. Treble: 27."], ["Use the 3s, 6s and 9s tracks.", "Find each column."], "“Start with the 3s, then double or treble.”",
          "Do 7 × 3 first.", [MC_T(6), MC_T(9)]),
        _DT(10, "10 × 3 = 30: count in tens."),
        _DV(36, 6, "Then do 63 ÷ 9 the same way: 7."),
        S(["Make an array of 6 rows of 3.", "Make it again beside it: 6 rows of 6."], ["Draw 6 × 3 and 6 × 6 arrays side by side."], "“Double 1 number: 6 × 3 doubled is 6 × 6.”",
          "Cross out the choices that change both numbers.", [ARR_T(6, 3), ARR_T(6, 6)]),
        S(["Build each fact with counters.", "Count: 36, 36 (not 32), 27 = 3 × 9."], ["Use the multiplication chart for each line."], "“Check each line with a fact you know.”",
          "4 × 9 is treble 4 × 3 = 12: 36.", [MC_T(9)]),
        S(["Make 7 cups of 6 counters: 42.", "Take away 12.", "Count: 30."], ["Draw a bar with 7 parts of 6: 42.", "Cross out 12. Write 30."], "“2 steps: multiply, then subtract.”",
          "Do step 1 and check it before step 2.", [EQG_T(7, 6), {"k": "barmodel", "mode": "partwhole", "whole": 42, "parts": [12, "?"], "answer": 30}]),
        S(["Make 8 groups of 3: 24.", "Make 8 more groups of 3 beside it: 48.", "That is 8 groups of 6."], ["Draw 8 rows of 3 dots.", "Draw the same again beside them."],
          "“6 is double 3, so 6 × 8 is double 24, not half.”", "Ask: “Is 6 × 8 bigger or smaller than 3 × 8?”", [ARR_T(8, 6)]),
    ],
    "exit": [
        dict(_DT(9, "Exit ticket: support only after the student tries alone.")),
        S(["Take 18 counters: make groups of 6 (3 groups).", "Take 72 counters: make groups of 9 (8 groups)."], ["Use the chart: 6s column to 18, 9s column to 72."],
          "“÷ undoes ×.”", "Exit ticket: support only after the student tries alone.", [MC_T(6), MC_T(9)]),
    ],
}
for _sec, _ss in _SUP.items():
    assert len(_ss) == len(_NOTES[_sec]), _sec
    for _n, _s in zip(_NOTES[_sec], _ss):
        _n["support"] = _s
attach(L, _NOTES)

# Warm-up teacher wording, tools and support for each of the 4 boxes (27 Nov).
L["warm4_guides"] = [
    gd(intro="In this box we multiply by 10.", steps=["Read 7 × 10.", "7 groups of 10: 7 tens.", "Write 70."],
       point="7 × 10 is 7 tens: the 7 moves to the tens place.", ell="Frame: “7 × 10 = ___.”", tier2="Give 7 ten rods.",
       watch="Writing 17 (7 + 10). Response: “7 groups of 10.”", tools=[{"k": "bundles", "tens": 7, "ones": 0}, MC_T(10)],
       support=S(["Count 7 ten rods: 10, 20 ... 70."], ["Draw 7 rods.", "Count in 10s."], "“7 tens is 70.”", "Count in 10s on fingers.", [{"k": "bundles", "tens": 7, "ones": 0}])),
    gd(intro="In this box we subtract.", steps=["Write 62 − 28 in columns.", "Ones: 2 − 8? Exchange 1 ten for 10 ones.", "12 − 8 = 4.", "5 tens − 2 tens = 3 tens: 34."],
       point="We exchange 1 ten for 10 ones when there are not enough ones.", ell="Frame: “62 − 28 = ___.”", tier2="Give base 10 blocks to make 62.",
       watch="Writing 46 (8 − 2 in the ones). Response: “Top number first: 2 − 8. Exchange.”", tools=[{"k": "column", "op": "-", "a": 62, "b": 28}],
       support=S(["Make 62 with 6 tens and 2 ones.", "Exchange 1 ten for 10 ones.", "Take away 2 tens and 8 ones: 34."], ["Draw a number line.", "Jump back 20 to 42, then 8 to 34."],
                 "“Not enough ones: exchange a ten.”", "Try 62 − 20 first.", [NL_T(30, 65, 5)])),
    gd(intro="In this box we count money.", steps=["Count the note: QR 1.", "Count the coins: 25 dh and 10 dh = 35 dh.", "Write QR 1 and 35 dh."],
       point="Count the riyals first, then the dirhams.", ell="Frame: “There is QR ___ and ___ dh.”", tier2="Give play money.",
       watch="Writing QR 36 (adds the note as 1). Response: “QR 1 is a note. The coins are dirhams.”", tools=[{"k": "coins", "bills": [1], "coins": [25, 10], "grade": "Grade 2"}],
       support=S(["Put out a QR 1 note, a 25 dh coin and a 10 dh coin.", "Count the coins: 25, 35."], ["Draw the note and coins.", "Write QR 1 and 35 dh."],
                 "“Riyals first, then dirhams.”", "Count the coins only first.", [{"k": "coins", "bills": [1], "coins": [25, 10], "grade": "Grade 2"}])),
    gd(intro="In this box we add.", steps=["Read 45 + 30.", "Add the tens: 4 tens + 3 tens = 7 tens.", "Keep the 5 ones: 75."],
       point="Adding tens changes only the tens digit.", ell="Frame: “45 + 30 = ___.”", tier2="Give base 10 blocks.",
       watch="Writing 48 (adds 3 ones). Response: “30 is 3 tens.”", tools=[NL_T(40, 80, 5)],
       support=S(["Make 45 with base 10.", "Add 3 ten rods.", "Count: 75."], ["Draw a number line.", "Jump 10, 10, 10 from 45."], "“30 is 3 tens.”", "Count on in 10s: 55, 65, 75.",
                 [{"k": "bundles", "tens": 4, "ones": 5}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g

# ---------- best tools (G3 best-tools wave, 27 Nov; handoff/team/BESTTOOLS.md) ----------
# Each problem's 2-3 best tools, best first, pre-loaded with its own numbers (rank 1 = the model that shows the
# problem's structure; planned tools show as coming soon, at least one built tool in every row), then the Visual /
# concrete support card's (concrete_tool, visual_tool). Called last, after any no_slash / post-processing.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "base10", "a": 70, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 7, "ones": 0}, {"k": "countingstick", "step": 10}],
        [{"k": "base10", "a": 62, "b": 28, "op": "-", "cols": ["T", "O"]}, {"k": "column", "op": "-", "a": 62, "b": 28}, {"k": "numberline", "from": 30, "to": 65, "step": 5}],
        [{"k": "coins", "bills": [1], "coins": [25, 10], "grade": "Grade 2"}, {"k": "numberline", "from": 0, "to": 140, "step": 10, "labels": "ends", "jumps": [[0, 100, "+100"], [100, 125, "+25"], [125, 135, "+10"]], "label": "dh"}, {"k": "doublenumberline", "top": {"from": 0, "to": 2, "step": 1, "label": "QR"}, "bottom": {"from": 0, "to": 200, "step": 100, "label": "dh"}, "pairs": [["QR 1 and 35 dh", "?"]], "answers": [135]}],
        [{"k": "numberline", "from": 40, "to": 80, "step": 5}, {"k": "base10", "a": 45, "op": "show", "cols": ["T", "O"]}, {"k": "countingstick", "step": 5}],
    ],
    "prereq": [
        [{"k": "array", "rows": 5, "cols": 3, "showTotal": True}, {"k": "countingstick", "step": 3}, {"k": "multchart", "col": 3}],
        [{"k": "equalgroups", "groups": 2, "each": 12, "total": 24}, {"k": "array", "rows": 2, "cols": 12, "showTotal": True}, {"k": "countingstick", "step": 12}],
        [{"k": "countingstick", "step": 3}, {"k": "hundred", "multiples": 3}],
    ],
    "ido": [
        [{"k": "array", "rows": 4, "cols": 3, "showTotal": True}, {"k": "countingstick", "step": 6}, {"k": "multchart", "col": 6}],
        [{"k": "array", "rows": 4, "cols": 9, "showTotal": True}, {"k": "countingstick", "step": 9, "ask": [4]}, {"k": "multchart", "col": 9, "hit": [4, 9]}],
    ],
    "wedo": [
        [{"k": "array", "rows": 5, "cols": 3, "showTotal": True}, {"k": "countingstick", "step": 9}, {"k": "multchart", "col": 9}],
        [{"k": "array", "rows": 8, "cols": 6, "showTotal": True}, {"k": "countingstick", "step": 6}, {"k": "multchart", "col": 6}],
        [{"k": "countingstick", "step": 6}, {"k": "hundred", "multiples": 6}],
        [{"k": "countingstick", "step": 3}, {"k": "hundred", "multiples": 3}],
    ],
    "youdo": [
        [{"k": "array", "rows": 2, "cols": 3, "showTotal": True}, {"k": "countingstick", "step": 6}, {"k": "multchart", "col": 6}],
        [{"k": "countingstick", "step": 6}, {"k": "multchart", "col": 6}, {"k": "hundred", "end": 100, "multiples": 6}],
        [{"k": "array", "rows": 10, "cols": 3, "showTotal": True}, {"k": "countingstick", "step": 9}, {"k": "multchart", "col": 9}],
        [{"k": "array", "rows": 6, "cols": 6, "showTotal": True}, {"k": "countingstick", "step": 6}, {"k": "multchart", "col": 6}],
        [{"k": "array", "rows": 6, "cols": 6, "showTotal": True}, {"k": "countingstick", "step": 6, "ask": [6]}, {"k": "multchart", "col": 6, "hit": [6, 6]}],
        [{"k": "countingstick", "step": 9}, {"k": "multchart", "col": 9}, {"k": "hundred", "end": 100, "multiples": 9}],
        [{"k": "barmodel", "mode": "partwhole", "whole": 42, "parts": [12, "?"], "answer": 30}, {"k": "barbuilder", "story": "Muffins come in boxes of 6. Mona buys 7 boxes. She gives away 12 muffins. How many are left?", "target": {"mode": "partwhole", "whole": 42, "parts": [12, "?"], "answer": 30}}, {"k": "array", "rows": 7, "cols": 6, "showTotal": True}],
        [{"k": "array", "rows": 8, "cols": 6, "showTotal": True}, {"k": "countingstick", "step": 6}, {"k": "multchart", "col": 6}],
    ],
    "exit": [
        [{"k": "array", "rows": 9, "cols": 3, "showTotal": True}, {"k": "countingstick", "step": 6}, {"k": "multchart", "col": 6}],
        [{"k": "countingstick", "step": 6}, {"k": "multchart", "col": 6}, {"k": "hundred", "end": 100, "multiples": 6}],
    ],
})
set_support_tools(L, {
    "warm": [
        ({"k": "base10", "a": 70, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 7, "ones": 0}),
        ({"k": "numberline", "from": 30, "to": 65, "step": 5}, {"k": "numberline", "from": 30, "to": 65, "step": 5}),
        ({"k": "coins", "bills": [1], "coins": [25, 10], "grade": "Grade 2"}, {"k": "numberline", "from": 0, "to": 140, "step": 10, "labels": "ends", "jumps": [[0, 100, "+100"], [100, 125, "+25"], [125, 135, "+10"]], "label": "dh"}),
        ({"k": "base10", "a": 45, "op": "show", "cols": ["T", "O"]}, {"k": "numberline", "from": 40, "to": 80, "step": 5}),
    ],
    "prereq": [
        ({"k": "equalgroups", "groups": 5, "each": 3, "total": 15}, {"k": "array", "rows": 5, "cols": 3, "showTotal": True}),
        ({"k": "equalgroups", "groups": 2, "each": 12, "total": 24}, {"k": "barmodel", "mode": "group", "total": 24, "groups": 2, "each": 12}),
        ({"k": "hundred", "multiples": 3}, {"k": "countingstick", "step": 3}),
    ],
    "ido": [
        ({"k": "equalgroups", "groups": 4, "each": 3, "total": 12}, {"k": "array", "rows": 4, "cols": 3, "showTotal": True}),
        ({"k": "array", "rows": 4, "cols": 9, "showTotal": True}, {"k": "array", "rows": 4, "cols": 9, "showTotal": True}),
    ],
    "wedo": [
        ({"k": "equalgroups", "groups": 5, "each": 3, "total": 15}, {"k": "array", "rows": 5, "cols": 3, "showTotal": True}),
        ({"k": "equalgroups", "groups": 8, "each": 6, "total": 48}, {"k": "array", "rows": 8, "cols": 6, "showTotal": True}),
        ({"k": "hundred", "multiples": 6}, {"k": "countingstick", "step": 6}),
        ({"k": "hundred", "multiples": 3}, {"k": "countingstick", "step": 3}),
    ],
    "youdo": [
        ({"k": "equalgroups", "groups": 2, "each": 3, "total": 6}, {"k": "array", "rows": 2, "cols": 3, "showTotal": True}),
        ({"k": "multchart", "col": 6}, {"k": "countingstick", "step": 6}),
        ({"k": "equalgroups", "groups": 10, "each": 3, "total": 30}, {"k": "array", "rows": 10, "cols": 3, "showTotal": True}),
        ({"k": "equalgroups", "groups": 6, "each": 6, "total": 36}, {"k": "array", "rows": 6, "cols": 6, "showTotal": True}),
        ({"k": "array", "rows": 6, "cols": 6, "showTotal": True}, {"k": "array", "rows": 6, "cols": 6, "showTotal": True}),
        ({"k": "multchart", "col": 9}, {"k": "countingstick", "step": 9}),
        ({"k": "equalgroups", "groups": 7, "each": 6, "total": 42}, {"k": "barmodel", "mode": "partwhole", "whole": 42, "parts": [12, "?"], "answer": 30}),
        ({"k": "equalgroups", "groups": 8, "each": 6, "total": "?", "answer": 48}, {"k": "array", "rows": 8, "cols": 6, "showTotal": True}),
    ],
    "exit": [
        ({"k": "equalgroups", "groups": 9, "each": 3, "total": 27}, {"k": "array", "rows": 9, "cols": 3, "showTotal": True}),
        ({"k": "multchart", "col": 6}, {"k": "countingstick", "step": 6}),
    ],
})
