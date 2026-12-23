"""G5 · Add and subtract integers.
Sources: WRM Y6 Autumn Block 2 (Addition, subtraction, multiplication and division) Step 1 teaching slides, TA
pre-teach and its Guide D teaching guide (Curriculum Hub). Line up the columns by place value (ones under ones),
add or subtract one column at a time from the right, exchange when a column is full (add) or short (subtract), and
estimate to check. Near numbers (+ 9,999, − 299,999) are quicker mentally: + 10,000 − 1.
CCSS test type added (G4 NBT test Q6, column + and − with exchanges: 8,113 + 3,926; 4,214 − 2,539), in You Do.
Also practised: True / False with Explain, multiple choice, a 2-step word problem in QR with a working grid.
Pictures are our own: column calculations in a place value chart. Year build yb77."""
from defs._yb77 import (N, attach, finish_warm, guide, gd, big, fr, frs, TF, wq, Wm, calc, mc, choices, colcalc, wb, pvchart, COLS5, COLS6, COLS7)
from defs._yb66 import cq

C4 = ("Th", "H", "T", "O")
COL = lambda op, a, b: {"k": "column", "op": op, "a": str(a), "b": str(b)}
PV = lambda d, cols=COLS7: {"k": "pvchart", "cols": list(cols), "digits": str(d)}
HOW = "Use the column method."

WARM4 = [
    calc("6,000 − 2,500 =", "3,500", "Subtraction facts", "fluency"),
    Wm(wq("In 3,460,821, what is the 4 worth?", None, "{B}"), "400,000", "In 3,460,821, what is the 4 worth?", "Place value", "last week"),
    Wm(wq("Round 4,682 to the nearest thousand.", None, "{B}"), "5,000", "Round 4,682 to the nearest thousand.", "Rounding", "last term"),
    calc("1,000,000 ÷ 10 =", "100,000", "Place value", "last week"),
]

L = dict(
    id="G5_Add_and_subtract_integers", warm_h=30, check_h=46,
    tools=["column", "pvchart", "numberline"],
    grade="Grade 5",
    title="Add and subtract integers",
    ican="I can add and subtract big whole numbers with the column method.",
    ccss="4.NBT.B.4",
    wrm="WRM Year 6 · Autumn Block 2 · Step 1",
    prereq=[
        dict(q='<p class="big">623 + 358 =</p>', a="981", slide="623 + 358 = ___", calc=True),
        dict(q=big("10 ones = {B} ten"), a="1", slide="10 ones = ___ ten"),
        dict(q=wq("Circle the column of the 3.", None) + choices(["HTh", "M", "Th"]) + fr("3,460,821"), a="M", slide="In 3,460,821, which column is the 3 in?"),
    ],
    intro=dict(
        vocab=[("integer", "a whole number"), ("column", "the place value line: ones, tens ..."), ("exchange", "swap 10 in a column for 1 in the next")],
        svg=colcalc(34608, 29087, "+", cols=COLS5, ans=63695),
        rule="Line up the ones under the ones. Add from the right. 8 + 7 = 15: write 5, exchange 10 ones for 1 ten. Estimate: 35,000 + 29,000 = 64,000.",
        stem="I line up the ___ column. I exchange 10 ___ for 1 ___. My estimate was ___, so my answer is sensible.",
    ),
    ido=[
        dict(wide=True, prompt="Add. Line up the columns.", svg=colcalc(40367, 23412, "+", cols=COLS5), work="", a="63,779",
             notes="No exchange. Ones 7 + 2 = 9, tens 6 + 1 = 7, hundreds 3 + 4 = 7, thousands 0 + 3 = 3, ten thousands 4 + 2 = 6."),
        dict(wide=True, prompt="Add. Exchange when a column has 10 or more.", svg=colcalc(34608, 29087, "+", cols=COLS5), work="", a="63,695",
             notes="Ones 8 + 7 = 15: write 5, exchange 1 ten. Tens 0 + 8 + 1 = 9. Estimate 35,000 + 29,000 = 64,000. Sensible."),
        dict(wide=True, prompt="Subtract. Exchange when the top digit is too small.", svg=colcalc(52316, 18245, "−", cols=COLS5), work="", a="34,071",
             notes="Ones 6 − 5 = 1. Tens 1 − 4: exchange 1 hundred for 10 tens: 11 − 4 = 7. Hundreds 2 − 2 = 0. Th 2 − 8: exchange: 12 − 8 = 4. TTh 4 − 1 = 3."),
    ],
    wedo=[
        dict(wide=True, prompt="Rashid adds 438,321 + 421. Rashid writes the 4 of 421 under the 4 of 438,321. Circle True or False: “This is right.” Explain.",
             svg=pvchart([438321, ["4", "2", "1", "", "", ""], [None] * 6], cols=COLS6, labels=["", "+", "="], cw=80, rh=64, fs=40), work=TF + fr(f"438,321 + 421 = {wb(7)}"), a="False. Ones under ones: 438,742.",
             notes="421 has 4 hundreds, not 4 hundred thousands. Line up the 1 under the 1."),
        cq("", "245,872 + 136,519 =", "382,391", wide=True),
        cq("", "703,450 − 268,125 =", "435,325", wide=True),
        dict(wide=True, prompt="Find 834,501 − 299,999. Circle the answer.", work=mc(["534,502", "534,500", "535,502"]), a="a) 534,502",
             notes="Mentally: 299,999 is 1 less than 300,000. 834,501 − 300,000 = 534,501, then + 1 = 534,502."),
    ],
    youdo=[
        cq("", "8,113 + 3,926 =", "12,039", stars=1, wide=True),
        cq("", "4,214 − 2,539 =", "1,675", stars=1, wide=True),
        cq("", "56,307 + 21,452 =", "77,759", stars=1, wide=True),
        cq("", "640,215 − 312,108 =", "328,107", stars=2, wide=True),
        cq("", "1,245,630 + 368,452 =", "1,614,082", stars=2, wide=True),
        dict(stars=2, prompt="A school gets QR 12,450 in May and QR 9,875 in June. It spends QR 15,000. How much is left?",
             work=fr(f"QR {wb(6)}"), a="QR 7,325 (12,450 + 9,875 = 22,325; 22,325 − 15,000 = 7,325)", multistep=True),
        dict(stars=3, wide=True, prompt="Ali says: “38,621 + 41,507 = 70,128.” Estimate. Circle True or False. Explain.", work=TF + fr(f"The answer is {wb(6)}."),
             a="False. Estimate 40,000 + 40,000 = 80,000. 80,128."),
        dict(stars=3, wide=True, prompt="Find 72,000 + 9,999. Explain the quick way.", work=big(f"72,000 + 9,999 = {wb(6)}"), a="81,999 (+ 10,000 − 1)"),
    ],
    exit=[
        cq("", "46,729 + 28,456 =", "75,185"),
        dict(wide=True, prompt="Find 625,300 − 199,999. Circle the quick way.", work=mc(["− 200,000, then + 1", "− 200,000, then − 1", "− 100,000, then + 1"]) + fr(f"The answer is {wb(7)}."),
             a="a) − 200,000, then + 1. 425,301."),
    ],
)
L["student_intro"] = "In this lesson we will add and subtract big whole numbers. We line up the columns and exchange."
finish_warm(L, WARM4, "A number line for box 1; a place value chart to M for boxes 2 and 4; a number line to 10,000 for box 3.")

L["guide_src"] = "Guide D · WRM Y6 · Autumn · Block 2 · Step 1 · Add and subtract integers"
L["guide_url"] = ""
L["guide"] = guide(
    one="Integers of any size are added and subtracted by lining up the place value columns and exchanging: “I line up the ones under the ones, exchange when a column is full or short, and estimate to check.”",
    dnm="line up the ONES, not the first digits. Exchange: 10 in a column becomes 1 in the next (add); 1 from the next column becomes 10 (subtract). Estimate first. Near numbers are quicker in your head.",
    model="A place value chart with counters for the exchange, then the column method beside it; a bar model for subtraction.",
    avoid="Forcing columns on near numbers (− 299,999); skipping the estimate; “borrow” instead of exchange.",
    strands=["subtraction facts (fluency)", "place value (last week)", "rounding (last term)", "place value (last week)"],
    checks=["623 + 358 = 981.", "10 ones = 1 ten.", "The 3 in 3,460,821 is in the millions."],
    gate="if children cannot name the columns or make one exchange (623 + 358), stop and model a 3-digit exchange with counters first.",
    vocab=[("integer", "a whole number"), ("column", "the place value line: ones, tens ..."), ("exchange", "swap 10 in a column for 1 in the next")],
    words=["“Line up the ones under the ones.”", "“This column is full: exchange 10 for 1 in the next.”", "“Not enough here: exchange 1 from the column on the left.”",
           "“Estimate first: about how big?”", "“Columns or in your head: which is quicker?”"],
    routine="Estimate, line up, add or subtract from the right, exchange, read the answer, compare with the estimate.",
    route=["No exchange: 40,367 + 23,412.", "With an exchange: 34,608 + 29,087.", "Subtract with exchanges: 52,316 − 18,245.",
           "Fix Rashid's line-up.", "Bigger numbers to millions.", "Near numbers: 834,501 − 299,999 in your head."],
    ido_watch=["<b>Forgets the exchanged 1:</b> “Where did the extra ten go? Write it under the next column.”", "<b>Takes the smaller from the larger (2 − 8 = 6):</b> “Top minus bottom. Exchange first.”"],
    talk="Partner A says the estimate. Partner B works the column method and says each exchange. Both check: “Is it close to the estimate?”",
    wedo_watch=["<b>Agrees with Rashid:</b> “Which column is the 1 of 421 in?”", "<b>Works 834,501 − 299,999 in columns:</b> “299,999 is nearly 300,000. Is there a quicker way?”"],
    stuck="Use a 3-digit calculation with one exchange and counters first. Ask: “Is this column full? Yes or no?”",
    indep="Check every child's first ★ problem within 2 minutes. Estimate first on each problem. Place value charts on tables.",
    skip="Protect: line up, column + and − with exchange, estimate to check. Leave ★★★ (Ali, quick way) until the method is secure.",
    exits=["46,729 + 28,456 = 75,185: line-up and exchange.", "625,300 − 199,999 = 425,301: chooses the mental way and explains."],
    show="Show Rashid's mis-lined 438,321 + 421. “What mistake has Rashid made? How would you set it out?”",
    stems="“I line up the columns by place value.” “10 ones make 1 ten, so I exchange.” “I exchange 1 ten for 10 ones to subtract.” “My estimate was ___, so my answer is sensible.”",
    support="Place value charts, counters, squared paper, a column method tool.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: integer, column and exchange.",
                      point="Digits in the same column have the same value, so we add ones to ones and tens to tens. 15 ones is 1 ten and 5 ones, so we write 5 and move 1 ten to the tens column.",
                      ell="Point down a column: “column.” Swap 10 counters for 1: “exchange.” Students echo.",
                      student="“I line up the ones. 8 + 7 = 15. I exchange 10 ones for 1 ten.” Choral, partner, alone.",
                      tier2="Build both numbers with counters on a chart; join each column and exchange 10 for 1.",
                      watch="Children who line up the first digits. Response: “Ones under ones.”")

attach(L, {
    "prereq": [
        N("In this problem we add with one exchange.", "8 + 3 = 11 ones: write 1, exchange 1 ten. 981.", ["Ones: 3 + 8 = 11.", "Write 1, exchange 1 ten.", "Tens 2 + 5 + 1 = 8.", "Hundreds 9."],
          "Frame: “11 ones is 1 ten and 1 one.”", "Counters on a chart.", "Writing 9711. Response: “Only 1 digit in each column.”", tools=[COL("+", 623, 358)],
          stuck="Gate: if one exchange is not secure, model it with counters first."),
        N("In this problem we exchange 10 ones.", "10 ones make 1 ten.", ["Count 10 ones.", "Swap for 1 ten."], "Frame: “10 ones make 1 ten.”", "Counters.",
          "Writing 10. Response: “How many tens?”", tools=[PV(10, C4)]),
        N("In this problem we name a column.", "Count from the right: O, T, H, Th, TTh, HTh, M. The 3 is in the millions.", ["Count the columns.", "Circle M."], "Frame: “The 3 is in the millions column.”",
          "Chart to M.", "Circling HTh. Response: “Count the digits: 7.”", tools=[PV(3460821)]),
    ],
    "ido": [
        N("In this problem we add with no exchange.", "Same columns hold the same value, so we add ones to ones, tens to tens: 63,779.",
          ["Line up the ones.", "Add each column from the right.", "Write each answer digit.", "Read 63,779."], "Frame: “I line up the ones column.”",
          "Counters on a chart.", "Starting on the left. Response: “Start with the ones.”", say="“Where does each digit go?”", tools=[COL("+", 40367, 23412)]),
        N("In this problem we add with an exchange.", "15 ones is 1 ten and 5 ones, so we write 5 and the 1 ten joins the tens column.",
          ["Estimate: 35,000 + 29,000 = 64,000.", "Ones: 15. Write 5, exchange 1 ten.", "Tens: 0 + 8 + 1 = 9.", "Finish: 63,695. Check the estimate."],
          "Frame: “I exchange 10 ones for 1 ten.”", "Exchange 10 counters for 1.", "Writing 15 in the ones. Response: “Only 1 digit per column. Exchange.”", tools=[COL("+", 34608, 29087)]),
        N("In this problem we subtract with exchanges.", "When the top digit is smaller, we exchange 1 from the next column for 10, so we can subtract.",
          ["Ones: 6 − 5 = 1.", "Tens: 1 − 4: exchange 1 hundred: 11 − 4 = 7.", "Hundreds: 2 − 2 = 0.", "Th: 2 − 8: exchange: 12 − 8 = 4. TTh: 4 − 1 = 3."],
          "Frame: “I exchange 1 hundred for 10 tens.”", "Break a counter into 10.", "Writing 4 − 1 = 3 (smaller from larger). Response: “Top minus bottom. Exchange.”",
          tools=[COL("−", 52316, 18245)]),
    ],
    "wedo": [
        N("In this problem we check Rashid.", "421 is 4 hundreds, 2 tens, 1 one. It must sit under the H, T, O columns: 438,742.", ["Find the ones of each number.", "Line them up.", "Circle False.", "Add: 438,742."],
          "Frame: “Rashid is wrong because ___.”", "Labeled chart.", "Agreeing with Rashid. Response: “Which column is the 1 of 421 in?”", tools=[COL("+", 438321, 421)]),
        N("In this problem we add 6-digit numbers.", "Exchanges in the ones, hundreds and thousands: 382,391. Each full column (10 or more) becomes 1 in the next column.", ["Estimate: 250,000 + 140,000.", "Add from the right.", "Exchange when 10 or more.", "Check."],
          "Frame: “My estimate was ___.”", "Column tool.", "Forgetting an exchange. Response: “Did any column make 10 or more?”", tools=[COL("+", 245872, 136519)]),
        N("In this problem we subtract with zeros.", "0 − 5: exchange from the tens; continue: 435,325.", ["Estimate: 700,000 − 270,000.", "Subtract from the right.", "Exchange when short.", "Check."],
          "Frame: “I exchange 1 ___ for 10 ___.”", "Column tool, steps mode.", "Writing 5 for 0 − 5. Response: “Top minus bottom.”", tools=[COL("−", 703450, 268125)]),
        N("In this problem we use a quick way.", "299,999 is 1 less than 300,000. Take 300,000, then add the 1 back: 534,502.", ["834,501 − 300,000 = 534,501.", "We took 1 too many: + 1.", "Circle a)."],
          "Frame: “I can subtract 300,000 then add 1.”", "Number line with the jump.", "Circling 534,500 (− 1). Response: “We took away too much. Add it back.”",
          tools=[{"k": "numberline", "from": 500000, "to": 850000, "step": 50000, "labels": "all"}]),
    ],
    "youdo": [
        N("In this problem we add 4-digit numbers. This is an assessment question.", "Exchanges in the hundreds and thousands: 1 + 9 = 10 hundreds is 1 thousand, so 1 joins the thousands: 12,039.", ["Line up.", "Ones 9, tens 3: no exchange.", "Hundreds 10: write 0, exchange 1 thousand.", "Thousands 8 + 3 + 1 = 12. Write 12,039."],
          "Frame: “I exchange 10 ones for 1 ten.”", "Column tool.", "Writing 11,039 or 11,939 (lost a 1). Response: “Where did the exchanged 1 go?”", tell="“Line up the ones first.”",
          tools=[COL("+", 8113, 3926)]),
        N("In this problem we subtract 4-digit numbers. This is an assessment question.", "Exchanges in the ones, tens and hundreds: 1,675.", ["Ones 4 − 9: exchange.", "Tens, hundreds: exchange.", "Write 1,675."],
          "Frame: “I exchange 1 ten for 10 ones.”", "Counters.", "Writing 2,325 (smaller from larger). Response: “Top minus bottom.”", tell="“Exchange when the top is smaller.”",
          tools=[COL("−", 4214, 2539)]),
        N("In this problem we add 5-digit numbers.", "No exchange: 77,759.", ["Line up.", "Add each column."], "Frame: “I line up the ones.”", "Column tool.", "Misaligning. Response: “Ones under ones.”",
          tell="“Estimate first.”", tools=[COL("+", 56307, 21452)]),
        N("In this problem we subtract 6-digit numbers.", "★★ One exchange in the ones: 328,107.", ["5 − 8: exchange.", "Keep going.", "Write 328,107."], "Frame: “I exchange 1 ten.”", "Column tool.",
          "Writing 328,113. Response: “Top minus bottom.”", tell="“Check: add the answer back.”", tools=[COL("−", 640215, 312108)]),
        N("In this problem we add a 7-digit and a 6-digit number.", "★★ Line up the ones; the 7-digit number has a millions digit: 1,614,082.", ["Line up the ones.", "Add from the right.", "Exchange.", "Write 1,614,082."],
          "Frame: “The millions digit stays 1.”", "Chart to M.", "Lining up the first digits. Response: “Ones under ones.”", tell="“Write the shorter number on the right.”",
          tools=[COL("+", 1245630, 368452)]),
        N("In this problem there are 2 steps.", "★★ Step 1: add the money in: 22,325. Step 2: take away what is spent: 7,325.",
          ["Add: 12,450 + 9,875 = 22,325.", "Subtract: 22,325 − 15,000 = 7,325.", "Write QR 7,325."], "Frame: “First I add. Then I subtract.”", "Bar model: 2 parts, then take away.",
          "Stopping after step 1. Response: “Did the school spend money?”", tell="“2 steps. Use the grid for both.”", tools=[COL("+", 12450, 9875), COL("−", 22325, 15000)]),
        N("In this problem we estimate to check.", "★★★ 40,000 + 40,000 = 80,000, so 70,128 is not sensible. 80,128.", ["Round each number.", "Estimate: 80,000.", "Circle False.", "Work it out: 80,128."],
          "Frame: “My estimate is 80,000, so ___.”", "Number line.", "Circling True. Response: “Is 70,128 close to 80,000?”", tell="“Estimate first.”",
          reveals="Uses an estimate to check. Skip if overloaded.", tools=[COL("+", 38621, 41507)]),
        N("In this problem we use a quick way.", "★★★ 9,999 is 1 less than 10,000: 72,000 + 10,000 − 1 = 81,999.", ["Add 10,000: 82,000.", "Take 1: 81,999."],
          "Frame: “I add 10,000, then subtract 1.”", "Number line.", "Writing 82,000. Response: “We added 1 too many.”", tell="“Is a number nearly a round number?”",
          reveals="Chooses a mental method. Skip if overloaded.", tools=[{"k": "numberline", "from": 72000, "to": 82000, "step": 1000, "labels": "all"}]),
    ],
    "exit": [
        N("In this problem we add with exchanges.", "75,185.", ["Line up.", "Add with exchanges."], "Read the question aloud.", "Read aloud; no prompting.", "Lost exchange. Note it.",
          reveals="Line-up and exchange in addition."),
        N("In this problem we choose a method.", "− 200,000 + 1: 425,301.", ["Subtract 200,000.", "Add 1."], "Read the question aloud.", "Read aloud.", "Columns with errors. Note it.",
          reveals="Chooses and explains a method."),
    ],
})

# ---- 26 Nov additions: Visual / concrete support card on every problem + warm-up notes (qw6 part 3) ----
from lessons import _gd


def _S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _addcard(a, b, ans, cols, ex):
    return _S([f"Build {a:,} and {b:,} with counters on a place value chart, one row each.", "Push the two rows together, one column at a time from the ones.",
               f"{ex}", f"Read the counters in each column: {ans}."],
              [f"Write {a:,} over {b:,}, ones under ones.", "Draw a ring around each column as you add it.", f"Write the exchanged 1 small, under the next column."],
              "“Same column, same value. 10 in a column is 1 in the next column.”", [COL("+", a, b), PV(a, cols)])


def _subcard(a, b, ans, cols, ex):
    return _S([f"Build only {a:,} with counters on a place value chart.", f"Take away {b:,}, one column at a time from the ones.",
               f"{ex}", f"Read what is left: {ans}."],
              [f"Draw a bar for {a:,}. Mark the part {b:,}. The other part is the answer.", "Write the columns, ones under ones; cross out and rewrite when you exchange."],
              "“We take away only what is there. Not enough? Exchange 1 from the next column for 10.”",
              [COL("−", a, b), {"k": "barmodel", "mode": "partwhole", "whole": a, "parts": [b, "?"], "answer": ans}])


SUP = {
    "prereq": [
        _addcard(623, 358, "981", C4[1:], "3 + 8 = 11 ones: swap 10 ones for 1 ten counter."),
        _S(["Count 10 one counters into the ones column.", "Swap all 10 for 1 ten counter.", "The value is the same: 10 ones = 1 ten."],
           ["Draw 10 dots. Ring them all.", "Draw one ten stick beside the ring."], "“10 ones and 1 ten are the same amount.”", [PV(10, C4), {"k": "bundles", "tens": 1, "ones": 0}]),
        _S(["Put the digit cards 3,460,821 on a place value chart to M.", "Point to each column from the right: O, T, H, Th, TTh, HTh, M.", "The 3 sits on M."],
           ["Write the column letters over each digit.", "Ring the 3 and its letter: M."], "“7 digits: the first digit is in the millions.”", [PV(3460821)]),
    ],
    "ido": [
        _addcard(40367, 23412, "63,779", COLS5, "Every column has 9 or fewer counters: no exchange."),
        _addcard(34608, 29087, "63,695", COLS5, "8 + 7 = 15 ones: swap 10 ones for 1 ten."),
        _subcard(52316, 18245, "34,071", COLS5, "Tens 1 − 4 and thousands 2 − 8: swap 1 counter from the left for 10."),
    ],
    "wedo": [
        _S(["Build 438,321 on a place value chart.", "Build 421 under it: 4 hundreds, 2 tens, 1 one.", "Join the H, T and O columns: 438,742."],
           ["Write both numbers on squared paper, ones under ones.", "Draw arrows from each digit of 421 to its column."], "“The ones go under the ones. 421 has no thousands.”",
           [COL("+", 438321, 421), PV(438321, COLS6)]),
        _addcard(245872, 136519, "382,391", COLS6, "Ones 11, hundreds 13 and thousands 12: swap 10 for 1 each time."),
        _subcard(703450, 268125, "435,325", COLS6, "Ones 0 − 5: swap 1 ten for 10 ones. Thousands 3 − 8: the ten thousands are 0, so swap 1 hundred thousand for 10 ten thousands, then 1 ten thousand for 10 thousands."),
        _S(["Build 834,501 on a place value chart.", "Take away 3 hundred thousand counters: 534,501.", "We took 1 too many, so add 1 one back: 534,502."],
           ["Draw a number line. Jump back 300,000 from 834,501.", "Draw a small jump forward of 1."], "“299,999 is 1 less than 300,000.”",
           [{"k": "numberline", "from": 500000, "to": 850000, "step": 50000, "labels": "all", "marks": [834501, 534502],
             "jumps": [[834501, 534501, "− 300,000"], [534501, 534502, "+ 1"]]}, PV(834501, COLS6)]),
    ],
    "youdo": [
        _addcard(8113, 3926, "12,039", COLS5, "1 + 9 = 10 hundreds: swap for 1 thousand. 8 + 3 + 1 = 12 thousands: swap for 1 ten thousand."),
        _subcard(4214, 2539, "1,675", C4, "Ones 4 − 9, tens 0 − 3, hundreds 1 − 5: swap 1 from the left for 10 each time."),
        _addcard(56307, 21452, "77,759", COLS5, "Every column has 9 or fewer: no exchange."),
        _subcard(640215, 312108, "328,107", COLS6, "Ones 5 − 8: swap 1 ten for 10 ones."),
        _addcard(1245630, 368452, "1,614,082", COLS7, "Hundreds 10, thousands 14, ten thousands 11: swap 10 for 1 in the next column each time."),
        _S(["Show QR 12,450 and QR 9,875 with QR notes. Put them together: QR 22,325.", "Take away QR 15,000 in notes.", "Count what is left: QR 7,325."],
           ["Draw a bar: 12,450 and 9,875 make 22,325.", "Draw a second bar: 22,325 = 15,000 + ?. The ? is 7,325."], "“Step 1: money in. Step 2: money out.”",
           [{"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [12450, 9875], "unit": "QR", "answer": 22325},
            {"k": "barmodel", "mode": "partwhole", "whole": 22325, "parts": [15000, "?"], "unit": "QR", "answer": 7325}]),
        _S(["Round with a number line: 38,621 is near 40,000; 41,507 is near 40,000.", "40,000 + 40,000 = 80,000.", "70,128 is far from 80,000: False. Work it out: 80,128."],
           ["Draw a number line 0 to 100,000. Mark 70,128 and 80,000.", "Write the column method to find 80,128."], "“Is the answer close to my estimate?”",
           [{"k": "numberline", "from": 0, "to": 100000, "step": 10000, "labels": "all", "marks": [70128, 80128]}, COL("+", 38621, 41507)]),
        _S(["Build 72,000 on a place value chart.", "Add 1 ten thousand counter: 82,000.", "Take away 1 one (swap down as needed): 81,999."],
           ["Draw a number line. Jump + 10,000 from 72,000 to 82,000.", "Jump back 1 to 81,999."], "“9,999 is 1 less than 10,000.”",
           [{"k": "numberline", "from": 72000, "to": 82000, "step": 1000, "labels": "all", "jumps": [[72000, 82000, "+ 10,000"], [82000, 81999, "− 1"]]}]),
    ],
    "exit": [
        _addcard(46729, 28456, "75,185", COLS5, "Ones 15, tens 8, hundreds 11, thousands 15: swap 10 for 1 when a column is full."),
        _S(["Build 625,300 on a place value chart.", "Take away 2 hundred thousand counters: 425,300.", "We took 1 too many: add 1 one back: 425,301."],
           ["Draw a number line. Jump back 200,000, then forward 1."], "“199,999 is 1 less than 200,000.”",
           [{"k": "numberline", "from": 400000, "to": 650000, "step": 50000, "labels": "all", "jumps": [[625300, 425300, "− 200,000"], [425300, 425301, "+ 1"]]}]),
    ],
}
for _k, _lst in SUP.items():
    assert len(_lst) == len(L[_k]), (_k, len(_lst), len(L[_k]))
    for _p, _s in zip(L[_k], _lst):
        _p["guide"] = _p["guide"] + _gd(support=_s)
# the exit problems had no tools row: pre-load them too
L["exit"][0]["guide"] = _gd(tools=[COL("+", 46729, 28456)]) + L["exit"][0]["guide"]
L["exit"][1]["guide"] = _gd(tools=[COL("−", 625300, 200000)]) + L["exit"][1]["guide"]

L["warm4_guides"] = [
    _gd(intro="We subtract thousands.", steps=["Think 60 hundreds − 25 hundreds.", "60 − 25 = 35.", "Write 3,500."], point="6,000 is 60 hundreds, so we can subtract hundreds like small numbers.",
        ell="Frame: “6,000 take away 2,500 is ___.”", tier2="Count back on a number line in 500s.", watch="Writing 4,500. Response: “Count back 2,500 on the line.”",
        tools=[{"k": "numberline", "from": 0, "to": 6000, "step": 500, "labels": "all", "jumps": [[6000, 3500, "− 2,500"]]}],
        support=_S(["Show 6 thousand counters. Swap 1 for 10 hundreds.", "Take away 2 thousands and 5 hundreds.", "Count what is left: 3,500."],
                   ["Draw a bar 6,000. Mark 2,500. The other part is 3,500."], "“Thousands and hundreds: same column, same value.”",
                   [{"k": "barmodel", "mode": "partwhole", "whole": 6000, "parts": [2500, "?"], "answer": 3500}, PV(6000, C4)])),
    _gd(intro="We find the value of a digit.", steps=["Find the 4.", "Name its column: HTh.", "Write 400,000."], point="A digit's value is the digit times its column: 4 hundred thousands = 400,000.",
        ell="Frame: “The 4 is worth ___.”", tier2="Point to each column from the right.", watch="Writing 4 or 40,000. Response: “Which column is the 4 in?”", tools=[PV(3460821)],
        support=_S(["Put 3,460,821 on a place value chart to M.", "Leave only the 4 counters in the HTh column.", "Read it: 400,000."],
                   ["Write the column names over the digits.", "Write the 4 with five zeros under it: 400,000."], "“The column tells the value.”", [PV(3460821), PV(400000)])),
    _gd(intro="We round to the nearest thousand.", steps=["4,682 is between 4,000 and 5,000.", "Look at the hundreds: 6.", "Round up: 5,000."], point="4,682 is past the halfway point 4,500, so it is nearer 5,000.",
        ell="Frame: “4,682 is nearer ___.”", tier2="Use the number line from 4,000 to 5,000.", watch="Writing 4,000. Response: “Is it past 4,500?”",
        tools=[{"k": "numberline", "from": 4000, "to": 5000, "step": 100, "labels": "all", "marks": [4500, 4682]}],
        support=_S(["Build 4,682 with counters.", "Ask: is it nearer 4 thousands or 5 thousands?"], ["Draw a number line 4,000 to 5,000. Mark 4,500 and 4,682.", "4,682 is past the middle: 5,000."],
                   "“Which thousand is it nearer?”", [{"k": "numberline", "from": 4000, "to": 5000, "step": 100, "labels": "all", "marks": [4500, 4682]}])),
    _gd(intro="We divide by 10.", steps=["Put 1,000,000 on the chart.", "Each digit moves 1 column right.", "Write 100,000."], point="Dividing by 10 makes each digit 10 times smaller, so the 1 moves from M to HTh.",
        ell="Frame: “1,000,000 divided by 10 is ___.”", tier2="Use the place value chart.", watch="Writing 10,000. Response: “Move just 1 column.”", tools=[PV(1000000)],
        support=_S(["Put 1 counter in the M column.", "Swap it for 10 HTh counters.", "Share them into 10 groups: 1 HTh in each = 100,000."],
                   ["Draw the chart. Draw an arrow from M to HTh."], "“10 times smaller: 1 column to the right.”", [PV(1000000), PV(100000)])),
]

# the renderer shows a warm-up box note from L["warm4"][i]["guide"]
for w, g in zip(L["warm4"], L["warm4_guides"]): w["guide"] = g

# ---------- best tools (G5 wave, 27 Nov; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# column pvchart base10 numberline (lesson order); word problems: barbuilder (planned) then barmodel. Support: (concrete_tool, visual_tool).
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "numberline", "from": 0, "to": 6000, "step": 500, "labels": "all", "jumps": [[6000, 3500, "− 2,500"]]}, {"k": "barmodel", "mode": "partwhole", "whole": 6000, "parts": [2500, "?"], "answer": 3500}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": "6000"}],
        [{"k": "pvchart", "cols": ["M", "HTh", "TTh", "Th", "H", "T", "O"], "digits": "3460821"}, {"k": "arrowcards", "n": "3460821"}, {"k": "numberline", "from": 3000000, "to": 4000000, "step": 100000, "labels": "ends", "marks": [3460821]}],
        [{"k": "numberline", "from": 4000, "to": 5000, "step": 100, "labels": "all", "marks": [4500, 4682]}, {"k": "zoomline", "n": "4500", "round": "1000"}, {"k": "pvchart", "digits": "4,682", "cols": ["Th", "H", "T", "O"]}],
        [{"k": "pvchart", "cols": ["M", "HTh", "TTh", "Th", "H", "T", "O"], "digits": "1000000"}, {"k": "arrowcards", "n": "1000000"}, {"k": "numberline", "from": 1000000, "to": 2000000, "step": 100000, "labels": "ends", "marks": [1000000]}],
    ],
    "prereq": [
        [{"k": "column", "op": "+", "a": "623", "b": "358"}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": "623"}, {"k": "base10", "a": 623, "b": 358, "op": "+"}],
        [{"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": "10"}, {"k": "base10", "a": 10, "op": "show"}, {"k": "numberline", "from": 10, "to": 20, "step": 1, "labels": "ends", "marks": [10]}],
        [{"k": "pvchart", "cols": ["M", "HTh", "TTh", "Th", "H", "T", "O"], "digits": "3460821"}, {"k": "numberline", "from": 3000000, "to": 4000000, "step": 100000, "labels": "ends", "marks": [3460821]}, {"k": "arrowcards", "n": "3460821"}],
    ],
    "ido": [
        [{"k": "column", "op": "+", "a": "40367", "b": "23412"}, {"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "40367"}, {"k": "numberline", "open": True, "from": 40367, "to": 63779, "jumps": [[40367, 63779, "+23412"]]}],
        [{"k": "column", "op": "+", "a": "34608", "b": "29087"}, {"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "34608"}, {"k": "numberline", "open": True, "from": 34608, "to": 63695, "jumps": [[34608, 63695, "+29087"]]}],
        [{"k": "barbuilder", "story": "Subtract. Exchange when the top digit is too small.", "target": {"mode": "partwhole", "whole": 52316, "parts": [18245, "?"], "answer": "34,071", "k": "barmodel"}}, {"k": "barmodel", "mode": "partwhole", "whole": 52316, "parts": [18245, "?"], "answer": "34,071"}, {"k": "column", "op": "−", "a": "52316", "b": "18245"}],
    ],
    "wedo": [
        [{"k": "column", "op": "+", "a": "438321", "b": "421"}, {"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": "438321"}, {"k": "numberline", "open": True, "from": 438321, "to": 438742, "jumps": [[438321, 438742, "+421"]]}],
        [{"k": "column", "op": "+", "a": "245872", "b": "136519"}, {"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": "245872"}, {"k": "numberline", "open": True, "from": 245872, "to": 382391, "jumps": [[245872, 382391, "+136519"]]}],
        [{"k": "column", "op": "−", "a": "703450", "b": "268125"}, {"k": "pvchart", "digits": "703,450", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "numberline", "open": True, "from": 435325, "to": 703450, "jumps": [[703450, 435325, "−268,125"]]}],
        [{"k": "column", "op": "-", "a": "834,501", "b": "299,999", "mode": "steps"}, {"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": "834501"}, {"k": "numberline", "from": 500000, "to": 850000, "step": 50000, "labels": "all"}],
    ],
    "youdo": [
        [{"k": "column", "op": "+", "a": "8113", "b": "3926"}, {"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "8113"}, {"k": "base10", "a": 8113, "b": 3926, "op": "+"}],
        [{"k": "column", "op": "−", "a": "4214", "b": "2539"}, {"k": "pvchart", "digits": "4,214", "cols": ["Th", "H", "T", "O"]}, {"k": "base10", "a": 4214, "b": 2539, "op": "-"}],
        [{"k": "column", "op": "+", "a": "56307", "b": "21452"}, {"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "56307"}, {"k": "numberline", "open": True, "from": 56307, "to": 77759, "jumps": [[56307, 77759, "+21452"]]}],
        [{"k": "column", "op": "−", "a": "640215", "b": "312108"}, {"k": "pvchart", "digits": "640,215", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "numberline", "open": True, "from": 328107, "to": 640215, "jumps": [[640215, 328107, "−312,108"]]}],
        [{"k": "column", "op": "+", "a": "1245630", "b": "368452"}, {"k": "pvchart", "cols": ["M", "HTh", "TTh", "Th", "H", "T", "O"], "digits": "1245630"}, {"k": "numberline", "open": True, "from": 1245630, "to": 1614082, "jumps": [[1245630, 1614082, "+368452"]]}],
        [{"k": "barbuilder", "story": "A school gets QR 12,450 in May and QR 9,875 in June. It spends QR 15,000. How much is left?", "target": {"mode": "partwhole", "whole": "?", "parts": [12450, 9875], "unit": "QR", "answer": 22325, "k": "barmodel"}}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [12450, 9875], "unit": "QR", "answer": 22325}, {"k": "column", "op": "+", "a": "12450", "b": "9875"}],
        [{"k": "column", "op": "+", "a": "38621", "b": "41507"}, {"k": "pvchart", "digits": "38621", "cols": ["TTh", "Th", "H", "T", "O"]}, {"k": "numberline", "from": 0, "to": 100000, "step": 10000, "labels": "all", "marks": [70128, 80128]}],
        [{"k": "column", "op": "+", "a": "72,000", "b": "9,999", "mode": "steps"}, {"k": "pvchart", "digits": "72,000", "cols": ["TTh", "Th", "H", "T", "O"]}, {"k": "numberline", "from": 72000, "to": 82000, "step": 1000, "labels": "all"}],
    ],
    "exit": [
        [{"k": "column", "op": "+", "a": "46729", "b": "28456"}, {"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "46729"}, {"k": "numberline", "open": True, "from": 46729, "to": 75185, "jumps": [[46729, 75185, "+28456"]]}],
        [{"k": "column", "op": "−", "a": "625300", "b": "200000"}, {"k": "pvchart", "digits": "625,300", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "numberline", "from": 400000, "to": 650000, "step": 50000, "labels": "all", "jumps": [[625300, 425300, "− 200,000"], [425300, 425301, "+ 1"]]}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": "6000"}, {"k": "barmodel", "mode": "partwhole", "whole": 6000, "parts": [2500, "?"], "answer": 3500}),
        ({"k": "pvchart", "cols": ["M", "HTh", "TTh", "Th", "H", "T", "O"], "digits": "3460821"}, {"k": "numberline", "from": 3000000, "to": 4000000, "step": 100000, "labels": "ends", "marks": [3460821]}),
        ({"k": "pvchart", "digits": "4,682", "cols": ["Th", "H", "T", "O"]}, {"k": "numberline", "from": 4000, "to": 5000, "step": 100, "labels": "all", "marks": [4500, 4682]}),
        ({"k": "pvchart", "cols": ["M", "HTh", "TTh", "Th", "H", "T", "O"], "digits": "1000000"}, {"k": "numberline", "from": 1000000, "to": 2000000, "step": 100000, "labels": "ends", "marks": [1000000]}),
    ],
    "prereq": [
        ({"k": "pvchart", "cols": ["H", "T", "O"], "digits": "623"}, {"k": "column", "op": "+", "a": "623", "b": "358"}),
        ({"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": "10"}, {"k": "bundles", "tens": 1, "ones": 0}),
        ({"k": "pvchart", "cols": ["M", "HTh", "TTh", "Th", "H", "T", "O"], "digits": "3460821"}, {"k": "numberline", "from": 3000000, "to": 4000000, "step": 100000, "labels": "ends", "marks": [3460821]}),
    ],
    "ido": [
        ({"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "40367"}, {"k": "column", "op": "+", "a": "40367", "b": "23412"}),
        ({"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "34608"}, {"k": "column", "op": "+", "a": "34608", "b": "29087"}),
        ({"k": "column", "op": "−", "a": "52316", "b": "18245"}, {"k": "barmodel", "mode": "partwhole", "whole": 52316, "parts": [18245, "?"], "answer": "34,071"}),
    ],
    "wedo": [
        ({"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": "438321"}, {"k": "column", "op": "+", "a": "438321", "b": "421"}),
        ({"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": "245872"}, {"k": "column", "op": "+", "a": "245872", "b": "136519"}),
        ({"k": "pvchart", "digits": "703,450", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "barmodel", "mode": "partwhole", "whole": 703450, "parts": [268125, "?"], "answer": "435,325"}),
        ({"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": "834501"}, {"k": "numberline", "from": 500000, "to": 850000, "step": 50000, "labels": "all", "marks": [834501, 534502], "jumps": [[834501, 534501, "− 300,000"], [534501, 534502, "+ 1"]]}),
    ],
    "youdo": [
        ({"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "8113"}, {"k": "column", "op": "+", "a": "8113", "b": "3926"}),
        ({"k": "pvchart", "digits": "4,214", "cols": ["Th", "H", "T", "O"]}, {"k": "barmodel", "mode": "partwhole", "whole": 4214, "parts": [2539, "?"], "answer": "1,675"}),
        ({"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "56307"}, {"k": "column", "op": "+", "a": "56307", "b": "21452"}),
        ({"k": "pvchart", "digits": "640,215", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "barmodel", "mode": "partwhole", "whole": 640215, "parts": [312108, "?"], "answer": "328,107"}),
        ({"k": "pvchart", "cols": ["M", "HTh", "TTh", "Th", "H", "T", "O"], "digits": "1245630"}, {"k": "column", "op": "+", "a": "1245630", "b": "368452"}),
        ({"k": "pvchart", "digits": "12450", "cols": ["TTh", "Th", "H", "T", "O"]}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [12450, 9875], "unit": "QR", "answer": 22325}),
        ({"k": "pvchart", "digits": "38621", "cols": ["TTh", "Th", "H", "T", "O"]}, {"k": "numberline", "from": 0, "to": 100000, "step": 10000, "labels": "all", "marks": [70128, 80128]}),
        ({"k": "pvchart", "digits": "72,000", "cols": ["TTh", "Th", "H", "T", "O"]}, {"k": "numberline", "from": 72000, "to": 82000, "step": 1000, "labels": "all", "jumps": [[72000, 82000, "+ 10,000"], [82000, 81999, "− 1"]]}),
    ],
    "exit": [
        ({"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "46729"}, {"k": "column", "op": "+", "a": "46729", "b": "28456"}),
        ({"k": "pvchart", "digits": "625,300", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "numberline", "from": 400000, "to": 650000, "step": 50000, "labels": "all", "jumps": [[625300, 425300, "− 200,000"], [425300, 425301, "+ 1"]]}),
    ],
})

# picture fixes (G5): the You Do list slide shows each calculation (the prompts were empty)
from defs._g5_pics import ylist_prompts
ylist_prompts(L, "Work out")
