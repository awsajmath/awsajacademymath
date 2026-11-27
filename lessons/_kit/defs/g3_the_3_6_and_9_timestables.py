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
TRIO = lambda n, a3, a6, a9: table([f"{n} × 3", f"{n} × 6", f"{n} × 9"], [[a3, a6, a9]], cw=[170, 170, 170])

WARM4 = [
    calc("7 × 10 =", "70", "Multiply by 10", "fluency"),
    calc("8 × 9 =", "72", "9 times-table", "last week"),
    Wm(wq("Find the total.", coins_svg([100, 25, 10], grade="Grade 3"), "QR {B} and {B} dh"), "QR 1 and 35 dh", "Find the total: QR 1, 25 dh and 10 dh. QR ___ and ___ dh", "Money", "last term"),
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
        dict(wide=True, prompt="Split the array. 9 = 6 + 3.", work=vis(sarr(4, 6, 3, r=14, gap=8)) + frs("6 × 4 = {B}" + SP + "3 × 4 = {B}", "9 × 4 = 24 + 12 = {B}"),
             a="24; 12; 36", notes="4 rows of 9. The red part is 4 rows of 6: 24. The blue part is 4 rows of 3: 12. Together 36."),
    ],
    wedo=[
        dict(prompt="Complete the table.", svg=TRIO(5, "15", "?", "?"), work=fr("5 × 6 = {B}" + SP + "5 × 9 = {B}"), a="30; 45"),
        dict(prompt="Divide. Use the 6s.", work=frs("8 × 6 = {B}", "48 ÷ 6 = {B}"), a="48; 8"),
        dict(prompt="Circle all the multiples of 6.", work=mc(["12", "15", "24", "27"]), a="a) 12 and c) 24"),
        dict(prompt="Tiny says: “All multiples of 3 are multiples of 6.” Circle True or False.", work=TF,
             a="False. 9 is a multiple of 3 but not of 6."),
    ],
    youdo=[
        dict(stars=1, prompt="Use 2 × 3 = 6.", work=fr("2 × 6 = {B}" + SP + "2 × 9 = {B}"), a="12; 18"),
        dict(stars=1, prompt="Find the answers.", work=frs("7 × 6 = {B}", "3 × 9 = {B}"), a="42; 27"),
        dict(stars=1, prompt="Complete the table.", svg=TRIO(10, "30", "?", "?"), work=fr("10 × 6 = {B}" + SP + "10 × 9 = {B}"), a="60; 90"),
        dict(stars=2, prompt="Divide.", work=frs("36 ÷ 6 = {B}", "54 ÷ 9 = {B}"), a="6; 6"),
        dict(stars=2, prompt="Which fact is double 6 × 3? Circle.", work=mc(["6 × 9", "6 × 6", "12 × 6", "3 × 3"]), a="b) 6 × 6"),
        dict(stars=2, prompt="Circle True or False.", work=tf_rows("6 × 6 = 36", "4 × 9 = 32", "27 is a multiple of 3 and 9"),
             a="True; False (36); True"),
        dict(stars=3, prompt="Muffins come in boxes of 6. Mona buys 7 boxes. She gives away 12 muffins. How many are left?",
             work=frs("7 × 6 = {B}", "{B} − 12 = {B} muffins"), a="42; 42 − 12 = 30 muffins", multistep=True),
        dict(stars=3, prompt="Tiny says: “3 × 8 = 24, so 6 × 8 = 12.” Explain why Tiny is wrong.", work=fr("6 × 8 = double 24 = {B}"),
             a="48. The 6s are double the 3s, so double 24, not half.", multistep=True),
    ],
    exit=[
        dict(wide=True, prompt="Use 6 × 3 = 18.", work=fr(SP.join(["6 × 6 = {B}", "6 × 9 = {B}"])), a="36; 54"),
        dict(wide=True, prompt="Divide.", work=fr("42 ÷ 6 = {B}" + SP + "27 ÷ 9 = {B}"), a="7; 3"),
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
    strands=["multiply by 10 (fluency)", "9 times-table (last week)", "money (last term)", "add (last month)"],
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
    exits=["36 and 54. Shows: doubles and trebles.", "7 and 3. Shows: divides with the related table."],
    show="Show 4 × 6 = 12. “What mistake is here? How do you know?”",
    stems="“Double ___ × 3 = ___ × 6.” “Treble ___ × 3 = ___ × 9.” “___ ÷ 6 = ___ because ___ × 6 = ___.”",
    support="Counters, stacked number tracks, a multiplication chart, a hundred square.",
)
finish_warm(L, WARM4, "Multiplication chart for boxes 1 and 2, coins for box 3, base 10 for box 4.")
L["learn_guide"] = gd(intro="In this part we learn 3 words: multiple, double and treble.",
                      point="6 is 2 threes, so 4 sixes is double 4 threes. 9 is 3 threes, so 4 nines is treble 4 threes.",
                      ell="Show 2 hands for double, 3 fingers for treble. Students echo the stem.",
                      student="“4 × 3 = 12. Double is 24, so 4 × 6 = 24. Treble is 36, so 4 × 9 = 36.”",
                      tier2="Build 4 groups of 3 counters; copy them once (6s), then twice (9s).",
                      watch="Students who halve. Response: “The 6s are bigger than the 3s.”")

attach(L, {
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
        N("In this problem we test a claim.", "9 is in the 3s but not the 6s. False.", ["Find a 3s number not in the 6s."], "Frame: “It is false because ___.”",
          "Stacked tracks.", "Saying True. Response: “Is 9 in the 6s?”", tools=[HUND_T(3)]),
    ],
    "youdo": [
        N("In this problem we double and treble.", "12; 18.", ["Double 6.", "Treble 6."], "Frame: “Double 6 is 12.”", "Counters.", "Writing 3. Response: “Double, not halve.”",
          tell="“Double, then treble.”", tools=[MC_T(6)]),
        N("In this problem we multiply.", "7 × 3 = 21, double 42. 3 × 3 = 9, treble 27.", ["3s fact.", "Double or treble."], "Frame: “___ × 6 = ___.”", "Chart.",
          "Writing 21. Response: “Double it.”", tell="“Start with the 3s.”", tools=[MC_T(6)]),
        N("In this problem we complete a table.", "30, 60, 90.", ["Double 30.", "Treble 30."], "Frame: “Treble 30 is 90.”", "Tens rods.", "Writing 70. Response: “3 lots of 30.”",
          tell="“Double, then treble.”", tools=[MC_T(9)]),
        N("In this problem we divide.", "6 × 6 = 36; 6 × 9 = 54.", ["Think × fact."], "Frame: “___ ÷ 6 = ___.”", "Chart.", "Writing 7. Response: “7 × 6 is 42.”",
          tell="“Use the × fact.”", tools=[MC_T(6)]),
        N("In this problem we choose a double.", "6 × 6 is double 6 × 3.", ["Keep 6.", "Double 3: 6."], "Frame: “6 × 6 is double 6 × 3.”", "Arrays.",
          "Circling 12 × 6. Response: “Double only 1 number.”", tell="“Double 1 number.”", tools=[ARR_T(6, 6)]),
        N("In this problem we check facts.", "36 True; 4 × 9 = 36 False; 27 True.", ["Check each."], "Frame: “This is false because ___.”", "Chart.",
          "Circling True for 32. Response: “Treble 12.”", tell="“Check each line.”", tools=[MC_T(9)]),
        N("In this problem we solve a 2-step problem.", "7 × 6 = 42; 42 − 12 = 30 left.", ["Multiply.", "Subtract."], "Pre-teach “boxes of”, “gives away”.",
          "Bar model: 7 parts of 6.", "Stopping at 42. Response: “She gave some away.”", tell="“2 steps.”", reveals="× 6 in context. Skip if overloaded.",
          tools=[EQG_T(7, 6)]),
        N("In this problem we explain Tiny's mistake.", "The 6s are double the 3s: double 24 is 48. Tiny halved.", ["3 × 8 = 24.", "Double: 48."],
          "Frame: “6 × 8 is double 24, so it is 48.”", "Counters.", "Agreeing. Response: “Is 6 × 8 smaller than 3 × 8?”", tell="“Double, not halve.”",
          reveals="Explains the double link. Skip if overloaded.", tools=[MC_T(6)]),
    ],
    "exit": [
        N("In this problem we double and treble 18.", "36; 54.", ["Double; treble."], "Read aloud.", "Read aloud; no prompting.", "Writing 9. Note it.",
          reveals="Derives 6s and 9s from 3s."),
        N("In this problem we divide.", "7; 3.", ["Use × facts."], "Read aloud.", "Read aloud.", "Writing 6. Note it.", reveals="Division with the related table."),
    ],
})
