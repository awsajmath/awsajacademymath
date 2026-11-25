"""G4 · Efficient strategies for adding and subtracting decimals.
Sources: WRM Y5 Summer Block 3 (Decimals) Step 8 teaching slides, worksheet, answers, TA pre-teach and its Guide D
teaching guide (Curriculum Hub). Look at the numbers before choosing a method: a whole number and a decimal can be
partitioned and counted on or back on an empty number line (3 + 1.76: + 1, + 0.7, + 0.06); a number close to a whole
can be rounded and adjusted (16 − 6.33: 16 − 6 = 10, 10 − 0.33 = 9.67; 4.99 + 2.3 = 5 + 2.3 − 0.01); awkward numbers with
many exchanges use the column method. Students say which method they used and why. Money is Qatari riyals with
dirhams. Pictures are our own (empty number lines with labeled jumps). Test formats: column (vertical) addition,
4-option multiple choice, circle all that apply, Explain why, a multi-step problem with a work grid. Year build yb69."""
from defs._yb69 import (N, attach, finish_warm, guide, gd, fr, frs, big, calc, Wm, vis, lines, yes_no, mc, tf_rows,
                        choices, big_boxes, finish, MS, pick, colsub, ejumps)

NL = lambda a, b, s: {"k": "numberline", "from": a, "to": b, "step": s, "labels": "all"}
COL = lambda a, b, op="+": {"k": "column", "a": a, "b": b, "op": op}
PV = {"k": "pvchart"}

WARM4 = [
    calc("6 × 8 =", "48", "Multiply facts", "fluency"),
    calc("8.45 − 3.21 =", "5.24", "Decimals", "last week"),
    Wm(big("Round 6.82 to 1 decimal place.") + big("{B}"), "6.8", "Round 6.82 to 1 decimal place.", "Rounding", "last month"),
    calc("3,406 + 2,795 =", "6,201", "Add", "last term"),
]

L = dict(
    id="G4_Efficient_strategies_for_adding_and_subtracting_decimals", warm_h=40, check_h=46,
    tools=["numberline", "column", "pvchart", "money", "grid"],
    grade="Grade 4",
    title="Efficient strategies for adding and subtracting decimals",
    ican="I can look at the numbers and choose a good way to add or subtract decimals.",
    ccss="4.NBT.B.4, 5.NBT.B.7",
    wrm="WRM Year 5 · Summer Block 3 · Step 8",
    prereq=[
        dict(q=big("2.3 = 2 + {B}"), a="0.3", slide="2.3 = 2 + ___"),
        dict(q=big("6 + 3.4 = {B}"), a="9.4", slide="6 + 3.4 = ___", calc=True),
        dict(q=big("10 − 0.5 = {B}"), a="9.5", slide="10 − 0.5 = ___", calc=True),
    ],
    intro=dict(
        vocab=[("mental", "done in your head"), ("number line", "numbers at points on a line, in order"),
               ("column method", "line up the places; start with the smallest")],
        svg=ejumps("3", [("+ 1", "4"), ("+ 0.7", "4.7"), ("+ 0.06", "4.76")]),
        rule="Look at the numbers first. Then choose: in your head, a number line, or the column method.",
        stem="I will work this out using ___ because ___.",
    ),
    ido=[
        dict(prompt="Find 3 + 1.76. Jump the ones, then the tenths, then the hundredths.",
             svg=ejumps("3", [("+ 1", "4"), ("+ 0.7", "4.7"), ("+ 0.06", "4.76")], ask=[3]), work="", a="4.76"),
        dict(prompt="Find 16 − 6.33. Subtract 6, then subtract 0.33.",
             svg=ejumps("16", [("− 6", "10"), ("− 0.33", "9.67")], ask=[1, 2], back=True), work="", a="10, then 9.67"),
    ],
    wedo=[
        dict(prompt="Find 3.1 + 8. Start with the greater number.", svg=ejumps("8", [("+ 3", "11"), ("+ 0.1", "11.1")], ask=[1, 2]), work="",
             a="11, 11.1"),
        dict(prompt="Tiny says: “8 − 2.7 = 6.3.” Is Tiny right? Explain why.", svg=ejumps("8", [("− 2", "6"), ("− 0.7", "5.3")], ask=[2], back=True),
             work=yes_no() + lines(1), a="No. 8 − 2 = 6, 6 − 0.7 = 5.3."),
        dict(prompt="Find 4.99 + 2.3. 4.99 is close to 5.", svg=None, work=big("5 + 2.3 = {B}") + big("{B} − 0.01 = {B}"),
             a="7.3. 7.3 − 0.01 = 7.29."),
        dict(prompt="Which is the best way to find 18.02 + 34.19? Circle it.", svg=None,
             work=mc(["in my head", "count on in 1s", "the column method", "count on in 0.1s"]), a="c) the column method (many exchanges)."),
    ],
    youdo=[
        dict(stars=1, prompt="Find 6 + 3.5. Jump 3, then jump 0.5.", svg=ejumps("6", [("+ 3", "9"), ("+ 0.5", "9.5")], ask=[1, 2]), work="", a="9, then 9.5"),
        dict(stars=1, prompt="Find 7 − 0.5 on the number line.", svg=ejumps("7", [("− 0.5", "6.5")], ask=[1], back=True), work="", a="6.5"),
        dict(stars=1, prompt="Find 4.2 + 3 on the number line.", svg=ejumps("4.2", [("+ 3", "7.2")], ask=[1]), work="", a="7.2"),
        dict(stars=2, prompt="Find 12 − 3.6. Subtract 3, then subtract 0.6.", svg=ejumps("12", [("− 3", "9"), ("− 0.6", "8.4")], ask=[1, 2], back=True),
             work="", a="9, then 8.4"),
        dict(stars=2, prompt="Find 5.99 + 3.2. 5.99 is close to 6.", svg=None, work=big("6 + 3.2 = {B}") + big("{B} − 0.01 = {B}"), a="9.2. 9.19."),
        dict(stars=2, prompt="Add in columns.", svg=colsub("18.02", "34.19", op="+"), work="", a="52.21"),
        MS(stars=3, prompt="Sara buys a book for QR 9.99 and a pen for QR 2.50. She pays with QR 20. 1. Find the total cost. 2. Find her change.",
           work=fr("1. QR {B}") + fr("2. QR {B}"), a="QR 10 + QR 2.50 − QR 0.01 = QR 12.49. QR 20 − QR 12.49 = QR 7.51."),
        dict(stars=3, prompt="Amir finds 9.99 + 4.5 like this: 10 + 4.5 − 0.01. Is Amir right? Explain why.", svg=None,
             work=yes_no() + big("9.99 + 4.5 = {B}") + lines(1), a="Yes. 9.99 is 0.01 less than 10, so take 0.01 off: 14.49."),
    ],
    exit=[
        dict(wide=True, prompt="Find 16 − 6.33.", work=big("16 − 6.33 = {B}"), a="9.67"),
        dict(wide=True, prompt="Find 2.99 + 1.4. 2.99 is close to 3.", work=big("3 + 1.4 = {B}") + big("{B} − 0.01 = {B}"), a="4.4. 4.39."),
    ],
)
L["student_intro"] = "In this lesson we will choose good ways to add and subtract decimals."
finish_warm(L, WARM4, "Multiplication chart for box 1; a place value chart for box 2; a number line from 6.8 to 6.9 for box 3; grid paper for box 4.")

L["guide_src"] = "Guide D · WRM Y5 · Summer · Block 3 · Step 8 · Efficient strategies for adding and subtracting decimals"
L["guide_url"] = "https://drive.google.com/file/d/1uu483eg9KmSExVoJE0Rbj16Hmc4Qosjf/view"
L["guide"] = guide(
    one="Look at the numbers first, then choose a method: in your head, jumps on a number line, or the column method: “___ is close to ___, so I can change it to ___.” “I will use ___ because ___.”",
    dnm="do not always use the column method. Whole + decimal: partition and jump. Close to a whole: round and adjust. Many exchanges: column method.",
    model="An empty number line: jump the ones, then the tenths, then the hundredths; round to the whole, then adjust.",
    avoid="Teaching one fixed method. The column method for simple calculations like 7 − 0.5.",
    strands=["multiply facts (fluency)", "decimals (last week)", "rounding (last month)", "add (last term)"],
    checks=["2.3 = 2 + 0.3.", "6 + 3.4 = 9.4.", "10 − 0.5 = 9.5."],
    gate="if counting on and back on a number line is not secure, do 6 + 3.4 on a blank line first: jump 3, then 0.4 (TA pre-teach).",
    vocab=[("mental", "done in your head"), ("number line", "numbers at points on a line"), ("column method", "line up the places; start with the smallest")],
    words=["“What do you notice about the numbers?”", "“Which method fits these numbers?”", "“Is it close to a whole?”",
           "“Jump the ones first, then the tenths.”"],
    routine="Look at the numbers → choose: in your head, number line, or columns → work it out → say “I used ___ because ___.”",
    route=["Look at the numbers: what do you notice?", "Whole + decimal: partition and jump on a number line.", "Close to a whole: round, then adjust.",
           "Start with the greater number when adding.", "Awkward numbers: the column method.", "Say which method and why."],
    ido_watch=["<b>Adds 0.7 as 7:</b> “What is the 7 worth in 1.76? 7 tenths.”", "<b>16 − 6.33 = 10.33:</b> “Subtract the 0.33 too: jump back.”"],
    talk="A says the method: “It is close to 5, so I round.” B works it out and checks with a different method. Swap.",
    wedo_watch=["<b>Agrees with Tiny (6.3):</b> “8 − 2 = 6, then take 0.7 more: 5.3.”", "<b>Adds 0.01 instead of taking it away:</b> “5 is more than 4.99. Take the extra off.”",
                "<b>Picks “in my head” for 18.02 + 34.19:</b> “How many exchanges? Columns are safer.”"],
    stuck="Use a number line: jump the whole number first, then the tenths.",
    indep="Check every student's first ★ problem within 2 minutes. Blank number lines and place value charts on every desk.",
    skip="Protect: jump on a number line; round and adjust for 4.99 and 5.99. Leave Sara and Amir (★★★) until the methods are secure.",
    exits=["16 − 6.33 = 9.67 (16 − 6, then − 0.33).", "2.99 + 1.4 = 4.39 (3 + 1.4 − 0.01)."],
    show="Show 3.1 + 8 two ways: Amir starts at 3.1, Rosie starts at 8. “Which is quicker? Why?”",
    stems="“___ is close to ___, so I can change it to ___.” “I will use ___ because ___.” “I jump ___, then ___.”",
    support="Blank number lines, a place value chart, the column tool, generic QR notes and dirham coins.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: mental, number line and column method.",
                      point="Different numbers need different methods. Look first: easy numbers in your head, jumps on a number line, awkward numbers in columns.",
                      ell="Tap your head: “mental: in my head.” Draw jumps: “number line.” Write a column: “column method.” Students echo.",
                      student="“I will use a number line because 3 is a whole number.” Choral, partner, alone.",
                      tier2="Give a blank number line strip. Jump the ones with one color and the tenths with another.",
                      watch="Using the column method for every problem. Response: “Look at the numbers first. Is there a quicker way?”")

attach(L, {
    "prereq": [
        N("In this problem we partition a decimal.", "2.3 is 2 ones and 3 tenths: 2 + 0.3.", ["Find the ones: 2.", "Find the tenths: 0.3."], "Frame: “2.3 = 2 + 0.3.”",
          "Put 2.3 in a place value chart.", "Writing 3. Response: “3 what? 3 tenths: 0.3.”", tools=[PV]),
        N("In this problem we add a whole number.", "6 + 3 = 9 ones, and the 0.4 stays: 9.4.", ["Add the ones: 6 + 3 = 9.", "Add the tenths: 9.4."], "Frame: “6 + 3.4 = 9.4.”",
          "Jump 3, then 0.4 on a number line.", "Writing 6.7 (6 + 0.4 + 0.3?). Response: “Add the ones to the ones.”", tools=[NL(6, 10, 1)]),
        N("In this problem we subtract from a whole.", "10 − 0.5: jump back half of 1 from 10: 9.5.", ["Think: 0.5 is half.", "Jump back from 10: 9.5."], "Frame: “10 − 0.5 = 9.5.”",
          "Use a number line from 9 to 10.", "Writing 10.5 or 5. Response: “Is the answer less than 10?”",
          stuck="Gate: if counting on and back is not secure, practice jumps on a blank line first.", tools=[NL(9, 10, 0.1)]),
    ],
    "ido": [
        N("In this problem we jump on a number line.", "Partition 1.76 into 1 + 0.7 + 0.06 and jump each part: 4, 4.7, 4.76.",
          ["Start at 3.", "Jump 1 one: 4.", "Jump 7 tenths: 4.7.", "Jump 6 hundredths: 4.76."], "Frame: “I jump 1, then 0.7, then 0.06.”",
          "Use a place value chart to partition 1.76.", "Jumping 7 instead of 0.7. Response: “What is the 7 worth?”",
          say="“Jump the ones first, then the tenths, then the hundredths.”", tools=[NL(3, 5, 0.1)]),
        N("In this problem we jump back.", "16 − 6 = 10 is easy. Then take the rest, 0.33, from 10: 9.67.", ["Start at 16.", "Jump back 6: 10.", "Jump back 0.33: 9.67."],
          "Frame: “16 − 6 = 10. 10 − 0.33 = 9.67.”", "Use dirham coins: 10 riyals − 33 dirhams.", "Stopping at 10. Response: “Did you take all of 6.33?”",
          say="“What do you notice about the numbers?”", tools=[NL(9, 16, 1)]),
    ],
    "wedo": [
        N("In this problem we start with the greater number.", "Adding can start with either number: 8 + 3 = 11, then + 0.1 = 11.1.", ["Start at 8.", "Jump 3: 11.", "Jump 0.1: 11.1."],
          "Frame: “I start at 8 because it is greater.”", "Use a number line.", "Writing 3.9 (3.1 + 0.8). Response: “8 is 8 ones, not 8 tenths.”", tools=[NL(8, 12, 1)]),
        N("In this problem we check Tiny.", "8 − 2 = 6, then 6 − 0.7 = 5.3. Tiny took 0.7 from 7: 6.3 is not right.", ["Jump back 2: 6.", "Jump back 0.7: 5.3.", "Write why."],
          "Frame: “Tiny is not right because ___.”", "Count back on a number line.", "Agreeing with Tiny. Response: “Check: 6.3 + 2.7 = 9. Is that 8?”", tools=[NL(5, 8, 0.1)]),
        N("In this problem we round and adjust.", "4.99 is 0.01 less than 5. 5 + 2.3 = 7.3, then take off the extra 0.01: 7.29.",
          ["Round 4.99 to 5.", "5 + 2.3 = 7.3.", "7.3 − 0.01 = 7.29."], "Frame: “4.99 is close to 5, so I add 5, then take 0.01.”",
          "Use dirham coins: QR 5 is QR 4.99 + 1 dh.", "Adding 0.01. Response: “We added 0.01 too much. Take it off.”", tools=[NL(7.2, 7.4, 0.01)]),
        N("In this problem we choose a method.", "18.02 + 34.19 has many exchanges and no whole numbers: the column method is best.", ["Look at the numbers.", "Are they easy? Close to a whole?", "Circle the column method."],
          "Read each choice aloud.", "Try it in your head: is it easy?", "Picking “in my head”. Response: “How many exchanges?”", tools=[COL(18.02, 34.19)]),
    ],
    "youdo": [
        N("In this problem we add a whole number.", "★ 6 + 3 = 9, keep the 0.5: 9.5.", ["Add the ones.", "Keep the tenths."], "Frame: “6 + 3.5 = 9.5.”", "Use a number line.",
          "Writing 6.35. Response: “Add the ones to the ones.”", tell="“Look first: a whole and a decimal.”", tools=[NL(6, 10, 0.5)]),
        N("In this problem we subtract from a whole.", "★ 7 − 0.5: jump back half: 6.5.", ["Start at 7.", "Jump back 0.5."], "Frame: “7 − 0.5 = 6.5.”",
          "Use a number line from 6 to 7.", "Writing 7.5. Response: “Subtract means the answer is less.”", tell="“0.5 is half of 1.”", tools=[NL(6, 7, 0.1)]),
        N("In this problem we jump on a number line.", "★ Jump 3 ones from 4.2: 7.2.", ["Start at 4.2.", "Jump 3."], "Frame: “4.2 + 3 = 7.2.”", "Count 5.2, 6.2, 7.2.",
          "Writing 4.5. Response: “3 is 3 ones, not 3 tenths.”", tell="“Jump the whole number.”", tools=[NL(4, 8, 1)]),
        N("In this problem we jump back.", "★★ 12 − 3 = 9, then 9 − 0.6 = 8.4.", ["Jump back 3.", "Jump back 0.6."], "Frame: “12 − 3 = 9. 9 − 0.6 = 8.4.”",
          "Use a number line.", "Writing 9.4. Response: “Take 0.6 from 9: is it more or less than 9?”", tell="“Ones first, then tenths.”", tools=[NL(8, 12, 1)]),
        N("In this problem we round and adjust.", "★★ 5.99 → 6. 6 + 3.2 = 9.2, then − 0.01 = 9.19.", ["Round to 6.", "Add.", "Take off 0.01."],
          "Frame: “5.99 is close to 6.”", "Use dirham coins.", "Writing 9.21. Response: “Did we add too much or too little?”", tell="“Take off the extra.”",
          tools=[NL(9.1, 9.3, 0.01)]),
        N("In this problem we add in columns.", "★★ Many exchanges, so columns: 2 + 9 = 11 hundredths (exchange), 0 + 1 + 1 = 2 tenths, 8 + 4 = 12 ones (exchange), 1 + 3 + 1 = 5 tens: 52.21.",
          ["Line up the points.", "Hundredths first.", "Exchange when you make 10.", "Work to the tens."], "Frame: “I exchange 10 hundredths for 1 tenth.”",
          "Use place value counters.", "Forgetting an exchange. Response: “Is the column 10 or more?”", tell="“Line up the decimal points.”", tools=[COL(18.02, 34.19)]),
        N("In this problem we solve a 2-step problem.", "★★★ Total: QR 9.99 is close to QR 10: 10 + 2.50 − 0.01 = 12.49. Change: 20 − 12.49 = 7.51.",
          ["1. Add the 2 prices.", "2. Subtract from QR 20."], "Frame: “The total is QR ___. The change is QR ___.”", "Use generic QR notes and dh coins.",
          "Stopping at the total. Response: “What does she get back?”", tell="“Step 1: total. Step 2: change.”",
          reveals="Chooses methods in a money problem. Skip if overloaded.", tools=[{"k": "money", "currency": "QR"}]),
        N("In this problem we explain why.", "★★★ 9.99 is 0.01 less than 10, so 10 + 4.5 is 0.01 too much: take it off. 14.49.",
          ["Round 9.99 to 10.", "10 + 4.5 = 14.5.", "14.5 − 0.01 = 14.49.", "Write why it works."], "Frame: “Amir is right because 9.99 is 0.01 less than 10.”",
          "Use dirham coins.", "Saying Amir is wrong. Response: “Check with the column method.”", tell="“Close to a whole: round, then adjust.”",
          reveals="Explains round and adjust. Skip if overloaded.", tools=[NL(14.4, 14.6, 0.01)]),
    ],
    "exit": [
        N("In this problem we subtract.", "16 − 6 = 10, 10 − 0.33 = 9.67.", ["Jump back 6, then 0.33."], "Read it aloud.", "Allow a number line.",
          "Writing 10.33. Note it; reteach the 2 jumps.", reveals="Partitions to subtract."),
        N("In this problem we round and adjust.", "3 + 1.4 = 4.4, 4.4 − 0.01 = 4.39.", ["Round, add, adjust."], "Read it aloud.", "Allow dirham coins.",
          "Writing 4.41. Note it for tomorrow.", reveals="Rounds and adjusts."),
    ],
})
big_boxes(L)
finish(L)
