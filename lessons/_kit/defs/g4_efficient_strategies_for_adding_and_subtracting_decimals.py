"""G4 · Efficient strategies for adding and subtracting decimals.
Sources: WRM Y5 Summer Block 3 (Decimals) Step 8 teaching slides, worksheet, answers, TA pre-teach and its Guide D
teaching guide (Curriculum Hub). Look at the numbers before choosing a method: a whole number and a decimal can be
broken apart and counted on or back on an empty number line (3 + 1.76: + 0.06, + 0.7, + 1); a number close to a whole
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
    calc("845 − 321 =", "524", "Subtract", "last week"),
    Wm(big("Round 682 to the nearest 10.") + big("{B}"), "680", "Round 682 to the nearest 10.", "Rounding", "last month"),
    calc("406 + 295 =", "701", "Add", "last term"),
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
        svg=ejumps("3", [("+ 0.06", "3.06"), ("+ 0.7", "3.76"), ("+ 1", "4.76")]),
        rule="Look at the numbers first. Then choose: in your head, a number line, or the column method.",
        stem="I will work this out using ___ because ___.",
    ),
    ido=[
        dict(prompt="Find 3 + 1.76. Jump the hundredths, then the tenths, then the ones.",
             svg=ejumps("3", [("+ 0.06", "3.06"), ("+ 0.7", "3.76"), ("+ 1", "4.76")], ask=[3]), work="", a="4.76"),
        dict(prompt="Find 16 − 6.33. Subtract 0.33, then subtract 6.",
             svg=ejumps("16", [("− 0.33", "15.67"), ("− 6", "9.67")], ask=[1, 2], back=True), work="", a="15.67, then 9.67"),
    ],
    wedo=[
        dict(prompt="Find 3.1 + 8. Start with the greater number.", svg=ejumps("8", [("+ 0.1", "8.1"), ("+ 3", "11.1")], ask=[1, 2]), work="",
             a="8.1, 11.1"),
        dict(prompt="Dhiyab says: “8 − 2.7 = 6.3.” Is Dhiyab right? Explain why.", svg=ejumps("8", [("− 0.7", "7.3"), ("− 2", "5.3")], ask=[2], back=True),
             work=yes_no() + lines(1), a="No. 8 − 0.7 = 7.3, 7.3 − 2 = 5.3."),
        dict(prompt="Find 4.99 + 2.3. 4.99 is close to 5.", svg=None, work=big("5 + 2.3 = {B}") + big("{B} − 0.01 = {B}"),
             a="7.3. 7.3 − 0.01 = 7.29."),
        dict(prompt="Which is the best way to find 18.02 + 34.19? Circle it.", svg=None,
             work=mc(["in my head", "count on in 1s", "the column method", "count on in 0.1s"]), a="c) the column method (many exchanges)."),
    ],
    youdo=[
        dict(stars=1, prompt="Find 6 + 3.5. Jump 0.5, then jump 3.", svg=ejumps("6", [("+ 0.5", "6.5"), ("+ 3", "9.5")], ask=[1, 2]), work="", a="6.5, then 9.5"),
        dict(stars=1, prompt="Find 7 − 0.5 on the number line.", svg=ejumps("7", [("− 0.5", "6.5")], ask=[1], back=True), work="", a="6.5"),
        dict(stars=1, prompt="Find 4.2 + 3 on the number line.", svg=ejumps("4.2", [("+ 3", "7.2")], ask=[1]), work="", a="7.2"),
        dict(stars=2, prompt="Find 12 − 3.6. Subtract 0.6, then subtract 3.", svg=ejumps("12", [("− 0.6", "11.4"), ("− 3", "8.4")], ask=[1, 2], back=True),
             work="", a="11.4, then 8.4"),
        dict(stars=2, prompt="Find 5.99 + 3.2. 5.99 is close to 6.", svg=None, work=big("6 + 3.2 = {B}") + big("{B} − 0.01 = {B}"), a="9.2. 9.19."),
        dict(stars=2, prompt="Add in columns.", svg=colsub("27.46", "15.87", op="+"), work="", a="43.33"),
        MS(stars=3, prompt="Sara buys a book for QR 9.99 and a pen for QR 2.50. She pays with QR 20. 1. Find the total cost. 2. Find her change.",
           work=fr("1. QR {B}") + fr("2. QR {B}"), a="QR 10 + QR 2.50 − QR 0.01 = QR 12.49. QR 20 − QR 12.49 = QR 7.51."),
        dict(stars=3, prompt="Amir finds 9.99 + 4.5 like this: 10 + 4.5 − 0.01. Is Amir right? Explain why.", svg=None,
             work=yes_no() + big("9.99 + 4.5 = {B}") + lines(1), a="Yes. 9.99 is 0.01 less than 10, so take 0.01 off: 14.49."),
    ],
    exit=[
        dict(wide=True, prompt="Find 15 − 4.25.", work=big("15 − 4.25 = {B}"), a="10.75"),
        dict(wide=True, prompt="Find 2.99 + 1.4. 2.99 is close to 3.", work=big("3 + 1.4 = {B}") + big("{B} − 0.01 = {B}"), a="4.4. 4.39."),
    ],
)
L["student_intro"] = "In this lesson we will choose good ways to add and subtract decimals."
finish_warm(L, WARM4, "Multiplication chart for box 1; base 10 blocks for box 2; a number line from 680 to 690 for box 3; grid paper for box 4.")

L["guide_src"] = "Guide D · WRM Y5 · Summer · Block 3 · Step 8 · Efficient strategies for adding and subtracting decimals"
L["guide_url"] = "https://drive.google.com/file/d/1uu483eg9KmSExVoJE0Rbj16Hmc4Qosjf/view"
L["guide"] = guide(
    one="Look at the numbers first, then choose a method: in your head, jumps on a number line, or the column method: “___ is close to ___, so I can change it to ___.” “I will use ___ because ___.”",
    dnm="do not always use the column method. Whole + decimal: break apart and jump. Close to a whole: round and adjust. Many exchanges: column method.",
    model="An empty number line: jump the hundredths, then the tenths, then the ones; round to the whole, then adjust.",
    avoid="Teaching one fixed method. The column method for simple calculations like 7 − 0.5.",
    strands=["multiply facts (fluency)", "subtract (last week)", "rounding (last month)", "add (last term)"],
    checks=["2.3 = 2 + 0.3.", "6 + 3.4 = 9.4.", "10 − 0.5 = 9.5."],
    gate="if counting on and back on a number line is not secure, do 6 + 3.4 on a blank line first: jump 0.4, then 3 (instructional assistant pre-teach).",
    vocab=[("mental", "done in your head"), ("number line", "numbers at points on a line"), ("column method", "line up the places; start with the smallest")],
    words=["“What do you notice about the numbers?”", "“Which method fits these numbers?”", "“Is it close to a whole?”",
           "“Jump the tenths first, then the ones.”"],
    routine="Look at the numbers → choose: in your head, number line, or columns → work it out → say “I used ___ because ___.”",
    route=["Look at the numbers: what do you notice?", "Whole + decimal: break apart and jump on a number line.", "Close to a whole: round, then adjust.",
           "Start with the greater number when adding.", "Awkward numbers: the column method.", "Say which method and why."],
    ido_watch=["<b>Adds 0.7 as 7:</b> “What is the 7 worth in 1.76? 7 tenths.”", "<b>16 − 6.33 = 10.33:</b> “Subtract the 0.33 too: jump back.”"],
    talk="A says the method: “It is close to 5, so I round.” B works it out and checks with a different method. Swap.",
    wedo_watch=["<b>Agrees with Dhiyab (6.3):</b> “8 − 0.7 = 7.3, then take 2 more: 5.3.”", "<b>Adds 0.01 instead of taking it away:</b> “5 is more than 4.99. Take the extra off.”",
                "<b>Picks “in my head” for 18.02 + 34.19:</b> “How many exchanges? Columns are safer.”"],
    stuck="Use a number line: jump the tenths first, then the whole number.",
    indep="Check every student's first ★ problem within 2 minutes. Blank number lines and place value charts on every desk.",
    skip="Protect: jump on a number line; round and adjust for 4.99 and 5.99. Leave Sara and Amir (★★★) until the methods are secure.",
    exits=["15 − 4.25 = 10.75 (15 − 0.25, then − 4).", "2.99 + 1.4 = 4.39 (3 + 1.4 − 0.01)."],
    show="Show 3.1 + 8 two ways: Amir starts at 3.1, Reem starts at 8. “Which is quicker? Why?”",
    stems="“___ is close to ___, so I can change it to ___.” “I will use ___ because ___.” “I jump ___, then ___.”",
    support="Blank number lines, a place value chart, the column tool, generic QR notes and dirham coins.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: mental, number line and column method.",
                      point="Different numbers need different methods. Look first: easy numbers in your head, jumps on a number line, awkward numbers in columns.",
                      ell="Tap your head: “mental: in my head.” Draw jumps: “number line.” Write a column: “column method.” Students echo.",
                      student="“I will use a number line because 3 is a whole number.” Choral, partner, alone.",
                      tier2="Give a blank number line strip. Jump the tenths with one color and the ones with another.",
                      watch="Using the column method for every problem. Response: “Look at the numbers first. Is there a quicker way?”")

attach(L, {
    "prereq": [
        N("In this problem we break apart a decimal.", "2.3 is 2 ones and 3 tenths: 2 + 0.3.", ["Find the ones: 2.", "Find the tenths: 0.3."], "Frame: “2.3 = 2 + 0.3.”",
          "Put 2.3 in a place value chart.", "Writing 3. Response: “3 what? 3 tenths: 0.3.”", tools=[{"k": "pvchart", "cols": ["O", "t"], "digits": "2.3"}]),
        N("In this problem we add a whole number.", "Add the 0.4 first: 6 + 0.4 = 6.4. Then 6.4 + 3 = 9.4.", ["Add the tenths: 6 + 0.4 = 6.4.", "Add the ones: 6.4 + 3 = 9.4."], "Frame: “6 + 3.4 = 9.4.”",
          "Jump 0.4, then 3 on a number line.", "Writing 6.7 (6 + 0.4 + 0.3?). Response: “Add the ones to the ones.”", tools=[NL(6, 10, 1)]),
        N("In this problem we subtract from a whole.", "10 − 0.5: jump back half of 1 from 10: 9.5.", ["Think: 0.5 is half.", "Jump back from 10: 9.5."], "Frame: “10 − 0.5 = 9.5.”",
          "Use a number line from 9 to 10.", "Writing 10.5 or 5. Response: “Is the answer less than 10?”",
          stuck="Gate: if counting on and back is not secure, practice jumps on a blank line first.", tools=[NL(9, 10, 0.1)]),
    ],
    "ido": [
        N("In this problem we jump on a number line.", "Break apart 1.76 into 1 + 0.7 + 0.06. Jump the smallest part first: 3.06, 3.76, 4.76.",
          ["Start at 3.", "Jump 6 hundredths: 3.06.", "Jump 7 tenths: 3.76.", "Jump 1 one: 4.76."], "Frame: “I jump 0.06, then 0.7, then 1.”",
          "Use a place value chart to break apart 1.76.", "Jumping 7 instead of 0.7. Response: “What is the 7 worth?”",
          say="“Jump the hundredths first, then the tenths, then the ones.”", tools=[NL(3, 5, 0.1)]),
        N("In this problem we jump back.", "Take 0.33 first: 16 − 0.33 = 15.67. Then 15.67 − 6 = 9.67.", ["Start at 16.", "Jump back 0.33: 15.67.", "Jump back 6: 9.67."],
          "Frame: “16 − 6 = 10. 10 − 0.33 = 9.67.”", "Use dirham coins: 10 riyals − 33 dirhams.", "Stopping at 10. Response: “Did you take all of 6.33?”",
          say="“What do you notice about the numbers?”", tools=[NL(9, 16, 1)]),
    ],
    "wedo": [
        N("In this problem we start with the greater number.", "Adding can start with either number: 8 + 0.1 = 8.1, then + 3 = 11.1.", ["Start at 8.", "Jump 0.1: 8.1.", "Jump 3: 11.1."],
          "Frame: “I start at 8 because it is greater.”", "Use a number line.", "Writing 3.9 (3.1 + 0.8). Response: “8 is 8 ones, not 8 tenths.”", tools=[NL(8, 12, 1)]),
        N("In this problem we check Dhiyab.", "8 − 0.7 = 7.3, then 7.3 − 2 = 5.3. Dhiyab took 0.7 from 7: 6.3 is not right.", ["Jump back 0.7: 7.3.", "Jump back 2: 5.3.", "Write why."],
          "Frame: “Dhiyab is not right because ___.”", "Count back on a number line.", "Agreeing with Dhiyab. Response: “Check: 6.3 + 2.7 = 9. Is that 8?”", tools=[NL(5, 8, 0.1)]),
        N("In this problem we round and adjust.", "4.99 is 0.01 less than 5. 5 + 2.3 = 7.3, then take off the extra 0.01: 7.29.",
          ["Round 4.99 to 5.", "5 + 2.3 = 7.3.", "7.3 − 0.01 = 7.29."], "Frame: “4.99 is close to 5, so I add 5, then take 0.01.”",
          "Use dirham coins: QR 5 is QR 4.99 + 1 dh.", "Adding 0.01. Response: “We added 0.01 too much. Take it off.”", tools=[NL(7.2, 7.4, 0.01)]),
        N("In this problem we choose a method.", "18.02 + 34.19 has many exchanges and no whole numbers: the column method is best.", ["Look at the numbers.", "Are they easy? Close to a whole?", "Circle the column method."],
          "Read each choice aloud.", "Try it in your head: is it easy?", "Picking “in my head”. Response: “How many exchanges?”", tools=[COL(18.02, 34.19)]),
    ],
    "youdo": [
        N("In this problem we add a whole number.", "★ 6 + 0.5 = 6.5, then 6.5 + 3 = 9.5.", ["Add the tenths: 6 + 0.5 = 6.5.", "Add the ones: 6.5 + 3 = 9.5."], "Frame: “6 + 3.5 = 9.5.”", "Use a number line.",
          "Writing 6.35. Response: “Add the ones to the ones.”", tell="“Look first: a whole and a decimal.”", tools=[NL(6, 10, 0.5)]),
        N("In this problem we subtract from a whole.", "★ 7 − 0.5: jump back half: 6.5.", ["Start at 7.", "Jump back 0.5."], "Frame: “7 − 0.5 = 6.5.”",
          "Use a number line from 6 to 7.", "Writing 7.5. Response: “Subtract means the answer is less.”", tell="“0.5 is half of 1.”", tools=[NL(6, 7, 0.1)]),
        N("In this problem we jump on a number line.", "★ Jump 3 ones from 4.2: 7.2.", ["Start at 4.2.", "Jump 3."], "Frame: “4.2 + 3 = 7.2.”", "Count 5.2, 6.2, 7.2.",
          "Writing 4.5. Response: “3 is 3 ones, not 3 tenths.”", tell="“Jump the whole number.”", tools=[NL(4, 8, 1)]),
        N("In this problem we jump back.", "★★ 12 − 0.6 = 11.4, then 11.4 − 3 = 8.4.", ["Jump back 0.6.", "Jump back 3."], "Frame: “12 − 0.6 = 11.4. 11.4 − 3 = 8.4.”",
          "Use a number line.", "Writing 9.4. Response: “12 take away 3 is 9. We take away 0.6 too: is it more or less than 9?”", tell="“Tenths first, then ones.”", tools=[NL(8, 12, 1)]),
        N("In this problem we round and adjust.", "★★ 5.99 → 6. 6 + 3.2 = 9.2, then − 0.01 = 9.19.", ["Round to 6.", "Add.", "Take off 0.01."],
          "Frame: “5.99 is close to 6.”", "Use dirham coins.", "Writing 9.21. Response: “Did we add too much or too little?”", tell="“Take off the extra.”",
          tools=[NL(9.1, 9.3, 0.01)]),
        N("In this problem we add in columns.", "★★ Many exchanges, so columns: 6 + 7 = 13 hundredths (exchange), 4 + 8 + 1 = 13 tenths (exchange), 7 + 5 + 1 = 13 ones (exchange), 2 + 1 + 1 = 4 tens: 43.33.",
          ["Line up the points.", "Hundredths first.", "Exchange when you make 10.", "Work to the tens."], "Frame: “I exchange 10 hundredths for 1 tenth.”",
          "Use place value counters.", "Forgetting an exchange. Response: “Is the column 10 or more?”", tell="“Line up the decimal points.”", tools=[COL(27.46, 15.87)]),
        N("In this problem we solve a 2-step problem.", "★★★ Total: QR 9.99 is close to QR 10: 10 + 2.50 − 0.01 = 12.49. Change: 20 − 12.49 = 7.51.",
          ["1. Add the 2 prices.", "2. Subtract from QR 20."], "Frame: “The total is QR ___. The change is QR ___.”", "Use generic QR notes and dh coins.",
          "Stopping at the total. Response: “What does she get back?”", tell="“Step 1: total. Step 2: change.”",
          reveals="Chooses methods in a money problem. Skip if overloaded.", tools=[{"k": "coins", "bills": [10, 10], "price": "QR 12.49"}]),
        N("In this problem we explain why.", "★★★ 9.99 is 0.01 less than 10, so 10 + 4.5 is 0.01 too much: take it off. 14.49.",
          ["Round 9.99 to 10.", "10 + 4.5 = 14.5.", "14.5 − 0.01 = 14.49.", "Write why it works."], "Frame: “Amir is right because 9.99 is 0.01 less than 10.”",
          "Use dirham coins.", "Saying Amir is wrong. Response: “Check with the column method.”", tell="“Close to a whole: round, then adjust.”",
          reveals="Explains round and adjust. Skip if overloaded.", tools=[NL(14.4, 14.6, 0.01)]),
    ],
    "exit": [
        N("In this problem we subtract.", "15 − 0.25 = 14.75, 14.75 − 4 = 10.75.", ["Jump back 0.25, then 4."], "Read it aloud.", "Allow a number line.",
          "Writing 11.25. Note it; reteach the 2 jumps.", reveals="Breaks apart to subtract.", tools=[NL(10, 15, 1)]),
        N("In this problem we round and adjust.", "3 + 1.4 = 4.4, 4.4 − 0.01 = 4.39.", ["Round, add, adjust."], "Read it aloud.", "Allow dirham coins.",
          "Writing 4.41. Note it for tomorrow.", reveals="Rounds and adjusts.", tools=[NL(4.3, 4.5, 0.01)]),
    ],
})
from lessons import _gd as _gd0


def sup(c, v, say, tools):
    return dict(concrete=c, visual=v, say=say, tools=tools)


PVD = lambda n, cols=("O", "t", "h"): {"k": "pvchart", "cols": list(cols), "digits": n}
DC = "Place value counters (1, 0.1, 0.01) on a chart."
SUP = {
    "prereq": [
        sup([DC, "Make 2.3: 2 ones and 3 tenths.", "Move the 2 ones to one side."], ["Number line 2 to 3: 2.3 is 3 tenths past 2."], "“2.3 is 2 and 3 tenths.”", [PVD("2.3", ("O", "t"))]),
        sup([DC, "Make 6; add 4 tenths, then 3 ones."], ["Number line: from 6 jump 0.4, then 3."], "“Ones add to ones.”", [PVD("9.4", ("O", "t")), NL(3, 10, 1)]),
        sup(["Decimal grid as 1 whole: 10 wholes, take away half of one."], ["Number line 9 to 10: jump back 0.5 from 10."], "“0.5 is half of 1.”", [NL(9, 10, 0.1), {"k": "decimalgrid", "shaded": 50}]),
    ],
    "ido": [
        sup([DC, "Make 3. Add 6 hundredths, then 7 tenths, then 1 one."], ["Draw 3 jumps on an empty line: + 0.06, + 0.7, + 1."], "“Break apart 1.76 and add one part at a time.”",
            [PVD("1.76"), {"k": "numberline", "from": 3, "to": 5, "step": 0.1, "decimals": 2, "open": True, "jumps": [[3, 3.06, "+ 0.06"], [3.06, 3.76, "+ 0.7"], [3.76, 4.76, "+ 1"]]}]),
        sup(["Play money: QR 16. Take 33 dirhams, then QR 6."], ["Empty line: jump back 0.33, then 6."], "“Take the small part first, then the 6.”",
            [{"k": "coins", "bills": [10, 5, 1], "price": "QR 6.33"}, {"k": "numberline", "from": 9, "to": 16, "open": True, "jumps": [[16, 15.67, "− 0.33"], [15.67, 9.67, "− 6"]]}]),
    ],
    "wedo": [
        sup([DC, "Make 8; add 1 tenth, then 3 ones."], ["Empty line from 8: + 0.1, + 3."], "“Start with the greater number.”", [{"k": "numberline", "from": 8, "to": 12, "open": True, "jumps": [[8, 8.1, "+ 0.1"], [8.1, 11.1, "+ 3"]]}]),
        sup(["Play money: QR 8. Take 70 dirhams, then QR 2."], ["Empty line from 8: − 0.7, − 2."], "“Take away all of 2.7, not 2.3.”", [{"k": "numberline", "from": 5, "to": 8, "open": True, "jumps": [[8, 7.3, "− 0.7"], [7.3, 5.3, "− 2"]]}]),
        sup(["Play money: QR 4.99 is QR 5 less 1 dirham.", "Add QR 2.30 to QR 5, then give back 1 dirham."], ["Empty line: 5 + 2.3 = 7.3, jump back 0.01."], "“We added 1 dirham too much; take it off.”",
            [{"k": "coins", "bills": [5, 1, 1], "coins": [0.25, 0.05], "total": True}, NL(7.2, 7.4, 0.01)]),
        sup([DC, "Make 18.02 and 34.19: count the exchanges (hundredths, ones)."], ["Write it in columns with the points lined up."], "“Many exchanges: the column method is safest.”", [COL(18.02, 34.19)]),
    ],
    "youdo": [
        sup([DC, "Make 6; add 5 tenths, then 3 ones."], ["Empty line from 6: + 0.5, + 3."], "“Tenths first, then ones.”", [{"k": "numberline", "from": 6, "to": 10, "open": True, "jumps": [[6, 6.5, "+ 0.5"], [6.5, 9.5, "+ 3"]]}]),
        sup(["7 wholes (decimal grids); take half of one."], ["Number line 6 to 7: jump back 0.5."], "“Half of 1 is 0.5.”", [NL(6, 7, 0.1)]),
        sup([DC, "Make 4.2; add 3 ones."], ["Empty line from 4.2: + 3."], "“3 is 3 ones.”", [NL(4, 8, 1)]),
        sup(["Play money: QR 12. Take 60 dirhams, then QR 3."], ["Empty line: − 0.6, − 3."], "“Tenths first, then ones.”", [{"k": "numberline", "from": 8, "to": 12, "open": True, "jumps": [[12, 11.4, "− 0.6"], [11.4, 8.4, "− 3"]]}]),
        sup(["Play money: QR 5.99 is QR 6 less 1 dirham; add QR 3.20, give back 1 dirham."], ["Empty line: 6 + 3.2 = 9.2, back 0.01."], "“Round, add, then adjust.”", [NL(9.1, 9.3, 0.01)]),
        sup([DC, "Make 27.46 and 15.87; join each column, exchanging 10 for 1."], ["Columns with the points lined up."], "“Exchange when a column makes 10 or more.”", [COL(27.46, 15.87)]),
        sup(["Play money: QR 10 less 1 dirham plus QR 2.50 = QR 12.49.", "Pay QR 20; count on to find the change."], ["Bar model: QR 20 = QR 12.49 + change."], "“Step 1: total. Step 2: change.”",
            [{"k": "coins", "bills": [10, 10], "price": "QR 12.49"}, {"k": "barmodel", "mode": "partwhole", "whole": 20, "parts": [12.49, "?"], "unit": "QR", "answer": 7.51}]),
        sup(["Play money: QR 9.99 + QR 4.50; swap QR 9.99 for QR 10 and give back 1 dirham."], ["Empty line: 10 + 4.5 = 14.5, back 0.01."], "“9.99 is 0.01 less than 10.”", [NL(14.4, 14.6, 0.01)]),
    ],
    "exit": [
        sup(["Play money: QR 15. Take 25 dirhams, then QR 4."], ["Empty line: − 0.25, − 4."], "“Take the decimal part first, then the whole number.”", [{"k": "numberline", "from": 10, "to": 15, "open": True, "jumps": [[15, 14.75, "− 0.25"], [14.75, 10.75, "− 4"]]}]),
        sup(["Play money: QR 2.99 is QR 3 less 1 dirham."], ["Empty line: 3 + 1.4 = 4.4, back 0.01."], "“Round, add, adjust.”", [NL(4.3, 4.5, 0.01)]),
    ],
}
for sec, lst in SUP.items():
    assert len(lst) == len(L[sec]), (sec, len(lst))
    for p, sp in zip(L[sec], lst):
        p["guide"] = gd(**{**p["guide"].kw, "support": sp})

L["warm4_guides"] = [
    _gd0(intro="In this box we multiply 6 × 8.", steps=["5 × 8 = 40.", "1 more 8: 48."], point="6 eights is 5 eights and 1 more eight.", ell="Frame: “6 × 8 = 48.”",
         tier2="Multiplication chart: row 6, column 8.", watch="Writing 42 or 46. Response: “40 and 8 more.”", tools=[{"k": "multchart", "hit": [6, 8]}],
         support=sup(["6 rows of 8 counters; cover 1 row: 40."], ["Draw a 6 by 8 array."], "“40 + 8 = 48.”", [{"k": "array", "rows": 6, "cols": 8, "showTotal": True}])),
    _gd0(intro="In this box we subtract 845 − 321.", steps=["Ones: 5 − 1 = 4.", "Tens: 4 − 2 = 2.", "Hundreds: 8 − 3 = 5. Answer 524."], point="Subtract each place: no exchanges here.",
         ell="Frame: “845 − 321 = 524.”", tier2="Base 10 blocks.", watch="Adding a column. Response: “Take away in every column.”", tools=[{"k": "column", "op": "-", "a": 845, "b": 321}],
         support=sup(["Base 10: build 845; take away 3 flats, 2 rods, 1 cube."], ["Bar model: 845 whole, 321 one part."], "“Take away each place.”", [{"k": "pvchart", "digits": 845}])),
    _gd0(intro="In this box we round 682 to the nearest 10.", steps=["682 is between 680 and 690.", "Halfway is 685.", "682 is below 685: 680."], point="We round to the nearer ten.",
         ell="Frame: “682 rounds to 680.”", tier2="Number line 680 to 690.", watch="Writing 690. Response: “Which ten is nearer?”", tools=[{"k": "numberline", "from": 680, "to": 690, "marks": [682, 685]}],
         support=sup(["Base 10: 68 tens and 2 ones; nearer 68 tens or 69 tens?"], ["Number line 680 to 690; mark 682."], "“682 is closer to 680.”", [{"k": "numberline", "from": 680, "to": 690, "marks": [682, 685]}])),
    _gd0(intro="In this box we add 406 + 295.", steps=["Ones: 6 + 5 = 11: write 1, exchange 1 ten.", "Tens: 0 + 9 + 1 = 10: write 0, exchange 1 hundred.", "Hundreds: 4 + 2 + 1 = 7. Answer 701."],
         point="10 ones make a ten and 10 tens make a hundred.", ell="Frame: “406 + 295 = 701.”", tier2="Base 10 blocks.", watch="Writing 691 or 611. Response: “Two exchanges.”",
         tools=[{"k": "column", "op": "+", "a": 406, "b": 295}],
         support=sup(["Base 10: build 406 and 295; join and exchange twice."], ["Number line: 406 + 300 = 706, back 5 = 701."], "“295 is close to 300.”", [{"k": "numberline", "from": 400, "to": 710, "open": True, "jumps": [[406, 706, "+ 300"], [706, 701, "− 5"]]}])),
]

big_boxes(L)
finish(L)


# ---- best tools (BESTTOOLS.md, Tim 27 Nov): 2-3 ranked tools per problem, pre-loaded; support card concrete/visual tools ----
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "hit": [6, 8]}, {"k": "array", "rows": 6, "cols": 8, "showTotal": True}, {"k": "column", "op": "x", "a": "6", "b": "8"}],
        [{"k": "column", "op": "-", "a": 845, "b": 321}, {"k": "base10", "a": 845, "b": 321, "op": "-"}, {"k": "pvchart", "digits": 845}],
        [{"k": "numberline", "from": 680, "to": 690, "marks": [682, 685]}, {"k": "pvchart", "digits": 682}],
        [{"k": "column", "op": "+", "a": 406, "b": 295}, {"k": "base10", "a": 406, "b": 295, "op": "+"}, {"k": "pvchart", "digits": "406"}],
    ],
    "prereq": [
        [{"k": "pvchart", "cols": ["O", "t"], "digits": "2.3"}, {"k": "zoomline", "n": "2.3", "from": 2, "to": 3, "levels": 1}],
        [{"k": "numberline", "from": 6, "to": 10, "step": 1, "labels": "all"}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [6, "3.4"], "answer": "9.4"}, {"k": "pvchart", "cols": ["O", "t"], "digits": "9.4"}],
        [{"k": "numberline", "from": 9, "to": 10, "step": 0.1, "labels": "all"}, {"k": "decimalgrid", "shaded": 50}, {"k": "barmodel", "mode": "partwhole", "whole": 10, "parts": ["0.5", "?"], "answer": "9.5"}],
    ],
    "ido": [
        [{"k": "numberline", "from": 3, "to": 5, "step": 0.1, "labels": "all"}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [3, "1.76"], "answer": "4.76"}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "1.76"}],
        [{"k": "numberline", "from": 9, "to": 16, "step": 1, "labels": "all"}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [10, 5, 1], "answer": 16}, {"k": "pvchart", "digits": "16"}],
    ],
    "wedo": [
        [{"k": "numberline", "from": 8, "to": 12, "step": 1, "labels": "all"}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": ["3.1", 8], "answer": "11.1"}, {"k": "pvchart", "digits": "3.1"}],
        [{"k": "numberline", "from": 5, "to": 8, "step": 0.1, "labels": "all"}, {"k": "barmodel", "mode": "partwhole", "whole": 8, "parts": ["2.7", "?"], "answer": "5.3"}, {"k": "pvchart", "digits": "8"}],
        [{"k": "numberline", "from": 7.2, "to": 7.4, "step": 0.01, "labels": "all"}, {"k": "decimalgrid", "shaded": 30}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [5, 1, 1], "answer": 7}],
        [{"k": "column", "a": 18.02, "b": 34.19, "op": "+"}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": ["18.02", "34.19"], "answer": "52.21"}, {"k": "pvchart", "digits": "18.02"}],
    ],
    "youdo": [
        [{"k": "numberline", "from": 6, "to": 10, "step": 0.5, "labels": "all"}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [6, "3.5"], "answer": "9.5"}, {"k": "pvchart", "digits": "6"}],
        [{"k": "numberline", "from": 6, "to": 7, "step": 0.1, "labels": "all"}, {"k": "barmodel", "mode": "partwhole", "whole": 7, "parts": ["0.5", "?"], "answer": "6.5"}, {"k": "pvchart", "digits": "7"}],
        [{"k": "numberline", "from": 4, "to": 8, "step": 1, "labels": "all"}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": ["4.2", 3], "answer": "7.2"}, {"k": "pvchart", "digits": "4.2"}],
        [{"k": "numberline", "from": 8, "to": 12, "step": 1, "labels": "all"}, {"k": "barmodel", "mode": "partwhole", "whole": 12, "parts": ["3.6", "?"], "answer": "8.4"}, {"k": "pvchart", "digits": "12"}],
        [{"k": "numberline", "from": 9.1, "to": 9.3, "step": 0.01, "labels": "all"}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": ["5.99", "3.2"], "answer": "9.19"}, {"k": "pvchart", "digits": "5.99"}],
        [{"k": "column", "a": 27.46, "b": 15.87, "op": "+"}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": ["27.46", "15.87"], "answer": "43.33"}, {"k": "pvchart", "digits": "27.46"}],
        [{"k": "coins", "bills": [10, 10], "price": "QR 12.49"}, {"k": "barmodel", "mode": "partwhole", "whole": 20, "parts": [12.49, "?"], "unit": "QR", "answer": 7.51}],
        [{"k": "numberline", "from": 14.4, "to": 14.6, "step": 0.01, "labels": "all"}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": ["9.99", "4.5"], "answer": "14.49"}, {"k": "pvchart", "digits": "9.99"}],
    ],
    "exit": [
        [{"k": "numberline", "from": 10, "to": 15, "step": 1, "labels": "all"}, {"k": "barmodel", "mode": "partwhole", "whole": 15, "parts": ["4.25", "?"], "answer": "10.75"}, {"k": "pvchart", "digits": "15"}],
        [{"k": "numberline", "from": 4.3, "to": 4.5, "step": 0.01, "labels": "all"}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": ["2.99", "1.4"], "answer": "4.39"}, {"k": "pvchart", "digits": "2.99"}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "array", "rows": 6, "cols": 8, "showTotal": True}, {"k": "array", "rows": 6, "cols": 8, "showTotal": True}),
        ([{"k": "base10", "a": 845, "b": 321, "op": "-"}, {"k": "pvchart", "digits": 845}], {"k": "barmodel", "mode": "partwhole", "whole": 845, "parts": [321, "?"], "answer": 524}),
        ({"k": "pvchart", "digits": 682}, {"k": "numberline", "from": 680, "to": 690, "marks": [682, 685]}),
        ([{"k": "base10", "a": 406, "b": 295, "op": "+"}, {"k": "pvchart", "digits": "406"}], {"k": "numberline", "from": 400, "to": 710, "open": True, "jumps": [[406, 706, "+ 300"], [706, 701, "− 5"]]}),
    ],
    "prereq": [
        ({"k": "pvchart", "cols": ["O", "t"], "digits": "2.3"}, [{"k": "zoomline", "n": "2.3", "from": 2, "to": 3, "levels": 1}, {"k": "pvchart", "cols": ["O", "t"], "digits": "2.3"}]),
        ({"k": "pvchart", "cols": ["O", "t"], "digits": "9.4"}, {"k": "numberline", "from": 3, "to": 10, "step": 1, "labels": "all"}),
        ({"k": "numberline", "from": 9, "to": 10, "step": 0.1, "labels": "all"}, {"k": "numberline", "from": 9, "to": 10, "step": 0.1, "labels": "all"}),
    ],
    "ido": [
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": "1.76"}, {"k": "numberline", "from": 3, "to": 5, "step": 0.1, "decimals": 2, "open": True, "jumps": [[3, 3.06, "+ 0.06"], [3.06, 3.76, "+ 0.7"], [3.76, 4.76, "+ 1"]]}),
        ({"k": "coins", "bills": [10, 5, 1], "price": "QR 6.33"}, {"k": "numberline", "from": 9, "to": 16, "open": True, "jumps": [[16, 15.67, "− 0.33"], [15.67, 9.67, "− 6"]]}),
    ],
    "wedo": [
        ({"k": "pvchart", "digits": "3.1"}, {"k": "numberline", "from": 8, "to": 12, "open": True, "jumps": [[8, 8.1, "+ 0.1"], [8.1, 11.1, "+ 3"]]}),
        ({"k": "numberline", "from": 5, "to": 8, "open": True, "jumps": [[8, 7.3, "− 0.7"], [7.3, 5.3, "− 2"]]}, {"k": "numberline", "from": 5, "to": 8, "open": True, "jumps": [[8, 7.3, "− 0.7"], [7.3, 5.3, "− 2"]]}),
        ({"k": "coins", "bills": [5, 1, 1], "coins": [0.25, 0.05], "total": True}, {"k": "numberline", "from": 7.2, "to": 7.4, "step": 0.01, "labels": "all"}),
        ({"k": "pvchart", "digits": "18.02"}, {"k": "pvchart", "digits": "18.02"}),
    ],
    "youdo": [
        ({"k": "pvchart", "digits": "6"}, {"k": "numberline", "from": 6, "to": 10, "open": True, "jumps": [[6, 6.5, "+ 0.5"], [6.5, 9.5, "+ 3"]]}),
        ({"k": "numberline", "from": 6, "to": 7, "step": 0.1, "labels": "all"}, {"k": "numberline", "from": 6, "to": 7, "step": 0.1, "labels": "all"}),
        ({"k": "pvchart", "digits": "4.2"}, {"k": "numberline", "from": 4, "to": 8, "step": 1, "labels": "all"}),
        ({"k": "numberline", "from": 8, "to": 12, "open": True, "jumps": [[12, 11.4, "− 0.6"], [11.4, 8.4, "− 3"]]}, {"k": "numberline", "from": 8, "to": 12, "open": True, "jumps": [[12, 11.4, "− 0.6"], [11.4, 8.4, "− 3"]]}),
        ({"k": "numberline", "from": 9.1, "to": 9.3, "step": 0.01, "labels": "all"}, {"k": "numberline", "from": 9.1, "to": 9.3, "step": 0.01, "labels": "all"}),
        ({"k": "pvchart", "digits": "27.46"}, {"k": "pvchart", "digits": "27.46"}),
        ({"k": "coins", "bills": [10, 10], "price": "QR 12.49"}, {"k": "barmodel", "mode": "partwhole", "whole": 20, "parts": [12.49, "?"], "unit": "QR", "answer": 7.51}),
        ({"k": "numberline", "from": 14.4, "to": 14.6, "step": 0.01, "labels": "all"}, {"k": "numberline", "from": 14.4, "to": 14.6, "step": 0.01, "labels": "all"}),
    ],
    "exit": [
        ({"k": "numberline", "from": 10, "to": 15, "open": True, "jumps": [[15, 14.75, "− 0.25"], [14.75, 10.75, "− 4"]]}, {"k": "numberline", "from": 10, "to": 15, "open": True, "jumps": [[15, 14.75, "− 0.25"], [14.75, 10.75, "− 4"]]}),
        ({"k": "numberline", "from": 4.3, "to": 4.5, "step": 0.01, "labels": "all"}, {"k": "numberline", "from": 4.3, "to": 4.5, "step": 0.01, "labels": "all"}),
    ],
})
# ---- end best tools ----
