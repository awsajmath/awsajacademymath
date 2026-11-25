"""G4 · Subtract decimals with the same number of decimal places.
Sources: WRM Y5 Summer Block 3 (Decimals) Step 5 teaching slides, worksheet, answers, TA pre-teach and its Guide D
teaching guide (Curriculum Hub). Line up the decimal points (ones under ones, tenths under tenths), subtract column by
column starting with the smallest place, and exchange 1 for 10 of the next place when a column cannot be subtracted
(1 one = 10 tenths, 1 tenth = 10 hundredths). Money is Qatari riyals with dirhams (QR 2.36). Different numbers of
decimal places is the next step. Pictures are our own (column subtraction in place value columns). CCSS test format:
column (vertical) subtraction. Test formats: 4-option multiple choice, True / False, Explain why, a multi-step problem
with a work grid. Year build yb69."""
from defs._yb69 import (N, attach, finish_warm, guide, gd, fr, frs, big, calc, Wm, vis, lines, yes_no, mc, tf_rows,
                        choices, big_boxes, finish, MS, pick, colsub)

PVC = lambda n: {"k": "pvchart", "value": n}
COL = lambda a, b: {"k": "column", "a": a, "b": b, "op": "-"}
NL = lambda a, b, s: {"k": "numberline", "from": a, "to": b, "step": s, "labels": "all"}

WARM4 = [
    calc("9 × 7 =", "63", "Multiply facts", "fluency"),
    calc("0.6 + 0.7 =", "1.3", "Decimals", "last week"),
    Wm(big("Round 3.47 to the nearest whole number.") + big("{B}"), "3", "Round 3.47 to the nearest whole number.", "Rounding", "last month"),
    calc("4,325 − 1,618 =", "2,707", "Subtract", "last term"),
]

L = dict(
    id="G4_Subtract_decimals_with_the_same_number_of_decimal_places", warm_h=40, check_h=46,
    tools=["column", "pvchart", "numberline", "money", "grid"],
    grade="Grade 4",
    title="Subtract decimals with the same number of decimal places",
    ican="I can subtract decimals in columns and exchange when I need to.",
    ccss="4.NBT.B.4, 5.NBT.B.7",
    wrm="WRM Year 5 · Summer Block 3 · Step 5",
    prereq=[
        dict(q=big("1 one = {B} tenths"), a="10", slide="1 one = ___ tenths"),
        dict(q=big("1 tenth = {B} hundredths"), a="10", slide="1 tenth = ___ hundredths"),
        dict(q="Subtract in columns." + vis(colsub("6.4", "3.1")), a="3.3", slide="6.4 − 3.1 in columns"),
    ],
    intro=dict(
        vocab=[("decimal point", "the dot between the ones and the tenths"), ("exchange", "swap 1 for 10 of the next place"),
               ("column method", "line up the places; start with the smallest")],
        svg=colsub("3.42", "1.27", exch={1: "3", 2: "12"}, slash=[1, 2], ans="2.15"),
        rule="Line up the decimal points. Start with the smallest place. Exchange 1 for 10 when you need to.",
        stem="___ hundredths subtract ___ hundredths equals ___ hundredths.",
    ),
    ido=[
        dict(prompt="Subtract in columns.", svg=colsub("4.68", "2.45"), work="", a="2.23 (no exchange)."),
        dict(prompt="Subtract in columns. Exchange 1 tenth for 10 hundredths.", svg=colsub("3.42", "1.27"), work="", a="2.15"),
    ],
    wedo=[
        dict(prompt="Subtract in columns. Exchange 1 one for 10 tenths.", svg=colsub("7.5", "2.8"), work="", a="4.7"),
        dict(prompt="Tiny works out 15.76 − 6.49. Tiny lines up the last digits. Is Tiny right? Explain why.", svg=colsub("15.76", "6.49", ans="9.27"),
             work=yes_no() + lines(1), a="Yes. The decimal points are lined up: ones under ones, tenths under tenths. 15.76 − 6.49 = 9.27."),
        dict(prompt="Mona has QR 5.00. She buys a pen for QR 2.36. How much money is left?", svg=colsub("5.00", "2.36"),
             work=big("QR {B}"), a="QR 2.64"),
        dict(prompt="Find 6.3 − 2.5. Circle the answer.", svg=None, work=mc(["3.8", "4.2", "3.2", "4.8"]), a="a) 3.8"),
    ],
    youdo=[
        dict(stars=1, prompt="Subtract in columns.", svg=colsub("5.86", "3.42"), work="", a="2.44"),
        dict(stars=1, prompt="Subtract in columns.", svg=colsub("9.7", "4.3"), work="", a="5.4"),
        dict(stars=1, prompt="", svg=None, work='<p class="big">0.8 − 0.5 =</p>', a="0.3", calc=True),
        dict(stars=2, prompt="Subtract in columns. Exchange when you need to.", svg=colsub("6.32", "2.75"), work="", a="3.57"),
        dict(stars=2, prompt="Subtract in columns. Exchange when you need to.", svg=colsub("12.04", "3.65"), work="", a="8.39"),
        dict(stars=2, prompt="Circle True or False for each one.", wide=True,
             work=tf_rows("1 tenth = 10 hundredths", "4.6 − 1.9 = 3.3", "5.0 − 2.4 = 2.6"), a="True. False (2.7). True."),
        MS(stars=3, prompt="Dora walks 5.62 km. Ron walks 3.25 km. 1. How much further does Dora walk? 2. How far do they walk in total?",
           work=fr("1. {B} km further") + fr("2. {B} km in total"), a="5.62 − 3.25 = 2.37 km. 5.62 + 3.25 = 8.87 km."),
        dict(stars=3, prompt="Tiny says: “6.4 − 2.7 = 4.3.” Is Tiny right? Explain why.", svg=None,
             work=yes_no() + lines(2), a="No. 4 tenths − 7 tenths: exchange 1 one for 10 tenths. 14 − 7 = 7 tenths, 5 − 2 = 3 ones: 3.7."),
    ],
    exit=[
        dict(wide=True, prompt="Subtract in columns.", svg=colsub("7.43", "2.18"), work="", a="5.25"),
        dict(wide=True, prompt="Ali has QR 4.50. He spends QR 1.75. How much is left?", work=big("QR {B}"), a="QR 2.75"),
    ],
)
L["student_intro"] = "In this lesson we will subtract decimals in columns."
finish_warm(L, WARM4, "Multiplication chart for box 1; tenths counters for box 2; a number line from 3 to 4 for box 3; a place value chart for box 4.")

L["guide_src"] = "Guide D · WRM Y5 · Summer · Block 3 · Step 5 · Subtract decimals with the same number of decimal places"
L["guide_url"] = "https://drive.google.com/file/d/1BzX60Prwzu2QUo7em5GCv5as1KYGfb0X/view"
L["guide"] = guide(
    one="Line up the decimal points and subtract each column, smallest place first, exchanging where needed: “___ hundredths subtract ___ hundredths equals ___ hundredths.”",
    dnm="ones under ones, tenths under tenths: line up the decimal points. When a column is too small, exchange 1 from the next place for 10 (1 tenth = 10 hundredths).",
    model="A place value chart with counters beside the column method: every counter exchange is shown in the written column.",
    avoid="Different numbers of decimal places (next step). Any “add a zero” trick without a reason.",
    strands=["multiply facts (fluency)", "decimals (last week)", "rounding (last month)", "subtract (last term)"],
    checks=["1 one = 10 tenths.", "1 tenth = 10 hundredths.", "6.4 − 3.1 = 3.3 in columns."],
    gate="if the value of each decimal digit is not secure, build the numbers on a place value chart with counters first (TA pre-teach).",
    vocab=[("decimal point", "the dot between the ones and the tenths"), ("exchange", "swap 1 for 10 of the next place"),
           ("column method", "line up the places; start with the smallest")],
    words=["“Line up the decimal points.”", "“Start with the smallest place.”", "“Can we subtract? If not, exchange 1 tenth for 10 hundredths.”",
           "“What is this digit worth?”"],
    routine="Build it with counters → line up the points → hundredths first → exchange if needed → tenths → ones → check with addition.",
    route=["Say the exchange facts.", "Build the first number on a place value chart.", "Line up the decimal points in columns.",
           "Subtract the smallest place first; exchange when you cannot.", "Show each counter exchange in the written column.", "Money and word problems."],
    ido_watch=["<b>Takes the smaller digit from the bigger (7 − 2 instead of 2 − 7):</b> “Top subtract bottom. 2 hundredths subtract 7: can we? Exchange.”",
               "<b>Forgets the decimal point in the answer:</b> “The point goes under the points.”"],
    talk="A says the column and the subtraction: “Hundredths: 12 subtract 7 is 5.” B moves the counters. Swap each column.",
    wedo_watch=["<b>Lines up the right digits, not the points:</b> “Ones under ones. Line up the points.”", "<b>QR 5.00 − QR 2.36 = QR 3.36:</b> “0 hundredths: exchange from the ones.”",
                "<b>Picks 4.2:</b> “3 tenths subtract 5 tenths: exchange.”"],
    stuck="Build the first number with place value counters and do the exchange with the counters first.",
    indep="Check every student's first ★ problem within 2 minutes. Place value charts and counters on every desk.",
    skip="Protect: line up the points, smallest place first, one exchange. Leave 12.04 − 3.65 and the ★★★ problems until one exchange is secure.",
    exits=["7.43 − 2.18 = 5.25 (exchange 1 tenth).", "QR 4.50 − QR 1.75 = QR 2.75 (exchange in 2 columns)."],
    show="Show 6.4 − 2.7 = 4.3. “What went wrong?” (7 − 4 was done instead of exchanging: 3.7.)",
    stems="“___ hundredths subtract ___ hundredths equals ___ hundredths.” “I exchange 1 tenth for 10 hundredths.” “The decimal points line up.”",
    support="Place value charts (ones, tenths, hundredths), counters, the column tool, generic QR notes and dirham coins.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: decimal point, exchange and column method.",
                      point="We can only subtract tenths from tenths, so we line up the decimal points. If a column is too small, 1 of the next place is 10 of this one.",
                      ell="Point to the dot: “decimal point.” Swap 1 tenth counter for 10 hundredth counters: “exchange.” Students echo.",
                      student="“2 hundredths subtract 7 hundredths: I exchange 1 tenth for 10 hundredths. 12 subtract 7 equals 5.” Choral, partner, alone.",
                      tier2="Build 3.42 with counters. Do the exchange with the counters, then show the same exchange in the column.",
                      watch="Subtracting the smaller digit from the bigger in each column. Response: “Top subtract bottom. Can we? If not, exchange.”")

attach(L, {
    "prereq": [
        N("In this problem we exchange ones for tenths.", "1 whole is split into 10 equal tenths, so 1 one = 10 tenths.", ["Think: 10 tenths make 1 whole.", "Write 10."],
          "Frame: “1 one = 10 tenths.”", "Swap 1 one counter for 10 tenth counters.", "Writing 1. Response: “How many tenths make 1 whole?”", tools=[PVC(1)]),
        N("In this problem we exchange tenths for hundredths.", "1 tenth is split into 10 hundredths.", ["Think: 10 hundredths make 1 tenth.", "Write 10."],
          "Frame: “1 tenth = 10 hundredths.”", "Swap 1 tenth counter for 10 hundredth counters.", "Writing 100. Response: “10 hundredths make 1 tenth.”", tools=[PVC(0.1)]),
        N("In this problem we subtract in columns.", "Line up the points: tenths 4 − 1 = 3, ones 6 − 3 = 3. No exchange.", ["Tenths: 4 − 1 = 3.", "Ones: 6 − 3 = 3.", "Write the point."],
          "Frame: “4 tenths subtract 1 tenth equals 3 tenths.”", "Build 6.4 with counters.", "No decimal point in the answer. Response: “The point goes under the points.”",
          stuck="Gate: if place value of decimals is not secure, build numbers with counters first.", tools=[COL(6.4, 3.1)]),
    ],
    "ido": [
        N("In this problem we subtract with no exchange.", "Each column has enough: 8 − 5 = 3 hundredths, 6 − 4 = 2 tenths, 4 − 2 = 2 ones.",
          ["Line up the points.", "Hundredths: 8 − 5 = 3.", "Tenths: 6 − 4 = 2.", "Ones: 4 − 2 = 2."], "Frame: “8 hundredths subtract 5 hundredths equals 3 hundredths.”",
          "Build 4.68 with counters and take away.", "Starting with the ones. Response: “Start with the smallest place.”", say="“Start with the smallest place.”",
          tools=[COL(4.68, 2.45), PVC(4.68)]),
        N("In this problem we exchange a tenth.", "2 hundredths is not enough to take 7, so exchange 1 tenth for 10 hundredths: 12 − 7 = 5. Then 3 − 2 = 1 tenth, 3 − 1 = 2 ones.",
          ["Hundredths: 2 − 7? Not enough.", "Exchange 1 tenth: 4 tenths become 3, 2 hundredths become 12.", "12 − 7 = 5.", "3 − 2 = 1. 3 − 1 = 2."],
          "Frame: “I exchange 1 tenth for 10 hundredths.”", "Do the exchange with counters first.", "Writing 7 − 2 = 5. Response: “Top subtract bottom.”",
          say="“Can we subtract? If not, exchange.”", tools=[COL(3.42, 1.27), PVC(3.42)]),
    ],
    "wedo": [
        N("In this problem we exchange a one.", "5 tenths is not enough to take 8: exchange 1 one for 10 tenths. 15 − 8 = 7 tenths, 6 − 2 = 4 ones.",
          ["Tenths: 5 − 8? Not enough.", "Exchange 1 one: 15 tenths.", "15 − 8 = 7.", "6 − 2 = 4."], "Frame: “I exchange 1 one for 10 tenths.”",
          "Use counters for the exchange.", "Writing 5.3. Response: “Top subtract bottom: 5 − 8? Exchange.”", tools=[COL(7.5, 2.8)]),
        N("In this problem we check how the numbers line up.", "6.49 has no tens, so it starts under the ones. The decimal points line up, so each digit is under its place.",
          ["Find the decimal points.", "Are they in one column?", "Check the answer: 6.49 + 9.27 = 15.76."], "Frame: “Tiny is right because the decimal points line up.”",
          "Read each digit's place aloud.", "Saying the 6 should be under the 1. Response: “The 6 is ones. Ones go under ones.”", tools=[COL(15.76, 6.49)]),
        N("In this problem we subtract money.", "QR 5.00 has 0 dirham digits: exchange 1 riyal for 10 tenths, then 1 tenth for 10 hundredths. QR 2.64 is left.",
          ["Hundredths: 0 − 6? Exchange.", "Exchange across: 5.00 → 4, 9, 10.", "10 − 6 = 4, 9 − 3 = 6, 4 − 2 = 2."], "Frame: “QR ___ is left.”",
          "Use generic QR notes and dirham coins.", "Writing QR 3.36. Response: “You cannot take 6 from 0: exchange.”",
          tools=[{"k": "money", "currency": "QR"}, COL(5.00, 2.36)]),
        N("In this problem we pick the answer.", "3 tenths − 5 tenths needs an exchange: 13 − 5 = 8 tenths, 5 − 2 = 3 ones: 3.8.", ["Work it out in columns.", "Circle the answer."],
          "Read each choice aloud.", "Use counters.", "Picking 4.2 (5 − 3). Response: “Top subtract bottom.”", tools=[COL(6.3, 2.5)]),
    ],
    "youdo": [
        N("In this problem we subtract in columns.", "★ No exchange: 6 − 2 = 4, 8 − 4 = 4, 5 − 3 = 2: 2.44.", ["Hundredths first.", "Then tenths.", "Then ones."],
          "Frame: “___ hundredths subtract ___ hundredths equals ___.”", "Build 5.86 with counters.", "Forgetting the point. Response: “Point under the points.”",
          tell="“Start with the smallest place.”", tools=[COL(5.86, 3.42)]),
        N("In this problem we subtract in columns.", "★ 7 − 3 = 4 tenths, 9 − 4 = 5 ones: 5.4.", ["Tenths first.", "Then ones."], "Frame: “7 tenths subtract 3 tenths equals 4 tenths.”",
          "Use counters.", "Writing 5.4 as 54. Response: “Where is the decimal point?”", tell="“Line up the points.”", tools=[COL(9.7, 4.3)]),
        N("In this problem we subtract tenths.", "★ 8 tenths − 5 tenths = 3 tenths = 0.3.", ["Think 8 − 5 = 3.", "3 tenths = 0.3."], "Frame: “8 tenths subtract 5 tenths equals 3 tenths.”",
          "Use tenth counters.", "Writing 3. Response: “3 what? 3 tenths.”", tell="“Say the unit: tenths.”", tools=[NL(0, 1, 0.1)]),
        N("In this problem we exchange.", "★★ 2 − 5: exchange 1 tenth (12 − 5 = 7). 2 − 7: exchange 1 one (12 − 7 = 5). 5 − 2 = 3: 3.57.",
          ["Hundredths: exchange, 12 − 5.", "Tenths: exchange, 12 − 7.", "Ones: 5 − 2."], "Frame: “I exchange 1 ___ for 10 ___.”", "Do each exchange with counters.",
          "Exchanging only once. Response: “Check each column: can we?”", tell="“There may be 2 exchanges.”", tools=[COL(6.32, 2.75)]),
        N("In this problem we exchange across a zero.", "★★ 0 tenths: exchange 1 one for 10 tenths, then 1 tenth for 10 hundredths. 14 − 5 = 9, 9 − 6 = 3, 11 − 3 = 8: 8.39.",
          ["Hundredths: 4 − 5? Exchange.", "0 tenths: exchange 1 one first.", "Subtract each column."], "Frame: “I exchange 1 one for 10 tenths.”",
          "Build 12.04 with counters.", "Writing 9.41. Response: “Top subtract bottom.”", tell="“A 0 cannot give: go to the next place.”", tools=[COL(12.04, 3.65)]),
        N("In this problem we check 3 sentences.", "★★ 1 tenth = 10 hundredths: true. 4.6 − 1.9 = 2.7, not 3.3. 5.0 − 2.4 = 2.6: true.",
          ["Work out each one.", "Compare.", "Circle True or False."], "Teach True = right, False = not right.", "Work line 2 in columns.",
          "Calling line 2 true. Response: “6 − 9: exchange.”", tell="“Work it out before you circle.”", tools=[COL(4.6, 1.9)]),
        N("In this problem we solve a 2-step problem.", "★★★ Further = subtract: 5.62 − 3.25 = 2.37 km. Total = add: 5.62 + 3.25 = 8.87 km.",
          ["1. Subtract to find how much further.", "2. Add to find the total."], "Frame: “Dora walks ___ km further.”", "Draw 2 bars: Dora and Ron.",
          "Adding for part 1. Response: “Further means the difference: subtract.”", tell="“Step 1: subtract. Step 2: add.”",
          reveals="Chooses subtract for difference and add for total. Skip if overloaded.", tools=[COL(5.62, 3.25)]),
        N("In this problem we explain why.", "★★★ 4 tenths − 7 tenths needs an exchange: 14 − 7 = 7 tenths, 5 − 2 = 3: 3.7. Tiny did 7 − 4.",
          ["Work it out in columns.", "Find Tiny's mistake.", "Write why."], "Frame: “Tiny is not right because ___.”", "Use counters for the exchange.",
          "Saying Tiny is right. Response: “Check: 4.3 + 2.7 = 7.0. Is that 6.4?”", tell="“Check with addition.”",
          reveals="Explains the exchange. Skip if overloaded.", tools=[COL(6.4, 2.7)]),
    ],
    "exit": [
        N("In this problem we subtract in columns.", "3 − 8: exchange; 13 − 8 = 5, 3 − 1 = 2, 7 − 2 = 5: 5.25.", ["Hundredths first."], "Read it aloud.", "Allow counters.",
          "Writing 5.35. Note it; reteach the exchange.", reveals="Exchanges 1 tenth."),
        N("In this problem we subtract money.", "QR 4.50 − QR 1.75 = QR 2.75.", ["Line up the points."], "Read it aloud.", "Allow QR notes and dh coins.",
          "Writing QR 3.25. Note it for tomorrow.", reveals="Subtracts money with 2 exchanges."),
    ],
})
big_boxes(L)
finish(L)
