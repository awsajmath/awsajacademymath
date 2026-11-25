"""Grade 3 · Calculate with money (US: dollars & cents) (3.OA.D.8, 4.MD.A.2), taught in Qatari money (QR 3.19).
Sources: WRM Y4 Summer Block 2 (Money) Step 5 teaching slides, worksheet, answers, true or false, TA pre-teach and its
Guide D teaching guide (Curriculum Hub). Add and subtract amounts by partitioning into riyals and dirhams and putting
them back together (exchange 100 dh for QR 1), count up on a number line to subtract or find change, bar models for a
missing part. Pictures redrawn: part-whole bars, count-up number lines, shop items with price tags, H T O columns in
dirhams. Test formats added: column addition / subtraction, 3-option multiple choice, true or false with "Explain why",
a 2-step change problem with its own grid. Year build yb53 (24 Nov)."""
from defs._yb53 import (gd, N, attach, finish_warm, guide, big, fr, pick, wq, Wm, calc, TF, choices, keep_amounts,
                        mc, lines, shop, bar2, jline, col_sum, col)

PART = fr("riyals: QR {S}") + fr("dirhams: {S} dh") + fr("total: QR {B}")
C = lambda bills=(), coins=(): {"k": "coins", "bills": list(bills), "coins": list(coins), "grade": 3}
PW = lambda whole, parts: {"k": "barmodel", "mode": "partwhole", "whole": whole, "parts": parts, "unit": "QR"}
NL = lambda a, b, jumps: {"k": "numberline", "from": a, "to": b, "step": 0.1, "labels": "ends", "jumps": jumps}

WARM4 = [
    calc("6 × 8 =", "48", "Multiplication", "fluency"),
    Wm(big("Round QR 4.65 to the nearest riyal.") + big("QR {B}"), "QR 5", "Round QR 4.65 to the nearest riyal.", "Money", "last week"),
    calc("523 − 248 =", "275", "Subtraction", "last month"),
    calc("20 ÷ 4 =", "5", "Division", "last term"),
]

L = dict(
    id="G3_Calculate_with_money", warm_h=30, check_h=46,
    tools=["coins", "barmodel", "numberline", "column"],
    grade="Grade 3",
    title="Calculate with money (US: dollars & cents)",
    ican="I can add and subtract amounts of money.",
    ccss="3.OA.D.8, 4.MD.A.2",
    wrm="WRM Year 4 · Summer Block 2 · Step 5",
    prereq=[
        dict(q=big("135 dh =") + big("QR {B}"), a="QR 1.35", slide="135 dh = QR ___"),
        dict(q=wq("What is QR 1 more than QR 5.42?", None, "QR {B}"), a="QR 6.42", slide="What is QR 1 more than QR 5.42?"),
        dict(q=big("82 − 55 = {B}"), a="27", slide="82 − 55 = ___", calc=True),
    ],
    intro=dict(
        vocab=[("total", "all the amounts added together"), ("change", "the money you get back"), ("difference", "how much more one amount is")],
        svg=bar2(["QR 3.19", "QR 1.54"], whole=None, w=440, h=60, fs=28),
        rule="Add the riyals: QR 3 + QR 1 = QR 4. Add the dirhams: 19 + 54 = 73 dh. The total is QR 4.73.",
        stem="QR ___ + QR ___ = QR ___, and ___ dh + ___ dh = ___ dh, so the total is QR ___.",
    ),
    ido=[
        dict(prompt="Add. QR 3.19 + QR 1.54", work=PART, a="QR 4 and 73 dh = QR 4.73",
             notes="Riyals: 3 + 1 = 4. Dirhams: 19 + 54 = 73. Put them together: QR 4.73."),
        dict(prompt="Add. QR 2.65 + QR 1.50", work=PART, a="QR 3 and 115 dh = QR 4.15",
             notes="Riyals: 2 + 1 = 3. Dirhams: 65 + 50 = 115 dh. 100 dh is QR 1, so QR 3 + QR 1.15 = QR 4.15."),
        dict(prompt="Count up to subtract. QR 5 − QR 2.52",
             svg=jline([(0.03, "QR 2.52"), (0.3, "QR 2.60"), (0.56, "QR 3"), (0.97, "QR 5")], [(0, 1, "+8 dh"), (1, 2, "+40 dh"), (2, 3, "+QR 2")], fs=24, w=620),
             work=fr("QR {B}"), a="QR 2.48", notes="Count up from QR 2.52: + 8 dh to QR 2.60, + 40 dh to QR 3, + QR 2 to QR 5. Jumps: QR 2.48."),
    ],
    wedo=[
        dict(prompt="Subtract. QR 4.80 − QR 1.30", work=fr("riyals: QR {S}") + fr("dirhams: {S} dh") + fr("QR {B}"), a="QR 3.50",
             notes="Riyals: 4 − 1 = 3. Dirhams: 80 − 30 = 50. QR 3.50."),
        dict(prompt="Add in columns. Use dirhams. QR 3.45 + QR 2.38", work=col_sum(345, 238) + fr("= QR {B}"), a="583 dh = QR 5.83",
             notes="345 dh + 238 dh. Ones: 5 + 8 = 13, exchange 10 ones. Tens: 4 + 3 + 1 = 8. Hundreds: 5. 583 dh = QR 5.83."),
        dict(prompt="Nadia pays QR 10 for a book. Find her change.", svg=shop([("book", "QR 6.75")], s=100, fs=28), work=fr("QR {B}"), a="QR 3.25",
             notes="Count up from QR 6.75: + 25 dh to QR 7, + QR 3 to QR 10. Change: QR 3.25."),
        dict(prompt="Find the missing part.", svg=bar2(["QR 5.20", "?"], whole="QR 8.50", w=420, h=58, fs=28), work=fr("QR {B}"), a="QR 3.30",
             notes="Whole − part = missing part. QR 8.50 − QR 5.20: riyals 8 − 5 = 3, dirhams 50 − 20 = 30. QR 3.30."),
    ],
    youdo=[
        dict(stars=1, prompt="Add. QR 2.30 + QR 4.50", work=fr("QR {B}"), a="QR 6.80"),
        dict(stars=1, prompt="Subtract. QR 7.60 − QR 3.20", work=fr("QR {B}"), a="QR 4.40"),
        dict(stars=1, prompt="Subtract in columns. 845 dh − 378 dh", work=col_sum(845, 378, "-") + fr("= QR {B}"), a="467 dh = QR 4.67"),
        dict(stars=2, prompt="Add. QR 3.75 + QR 2.50", work=fr("QR {B}"), a="QR 6.25"),
        dict(stars=2, prompt="QR 10 − QR 4.35. Circle the answer.", work=mc(["QR 6.65", "QR 5.65", "QR 6.35"]), a="b) QR 5.65"),
        dict(stars=2, prompt="True or false? QR 3.60 + QR 2.50 = QR 5.110. Explain why.", work=TF + fr("because") + lines(1),
             a="False. 60 + 50 = 110 dh = QR 1.10, so the total is QR 6.10."),
        dict(stars=3, prompt="Ali buys a pen for QR 2.45 and a notebook for QR 3.80. He pays with QR 10. Find his change.",
             work=fr("QR {B}"), a="QR 3.75 (total QR 6.25)", multistep=True),
        dict(stars=3, prompt="Complete. QR 4.65 + QR ___ = QR 7", work=fr("QR {B}"), a="QR 2.35"),
    ],
    exit=[
        dict(wide=True, prompt="Add. QR 3.19 + QR 1.54", work=fr("QR {B}"), a="QR 4.73"),
        dict(wide=True, prompt="Subtract. QR 5 − QR 2.52", work=fr("QR {B}"), a="QR 2.48"),
    ],
)
L["student_intro"] = "In this lesson we will add and subtract money. We work with the riyals and the dirhams."
finish_warm(L, WARM4, "Double 6 × 4 for 6 × 8; mark QR 4.50 on a number line; subtract the hundreds, tens, ones with exchange; share 20 counters into 4 groups.")

L["guide_src"] = "Guide D · WRM Y4 · Summer · Block 2 · Step 5 · Calculate with money"
L["guide_url"] = "https://drive.google.com/file/d/1jedA_zntolNwTcz61F2cCS2aJZd8JIYR/view"
L["guide"] = guide(
    one="We add and subtract money by partitioning into riyals and dirhams, working on each part and putting them back together, or by counting up on a number line: “QR ___ + QR ___ = QR ___, and ___ dh + ___ dh = ___ dh, so the total is QR ___.”",
    dnm="100 dh make QR 1: 65 dh + 50 dh = 115 dh = QR 1.15, never QR 3.115. To subtract from a whole riyal amount, count up.",
    model="Plain notes and coins on a part-whole mat, a bar model, a count-up number line (to the next 10 dh, the next riyal, then on).",
    avoid="Writing 3 digits after the point (QR 5.110). “Bigger take smaller” in the dirhams. Lining up digits without place value.",
    strands=["multiplication (fluency)", "money (last week)", "subtraction (last month)", "division (last term)"],
    checks=["135 dh = QR 1.35.", "QR 1 more than QR 5.42 is QR 6.42.", "82 − 55 = 27."],
    gate="if converting dirhams to riyals (135 dh = QR 1.35) is shaky, exchanges fail: run the TA pre-teach (convert and partition) first.",
    vocab=[("total", "all the amounts added together"), ("change", "the money you get back"), ("difference", "how much more one amount is")],
    words=["“Add the riyals. Add the dirhams. Put them together.”", "“Is it 100 dirhams or more? Exchange for QR 1.”",
           "“Count up: to the next 10 dirhams, to the next riyal, then on.”", "“Which part is missing? Whole take part.”"],
    routine="Split into riyals and dirhams, calculate each, exchange 100 dh if needed, put together, say the total.",
    route=["Recall: 135 dh = QR 1.35; QR 1 more.", "Add with no exchange: QR 3.19 + QR 1.54 = QR 4.73.",
           "Add with an exchange: 65 + 50 = 115 dh = QR 1.15.", "Subtract from a whole: count up from QR 2.52 to QR 5.",
           "Columns in dirhams: 345 + 238 = 583 dh = QR 5.83.", "Change and missing parts with a bar model."],
    ido_watch=["<b>Writes QR 3.115:</b> “115 dirhams is more than 100. Exchange QR 1.”",
               "<b>Counts up and forgets a jump:</b> “Add all the jumps: 8 dh, 40 dh, QR 2.”"],
    talk="Partner A does the riyals, partner B the dirhams. Together: “So the total is QR ___.” Swap.",
    wedo_watch=["<b>Subtracts QR 6.75 from QR 10 as QR 4.35 (digit by digit):</b> “Count up from QR 6.75 to QR 7.”",
                "<b>Adds whole and part:</b> “The whole is the top bar. Whole take part.”"],
    stuck="Build it with notes and coins: exchange a QR 1 note for 100 dh of coins when the dirhams run out or pass 100.",
    indep="Check every student's first ★ problem within 2 minutes. Keep notes, coins and number lines on the tables. Read each question aloud.",
    skip="Protect: add and subtract by partitioning. Leave the ★★★ change problem until 1-step problems are secure.",
    exits=["QR 4.73: adds riyals and dirhams.", "QR 2.48: counts up to subtract from a whole."],
    show="Show QR 3.60 + QR 2.50 = QR 5.110. “Is this right? Why not?” (110 dh = QR 1.10: QR 6.10.)",
    stems="“QR ___ + QR ___ = QR ___.” “___ dh + ___ dh = ___ dh.” “I count up ___, ___ and ___.”",
    support="Plain QR notes and coins, part-whole mats, blank number lines, H T O column frames.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: total, change, difference.",
                      point="Money has 2 parts: riyals and dirhams. We add each part, then put them together. 100 dh make QR 1, so 100 dirhams or more become a riyal.",
                      ell="Push 2 amounts together: “total”. Give coins back: “change”. Hold 2 amounts side by side: “difference”. Students echo.",
                      student="“QR 3 + QR 1 = QR 4, and 19 dh + 54 dh = 73 dh, so the total is QR 4.73.” Choral, partner, alone.",
                      tier2="Build both amounts with notes and coins. Put the notes together, then the coins. Count.")

attach(L, {
    "prereq": [
        N("In this problem we convert dirhams.", "100 dh is QR 1, so 135 dh is QR 1 and 35 dh.", ["Split: 100 + 35.", "QR 1 and 35 dh.", "QR 1.35."],
          "Frame: “135 dh = QR 1.35.”", "Group coins into 100.", "Writing QR 13.5. Response: “How many hundreds?”", tools=[C((1,), (25, 10))]),
        N("In this problem we add QR 1.", "Only the riyals change: 5 becomes 6. The dirhams stay.", ["QR 5 + QR 1 = QR 6.", "Keep 42 dh.", "QR 6.42."],
          "Frame: “QR 1 more is ___.”", "Add a QR 1 note.", "Writing QR 5.43. Response: “QR 1 more, not 1 dh.”", tools=[C((5, 1), (25, 10, 5, 1, 1))]),
        N("In this problem we subtract.", "82 − 55: count up from 55: + 5 to 60, + 22 to 82: 27.", ["55 + 5 = 60.", "60 + 22 = 82.", "5 + 22 = 27."],
          "Frame: “82 − 55 = 27.”", "Use a number line.", "Writing 33 (bigger take smaller). Response: “Count up from 55.”",
          stuck="Gate: if this is not secure, run the TA pre-teach first.", tools=[col("-", 82, 55)]),
    ],
    "ido": [
        N("In this problem we add 2 amounts.", "Add riyals to riyals and dirhams to dirhams, then put them together.",
          ["Riyals: 3 + 1 = 4.", "Dirhams: 19 + 54 = 73.", "QR 4.73."], "Point to the riyals, then the dirhams.", "Build both amounts. Join notes, then coins.",
          "Writing QR 4.37 (swaps). Response: “Read the dirhams again.”", say="“Add the riyals. Add the dirhams.”", student="“The total is QR 4.73.”",
          tools=[C((1, 1, 1, 1), (50, 10, 10, 1, 1, 1)), PW("?", [3.19, 1.54])]),
        N("In this problem the dirhams make more than QR 1.", "65 + 50 = 115 dh, which is QR 1 and 15 dh, so add QR 1 to the riyals.",
          ["Riyals: 2 + 1 = 3.", "Dirhams: 65 + 50 = 115.", "115 dh = QR 1.15.", "QR 3 + QR 1.15 = QR 4.15."],
          "Frame: “115 dh is QR 1 and 15 dh.”", "Swap 100 dh of coins for a QR 1 note.", "Writing QR 3.115. Response: “Exchange 100 dh for QR 1.”",
          tools=[C((1, 1, 1), (50, 50, 10, 5))]),
        N("In this problem we count up to subtract.", "From QR 2.52, jump to the next 10 dh, the next riyal, then on to QR 5. The jumps are the answer.",
          ["+ 8 dh to QR 2.60.", "+ 40 dh to QR 3.", "+ QR 2 to QR 5.", "QR 2 and 48 dh = QR 2.48."], "Frame: “I count up 8, 40 and QR 2.”",
          "Count up with coins from QR 2.52.", "Writing QR 3.52 (subtracts digits). Response: “Count up the jumps.”", tools=[NL(2.5, 5, [[2.52, 2.6, "+8 dh"], [2.6, 3, "+40 dh"], [3, 5, "+QR 2"]])]),
    ],
    "wedo": [
        N("In this problem we subtract by parts.", "Subtract riyals from riyals and dirhams from dirhams.", ["Riyals: 4 − 1 = 3.", "Dirhams: 80 − 30 = 50.", "QR 3.50."],
          "Frame: “QR 4 − QR 1 = QR 3.”", "Take away notes, then coins.", "Writing QR 3.5 (fine) or QR 3.05. Response: “50 dirhams is 0.50.”",
          tools=[C((1, 1, 1, 1), (50, 25, 5))]),
        N("In this problem we add in columns.", "Change to dirhams (345 and 238), add in H T O columns, then change back: 583 dh = QR 5.83.",
          ["Ones: 5 + 8 = 13: write 3, exchange 1 ten.", "Tens: 4 + 3 + 1 = 8.", "Hundreds: 3 + 2 = 5.", "583 dh = QR 5.83."], "Frame: “I exchanged 10 ones.”",
          "Use 100 dh notes, 10 dh and 1 dh coins.", "Forgetting the exchanged ten (573). Response: “Did you add the 1 ten?”", tools=[col("+", 345, 238)]),
        N("In this problem Nadia gets change.", "Change = what she paid − the price. Count up from QR 6.75 to QR 10.",
          ["+ 25 dh to QR 7.", "+ QR 3 to QR 10.", "Change: QR 3.25."], "Pre-teach “change”: money back.", "Count up with coins and notes.",
          "Writing QR 4.35 (10 − 6, 75 − 10?). Response: “Count up from QR 6.75.”", tools=[NL(6.5, 10, [[6.75, 7, "+25 dh"], [7, 10, "+QR 3"]])]),
        N("In this problem we find a missing part.", "Whole − part = the other part: QR 8.50 − QR 5.20 = QR 3.30.", ["Riyals: 8 − 5 = 3.", "Dirhams: 50 − 20 = 30.", "QR 3.30."],
          "Frame: “The missing part is QR ___.”", "Point to whole and part on the bar.", "Adding (QR 13.70). Response: “The whole is already the top.”",
          tools=[PW(8.5, [5.2, "?"])]),
    ],
    "youdo": [
        N("In this problem we add.", "Riyals: 2 + 4; dirhams: 30 + 50.", ["QR 6.", "80 dh.", "QR 6.80."], "Frame: “The total is QR 6.80.”",
          "Use notes and coins.", "Writing QR 6.8 or QR 6.08. Response: “80 dirhams is 0.80.”", tell="“Riyals, then dirhams.”", tools=[PW("?", [2.3, 4.5])]),
        N("In this problem we subtract.", "Riyals: 7 − 3; dirhams: 60 − 20.", ["QR 4.", "40 dh.", "QR 4.40."], "Frame: “QR ___ is left.”",
          "Take notes, then coins.", "Writing QR 10.80 (adds). Response: “Subtract: take away.”", tell="“Take away riyals, then dirhams.”", tools=[PW(7.6, [3.2, "?"])]),
        N("In this problem we subtract in columns.", "Ones 5 − 8: exchange a ten; tens: exchange a hundred.", ["15 − 8 = 7.", "13 − 7 = 6.", "7 − 3 = 4.", "467 dh = QR 4.67."],
          "Frame: “I exchanged ___.”", "Use base 10 or coins.", "Writing 533 (bigger take smaller). Response: “Is there enough on top?”",
          tell="“Start with the ones. Not enough? Exchange.”", tools=[col("-", 845, 378)]),
        N("In this problem the dirhams pass 100.", "75 + 50 = 125 dh = QR 1.25: add it to QR 5.", ["Riyals: 3 + 2 = 5.", "Dirhams: 75 + 50 = 125.", "QR 5 + QR 1.25 = QR 6.25."],
          "Frame: “125 dh is QR 1.25.”", "Exchange 100 dh coins for a note.", "Writing QR 5.125. Response: “Exchange 100 dh.”",
          tell="“100 dh or more? Make a riyal.”", tools=[C((1, 1, 1, 1, 1), (50, 50, 25, 25, 25))]),
        N("In this problem we choose the answer.", "Count up from QR 4.35: + 65 dh to QR 5, + QR 5 to QR 10: QR 5.65.",
          ["+ 65 dh to QR 5.", "+ QR 5 to QR 10.", "Circle b) QR 5.65."], "Read each choice aloud.", "Count up on a number line.",
          "Circling a) QR 6.65. Response: “Check: QR 4.35 + QR 6.65 is QR 11.”", tell="“Work it out first. Then circle.”",
          tools=[NL(4, 10, [[4.35, 5, "+65 dh"], [5, 10, "+QR 5"]])]),
        N("In this problem we check a statement.", "60 + 50 = 110 dh, which is QR 1.10, so the total is QR 6.10, not QR 5.110.",
          ["Riyals: 5.", "Dirhams: 110 = QR 1.10.", "QR 6.10. False."], "Frame: “It is false because ___.”", "Exchange 100 dh for a note.",
          "Circling true. Response: “Can money have 3 digits after the point?”", tell="“Check the dirhams. Exchange 100.”", tools=[C((1, 1, 1, 1, 1), (50, 10, 50))]),
        N("In this problem Ali buys 2 things.", "Two steps: total the prices (QR 6.25), then count up to QR 10 for the change.",
          ["QR 2.45 + QR 3.80 = QR 6.25.", "Count up: + 75 dh to QR 7, + QR 3 to QR 10.", "Change: QR 3.75."],
          "Frame: “Step 1: the total is ___. Step 2: the change is ___.”", "Draw a bar on the grid: QR 10 split into the total and the change.",
          "Subtracting only one price. Response: “He buys 2 things.”", tell="“Step 1: add. Step 2: count up to QR 10.”",
          reveals="Plans 2 steps.", tools=[PW(10, [6.25, "?"])]),
        N("In this problem we find a missing amount.", "Count up from QR 4.65 to QR 7: + 35 dh to QR 5, + QR 2 to QR 7.",
          ["+ 35 dh to QR 5.", "+ QR 2 to QR 7.", "QR 2.35."], "Frame: “The missing amount is QR ___.”", "Use a number line.",
          "Writing QR 11.65 (adds). Response: “What do we add to QR 4.65 to make QR 7?”", tell="“Count up to QR 7.”",
          reveals="Uses the inverse. Skip if overloaded.", tools=[NL(4.5, 7, [[4.65, 5, "+35 dh"], [5, 7, "+QR 2"]])]),
    ],
    "exit": [
        N("In this problem we add.", "QR 4.73.", ["Riyals 4.", "Dirhams 73."], "Read the question aloud.", "Read aloud.",
          "Writing QR 4.37. Note it; do not correct now.", reveals="Adds riyals and dirhams."),
        N("In this problem we subtract from a whole.", "QR 2.48.", ["Count up 8, 40, QR 2."], "Read the question aloud.", "Read aloud.",
          "Writing QR 3.52. Note it for tomorrow.", reveals="Counts up to subtract."),
    ],
})
keep_amounts(L)
