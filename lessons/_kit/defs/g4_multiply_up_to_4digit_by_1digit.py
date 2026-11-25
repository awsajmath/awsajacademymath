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
    calc("243 × 3 =", "729", "Multiply 3-digit by 1-digit", "last term"),
    Wm(wq("Write 34,605 in expanded form.") + big("{B} + {B} + {B} + {B}"), "30,000 + 4,000 + 600 + 5", "Write 34,605 in expanded form.",
       "Place value", "last month"),
    calc("4,526 + 2,318 =", "6,844", "Add 4-digit numbers", "last week"),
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
        dict(prompt="Dani says 1,432 × 4 = 416,128. Circle True or False. Explain.", work=TF + fr("1,432 × 4 = {B}"),
             a="False. Dani did not exchange. 1,432 × 4 = 5,728 (estimate 1,400 × 4 = 5,600)."),
        cq("Multiply.", "5,193 × 4 =", "20,772"),
    ],
    youdo=[
        dict(stars=1, prompt="Multiply.", svg=shortmult(3126, 3, ans="blank"), a="9,378"),
        dict(stars=1, prompt="Multiply.", svg=shortmult(1502, 5, ans="blank"), a="7,510"),
        dict(stars=1, prompt="Estimate 4,812 × 2. Circle the closest.", work=mc(["800", "10,000", "100,000"]), a="b) 10,000 (5,000 × 2)"),
        cq("", "872 × 6 =", "5,232", stars=2),
        cq("", "4,132 × 6 =", "24,792", stars=2),
        dict(stars=2, prompt="A stadium holds 2,214 people. It is full for 4 matches. How many people come in all?",
             work=fr("{B} people"), a="8,856 people (2,214 × 4)"),
        dict(stars=3, prompt="A school buys 3 printers at QR 1,265 each. It pays with QR 5,000. How much change does it get?",
             work=fr("QR {B}"), a="QR 1,205 (1,265 × 3 = 3,795; 5,000 − 3,795 = 1,205)", multistep=True),
        dict(stars=3, prompt="Ron says 7,423 × 0 = 7,423. Circle True or False. Explain.", work=TF + fr("7,423 × 0 = {B}"),
             a="False. 0 groups of 7,423 is 0."),
    ],
    exit=[
        dict(wide=True, prompt="Multiply. Use the column method.", svg=shortmult(2420, 4, ans="blank"), a="9,680"),
        dict(wide=True, prompt="Estimate 3,504 × 5. Then multiply.", work=frs("Estimate: {B}", "3,504 × 5 = {B}"), a="about 17,500; 17,520"),
    ],
)
L["student_intro"] = "In this lesson we will multiply a 4-digit number by a 1-digit number. We start with the ones and exchange when we need to."
finish_warm(L, WARM4, "Give a multiplication chart for box 1, a place value chart for boxes 2 and 3, and the column method for box 4.")

L["guide_src"] = "Guide D · WRM Y5 · Spring · Block 1 · Step 1 · Multiply up to a 4-digit number by a 1-digit number"
L["guide_url"] = "https://drive.google.com/file/d/1uFZ25Gd7ao8Z2RqdEGnEYCd5tpuMeV4R/view"
L["guide"] = guide(
    one="We multiply a 4-digit number by a 1-digit number one column at a time, from the ones, and exchange 10 of one column for 1 of the next.",
    dnm="start with the ones; 10 or more in a column means exchange 1 into the next column; a 0 digit keeps its column. Estimate to check.",
    model="A place value chart with one row of counters per group, beside the column method; the exchanges written small under the answer line.",
    avoid="Long multiplication (× a 2-digit number) is a later step. Two digits in one column. Saying “carry the 1” without naming the column.",
    strands=["multiplication facts (fluency)", "multiply 3-digit by 1-digit (last term)", "place value (last month)", "add 4-digit numbers (last week)"],
    checks=["243 × 3 = 729.", "10 tens = 1 hundred.", "4 × 200 = 800."],
    gate="if exchange (10 of one column = 1 of the next) is not secure, stop. Show 10 tens make 1 hundred with counters before any column work.",
    vocab=[("column", "a place value line: ones, tens, hundreds, thousands"), ("exchange", "swap 10 of one column for 1 of the next"),
           ("estimate", "a close answer we work out with rounded numbers")],
    words=["“Which column do we start with?”", "“Do you need to exchange? 10 of these make 1 of ...?”",
           "“How does the column method match the counters?”", "“Estimate first. Is your answer sensible?”"],
    routine="Estimate, build it (rows of counters), multiply the ones, exchange, tens, hundreds, thousands, check with the estimate.",
    route=["Warm up: 4 × 200 = 800 (4 groups of 2 hundreds).", "No exchange: 4,232 × 2 in the chart, then the column method beside it.",
           "One exchange: 2,114 × 3, 12 ones = 1 ten and 2 ones.", "A 0 digit: 2,420 × 4, the 0 ones stay 0.",
           "Many exchanges: 3,504 × 5 = 17,520 (ten thousands).", "Estimate, then reason: Dani's mistake."],
    ido_watch=["<b>Two digits in one column:</b> “10 ones make 1 ten. Write 2 ones and exchange 1 ten.”",
               "<b>Exchange not added:</b> “You exchanged 2 tens. Add them to the tens.”"],
    talk="Partner A says each column (“4 ones × 5 = 20 ones”). Partner B writes the digit and the exchange.",
    wedo_watch=["<b>Agrees with Dani:</b> “Estimate: 1,400 × 4 is about 5,600. Can it be 416,128?”",
                "<b>Drops the 0 in 2,420:</b> “0 ones × 4 = 0 ones. Keep the column.”"],
    stuck="Cover the columns not yet reached. Drop to 3 digits (243 × 3) on the chart, then go back to 4 digits.",
    indep="Check every student's first ★ problem within 2 minutes. Read each problem aloud. The change problem has a grid to work on.",
    skip="Protect: ones first, exchange, the right column, estimate. Leave the ★★★ problems until the method is secure.",
    exits=["2,420 × 4 = 9,680.", "3,504 × 5: about 17,500; 17,520."],
    show="Show Dani's 1,432 × 4 = 416,128. “Use an estimate to show Dani is wrong. What did Dani forget?”",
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
          "Writing “ten”. Response: “10 tens is 100. What is 100?”", tools=[PVC([0, 0, 1, 0, 0])]),
        N("In this problem we multiply by hundreds.", "4 × 2 hundreds = 8 hundreds = 800.", ["4 × 2 = 8.", "8 hundreds = 800."],
          "Frame: “4 × ___ hundreds = ___ hundreds.”", "4 groups of 2 hundred counters.", "Writing 80. Response: “8 hundreds, not 8 tens.”"),
    ],
    "ido": [
        N("In this problem we multiply with no exchange.", "2 rows of 4,232: each column doubles. 4 ones, 6 tens, 4 hundreds, 8 thousands = 8,464.",
          ["Ones: 2 × 2 = 4.", "Tens: 3 × 2 = 6.", "Hundreds: 2 × 2 = 4.", "Thousands: 4 × 2 = 8."], "Frame: “There are ___ ones altogether.”",
          "Counters: build 2 rows, count each column.", "Starting with the thousands. Response: “We start with the ones.”",
          say="“How does the column method match the counters?”", tools=[COL(4232, 2), PVC([0, 4, 2, 3, 2])]),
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
          "Point and count each column.", "Counting 1 row only. Response: “There are 3 rows. Count them all.”", tools=[PVC([0, 6, 6, 3, 9])]),
        N("In this problem we test Dani.", "1,400 × 4 is about 5,600, so 416,128 cannot be right. Dani did not exchange. 1,432 × 4 = 5,728.",
          ["Estimate: about 5,600.", "Multiply with exchanges.", "Circle False."], "Frame: “Dani is wrong because ___.”",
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
        N("In this problem we test Ron.", "0 groups of 7,423 is 0, so 7,423 × 0 = 0.", ["Say “0 groups”.", "Circle False.", "Write 0."],
          "Frame: “Ron is wrong because 0 groups is ___.”", "Show 0 rows in the chart: nothing.", "Circling True. Response: “How many rows are there?”",
          tell="“Think: how many groups?”"),
    ],
    "exit": [
        N("In this problem we multiply with a 0 digit.", "2,420 × 4 = 9,680.", ["Ones, tens, hundreds, thousands."], "Read the question aloud.",
          "Read aloud; no prompting.", "Writing 968. Note it.", reveals="Exchange and a 0 digit."),
        N("In this problem we estimate, then multiply.", "3,500 × 5 = 17,500. 3,504 × 5 = 17,520.", ["Estimate.", "Multiply."],
          "Read the question aloud.", "Read aloud.", "No estimate. Note it.", reveals="Many exchanges, checked with an estimate."),
    ],
})
