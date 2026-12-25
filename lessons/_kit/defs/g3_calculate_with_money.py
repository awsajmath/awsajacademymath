"""Grade 3 · Calculate with money (riyals and dirhams) (3.OA.D.8, 4.MD.A.2), taught in Qatari money (QR 3 and 19 dh), no decimal point in Grade 3 (Tim, 27 Nov).
Sources: WRM Y4 Summer Block 2 (Money) Step 5 teaching slides, worksheet, answers, true or false, TA pre-teach and its
Guide D teaching guide (Curriculum Hub). Add and subtract amounts by breaking apart into riyals and dirhams and putting
them back together (exchange 100 dh for QR 1), count up on a number line to subtract or find change, bar models for a
missing part. Pictures redrawn: part-whole bars, count-up number lines, shop items with price tags, H T O columns in
dirhams. Test formats added: column addition / subtraction, 3-option multiple choice, true or false with "Explain why",
a 2-step change problem with its own grid. Year build yb53 (24 Nov)."""
from defs._yb53 import (gd, N, attach, finish_warm, guide, big, fr, pick, wq, Wm, calc, TF, choices, keep_amounts,
                        mc, lines, shop, bar2, jline, col_sum, col)

PART = fr("riyals: QR {S}") + fr("dirhams: {S} dh") + fr("total: QR {S} and {S} dh")
C = lambda bills=(), coins=(): {"k": "coins", "bills": list(bills), "coins": list(coins), "grade": 3}
PW = lambda whole, parts: {"k": "barmodel", "mode": "partwhole", "whole": whole, "parts": parts, "unit": "dh"}      # amounts in dirhams
NL = lambda a, b, jumps: {"k": "numberline", "from": a, "to": b, "step": 10, "labels": "ends", "jumps": jumps}      # in dirhams

WARM4 = [
    calc("6 × 8 =", "48", "Multiplication", "fluency"),
    Wm(big("Round 347 to the nearest 10.") + big("{B}"), "350", "Round 347 to the nearest 10.", "Place value", "last term"),
    calc("523 − 248 =", "275", "Subtraction", "last month"),
    calc("20 ÷ 4 =", "5", "Division", "last term"),
]

L = dict(
    id="G3_Calculate_with_money", warm_h=30, check_h=46,
    tools=["coins", "barmodel", "numberline", "column"],
    grade="Grade 3",
    title="Calculate with money (riyals and dirhams)",
    ican="I can add and subtract amounts of money.",
    ccss="3.OA.D.8, 4.MD.A.2",
    wrm="WRM Year 4 · Summer Block 2 · Step 5",
    prereq=[
        dict(q=wq("Write 135 dh in riyals and dirhams.", None, "QR {B} and {B} dh"), a="QR 1 and 35 dh", slide="135 dh = QR ___ and ___ dh"),
        dict(q=wq("What is QR 1 more than QR 5 and 42 dh?", None, "QR {B} and {B} dh"), a="QR 6 and 42 dh", slide="What is QR 1 more than QR 5 and 42 dh?"),
        dict(q=big("82 − 55 = {B}"), a="27", slide="82 − 55 = ___", calc=True),
    ],
    intro=dict(
        vocab=[("total", "all the amounts added together"), ("change", "the money you get back"), ("difference", "how much more one amount is")],
        svg=bar2(["QR 3 and 19 dh", "QR 1 and 54 dh"], whole=None, w=520, h=60, fs=26),
        rule="Add the riyals: QR 3 + QR 1 = QR 4. Add the dirhams: 19 + 54 = 73 dh. The total is QR 4 and 73 dh.",
        stem="QR ___ + QR ___ = QR ___, and ___ dh + ___ dh = ___ dh, so the total is QR ___ and ___ dh.",
    ),
    ido=[
        dict(prompt="Add. QR 3 and 19 dh + QR 1 and 54 dh", work=PART, a="QR 4 and 73 dh",
             notes="Riyals: 3 + 1 = 4. Dirhams: 19 + 54 = 73. Put them together: QR 4 and 73 dh."),
        dict(prompt="Add. QR 2 and 65 dh + QR 1 and 50 dh", work=PART, a="QR 3 and 115 dh = QR 4 and 15 dh",
             notes="Riyals: 2 + 1 = 3. Dirhams: 65 + 50 = 115 dh. 100 dh is QR 1, so QR 3 + QR 1 and 15 dh = QR 4 and 15 dh."),
        dict(prompt="Count up to subtract. 500 dh − 252 dh",
             svg=jline([(0.03, "252 dh"), (0.3, "260 dh"), (0.56, "300 dh"), (0.97, "500 dh")], [(0, 1, "+8 dh"), (1, 2, "+40 dh"), (2, 3, "+200 dh")], fs=24, w=620),
             work=fr("{B} dh"), a="248 dh (QR 2 and 48 dh)", notes="Count up from 252 dh: + 8 dh to 260 dh, + 40 dh to 300 dh, + 200 dh to 500 dh. Jumps: 8 + 40 + 200 = 248 dh."),
    ],
    wedo=[
        dict(prompt="Subtract. QR 4 and 80 dh − QR 1 and 30 dh", work=fr("riyals: QR {S}") + fr("dirhams: {S} dh") + fr("QR {S} and {S} dh"), a="QR 3 and 50 dh",
             notes="Riyals: 4 − 1 = 3. Dirhams: 80 − 30 = 50. QR 3 and 50 dh."),
        dict(prompt="Add in columns. Use dirhams. QR 3 and 45 dh + QR 2 and 38 dh", work=col_sum(345, 238) + fr("= QR {S} and {S} dh"), a="583 dh = QR 5 and 83 dh",
             notes="345 dh + 238 dh. Ones: 5 + 8 = 13, exchange 10 ones. Tens: 4 + 3 + 1 = 8. Hundreds: 5. 583 dh = QR 5 and 83 dh."),
        dict(prompt="Nadia pays QR 10 for a book. Find her change.", svg=shop([("book", "QR 6 and 75 dh")], s=100, fs=28), work=fr("QR {B} and {B} dh"), a="QR 3 and 25 dh",
             notes="Count up from QR 6 and 75 dh: + 25 dh to QR 7, + QR 3 to QR 10. Change: QR 3 and 25 dh."),
        dict(prompt="Find the missing part.", svg=bar2(["QR 5 and 20 dh", "?"], whole="QR 8 and 50 dh", w=480, h=58, fs=26), work=fr("QR {B} and {B} dh"), a="QR 3 and 30 dh",
             notes="Whole − part = missing part. QR 8 and 50 dh − QR 5 and 20 dh: riyals 8 − 5 = 3, dirhams 50 − 20 = 30. QR 3 and 30 dh."),
    ],
    youdo=[
        dict(stars=1, prompt="Add. QR 2 and 30 dh + QR 4 and 50 dh", work=fr("QR {B} and {B} dh"), a="QR 6 and 80 dh"),
        dict(stars=1, prompt="Subtract. QR 7 and 60 dh − QR 3 and 20 dh", work=fr("QR {B} and {B} dh"), a="QR 4 and 40 dh"),
        dict(stars=1, prompt="Subtract in columns. 845 dh − 378 dh", work=col_sum(845, 378, "-") + fr("= QR {S} and {S} dh"), a="467 dh = QR 4 and 67 dh"),
        dict(stars=2, prompt="Add. QR 3 and 75 dh + QR 2 and 50 dh", work=fr("QR {B} and {B} dh"), a="QR 6 and 25 dh"),
        dict(stars=2, prompt="QR 10 − QR 4 and 35 dh. Circle the answer.", work=mc(["QR 6 and 65 dh", "QR 5 and 65 dh", "QR 6 and 35 dh"]), a="b) QR 5 and 65 dh"),
        dict(stars=2, prompt="True or false? QR 3 and 60 dh + QR 2 and 50 dh = QR 5 and 10 dh. Explain why.", work=TF + fr("because") + lines(1),
             a="False. 60 + 50 = 110 dh = QR 1 and 10 dh, so the total is QR 6 and 10 dh."),
        dict(stars=3, prompt="Ali buys a pen for QR 2 and 45 dh and a notebook for QR 3 and 80 dh. He pays with QR 10. Find his change.",
             work=fr("QR {B} and {B} dh"), a="QR 3 and 75 dh (total QR 6 and 25 dh)", multistep=True),
        dict(stars=3, prompt="Complete. QR 4 and 65 dh + QR ___ = QR 7", work=fr("QR {B} and {B} dh"), a="QR 2 and 35 dh"),
    ],
    exit=[
        dict(wide=True, prompt="Add. QR 2 and 36 dh + QR 1 and 42 dh", work=fr("QR {B} and {B} dh"), a="QR 3 and 78 dh"),
        dict(wide=True, prompt="Subtract. QR 6 − QR 3 and 45 dh", work=fr("QR {B} and {B} dh"), a="QR 2 and 55 dh"),
    ],
)
L["student_intro"] = "In this lesson we will add and subtract money. We work with the riyals and the dirhams."
finish_warm(L, WARM4, "Double 6 × 4 for 6 × 8; find 347 on a number line from 340 to 350; subtract the hundreds, tens, ones with exchange; share 20 counters into 4 groups.")

L["guide_src"] = "Guide D · WRM Y4 · Summer · Block 2 · Step 5 · Calculate with money"
L["guide_url"] = "https://drive.google.com/file/d/1jedA_zntolNwTcz61F2cCS2aJZd8JIYR/view"
L["guide"] = guide(
    one="We add and subtract money by breaking apart into riyals and dirhams, working on each part and putting them back together, or by counting up on a number line: “QR ___ + QR ___ = QR ___, and ___ dh + ___ dh = ___ dh, so the total is QR ___.”",
    dnm="100 dh make QR 1: 65 dh + 50 dh = 115 dh = QR 1 and 15 dh, so QR 3 and 115 dh is QR 4 and 15 dh. To subtract from a whole riyal amount, count up.",
    model="Plain notes and coins on a part-whole mat, a bar model, a count-up number line (to the next 10 dh, the next riyal, then on).",
    avoid="Leaving 100 dh or more in the dirhams, or dropping the exchanged riyal (QR 5 and 10 dh for QR 6 and 10 dh). “Bigger take smaller” in the dirhams. Lining up digits without place value.",
    strands=["multiplication (fluency)", "place value (last term)", "subtraction (last month)", "division (last term)"],
    checks=["135 dh = QR 1 and 35 dh.", "QR 1 more than QR 5 and 42 dh is QR 6 and 42 dh.", "82 − 55 = 27."],
    gate="if converting dirhams to riyals (135 dh = QR 1 and 35 dh) is shaky, exchanges fail: run the instructional assistant pre-teach (convert and break apart) first.",
    vocab=[("total", "all the amounts added together"), ("change", "the money you get back"), ("difference", "how much more one amount is")],
    words=["“Add the riyals. Add the dirhams. Put them together.”", "“Is it 100 dirhams or more? Exchange for QR 1.”",
           "“Count up: to the next 10 dirhams, to the next riyal, then on.”", "“Which part is missing? Whole take part.”"],
    routine="Split into riyals and dirhams, calculate each, exchange 100 dh if needed, put together, say the total.",
    route=["Recall: 135 dh = QR 1 and 35 dh; QR 1 more.", "Add with no exchange: QR 3 and 19 dh + QR 1 and 54 dh = QR 4 and 73 dh.",
           "Add with an exchange: 65 + 50 = 115 dh = QR 1 and 15 dh.", "Subtract from a whole: count up from 252 dh to 500 dh.",
           "Columns in dirhams: 345 + 238 = 583 dh = QR 5 and 83 dh.", "Change and missing parts with a bar model."],
    ido_watch=["<b>Writes QR 3 and 115 dh:</b> “115 dirhams is more than 100. Exchange 100 dh for QR 1.”",
               "<b>Counts up and forgets a jump:</b> “Add all the jumps: 8 dh, 40 dh, 200 dh.”"],
    talk="Partner A does the riyals, partner B the dirhams. Together: “So the total is QR ___.” Swap.",
    wedo_watch=["<b>Writes QR 4 and 25 dh (counts QR 6 to QR 10 as 4 riyals):</b> “Count up from QR 6 and 75 dh to QR 7.”",
                "<b>Adds whole and part:</b> “The whole is the top bar. Whole take part.”"],
    stuck="Build it with notes and coins: exchange a QR 1 note for 100 dh of coins when the dirhams run out or pass 100.",
    indep="Check every student's first ★ problem within 2 minutes. Keep notes, coins and number lines on the tables. Read each question aloud.",
    skip="Protect: add and subtract by breaking apart. Leave the ★★★ change problem until 1-step problems are secure.",
    exits=["QR 2 and 36 dh + QR 1 and 42 dh = QR 3 and 78 dh: adds riyals and dirhams.", "QR 6 − QR 3 and 45 dh = QR 2 and 55 dh: counts up to subtract from a whole."],
    show="Show QR 4 and 70 dh + QR 1 and 60 dh = QR 5 and 130 dh. “Is this right? Why not?” (130 dh = QR 1 and 30 dh: QR 6 and 30 dh.)",
    stems="“QR ___ + QR ___ = QR ___.” “___ dh + ___ dh = ___ dh.” “I count up ___, ___ and ___.”",
    support="Plain QR notes and coins, part-whole mats, blank number lines, H T O column frames.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: total, change, difference.",
                      point="Money has 2 parts: riyals and dirhams. We add each part, then put them together. 100 dh make QR 1, so 100 dirhams or more become a riyal.",
                      ell="Push 2 amounts together: “total”. Give coins back: “change”. Hold 2 amounts side by side: “difference”. Students echo.",
                      student="“QR 3 + QR 1 = QR 4, and 19 dh + 54 dh = 73 dh, so the total is QR 4 and 73 dh.” Choral, partner, alone.",
                      tier2="Build both amounts with notes and coins. Put the notes together, then the coins. Count.")

NOTES = {
    "prereq": [
        N("In this problem we convert dirhams.", "100 dh is QR 1, so 135 dh is QR 1 and 35 dh.", ["Split: 100 + 35.", "QR 1 and 35 dh.", "QR 1 and 35 dh."],
          "Frame: “135 dh = QR 1 and 35 dh.”", "Group coins into 100.", "Writing QR 13 and 5 dh. Response: “How many hundreds?”", tools=[C((1,), (25, 10))]),
        N("In this problem we add QR 1.", "Only the riyals change: 5 becomes 6. The dirhams stay.", ["QR 5 + QR 1 = QR 6.", "Keep 42 dh.", "QR 6 and 42 dh."],
          "Frame: “QR 1 more is ___.”", "Add a QR 1 note.", "Writing QR 5 and 43 dh. Response: “QR 1 more, not 1 dh.”", tools=[C((5,), (25, 10, 5, 1, 1))]),
        N("In this problem we subtract.", "82 − 55: count up from 55: + 5 to 60, + 22 to 82: 27.", ["55 + 5 = 60.", "60 + 22 = 82.", "5 + 22 = 27."],
          "Frame: “82 − 55 = 27.”", "Use a number line.", "Writing 33 (bigger take smaller). Response: “Count up from 55.”",
          stuck="Gate: if this is not secure, run the instructional assistant pre-teach first.", tools=[col("-", 82, 55)]),
    ],
    "ido": [
        N("In this problem we add 2 amounts.", "Add riyals to riyals and dirhams to dirhams, then put them together.",
          ["Riyals: 3 + 1 = 4.", "Dirhams: 19 + 54 = 73.", "QR 4 and 73 dh."], "Point to the riyals, then the dirhams.", "Build both amounts. Join notes, then coins.",
          "Writing QR 4 and 37 dh (swaps). Response: “Read the dirhams again.”", say="“Add the riyals. Add the dirhams.”", student="“The total is QR 4 and 73 dh.”",
          tools=[C((1, 1, 1, 1), (50, 10, 10, 1, 1, 1)), PW("?", [319, 154])]),
        N("In this problem the dirhams make more than QR 1.", "65 + 50 = 115 dh, which is QR 1 and 15 dh, so add QR 1 to the riyals.",
          ["Riyals: 2 + 1 = 3.", "Dirhams: 65 + 50 = 115.", "115 dh = QR 1 and 15 dh.", "QR 3 + QR 1 and 15 dh = QR 4 and 15 dh."],
          "Frame: “115 dh is QR 1 and 15 dh.”", "Swap 100 dh of coins for a QR 1 note.", "Writing QR 3 and 115 dh. Response: “Exchange 100 dh for QR 1.”",
          tools=[C((1, 1, 1), (50, 50, 10, 5))]),
        N("In this problem we count up to subtract.", "From 252 dh, jump to the next 10 (260 dh), the next 100 (300 dh), then on to 500 dh. The jumps are the answer.",
          ["+ 8 dh to 260 dh.", "+ 40 dh to 300 dh.", "+ 200 dh to 500 dh.", "8 + 40 + 200 = 248 dh."], "Frame: “I count up 8, 40 and 200.”",
          "Count up with coins from 252 dh (QR 2 and 52 dh).", "Writing 352 dh (subtracts digits). Response: “Count up the jumps.”", tools=[NL(250, 500, [[252, 260, "+8 dh"], [260, 300, "+40 dh"], [300, 500, "+200 dh"]])]),
    ],
    "wedo": [
        N("In this problem we subtract by parts.", "Subtract riyals from riyals and dirhams from dirhams.", ["Riyals: 4 − 1 = 3.", "Dirhams: 80 − 30 = 50.", "QR 3 and 50 dh."],
          "Frame: “QR 4 − QR 1 = QR 3.”", "Take away notes, then coins.", "Writing QR 3 and 5 dh. Response: “80 − 30 is 50 dirhams.”",
          tools=[C((1, 1, 1, 1), (50, 25, 5))]),
        N("In this problem we add in columns.", "Change to dirhams (345 and 238), add in H T O columns, then change back: 583 dh = QR 5 and 83 dh.",
          ["Ones: 5 + 8 = 13: write 3, exchange 1 ten.", "Tens: 4 + 3 + 1 = 8.", "Hundreds: 3 + 2 = 5.", "583 dh = QR 5 and 83 dh."], "Frame: “I exchanged 10 ones.”",
          "Use 100 dh notes, 10 dh and 1 dh coins.", "Forgetting the exchanged ten (573). Response: “Did you add the 1 ten?”", tools=[col("+", 345, 238)]),
        N("In this problem Nadia gets change.", "Change = what she paid − the price. Count up from QR 6 and 75 dh to QR 10.",
          ["+ 25 dh to QR 7.", "+ QR 3 to QR 10.", "Change: QR 3 and 25 dh."], "Pre-teach “change”: money back.", "Count up with coins and notes.",
          "Writing QR 4 and 25 dh (counts QR 6 to QR 10 as 4 riyals). Response: “Count up from QR 6 and 75 dh.”", tools=[NL(650, 1000, [[675, 700, "+25 dh"], [700, 1000, "+QR 3"]])]),
        N("In this problem we find a missing part.", "Whole − part = the other part: QR 8 and 50 dh − QR 5 and 20 dh = QR 3 and 30 dh.", ["Riyals: 8 − 5 = 3.", "Dirhams: 50 − 20 = 30.", "QR 3 and 30 dh."],
          "Frame: “The missing part is QR ___.”", "Point to whole and part on the bar.", "Adding (QR 13 and 70 dh). Response: “The whole is already the top.”",
          tools=[PW(850, [520, "?"])]),
    ],
    "youdo": [
        N("In this problem we add.", "Riyals: 2 + 4; dirhams: 30 + 50.", ["QR 6.", "80 dh.", "QR 6 and 80 dh."], "Frame: “The total is QR 6 and 80 dh.”",
          "Use notes and coins.", "Writing QR 6 and 8 dh. Response: “30 + 50 is 80 dirhams.”", tell="“Riyals, then dirhams.”", tools=[PW("?", [230, 450])]),
        N("In this problem we subtract.", "Riyals: 7 − 3; dirhams: 60 − 20.", ["QR 4.", "40 dh.", "QR 4 and 40 dh."], "Frame: “QR ___ is left.”",
          "Take notes, then coins.", "Writing QR 10 and 80 dh (adds). Response: “Subtract: take away.”", tell="“Take away riyals, then dirhams.”", tools=[PW(760, [320, "?"])]),
        N("In this problem we subtract in columns.", "Ones 5 − 8: exchange a ten; tens: exchange a hundred.", ["15 − 8 = 7.", "13 − 7 = 6.", "7 − 3 = 4.", "467 dh = QR 4 and 67 dh."],
          "Frame: “I exchanged ___.”", "Use base 10 or coins.", "Writing 533 (bigger take smaller). Response: “Is there enough on top?”",
          tell="“Start with the ones. Not enough? Exchange.”", tools=[col("-", 845, 378)]),
        N("In this problem the dirhams pass 100.", "75 + 50 = 125 dh = QR 1 and 25 dh: add it to QR 5.", ["Riyals: 3 + 2 = 5.", "Dirhams: 75 + 50 = 125.", "QR 5 + QR 1 and 25 dh = QR 6 and 25 dh."],
          "Frame: “125 dh is QR 1 and 25 dh.”", "Exchange 100 dh coins for a note.", "Writing QR 5 and 125 dh. Response: “Exchange 100 dh.”",
          tell="“100 dh or more? Make a riyal.”", tools=[C((1, 1, 1, 1, 1), (50, 25, 50))]),
        N("In this problem we choose the answer.", "Count up from QR 4 and 35 dh: + 65 dh to QR 5, + QR 5 to QR 10: QR 5 and 65 dh.",
          ["+ 65 dh to QR 5.", "+ QR 5 to QR 10.", "Circle b) QR 5 and 65 dh."], "Read each choice aloud.", "Count up on a number line.",
          "Circling a) QR 6 and 65 dh. Response: “Check: QR 4 and 35 dh + QR 6 and 65 dh is QR 11.”", tell="“Work it out first. Then circle.”",
          tools=[NL(400, 1000, [[435, 500, "+65 dh"], [500, 1000, "+QR 5"]])]),
        N("In this problem we check a statement.", "60 + 50 = 110 dh, which is QR 1 and 10 dh, so the total is QR 6 and 10 dh, not QR 5 and 10 dh.",
          ["Riyals: 5.", "Dirhams: 110 = QR 1 and 10 dh.", "QR 6 and 10 dh. False."], "Frame: “It is false because ___.”", "Exchange 100 dh for a note.",
          "Circling true. Response: “Where did the 100 dh go? It makes QR 1 more.”", tell="“Check the dirhams. Exchange 100.”", tools=[C((1, 1, 1, 1, 1), (50, 10, 50))]),
        N("In this problem Ali buys 2 things.", "Two steps: total the prices (QR 6 and 25 dh), then count up to QR 10 for the change.",
          ["QR 2 and 45 dh + QR 3 and 80 dh = QR 6 and 25 dh.", "Count up: + 75 dh to QR 7, + QR 3 to QR 10.", "Change: QR 3 and 75 dh."],
          "Frame: “Step 1: the total is ___. Step 2: the change is ___.”", "Draw a bar on the grid: QR 10 split into the total and the change.",
          "Subtracting only one price. Response: “He buys 2 things.”", tell="“Step 1: add. Step 2: count up to QR 10.”",
          reveals="Plans 2 steps.", tools=[PW(1000, [625, "?"])]),
        N("In this problem we find a missing amount.", "Count up from QR 4 and 65 dh to QR 7: + 35 dh to QR 5, + QR 2 to QR 7.",
          ["+ 35 dh to QR 5.", "+ QR 2 to QR 7.", "QR 2 and 35 dh."], "Frame: “The missing amount is QR ___.”", "Use a number line.",
          "Writing QR 11 and 65 dh (adds). Response: “What do we add to QR 4 and 65 dh to make QR 7?”", tell="“Count up to QR 7.”",
          reveals="Uses the inverse. Skip if overloaded.", tools=[NL(450, 700, [[465, 500, "+35 dh"], [500, 700, "+QR 2"]])]),
    ],
    "exit": [
        N("In this problem we add.", "Riyals: 2 + 1 = 3. Dirhams: 36 + 42 = 78. QR 3 and 78 dh.", ["Riyals: 2 + 1 = 3.", "Dirhams: 36 + 42 = 78.", "QR 3 and 78 dh."],
          "Read the question aloud.", "Read aloud. Notes and coins on the table.",
          "Writing QR 3 and 87 dh or QR 378. Note it; do not correct now.", reveals="Adds riyals and dirhams.", tools=[PW("?", [236, 142])]),
        N("In this problem we subtract from a whole.", "Count up from QR 3 and 45 dh to QR 6: + 5 dh, + 50 dh, + QR 2. QR 2 and 55 dh.",
          ["+ 5 dh to QR 3 and 50 dh.", "+ 50 dh to QR 4.", "+ QR 2 to QR 6.", "QR 2 and 55 dh."], "Read the question aloud.", "Read aloud.",
          "Writing QR 3 and 45 dh or QR 3 and 65 dh (subtracts digits). Note it for tomorrow.", reveals="Counts up to subtract.",
          tools=[NL(340, 600, [[345, 350, "+5 dh"], [350, 400, "+50 dh"], [400, 600, "+QR 2"]])]),
    ],
}


def S(concrete, visual, say, ideas, *tools):
    """the Visual / concrete support card for one problem (26 Nov)."""
    return dict(concrete=concrete, visual=visual, say=say, ideas=ideas, tools=list(tools))


SUP = {
    "prereq": [
        S(["Count out 135 dh in coins.", "Make a group of 100 dh.", "Swap it for a QR 1 note.", "Say: QR 1 and 35 dh."],
          ["Draw a 100 dh box and a 35 dh box.", "Label the 100 box QR 1.", "Write QR 1 and 35 dh."],
          "“100 dirhams make 1 riyal. 135 dh is 1 riyal and 35 dirhams.”", "Start with 100 dh = QR 1, then 120 dh, then 135 dh.",
          C((), (50, 50, 25, 10)), PW(135, [100, 35])),
        S(["Build QR 5 and 42 dh with a QR 5 note and coins.", "Add one QR 1 note.", "Count the notes, then the coins."],
          ["Draw the notes and coins.", "Draw one more QR 1 note.", "Only the riyals change: QR 6 and 42 dh."],
          "“1 more riyal. The riyals go up by 1. The dirhams stay the same.”", "Try QR 1 more than QR 3 and 20 dh first.",
          C((5,), (25, 10, 5, 1, 1))),
        S(["Put 55 counters in a row.", "Add counters up to 60, then up to 82.", "Count what you added: 5 and 22."],
          ["Draw a number line from 55 to 82.", "Jump + 5 to 60, then + 22 to 82.", "Add the jumps: 27."],
          "“Subtract is the difference. Count up from 55 to 82.”", "Try 62 − 55 first.",
          {"k": "numberline", "from": 50, "to": 85, "step": 5, "jumps": [[55, 60, "+5"], [60, 82, "+22"]]}, col("-", 82, 55)),
    ],
    "ido": [
        S(["Build QR 3 and 19 dh and QR 1 and 54 dh with notes and coins.", "Push the notes together: QR 4.", "Push the coins together: 73 dh."],
          ["Draw a bar: QR 3 and 19 dh and QR 1 and 54 dh.", "Write riyals under riyals, dirhams under dirhams.", "Put them together: QR 4 and 73 dh."],
          "“Riyals with riyals. Dirhams with dirhams. Then put them together.”", "Partner A adds riyals, partner B adds dirhams.",
          PW("?", [319, 154]), C((1, 1, 1), (10, 5, 1, 1, 1, 1))),
        S(["Build QR 2 and 65 dh and QR 1 and 50 dh.", "Join the coins: 115 dh.", "Swap 100 dh of coins for a QR 1 note.", "Count: QR 4 and 15 dh."],
          ["Draw 65 dh + 50 dh = 115 dh.", "Circle 100 dh. Write QR 1.", "QR 3 + QR 1 and 15 dh = QR 4 and 15 dh."],
          "“115 dirhams is more than 100. 100 dh is a riyal, so we exchange.”", "Try QR 1 and 50 dh + QR 1 and 50 dh first.",
          C((1, 1, 1), (50, 50, 10, 5)), PW("?", [265, 150])),
        S(["Build 252 dh (QR 2 and 52 dh) with notes and coins.", "Add 8 dh to make 260 dh.", "Add 40 dh to make 300 dh (QR 3), then 200 dh to make 500 dh (QR 5).", "Count what you added."],
          ["Draw a line from 252 dh to 500 dh.", "Jump to 260 dh, to 300 dh, then to 500 dh.", "Add the jumps: 248 dh."],
          "“Count up to the next 10, to the next 100, then on. The jumps are the difference.”", "Try 300 dh − 252 dh first.",
          NL(250, 500, [[252, 260, "+8 dh"], [260, 300, "+40 dh"], [300, 500, "+200 dh"]]), PW(500, [252, "?"])),
    ],
    "wedo": [
        S(["Build QR 4 and 80 dh with notes and coins.", "Take away a QR 1 note.", "Take away 30 dh of coins.", "Count what is left."],
          ["Draw a bar of QR 4 and 80 dh.", "Cross out QR 1 and 30 dh.", "Write what is left: QR 3 and 50 dh."],
          "“Take away riyals from riyals. Take away dirhams from dirhams.”", "Act it out: a partner pays QR 1 and 30 dh from QR 4 and 80 dh.",
          C((1, 1, 1, 1), (50, 25, 5)), PW(480, [130, "?"])),
        S(["Build 345 dh and 238 dh with 100 dh, 10 dh, 1 dh coins.", "Join the ones: 13. Exchange 10 ones for 1 ten.", "Join tens, then hundreds.", "583 dh = QR 5 and 83 dh."],
          ["Draw H T O columns.", "Write 345 and 238. Add the ones first.", "Write the exchanged ten under the tens."],
          "“Line up ones under ones. 10 ones make 1 ten, so we exchange.”", "Try 345 + 231 first (no exchange).",
          col("+", 345, 238), {"k": "pvchart", "digits": 583}),
        S(["Put a QR 6 and 75 dh price tag on a book.", "Count up with coins to QR 7: 25 dh.", "Count up with notes to QR 10: QR 3.", "Change: QR 3 and 25 dh."],
          ["Draw a line from QR 6 and 75 dh to QR 10.", "Jump + 25 dh to QR 7, + QR 3 to QR 10.", "Add the jumps."],
          "“Change is the money back. Count up from the price to what Nadia pays.”", "Act it out: shop keeper and buyer.",
          NL(650, 1000, [[675, 700, "+25 dh"], [700, 1000, "+QR 3"]]), C((1, 1, 1), (25,))),
        S(["Build QR 8 and 50 dh with notes and coins.", "Take away QR 5 and 20 dh.", "Count what is left."],
          ["Draw the whole bar and the part.", "Write ? on the missing part.", "Whole − part: QR 3 and 30 dh."],
          "“The whole is the top bar. Whole take away the part gives the missing part.”", "Try a whole of QR 8 and a part of QR 5 first.",
          PW(850, [520, "?"])),
    ],
    "youdo": [
        S(["Build QR 2 and 30 dh and QR 4 and 50 dh.", "Join the notes: QR 6.", "Join the coins: 80 dh."],
          ["Draw riyals and dirhams in 2 columns.", "Add each column.", "QR 6 and 80 dh."],
          "“Riyals with riyals, dirhams with dirhams.”", "Try QR 2 + QR 4 first, then add the dirhams.",
          PW("?", [230, 450]), C((1, 1, 1, 1, 1, 1), (50, 25, 5))),
        S(["Build QR 7 and 60 dh.", "Take away QR 3 in notes.", "Take away 20 dh in coins.", "Count what is left."],
          ["Draw QR 7 and 60 dh as notes and coins.", "Cross out QR 3 and 20 dh.", "QR 4 and 40 dh."],
          "“Subtract riyals, then dirhams. What is left?”", "Try QR 7 − QR 3 first.",
          PW(760, [320, "?"]), C((5, 1, 1), (50, 10))),
        S(["Build 845 with 100 dh, 10 dh and 1 dh coins.", "Not enough ones: exchange 1 ten for 10 ones.", "Take away 378, ones first."],
          ["Draw H T O columns.", "Cross out and exchange when the top is smaller.", "467 dh = QR 4 and 67 dh."],
          "“Start with the ones. Not enough? Exchange 1 ten for 10 ones.”", "Try 845 − 312 first (no exchange).",
          col("-", 845, 378), {"k": "pvchart", "digits": 845}),
        S(["Build QR 3 and 75 dh and QR 2 and 50 dh.", "Join the coins: 125 dh.", "Swap 100 dh for a QR 1 note.", "Count: QR 6 and 25 dh."],
          ["Draw 75 dh + 50 dh = 125 dh.", "Circle 100 dh = QR 1.", "QR 5 + QR 1 and 25 dh = QR 6 and 25 dh."],
          "“125 dirhams is 1 riyal and 25 dirhams.”", "Try QR 3 and 50 dh + QR 2 and 50 dh first.",
          C((1, 1, 1, 1, 1), (50, 25, 50)), PW("?", [375, 250])),
        S(["Build QR 4 and 35 dh with coins.", "Count up 65 dh to QR 5.", "Count up QR 5 to QR 10.", "Check each choice."],
          ["Draw a line from QR 4 and 35 dh to QR 10.", "Jump + 65 dh, then + QR 5.", "QR 5 and 65 dh: circle b."],
          "“Work it out first. Then find it in the choices.”", "Check a choice: QR 4 and 35 dh + QR 5 and 65 dh = QR 10?",
          NL(400, 1000, [[435, 500, "+65 dh"], [500, 1000, "+QR 5"]])),
        S(["Build QR 3 and 60 dh and QR 2 and 50 dh.", "Join the coins: 110 dh.", "Swap 100 dh for QR 1.", "Count: QR 6 and 10 dh."],
          ["Draw 60 dh + 50 dh = 110 dh.", "Circle 100 dh = QR 1.", "Compare QR 6 and 10 dh with QR 5 and 10 dh."],
          "“110 dh is QR 1 and 10 dh. The QR 1 goes with the riyals.”", "Ask: “Is QR 5 and 10 dh more or less than QR 6?”",
          C((1, 1, 1, 1, 1), (50, 10, 50)), PW("?", [360, 250])),
        S(["Put QR 2 and 45 dh and QR 3 and 80 dh tags on a pen and a notebook.", "Join the prices: QR 6 and 25 dh.", "Count up to QR 10 with coins and notes."],
          ["Draw a bar of QR 10.", "Split it: QR 6 and 25 dh and ?.", "Count up: QR 3 and 75 dh."],
          "“Step 1: the total. Step 2: the change from QR 10.”", "Do step 1 with a partner, then step 2 alone.",
          PW(1000, [245, 380, "?"]), NL(600, 1000, [[625, 700, "+75 dh"], [700, 1000, "+QR 3"]])),
        S(["Build QR 4 and 65 dh.", "Add coins to make QR 5: 35 dh.", "Add notes to make QR 7: QR 2.", "Count what you added."],
          ["Draw a bar of QR 7.", "Parts: QR 4 and 65 dh and ?.", "Count up: QR 2 and 35 dh."],
          "“What do we add to QR 4 and 65 dh to make QR 7? Count up.”", "Try QR 4 and 65 dh + ___ = QR 5 first.",
          NL(450, 700, [[465, 500, "+35 dh"], [500, 700, "+QR 2"]]), PW(700, [465, "?"])),
    ],
    "exit": [
        S(["Build QR 2 and 36 dh and QR 1 and 42 dh.", "Join the notes: QR 3.", "Join the coins: 78 dh."],
          ["Draw riyals and dirhams in 2 columns.", "Add each column.", "QR 3 and 78 dh."],
          "“Riyals with riyals, dirhams with dirhams.”", "Use only after the exit ticket, to reteach.",
          PW("?", [236, 142])),
        S(["Build QR 3 and 45 dh.", "Add 5 dh, then 50 dh to make QR 4.", "Add QR 2 to make QR 6.", "Count what you added."],
          ["Draw a line from QR 3 and 45 dh to QR 6.", "Jump + 5 dh, + 50 dh, + QR 2.", "QR 2 and 55 dh."],
          "“Count up from the smaller amount. The jumps are the difference.”", "Use only after the exit ticket, to reteach.",
          NL(340, 600, [[345, 350, "+5 dh"], [350, 400, "+50 dh"], [400, 600, "+QR 2"]])),
    ],
}
for _sec, _lst in SUP.items():
    for _n, _s in zip(NOTES[_sec], _lst): _n["support"] = _s
attach(L, NOTES)

L["warm4_guides"] = [
    gd(intro="In this box we multiply.", steps=["Find 8 × 6: 6 groups of 8.", "Count in 8s: 8, 16, 24, 32, 40, 48.", "Write 48."],
       point="6 × 8 is 6 groups of 8. Double 3 × 8 = 24: 48.", watch="Writing 42 or 54. Response: “Count in 8s on the chart.”",
       ell="Frame: “6 groups of 8 is ___.”", tier2="Use the multiplication chart: column 8, down to row 6.",
       tools=[{"k": "multchart", "col": 8, "row": 6}, {"k": "array", "rows": 6, "cols": 8}],
       support=S(["Make 6 groups of 8 counters.", "Count in 8s."], ["Draw a 6 by 8 array.", "Split it: 3 rows and 3 rows. 24 + 24 = 48."],
                 "“6 × 8 is 6 equal groups of 8.”", "Start from 5 × 8 = 40, then add 8.", {"k": "array", "rows": 6, "cols": 8, "split": 4})),
    gd(intro="In this box we round to the nearest 10.", steps=["Find the tens before and after: 340 and 350.", "Look at the ones: 7.", "7 is 5 or more: round up. 350."],
       point="347 is between 340 and 350. It is closer to 350.", watch="Writing 340 or 300. Response: “Which ten is closer on the line?”",
       ell="Frame: “347 is closer to ___.”", tier2="Point to 347 on the number line from 340 to 350.",
       tools=[{"k": "numberline", "from": 340, "to": 350, "step": 1, "labels": "ends", "marks": [347]}],
       support=S(["Build 347 with base 10: 3 hundreds, 4 tens, 7 ones.", "Add 3 ones to make the next ten: 350."],
                 ["Draw a line from 340 to 350.", "Mark 345 in the middle and 347.", "347 is past halfway: 350."],
                 "“Round to the nearest 10: which ten is closer?”", "Try 342 first.",
                 {"k": "numberline", "from": 340, "to": 350, "step": 1, "labels": [340, 345, 350], "marks": [347]})),
    gd(intro="In this box we subtract in columns.", steps=["Ones: 3 − 8: exchange 1 ten. 13 − 8 = 5.", "Tens: 1 − 4: exchange 1 hundred. 11 − 4 = 7.", "Hundreds: 4 − 2 = 2. 275."],
       point="We exchange when the top digit is smaller. 1 ten is 10 ones.", watch="Writing 325 (bigger take smaller). Response: “Is there enough on top?”",
       ell="Frame: “I exchanged 1 ___.”", tier2="Build 523 with base 10 and take away 248.",
       tools=[col("-", 523, 248)],
       support=S(["Build 523 with base 10.", "Exchange a ten for 10 ones, a hundred for 10 tens.", "Take away 248. Count: 275."],
                 ["Draw H T O columns.", "Cross out and exchange.", "Check: 275 + 248 = 523."],
                 "“Start with the ones. Not enough? Exchange.”", "Try 523 − 212 first (no exchange).",
                 col("-", 523, 248), {"k": "pvchart", "digits": 523})),
    gd(intro="In this box we divide.", steps=["Share 20 into 4 equal groups.", "Or: 4 × ___ = 20.", "Write 5."],
       point="Divide is the inverse of multiply: 4 × 5 = 20, so 20 ÷ 4 = 5.", watch="Writing 4 or 16. Response: “How many in each group?”",
       ell="Frame: “20 shared into 4 groups is ___ each.”", tier2="Share 20 counters onto 4 plates.",
       tools=[{"k": "equalgroups", "groups": 4, "each": 5, "total": 20}],
       support=S(["Share 20 counters onto 4 plates, one at a time.", "Count one plate: 5."], ["Draw 4 circles.", "Draw dots in turn until 20.", "5 in each."],
                 "“Divide means share equally. Each group gets the same.”", "Count in 4s to 20: 5 jumps.",
                 {"k": "equalgroups", "groups": 4, "each": 5, "total": 20}, {"k": "multchart", "col": 4, "row": 5})),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g
keep_amounts(L)

# ---------- best tools (G3 best-tools wave, 27 Nov; handoff/team/BESTTOOLS.md) ----------
# Each problem's 2-3 best tools, best first, pre-loaded with its own numbers (rank 1 = the model that shows the
# problem's structure; planned tools show as coming soon, at least one built tool in every row), then the Visual /
# concrete support card's (concrete_tool, visual_tool). Called last, after any no_slash / post-processing.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "array", "rows": 6, "cols": 8}, {"k": "countingstick", "step": 8}, {"k": "multchart", "col": 8, "row": 6}],
        [{"k": "numberline", "from": 340, "to": 350, "step": 1, "labels": "ends", "marks": [347]}, {"k": "zoomline", "n": 347, "from": 340, "to": 350, "showHalf": True}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 347}],
        [{"k": "base10", "a": 523, "b": 248, "op": "-", "cols": ["H", "T", "O"]}, {"k": "column", "op": "-", "a": 523, "b": 248}, {"k": "pvchart", "digits": 523}],
        [{"k": "barmodel", "mode": "group", "total": 20, "groups": 4, "each": 5}, {"k": "array", "rows": 4, "cols": 5, "showTotal": True}, {"k": "multchart", "col": 4, "row": 5}],
    ],
    "prereq": [
        [{"k": "coins", "bills": [1], "coins": [25, 10], "grade": 3}, {"k": "numberline", "from": 0, "to": 140, "step": 10, "labels": "ends", "jumps": [[0, 100, "+100"], [100, 125, "+25"], [125, 135, "+10"]], "label": "dh"}, {"k": "doublenumberline", "top": {"from": 0, "to": 2, "step": 1, "label": "QR"}, "bottom": {"from": 0, "to": 200, "step": 100, "label": "dh"}, "pairs": [["QR 1 and 35 dh", "?"]], "answers": [135]}],
        [{"k": "coins", "bills": [5], "coins": [25, 10, 5, 1, 1], "grade": 3}, {"k": "numberline", "from": 0, "to": 600, "step": 100, "labels": "ends", "jumps": [[0, 500, "+500"], [500, 525, "+25"], [525, 535, "+10"], [535, 540, "+5"], [540, 541, "+1"], [541, 542, "+1"]], "label": "dh"}, {"k": "doublenumberline", "top": {"from": 0, "to": 6, "step": 1, "label": "QR"}, "bottom": {"from": 0, "to": 600, "step": 100, "label": "dh"}, "pairs": [["QR 5 and 42 dh", "?"]], "answers": [542]}],
        [{"k": "barmodel", "mode": "partwhole", "whole": 82, "parts": [55, "?"], "answer": 27}, {"k": "numberline", "from": 50, "to": 85, "step": 5, "jumps": [[55, 60, "+5"], [60, 82, "+22"]]}, {"k": "pvchart", "cols": ["T", "O"], "digits": 82}],
    ],
    "ido": [
        [{"k": "coins", "bills": [1, 1, 1, 1], "coins": [50, 10, 10, 1, 1, 1], "grade": 3}, {"k": "doublenumberline", "top": {"from": 0, "to": 5, "step": 1, "label": "QR"}, "bottom": {"from": 0, "to": 500, "step": 100, "label": "dh"}, "pairs": [["QR 4 and 73 dh", "?"]], "answers": [473]}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [319, 154], "unit": "dh"}],
        [{"k": "coins", "bills": [1, 1, 1], "coins": [50, 50, 10, 5], "grade": 3}, {"k": "numberline", "from": 0, "to": 500, "step": 100, "labels": "ends", "jumps": [[0, 100, "+100"], [100, 200, "+100"], [200, 300, "+100"], [300, 350, "+50"], [350, 400, "+50"], [400, 410, "+10"], [410, 415, "+5"]], "label": "dh"}, {"k": "doublenumberline", "top": {"from": 0, "to": 5, "step": 1, "label": "QR"}, "bottom": {"from": 0, "to": 500, "step": 100, "label": "dh"}, "pairs": [["QR 3 and 115 dh", "?"]], "answers": [415]}],
        [{"k": "numberline", "from": 250, "to": 500, "step": 10, "labels": "ends", "jumps": [[252, 260, "+8 dh"], [260, 300, "+40 dh"], [300, 500, "+200 dh"]]}, {"k": "barmodel", "mode": "partwhole", "whole": 500, "parts": [252, "?"], "unit": "dh"}, {"k": "column", "op": "-", "a": 500, "b": 252, "mode": "steps"}],
    ],
    "wedo": [
        [{"k": "coins", "bills": [1, 1, 1, 1], "coins": [50, 25, 5], "grade": 3}, {"k": "numberline", "from": 0, "to": 500, "step": 100, "labels": "ends", "jumps": [[0, 100, "+100"], [100, 200, "+100"], [200, 300, "+100"], [300, 400, "+100"], [400, 450, "+50"], [450, 475, "+25"], [475, 480, "+5"]], "label": "dh"}, {"k": "doublenumberline", "top": {"from": 0, "to": 5, "step": 1, "label": "QR"}, "bottom": {"from": 0, "to": 500, "step": 100, "label": "dh"}, "pairs": [["QR 4 and 80 dh", "?"]], "answers": [480]}],
        [{"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [345, 238], "answer": 583}, {"k": "pvchart", "digits": 583}, {"k": "column", "op": "+", "a": 345, "b": 238}],
        [{"k": "numberline", "from": 650, "to": 1000, "step": 10, "labels": "ends", "jumps": [[675, 700, "+25 dh"], [700, 1000, "+QR 3"]]}, {"k": "barmodel", "mode": "partwhole", "whole": 1000, "parts": [675, "?"], "answer": 325}, {"k": "column", "op": "-", "a": 1000, "b": 675, "mode": "steps"}],
        [{"k": "barmodel", "mode": "partwhole", "whole": 850, "parts": [520, "?"], "unit": "dh"}, {"k": "numberline", "from": 0, "to": 850, "step": 50, "labels": "ends", "jumps": [[0, 520, "+520"], [520, 850, "+330"]], "label": "dh"}, {"k": "column", "op": "-", "a": 850, "b": 520, "mode": "steps"}],
    ],
    "youdo": [
        [{"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [230, 450], "unit": "dh"}, {"k": "numberline", "from": 0, "to": 700, "step": 50, "labels": "ends", "jumps": [[0, 230, "+230"], [230, 680, "+450"]], "label": "dh"}, {"k": "column", "op": "+", "a": 230, "b": 450, "mode": "steps"}],
        [{"k": "barmodel", "mode": "partwhole", "whole": 760, "parts": [320, "?"], "unit": "dh"}, {"k": "numberline", "from": 0, "to": 800, "step": 50, "labels": "ends", "jumps": [[0, 320, "+320"], [320, 760, "+440"]], "label": "dh"}, {"k": "column", "op": "-", "a": 760, "b": 320, "mode": "steps"}],
        [{"k": "barmodel", "mode": "partwhole", "whole": 845, "parts": [378, "?"], "answer": 467}, {"k": "pvchart", "digits": 845}, {"k": "column", "op": "-", "a": 845, "b": 378}],
        [{"k": "coins", "bills": [1, 1, 1, 1, 1], "coins": [50, 25, 50], "grade": 3}, {"k": "doublenumberline", "top": {"from": 0, "to": 7, "step": 1, "label": "QR"}, "bottom": {"from": 0, "to": 700, "step": 100, "label": "dh"}, "pairs": [["QR 5 and 125 dh", "?"]], "answers": [625]}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [375, 250], "unit": "dh"}],
        [{"k": "numberline", "from": 400, "to": 1000, "step": 10, "labels": "ends", "jumps": [[435, 500, "+65 dh"], [500, 1000, "+QR 5"]]}, {"k": "barmodel", "mode": "partwhole", "whole": 1000, "parts": [435, "?"], "answer": 565}, {"k": "column", "op": "-", "a": 1000, "b": 435, "mode": "steps"}],
        [{"k": "coins", "bills": [1, 1, 1, 1, 1], "coins": [50, 10, 50], "grade": 3}, {"k": "doublenumberline", "top": {"from": 0, "to": 7, "step": 1, "label": "QR"}, "bottom": {"from": 0, "to": 700, "step": 100, "label": "dh"}, "pairs": [["QR 5 and 110 dh", "?"]], "answers": [610]}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [360, 250], "unit": "dh"}],
        [{"k": "barmodel", "mode": "partwhole", "whole": 1000, "parts": [625, "?"], "unit": "dh"}, {"k": "barbuilder", "story": "Ali buys a pen for QR 2 and 45 dh and a notebook for QR 3 and 80 dh. He pays with QR 10. Find his change.", "target": {"mode": "partwhole", "whole": 1000, "parts": [625, "?"], "unit": "dh"}}, {"k": "numberline", "from": 0, "to": 1000, "step": 50, "labels": "ends", "jumps": [[0, 625, "+625"], [625, 1000, "+375"]], "label": "dh"}],
        [{"k": "numberline", "from": 450, "to": 700, "step": 10, "labels": "ends", "jumps": [[465, 500, "+35 dh"], [500, 700, "+QR 2"]]}, {"k": "barmodel", "mode": "partwhole", "whole": 700, "parts": [465, "?"], "unit": "dh"}, {"k": "column", "op": "+", "a": 465, "b": 235, "mode": "steps"}],
    ],
    "exit": [
        [{"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [236, 142], "unit": "dh"}, {"k": "numberline", "from": 0, "to": 400, "step": 50, "labels": "ends", "jumps": [[0, 236, "+236"], [236, 378, "+142"]], "label": "dh"}, {"k": "column", "op": "+", "a": 236, "b": 142, "mode": "steps"}],
        [{"k": "numberline", "from": 340, "to": 600, "step": 10, "labels": "ends", "jumps": [[345, 350, "+5 dh"], [350, 400, "+50 dh"], [400, 600, "+QR 2"]]}, {"k": "barmodel", "mode": "partwhole", "whole": 600, "parts": [345, "?"], "answer": 255}, {"k": "column", "op": "-", "a": 600, "b": 345, "mode": "steps"}],
    ],
})
set_support_tools(L, {
    "warm": [
        ({"k": "equalgroups", "groups": 6, "each": 8, "total": "?", "answer": 48}, {"k": "array", "rows": 6, "cols": 8}),
        ({"k": "numberline", "from": 340, "to": 350, "step": 1, "labels": [340, 345, 350], "marks": [347]}, {"k": "numberline", "from": 340, "to": 350, "step": 1, "labels": "ends", "marks": [347]}),
        ({"k": "column", "op": "-", "a": 523, "b": 248}, {"k": "pvchart", "digits": 523}),
        ({"k": "equalgroups", "groups": 4, "each": 5, "total": 20}, {"k": "equalgroups", "groups": 4, "each": 5, "total": 20}),
    ],
    "prereq": [
        ({"k": "coins", "bills": [1], "coins": [25, 10], "grade": 3}, {"k": "numberline", "from": 0, "to": 140, "step": 10, "labels": "ends", "jumps": [[0, 100, "+100"], [100, 125, "+25"], [125, 135, "+10"]], "label": "dh"}),
        ({"k": "coins", "bills": [5], "coins": [25, 10, 5, 1, 1], "grade": 3}, {"k": "numberline", "from": 0, "to": 600, "step": 100, "labels": "ends", "jumps": [[0, 500, "+500"], [500, 525, "+25"], [525, 535, "+10"], [535, 540, "+5"], [540, 541, "+1"], [541, 542, "+1"]], "label": "dh"}),
        ({"k": "numberline", "from": 50, "to": 85, "step": 5, "jumps": [[55, 60, "+5"], [60, 82, "+22"]]}, {"k": "numberline", "from": 50, "to": 85, "step": 5, "jumps": [[55, 60, "+5"], [60, 82, "+22"]]}),
    ],
    "ido": [
        ({"k": "coins", "bills": [1, 1, 1, 1], "coins": [50, 10, 10, 1, 1, 1], "grade": 3}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [319, 154], "unit": "dh"}),
        ({"k": "coins", "bills": [1, 1, 1], "coins": [50, 50, 10, 5], "grade": 3}, {"k": "numberline", "from": 0, "to": 500, "step": 100, "labels": "ends", "jumps": [[0, 100, "+100"], [100, 200, "+100"], [200, 300, "+100"], [300, 350, "+50"], [350, 400, "+50"], [400, 410, "+10"], [410, 415, "+5"]], "label": "dh"}),
        ({"k": "numberline", "from": 250, "to": 500, "step": 10, "labels": "ends", "jumps": [[252, 260, "+8 dh"], [260, 300, "+40 dh"], [300, 500, "+200 dh"]]}, {"k": "numberline", "from": 250, "to": 500, "step": 10, "labels": "ends", "jumps": [[252, 260, "+8 dh"], [260, 300, "+40 dh"], [300, 500, "+200 dh"]]}),
    ],
    "wedo": [
        ({"k": "coins", "bills": [1, 1, 1, 1], "coins": [50, 25, 5], "grade": 3}, {"k": "barmodel", "mode": "partwhole", "whole": 480, "parts": [130, "?"], "unit": "dh"}),
        ({"k": "column", "op": "+", "a": 345, "b": 238}, {"k": "pvchart", "digits": 583}),
        ({"k": "coins", "bills": [1, 1, 1], "coins": [25], "grade": 3}, {"k": "numberline", "from": 650, "to": 1000, "step": 10, "labels": "ends", "jumps": [[675, 700, "+25 dh"], [700, 1000, "+QR 3"]]}),
        ({"k": "barmodel", "mode": "partwhole", "whole": 850, "parts": [520, "?"], "unit": "dh"}, {"k": "barmodel", "mode": "partwhole", "whole": 850, "parts": [520, "?"], "unit": "dh"}),
    ],
    "youdo": [
        ({"k": "coins", "bills": [1, 1, 1, 1, 1, 1], "coins": [50, 25, 5], "grade": 3}, {"k": "column", "op": "+", "a": 230, "b": 450, "mode": "steps"}),
        ({"k": "coins", "bills": [5, 1, 1], "coins": [50, 10], "grade": 3}, {"k": "barmodel", "mode": "partwhole", "whole": 760, "parts": [320, "?"], "unit": "dh"}),
        ({"k": "column", "op": "-", "a": 845, "b": 378}, {"k": "pvchart", "digits": 845}),
        ({"k": "coins", "bills": [1, 1, 1, 1, 1], "coins": [50, 25, 50], "grade": 3}, {"k": "doublenumberline", "top": {"from": 0, "to": 7, "step": 1, "label": "QR"}, "bottom": {"from": 0, "to": 700, "step": 100, "label": "dh"}, "pairs": [["QR 5 and 125 dh", "?"]], "answers": [625]}),
        ({"k": "numberline", "from": 400, "to": 1000, "step": 10, "labels": "ends", "jumps": [[435, 500, "+65 dh"], [500, 1000, "+QR 5"]]}, {"k": "numberline", "from": 400, "to": 1000, "step": 10, "labels": "ends", "jumps": [[435, 500, "+65 dh"], [500, 1000, "+QR 5"]]}),
        ({"k": "coins", "bills": [1, 1, 1, 1, 1], "coins": [50, 10, 50], "grade": 3}, {"k": "doublenumberline", "top": {"from": 0, "to": 7, "step": 1, "label": "QR"}, "bottom": {"from": 0, "to": 700, "step": 100, "label": "dh"}, "pairs": [["QR 5 and 110 dh", "?"]], "answers": [610]}),
        ({"k": "barmodel", "mode": "partwhole", "whole": 1000, "parts": [245, 380, "?"], "unit": "dh"}, {"k": "barmodel", "mode": "partwhole", "whole": 1000, "parts": [625, "?"], "unit": "dh"}),
        ({"k": "numberline", "from": 450, "to": 700, "step": 10, "labels": "ends", "jumps": [[465, 500, "+35 dh"], [500, 700, "+QR 2"]]}, {"k": "barmodel", "mode": "partwhole", "whole": 700, "parts": [465, "?"], "unit": "dh"}),
    ],
    "exit": [
        ({"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [236, 142], "unit": "dh"}, {"k": "column", "op": "+", "a": 236, "b": 142, "mode": "steps"}),
        ({"k": "numberline", "from": 340, "to": 600, "step": 10, "labels": "ends", "jumps": [[345, 350, "+5 dh"], [350, 400, "+50 dh"], [400, 600, "+QR 2"]]}, {"k": "numberline", "from": 340, "to": 600, "step": 10, "labels": "ends", "jumps": [[345, 350, "+5 dh"], [350, 400, "+50 dh"], [400, 600, "+QR 2"]]}),
    ],
})
