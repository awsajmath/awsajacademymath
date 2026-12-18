"""Grade 4 · Multiply up to a 4-digit number by a 1-digit number.
Sources: WRM Y5 Spring Block 1 (Multiplication and division B) Step 1 teaching slides, worksheet and its Guide D
teaching guide (Curriculum Hub). A place value chart with one row of counters per group beside the column method:
multiply the ones first, then the tens, hundreds and thousands; exchange 10 of one column for 1 of the next and write
the exchange small under the answer line; a 0 digit still gets its column. Estimate to check. Pictures are our own.
CCSS test item (4.NBT.B.5): column multiply 5,193 × 4 and 872 × 6. Test formats: column method, multiple choice,
True / False with "Explain", a multi-step word problem with a working grid, QR money. Year build yb72."""
from defs._yb72 import (N, attach, finish_warm, guide, gd, big, fr, frs, TF, wq, Wm, calc, mc, cq, shortmult, pvrows, vis)

COL = lambda a, b: {"k": "column", "op": "×", "a": a, "b": b, "mode": "steps"}
PVC = lambda d: {"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": d}

WARM4 = [
    calc("8 × 6 =", "48", "Multiplication facts", "fluency"),
    calc("56 × 3 =", "168", "Multiply 2-digit by 1-digit", "last term"),
    Wm(wq("Write 34,605 in expanded form.") + big("{B} + {B} + {B} + {B}"), "30,000 + 4,000 + 600 + 5", "Write 34,605 in expanded form.",
       "Place value", "last month"),
    calc("526 + 318 =", "844", "Add 3-digit numbers", "last week"),
]

L = dict(
    id="G4_Multiply_up_to_4digit_by_1digit", warm_h=30, check_h=46,
    tools=["column", "pvchart", "multchart", "grid"],
    grade="Grade 4",
    title="Multiply up to a 4-digit number by a 1-digit number",
    ican="I can multiply a 4-digit number by a 1-digit number.",
    ccss="4.NBT.B.5",
    wrm="WRM Year 5 · Spring Block 1 · Step 1",
    prereq=[
        calc("243 × 3 =", "729", "Multiply 3-digit by 1-digit", "check"),
        dict(q=big("10 tens = {B} hundred"), a="1", slide="10 tens = ___ hundred"),
        calc("4 × 200 =", "800", "Multiply by 100s", "check"),
    ],
    intro=dict(
        vocab=[("column", "a place value line: ones, tens, hundreds, thousands"), ("exchange", "swap 10 of one column for 1 of the next"),
               ("estimate", "a close answer we work out with rounded numbers")],
        svg=shortmult(3504, 5),
        rule="Multiply the ones first. Then the tens, hundreds and thousands. 10 or more? Exchange into the next column.",
        stem="___ ones × ___ = ___ ones. I exchange ___ ten.",
    ),
    ido=[
        dict(prompt="Find 4,232 × 2. 2 rows of 4,232. No exchange.", svg=pvrows(4232, 2), a="8,464",
             notes="2 ones × 2 = 4 ones, 3 tens × 2 = 6 tens, 2 hundreds × 2 = 4 hundreds, 4 thousands × 2 = 8 thousands. 8,464."),
        dict(prompt="Find 2,114 × 3. 12 ones: exchange 10 ones for 1 ten.", svg=shortmult(2114, 3), a="6,342",
             notes="4 × 3 = 12 ones: write 2, exchange 1 ten. 1 × 3 = 3 tens, + 1 = 4 tens. 1 × 3 = 3 hundreds. 2 × 3 = 6 thousands. 6,342."),
        dict(prompt="Find 3,504 × 5. Estimate first: 3,500 × 5 = 17,500.", svg=shortmult(3504, 5), a="17,520",
             notes="4 × 5 = 20: write 0, exchange 2 tens. 0 × 5 = 0, + 2 = 2 tens. 5 × 5 = 25 hundreds: write 5, exchange 2. 3 × 5 = 15, + 2 = 17 thousands. 17,520."),
    ],
    wedo=[
        dict(prompt="Find 2,420 × 4. Keep the 0 in the ones.", svg=shortmult(2420, 4, ans="blank"), a="9,680"),
        dict(prompt="3 rows of 2,213. Count each column. Complete.", svg=pvrows(2213, 3),
             work=frs("{B} thousands", "{B} hundreds", "{B} tens", "{B} ones", "2,213 × 3 = {B}"),
             a="9 ones, 3 tens, 6 hundreds, 6 thousands; 6,639"),
        dict(prompt="Dalal says 1,432 × 4 = 416,128. Circle True or False. Explain.", work=TF + fr("1,432 × 4 = {B}"),
             a="False. Dalal did not exchange. 1,432 × 4 = 5,728 (estimate 1,400 × 4 = 5,600)."),
        cq("Multiply.", "5,193 × 4 =", "20,772"),
    ],
    youdo=[
        dict(stars=1, prompt="Multiply.", svg=shortmult(3126, 3, ans="blank"), a="9,378"),
        dict(stars=1, prompt="Multiply.", svg=shortmult(1502, 5, ans="blank"), a="7,510"),
        dict(stars=1, prompt="Estimate 4,812 × 2. Circle the closest.", work=mc(["800", "10,000", "100,000"]), a="b) 10,000 (5,000 × 2)"),
        cq("", "872 × 6 =", "5,232", stars=2),
        cq("", "4,132 × 6 =", "24,792", stars=2),
        dict(stars=2, prompt="A stadium holds 2,214 people. It is full for 4 matches. Find how many people come in all.",
             work=fr("{B} people"), a="8,856 people (2,214 × 4)", multistep=True),
        dict(stars=3, prompt="A school buys 3 printers at QR 1,265 each. It pays with QR 5,000. Find the change.",
             work=fr("QR {B}"), a="QR 1,205 (1,265 × 3 = 3,795; 5,000 − 3,795 = 1,205)", multistep=True),
        dict(stars=3, prompt="Rashid says 7,423 × 0 = 7,423. Circle True or False. Explain.", work=TF + fr("7,423 × 0 = {B}"),
             a="False. 0 groups of 7,423 is 0."),
    ],
    exit=[
        dict(wide=True, prompt="Multiply. Use the column method.", svg=shortmult(1430, 6, ans="blank"), a="8,580"),
        dict(wide=True, prompt="Estimate 2,607 × 4. Then multiply.", work=frs("Estimate: {B}", "2,607 × 4 = {B}"), a="about 10,400 (2,600 × 4) or 12,000 (3,000 × 4); 10,428"),
    ],
)
L["student_intro"] = "In this lesson we will multiply a 4-digit number by a 1-digit number. We start with the ones and exchange when we need to."
finish_warm(L, WARM4, "Give a multiplication chart for box 1, base 10 for box 2, a place value chart for box 3, and the column method for box 4.")

L["guide_src"] = "Guide D · WRM Y5 · Spring · Block 1 · Step 1 · Multiply up to a 4-digit number by a 1-digit number"
L["guide_url"] = "https://drive.google.com/file/d/1uFZ25Gd7ao8Z2RqdEGnEYCd5tpuMeV4R/view"
L["guide"] = guide(
    one="We multiply a 4-digit number by a 1-digit number one column at a time, from the ones, and exchange 10 of one column for 1 of the next.",
    dnm="start with the ones; 10 or more in a column means exchange 1 into the next column; a 0 digit keeps its column. Estimate to check.",
    model="A place value chart with one row of counters per group, beside the column method; the exchanges written small under the answer line.",
    avoid="Long multiplication (× a 2-digit number) is a later step. Two digits in one column. Saying “carry the 1” without naming the column.",
    strands=["multiplication facts (fluency)", "multiply 2-digit by 1-digit (last term)", "place value (last month)", "add 3-digit numbers (last week)"],
    checks=["243 × 3 = 729.", "10 tens = 1 hundred.", "4 × 200 = 800."],
    gate="if exchange (10 of one column = 1 of the next) is not secure, stop. Show 10 tens make 1 hundred with counters before any column work.",
    vocab=[("column", "a place value line: ones, tens, hundreds, thousands"), ("exchange", "swap 10 of one column for 1 of the next"),
           ("estimate", "a close answer we work out with rounded numbers")],
    words=["“Which column do we start with?”", "“Do you need to exchange? 10 of these make 1 of ...?”",
           "“How does the column method match the counters?”", "“Estimate first. Is your answer sensible?”"],
    routine="Estimate, build it (rows of counters), multiply the ones, exchange, tens, hundreds, thousands, check with the estimate.",
    route=["Warm up: 4 × 200 = 800 (4 groups of 2 hundreds).", "No exchange: 4,232 × 2 in the chart, then the column method beside it.",
           "One exchange: 2,114 × 3, 12 ones = 1 ten and 2 ones.", "A 0 digit: 2,420 × 4, the 0 ones stay 0.",
           "Many exchanges: 3,504 × 5 = 17,520 (ten thousands).", "Estimate, then reason: Dalal's mistake."],
    ido_watch=["<b>Two digits in one column:</b> “10 ones make 1 ten. Write 2 ones and exchange 1 ten.”",
               "<b>Exchange not added:</b> “You exchanged 2 tens. Add them to the tens.”"],
    talk="Partner A says each column (“4 ones × 5 = 20 ones”). Partner B writes the digit and the exchange.",
    wedo_watch=["<b>Agrees with Dalal:</b> “Estimate: 1,400 × 4 is about 5,600. Can it be 416,128?”",
                "<b>Drops the 0 in 2,420:</b> “0 ones × 4 = 0 ones. Keep the column.”"],
    stuck="Cover the columns not yet reached. Drop to 3 digits (243 × 3) on the chart, then go back to 4 digits.",
    indep="Check every student's first ★ problem within 2 minutes. Read each problem aloud. The change problem has a grid to work on.",
    skip="Protect: ones first, exchange, the right column, estimate. Leave the ★★★ problems until the method is secure.",
    exits=["1,430 × 6 = 8,580.", "2,607 × 4: about 10,400; 10,428."],
    show="Show Dalal's 1,432 × 4 = 416,128. “Use an estimate to show Dalal is wrong. What did Dalal forget?”",
    stems="“___ ones × ___ = ___ ones.” “I exchange ___ ten.” “My estimate is ___, so ___ is sensible.”",
    support="Place value counters and chart, grid paper (1 digit per square), the column method tool, a multiplication chart.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: column, exchange and estimate.",
                      point="3,504 × 5 is 5 rows of 3,504. We multiply each column. 20 ones is 2 tens, so we exchange the 2 tens into the tens column.",
                      ell="Point to each column heading and say its name. Students echo “ones, tens, hundreds, thousands”.",
                      student="“4 ones × 5 = 20 ones. I exchange 2 tens.” Choral, partner, alone.",
                      tier2="Build 3,504 × 5 with counters: 5 rows. Group 10 ones and swap them for 1 ten.",
                      watch="Students who write 20 in the ones column. Response: “Only 1 digit in a column. 20 ones = 2 tens.”")

attach(L, {
    "prereq": [
        N("In this problem we multiply a 3-digit number.", "243 × 3: 3 × 3 = 9 ones, 4 × 3 = 12 tens (exchange 1 hundred), 2 × 3 = 6, + 1 = 7 hundreds. 729.",
          ["Ones: 9.", "Tens: 12, write 2, exchange 1.", "Hundreds: 6 + 1 = 7."], "Frame: “243 × 3 = ___.”",
          "Place value counters: 3 rows of 243.", "Writing 6129. Response: “1 digit in each column. Exchange.”", tools=[COL(243, 3)]),
        N("In this problem we exchange.", "10 tens make 1 hundred: that is why we exchange when a column has 10 or more.",
          ["Count 10 tens.", "Swap for 1 hundred."], "Frame: “10 tens = ___ hundred.”", "Counters: 10 tens, swap for 1 hundred.",
          "Writing “ten”. Response: “10 tens is 100. What is 100?”", tools=[PVC(100)]),
        N("In this problem we multiply by hundreds.", "4 × 2 hundreds = 8 hundreds = 800.", ["4 × 2 = 8.", "8 hundreds = 800."],
          "Frame: “4 × ___ hundreds = ___ hundreds.”", "4 groups of 2 hundred counters.", "Writing 80. Response: “8 hundreds, not 8 tens.”"),
    ],
    "ido": [
        N("In this problem we multiply with no exchange.", "2 rows of 4,232: each column doubles. 4 ones, 6 tens, 4 hundreds, 8 thousands = 8,464.",
          ["Ones: 2 × 2 = 4.", "Tens: 3 × 2 = 6.", "Hundreds: 2 × 2 = 4.", "Thousands: 4 × 2 = 8."], "Frame: “There are ___ ones altogether.”",
          "Counters: build 2 rows, count each column.", "Starting with the thousands. Response: “We start with the ones.”",
          say="“How does the column method match the counters?”", tools=[COL(4232, 2), PVC(4232)]),
        N("In this problem we make 1 exchange.", "4 × 3 = 12 ones. 10 ones make 1 ten, so write 2 and exchange 1 ten. 6,342.",
          ["Ones: 12, write 2, exchange 1.", "Tens: 3 + 1 = 4.", "Hundreds: 3.", "Thousands: 6."], "Frame: “12 ones = 1 ten and 2 ones.”",
          "Counters: ring 10 ones, swap for 1 ten.", "Writing 12 in the ones. Response: “1 digit only. Exchange 10 ones.”",
          tools=[COL(2114, 3)]),
        N("In this problem we make many exchanges.", "Estimate 17,500. 20 ones: 0, exchange 2. 0 tens × 5 = 0, + 2 = 2. 25 hundreds: 5, exchange 2. 15 + 2 = 17 thousands.",
          ["Estimate.", "Ones: 0, exchange 2.", "Tens: 0 + 2 = 2.", "Hundreds: 5, exchange 2.", "Thousands: 17."], "Frame: “___ is close to my estimate.”",
          "Grid paper: 1 digit per square.", "Forgetting the 2 tens after 0 × 5. Response: “0 tens, then add the exchanged 2.”",
          tools=[COL(3504, 5)]),
    ],
    "wedo": [
        N("In this problem we multiply with a 0 digit.", "0 ones × 4 = 0 ones. 2 tens × 4 = 8 tens. 4 hundreds × 4 = 16: 6, exchange 1. 2 × 4 + 1 = 9. 9,680.",
          ["Ones: 0.", "Tens: 8.", "Hundreds: 6, exchange 1.", "Thousands: 9."], "Frame: “0 ones × 4 = 0 ones.”",
          "Cover the columns not yet reached.", "Dropping the 0 (968). Response: “Keep the 0. It holds the ones.”", tools=[COL(2420, 4)]),
        N("In this problem we count the counters.", "3 rows of 2,213: 9 ones, 3 tens, 6 hundreds, 6 thousands. 2,213 × 3 = 6,639.",
          ["Count the ones.", "Count the tens, hundreds, thousands.", "Write the number."], "Frame: “There are ___ tens altogether.”",
          "Point and count each column.", "Counting 1 row only. Response: “There are 3 rows. Count them all.”", tools=[PVC(6639)]),
        N("In this problem we test Dalal.", "1,400 × 4 is about 5,600, so 416,128 cannot be right. Dalal did not exchange. 1,432 × 4 = 5,728.",
          ["Estimate: about 5,600.", "Multiply with exchanges.", "Circle False."], "Frame: “Dalal is wrong because ___.”",
          "Counters for the ones: 8 ones. Tens: 12, exchange.", "Circling True. Response: “Estimate first.”", tools=[COL(1432, 4)]),
        N("In this problem we multiply on the grid.", "5,193 × 4: 12 ones (2, exchange 1), 36 + 1 = 37 tens (7, exchange 3), 4 + 3 = 7 hundreds, 20 thousands. 20,772.",
          ["Ones.", "Tens.", "Hundreds.", "Thousands."], "Frame: “5,193 × 4 = ___.”", "Grid paper with column headings.",
          "Writing 2,772 (lost the 20 thousands). Response: “20 thousands = 2 ten thousands.”", tools=[COL(5193, 4)]),
    ],
    "youdo": [
        N("In this problem we multiply with 1 exchange.", "3,126 × 3: 18 ones (8, exchange 1), 6 + 1 = 7 tens, 3 hundreds, 9 thousands. 9,378.",
          ["Ones.", "Tens.", "Hundreds.", "Thousands."], "Frame: “3,126 × 3 = ___.”", "Counters for the ones column.",
          "Writing 9,368. Response: “Add the exchanged ten.”", tell="“Start with the ones. 10 or more? Exchange.”", tools=[COL(3126, 3)]),
        N("In this problem we multiply with a 0 digit.", "1,502 × 5: 10 ones (0, exchange 1), 0 + 1 = 1 ten, 25 hundreds (5, exchange 2), 5 + 2 = 7. 7,510.",
          ["Ones.", "Tens.", "Hundreds.", "Thousands."], "Frame: “0 tens × 5 = 0 tens, + 1 = 1 ten.”", "Cover the columns not yet reached.",
          "Writing 7,500. Response: “Add the exchanged 1 ten.”", tell="“A 0 digit still gets its column.”", tools=[COL(1502, 5)]),
        N("In this problem we estimate.", "4,812 is about 5,000. 5,000 × 2 = 10,000.", ["Round 4,812.", "Multiply.", "Circle."],
          "Frame: “4,812 is about ___.”", "Number line in 1,000s.", "Picking 800. Response: “Is 5,000 × 2 that small?”",
          tell="“Round first, then multiply.”"),
        N("In this problem we multiply a 3-digit number.", "872 × 6: 12 ones (2, exchange 1), 42 + 1 = 43 tens (3, exchange 4), 48 + 4 = 52 hundreds. 5,232.",
          ["Ones.", "Tens.", "Hundreds."], "Frame: “872 × 6 = ___.”", "Grid paper, 1 digit per square.",
          "Writing 4,832 (exchange not added). Response: “Add each exchange.”", tell="“Line up the digits on the grid.”", tools=[COL(872, 6)]),
        N("In this problem we multiply on the grid.", "4,132 × 6: 12 ones (2, exchange 1), 18 + 1 = 19 tens (9, exchange 1), 6 + 1 = 7 hundreds, 24 thousands. 24,792.",
          ["Ones.", "Tens.", "Hundreds.", "Thousands."], "Frame: “4,132 × 6 = ___.”", "Grid paper with headings.",
          "Writing 4,792. Response: “24 thousands: 2 ten thousands and 4 thousands.”", tell="“Estimate: 4,000 × 6 = 24,000.”", tools=[COL(4132, 6)]),
        N("In this problem we find how many people.", "4 matches, 2,214 each: 2,214 × 4 = 8,856.", ["Find the groups: 4.", "Multiply.", "Write people."],
          "Point to “each”. Frame: “___ people come in all.”", "Bar model: 4 equal parts of 2,214.", "Adding 2,214 + 4. Response: “4 matches, each 2,214: multiply.”",
          tell="“4 equal groups: multiply.”", tools=[COL(2214, 4)]),
        N("In this problem we find the change.", "3 printers: 1,265 × 3 = 3,795. Change: 5,000 − 3,795 = QR 1,205.",
          ["Multiply: 3,795.", "Subtract from 5,000.", "QR 1,205."], "Frame: “The change is QR ___.”", "Bar model: 5,000 split into 3,795 and the change.",
          "Stopping at 3,795. Response: “That is the cost. Now find the change.”", tell="“2 steps: multiply, then subtract.”", tools=[COL(1265, 3)],
          reveals="Plans a multi-step problem."),
        N("In this problem we test Rashid.", "0 groups of 7,423 is 0, so 7,423 × 0 = 0.", ["Say “0 groups”.", "Circle False.", "Write 0."],
          "Frame: “Rashid is wrong because 0 groups is ___.”", "Show 0 rows in the chart: nothing.", "Circling True. Response: “How many rows are there?”",
          tell="“Think: how many groups?”"),
    ],
    "exit": [
        N("In this problem we multiply with a 0 digit.", "1,430 × 6: 0 ones; 18 tens (8, exchange 1); 24 + 1 = 25 hundreds (5, exchange 2); 6 + 2 = 8 thousands. 8,580.", ["Ones, tens, hundreds, thousands."], "Read the question aloud.",
          "Read aloud; no prompting.", "Writing 858 (dropped the 0) or 6,480 (exchanges not added). Note it.", reveals="Exchange and a 0 digit.", tools=[COL(1430, 6)]),
        N("In this problem we estimate, then multiply.", "2,600 × 4 = 10,400 (or 3,000 × 4 = 12,000). 2,607 × 4 = 10,428.", ["Estimate.", "Multiply."],
          "Read the question aloud.", "Read aloud.", "No estimate. Note it.", reveals="Exchanges, checked with an estimate.", tools=[COL(2607, 4)]),
    ],
})


# ---- 26 Nov: visual / concrete support card on every problem, warm-up wording + tools (def-only)
from lessons import _gd as _gd0


def SP(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def add_support(L, d):
    for sec, lst in d.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            g = p.get("guide", "")
            if "gsupport" not in g:
                p["guide"] = g + _gd0(support=s)


def SM(a, b):
    """support card for a × b (1-digit b) with this problem's column products."""
    names = ["ones", "tens", "hundreds", "thousands"]
    ds = [int(c) for c in str(a)][::-1]
    cols = ", ".join(f"{d * b} {names[i]}" for i, d in enumerate(ds))
    return SP([f"Build {a:,} with place value counters, {b} rows of it.", f"Push each column together: {cols}.",
               "Where a column has 10 or more, swap 10 for 1 in the next column.", f"Read the chart: {a * b:,}."],
              [f"Draw an area model: {a:,} split into its places on top, {b} at the side.", f"Multiply each part by {b}, then add the parts: {a * b:,}."],
              "“Every column is multiplied. 10 of one column make 1 of the next, so we exchange.”", [COL(a, b), PVC(a * b)])


add_support(L, {
    "prereq": [
        SM(243, 3),
        SP(["Count out 10 ten rods.", "Lay them on a hundred flat: they match. Swap them."], ["Draw 10 rods in a square: 1 hundred."], "“10 tens make 1 hundred.”", [PVC(100), {"k": "bundles", "tens": 10, "ones": 0}]),
        SP(["Make 4 groups of 2 hundred flats.", "Count the flats: 8 hundreds."], ["Draw 4 bars of 200.", "200, 400, 600, 800."], "“4 groups of 2 hundreds is 8 hundreds.”", [PVC(800), {"k": "barmodel", "mode": "equal", "groups": 4, "each": 200, "total": "?"}]),
    ],
    "ido": [SM(4232, 2), SM(2114, 3), SM(3504, 5)],
    "wedo": [SM(2420, 4), SM(2213, 3),
             SP(["Build 1,432 four times with counters.", "Ones 8; tens 12: swap 10 tens for 1 hundred; hundreds 16 + 1 = 17: swap; thousands 4 + 1 = 5.", "5,728, not 416,128."],
                ["Estimate on a number line: 1,400 × 4 is about 5,600.", "Mark 416,128: far too big."], "“Only 1 digit in each column. Dalal wrote 12 and 16 without exchanging.”", [COL(1432, 4), PVC(5728)]),
             SM(5193, 4)],
    "youdo": [SM(3126, 3), SM(1502, 5),
              SP(["Find 4,812 on a 4,000 to 5,000 number line: near 5,000.", "5,000 × 2 = 10,000."], ["Draw 2 bars of about 5,000.", "Together about 10,000."], "“Round first. Then the multiplication is easy.”",
                 [{"k": "numberline", "from": 4000, "to": 5000, "step": 100, "labels": [4000, 4500, 5000], "marks": [4812]}]),
              SM(872, 6), SM(4132, 6),
              SP(["Draw 4 bars, one for each match, of 2,214.", "Build 2,214 four times with counters and count: 8,856."], ["Bar model: 4 equal parts of 2,214.", "2,214 × 4 = 8,856."], "“4 equal groups: multiply.”",
                 [COL(2214, 4), {"k": "barmodel", "mode": "equal", "groups": 4, "each": 2214, "total": "?"}]),
              SP(["Count out QR 1,265 three times with play notes: QR 3,795.", "Pay with QR 5,000. Count up from 3,795 to 5,000: QR 1,205."], ["Bar of 5,000: 3,795 and the change.", "5,000 − 3,795 = 1,205."],
                 "“First the cost, then the change.”", [COL(1265, 3), {"k": "barmodel", "mode": "partwhole", "whole": 5000, "parts": [3795, "?"], "unit": "QR"}]),
              SP(["Make 0 rows of 7,423: put nothing on the chart.", "Count the counters: 0."], ["Draw 0 groups: an empty bar.", "0 groups of anything is 0."], "“× 0 means 0 groups, so there is nothing.”", [PVC(0)])],
    "exit": [SM(1430, 6), SM(2607, 4)],
})

L["warm4_guides"] = [
    _gd0(intro="In this box we multiply 8 × 6.", steps=["Find the 8 column on the multiplication chart.", "Read down to 6: 48.", "Write 48."],
         point="8 × 6 is double 4 × 6: 24 and 24 make 48.", ell="Frame: “8 times 6 is ___.”", tier2="Use an array of 8 rows of 6.",
         watch="Writing 42 or 54. Response: “4 × 6 = 24. Double it.”", tools=[{"k": "multchart", "col": 8, "hit": [6, 8]}],
         support=SP(["Make 8 rows of 6 counters.", "Split them in half: 24 and 24."], ["Draw an 8 by 6 array split in half."], "“8 sixes is double 4 sixes.”", [{"k": "array", "rows": 8, "cols": 6, "split": 4, "showTotal": True}])),
    _gd0(intro="In this box we multiply 56 × 3.", steps=["Split 56 into 50 and 6.", "50 × 3 = 150 and 6 × 3 = 18.", "150 + 18 = 168."],
         point="3 groups of 56 are 3 groups of 50 and 3 groups of 6.", ell="Frame: “56 times 3 is ___.”", tier2="Build 3 groups of 56 with base 10.",
         watch="Writing 1,518 (150 and 18 side by side). Response: “Add the 2 parts.”", tools=[{"k": "column", "op": "x", "a": 56, "b": 3}],
         support=SP(["Build 56 three times with rods and cubes.", "Rods: 15 tens = 150. Cubes: 18.", "150 + 18 = 168."], ["Area model: 50 and 6 on top, 3 at the side."], "“3 groups of 50 and 3 groups of 6.”",
                    [{"k": "array", "rows": 3, "cols": 56, "split": 50, "showTotal": True}])),
    _gd0(intro="In this box we write 34,605 in expanded form.", steps=["Read each digit with its place.", "3 ten thousands = 30,000; 4 thousands = 4,000.", "6 hundreds = 600; 0 tens; 5 ones. Write 30,000 + 4,000 + 600 + 5."],
         point="Each digit's value comes from its place; a 0 digit adds nothing, so the tens part is left out.", ell="Frame: “The 3 is worth ___.”", tier2="Put 34,605 on a place value chart.",
         watch="Writing 3 + 4 + 6 + 5. Response: “What is the 3 worth? Look at its column.”", tools=[{"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": 34605}],
         support=SP(["Put 34,605 on a place value chart with counters.", "Read each column's counters as a value."], ["Draw place value cards: 30,000, 4,000, 600, 5.", "Stack them to make 34,605."], "“Each digit is worth its place.”",
                    [{"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": 34605}])),
    _gd0(intro="In this box we add 526 + 318.", steps=["Ones: 6 + 8 = 14. Write 4, exchange 1 ten.", "Tens: 2 + 1 + 1 = 4.", "Hundreds: 5 + 3 = 8. Write 844."],
         point="10 ones make 1 ten, so 14 ones is 1 ten and 4 ones.", ell="Frame: “526 plus 318 is ___.”", tier2="Use base-10 blocks.",
         watch="Writing 8,314 (no exchange). Response: “14 ones: exchange 10 of them.”", tools=[{"k": "column", "op": "+", "a": 526, "b": 318}],
         support=SP(["Build 526 and 318 with base 10.", "Swap 10 ones for 1 ten.", "Count: 844."], ["Draw a number line from 526.", "Jump +300 to 826, +18 to 844."], "“We exchange; we do not lose any.”",
                    [{"k": "column", "op": "+", "a": 526, "b": 318}])),
]


# ---- best tools (BESTTOOLS.md, Tim 27 Nov): 2-3 ranked tools per problem, pre-loaded; support card concrete/visual tools ----
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "col": 8, "hit": [6, 8]}, {"k": "array", "rows": 8, "cols": 6, "split": 4, "showTotal": True}, {"k": "countingstick", "step": 8}],
        [{"k": "column", "op": "x", "a": 56, "b": 3}, {"k": "areamodel", "a": 56, "b": 3, "split": "place"}, {"k": "array", "rows": 3, "cols": 56, "split": 50, "showTotal": True}],
        [{"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": 34605}, {"k": "arrowcards", "n": 34605, "split": True}, {"k": "numberline", "from": 30000, "to": 40000, "step": 1000, "labels": "ends", "marks": [34605]}],
        [{"k": "column", "op": "+", "a": 526, "b": 318}, {"k": "base10", "a": 526, "b": 318, "op": "+"}, {"k": "pvchart", "digits": "526"}],
    ],
    "prereq": [
        [{"k": "column", "op": "×", "a": 243, "b": 3, "mode": "steps"}, {"k": "areamodel", "a": 243, "b": 3, "split": "place"}, {"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": 729}],
        [{"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": 100}, {"k": "arrowcards", "n": 100, "split": True}, {"k": "numberline", "from": 100, "to": 200, "step": 10, "labels": "ends", "marks": [100]}],
        [{"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": 800}, {"k": "areamodel", "a": 4, "b": 200, "split": "place"}, {"k": "arrowcards", "n": 800, "split": True}],
    ],
    "ido": [
        [{"k": "column", "op": "×", "a": 4232, "b": 2, "mode": "steps"}, {"k": "areamodel", "a": 4232, "b": 2, "split": "place"}, {"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": 4232}],
        [{"k": "column", "op": "×", "a": 2114, "b": 3, "mode": "steps"}, {"k": "areamodel", "a": 2114, "b": 3, "split": "place"}, {"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": 6342}],
        [{"k": "column", "op": "×", "a": 3504, "b": 5, "mode": "steps"}, {"k": "areamodel", "a": 3504, "b": 5, "split": "place"}, {"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": 17520}],
    ],
    "wedo": [
        [{"k": "column", "op": "×", "a": 2420, "b": 4, "mode": "steps"}, {"k": "areamodel", "a": 2420, "b": 4, "split": "place"}, {"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": 9680}],
        [{"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": 6639}, {"k": "areamodel", "a": 2213, "b": 3, "split": "place"}, {"k": "arrowcards", "n": 6639, "split": True}],
        [{"k": "column", "op": "×", "a": 1432, "b": 4, "mode": "steps"}, {"k": "areamodel", "a": 1432, "b": 4, "split": "place"}, {"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": 5728}],
        [{"k": "column", "op": "×", "a": 5193, "b": 4, "mode": "steps"}, {"k": "areamodel", "a": 5193, "b": 4, "split": "place"}, {"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": 20772}],
    ],
    "youdo": [
        [{"k": "column", "op": "×", "a": 3126, "b": 3, "mode": "steps"}, {"k": "areamodel", "a": 3126, "b": 3, "split": "place"}, {"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": 9378}],
        [{"k": "column", "op": "×", "a": 1502, "b": 5, "mode": "steps"}, {"k": "areamodel", "a": 1502, "b": 5, "split": "place"}, {"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": 7510}],
        [{"k": "numberline", "from": 4000, "to": 5000, "step": 100, "labels": [4000, 4500, 5000], "marks": [4812]}, {"k": "areamodel", "a": 4812, "b": 2, "split": "place"}, {"k": "pvchart", "digits": 4812}],
        [{"k": "column", "op": "×", "a": 872, "b": 6, "mode": "steps"}, {"k": "areamodel", "a": 872, "b": 6, "split": "place"}, {"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": 5232}],
        [{"k": "column", "op": "×", "a": 4132, "b": 6, "mode": "steps"}, {"k": "areamodel", "a": 4132, "b": 6, "split": "place"}, {"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": 24792}],
        [{"k": "column", "op": "×", "a": 2214, "b": 4, "mode": "steps"}, {"k": "areamodel", "a": 2214, "b": 4, "split": "place"}, {"k": "barmodel", "mode": "equal", "groups": 4, "each": 2214, "total": "?"}],
        [{"k": "column", "op": "×", "a": 1265, "b": 3, "mode": "steps"}, {"k": "areamodel", "a": 1265, "b": 3, "split": "place"}, {"k": "barmodel", "mode": "partwhole", "whole": 5000, "parts": [3795, "?"], "unit": "QR"}],
        [{"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": 0}, {"k": "areamodel", "a": 7423, "b": 0, "split": "place"}, {"k": "array", "rows": 0, "cols": 7423, "showTotal": True}],
    ],
    "exit": [
        [{"k": "column", "op": "×", "a": 1430, "b": 6, "mode": "steps"}, {"k": "areamodel", "a": 1430, "b": 6, "split": "place"}, {"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": 8580}],
        [{"k": "column", "op": "×", "a": 2607, "b": 4, "mode": "steps"}, {"k": "areamodel", "a": 2607, "b": 4, "split": "place"}, {"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": 10428}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "array", "rows": 8, "cols": 6, "split": 4, "showTotal": True}, {"k": "array", "rows": 8, "cols": 6, "split": 4, "showTotal": True}),
        ({"k": "array", "rows": 3, "cols": 56, "split": 50, "showTotal": True}, [{"k": "areamodel", "a": 56, "b": 3, "split": "place"}, {"k": "array", "rows": 3, "cols": 56, "split": 50, "showTotal": True}]),
        ({"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": 34605}, {"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": 34605}),
        ([{"k": "base10", "a": 526, "b": 318, "op": "+"}, {"k": "pvchart", "digits": "526"}], {"k": "numberline", "from": 526, "to": 844, "open": True, "jumps": [[526, 844, "+318"]]}),
    ],
    "prereq": [
        ({"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": 729}, [{"k": "areamodel", "a": 243, "b": 3, "split": "place"}, {"k": "column", "op": "×", "a": 243, "b": 3, "mode": "steps"}]),
        ({"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": 100}, {"k": "bundles", "tens": 10, "ones": 0}),
        ({"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": 800}, {"k": "barmodel", "mode": "equal", "groups": 4, "each": 200, "total": "?"}),
    ],
    "ido": [
        ({"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": 8464}, [{"k": "areamodel", "a": 4232, "b": 2, "split": "place"}, {"k": "column", "op": "×", "a": 4232, "b": 2, "mode": "steps"}]),
        ({"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": 6342}, [{"k": "areamodel", "a": 2114, "b": 3, "split": "place"}, {"k": "column", "op": "×", "a": 2114, "b": 3, "mode": "steps"}]),
        ({"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": 17520}, [{"k": "areamodel", "a": 3504, "b": 5, "split": "place"}, {"k": "column", "op": "×", "a": 3504, "b": 5, "mode": "steps"}]),
    ],
    "wedo": [
        ({"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": 9680}, [{"k": "areamodel", "a": 2420, "b": 4, "split": "place"}, {"k": "column", "op": "×", "a": 2420, "b": 4, "mode": "steps"}]),
        ({"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": 6639}, [{"k": "areamodel", "a": 2213, "b": 3, "split": "place"}, {"k": "column", "op": "×", "a": 2213, "b": 3, "mode": "steps"}]),
        ({"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": 5728}, {"k": "numberline", "from": 5000, "to": 6000, "step": 100, "labels": "ends", "marks": [5728]}),
        ({"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": 20772}, [{"k": "areamodel", "a": 5193, "b": 4, "split": "place"}, {"k": "column", "op": "×", "a": 5193, "b": 4, "mode": "steps"}]),
    ],
    "youdo": [
        ({"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": 9378}, [{"k": "areamodel", "a": 3126, "b": 3, "split": "place"}, {"k": "column", "op": "×", "a": 3126, "b": 3, "mode": "steps"}]),
        ({"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": 7510}, [{"k": "areamodel", "a": 1502, "b": 5, "split": "place"}, {"k": "column", "op": "×", "a": 1502, "b": 5, "mode": "steps"}]),
        ({"k": "numberline", "from": 4000, "to": 5000, "step": 100, "labels": [4000, 4500, 5000], "marks": [4812]}, {"k": "barmodel", "mode": "equal", "groups": 2, "each": 4812, "total": "?", "answer": 9624}),
        ({"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": 5232}, [{"k": "areamodel", "a": 872, "b": 6, "split": "place"}, {"k": "column", "op": "×", "a": 872, "b": 6, "mode": "steps"}]),
        ({"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": 24792}, [{"k": "areamodel", "a": 4132, "b": 6, "split": "place"}, {"k": "column", "op": "×", "a": 4132, "b": 6, "mode": "steps"}]),
        ({"k": "column", "op": "×", "a": 2214, "b": 4, "mode": "steps"}, {"k": "barmodel", "mode": "equal", "groups": 4, "each": 2214, "total": "?"}),
        ({"k": "column", "op": "×", "a": 1265, "b": 3, "mode": "steps"}, {"k": "barmodel", "mode": "partwhole", "whole": 5000, "parts": [3795, "?"], "unit": "QR"}),
        ({"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": 0}, {"k": "barmodel", "mode": "equal", "groups": 0, "each": 7423, "total": "?", "answer": 0}),
    ],
    "exit": [
        ({"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": 8580}, [{"k": "areamodel", "a": 1430, "b": 6, "split": "place"}, {"k": "column", "op": "×", "a": 1430, "b": 6, "mode": "steps"}]),
        ({"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": 10428}, [{"k": "areamodel", "a": 2607, "b": 4, "split": "place"}, {"k": "column", "op": "×", "a": 2607, "b": 4, "mode": "steps"}]),
    ],
})
# ---- end best tools ----
