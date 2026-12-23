"""Grade 3 · 7 times-table and division facts (G3 W03).
Sources: WRM Y4 Autumn Block 4 (Multiplication and division A) Step 8 and its Guide D teaching guide (Curriculum Hub).
Every 7 fact gives a whole fact family (7 × 8 = 56, 8 × 7 = 56, 56 ÷ 7 = 8, 56 ÷ 8 = 7); division uses the inverse
("56 ÷ 7: think 7 × what = 56"). Count on and back in 7s to fill a track. Scale by 10 (7 × 3 = 21, so 70 × 3 = 210).
Derive bigger facts: 7 × 12 = 7 × 10 + 7 × 2.
CCSS test type added (gaps_by_lesson, OA Q9): related-fact pairs, "11 × ___ = 33 and 18 ÷ ___ = 9" (unknown factor).
Test formats practised: "circle all", True / False, missing numbers, a 2-step word problem with its own working grid,
"Explain". Year build yb75."""
from defs._yb75 import (N, attach, finish_warm, guide, gd, big, fr, frs, TF, wq, Wm, calc, mc, tf_rows, vis, arr, sarr, mtrack,
                        num_cards, MC_T, ARR_T, EQG_T, NL_T, BAR_T, COL_T)

SP = "&nbsp;&nbsp;&nbsp;"

WARM4 = [
    calc("5 × 4 =", "20", "Multiply by 5", "fluency"),
    calc("Half of 18 =", "9", "Halve", "last month"),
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
        dict(stars=2, prompt="Fill in each blank.", work=frs("7 × {B} = 70", "48 ÷ {B} = 8", "{B} × 4 = 28"), a="10; 6; 7"),
        dict(stars=2, prompt="Use 7 × 4 = 28.", work=frs("70 × 4 = {B}", "280 ÷ 7 = {B}"), a="280; 40"),
        dict(stars=2, prompt="Circle True or False.", work=tf_rows("7 × 7 = 49", "56 ÷ 7 = 7", "8 × 7 = 7 × 8"), a="True; False (8); True"),
        dict(stars=3, prompt="Pencils come in packs of 7. A class has 9 packs. 6 pencils break. How many pencils are left?",
             work=frs("9 × 7 = {B}", "{B} − 6 = {B} pencils"), a="63; 63 − 6 = 57 pencils", multistep=True),
        dict(stars=3, prompt="Dhiyab says: “5 cannot be shared equally into 7 groups, so 35 ÷ 7 has no answer.” Explain why Dhiyab is wrong.",
             work=frs("7 × {B} = 35", "35 ÷ 7 = {B}"), a="5; 5. 7 × 5 = 35, so 35 shares into 7 groups of 5.", multistep=True),
    ],
    exit=[
        dict(prompt="Write the fact family.", work=frs("6 × 7 = {B}" + SP + "7 × 6 = {B}", "42 ÷ 7 = {B}" + SP + "42 ÷ 6 = {B}"), a="42; 42; 6; 7"),
        dict(prompt="Fill in each blank.", work=frs("7 × {B} = 77", "24 ÷ {B} = 8"), a="11; 3"),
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
    strands=["multiply by 5 (fluency)", "halve (last month)", "multiply by 10 (fluency)", "add (last month)"],
    checks=["6 × 7 = 42.", "28 ÷ 7 = 4.", "28 × 10 = 280."],
    gate="if × and ÷ are not seen as inverses, build one array and read the 4 facts before anything else.",
    vocab=[("fact family", "facts with the same 3 numbers"), ("inverse", "the operation that undoes it"), ("multiple", "a number in the 7s")],
    words=["“What 3 numbers are in this fact family?”", "“What multiplied by 7 gives 56?”", "“How does 7 × 3 help with 70 × 3?”"],
    routine="Say the × fact, turn it around, then the 2 ÷ facts; check with the array.",
    route=["Secure anchor facts: 7 × 1, 7 × 2, 7 × 5, 7 × 10.", "One array, 4 facts.", "Use the inverse to divide.", "Count on and back in 7s on a track.",
           "Scale by 10.", "Derive 7 × 12 = 7 × 10 + 7 × 2.", "Unknown factor pairs: 11 × ___ = 33, 18 ÷ ___ = 9."],
    ido_watch=["<b>Writes 56 ÷ 7 = 7:</b> “Count the rows: how many in each column?”", "<b>Loses the zero (70 × 3 = 21):</b> “21 tens is 210.”"],
    talk="Partner A says a 7 fact. Partner B says the other 3 facts in the family. Swap.",
    wedo_watch=["<b>18 ÷ ___ = 9: writes 162:</b> “18 shared into how many groups gives 9?”", "<b>Circles 27:</b> “Count in 7s: 21, 28.”"],
    stuck="Give counters for an array and a multiplication chart. Use the related × fact for every ÷.",
    indep="Check every student's first ★ problem within 2 minutes. Multiplication charts on the tables.",
    skip="Protect: fact families and unknown factors (★, ★★). Leave the word problem and Explain until secure.",
    exits=["42, 42, 6, 7. Shows: a fact family.", "11 and 3. Shows: unknown factors."],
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

HSQ7 = {"k": "hundred", "multiples": 7}
S = lambda concrete, visual, say, ideas, tools: dict(concrete=concrete, visual=visual, say=say, ideas=ideas, tools=tools)

_NOTES = {
    "prereq": [
        N("In this problem we recall a 7 fact.", "6 × 7 = 42 (5 × 7 + 7).", ["35 + 7."], "Frame: “6 × 7 = 42.”", "Chart.", "Writing 36. Response: “5 × 7 is 35. 1 more 7.”",
          stuck="Gate: if × and ÷ are not linked, build one array first.", tools=[MC_T(7), ARR_T(6, 7)]),
        N("In this problem we use the inverse.", "4 × 7 = 28, so 28 ÷ 7 = 4.", ["Find the × fact.", "Read it backward."], "Frame: “28 ÷ 7 = 4 because 4 × 7 = 28.”",
          "Array 4 by 7.", "Writing 7. Response: “How many 7s make 28?”", tools=[ARR_T(4, 7), BAR_T(28, 7, "?")]),
        N("In this problem we multiply by 10.", "28 ones become 28 tens: 280.", ["Move each digit 1 place."], "Frame: “28 × 10 = 280.”",
          "Place value chart.", "Writing 2,800. Response: “× 10, 1 place.”", tools=[{"k": "pvchart", "cols": ["H", "T", "O"], "digits": 280}]),
    ],
    "ido": [
        N("In this problem we read 4 facts from an array.", "8 rows of 7 = 7 columns of 8 = 56; so 56 ÷ 7 = 8 and 56 ÷ 8 = 7.", ["Rows: 8 × 7.", "Columns: 7 × 8.", "Share: ÷ 7, ÷ 8."],
          "Frame: “If I know 8 × 7 = 56, I also know ___.”", "Counters array.", "Writing 56 ÷ 7 = 7. Response: “How many in each group of 7 columns?”",
          say="“Point to a row. Point to a column.”", tools=[ARR_T(8, 7), {"k": "factfamily", "whole": 56, "parts": [7, 8]}]),
        N("In this problem we scale by 10.", "7 × 3 = 21, 70 × 3 = 21 tens = 210, 210 ÷ 7 = 30.", ["21 ones to 21 tens.", "210.", "210 ÷ 7 = 3 tens."],
          "Frame: “21 tens ÷ 7 = 3 tens.”", "Place value counters: 21 tens.", "Writing 21. Response: “70 is 7 tens.”", tools=[{"k": "pvchart", "cols": ["H", "T", "O"], "digits": 210}, EQG_T(3, 70)]),
    ],
    "wedo": [
        N("In this problem we count on and back.", "14 (21 − 7), 35, 49.", ["Back 7 from 21.", "On 7 from 28, 42."], "Partners count in 7s.", "Number line.",
          "Writing 13. Response: “21 − 7.”", tools=[NL_T(0, 49, 7, marks=[{"at": 14, "show": "?"}, {"at": 35, "show": "?"}, {"at": 49, "show": "?"}])]),
        N("In this problem we derive 7 × 12.", "70 + 14 = 84.", ["7 × 10.", "7 × 2.", "Add."], "Frame: “7 × 12 = 7 × 10 + 7 × 2.”", "Array split 10 + 2.",
          "Writing 72. Response: “Add 70 and 14.”", tools=[dict(ARR_T(7, 12), split=10)]),
        N("In this problem we find unknown numbers.", "11 × 3 = 33; 18 ÷ 2 = 9.", ["11 × what = 33?", "18 shared into what makes 9?"],
          "Frame: “11 × 3 = 33. 18 ÷ 2 = 9 because 2 × 9 = 18.”", "Counters.", "Writing 162 (18 × 9). Response: “What times 9 is 18?”",
          tools=[{"k": "equalgroups", "groups": 11, "each": "?", "total": 33, "answer": 3}, {"k": "equalgroups", "groups": "?", "each": 9, "total": 18, "answer": 2}]),
        N("In this problem we find multiples of 7.", "21, 49, 63 yes; 27 no.", ["Count in 7s.", "Circle."], "Frame: “___ is a multiple of 7.”", "Chart.",
          "Circling 27. Response: “21, 28: is 27 there?”", tools=[HSQ7, MC_T(7)]),
    ],
    "youdo": [
        N("In this problem we recall.", "21; 63.", ["Recall or derive."], "Frame: “___ × 7 = ___.”", "Chart.", "Writing 56 for 9 × 7. Response: “70 − 7.”",
          tell="“Use a fact you know.”", tools=[MC_T(7), ARR_T(9, 7)]),
        N("In this problem we write a fact family.", "5 × 7 = 35; 7 × 5; 35 ÷ 7 = 5; 35 ÷ 5 = 7.", ["Use the 3 numbers.", "Write 4 facts."],
          "Frame: “If I know ___, I also know ___.”", "Array.", "Writing 35 ÷ 7 = 7. Response: “Which number is the answer?”", tell="“Same 3 numbers.”",
          tools=[ARR_T(5, 7), {"k": "factfamily", "whole": 35, "parts": [5, 7]}]),
        N("In this problem we divide.", "2; 9.", ["7 × what?"], "Frame: “___ ÷ 7 = ___.”", "Chart.", "Writing 8 for 63. Response: “7 × 9.”", tell="“Think ×.”",
          tools=[MC_T(7), BAR_T(63, 7, "?")]),
        N("In this problem we find unknown factors.", "10; 6; 7.", ["7 × 10 = 70.", "48 ÷ 6 = 8.", "7 × 4 = 28."], "Frame: “___ × ___ = ___.”", "Chart.",
          "Writing 384 (48 × 8). Response: “What shares 48 into 8s?”", tell="“Use the inverse.”", tools=[MC_T(7), BAR_T(48, "?", 8)]),
        N("In this problem we scale by 10.", "280; 40.", ["28 tens.", "28 tens ÷ 7 = 4 tens."], "Frame: “28 tens ÷ 7 = 4 tens.”", "Place value counters.",
          "Writing 4. Response: “Tens, not ones.”", tell="“Keep the zero.”", tools=[{"k": "pvchart", "cols": ["H", "T", "O"], "digits": 280}, EQG_T(4, 70)]),
        N("In this problem we check facts.", "49 True; 56 ÷ 7 = 8 False; True.", ["Check each."], "Frame: “It is false because ___.”", "Chart.",
          "Circling True for 56 ÷ 7 = 7. Response: “7 × 7 = 49.”", tell="“Check with ×.”", tools=[MC_T(7), ARR_T(8, 7)]),
        N("In this problem we solve a 2-step problem.", "9 × 7 = 63; 63 − 6 = 57 left.", ["Multiply.", "Subtract."], "Pre-teach “packs”, “break”.", "Bar model.",
          "Stopping at 63. Response: “Some broke.”", tell="“2 steps.”", reveals="× 7 in context. Skip if overloaded.",
          tools=[EQG_T(9, 7), NL_T(55, 65, 1, marks=[63], jumps=[[63, 57, "−6"]])]),
        N("In this problem we explain Dhiyab's mistake.", "7 × 5 = 35, so 35 shares into 7 groups of 5. Dhiyab shared the wrong number.", ["Find 7 × what = 35.", "Write why."],
          "Frame: “35 ÷ 7 = 5 because 7 × 5 = 35.”", "Counters.", "Agreeing. Response: “We share 35, not 5.”", tell="“Use the inverse.”",
          reveals="Uses the inverse to explain. Skip if overloaded.", tools=[BAR_T(35, 7, "?"), ARR_T(7, 5)]),
    ],
    "exit": [
        N("In this problem we write a fact family.", "42; 42; 6; 7.", ["4 facts."], "Read aloud.", "Read aloud; no prompting.", "Mixing ÷ answers. Note it.",
          reveals="A fact family.", tools=[ARR_T(6, 7)]),
        N("In this problem we find unknown factors.", "11; 3.", ["Inverse."], "Read aloud.", "Read aloud.", "Writing 192 (24 × 8). Note it.", reveals="Unknown factors.",
          tools=[MC_T(7), BAR_T(24, "?", 8)]),
    ],
}

# Visual / concrete support card for every problem (27 Nov).
_SUP = {
    "prereq": [
        S(["Make 5 rows of 7 counters: 35.", "Add 1 more row of 7: 42."], ["Draw 6 rows of 7 dots.", "Count the first 5 rows as 35, then add 7."],
          "“6 × 7 is 5 sevens and 1 more seven.”", "Count in 7s on fingers: 7, 14, 21, 28, 35, 42.", [ARR_T(6, 7)]),
        S(["Make 4 rows of 7 counters: 28.", "Share 28 counters into 7 cups: 4 in each."], ["Draw a bar of 28 with 7 equal parts.", "Write 4 in each part."],
          "“÷ undoes ×. 4 × 7 = 28, so 28 ÷ 7 = 4.”", "Point: rows are the 4, the row length is the 7.", [ARR_T(4, 7), BAR_T(28, 7, "?")]),
        S(["Make 28 with 2 ten rods and 8 cubes.", "Swap each piece for one 10 times bigger: 2 flats and 8 rods: 280."], ["Write 28 in a place value chart.", "Move each digit 1 place left. Write 0 in the ones."],
          "“× 10 makes each digit 10 times bigger. 28 ones become 28 tens.”", "Do 2 × 10 = 20 first.", [{"k": "pvchart", "cols": ["H", "T", "O"], "digits": 280}]),
    ],
    "ido": [
        S(["Make 8 rows of 7 counters.", "Count the rows: 8 rows of 7 is 56.", "Count the columns: 7 columns of 8 is 56."], ["Draw the array.", "Ring 1 row (7). Ring 1 column (8).", "Write the 4 facts."],
          "“One array, 4 facts. The total 56 goes first in the ÷ facts.”", "Use a small array first: 2 rows of 3.", [ARR_T(8, 7), {"k": "factfamily", "whole": 56, "parts": [7, 8]}]),
        S(["Make 7 × 3 with 3 groups of 7 cubes: 21.", "Make 3 groups of 7 ten rods: 21 tens = 210.", "Share 21 ten rods into 7 groups: 3 tens = 30."],
          ["Draw 3 groups of 7 tens.", "Count the tens: 21 tens = 210."], "“7 × 3 = 21, so 70 × 3 is 21 tens.”", "Say “tens” after each number: 7 tens × 3 = 21 tens.",
          [EQG_T(3, 70), {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 210}]),
    ],
    "wedo": [
        S(["Make cups of 7 counters in a line.", "Count on in 7s: 7, 14, 21 ...", "Take away 1 cup to count back."], ["Draw a number line from 0 to 49.", "Draw jumps of 7.", "Write the missing numbers."],
          "“Each step on the track adds 7. Back is − 7.”", "Use a multiplication chart, 7s column.", [NL_T(0, 49, 7)]),
        S(["Make 7 rows of 12 counters.", "Push 10 columns to the left and 2 to the right.", "Count 70 and 14: 84."], ["Draw the array.", "Draw a line after 10 columns.", "Find each part, then add."],
          "“12 is 10 and 2. So 7 × 12 is 7 × 10 and 7 × 2.”", "Do 7 × 10 first. Everyone knows × 10.", [dict(ARR_T(7, 12), split=10)]),
        S(["Make 11 cups. Put 33 counters in them equally: 3 in each.", "Take 18 counters. Make groups of 9: 2 groups."], ["Draw 11 circles and share 33 dots.", "Draw a bar of 18 with parts of 9."],
          "“The missing number makes the sentence true. Use the inverse.”", "Ask: “What times 9 is 18?”", [{"k": "equalgroups", "groups": 11, "each": "?", "total": 33, "answer": 3}, {"k": "equalgroups", "groups": "?", "each": 9, "total": 18, "answer": 2}]),
        S(["Take 27 counters. Make rows of 7. 6 are left over: not a multiple.", "Do the same for 21, 49 and 63."], ["Shade the 7s on a hundred square.", "Circle each number that is shaded."],
          "“A multiple of 7 makes rows of 7 with none left over.”", "Count in 7s together first.", [HSQ7]),
    ],
    "youdo": [
        S(["Make 3 rows of 7 counters: 21.", "Make 10 rows of 7, take 1 row away: 63."], ["Draw 3 rows of 7 dots.", "For 9 × 7: write 70 − 7."],
          "“9 × 7 is 1 seven less than 10 × 7.”", "Use a multiplication chart, 7s column.", [ARR_T(3, 7), ARR_T(9, 7)]),
        S(["Make 5 rows of 7 counters.", "Count rows, then columns.", "Share 35 into 7 cups, then 5 cups."], ["Draw the array.", "Ring 1 row, then 1 column.", "Write 4 facts."],
          "“Same 3 numbers: 5, 7 and 35.”", "Write the 3 numbers in a part-whole model first.", [{"k": "factfamily", "whole": 35, "parts": [5, 7]}]),
        S(["Share 14 counters into 7 cups: 2 in each.", "Share 63 counters into 7 cups: 9 in each."], ["Draw a bar of 63 with 7 equal parts.", "Count in 7s to 63: 9 jumps."],
          "“÷ 7: think 7 × what?”", "Find 63 in the 7s column of the chart.", [BAR_T(14, 7, "?"), BAR_T(63, 7, "?")]),
        S(["Make rows of 7 until you have 70: 10 rows.", "Share 48 counters so each cup has 8: 6 cups.", "Make rows of 4 until you have 28: 7 rows."],
          ["Use the 7s column on the chart: find 70.", "Draw a bar of 48 with parts of 8."], "“Use the inverse to find the missing number.”", "Do 7 × ___ = 70 first: × 10.",
          [MC_T(7), BAR_T(48, "?", 8)]),
        S(["Make 4 groups of 7 ten rods: 28 tens = 280.", "Share 28 ten rods into 7 groups: 4 tens = 40."], ["Draw 4 groups of 7 tens.", "Write 28 tens = 280."],
          "“7 × 4 = 28, so 70 × 4 = 28 tens.”", "Say “tens” after each number.", [EQG_T(4, 70), {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 280}]),
        S(["Make 7 rows of 7 counters: 49.", "Share 56 counters into 7 cups: 8 in each, not 7.", "Turn an 8 by 7 array: same total."],
          ["Draw an array 8 rows of 7.", "Turn the paper: 7 rows of 8."], "“Check each fact with ×. True means both sides are equal.”", "Do the true facts first.", [ARR_T(7, 7), ARR_T(8, 7)]),
        S(["Make 9 cups of 7 pencils (or counters): 63.", "Take away 6: count 57."], ["Draw 9 groups of 7.", "Draw a number line: jump back 6 from 63."],
          "“First find all the pencils. Then take the broken ones away.”", "Act it out with real pencils in packs.", [EQG_T(9, 7), NL_T(55, 65, 1, marks=[63], jumps=[[63, 57, "−6"]])]),
        S(["Take 35 counters.", "Share them into 7 cups.", "Count 1 cup: 5. So 35 ÷ 7 = 5."], ["Draw a bar of 35 with 7 equal parts.", "Write 5 in each part."],
          "“We share 35, not 5. 7 × 5 = 35.”", "Ask: “What number are we sharing?”", [BAR_T(35, 7, "?")]),
    ],
    "exit": [
        S(["Make 6 rows of 7 counters.", "Count rows, then columns."], ["Draw the array.", "Write the 4 facts."],
          "“One array, 4 facts.”", "Exit ticket: support only after the student tries alone.", [ARR_T(6, 7)]),
        S(["Make rows of 7 until you have 77: 11 rows.", "Share 24 counters so each cup has 8: 3 cups."], ["Draw a bar of 24 with parts of 8."],
          "“Use the inverse. What makes the sentence true?”", "Exit ticket: support only after the student tries alone.", [MC_T(7), BAR_T(24, "?", 8)]),
    ],
}
for _sec, _ss in _SUP.items():
    assert len(_ss) == len(_NOTES[_sec]), _sec
    for _n, _s in zip(_NOTES[_sec], _ss):
        _n["support"] = _s
attach(L, _NOTES)

# Warm-up teacher wording, tools and support for each of the 4 boxes (27 Nov).
L["warm4_guides"] = [
    gd(intro="In this box we multiply by 5.", steps=["Read 5 × 4.", "Count in 5s 4 times: 5, 10, 15, 20.", "Write 20."],
       point="5 × 4 is 5 groups of 4, or 4 groups of 5. Both are 20.", ell="Frame: “5 × 4 = ___.”", tier2="Give a multiplication chart, 5s column.",
       watch="Writing 9 (5 + 4). Response: “4 groups of 5, not 5 add 4.”", tools=[MC_T(5), EQG_T(4, 5)],
       support=S(["Make 4 groups of 5 counters.", "Count in 5s: 20."], ["Draw 4 hands of 5 fingers.", "Count in 5s."],
                 "“× 5: count in 5s.”", "Use fingers: each hand is 5.", [EQG_T(4, 5)])),
    gd(intro="In this box we find half.", steps=["Half means 2 equal parts.", "Share 18 into 2 equal groups.", "Write 9."],
       point="Half of 18 is one of 2 equal parts: 9 + 9 = 18.", ell="Frame: “Half of 18 is ___.”", tier2="Give 18 counters to share.",
       watch="Writing 36 (double). Response: “Half is smaller. Share into 2 equal parts.”", tools=[BAR_T(18, 2, "?"), {"k": "counters", "n": 18}],
       support=S(["Take 18 counters.", "Share them into 2 groups, 1 at a time.", "Count 1 group: 9."], ["Draw a bar for 18.", "Split it into 2 equal parts.", "Write 9 in each part."],
                 "“Half means 2 equal parts. 9 and 9 make 18.”", "Halve 10, then halve 8: 5 + 4.", [BAR_T(18, 2, "?")])),
    gd(intro="In this box we multiply by 10.", steps=["Read 8 × 10.", "8 ones become 8 tens.", "Write 80."],
       point="× 10 makes each digit 10 times bigger: 8 ones become 8 tens.", ell="Frame: “8 × 10 = ___.”", tier2="Give 8 ten rods.",
       watch="Writing 18 (8 + 10). Response: “8 groups of 10.”", tools=[{"k": "bundles", "tens": 8, "ones": 0}, {"k": "pvchart", "cols": ["T", "O"], "digits": 80}],
       support=S(["Take 8 bundles of 10 sticks.", "Count in 10s: 80."], ["Draw 8 ten rods.", "Count in 10s."],
                 "“8 tens is 80.”", "Count in 10s on fingers.", [{"k": "bundles", "tens": 8, "ones": 0}])),
    gd(intro="In this box we add.", steps=["Write 63 + 28 in columns.", "Ones: 3 + 8 = 11. Write 1, exchange 10 ones for 1 ten.", "Tens: 6 + 2 + 1 = 9.", "Write 91."],
       point="11 ones is 1 ten and 1 one, so we exchange.", ell="Frame: “63 + 28 = ___.”", tier2="Give base 10 blocks to make 63 and 28.",
       watch="Writing 811 (no regrouping). Response: “11 ones: make a ten.”", tools=[COL_T("+", 63, 28), NL_T(60, 95, 5, marks=[63], jumps=[[63, 83, "+20"], [83, 91, "+8"]])],
       support=S(["Make 63 and 28 with tens and ones.", "Put the ones together: 11. Swap 10 ones for 1 ten.", "Count: 9 tens and 1 one = 91."],
                 ["Draw a number line.", "Jump 20 from 63 to 83.", "Jump 8 from 83 to 91."], "“10 ones make 1 ten.”", "Try 63 + 20 first, then add 8.",
                 [COL_T("+", 63, 28)])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g

# ---------- best tools (G3 best-tools wave, 27 Nov; handoff/team/BESTTOOLS.md) ----------
# Each problem's 2-3 best tools, best first, pre-loaded with its own numbers (rank 1 = the model that shows the
# problem's structure; planned tools show as coming soon, at least one built tool in every row), then the Visual /
# concrete support card's (concrete_tool, visual_tool). Called last, after any no_slash / post-processing.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "array", "rows": 4, "cols": 5, "showTotal": True}, {"k": "countingstick", "step": 5}, {"k": "multchart", "col": 5}],
        [{"k": "barmodel", "mode": "share", "total": 18, "groups": 2, "each": "?"}, {"k": "array", "rows": 2, "cols": 9, "showTotal": True}, {"k": "sharemat", "total": 18, "groups": 2, "mode": "share", "answer": 9}],
        [{"k": "pvchart", "cols": ["T", "O"], "digits": 80}, {"k": "base10", "a": 80, "op": "show", "cols": ["T", "O"]}, {"k": "arrowcards", "n": 80, "split": True}],
        [{"k": "base10", "a": 63, "b": 28, "op": "+", "cols": ["T", "O"]}, {"k": "column", "op": "+", "a": 63, "b": 28, "mode": "steps"}, {"k": "numberline", "from": 60, "to": 95, "step": 5, "marks": [63], "jumps": [[63, 83, "+20"], [83, 91, "+8"]]}],
    ],
    "prereq": [
        [{"k": "array", "rows": 6, "cols": 7, "showTotal": True}, {"k": "countingstick", "step": 7}, {"k": "multchart", "col": 7}],
        [{"k": "barmodel", "mode": "share", "total": 28, "groups": 7, "each": "?"}, {"k": "array", "rows": 4, "cols": 7, "showTotal": True}, {"k": "sharemat", "total": 28, "groups": 7, "mode": "share", "answer": 4}],
        [{"k": "pvchart", "cols": ["H", "T", "O"], "digits": 280}, {"k": "pvslide", "n": 28, "op": "×", "by": 10}, {"k": "base10", "a": 280, "op": "show", "cols": ["H", "T", "O"]}],
    ],
    "ido": [
        [{"k": "array", "rows": 8, "cols": 7, "showTotal": True}, {"k": "factfamily", "whole": 56, "parts": [7, 8]}, {"k": "multchart", "col": 7, "hit": [8, 7]}],
        [{"k": "pvchart", "cols": ["H", "T", "O"], "digits": 210}, {"k": "base10", "a": 210, "op": "show", "cols": ["H", "T", "O"]}, {"k": "equalgroups", "groups": 3, "each": 70, "total": 210}],
    ],
    "wedo": [
        [{"k": "countingstick", "step": 7}, {"k": "numberline", "from": 0, "to": 49, "step": 7, "marks": [{"at": 14, "show": "?"}, {"at": 35, "show": "?"}, {"at": 49, "show": "?"}]}, {"k": "hundred", "end": 100, "multiples": 7}],
        [{"k": "array", "rows": 7, "cols": 12, "showTotal": True, "split": 10}, {"k": "countingstick", "step": 12, "ask": [7]}, {"k": "multchart", "col": 12, "hit": [7, 12]}],
        [{"k": "barmodel", "mode": "share", "total": 33, "groups": 11, "each": "?", "answer": 3}, {"k": "sharemat", "total": 33, "groups": 11, "mode": "share", "answer": 3}, {"k": "equalgroups", "groups": 11, "each": "?", "total": 33, "answer": 3}],
        [{"k": "countingstick", "step": 7}, {"k": "hundred", "multiples": 7}, {"k": "multchart", "col": 7}],
    ],
    "youdo": [
        [{"k": "array", "rows": 9, "cols": 7, "showTotal": True}, {"k": "countingstick", "step": 7}, {"k": "multchart", "col": 7}],
        [{"k": "array", "rows": 5, "cols": 7, "showTotal": True}, {"k": "factfamily", "whole": 35, "parts": [5, 7]}, {"k": "multchart", "col": 7, "hit": [5, 7]}],
        [{"k": "barmodel", "mode": "share", "total": 63, "groups": 7, "each": "?"}, {"k": "array", "rows": 7, "cols": 9, "showTotal": True}, {"k": "sharemat", "total": 14, "groups": 7, "mode": "share", "answer": 2}],
        [{"k": "barmodel", "mode": "share", "total": 48, "groups": "?", "each": 8}, {"k": "array", "rows": 6, "cols": 8, "showTotal": True}, {"k": "sharemat", "total": 48, "each": 8, "mode": "group", "answer": 6}],
        [{"k": "pvchart", "cols": ["H", "T", "O"], "digits": 280}, {"k": "base10", "a": 280, "op": "show", "cols": ["H", "T", "O"]}, {"k": "equalgroups", "groups": 4, "each": 70, "total": 280}],
        [{"k": "array", "rows": 8, "cols": 7, "showTotal": True}, {"k": "countingstick", "step": 7}, {"k": "multchart", "col": 7}],
        [{"k": "equalgroups", "groups": 9, "each": 7, "total": 63}, {"k": "array", "rows": 9, "cols": 7, "showTotal": True}, {"k": "countingstick", "step": 7}],
        [{"k": "barmodel", "mode": "share", "total": 35, "groups": 7, "each": "?"}, {"k": "array", "rows": 7, "cols": 5, "showTotal": True}, {"k": "sharemat", "total": 35, "groups": 7, "mode": "share", "answer": 5}],
    ],
    "exit": [
        [{"k": "array", "rows": 6, "cols": 7, "showTotal": True}, {"k": "countingstick", "step": 7, "ask": [6]}, {"k": "multchart", "col": 7, "hit": [6, 7]}],
        [{"k": "barmodel", "mode": "share", "total": 24, "groups": "?", "each": 8}, {"k": "array", "rows": 3, "cols": 8, "showTotal": True}, {"k": "sharemat", "total": 24, "each": 8, "mode": "group", "answer": 3}],
    ],
})
set_support_tools(L, {
    "warm": [
        ({"k": "equalgroups", "groups": 4, "each": 5, "total": 20}, {"k": "array", "rows": 4, "cols": 5, "showTotal": True}),
        ({"k": "sharemat", "total": 18, "groups": 2, "mode": "share", "answer": 9}, {"k": "barmodel", "mode": "share", "total": 18, "groups": 2, "each": "?"}),
        ({"k": "bundles", "tens": 8, "ones": 0}, {"k": "pvchart", "cols": ["T", "O"], "digits": 80}),
        ({"k": "column", "op": "+", "a": 63, "b": 28, "mode": "steps"}, {"k": "numberline", "from": 60, "to": 95, "step": 5, "marks": [63], "jumps": [[63, 83, "+20"], [83, 91, "+8"]]}),
    ],
    "prereq": [
        ({"k": "array", "rows": 6, "cols": 7, "showTotal": True}, {"k": "array", "rows": 6, "cols": 7, "showTotal": True}),
        ({"k": "sharemat", "total": 28, "groups": 7, "mode": "share", "answer": 4}, {"k": "barmodel", "mode": "share", "total": 28, "groups": 7, "each": "?"}),
        ({"k": "base10", "a": 280, "op": "show", "cols": ["H", "T", "O"]}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 280}),
    ],
    "ido": [
        ({"k": "array", "rows": 8, "cols": 7, "showTotal": True}, {"k": "array", "rows": 8, "cols": 7, "showTotal": True}),
        ({"k": "base10", "a": 210, "op": "show", "cols": ["H", "T", "O"]}, {"k": "equalgroups", "groups": 3, "each": 70, "total": 210}),
    ],
    "wedo": [
        ({"k": "numberline", "from": 0, "to": 49, "step": 7}, {"k": "numberline", "from": 0, "to": 49, "step": 7, "marks": [{"at": 14, "show": "?"}, {"at": 35, "show": "?"}, {"at": 49, "show": "?"}]}),
        ({"k": "array", "rows": 7, "cols": 12, "showTotal": True, "split": 10}, {"k": "array", "rows": 7, "cols": 12, "showTotal": True, "split": 10}),
        ({"k": "sharemat", "total": 33, "groups": 11, "mode": "share", "answer": 3}, {"k": "barmodel", "mode": "share", "total": 33, "groups": 11, "each": "?", "answer": 3}),
        ({"k": "hundred", "multiples": 7}, {"k": "countingstick", "step": 7}),
    ],
    "youdo": [
        ({"k": "array", "rows": 9, "cols": 7, "showTotal": True}, {"k": "array", "rows": 9, "cols": 7, "showTotal": True}),
        ({"k": "equalgroups", "groups": 5, "each": 7, "total": "?", "answer": 35}, {"k": "array", "rows": 5, "cols": 7, "showTotal": True}),
        ({"k": "sharemat", "total": 14, "groups": 7, "mode": "share", "answer": 2}, {"k": "barmodel", "mode": "share", "total": 63, "groups": 7, "each": "?"}),
        ({"k": "sharemat", "total": 48, "each": 8, "mode": "group", "answer": 6}, {"k": "barmodel", "mode": "share", "total": 48, "groups": "?", "each": 8}),
        ({"k": "base10", "a": 280, "op": "show", "cols": ["H", "T", "O"]}, {"k": "equalgroups", "groups": 4, "each": 70, "total": 280}),
        ({"k": "equalgroups", "groups": 8, "each": 7, "total": "?", "answer": 56}, {"k": "array", "rows": 8, "cols": 7, "showTotal": True}),
        ({"k": "equalgroups", "groups": 9, "each": 7, "total": 63}, {"k": "numberline", "from": 55, "to": 65, "step": 1, "marks": [63], "jumps": [[63, 57, "−6"]]}),
        ({"k": "sharemat", "total": 35, "groups": 7, "mode": "share", "answer": 5}, {"k": "barmodel", "mode": "share", "total": 35, "groups": 7, "each": "?"}),
    ],
    "exit": [
        ({"k": "array", "rows": 6, "cols": 7, "showTotal": True}, {"k": "array", "rows": 6, "cols": 7, "showTotal": True}),
        ({"k": "sharemat", "total": 24, "each": 8, "mode": "group", "answer": 3}, {"k": "barmodel", "mode": "share", "total": 24, "groups": "?", "each": 8}),
    ],
})
