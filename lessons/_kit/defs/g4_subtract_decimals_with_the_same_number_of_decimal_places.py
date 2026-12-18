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
    Wm(big("3 kg = {B} g"), "3,000", "3 kg = ___ g", "Mass", "last week"),
    Wm(big("Round 3.47 to the nearest whole number.") + big("{B}"), "3", "Round 3.47 to the nearest whole number.", "Rounding", "last month"),
    calc("425 − 168 =", "257", "Subtract", "last term"),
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
        dict(q=big("1 tenth =") + fr("{B} hundredths"), a="10", slide="1 tenth = ___ hundredths"),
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
        dict(prompt="Dalal works out 15.76 − 6.49. Dalal lines up the last digits. Is Dalal right? Explain why.", svg=colsub("15.76", "6.49", ans="9.27"),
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
        MS(stars=3, prompt="Dana walks 5.62 km. Rashid walks 3.25 km. 1. How much further does Dana walk? 2. How far do they walk in total?",
           work=fr("1. {B} km further") + fr("2. {B} km in total"), a="5.62 − 3.25 = 2.37 km. 5.62 + 3.25 = 8.87 km."),
        dict(stars=3, prompt="Jaber says: “6.4 − 2.7 = 4.3.” Is Jaber right? Explain why.", svg=None,
             work=yes_no() + lines(2), a="No. 4 tenths − 7 tenths: exchange 1 one for 10 tenths. 14 − 7 = 7 tenths, 5 − 2 = 3 ones: 3.7."),
    ],
    exit=[
        dict(wide=True, prompt="Subtract in columns.", svg=colsub("7.43", "2.18"), work="", a="5.25"),
        dict(wide=True, prompt="Ali has QR 4.50. He spends QR 1.75. How much is left?", work=big("QR {B}"), a="QR 2.75"),
    ],
)
L["student_intro"] = "In this lesson we will subtract decimals in columns."
finish_warm(L, WARM4, "Multiplication chart for box 1; a 1 kg = 1,000 g card for box 2; a number line from 3 to 4 for box 3; a place value chart for box 4.")

L["guide_src"] = "Guide D · WRM Y5 · Summer · Block 3 · Step 5 · Subtract decimals with the same number of decimal places"
L["guide_url"] = "https://drive.google.com/file/d/1BzX60Prwzu2QUo7em5GCv5as1KYGfb0X/view"
L["guide"] = guide(
    one="Line up the decimal points and subtract each column, smallest place first, exchanging where needed: “___ hundredths subtract ___ hundredths equals ___ hundredths.”",
    dnm="ones under ones, tenths under tenths: line up the decimal points. When a column is too small, exchange 1 from the next place for 10 (1 tenth = 10 hundredths).",
    model="A place value chart with counters beside the column method: every counter exchange is shown in the written column.",
    avoid="Different numbers of decimal places (next step). Any “add a zero” trick without a reason.",
    strands=["multiply facts (fluency)", "mass (last week)", "rounding (last month)", "subtract (last term)"],
    checks=["1 one = 10 tenths.", "1 tenth = 10 hundredths.", "6.4 − 3.1 = 3.3 in columns."],
    gate="if the value of each decimal digit is not secure, build the numbers on a place value chart with counters first (instructional assistant pre-teach).",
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
          ["Find the decimal points.", "Are they in one column?", "Check the answer: 6.49 + 9.27 = 15.76."], "Frame: “Dalal is right because the decimal points line up.”",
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
          ["1. Subtract to find how much further.", "2. Add to find the total."], "Frame: “Dana walks ___ km further.”", "Draw 2 bars: Dana and Rashid.",
          "Adding for part 1. Response: “Further means the difference: subtract.”", tell="“Step 1: subtract. Step 2: add.”",
          reveals="Chooses subtract for difference and add for total. Skip if overloaded.", tools=[COL(5.62, 3.25)]),
        N("In this problem we explain why.", "★★★ 4 tenths − 7 tenths needs an exchange: 14 − 7 = 7 tenths, 5 − 2 = 3: 3.7. Jaber did 7 − 4.",
          ["Work it out in columns.", "Find Jaber's mistake.", "Write why."], "Frame: “Jaber is not right because ___.”", "Use counters for the exchange.",
          "Saying Jaber is right. Response: “Check: 4.3 + 2.7 = 7.0. Is that 6.4?”", tell="“Check with addition.”",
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


# ---------- QA qw5 b07 (27 Nov): tools pre-loaded, Visual / concrete support cards, warm-up teacher wording ----------
from lessons import _gd as _gd0


def _qa(p, tools, concrete, visual, say, ideas=None):
    """this problem's pre-loaded tools first in its note, then the Visual / concrete support card."""
    import re as _re
    g = _re.sub(r'^<div class="gtools"[^>]*></div>', '', str(p.get("guide", "")))
    p["guide"] = _gd0(tools=tools) + g + _gd0(support=dict(concrete=concrete, visual=visual, say=say, ideas=ideas, tools=tools))


def _c(a, b, op="-"):
    return {"k": "column", "op": op, "a": a, "b": b}


def _p(d, cols=("O", "t", "h")):
    return {"k": "pvchart", "digits": d, "cols": list(cols)}


def _sub(a, b, ans, ex):
    """support for a column subtraction a − b with place value counters (ex: the exchange words)."""
    return ([_c(a, b), _p(a)],
            [f"Make {a} with place value counters.", f"Take away {b}, smallest place first.", ex, f"Count what is left: {ans}."],
            [f"Draw {a} as counters in a place value chart.", f"Cross out {b}, smallest place first.", f"Read the counters left: {ans}."],
            "“We take away tenths from tenths and hundredths from hundredths. That is why the points line up.”")


_SUP = {
    "prereq": [
        ([_p("1", ("O", "t")), {"k": "decimalgrid", "grid": 10, "shaded": 10}],
         ["Take 1 one counter.", "Exchange it for tenth counters.", "Count them: 10 tenths."],
         ["Draw a bar for 1 whole.", "Split it into 10 equal parts.", "Each part is 1 tenth: 10 tenths."],
         "“1 whole split into 10 equal parts makes 10 tenths.”"),
        ([_p("0.1", ("O", "t", "h")), {"k": "decimalgrid", "grid": 100, "shaded": 10}],
         ["Take 1 tenth counter.", "Exchange it for hundredth counters.", "Count them: 10 hundredths."],
         ["Shade 1 column of a hundredths grid: 1 tenth.", "Count the small squares: 10.", "1 tenth = 10 hundredths."],
         "“1 tenth split into 10 equal parts makes 10 hundredths.”"),
        _sub("6.4", "3.1", "3.3", "No exchange: each place has enough."),
    ],
    "ido": [
        _sub("4.68", "2.45", "2.23", "No exchange: each place has enough."),
        _sub("3.42", "1.27", "2.15", "2 hundredths is not enough: exchange 1 tenth for 10 hundredths."),
    ],
    "wedo": [
        _sub("7.5", "2.8", "4.7", "5 tenths is not enough: exchange 1 one for 10 tenths."),
        ([_c("15.76", "6.49"), _p("15.76", ("T", "O", "t", "h"))],
         ["Make 15.76 on a place value chart.", "Put 6.49 under it: 6 under the ones, 4 under the tenths.", "The points are in one column."],
         ["Write both numbers on squared paper.", "Put the decimal points in the same column.", "Check: 9.27 + 6.49 = 15.76."],
         "“Same place under same place. The decimal points line up.”"),
        ([{"k": "coins", "bills": [5], "price": "QR 2.36", "grade": "Grade 4"}, _c("5.00", "2.36")],
         ["Take a QR 5 note.", "Exchange QR 1 for coins: QR 0.50, 0.25, 0.25, then smaller coins.", "Pay QR 2.36. Count what is left: QR 2.64."],
         ["Draw a number line from 2.36 to 5.00.", "Jump to 2.40, then 3.00, then 5.00.", "Add the jumps: 0.04 + 0.60 + 2.00 = 2.64."],
         "“5.00 has no tenths or hundredths. We exchange 1 one, then 1 tenth.”"),
        _sub("6.3", "2.5", "3.8", "3 tenths is not enough: exchange 1 one for 10 tenths."),
    ],
    "youdo": [
        _sub("5.86", "3.42", "2.44", "No exchange: each place has enough."),
        _sub("9.7", "4.3", "5.4", "No exchange: each place has enough."),
        ([{"k": "decimalgrid", "grid": 10, "shaded": 8}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 1, "labels": "all", "jumps": [[0.8, 0.3, "− 0.5"]]}],
         ["Take 8 tenth counters.", "Take away 5.", "3 tenths are left: 0.3."],
         ["Shade 8 tenths of a bar.", "Cross out 5 tenths.", "3 tenths are left: 0.3."],
         "“8 tenths subtract 5 tenths equals 3 tenths.”"),
        _sub("6.32", "2.75", "3.57", "Exchange 1 tenth for 10 hundredths, then 1 one for 10 tenths."),
        ([_c("12.04", "3.65"), _p("12.04", ("T", "O", "t", "h"))],
         ["Make 12.04 with counters.", "4 hundredths is not enough. There are no tenths: exchange 1 one for 10 tenths.", "Exchange 1 tenth for 10 hundredths.", "Take away 3.65: 8.39 is left."],
         ["Draw 12.04 in a place value chart.", "Show each exchange with an arrow.", "Cross out 3.65. Read 8.39."],
         "“There are no tenths to exchange, so we go to the ones first.”"),
        ([_c("4.6", "1.9"), {"k": "decimalgrid", "grid": 100, "shaded": 10}],
         ["Exchange 1 tenth counter for 10 hundredths: true.", "Make 4.6, take away 1.9: 2.7 is left.", "Make 5.0, take away 2.4: 2.6 is left."],
         ["Draw each subtraction on a number line.", "4.6 − 1.9: jump back 2, then on 0.1: 2.7.", "Circle True or False."],
         "“Work each one out before you circle.”"),
        ([_c("5.62", "3.25"), _c("5.62", "3.25", "+"), {"k": "barmodel", "mode": "compare", "bars": [{"label": "Dana", "value": 5.62}, {"label": "Rashid", "value": 3.25}], "diff": "?", "unit": "km"}],
         ["Lay 2 strips: Dana 5.62, Rashid 3.25.", "The extra part of Dana's strip is how much further: 2.37 km.", "Put the strips end to end for the total: 8.87 km."],
         ["Draw 2 bars, one above the other.", "Mark the difference: 5.62 − 3.25.", "Draw them end to end: 5.62 + 3.25."],
         "“Further: find the difference. Total: add.”"),
        _sub("6.4", "2.7", "3.7", "4 tenths is not enough: exchange 1 one for 10 tenths."),
    ],
    "exit": [
        _sub("7.43", "2.18", "5.25", "3 hundredths is not enough: exchange 1 tenth for 10 hundredths."),
        ([{"k": "coins", "coins": [1, 1, 1, 1, 0.5], "price": "QR 1.75", "grade": "Grade 4"}, _c("4.50", "1.75")],
         ["Make QR 4.50: 4 QR 1 coins and a QR 0.50 coin.", "Pay QR 1.75: exchange coins when you need to.", "Count what is left: QR 2.75."],
         ["Draw a number line from 1.75 to 4.50.", "Jump to 2.00, then to 4.00, then to 4.50.", "0.25 + 2.00 + 0.50 = 2.75."],
         "“Spend means subtract. Exchange when a place is too small.”"),
    ],
}
for _k, _rows in _SUP.items():
    for _p_, (_t, _cc, _v, _s) in zip(L[_k], _rows):
        _qa(_p_, _t, _cc, _v, _s)

L["warm4_guides"] = [
    _gd0(intro="In this box we recall a multiplication fact.", steps=["Read 9 × 7.", "Use 10 × 7 = 70, then take away 7.", "Write 63."],
         point="9 groups of 7 is 1 group less than 10 groups of 7: 70 − 7 = 63.",
         ell="Frame: “9 times 7 is ___.”", tier2="Multiplication chart: column 7, down to row 9.",
         watch="Writing 56 or 72. Response: “10 sevens is 70. Take away one 7.”", tools=[{"k": "multchart", "col": 7, "row": 9}],
         support=dict(concrete=["Make 10 rows of 7 cubes: 70.", "Take away 1 row.", "Count: 63."],
                      visual=["Draw a 10 by 7 array.", "Cross out 1 row.", "70 − 7 = 63."],
                      say="“9 sevens is 10 sevens take away 1 seven.”", tools=[{"k": "array", "rows": 9, "cols": 7, "showTotal": True}])),
    _gd0(intro="In this box we convert kilograms to grams.", steps=["1 kg = 1,000 g.", "3 kg = 3 × 1,000 g.", "Write 3,000."],
         point="A gram is much smaller than a kilogram: 1,000 grams make 1 kilogram.",
         ell="Frame: “3 kilograms equal ___ grams.”", tier2="Card: 1 kg = 1,000 g.",
         watch="Writing 300 or 30. Response: “1 kg is 1,000 g. How many kilograms?”", tools=[{"k": "convert", "pair": "kg-g", "rows": [1, 2, 3]}],
         support=dict(concrete=["Hold a 1 kg bag of rice: 1,000 g.", "Add 2 more bags.", "Count in 1,000s: 3,000 g."],
                      visual=["Draw 3 bags.", "Write 1,000 g on each.", "Add: 3,000 g."],
                      say="“Each kilogram is 1,000 grams. 3 kilograms is 3 lots of 1,000.”", tools=[{"k": "convert", "pair": "kg-g", "rows": [1, 2, 3]}])),
    _gd0(intro="In this box we round to the nearest whole number.", steps=["3.47 is between 3 and 4.", "Look at the tenths: 4.", "Less than 5 tenths: round to 3."],
         point="3.47 is less than 3.5, the halfway point, so it is closer to 3.",
         ell="Frame: “3.47 rounds to ___.”", tier2="Number line from 3 to 4.",
         watch="Writing 4 or 3.5. Response: “Which whole number is closer?”",
         tools=[{"k": "numberline", "from": 3, "to": 4, "step": 0.1, "decimals": 1, "labels": "all", "marks": [3.47]}],
         support=dict(concrete=["Make 3.47 with place value counters.", "Look at the tenths: 4 counters.", "Fewer than 5 tenths: round down to 3."],
                      visual=["Draw a number line 3 to 4.", "Mark 3.5 halfway.", "Mark 3.47: just before halfway, closer to 3."],
                      say="“3.47 is closer to 3 than to 4.”",
                      tools=[{"k": "numberline", "from": 3, "to": 4, "step": 0.1, "decimals": 1, "labels": "all", "marks": [3.47]}])),
    _gd0(intro="In this box we subtract with the column method.", steps=["Ones: 5 − 8? Exchange 1 ten: 15 − 8 = 7.", "Tens: 1 − 6? Exchange 1 hundred: 11 − 6 = 5.", "Hundreds: 3 − 1 = 2. Answer 257."],
         point="When a place is too small, we exchange 1 from the next place for 10.",
         ell="Frame: “425 subtract 168 equals ___.”", tier2="Grid paper with place value headings.",
         watch="Writing 343 (bigger digit take away smaller). Response: “Top subtract bottom. 5 − 8? Exchange.”",
         tools=[{"k": "column", "op": "-", "a": "425", "b": "168"}],
         support=dict(concrete=["Make 425 with base 10.", "Take away 8 ones: exchange 1 ten first.", "Take away 6 tens: exchange 1 hundred first.", "Take away 1 hundred: 257."],
                      visual=["Draw a number line from 168.", "Jump 32 to 200, then 225 to 425.", "32 + 225 = 257."],
                      say="“Exchange 1 ten for 10 ones when the ones are too small.”",
                      tools=[{"k": "pvchart", "digits": 425, "cols": ["H", "T", "O"]}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]):   # render_site.py reads each warm-up box's note from warm4[i]["guide"]
    _w["guide"] = _g


# ---- best tools (BESTTOOLS.md, Tim 27 Nov): 2-3 ranked tools per problem, pre-loaded; support card concrete/visual tools ----
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "col": 7, "row": 9}, {"k": "array", "rows": 9, "cols": 7, "showTotal": True}, {"k": "countingstick", "step": 7}],
        [{"k": "convert", "pair": "kg-g", "rows": [1, 2, 3]}, {"k": "doublenumberline", "top": {"from": 0, "to": 3, "step": 1, "label": "kg"}, "bottom": {"from": 0, "to": 3000, "step": 1000, "label": "g"}}, {"k": "ratiotable", "rows": ["kg", "g"], "pairs": [[1, 1000], [2, 2000], [3, 3000]]}],
        [{"k": "numberline", "from": 3, "to": 4, "step": 0.1, "decimals": 1, "labels": "all", "marks": [3.47]}, {"k": "zoomline", "n": "3.47", "from": 3, "to": 4, "levels": 2, "round": "1"}, {"k": "pvchart", "digits": "3.47"}],
        [{"k": "column", "op": "-", "a": "425", "b": "168"}, {"k": "base10", "a": 425, "b": 168, "op": "-"}, {"k": "pvchart", "digits": 425, "cols": ["H", "T", "O"]}],
    ],
    "prereq": [
        [{"k": "pvchart", "digits": "1", "cols": ["O", "t"]}, {"k": "decimalgrid", "grid": 10, "shaded": 10}, {"k": "fractionbar", "den": 10, "shaded": 10}],
        [{"k": "pvchart", "digits": "0.1", "cols": ["O", "t", "h"]}, {"k": "decimalgrid", "grid": 100, "shaded": 10}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 2, "labels": "ends", "marks": ["0.1"]}],
        [{"k": "column", "op": "-", "a": "6.4", "b": "3.1"}, {"k": "pvchart", "digits": "6.4", "cols": ["O", "t", "h"]}, {"k": "base10", "a": "6.4", "b": "3.1", "op": "-", "whole": "flat", "cols": ["O", "t", "h"]}],
    ],
    "ido": [
        [{"k": "column", "op": "-", "a": "4.68", "b": "2.45"}, {"k": "pvchart", "digits": "4.68", "cols": ["O", "t", "h"]}, {"k": "base10", "a": "4.68", "b": "2.45", "op": "-", "whole": "flat", "cols": ["O", "t", "h"]}],
        [{"k": "column", "op": "-", "a": "3.42", "b": "1.27"}, {"k": "pvchart", "digits": "3.42", "cols": ["O", "t", "h"]}, {"k": "base10", "a": "3.42", "b": "1.27", "op": "-", "whole": "flat", "cols": ["O", "t", "h"]}],
    ],
    "wedo": [
        [{"k": "column", "op": "-", "a": "7.5", "b": "2.8"}, {"k": "pvchart", "digits": "7.5", "cols": ["O", "t", "h"]}, {"k": "base10", "a": "7.5", "b": "2.8", "op": "-", "whole": "flat", "cols": ["T", "O", "t", "h"]}],
        [{"k": "column", "op": "-", "a": "15.76", "b": "6.49"}, {"k": "pvchart", "digits": "15.76", "cols": ["T", "O", "t", "h"]}, {"k": "barmodel", "mode": "partwhole", "whole": "15.76", "parts": ["6.49", "?"], "answer": "9.27"}],
        [{"k": "coins", "bills": [5], "price": "QR 2.36", "grade": "Grade 4"}, {"k": "pvchart", "digits": "5.00"}, {"k": "base10", "a": 5, "b": "2.36", "op": "-", "whole": "flat", "cols": ["O", "t", "h"]}],
        [{"k": "column", "op": "-", "a": "6.3", "b": "2.5"}, {"k": "pvchart", "digits": "6.3", "cols": ["O", "t", "h"]}, {"k": "base10", "a": "6.3", "b": "2.5", "op": "-", "whole": "flat", "cols": ["O", "t", "h"]}],
    ],
    "youdo": [
        [{"k": "column", "op": "-", "a": "5.86", "b": "3.42"}, {"k": "pvchart", "digits": "5.86", "cols": ["O", "t", "h"]}, {"k": "base10", "a": "5.86", "b": "3.42", "op": "-", "whole": "flat", "cols": ["O", "t", "h"]}],
        [{"k": "column", "op": "-", "a": "9.7", "b": "4.3"}, {"k": "pvchart", "digits": "9.7", "cols": ["O", "t", "h"]}, {"k": "base10", "a": "9.7", "b": "4.3", "op": "-", "whole": "flat", "cols": ["T", "O", "t", "h"]}],
        [{"k": "decimalgrid", "grid": 10, "shaded": 8}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 1, "labels": "all", "jumps": [[0.8, 0.3, "− 0.5"]]}, {"k": "fractionbar", "den": 10, "shaded": 8}],
        [{"k": "column", "op": "-", "a": "6.32", "b": "2.75"}, {"k": "pvchart", "digits": "6.32", "cols": ["O", "t", "h"]}, {"k": "base10", "a": "6.32", "b": "2.75", "op": "-", "whole": "flat", "cols": ["O", "t", "h"]}],
        [{"k": "column", "op": "-", "a": "12.04", "b": "3.65"}, {"k": "pvchart", "digits": "12.04", "cols": ["T", "O", "t", "h"]}, {"k": "barmodel", "mode": "partwhole", "whole": "12.04", "parts": ["3.65", "?"], "answer": "8.39"}],
        [{"k": "column", "op": "-", "a": "4.6", "b": "1.9"}, {"k": "pvchart", "digits": "4.6"}, {"k": "base10", "a": "4.6", "b": "1.9", "op": "-", "whole": "flat", "cols": ["O", "t", "h"]}],
        [{"k": "column", "op": "-", "a": "5.62", "b": "3.25"}, {"k": "pvchart", "digits": "5.62"}, {"k": "base10", "a": "5.62", "b": "3.25", "op": "-", "whole": "flat", "cols": ["O", "t", "h"]}],
        [{"k": "column", "op": "-", "a": "6.4", "b": "2.7"}, {"k": "pvchart", "digits": "6.4", "cols": ["O", "t", "h"]}, {"k": "base10", "a": "6.4", "b": "2.7", "op": "-", "whole": "flat", "cols": ["O", "t", "h"]}],
    ],
    "exit": [
        [{"k": "column", "op": "-", "a": "7.43", "b": "2.18"}, {"k": "pvchart", "digits": "7.43", "cols": ["O", "t", "h"]}, {"k": "base10", "a": "7.43", "b": "2.18", "op": "-", "whole": "flat", "cols": ["O", "t", "h"]}],
        [{"k": "coins", "coins": [1, 1, 1, 1, 0.5], "price": "QR 1.75", "grade": "Grade 4"}, {"k": "pvchart", "digits": "4.50"}, {"k": "base10", "a": "4.5", "b": "1.75", "op": "-", "whole": "flat", "cols": ["O", "t", "h"]}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "array", "rows": 9, "cols": 7, "showTotal": True}, {"k": "array", "rows": 9, "cols": 7, "showTotal": True}),
        ({"k": "convert", "pair": "kg-g", "rows": [1, 2, 3]}, [{"k": "doublenumberline", "top": {"from": 0, "to": 3, "step": 1, "label": "kg"}, "bottom": {"from": 0, "to": 3000, "step": 1000, "label": "g"}}, {"k": "convert", "pair": "kg-g", "rows": [1, 2, 3]}]),
        ({"k": "pvchart", "digits": "3.47"}, {"k": "numberline", "from": 3, "to": 4, "step": 0.1, "decimals": 1, "labels": "all", "marks": [3.47]}),
        ([{"k": "base10", "a": 425, "b": 168, "op": "-"}, {"k": "pvchart", "digits": 425, "cols": ["H", "T", "O"]}], {"k": "numberline", "from": 257, "to": 425, "open": True, "jumps": [[425, 257, "−168"]]}),
    ],
    "prereq": [
        ({"k": "pvchart", "digits": "1", "cols": ["O", "t"]}, {"k": "fractionbar", "den": 10, "shaded": 10}),
        ({"k": "pvchart", "digits": "0.1", "cols": ["O", "t", "h"]}, {"k": "decimalgrid", "grid": 100, "shaded": 10}),
        ({"k": "pvchart", "digits": "6.4", "cols": ["O", "t", "h"]}, {"k": "pvchart", "digits": "6.4", "cols": ["O", "t", "h"]}),
    ],
    "ido": [
        ({"k": "pvchart", "digits": "4.68", "cols": ["O", "t", "h"]}, {"k": "pvchart", "digits": "4.68", "cols": ["O", "t", "h"]}),
        ({"k": "pvchart", "digits": "3.42", "cols": ["O", "t", "h"]}, {"k": "pvchart", "digits": "3.42", "cols": ["O", "t", "h"]}),
    ],
    "wedo": [
        ({"k": "pvchart", "digits": "7.5", "cols": ["O", "t", "h"]}, {"k": "pvchart", "digits": "7.5", "cols": ["O", "t", "h"]}),
        ({"k": "pvchart", "digits": "15.76", "cols": ["T", "O", "t", "h"]}, {"k": "column", "op": "-", "a": "15.76", "b": "6.49"}),
        ({"k": "coins", "bills": [5], "price": "QR 2.36", "grade": "Grade 4"}, {"k": "column", "op": "-", "a": "5.00", "b": "2.36"}),
        ({"k": "pvchart", "digits": "6.3", "cols": ["O", "t", "h"]}, {"k": "pvchart", "digits": "6.3", "cols": ["O", "t", "h"]}),
    ],
    "youdo": [
        ({"k": "pvchart", "digits": "5.86", "cols": ["O", "t", "h"]}, {"k": "pvchart", "digits": "5.86", "cols": ["O", "t", "h"]}),
        ({"k": "pvchart", "digits": "9.7", "cols": ["O", "t", "h"]}, {"k": "pvchart", "digits": "9.7", "cols": ["O", "t", "h"]}),
        ({"k": "decimalgrid", "grid": 10, "shaded": 8}, {"k": "fractionbar", "den": 10, "shaded": 8}),
        ({"k": "pvchart", "digits": "6.32", "cols": ["O", "t", "h"]}, {"k": "pvchart", "digits": "6.32", "cols": ["O", "t", "h"]}),
        ({"k": "pvchart", "digits": "12.04", "cols": ["T", "O", "t", "h"]}, {"k": "pvchart", "digits": "12.04", "cols": ["T", "O", "t", "h"]}),
        ({"k": "pvchart", "digits": "4.6"}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 2, "labels": "ends", "marks": ["0.1"]}),
        ({"k": "column", "op": "-", "a": "5.62", "b": "3.25"}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "Dana", "value": 5.62}, {"label": "Rashid", "value": 3.25}], "diff": "?", "unit": "km"}),
        ({"k": "pvchart", "digits": "6.4", "cols": ["O", "t", "h"]}, {"k": "pvchart", "digits": "6.4", "cols": ["O", "t", "h"]}),
    ],
    "exit": [
        ({"k": "pvchart", "digits": "7.43", "cols": ["O", "t", "h"]}, {"k": "pvchart", "digits": "7.43", "cols": ["O", "t", "h"]}),
        ({"k": "coins", "coins": [1, 1, 1, 1, 0.5], "price": "QR 1.75", "grade": "Grade 4"}, {"k": "numberline", "from": 0, "to": 2, "step": 0.1, "decimals": 2}),
    ],
})
# ---- end best tools ----
