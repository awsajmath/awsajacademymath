"""Grade 3 · 7 times-table and division facts (G3 W03).
Sources: WRM Y4 Autumn Block 4 (Multiplication and division A) Step 8 and its Guide D teaching guide (Curriculum Hub).
Every 7 fact gives a whole fact family (7 × 8 = 56, 8 × 7 = 56, 56 ÷ 7 = 8, 56 ÷ 8 = 7); division uses the inverse
("56 ÷ 7: think 7 × what = 56"). Count on and back in 7s to fill a track. Scale by 10 (7 × 3 = 21, so 70 × 3 = 210).
Derive bigger facts: 7 × 12 = 7 × 10 + 7 × 2.
CCSS test type added (gaps_by_lesson, OA Q9): related-fact pairs, "11 × ___ = 33 and 18 ÷ ___ = 9" (unknown factor).
Test formats practised: "circle all", True / False, missing numbers, a 2-step word problem with its own working grid,
"Explain". Year build yb75."""
from defs._yb75 import (N, attach, finish_warm, guide, gd, big, fr, frs, TF, wq, Wm, calc, mc, tf_rows, vis, arr, sarr, mtrack,
                        num_cards, MC_T, ARR_T, EQG_T, NL_T, BAR_T)

SP = "&nbsp;&nbsp;&nbsp;"

WARM4 = [
    calc("7 × 5 =", "35", "Multiply by 7", "last week"),
    calc("9 × 6 =", "54", "6 and 9 times-tables", "last week"),
    calc("8 × 10 =", "80", "Multiply by 10", "fluency"),
    calc("63 + 28 =", "91", "Add", "last month"),
]

L = dict(
    id="G3_7_times_table_and_division_facts", warm_h=30, check_h=46,
    tools=["multchart", "array", "numberline", "pvchart"],
    grade="Grade 3",
    title="7 times-table and division facts",
    ican="I can use 7 times-table facts and their fact families.",
    ccss="3.OA.B.6, 3.OA.C.7",
    wrm="WRM Year 4 · Autumn Block 4 · Step 8",
    prereq=[
        calc("6 × 7 =", "42", "Multiply by 7", "check"),
        dict(q=wq("4 × 7 = 28. Find 28 ÷ 7.", None, "28 ÷ 7 = {B}"), a="4", slide="4 × 7 = 28, so 28 ÷ 7 = ___"),
        calc("28 × 10 =", "280", "Multiply by 10", "check"),
    ],
    intro=dict(
        vocab=[("fact family", "facts that use the same 3 numbers"), ("inverse", "the operation that undoes it: ÷ undoes ×"),
               ("multiple", "a number in the 7s: 7, 14, 21")],
        svg=num_cards(["7", "8", "56"], w=120),
        rule="7 × 8 = 56, 8 × 7 = 56, 56 ÷ 7 = 8, 56 ÷ 8 = 7. One fact gives 4 facts.",
        stem="If I know ___ × 7 = ___, then I also know ___.",
    ),
    ido=[
        dict(wide=True, prompt="Write the fact family for 8 rows of 7.", work=vis(arr(8, 7, r=12, gap=6)) + frs("8 × 7 = {B}" + SP + "7 × 8 = {B}", "56 ÷ 7 = {B}" + SP + "56 ÷ 8 = {B}"), a="56; 56; 8; 7",
             notes="8 rows of 7 is 56. The columns: 7 columns of 8 is 56. Share 56 into 7 columns: 8 in each. Into 8 rows: 7 in each."),
        dict(prompt="Use 7 × 3 = 21. Make it 10 times bigger.", work=frs("70 × 3 = {B}", "210 ÷ 7 = {B}"), a="210; 30",
             notes="21 ones becomes 21 tens: 210. 210 ÷ 7: 21 tens ÷ 7 = 3 tens = 30."),
    ],
    wedo=[
        dict(wide=True, prompt="Count on and back in 7s. Write the missing multiples.", svg=mtrack([None, 21, 28, None, 42, None], cell=88), a="14; 35; 49"),
        dict(prompt="Find 7 × 12. Split 12 into 10 + 2.", work=frs("7 × 10 = {B}" + SP + "7 × 2 = {B}", "7 × 12 = {B}"), a="70; 14; 84"),
        dict(prompt="Fill in each blank.", work=frs("11 × {B} = 33", "18 ÷ {B} = 9"), a="3; 2"),
        dict(prompt="Circle all the multiples of 7.", work=mc(["21", "27", "49", "63"]), a="a) 21, c) 49 and d) 63"),
    ],
    youdo=[
        dict(stars=1, prompt="Find the answers.", work=frs("3 × 7 = {B}", "9 × 7 = {B}"), a="21; 63"),
        dict(stars=1, prompt="Write the fact family.", svg=num_cards(["7", "5", "35"], w=110),
             work=frs("5 × 7 = {B}" + SP + "7 × {B} = 35", "35 ÷ 7 = {B}" + SP + "35 ÷ {B} = 7"), a="35; 5; 5; 5"),
        dict(stars=1, prompt="Divide by 7.", work=frs("14 ÷ 7 = {B}", "63 ÷ 7 = {B}"), a="2; 9"),
        dict(stars=2, prompt="Fill in each blank.", work=frs("7 × {B} = 42", "48 ÷ {B} = 8", "{B} × 4 = 28"), a="6; 6; 7"),
        dict(stars=2, prompt="Use 7 × 4 = 28.", work=frs("70 × 4 = {B}", "280 ÷ 7 = {B}"), a="280; 40"),
        dict(stars=2, prompt="Circle True or False.", work=tf_rows("7 × 7 = 49", "56 ÷ 7 = 7", "8 × 7 = 7 × 8"), a="True; False (8); True"),
        dict(stars=3, prompt="Pencils come in packs of 7. A class has 8 packs. 6 pencils break. How many pencils are left?",
             work=frs("8 × 7 = {B}", "{B} − 6 = {B} pencils"), a="56; 56 − 6 = 50 pencils", multistep=True),
        dict(stars=3, prompt="Tiny says: “8 cannot be shared equally into 7 groups, so 56 ÷ 7 has no answer.” Explain why Tiny is wrong.",
             work=fr("7 × {B} = 56, so 56 ÷ 7 = {B}."), a="8; 8. 7 × 8 = 56, so 56 shares into 7 groups of 8.", multistep=True),
    ],
    exit=[
        dict(wide=True, prompt="Write the fact family.", work=fr("6 × 7 = {B}" + SP + "7 × 6 = {B}" + SP + "42 ÷ 7 = {B}" + SP + "42 ÷ 6 = {B}"), a="42; 42; 6; 7"),
        dict(wide=True, prompt="Fill in each blank.", work=fr("7 × {B} = 63" + SP + "24 ÷ {B} = 8"), a="9; 3"),
    ],
)
L["student_intro"] = "In this lesson we will use 7 times-table facts. One fact gives a whole fact family."

L["guide_src"] = "Guide D · WRM Y4 · Autumn · Block 4 · Step 8 · 7 times-table and division facts"
L["guide_url"] = "https://drive.google.com/file/d/1oGVYxGs4U_7VmhgpfM1u_rEvov56wgmV/view"
L["guide"] = guide(
    one="Every 7 fact gives a fact family and can be scaled by 10 or built from smaller facts: “If I know ___ × 7 = ___, then I also know 7 × ___ = ___, ___ ÷ 7 = ___ and ___ ÷ ___ = 7.”",
    dnm="division uses the inverse: 56 ÷ 7, think “7 × what = 56?”. Keep the zero when you scale by 10.",
    model="One array read 4 ways; number cards 7, 8, 56; a 7s number track (count on and back).",
    avoid="Counting up in 7s for every fact instead of using a known fact.",
    strands=["multiply by 7 (last week)", "6 and 9 times-tables (last week)", "multiply by 10 (fluency)", "add (last month)"],
    checks=["6 × 7 = 42.", "28 ÷ 7 = 4.", "28 × 10 = 280."],
    gate="if × and ÷ are not seen as inverses, build one array and read the 4 facts before anything else.",
    vocab=[("fact family", "facts with the same 3 numbers"), ("inverse", "the operation that undoes it"), ("multiple", "a number in the 7s")],
    words=["“What 3 numbers are in this fact family?”", "“What multiplied by 7 gives 56?”", "“How does 7 × 3 help with 70 × 3?”"],
    routine="Say the × fact, turn it round, then the 2 ÷ facts; check with the array.",
    route=["Secure anchor facts: 7 × 1, 7 × 2, 7 × 5, 7 × 10.", "One array, 4 facts.", "Use the inverse to divide.", "Count on and back in 7s on a track.",
           "Scale by 10.", "Derive 7 × 12 = 7 × 10 + 7 × 2.", "Unknown factor pairs: 11 × ___ = 33, 18 ÷ ___ = 9."],
    ido_watch=["<b>Writes 56 ÷ 7 = 7:</b> “Count the rows: how many in each column?”", "<b>Loses the zero (70 × 3 = 21):</b> “21 tens is 210.”"],
    talk="Partner A says a 7 fact. Partner B says the other 3 facts in the family. Swap.",
    wedo_watch=["<b>18 ÷ ___ = 9: writes 162:</b> “18 shared into how many groups gives 9?”", "<b>Circles 27:</b> “Count in 7s: 21, 28.”"],
    stuck="Give counters for an array and a multiplication chart. Use the related × fact for every ÷.",
    indep="Check every student's first ★ problem within 2 minutes. Multiplication charts on the tables.",
    skip="Protect: fact families and unknown factors (★, ★★). Leave the word problem and Explain until secure.",
    exits=["42, 42, 6, 7. Shows: a fact family.", "9 and 3. Shows: unknown factors."],
    show="Show 56 ÷ 7 = 7. “What mistake is here? How do you know?”",
    stems="“If I know ___ × 7 = ___, then I also know ___.” “___ ÷ 7 = ___ because 7 × ___ = ___.”",
    support="Counters, a multiplication chart, a 7s number track, place value counters for × 10.",
)
finish_warm(L, WARM4, "Multiplication chart for boxes 1 to 3; base 10 for box 4.")
L["learn_guide"] = gd(intro="In this part we learn 3 words: fact family, inverse and multiple.",
                      point="7, 8 and 56 belong together: 8 groups of 7 make 56, so 56 shared into 7 groups gives 8. ÷ undoes ×.",
                      ell="Hold up the 3 cards. Students echo the 4 facts. Gesture: × joins, ÷ splits.",
                      student="“If I know 7 × 8 = 56, then I also know 56 ÷ 7 = 8.” Choral, partner, alone.",
                      tier2="Build 8 rows of 7 counters. Point to a row (7), then a column (8).",
                      watch="Students who mix up the ÷ facts. Response: “Share 56 into 7. How many in each?”")

attach(L, {
    "prereq": [
        N("In this problem we recall a 7 fact.", "6 × 7 = 42 (5 × 7 + 7).", ["35 + 7."], "Frame: “6 × 7 = 42.”", "Chart.", "Writing 36. Response: “5 × 7 is 35. 1 more 7.”",
          stuck="Gate: if × and ÷ are not linked, build one array first.", tools=[MC_T(7)]),
        N("In this problem we use the inverse.", "4 × 7 = 28, so 28 ÷ 7 = 4.", ["Find the × fact.", "Read it backward."], "Frame: “28 ÷ 7 = 4 because 4 × 7 = 28.”",
          "Array 4 by 7.", "Writing 7. Response: “How many 7s make 28?”", tools=[ARR_T(4, 7)]),
        N("In this problem we multiply by 10.", "28 ones become 28 tens: 280.", ["Move each digit 1 place."], "Frame: “28 × 10 = 280.”",
          "Place value chart.", "Writing 2,800. Response: “× 10, 1 place.”", tools=[{"k": "pvchart", "cols": ["H", "T", "O"], "digits": 280}]),
    ],
    "ido": [
        N("In this problem we read 4 facts from an array.", "8 rows of 7 = 7 columns of 8 = 56; so 56 ÷ 7 = 8 and 56 ÷ 8 = 7.", ["Rows: 8 × 7.", "Columns: 7 × 8.", "Share: ÷ 7, ÷ 8."],
          "Frame: “If I know 8 × 7 = 56, I also know ___.”", "Counters array.", "Writing 56 ÷ 7 = 7. Response: “How many in each group of 7 columns?”",
          say="“Point to a row. Point to a column.”", tools=[ARR_T(8, 7)]),
        N("In this problem we scale by 10.", "7 × 3 = 21, 70 × 3 = 21 tens = 210, 210 ÷ 7 = 30.", ["21 ones to 21 tens.", "210.", "210 ÷ 7 = 3 tens."],
          "Frame: “21 tens ÷ 7 = 3 tens.”", "Place value counters: 21 tens.", "Writing 21. Response: “70 is 7 tens.”", tools=[{"k": "pvchart", "cols": ["H", "T", "O"], "digits": 210}]),
    ],
    "wedo": [
        N("In this problem we count on and back.", "14 (21 − 7), 35, 49.", ["Back 7 from 21.", "On 7 from 28, 42."], "Partners count in 7s.", "Number line.",
          "Writing 13. Response: “21 − 7.”", tools=[NL_T(0, 49, 7)]),
        N("In this problem we derive 7 × 12.", "70 + 14 = 84.", ["7 × 10.", "7 × 2.", "Add."], "Frame: “7 × 12 = 7 × 10 + 7 × 2.”", "Array split 10 + 2.",
          "Writing 72. Response: “Add 70 and 14.”", tools=[ARR_T(7, 12)]),
        N("In this problem we find unknown numbers.", "11 × 3 = 33; 18 ÷ 2 = 9.", ["11 × what = 33?", "18 shared into what makes 9?"],
          "Frame: “11 × 3 = 33. 18 ÷ 2 = 9 because 2 × 9 = 18.”", "Counters.", "Writing 162 (18 × 9). Response: “What times 9 is 18?”", tools=[MC_T(9)]),
        N("In this problem we find multiples of 7.", "21, 49, 63 yes; 27 no.", ["Count in 7s.", "Circle."], "Frame: “___ is a multiple of 7.”", "Chart.",
          "Circling 27. Response: “21, 28: is 27 there?”", tools=[MC_T(7)]),
    ],
    "youdo": [
        N("In this problem we recall.", "21; 63.", ["Recall or derive."], "Frame: “___ × 7 = ___.”", "Chart.", "Writing 56 for 9 × 7. Response: “70 − 7.”",
          tell="“Use a fact you know.”", tools=[MC_T(7)]),
        N("In this problem we write a fact family.", "5 × 7 = 35; 7 × 5; 35 ÷ 7 = 5; 35 ÷ 5 = 7.", ["Use the 3 numbers.", "Write 4 facts."],
          "Frame: “If I know ___, I also know ___.”", "Array.", "Writing 35 ÷ 7 = 7. Response: “Which number is the answer?”", tell="“Same 3 numbers.”", tools=[ARR_T(5, 7)]),
        N("In this problem we divide.", "2; 9.", ["7 × what?"], "Frame: “___ ÷ 7 = ___.”", "Chart.", "Writing 8 for 63. Response: “7 × 9.”", tell="“Think ×.”", tools=[MC_T(7)]),
        N("In this problem we find unknown factors.", "6; 6; 7.", ["7 × 6 = 42.", "48 ÷ 6 = 8.", "7 × 4 = 28."], "Frame: “___ × ___ = ___.”", "Chart.",
          "Writing 384 (48 × 8). Response: “What shares 48 into 8s?”", tell="“Use the inverse.”", tools=[MC_T(7)]),
        N("In this problem we scale by 10.", "280; 40.", ["28 tens.", "28 tens ÷ 7 = 4 tens."], "Frame: “28 tens ÷ 7 = 4 tens.”", "Place value counters.",
          "Writing 4. Response: “Tens, not ones.”", tell="“Keep the zero.”", tools=[MC_T(7)]),
        N("In this problem we check facts.", "49 True; 56 ÷ 7 = 8 False; True.", ["Check each."], "Frame: “It is false because ___.”", "Chart.",
          "Circling True for 56 ÷ 7 = 7. Response: “7 × 7 = 49.”", tell="“Check with ×.”", tools=[MC_T(7)]),
        N("In this problem we solve a 2-step problem.", "56; 50 left.", ["Multiply.", "Subtract."], "Pre-teach “packs”, “break”.", "Bar model.",
          "Stopping at 56. Response: “Some broke.”", tell="“2 steps.”", reveals="× 7 in context. Skip if overloaded.", tools=[EQG_T(8, 7)]),
        N("In this problem we explain Tiny's mistake.", "7 × 8 = 56, so 56 shares into 7 groups of 8. Tiny shared the wrong number.", ["Find 7 × what = 56.", "Write why."],
          "Frame: “56 ÷ 7 = 8 because 7 × 8 = 56.”", "Counters.", "Agreeing. Response: “We share 56, not 8.”", tell="“Use the inverse.”",
          reveals="Uses the inverse to explain. Skip if overloaded.", tools=[ARR_T(8, 7)]),
    ],
    "exit": [
        N("In this problem we write a fact family.", "42; 42; 6; 7.", ["4 facts."], "Read aloud.", "Read aloud; no prompting.", "Mixing ÷ answers. Note it.",
          reveals="A fact family."),
        N("In this problem we find unknown factors.", "9; 3.", ["Inverse."], "Read aloud.", "Read aloud.", "Writing 192. Note it.", reveals="Unknown factors."),
    ],
})
