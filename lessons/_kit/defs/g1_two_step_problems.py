"""Grade 1 · Two-step problems (site title "Two-step problems (US: dollars & cents)"), taught in Qatari money.
Sources: WRM Y2 Spring Block 1 (Money) Step 10 teaching slides, worksheet and its Guide D teaching guide (Curriculum
Hub). No new calculation: a two-step problem joins a total, a difference or change in 2 ordered steps. Plan "What do I
find first? What do I find next?", draw a bar model for each step, ring the step 1 answer and use it in step 2. Money
in whole riyals (QR 15) or in dirhams (36 dh), never mixed in one sum. Plain notes and coins, items with price tags,
no real designs. The site title says "dollars", which check_layout fails, so the title is in riyals and dirhams and the
slug keeps the site's US title. CCSS 2.MD.C.8, 2.OA.A.1 (test types: a total minus 2 known parts, 3 addends).
Test formats: column addition and subtraction, 4-option multiple choice, true or false with "Explain", "Explain why",
every 2-step problem with a working grid (multistep=True). Year build yb59."""
from defs._yb41 import (N, attach, finish_warm, guide, gd, finish, big, fr, frs, choices, TF, wq, Wm, calc, mc, col_sum,  # noqa: F401
                        shop, row_of)
from defs.g1_count_money_pence import C
from defs._yb19 import keep_amounts
from defs._yb59_money import bar, two_bars

WARM4 = [
    calc("14 − 6 =", "8", "Subtract within 20", "fluency"),
    Wm(wq("How much money?", C(500, 50, 50, per=3)) + big("QR {B}"), "QR 6", "How much money? QR 5, 50 dh, 50 dh", "Count money", "last week"),
    Wm(big("13 + {B} = 20"), "7", "13 + ___ = 20", "Bonds to 20", "last month"),
    calc("40 + 30 =", "70", "Add tens", "last term"),
]

L = dict(
    id="G1_Two_step_problems", warm_h=30, check_h=46,
    tools=["coins", "barmodel", "numberline", "column"],
    grade="Grade 1",
    title="Two-step problems (riyals and dirhams)",
    slug="g1-two-step-problems-us-dollars-cents",  # site title "Two-step problems (US: dollars & cents)": the slug keeps the site link
    ican="I can solve a money problem with 2 steps.",
    ccss="2.MD.C.8, 2.OA.A.1",
    wrm="WRM Year 2 · Spring Block 1 · Step 10",
    prereq=[
        dict(q=big("QR 15 + QR 12 =") + big("QR {B}"), a="QR 27", slide="QR 15 + QR 12 = ___"),
        dict(q=big("QR 20 − QR 7 =") + big("QR {B}"), a="QR 13", slide="QR 20 − QR 7 = ___"),
        dict(q=wq("Find the missing part.", bar("QR 10", ["QR 6", "?"], [6, 4])) + big("QR {B}"), a="QR 4", slide="The whole is QR 10. One part is QR 6. Find the other part."),
    ],
    intro=dict(
        vocab=[("step", "one part of the work: add or subtract"), ("total", "all the money together"), ("left", "the money we still have")],
        svg=two_bars(bar("?", ["QR 3", "QR 4"], [3, 4], title="Step 1"), bar("QR 7", ["QR 2", "?"], [2, 5], title="Step 2")),
        rule="Step 1: find the first answer. Ring it. Step 2: use it to find the last answer. Draw a bar model for each step.",
        stem="First I find ___. Then I find ___. The answer is ___.",
    ),
    ido=[
        dict(prompt="Saad has QR 15. Mom gives Saad QR 12. Then Saad buys a ball for QR 17. How much money does Saad have now?",
             svg=two_bars(bar("?", ["QR 15", "QR 12"], [15, 12], title="Step 1"), bar("QR 27", ["QR 17", "?"], [17, 10], title="Step 2")),
             work=big("QR {B}"), a="QR 10 (15 + 12 = 27, 27 − 17 = 10)", multistep=False,
             notes="Step 1, the total: 15 + 12 = 27. Ring 27. Step 2, what is left: 27 − 17 = 10. QR 10."),
        dict(prompt="Ali buys a pencil for 36 dh and a ruler for 25 dh. Ali pays with QR 1. How much change does Ali get?",
             svg=shop([("pencil", "36 dh"), ("ruler", "25 dh")], s=80),
             work=big("{B} dh"), a="39 dh (36 + 25 = 61, 100 − 61 = 39)", multistep=False,
             notes="Step 1, the total cost: 36 + 25 = 61. Step 2, change from QR 1 = 100 dh: 61 to 70 is 9, 70 to 100 is 30. 39 dh."),
    ],
    wedo=[
        dict(prompt="Tariq has 2 notes of QR 10. Tariq buys a cap for QR 12. How much money does Tariq have now?",
             svg=row_of([C(1000, 1000, per=2), shop([("cap", "QR 12")], s=80)], 50),
             work=frs("10 + 10 = {B}", "{B} − 12 = {B}"), a="QR 20; QR 20 − QR 12 = QR 8", multistep=True,
             notes="Step 1: Tariq's money, 10 + 10 = 20. Step 2: 20 − 12 = 8. QR 8."),
        dict(prompt="A juice costs 45 dh. An apple costs 30 dh. Dhiyab buys both and pays QR 1. Dhiyab says: “My change is 75 dh.” True or false? Explain.",
             svg=shop([("juice", "45 dh"), ("apple", "30 dh")], s=80),
             work=TF + fr("The change is {B} dh.") + fr("I know because ___."), a="False. 75 dh is the total cost. 100 − 75 = 25: the change is 25 dh.",
             multistep=True, notes="Dhiyab did only step 1: 45 + 30 = 75 is the cost. Step 2: 100 − 75 = 25. False."),
        dict(prompt="Mona buys a book for QR 25, a bag for QR 32 and a kite for QR 19. Find the total.",
             svg=shop([("book", "QR 25"), ("bag", "QR 32"), ("kite", "QR 19")], s=76),
             work=frs("25 + 32 = {B}", "{B} + 19 = {B}"), a="QR 57; QR 57 + QR 19 = QR 76", multistep=True,
             notes="3 prices: add 2, then add the third. 25 + 32 = 57. 57 + 19 = 76. QR 76."),
        dict(prompt="Joud has QR 64. Joud spends QR 28. Subtract in columns. How much is left?", svg=col_sum(64, 28, "−"), a="QR 36",
             notes="Ones: 4 − 8? Exchange 1 ten: 14 − 8 = 6. Tens: 5 − 2 = 3. QR 36."),
    ],
    youdo=[
        dict(stars=1, prompt="Find the missing part.", svg=bar("QR 50", ["QR 20", "QR 20", "?"], [20, 20, 10]), work=big("QR {B}"), a="QR 10"),
        dict(stars=1, prompt="Sara has QR 20. Dad gives Sara QR 5. Then Sara spends QR 10. How much money does Sara have now?",
             work=frs("20 + 5 = {B}", "{B} − 10 = {B}"), a="QR 25; QR 15", multistep=True),
        dict(stars=1, prompt="Omar buys a ball for QR 6 and a kite for QR 3. Omar pays with a QR 10 note. How much change does Omar get?",
             svg=shop([("ball", "QR 6"), ("kite", "QR 3")], s=80), work=frs("6 + 3 = {B}", "10 − {B} = {B}"), a="QR 9; QR 1",
             multistep=True),
        dict(stars=2, prompt="A bag costs QR 47. A cap costs QR 26. Add in columns. Find the total.", svg=col_sum(47, 26), a="QR 73"),
        dict(stars=2, prompt="Huda has 80 dh. Huda buys an apple for 25 dh and a juice for 30 dh. How much money is left? Circle the answer.",
             work=mc(["55 dh", "25 dh", "35 dh", "135 dh"]), a="b) 25 dh", multistep=True),
        dict(stars=2, prompt="There is QR 83 in a box. Ali takes QR 22. Mona takes QR 37. How much money is left in the box?",
             work=True, multistep=True, a="QR 24 (83 − 22 = 61, 61 − 37 = 24)"),
        dict(stars=3, prompt="Bilal has QR 20. Bilal buys a ball for QR 9 and a kite for QR 7. Bilal says: “My change is QR 16.” Explain why Bilal is wrong.",
             work=fr("The change is QR {B}.") + fr("Bilal found the ___."), multistep=True,
             a="QR 16 is the total cost (9 + 7). The change is QR 20 − QR 16 = QR 4."),
        dict(stars=3, prompt="A book costs QR 6. A game costs QR 12. A cap costs QR 9. How much more do the book and the game cost than the cap?",
             work=True, multistep=True, a="QR 9 more (6 + 12 = 18, 18 − 9 = 9)"),
    ],
    exit=[
        dict(wide=True, prompt="Lina has QR 30. Dad gives Lina QR 15. Lina spends QR 20. How much money does Lina have now?",
             work=frs("30 + 15 = {B}", "{B} − 20 = {B}"), a="QR 45; QR 25", multistep=True),
        dict(wide=True, prompt="A book costs QR 8. A ruler costs QR 5. Ali pays with 2 QR 10 notes. How much change does Ali get?",
             work=frs("8 + 5 = {B}", "20 − {B} = {B}"), a="QR 13; QR 7", multistep=True),
    ],
)
L["student_intro"] = "In this lesson we will solve money problems with 2 steps. We find the first answer, then use it."
finish_warm(L, WARM4, "Give counters for box 1, play coins and notes for box 2, 2 ten frames for box 3 and base 10 tens for box 4.")

L["guide_src"] = "Guide D · WRM Y2 · Spring · Block 1 · Step 10 · Two-step problems"
L["guide_url"] = "https://drive.google.com/file/d/1EidIoxTp0YfPCUe52JuJfB3rJTAjRS4H/view"
L["guide"] = guide(
    one="A two-step problem needs 2 calculations in the right order: “What do I find first? What do I find next?”, with a bar model for each step and the step 1 answer used in step 2.",
    dnm="ring the step 1 answer and carry it into step 2. Never stop after step 1; re-read the question to check what it asks.",
    model="2 bar models stacked: step 1 on top, its answer becomes the whole or a part in step 2. Play notes and coins.",
    avoid="Key-word tricks (“more” means add); mixing riyals and dirhams in one sum; any new written method.",
    strands=["subtract within 20 (fluency)", "count money (last week)", "bonds to 20 (last month)", "add tens (last term)"],
    checks=["QR 15 + QR 12 = QR 27 (a total).", "QR 20 − QR 7 = QR 13 (what is left).", "A missing part in a bar: QR 4."],
    gate="if a total, a difference or change in one step is not secure, teach one-step problems today (WRM instructional assistant pre-teach).",
    vocab=[("step", "one part of the work: add or subtract"), ("total", "all the money together"), ("left", "the money we still have")],
    words=["“What do I find first?”", "“Ring the answer.”", "“Now use it. What do I find next?”", "“Read the question again. Did I answer it?”"],
    routine="Read and say it back, plan step 1, draw a bar and do it, ring the answer, use it in step 2, check the units.",
    route=["Read the problem; say it back in your own words.", "Plan: what do I find first (total, change, part)?", "Draw a bar model; do step 1; ring it.",
           "Draw the step 2 bar with the ringed answer in it.", "Do step 2; write QR or dh.", "Check: re-read the question."],
    ido_watch=["<b>Stops at QR 27:</b> “Is that the question? Saad buys a ball next.”", "<b>Adds 100 to 61:</b> “Change is less than what we pay.”"],
    talk="Partner A says step 1 and does it. Partner B says step 2 and does it. Both check the answer with play money.",
    wedo_watch=["<b>Adds 3 prices in one go and loses a number:</b> “Add 2 first. Ring it. Then add the third.”",
                "<b>Agrees with Dhiyab:</b> “Is 75 dh the cost or the change?”"],
    stuck="Act it out with play money: give the money, take or add the money for each step.",
    indep="Check every student's first ★ problem within 2 minutes. Bar model mats, play notes and coins on the tables. Read each question aloud.",
    skip="Protect: total then what is left; total then change. Leave the ★★★ compare and Bilal's mistake until 2 steps are secure.",
    exits=["QR 25: add, then subtract what Lina spends.", "QR 7: total cost, then change from QR 20."],
    show="Show Bilal's “My change is QR 16.” “Is QR 16 the change? How do you know?” (No: 9 + 7 = 16 is the cost. 20 − 16 = 4.)",
    stems="“First I find ___. Then I find ___. The answer is ___.” “The total is ___. The change is ___.”",
    support="Bar model mats, play QR notes and dh coins, price tags, a hundred square, base 10.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: step, total, left.",
                      point="Each step is one add or subtract. The answer to step 1 goes into the bar for step 2, so the two steps link up.",
                      ell="Point to “Step 1” and “Step 2” on the bars. Act: add notes (total), take some away (left). Students echo each word.",
                      student="“First I find ___. Then I find ___. The answer is ___.” Rehearse: choral, partner, on your own.",
                      tier2="Use play notes on 2 bar mats, one for each step. Move the step 1 money to the step 2 mat.",
                      watch="Students who stop after step 1. Response: “Read the question again. What does it ask?”")

CO = lambda notes=(), coins=(): {"k": "coins", "bills": list(notes), "coins": list(coins)}
BM = lambda whole, parts, unit="QR": {"k": "barmodel", "mode": "partwhole", "whole": "?" if whole is None else whole,
                                    "parts": ["?" if v is None else v for v in parts], "unit": unit}
attach(L, {
    "prereq": [
        N("In this problem we find a total.", "Add the 2 amounts: 15 + 12 = 27.", ["Ones: 5 + 2 = 7.", "Tens: 1 + 1 = 2.", "QR 27."], "Frame: “The total is QR 27.”",
          "Use base 10 tens and ones.", "Writing 37. Response: “1 ten and 1 ten is 2 tens.”", tools=[BM(27, [15, 12])]),
        N("In this problem we find what is left.", "Take 7 from 20: 13.", ["20 − 7.", "Count back 7 from 20.", "QR 13."], "Frame: “QR 13 is left.”",
          "Count back on a number line.", "Writing 27. Response: “Take away: less.”", tools=[{"k": "numberline", "from": 10, "to": 20, "step": 1, "labels": "all"}]),
        N("In this problem we find a missing part.", "The whole is QR 10. 6 + 4 = 10, so the part is QR 4.", ["Whole: 10.", "Part: 6.", "10 − 6 = 4."],
          "Frame: “The missing part is QR 4.”", "Lay 10 QR 1 notes, cover 6.", "Writing 16. Response: “The parts are smaller than the whole.”",
          stuck="Gate: if one-step problems are not secure, teach those today (instructional assistant pre-teach).", tools=[BM(10, [6, None])]),
    ],
    "ido": [
        N("In this problem there are 2 steps.", "Step 1 gives the total, QR 27. It is the whole in step 2: 27 − 17 = 10.",
          ["Step 1: 15 + 12 = 27.", "Ring 27.", "Step 2: 27 − 17 = 10.", "QR 10."], "Point to Step 1 and Step 2 on the bars as you say them.",
          "Act it with play notes: give 15, give 12, take 17.", "Stopping at QR 27. Response: “Saad buys a ball next.”",
          say="“What do I find first? What do I find next?”", student="“First I find the total. Then I find what is left. The answer is QR 10.”",
          tools=[BM(27, [15, 12]), BM(27, [17, None])]),
        N("In this problem we find a total, then change.", "Step 1: 36 + 25 = 61 dh. Step 2: change from 100 dh: 9 to 70, 30 to 100, 39 dh.",
          ["Step 1: 36 + 25 = 61.", "QR 1 = 100 dh.", "Step 2: count on 61 to 100.", "39 dh."], "Frame: “The total is 61 dh. The change is 39 dh.”",
          "Count on with 10 dh coins on a 100 mat.", "Writing 161. Response: “Do we get more back than we pay?”",
          say="“Total first. Then change.”", student="“The change is 39 dh.”", tools=[CO((1,), (25, 10)), BM(100, [61, None], "dh")]),
    ],
    "wedo": [
        N("In this problem Tariq has 2 notes.", "Step 1: QR 20. Step 2: 20 − 12 = 8.", ["10 + 10 = 20.", "20 − 12 = 8.", "QR 8."],
          "Partner A says step 1, partner B says step 2.", "Use play notes.", "Writing QR 22 (10 + 12). Response: “Tariq buys: take away.”", tools=[CO((10, 10)), BM(20, [12, None])]),
        N("In this problem we check Dhiyab.", "75 dh is the cost, step 1 only. Step 2: 100 − 75 = 25. False.", ["45 + 30 = 75.", "100 − 75 = 25.", "False."],
          "Frame: “False. The change is 25 dh because ___.”", "Act it: pay QR 1 with play coins.", "Saying true. Response: “Is 75 dh the cost or the change?”",
          reveals="Sees a one-step answer is not enough.", tools=[BM(100, [75, None], "dh")]),
        N("In this problem we add 3 prices.", "Add 2 first, ring it, add the third: 57 + 19 = 76.", ["25 + 32 = 57.", "Ring 57.", "57 + 19 = 76.", "QR 76."],
          "Frame: “First I add ___. Then I add ___.”", "Use base 10.", "Forgetting the kite. Response: “Check off each price.”",
          reveals="3 addends (assessment type).", tools=[BM(None, [25, 32, 19])]),
        N("In this problem we subtract in columns.", "64 − 28: exchange 1 ten for 10 ones. 14 − 8 = 6, 5 − 2 = 3.", ["Ones: 4 − 8? Exchange.", "14 − 8 = 6.", "Tens: 5 − 2 = 3.", "QR 36."],
          "Say “exchange”.", "Build 64 with base 10.", "Writing 44 (8 − 4). Response: “Top number first: 4 − 8.”", tools=[{"k": "column", "op": "-", "a": 64, "b": 28}]),
    ],
    "youdo": [
        N("In this problem we find a missing part.", "50 − 20 − 20 = 10.", ["1. 20 + 20 = 40.", "2. 50 − 40 = 10.", "3. QR 10."], "Frame: “The missing part is QR 10.”",
          "Lay 5 QR 10 notes, cover 4.", "Writing QR 30 (one 20 only). Response: “There are 2 parts of QR 20.”", tell="“Use both parts.”", tools=[BM(50, [20, 20, None])]),
        N("In this problem Sara gets money, then spends.", "Step 1: 20 + 5 = 25. Step 2: 25 − 10 = 15.", ["1. 20 + 5 = 25.", "2. Ring 25.", "3. 25 − 10 = 15."],
          "Frame: “First ___. Then ___.”", "Use play notes.", "Writing QR 35 (adds all). Response: “Take away: Sara spends some.”",
          tell="“Step 1: add. Step 2: take away.”", tools=[BM(25, [20, 5]), BM(25, [10, None])]),
        N("In this problem Omar gets change.", "Step 1: 6 + 3 = 9. Step 2: 10 − 9 = 1.", ["1. 6 + 3 = 9.", "2. 10 − 9 = 1.", "3. QR 1."], "Frame: “The change is QR 1.”",
          "Count on from 9 to 10.", "Writing QR 9. Response: “QR 9 is the cost. What is the change?”", tell="“Total first. Then change.”", tools=[CO((10,)), BM(10, [9, None])]),
        N("In this problem we add in columns.", "Ones: 7 + 6 = 13, write 3, carry 1. Tens: 4 + 2 + 1 = 7. QR 73.", ["1. Ones: 7 + 6 = 13.", "2. Write 3, exchange 10 ones for 1 ten.", "3. Tens: 4 + 2 + 1 = 7."],
          "Say “ones, tens”.", "Build with base 10.", "Writing 613. Response: “13 ones is 1 ten and 3 ones.”", tell="“Start with the ones.”",
          tools=[{"k": "column", "op": "+", "a": 47, "b": 26}]),
        N("In this problem we choose the answer.", "25 + 30 = 55; 80 − 55 = 25 dh.", ["1. 25 + 30 = 55.", "2. 80 − 55 = 25.", "3. Circle b."],
          "Read each choice aloud.", "Use 10 dh and 5 dh coins.", "Circling 55 dh (step 1). Response: “How much is left?”", tell="“Work it out first. Then circle.”",
          tools=[CO((), (50, 25, 5)), BM(80, [25, 30, None], "dh")]),
        N("In this problem 2 people take money.", "Total minus 2 parts: 83 − 22 = 61, 61 − 37 = 24.", ["1. 83 − 22 = 61.", "2. 61 − 37 = 24.", "3. QR 24."],
          "Frame: “First Ali takes ___. Then Mona takes ___.”", "Draw a bar: QR 83, 2 parts and a ? part.", "Adding 22 + 37 + 83. Response: “Money is taken out.”",
          tell="“Take away one part at a time.”", reveals="Total minus 2 parts (assessment type).", tools=[BM(83, [22, 37, None])]),
        N("In this problem we find Bilal's mistake.", "QR 16 is the cost (9 + 7). Change: 20 − 16 = 4.", ["1. 9 + 7 = 16: the cost.", "2. 20 − 16 = 4.", "3. Bilal found the total cost."],
          "Frame: “Bilal is wrong because ___.”", "Act it with play notes.", "Agreeing with Bilal. Response: “Is QR 16 what Bilal pays or what Bilal gets back?”",
          tell="“Check what the question asks.”", reveals="Explains a one-step mistake. Skip if overloaded.", tools=[BM(20, [16, None])]),
        N("In this problem we compare.", "Step 1: 6 + 12 = 18. Step 2: 18 − 9 = 9 more.", ["1. 6 + 12 = 18.", "2. Compare 18 and 9.", "3. 18 − 9 = 9."],
          "Frame: “They cost QR 9 more.”", "Draw 2 bars, one for 18, one for 9.", "Adding all 3 (27). Response: “How much MORE: find the difference.”",
          tell="“Step 1: total. Step 2: difference.”", reveals="Total then difference. Skip if overloaded.", tools=[BM(18, [9, None])]),
    ],
    "exit": [
        N("In this problem Lina gets money, then spends.", "45, then 25: QR 25.", ["30 + 15 = 45.", "45 − 20 = 25."], "Read the question aloud.", "Read aloud; no prompting.",
          "Stopping at QR 45. Note it.", reveals="Uses the step 1 answer in step 2."),
        N("In this problem Ali gets change.", "13, then 7: QR 7.", ["8 + 5 = 13.", "20 − 13 = 7."], "Read the question aloud.", "Read aloud.",
          "Writing QR 13 (the cost). Note it for tomorrow.", reveals="Total, then change."),
    ],
})
keep_amounts(L)
finish(L)


# ---------- 26 Nov additions (qw2 part05): support cards, warm4_guides, tools pre-loaded ----------
from lessons import _gd as _gd26


def _s(c, v, say, tools, ideas=None):
    d = dict(concrete=c, visual=v, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _add(sec, sups):
    assert len(sups) == len(L[sec]), (sec, len(sups), len(L[sec]))
    for p, s in zip(L[sec], sups): p["guide"] = p.get("guide", "") + _gd26(support=s)


def _two(c, v, say, tools):
    return _s(c, v, say, tools, "Act it out: one student is the shop, one pays with play money.")


_add("prereq", [
    _s(["Show QR 15 and QR 12 with QR 10 and QR 1 notes.", "Put the QR 10 notes together: 20. The QR 1 notes: 7.", "QR 27."], ["Draw a bar: 15 and 12 under a ? whole."], "“The total is both amounts together.”", [BM(None, [15, 12]), CO((10, 5, 10, 1, 1))]),
    _s(["Put out 20 QR 1 notes (or counters).", "Take 7 away.", "Count what is left: 13."], ["Draw a number line 10 to 20.", "Jump back 7 from 20."], "“What is left is the whole take away the part.”", [BM(20, [7, None]), {"k": "numberline", "from": 10, "to": 20, "jumps": [[20, 13, "−7"]]}]),
    _s(["Lay 10 QR 1 notes in a row.", "Cover 6. Count the rest: 4."], ["Draw a bar of 10 with a part of 6.", "The other part is 4."], "“6 and 4 make 10, so the missing part is 4.”", [BM(10, [6, None]), {"k": "tenframe", "count": 6}]),
])
_add("ido", [
    _two(["Give Saad QR 15, then QR 12 in play notes.", "Count it all: QR 27. Ring it.", "Take QR 17 away for the ball.", "Count what is left: QR 10."], ["Draw the step 1 bar: 15 and 12, total ?.", "Draw the step 2 bar: 27 whole, 17 and ?."], "“Step 1 finds the total. It becomes the whole in step 2.”", [BM(27, [15, 12]), BM(27, [17, None])]),
    _two(["Put out coins for 36 dh and 25 dh: 61 dh.", "Lay a QR 1 note: 100 dh.", "Count on from 61 with coins: 9 to 70, 30 to 100.", "Change: 39 dh."], ["Draw a number line 60 to 100.", "Jump +9 to 70, then +30 to 100."], "“First the cost. Then the change is the gap up to what we pay.”",
         [BM(100, [61, None], "dh"), {"k": "numberline", "from": 60, "to": 100, "step": 10, "jumps": [[61, 70, "+9"], [70, 100, "+30"]]}]),
])
_add("wedo", [
    _two(["Give Tariq 2 play QR 10 notes: QR 20.", "Pay QR 12 for the cap: swap a QR 10 note for 10 QR 1 notes, take 12.", "Count what is left: QR 8."], ["Draw a bar: 20 whole, 12 and ?."], "“Tariq's money first, then take the cap away.”", [CO((10, 10)), BM(20, [12, None])]),
    _two(["Put out 45 dh and 30 dh in coins: 75 dh. That is the cost.", "Pay with QR 1 = 100 dh.", "Count on from 75 to 100: 25 dh change."], ["Draw a bar: 100 whole, 75 and ?."], "“75 dh is what Dhiyab pays for. The change is what comes back.”", [BM(100, [75, None], "dh"), CO((), (25,))]),
    _two(["Build 25 and 32 with base 10: 57. Ring it.", "Add 19 more: 7 tens and 6 ones.", "QR 76."], ["Draw a bar with 3 parts: 25, 32, 19.", "Add 2 parts, then the third."], "“Add 2 prices first, then the third.”", [BM(None, [25, 32, 19]), {"k": "column", "op": "+", "a": 57, "b": 19}]),
    _two(["Build 64: 6 rods, 4 cubes.", "Need 8 ones: exchange 1 rod for 10 cubes. 14 ones.", "Take 8 cubes, then 2 rods: 3 tens 6 ones."], ["Draw 64 as sticks and dots.", "Break 1 stick into 10 dots, cross out 28."], "“We exchange 1 ten for 10 ones so there are enough ones.”", [{"k": "column", "op": "-", "a": 64, "b": 28}, {"k": "bundles", "tens": 6, "ones": 4}]),
])
_add("youdo", [
    _s(["Lay 5 QR 10 notes.", "Cover 2 notes for each QR 20 part.", "1 note is left: QR 10."], ["Draw a bar of 50: 20, 20, ?."], "“The 3 parts make 50.”", [BM(50, [20, 20, None]), CO((10, 10, 10, 10, 10))]),
    _two(["Give Sara QR 20, then QR 5: QR 25. Ring it.", "Take QR 10 away.", "QR 15 left."], ["Step 1 bar: 20 and 5. Step 2 bar: 25 whole, 10 and ?."], "“Sara gets money: add. Take away: Sara spends some.”", [BM(25, [20, 5]), BM(25, [10, None])]),
    _two(["Put out the ball QR 6 and the kite QR 3: QR 9.", "Pay with a QR 10 note.", "Count on from 9 to 10: QR 1 change."], ["Draw a number line 0 to 10.", "Mark 9. The gap to 10 is 1."], "“Total first. The change is the gap to 10.”", [CO((10,)), BM(10, [9, None])]),
    _s(["Build 47 and 26 with base 10.", "Join the ones: 13. Exchange 10 ones for 1 ten.", "Count: 7 tens and 3 ones, 73."], ["Draw sticks and dots for both.", "Ring 10 dots: a new ten."], "“10 ones make 1 ten, so we exchange.”", [{"k": "column", "op": "+", "a": 47, "b": 26}, {"k": "bundles", "tens": 6, "ones": 13}]),
    _two(["Put out 80 dh in 10 dh coins.", "Pay 25 dh, then 30 dh.", "Count what is left: 25 dh."], ["Draw a bar of 80: 25, 30, ?."], "“Spend 2 times, then see what is left.”", [CO((), (10, 10, 10, 10, 10, 10, 10, 10)), BM(80, [25, 30, None], "dh")]),
    _two(["Build 83 with base 10.", "Take 22 away: 61. Ring it.", "Take 37 away: exchange 1 ten. 24 left."], ["Draw a bar of 83: 22, 37, ?.", "Take one part at a time."], "“Money is taken out 2 times, so we subtract 2 times.”", [BM(83, [22, 37, None]), {"k": "column", "op": "-", "a": 61, "b": 37}]),
    _two(["Put out QR 9 and QR 7: QR 16. That is the cost.", "Pay with QR 20.", "Count on from 16 to 20: QR 4 change."], ["Draw a bar: 20 whole, 16 and ?."], "“QR 16 is what Bilal pays for. The change is QR 4.”", [BM(20, [16, None]), CO((10, 10))]),
    _two(["Make a tower of 6 + 12 = 18 cubes.", "Make a tower of 9 cubes.", "Stand them side by side: 9 more."], ["Draw 2 bars: 18 and 9.", "Shade the gap: 9."], "“Step 1 the total. Step 2 the difference between 2 bars.”",
         [{"k": "barmodel", "mode": "compare", "bars": [{"label": "book and game", "value": 18}, {"label": "cap", "value": 9}], "diff": "?", "answer": 9}, BM(None, [6, 12])]),
])
_add("exit", [
    _two(["Give Lina QR 30, then QR 15: QR 45.", "Take QR 20 away.", "QR 25 left."], ["Step 1 bar: 30 and 15. Step 2 bar: 45, 20 and ?."], "“Add what Lina gets, then take what Lina spends.”", [BM(45, [30, 15]), BM(45, [20, None])]),
    _two(["Put out QR 8 and QR 5: QR 13.", "Pay with QR 20.", "Count on from 13 to 20: QR 7."], ["Draw a number line 13 to 20.", "Jump +7."], "“Total first, then the change up to 20.”", [BM(20, [13, None]), {"k": "numberline", "from": 10, "to": 20, "jumps": [[13, 20, "+7"]]}]),
])
for p, t in zip(L["exit"], [[BM(45, [30, 15]), BM(45, [20, None])], [BM(13, [8, 5]), BM(20, [13, None])]]):
    p["guide"] = _gd26(tools=t) + p["guide"]

L["warm4_guides"] = [
    _gd26(intro="In this box we take 6 from 14.", steps=["14 − 4 = 10.", "6 is 4 and 2.", "10 − 2 = 8."], point="Take away to 10 first, then the rest.",
          ell="Frame: “14 take away 6 is ___.”", tier2="2 ten frames and counters.", watch="Writing 20 (added). Response: “Take away makes fewer.”",
          tools=[{"k": "tenframe", "count": 10, "frames": 2, "count2": 4}],
          support=_s(["Put 14 counters on 2 ten frames.", "Take 4 loose ones: 10.", "Take 2 more: 8."], ["Draw a number line 6 to 14.", "Jump −4 to 10, then −2."], "“6 is 4 and 2. 14 − 4 = 10, 10 − 2 = 8.”",
                     [{"k": "numberline", "from": 6, "to": 14, "jumps": [[14, 10, "−4"], [10, 8, "−2"]]}])),
    _gd26(intro="In this box we count money in riyals.", steps=["QR 5 note: 5.", "50 dh and 50 dh make 100 dh: QR 1.", "QR 5 and QR 1: QR 6."], point="100 dirhams make 1 riyal.",
          ell="Frame: “There is QR ___.”", tier2="Play notes and coins.", watch="Writing QR 105. Response: “2 coins of 50 dh make QR 1.”",
          tools=[CO((5,), (50, 50))], support=_s(["Put out a QR 5 note and 2 coins of 50 dh.", "Swap the 2 coins for a QR 1 note.", "QR 5 and QR 1: QR 6."], ["Draw the note and coins.", "Ring the 2 coins: QR 1."], "“50 dh and 50 dh is 100 dh, and 100 dh is QR 1.”", [CO((5,), (50, 50))])),
    _gd26(intro="In this box we find a bond to 20.", steps=["Start at 13.", "Count on to 20: 7.", "Write 7."], point="13 and 7 make 20: 3 and 7 make 10, and 10 more is 20.",
          ell="Frame: “13 and ___ make 20.”", tier2="2 ten frames.", watch="Writing 6. Response: “Count the empty boxes.”",
          tools=[{"k": "tenframe", "count": 10, "frames": 2, "count2": 3}],
          support=_s(["Put 13 counters on 2 ten frames.", "Count the empty boxes: 7."], ["Draw a number line 13 to 20.", "Jump to 20: 7."], "“3 and 7 make 10, so 13 and 7 make 20.”", [{"k": "numberline", "from": 10, "to": 20, "jumps": [[13, 20, "+7"]]}])),
    _gd26(intro="In this box we add 2 tens numbers.", steps=["40 is 4 tens. 30 is 3 tens.", "4 tens + 3 tens = 7 tens.", "Write 70."], point="We add tens like ones: 4 + 3 = 7, so 4 tens + 3 tens = 7 tens.",
          ell="Frame: “4 tens + 3 tens = ___ tens.”", tier2="Ten rods.", watch="Writing 7. Response: “7 tens. What is that worth?”",
          tools=[{"k": "bundles", "tens": 7, "ones": 0}],
          support=_s(["Put out 4 ten rods and 3 ten rods.", "Count in tens: 10, 20 … 70."], ["Draw a number line in tens.", "Start at 40, jump +10 three times."], "“4 tens and 3 tens make 7 tens: 70.”",
                     [{"k": "bundles", "tens": 7, "ones": 0}, {"k": "numberline", "from": 0, "to": 100, "step": 10, "jumps": [[40, 50, "+10"], [50, 60, "+10"], [60, 70, "+10"]]}])),
]

for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 1 CCSS: Two-step word problems are Grade 2 (2.OA.A.1), here with money (2.MD.C.8)."

# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 14 − 6 on your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8', tool={'k': 'tenframe', 'count': 10, 'frames': 2, 'count2': 4}),
        dict(mode='tap', card='word', prompt='Point to the right amount.', choices=['QR 5', 'QR 6', 'QR 7'], answer='QR 6', correct_when='Points to or taps QR 6: QR 6', tool={'k': 'coins', 'bills': [5], 'coins': [50, 50]}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): 7', tool={'k': 'tenframe', 'count': 10, 'frames': 2, 'count2': 3}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 40 + 30 with your number cards.', choices=[69, 70, 71], answer=70, correct_when='Shows 70 (the number cards): 70', tool={'k': 'bundles', 'tens': 7, 'ones': 0}),
    ],
    "prereq": [
        dict(mode='tap', card='word', prompt='Point to the right amount.', choices=['QR 26', 'QR 27', 'QR 28'], answer='QR 27', correct_when='Points to or taps QR 27: QR 27', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': 27, 'parts': [15, 12], 'unit': 'QR'}),
        dict(mode='tap', card='word', prompt='Point to the right amount.', choices=['QR 12', 'QR 13', 'QR 14'], answer='QR 13', correct_when='Points to or taps QR 13: QR 13', tool={'k': 'numberline', 'from': 10, 'to': 20, 'step': 1, 'labels': 'all'}),
        dict(mode='tap', card='word', prompt='Point to the right amount.', choices=['QR 3', 'QR 4', 'QR 5'], answer='QR 4', correct_when='Points to or taps QR 4: QR 4', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': 10, 'parts': [6, '?'], 'unit': 'QR'}),
    ],
    "ido": [
        dict(mode='tap', card='word', prompt='Point to the right amount.', choices=['QR 9', 'QR 10', 'QR 11'], answer='QR 10', correct_when='Points to or taps QR 10: QR 10 (15 + 12 = 27, 27 − 17 = 10)', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': 27, 'parts': [15, 12], 'unit': 'QR'}),
        dict(mode='tap', card='word', prompt='Point to the right amount.', choices=['38 dh', '39 dh', '40 dh'], answer='39 dh', correct_when='Points to or taps 39 dh: 39 dh (36 + 25 = 61, 100 − 61 = 39)', tool={'k': 'coins', 'bills': [1], 'coins': [25, 10]}),
    ],
    "wedo": [
        dict(mode='hold_up', card='number', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '10 + 10 = ___.', 'choices': [19, 20, 21], 'answer': 20, 'card': 'number'}, {'prompt': '___ − 12 = ...', 'choices': [19, 20, 21], 'answer': 20, 'card': 'number'}, {'prompt': '20 − 12 = ___.', 'choices': [7, 8, 9], 'answer': 8, 'card': 'fingers'}], correct_when='Says 20, 20, 12 and 8 (or holds up the cards): QR 20; QR 20 − QR 12 = QR 8', tool={'k': 'coins', 'bills': [10, 10], 'coins': []}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='false', correct_when='Shows false: False. 75 dh is the total cost. 100 − 75 = 25: the change is 25 dh.', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': 100, 'parts': [75, '?'], 'unit': 'dh'}),
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': '25 + 32 = ___.', 'choices': [56, 57, 58], 'answer': 57, 'card': 'number'}, {'prompt': '___ + 19 = ...', 'choices': [56, 57, 58], 'answer': 57, 'card': 'number'}, {'prompt': '57 + 19 = ___.', 'choices': [75, 76, 77], 'answer': 76, 'card': 'number'}], correct_when='Says 57, 57, 19 and 76 (or holds up the cards): QR 57; QR 57 + QR 19 = QR 76', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': '?', 'parts': [25, 32, 19], 'unit': 'QR'}),
        dict(mode='tap', card='word', prompt='Point to the right amount.', choices=['QR 35', 'QR 36', 'QR 37'], answer='QR 36', correct_when='Points to or taps QR 36: QR 36', tool={'k': 'bundles', 'tens': 6, 'ones': 4}),
    ],
    "youdo": [
        dict(mode='tap', card='word', prompt='Point to the right amount.', choices=['QR 9', 'QR 10', 'QR 11'], answer='QR 10', correct_when='Points to or taps QR 10: QR 10', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': 50, 'parts': [20, 20, '?'], 'unit': 'QR'}),
        dict(mode='say', prompt='Tell me the answers, then show each number with your cards.', frame='20 + 5 = ___, ___ − 10 = ___', correct_when='Says 25 and 15 (or holds up the cards): QR 25; QR 15', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': 25, 'parts': [20, 5], 'unit': 'QR'}),
        dict(mode='say', prompt='Tell me the answers, then show each number with your cards.', frame='6 + 3 = ___, 10 − ___ = ___', correct_when='Says 9 and 1 (or holds up the cards): QR 9; QR 1', tool={'k': 'coins', 'bills': [10], 'coins': []}),
        dict(mode='tap', card='word', prompt='Point to the right amount.', choices=['QR 72', 'QR 73', 'QR 74'], answer='QR 73', correct_when='Points to or taps QR 73: QR 73', tool={'k': 'bundles', 'tens': 6, 'ones': 13}),
        dict(mode='tap', card='word', prompt='Point to the right one.', choices=['55 dh', '25 dh', '35 dh', '135 dh'], answer='25 dh', correct_when='Points to or taps 25 dh: b) 25 dh', tool={'k': 'coins', 'bills': [], 'coins': [50, 25, 5]}),
        dict(mode='tap', card='word', prompt='Point to the right amount.', choices=['QR 23', 'QR 24', 'QR 25'], answer='QR 24', correct_when='Points to or taps QR 24: QR 24 (83 − 22 = 61, 61 − 37 = 24)', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': 83, 'parts': [22, 37, '?'], 'unit': 'QR'}),
        dict(mode='say', prompt='Tell me the answers, then show each number with your cards.', frame='The change is QR ___., Bilal found the ___.', correct_when='Says QR 16 is the total cost (9 + 7). The change is QR 20 − QR 16 = QR 4. (or holds up the cards): QR 16 is ...', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': 20, 'parts': [16, '?'], 'unit': 'QR'}),
        dict(mode='tap', card='word', prompt='Point to the right amount.', choices=['QR 8', 'QR 9', 'QR 10'], answer='QR 9', correct_when='Points to or taps QR 9: QR 9 more (6 + 12 = 18, 18 − 9 = 9)', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': 18, 'parts': [9, '?'], 'unit': 'QR'}),
    ],
    "exit": [
        dict(mode='say', prompt='Tell me the answers, then show each number with your cards.', frame='30 + 15 = ___, ___ − 20 = ___', correct_when='Says 45 and 25 (or holds up the cards): QR 45; QR 25', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': 45, 'parts': [30, 15], 'unit': 'QR'}),
        dict(mode='say', prompt='Tell me the answers, then show each number with your cards.', frame='8 + 5 = ___, 20 − ___ = ___', correct_when='Says 13 and 7 (or holds up the cards): QR 13; QR 7', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': 13, 'parts': [8, 5], 'unit': 'QR'}),
    ],
})

# ---------- L3 word problems (Tim, 11 Dec): Read, Circle, Draw, Write, Solve, the same routine as G2; G1 reads as a
# class echo (the teacher reads a short chunk, the class says it back); one bar per step ----------
import defs._wordprob as WP  # noqa: E402
_g = "g1"
WP.rcdws(L, {}, {
    ("ido", 0): dict(steps=WP.two(_g, "15, 12 and 17", "Put together", "15 + 12 = 27", "Take away", "27 − 17 = 10", "Point to 27 in both bars.")),
    ("ido", 1): dict(steps=WP.R(_g, "36, 25 and QR 1", "Draw a Put together bar.", "Step 1: 36 + 25 = 61.", "QR 1 is 100 dh.",
                                "Draw a Take away bar.", "Step 2: 100 − 61 = 39.", "Why? Point to the 61 spent.")),
    ("wedo", 0): dict(steps=WP.two(_g, "2 notes of QR 10 and 12", "Put together", "10 + 10 = 20", "Take away", "20 − 12 = 8", "Point to QR 20 in both bars.")),
    ("wedo", 1): dict(steps=WP.R(_g, "45, 30 and QR 1", "Draw a Put together bar.", "Step 1: 45 + 30 = 75.", "Draw a Take away bar.",
                                 "Step 2: 100 − 75 = 25.", "False: 75 dh is the cost.", "Why? Point to the change.")),
    ("wedo", 2): dict(steps=WP.R(_g, "25, 32 and 19", "Draw a Put together bar.", "Step 1: 25 + 32 = 57.", "Step 2: 57 + 19 = 76.",
                                 "Why? Point to the whole.")),
    ("wedo", 3): dict(steps=WP.R(_g, "64 and 28", "Draw a Take away bar.", "Write 64 − 28 = ?", "Subtract in columns: 64 − 28 = 36.",
                                 "Check: 36 + 28 = 64.", "Why? Point to the part left.")),
    ("youdo", 1): dict(steps=WP.two(_g, "20, 5 and 10", "Put together", "20 + 5 = 25", "Take away", "25 − 10 = 15", "Point to 25 in both bars.")),
    ("youdo", 2): dict(steps=WP.two(_g, "6, 3 and QR 10", "Put together", "6 + 3 = 9", "Take away", "10 − 9 = 1", "Point to the 9 spent.")),
    ("youdo", 3): dict(steps=WP.R(_g, "47 and 26", "Draw a Put together bar.", "Write 47 + 26 = ?", "Add in columns: 47 + 26 = 73.",
                                  "Check: 73 − 26 = 47.", "Why? Point to the whole.")),
    ("youdo", 4): dict(steps=WP.two(_g, "80, 25 and 30", "Put together", "25 + 30 = 55", "Take away", "80 − 55 = 25", "Point to the 55 spent.")),
    ("youdo", 5): dict(steps=WP.two(_g, "83, 22 and 37", "Take away", "83 − 22 = 61", "Take away", "61 − 37 = 24", "Point to 61 in both bars.")),
    ("youdo", 6): dict(steps=WP.R(_g, "20, 9 and 7", "Draw a Put together bar.", "Step 1: 9 + 7 = 16.", "Draw a Take away bar.",
                                  "Step 2: 20 − 16 = 4.", "Bilal is wrong: QR 16 is the cost.", "Why? Point to the change.")),
    ("youdo", 7): dict(steps=WP.two(_g, "6, 12 and 9", "Put together", "6 + 12 = 18", "Compare", "18 − 9 = 9", "Point to the gap.")),
    ("exit", 0): dict(steps=WP.two(_g, "30, 15 and 20", "Put together", "30 + 15 = 45", "Take away", "45 − 20 = 25", "Point to 45 in both bars.")),
    ("exit", 1): dict(steps=WP.two(_g, "8, 5 and QR 20", "Put together", "8 + 5 = 13", "Take away", "20 − 13 = 7", "Point to the 13 spent.")),
})
WP.learn(L, _g, "Read, Circle, Draw, Write, Solve.<br>Step 1: find the hidden number.<br>Step 2: use that answer.")
WP.vpics(L)
