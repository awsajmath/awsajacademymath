"""Grade 3 · Solve problems with money (US: dollars & cents) (2.MD.C.8, 4.MD.A.2), taught in Qatari money (QR 3 and 60 dh), no decimal point in Grade 3 (Tim, 27 Nov); whole-number steps within 1,000.
Sources: WRM Y4 Summer Block 2 (Money) Step 6 teaching slides, worksheet, answers, true or false, TA pre-teach and its
Guide D teaching guide (Curriculum Hub). Choose the operation for a money word problem by drawing a bar model first
(more, each, share, difference, change), then calculate. Pictures redrawn: bar models (part-whole, equal parts,
compare), a count-up number line, shop items with price tags. Test formats added: 3-option multiple choice ("Which
calculation?"), circle all that apply, true or false with "Explain why", multi-step problems with their own grid.
Year build yb53 (24 Nov)."""
from defs._yb53 import (gd, N, attach, finish_warm, guide, big, fr, pick, wq, Wm, calc, TF, choices, keep_amounts,
                        mc, lines, shop, bar2, jline)

C = lambda bills=(), coins=(): {"k": "coins", "bills": list(bills), "coins": list(coins), "grade": 3}
PW = lambda whole, parts: {"k": "barmodel", "mode": "partwhole", "whole": whole, "parts": parts, "unit": "dh"}
EQ = lambda g, e, t="?": {"k": "barmodel", "mode": "equal", "groups": g, "each": e, "total": t, "unit": "dh"}
SH = lambda t, g: {"k": "barmodel", "mode": "share", "total": t, "groups": g, "each": "?", "unit": "dh"}
CMP = lambda a, b: {"k": "barmodel", "mode": "compare", "bars": [{"label": "A", "value": a}, {"label": "B", "value": b}], "diff": "?", "unit": "dh"}
QR = fr("QR {B} and {B} dh")

WARM4 = [
    calc("4 × 9 =", "36", "Multiplication", "fluency"),
    Wm(big("345 dh + 230 dh =") + big("{B} dh"), "575 dh", "345 dh + 230 dh = ___ dh", "Money", "last week"),
    Wm(big("1 m = {B} cm"), "100", "1 m = ___ cm", "Length", "last month"),
    calc("36 ÷ 4 =", "9", "Division", "last term"),
]

L = dict(
    id="G3_Solve_problems_with_money", warm_h=30, check_h=46,
    tools=["barmodel", "coins", "numberline", "column"],
    grade="Grade 3",
    title="Solve problems with money (US: dollars & cents)",
    ican="I can solve word problems with money.",
    ccss="2.MD.C.8, 4.MD.A.2",
    wrm="WRM Year 4 · Summer Block 2 · Step 6",
    prereq=[
        dict(q=big("QR 1 − 50 dh =") + big("{B} dh"), a="50 dh", slide="QR 1 − 50 dh = ___ dh"),
        dict(q=big("35 + {B} = 100"), a="65", slide="35 + ___ = 100"),
        dict(q=big("3 × QR 2 =") + big("QR {B}"), a="QR 6", slide="3 × QR 2 = QR ___"),
    ],
    intro=dict(
        vocab=[("each", "for every one"), ("total", "all the amounts together"), ("difference", "how much more one amount is")],
        svg=bar2(["QR 3 and 60 dh", "QR 3 and 60 dh", "QR 3 and 60 dh"], whole=None, w=600, h=60, fs=22),
        rule="3 caps cost QR 3 and 60 dh each. The bar has 3 equal parts. 3 × QR 3 = QR 9. 3 × 60 dh = 180 dh = QR 1 and 80 dh. Total: QR 10 and 80 dh.",
        stem="First I need to ___. Then I need to ___.",
    ),
    ido=[
        dict(prompt="A pen costs QR 2 and 40 dh. A book costs QR 3 more than the pen. How much is the book?",
             svg=bar2(["QR 2 and 40 dh", "QR 3"], whole=None, w=460, h=58, fs=26), work=QR, a="QR 5 and 40 dh",
             notes="“More than” the pen: the book's bar is the pen's bar plus QR 3. QR 2 and 40 dh + QR 3 = QR 5 and 40 dh."),
        dict(prompt="Caps cost QR 3 and 60 dh each. Find the cost of 3 caps.", svg=shop([("cap", "QR 3 and 60 dh")], s=100, fs=28), work=QR, a="QR 10 and 80 dh",
             notes="Each means equal parts: 3 × QR 3 and 60 dh. 3 × QR 3 = QR 9. 3 × 60 dh = 180 dh = QR 1 and 80 dh. QR 10 and 80 dh."),
        dict(prompt="Find the difference between QR 3 and 70 dh and QR 8 and 45 dh.",
             svg=jline([(0.08, "QR 3 and 70 dh"), (0.3, "QR 4"), (0.72, "QR 8"), (0.93, "QR 8 and 45 dh")], [(0, 1, "+30 dh"), (1, 2, "+QR 4"), (2, 3, "+45 dh")], fs=19, w=680),
             work=QR, a="QR 4 and 75 dh", notes="Difference: count up. + 30 dh to QR 4, + QR 4 to QR 8, + 45 dh to QR 8 and 45 dh. QR 4 + 30 dh + 45 dh = QR 4 and 75 dh."),
    ],
    wedo=[
        dict(prompt="Rosie buys 2 drinks for QR 1 and 50 dh each and a sandwich for QR 4 and 25 dh. How much does she spend?", work=QR, a="QR 7 and 25 dh", multistep=True,
             notes="Step 1: 2 × QR 1 and 50 dh = QR 3. Step 2: QR 3 + QR 4 and 25 dh = QR 7 and 25 dh."),
        dict(prompt="5 friends share QR 15 and 50 dh equally. How much does each friend get?", svg=bar2(["?", "?", "?", "?", "?"], whole="QR 15 and 50 dh", w=440, h=56, fs=28),
             work=QR, a="QR 3 and 10 dh", notes="Share means divide. Riyals: 15 ÷ 5 = 3. Dirhams: 50 ÷ 5 = 10. QR 3 and 10 dh. Check: 5 × QR 3 and 10 dh = QR 15 and 50 dh."),
        dict(prompt="Huda has QR 10. She buys a bag for QR 6 and 75 dh. Which calculation finds her change? Circle it.",
             work=mc(["1,000 dh + 675 dh", "1,000 dh − 675 dh", "675 dh − 1,000 dh"]) + fr("Her change is QR {B} and {B} dh"), a="b) 1,000 dh − 675 dh; QR 3 and 25 dh",
             notes="Change is the missing part: price + ? = what she pays. Count up: + 25 dh to QR 7, + QR 3 to QR 10: QR 3 and 25 dh (325 dh)."),
        dict(prompt="A toy costs QR 7 and 95 dh. A book costs QR 4 and 50 dh. Tiny says the book is QR 3 and 45 dh cheaper. Is Tiny right? Explain.",
             work=fr(pick("yes", "no")) + fr("because") + lines(1), a="Yes. QR 7 and 95 dh − QR 4 and 50 dh = QR 3 and 45 dh.",
             notes="Cheaper by: find the difference. Riyals 7 − 4 = 3, dirhams 95 − 50 = 45: QR 3 and 45 dh. Tiny is right."),
    ],
    youdo=[
        dict(stars=1, prompt="A juice costs QR 2 and 25 dh. A bag costs QR 3 and 50 dh. Find the total.", svg=shop([("juice", "QR 2 and 25 dh"), ("bag", "QR 3 and 50 dh")], s=90, fs=26),
             work=QR, a="QR 5 and 75 dh"),
        dict(stars=1, prompt="Omar has QR 10. He spends QR 6 and 40 dh. How much is left?", work=QR, a="QR 3 and 60 dh"),
        dict(stars=1, prompt="Pencils cost QR 1 and 25 dh each. Find the cost of 4 pencils.", svg=bar2(["QR 1 and 25 dh"] * 4, whole=None, w=600, h=56, fs=19), work=QR, a="QR 5 (QR 5 and 0 dh)"),
        dict(stars=2, prompt="Find the difference between QR 8 and 20 dh and QR 15 and 50 dh.", work=QR, a="QR 7 and 30 dh"),
        dict(stars=2, prompt="A book costs QR 6 and 50 dh. A pen costs half the price of the book. Ali says the pen costs QR 3 and 50 dh. True or false? Explain why.",
             work=TF + fr("because") + lines(1), a="False. Half of QR 6 and 50 dh is QR 3 and 25 dh."),
        dict(stars=2, prompt="Circle all the totals that are less than QR 10.",
             work=choices(["2 × QR 4 and 80 dh", "QR 6 and 50 dh + QR 3 and 75 dh", "3 × QR 3 and 20 dh"]), a="2 × QR 4 and 80 dh (QR 9 and 60 dh) and 3 × QR 3 and 20 dh (QR 9 and 60 dh)"),
        dict(stars=3, prompt="Caps cost QR 3 and 60 dh each. Ali buys 3 caps. The shop takes QR 5 off the total. How much does Ali pay?",
             work=QR, a="QR 5 and 80 dh", multistep=True),
        dict(stars=3, prompt="Sara has QR 15. She buys 2 books for QR 4 and 75 dh each. She shares the money left equally with her brother. How much does each get?",
             work=QR, a="QR 2 and 75 dh", multistep=True),
    ],
    exit=[
        dict(wide=True, prompt="Find the difference between QR 3 and 70 dh and QR 8 and 45 dh.", work=QR, a="QR 4 and 75 dh"),
        dict(wide=True, prompt="Rosie buys 2 drinks for QR 1 and 50 dh each and a sandwich for QR 4 and 25 dh. How much does she spend?", work=QR, a="QR 7 and 25 dh", multistep=False),
    ],
)
L["student_intro"] = "In this lesson we will solve word problems with money. We draw a bar model first."
finish_warm(L, WARM4, "Use 4 × 9 = 36 from doubling 2 × 9; add the hundreds, then the tens, then the ones; use a meter stick; share 36 counters into 4 groups.")

L["guide_src"] = "Guide D · WRM Y4 · Summer · Block 2 · Step 6 · Solve problems with money"
L["guide_url"] = "https://drive.google.com/file/d/1Oka8XHrBpHzt9RXsypBms55RHNJkRPV5/view"
L["guide"] = guide(
    one="We choose the operation for a money problem by drawing a bar model (more, each, share, difference, change), then calculate: “First I need to ___. Then I need to ___.”",
    dnm="draw the bar before calculating. “Each” means equal parts (multiply), “share” means divide, “difference” and “change” mean subtract (count up).",
    model="Bar models: part-whole for totals and change, equal parts for each and share, 2 bars for difference; a count-up number line.",
    avoid="Key-word tricks without the picture (“more” does not always mean add). Calculating before reading the whole question.",
    strands=["multiplication (fluency)", "money (last week)", "length (last month)", "division (last term)"],
    checks=["QR 1 − 50 dh = 50 dh.", "35 dh + 65 dh = QR 1.", "3 × QR 2 = QR 6."],
    gate="if bonds to QR 1 (35 + 65) are not quick, change and difference problems fail: run the instructional assistant pre-teach (bonds to 100) first.",
    vocab=[("each", "for every one"), ("total", "all the amounts together"), ("difference", "how much more one amount is")],
    words=["“What do we know? What do we find?”", "“Draw the bar. Is it parts of a whole, equal parts or 2 bars?”",
           "“First I need to ___. Then I need to ___.”", "“Does the answer make sense? Check with an estimate.”"],
    routine="Read it, draw the bar, say the steps, calculate, check with an estimate.",
    route=["More than: add to the smaller amount (pen and book).", "Each: equal parts, multiply (3 caps).",
           "Difference: count up on a number line.", "2 steps: multiply, then add (Rosie).", "Share: divide (5 friends).", "Change: subtract from what is paid."],
    ido_watch=["<b>Adds 3 caps as QR 3 and 60 dh + 3:</b> “Each cap costs QR 3 and 60 dh. Draw 3 equal parts.”",
               "<b>Subtracts digit by digit for the difference:</b> “Count up from the smaller amount.”"],
    talk="Partner A draws the bar. Partner B says the steps. Together: “First I need to ___. Then I need to ___.” Swap.",
    wedo_watch=["<b>Stops after step 1 (QR 3):</b> “Did Rosie buy only the drinks?”", "<b>Shares only the riyals (QR 3 and 50 dh):</b> “Share the riyals. Then share the dirhams.”"],
    stuck="Act it out with notes and coins, then draw the bar. Use smaller numbers first (3 caps at QR 3).",
    indep="Check every student's first ★ problem within 2 minutes. Keep notes, coins and bar model strips on the tables. Read each question aloud.",
    skip="Protect: 1-step problems with a bar model. Leave the ★★★ problems until students choose the operation well.",
    exits=["QR 4 and 75 dh: difference by counting up.", "QR 7 and 25 dh: 2 steps (multiply, then add)."],
    show="Show 3 caps at QR 3 and 60 dh with QR 5 off as QR 5 and 80 dh and as QR 15 and 80 dh. “Which is right? Why?” (Take off: subtract. QR 5 and 80 dh.)",
    stems="“First I need to ___. Then I need to ___.” “The bar shows ___.” “The answer is about ___, so it makes sense.”",
    support="Plain QR notes and coins, bar model strips, blank number lines.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: each, total, difference.",
                      point="The bar model shows the story. Equal parts mean each (multiply or divide), parts of a whole mean total or change, 2 bars mean difference.",
                      ell="Point to 1 part: “each”. Sweep the whole bar: “total”. Show the gap between 2 bars: “difference”. Students echo.",
                      student="“First I need to multiply. 3 × QR 3 and 60 dh = QR 10 and 80 dh.” Choral, partner, alone.",
                      tier2="Put 3 caps (pictures) with QR 3 and 60 dh each. Add the riyals, then the dirhams.")

attach(L, {
    "prereq": [
        N("In this problem we take from QR 1.", "QR 1 is 100 dh; take 50 dh: 50 dh is left.", ["QR 1 = 100 dh.", "100 − 50 = 50."], "Frame: “50 dh is left.”",
          "Swap a QR 1 note for coins.", "Writing 5 dh. Response: “How many dirhams?”", tools=[C((1,))]),
        N("In this problem we make QR 1.", "35 and 65 make 100, so 35 dh + 65 dh = QR 1.", ["Count up from 35 to 40: 5.", "40 to 100: 60.", "65."],
          "Frame: “35 and 65 make 100.”", "Use a bead string of 100.", "Writing 75. Response: “Count up from 35.”", tools=[C((), (25, 10))]),
        N("In this problem we multiply riyals.", "3 lots of QR 2 is QR 6.", ["2, 4, 6.", "QR 6."], "Frame: “3 × QR 2 = QR 6.”", "Count out 3 groups of QR 2.",
          "Writing QR 5 (adds). Response: “3 lots of 2.”", stuck="Gate: if bonds to 100 are not secure, run the instructional assistant pre-teach first.", tools=[EQ(3, 200)]),
    ],
    "ido": [
        N("In this problem the book costs more.", "“More than” the pen: the book's bar is the pen's bar and QR 3 more, so add.",
          ["Draw the pen bar: QR 2 and 40 dh.", "Book bar: QR 2 and 40 dh and QR 3 more.", "QR 2 and 40 dh + QR 3 = QR 5 and 40 dh."], "Frame: “The book costs ___ more, so I add.”",
          "Draw 2 bars, one longer.", "Writing 60 dh (subtracts). Response: “The book costs more: is it bigger?”",
          say="“Draw the bar. What do we find?”", student="“First I need to add.”", tools=[CMP(240, 540)]),
        N("In this problem we buy 3 caps.", "Each cap costs the same: 3 equal parts, so multiply.", ["3 × QR 3 = QR 9.", "3 × 60 dh = 180 dh = QR 1 and 80 dh.", "QR 9 + QR 1 and 80 dh = QR 10 and 80 dh."],
          "Pre-teach “each”. Frame: “3 caps at QR 3 and 60 dh each.”", "Lay 3 sets of QR 3 and 60 dh in coins and notes.", "Writing QR 9 and 180 dh. Response: “180 dh is QR 1 and 80 dh.”",
          tools=[EQ(3, 360)]),
        N("In this problem we find a difference.", "Difference means how much more: count up from QR 3 and 70 dh to QR 8 and 45 dh.",
          ["+ 30 dh to QR 4.", "+ QR 4 to QR 8.", "+ 45 dh to QR 8 and 45 dh.", "QR 4 + 30 dh + 45 dh = QR 4 and 75 dh."], "Frame: “I count up ___, ___ and ___.”",
          "Count up with coins and notes.", "Writing QR 5 and 25 dh (subtracts digits: 8 − 3, 70 − 45). Response: “Count up from the smaller amount.”",
          tools=[{"k": "numberline", "from": 370, "to": 850, "step": 10, "labels": "ends", "jumps": [[370, 400, "+30 dh"], [400, 800, "+QR 4"], [800, 845, "+45 dh"]]}]),
    ],
    "wedo": [
        N("In this problem Rosie buys 3 things.", "Two steps: multiply for the 2 drinks, then add the sandwich.", ["2 × QR 1 and 50 dh = QR 3.", "QR 3 + QR 4 and 25 dh = QR 7 and 25 dh."],
          "Frame: “First I need to multiply. Then I need to add.”", "Draw the bar on the grid: 2 equal parts and 1 more part.",
          "Adding QR 1 and 50 dh + QR 4 and 25 dh only. Response: “How many drinks?”", tools=[PW("?", [150, 150, 425])]),
        N("In this problem friends share money.", "Share equally: divide the riyals into 5 equal parts, then the dirhams.", ["Riyals: 15 ÷ 5 = 3.", "Dirhams: 50 ÷ 5 = 10.", "QR 3 and 10 dh each.", "Check: 5 × QR 3 = QR 15, 5 × 10 dh = 50 dh."],
          "Pre-teach “share equally”.", "Share notes and coins into 5 piles.", "Writing QR 3 and 50 dh (shares only the riyals). Response: “Share the dirhams too.”",
          tools=[SH(1550, 5)]),
        N("In this problem we choose the calculation.", "Change is what is left after paying: subtract the price from QR 10.",
          ["Change: subtract.", "Big amount first: 1,000 dh − 675 dh.", "Count up: + 25 dh, + QR 3.", "QR 3 and 25 dh."], "Frame: “Change means subtract.”",
          "Draw a part-whole bar: QR 10, QR 6 and 75 dh and ?", "Circling a). Response: “Does Huda get more money or less?”", tools=[PW(1000, [675, "?"])]),
        N("In this problem we check Tiny's idea.", "Cheaper by means the difference: QR 7 and 95 dh − QR 4 and 50 dh.", ["Riyals: 7 − 4 = 3.", "Dirhams: 95 − 50 = 45.", "QR 3 and 45 dh: Tiny is right."],
          "Frame: “Tiny is right because ___.”", "Draw 2 bars to compare.", "Adding the prices. Response: “Cheaper: how much less?”", tools=[CMP(795, 450)]),
    ],
    "youdo": [
        N("In this problem we find a total.", "Put together: add the 2 prices.", ["Riyals: 2 + 3 = 5.", "Dirhams: 25 + 50 = 75.", "QR 5 and 75 dh."], "Frame: “The total is ___.”",
          "Use notes and coins.", "Writing QR 1 and 25 dh (subtracts). Response: “Total: all together.”", tell="“Put together: add.”", tools=[PW("?", [225, 350])]),
        N("In this problem Omar spends money.", "Take away: find the part left. Count up from QR 6 and 40 dh to QR 10.", ["+ 60 dh to QR 7.", "+ QR 3 to QR 10.", "QR 3 and 60 dh."],
          "Frame: “___ is left.”", "Draw the bar: QR 10, QR 6 and 40 dh, ?", "Writing QR 4 and 60 dh. Response: “Count up from QR 6 and 40 dh.”", tell="“Left: count up to QR 10.”", tools=[PW(1000, [640, "?"])]),
        N("In this problem we buy 4 pencils.", "Each: 4 equal parts. 4 × QR 1 and 25 dh.", ["4 × QR 1 = QR 4.", "4 × 25 dh = 100 dh = QR 1.", "QR 5."],
          "Frame: “4 × QR 1 and 25 dh = ___.”", "Use 4 sets of QR 1 and 25 dh.", "Writing QR 4 and 100 dh. Response: “100 dh is QR 1.”", tell="“Each: equal parts.”", tools=[EQ(4, 125)]),
        N("In this problem we find a difference.", "Count up from QR 8 and 20 dh to QR 15 and 50 dh.", ["+ 80 dh to QR 9.", "+ QR 6 to QR 15.", "+ 50 dh.", "QR 6 + 130 dh = QR 7 and 30 dh."],
          "Frame: “The difference is ___.”", "Use a number line.", "Writing QR 7 and 70 dh. Response: “Check: QR 8 and 20 dh + your answer.”", tell="“Difference: count up.”", tools=[CMP(1550, 820)]),
        N("In this problem we check a half.", "Half of QR 6 and 50 dh: half of QR 6 is QR 3, half of 50 dh is 25 dh: QR 3 and 25 dh.", ["Half of 6 = 3.", "Half of 50 = 25.", "QR 3 and 25 dh: false."],
          "Frame: “It is false because ___.”", "Share QR 6 and 50 dh in coins into 2 piles.", "Circling true (halves the 6 and the 5 wrong). Response: “Half of 50 dh?”",
          tell="“Halve the riyals. Halve the dirhams.”", tools=[SH(650, 2)]),
        N("In this problem we circle all that apply.", "Work out each total, then compare with QR 10.", ["2 × QR 4 and 80 dh = QR 9 and 60 dh: yes.", "QR 6 and 50 dh + QR 3 and 75 dh = QR 10 and 25 dh: no.", "3 × QR 3 and 20 dh = QR 9 and 60 dh: yes."],
          "Frame: “___ is less than QR 10.”", "Estimate first, then check.", "Circling only 1. Response: “Check every total.”", tell="“Work out each one. Then circle.”"),
        N("In this problem Ali buys 3 caps.", "Two steps: multiply (QR 10 and 80 dh), then subtract the QR 5 taken off.", ["3 × QR 3 and 60 dh = QR 10 and 80 dh.", "QR 10 and 80 dh − QR 5 = QR 5 and 80 dh."],
          "Frame: “First I need to ___. Then I need to ___.”", "Draw the bar on the grid.", "Adding the QR 5. Response: “Takes off: less to pay.”",
          tell="“Step 1: multiply. Step 2: subtract.”", reveals="Plans 2 steps.", tools=[EQ(3, 360)]),
        N("In this problem Sara buys and shares.", "Three steps: 2 × QR 4 and 75 dh = QR 9 and 50 dh; QR 15 − QR 9 and 50 dh = QR 5 and 50 dh; QR 5 and 50 dh ÷ 2 = QR 2 and 75 dh.",
          ["2 × QR 4 and 75 dh = QR 9 and 50 dh.", "QR 15 − QR 9 and 50 dh = QR 5 and 50 dh.", "Half of QR 5 and 50 dh = QR 2 and 75 dh."], "Frame: “First ___. Then ___. Last ___.”",
          "Draw each step's bar on the grid.", "Stopping at QR 5 and 50 dh. Response: “She shares it. How much each?”", tell="“3 steps. Use the grid.”",
          reveals="Chains 3 steps. Skip if overloaded.", tools=[PW(1500, [950, "?"])]),
    ],
    "exit": [
        N("In this problem we find a difference.", "QR 4 and 75 dh.", ["Count up 30 dh, QR 4, 45 dh."], "Read the question aloud.", "Read aloud.",
          "Writing QR 12 and 15 dh (adds). Note it; do not correct now.", reveals="Difference: subtract."),
        N("In this problem Rosie buys 3 things.", "QR 7 and 25 dh.", ["2 × QR 1 and 50 dh = QR 3.", "QR 3 + QR 4 and 25 dh."], "Read the question aloud.", "Read aloud.",
          "Writing QR 5 and 75 dh (one drink). Note it for tomorrow.", reveals="Plans 2 steps."),
    ],
})
keep_amounts(L)

# ---------- 27 Nov gap fix: warm-up box notes, a support card and tools on every problem (defs/_g3gap.py)
from defs._g3gap import done, S, W, wmul, wadd, wdiv, MON, NL, COL  # noqa: E402

BM = lambda **k: dict({"k": "barmodel", "unit": "dh"}, **k)


def amt(d):
    r, x = divmod(d, 100)
    return f"QR {r} and {x} dh" if x else f"QR {r}"


def add(parts, extra=None):
    t = sum(parts)
    return S(["Make each amount with play notes and coins.", "Push them together. Add the riyals, then the dirhams.", f"Swap 100 dh for QR 1 if you can. Total: {amt(t)}."],
             [f"Draw a bar model: " + " + ".join(amt(p) for p in parts) + ".", "Write each part in dirhams and add: " + " + ".join(str(p) for p in parts) + f" = {t} dh."],
             "“Add riyals to riyals and dirhams to dirhams.”", [BM(mode="partwhole", whole="?", parts=list(parts)), COL("+", parts[0], parts[1])], extra)


def diff(a, b, extra=None):
    hi, lo = max(a, b), min(a, b)
    return S([f"Make {amt(lo)} with play money.", f"Count on to {amt(hi)}: to the next riyal, then riyals, then the dirhams left.", f"The difference is {amt(hi - lo)}."],
             [f"Draw a number line in dirhams from {lo} to {hi}.", "Jump to the next 100, then 100s, then the rest. Add the jumps."], "“Count on from the smaller amount.”",
             [BM(mode="compare", bars=[{"label": "A", "value": hi}, {"label": "B", "value": lo}], diff="?"), NL(lo // 100 * 100, (hi // 100 + 1) * 100, 10, labels="ends", marks=[lo, hi])], extra)


def times(n, each, extra=None):
    t = n * each
    return S([f"Make {amt(each)} {n} times with play money.", f"Add the riyals: {n} × {each // 100} = {n * (each // 100)}. Add the dirhams: {n} × {each % 100} = {n * (each % 100)}.", f"Swap 100 dh for QR 1. Total: {amt(t)}."],
             [f"Draw {n} equal bars of {amt(each)}.", f"Write each in dirhams: {n} × {each} = {t} dh."], "“Equal groups: multiply.”", [BM(mode="equal", groups=n, each=each, total="?"), COL("x", each, n)], extra)


done(L, warm=[
    wmul(4, 9),
    wadd(345, 230, "dh"),
    W("In this box we change 1 m to centimeters.", ["A meter stick has 100 cm.", "Count in tens: 10, 20 … 100.", "1 m = 100 cm."],
      "1 meter is 100 centimeters.", "Frame: “1 m is ___ cm.”", "Hold up a meter stick. Count the cm in tens.",
      "Writing 10. Response: “Count the tens on the meter stick.”", [{"k": "convert", "pair": "m-cm", "rows": [1, 2]}],
      S(["Lay a meter stick on the floor.", "Count the cm in tens: 100."], ["Draw a bar in 10 parts of 10 cm.", "10 × 10 = 100."], "“1 meter is 100 centimeters.”", [{"k": "convert", "pair": "m-cm", "rows": [1, 2]}])),
    wdiv(36, 4),
], sup={
    "prereq": [
        S(["Swap a QR 1 note for 2 coins of 50 dh.", "Take away 1 coin: 50 dh left."], ["Draw QR 1 as a bar of 100 dh.", "Cross out 50: 50 left."], "“QR 1 is 100 dirhams.”", [MON([1], []), MON([], [50, 50])]),
        S(["Lay coins of 25 dh and 10 dh: 35 dh.", "Add coins until you reach 100 dh: 65 dh more."], ["Draw a number line from 35 to 100.", "Jump +5 to 40, +60 to 100: 65."], "“Count on to 100.”", [NL(30, 100, 5, labels="all", jumps=[[35, 40, "+5"], [40, 100, "+60"]])]),
        S(["Lay 3 groups of QR 2 in notes.", "Count: 2, 4, 6. QR 6."], ["Draw 3 bars of QR 2.", "3 × 2 = 6."], "“3 groups of QR 2.”", [BM(mode="equal", groups=3, each=200, total="?")]),
    ],
    "ido": [
        add([240, 300], "QR 3 more than the pen: add QR 3."),
        times(3, 360),
        diff(370, 845),
    ],
    "wedo": [
        add([150, 150, 425]),
        S(["Make QR 15 and 50 dh with play money.", "Share it into 5 piles: QR 3 each, then 10 dh each.", "Each friend gets QR 3 and 10 dh."], ["Draw a bar of 1,550 dh split into 5 equal parts.", "1,550 ÷ 5 = 310 dh."], "“Share the riyals, then the dirhams.”",
          [BM(mode="share", total=1550, groups=5, each="?"), COL("/", 1550, 5)]),
        S(["Make QR 10 with play money. Take away QR 6 and 75 dh.", "Count the change: QR 3 and 25 dh."], ["Draw a bar of 1,000 dh. One part is 675 dh.", "1,000 − 675 = 325 dh."], "“Change is what is left.”", [BM(mode="partwhole", whole=1000, parts=[675, "?"]), COL("-", 1000, 675)]),
        diff(795, 450, "Tiny is right: the book is QR 3 and 45 dh cheaper."),
    ],
    "youdo": [
        add([225, 350]),
        S(["Make QR 10 with play money. Take away QR 6 and 40 dh.", "Count what is left: QR 3 and 60 dh."], ["Draw a bar of 1,000 dh. One part is 640.", "1,000 − 640 = 360 dh."], "“What is left?”", [BM(mode="partwhole", whole=1000, parts=[640, "?"]), COL("-", 1000, 640)]),
        times(4, 125),
        diff(820, 1550),
        S(["Make QR 6 and 50 dh. Share it into 2 equal piles.", "QR 3 each, then 25 dh each: QR 3 and 25 dh."], ["Draw a bar of 650 dh split into 2.", "650 ÷ 2 = 325 dh: not QR 3 and 50 dh."], "“Half means 2 equal parts.”", [BM(mode="share", total=650, groups=2, each="?")]),
        S(["Work out each total with play money.", "2 × QR 4 and 80 dh = QR 9 and 60 dh. QR 6 and 50 dh + QR 3 and 75 dh = QR 10 and 25 dh. 3 × QR 3 and 20 dh = QR 9 and 60 dh."],
          ["Write each total in dirhams: 960, 1,025, 960.", "Compare each with 1,000 dh."], "“Work out each total. Then compare with QR 10.”", [BM(mode="equal", groups=2, each=480, total="?"), BM(mode="equal", groups=3, each=320, total="?")]),
        times(3, 360, "Then take away QR 5: QR 10 and 80 dh − QR 5 = QR 5 and 80 dh."),
        S(["Make QR 15. Take away 2 books of QR 4 and 75 dh: QR 9 and 50 dh.", "QR 5 and 50 dh is left. Share it into 2 piles: QR 2 and 75 dh each."], ["Draw a bar of 1,500 dh: 950 and the rest.", "1,500 − 950 = 550. 550 ÷ 2 = 275."], "“3 steps: books, what is left, share.”",
          [BM(mode="partwhole", whole=1500, parts=[950, "?"]), BM(mode="share", total=550, groups=2, each="?")]),
    ],
    "exit": [diff(370, 845), add([150, 150, 425])],
})

# ---------- best tools (G3 best-tools wave, 27 Nov; handoff/team/BESTTOOLS.md) ----------
# Each problem's 2-3 best tools, best first, pre-loaded with its own numbers (rank 1 = the model that shows the
# problem's structure; planned tools show as coming soon, at least one built tool in every row), then the Visual /
# concrete support card's (concrete_tool, visual_tool). Called last, after any no_slash / post-processing.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "array", "rows": 4, "cols": 9, "showTotal": True}, {"k": "countingstick", "step": 9, "ask": [4]}, {"k": "multchart", "col": 9, "hit": [4, 9]}],
        [{"k": "base10", "a": 345, "b": 230, "op": "+", "cols": ["H", "T", "O"]}, {"k": "column", "op": "+", "a": 345, "b": 230, "mode": "steps"}, {"k": "pvchart", "digits": 575}],
        [{"k": "convert", "pair": "m-cm", "rows": [1, 2]}, {"k": "doublenumberline", "top": {"from": 0, "to": 3, "step": 1, "label": "m"}, "bottom": {"from": 0, "to": 300, "step": 100, "label": "cm"}}],
        [{"k": "barmodel", "mode": "group", "total": 36, "groups": 4, "each": 9}, {"k": "array", "rows": 9, "cols": 4, "showTotal": True}, {"k": "multchart", "col": 4, "hit": [9, 4]}],
    ],
    "prereq": [
        [{"k": "coins", "bills": [1], "coins": [], "grade": 3}, {"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": "ends", "jumps": [[0, 50, "+50"], [50, 100, "+50"]], "label": "dh"}, {"k": "doublenumberline", "top": {"from": 0, "to": 2, "step": 1, "label": "QR"}, "bottom": {"from": 0, "to": 200, "step": 100, "label": "dh"}, "pairs": [[1, "?"]], "answers": [100]}],
        [{"k": "coins", "bills": [], "coins": [25, 10], "grade": 3}, {"k": "numberline", "from": 0, "to": 35, "step": 5, "labels": "ends", "jumps": [[0, 25, "+25"], [25, 35, "+10"]], "label": "dh"}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [35, 65], "answer": 100}],
        [{"k": "barmodel", "mode": "equal", "groups": 3, "each": 200, "total": "?", "unit": "dh"}, {"k": "equalgroups", "groups": 3, "each": 200, "total": "?"}],
    ],
    "ido": [
        [{"k": "barmodel", "mode": "compare", "bars": [{"label": "A", "value": 240}, {"label": "B", "value": 540}], "diff": "?", "unit": "dh"}, {"k": "barbuilder", "story": "A pen costs QR 2 and 40 dh. A book costs QR 3 more than the pen. How much is the book?", "target": {"mode": "compare", "bars": [{"label": "A", "value": 240}, {"label": "B", "value": 540}], "diff": "?", "unit": "dh"}}, {"k": "column", "op": "+", "a": 240, "b": 300, "mode": "steps"}],
        [{"k": "barmodel", "mode": "equal", "groups": 3, "each": 360, "total": "?", "unit": "dh"}, {"k": "barbuilder", "story": "Caps cost QR 3 and 60 dh each. Find the cost of 3 caps.", "target": {"mode": "equal", "groups": 3, "each": 360, "total": "?", "unit": "dh"}}, {"k": "column", "op": "x", "a": 360, "b": 3, "mode": "steps"}],
        [{"k": "numberline", "from": 370, "to": 850, "step": 10, "labels": "ends", "jumps": [[370, 400, "+30 dh"], [400, 800, "+QR 4"], [800, 845, "+45 dh"]]}, {"k": "coins", "bills": [5, 1, 1, 1], "coins": [25, 10, 10], "grade": 3}, {"k": "barmodel", "unit": "dh", "mode": "compare", "bars": [{"label": "A", "value": 845}, {"label": "B", "value": 370}], "diff": "?"}],
    ],
    "wedo": [
        [{"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [150, 150, 425], "unit": "dh"}, {"k": "barbuilder", "story": "Rosie buys 2 drinks for QR 1 and 50 dh each and a sandwich for QR 4 and 25 dh. How much does she spend?", "target": {"mode": "partwhole", "whole": "?", "parts": [150, 150, 425], "unit": "dh"}}, {"k": "column", "op": "+", "a": 150, "b": 150, "mode": "steps"}],
        [{"k": "barmodel", "mode": "share", "total": 1550, "groups": 5, "each": "?", "unit": "dh"}, {"k": "barbuilder", "story": "5 friends share QR 15 and 50 dh equally. How much does each friend get?", "target": {"mode": "share", "total": 1550, "groups": 5, "each": "?", "unit": "dh"}}, {"k": "column", "op": "÷", "a": 1550, "b": 5, "mode": "steps"}],
        [{"k": "barmodel", "mode": "partwhole", "whole": 1000, "parts": [675, "?"], "unit": "dh"}, {"k": "barbuilder", "story": "Huda has QR 10. She buys a bag for QR 6 and 75 dh. Which calculation finds her change? Circle it.", "target": {"mode": "partwhole", "whole": 1000, "parts": [675, "?"], "unit": "dh"}}, {"k": "numberline", "from": 0, "to": 1000, "step": 50, "labels": "ends", "jumps": [[0, 675, "+675"], [675, 1000, "+325"]], "label": "dh"}],
        [{"k": "barmodel", "mode": "compare", "bars": [{"label": "A", "value": 795}, {"label": "B", "value": 450}], "diff": "?", "unit": "dh"}, {"k": "column", "op": "-", "a": 795, "b": 450, "mode": "steps"}, {"k": "estimateline", "from": 400, "to": 800, "half": True, "ticks": "none", "n": 450}],
    ],
    "youdo": [
        [{"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [225, 350], "unit": "dh"}, {"k": "barbuilder", "story": "A juice costs QR 2 and 25 dh. A bag costs QR 3 and 50 dh. Find the total.", "target": {"mode": "partwhole", "whole": "?", "parts": [225, 350], "unit": "dh"}}, {"k": "numberline", "from": 0, "to": 600, "step": 50, "labels": "ends", "jumps": [[0, 225, "+225"], [225, 575, "+350"]], "label": "dh"}],
        [{"k": "barmodel", "mode": "partwhole", "whole": 1000, "parts": [640, "?"], "unit": "dh"}, {"k": "numberline", "from": 0, "to": 1000, "step": 50, "labels": "ends", "jumps": [[0, 640, "+640"], [640, 1000, "+360"]], "label": "dh"}, {"k": "column", "op": "-", "a": 1000, "b": 640, "mode": "steps"}],
        [{"k": "barmodel", "mode": "equal", "groups": 4, "each": 125, "total": "?", "unit": "dh"}, {"k": "barbuilder", "story": "Pencils cost QR 1 and 25 dh each. Find the cost of 4 pencils.", "target": {"mode": "equal", "groups": 4, "each": 125, "total": "?", "unit": "dh"}}, {"k": "column", "op": "x", "a": 125, "b": 4, "mode": "steps"}],
        [{"k": "barmodel", "mode": "compare", "bars": [{"label": "A", "value": 1550}, {"label": "B", "value": 820}], "diff": "?", "unit": "dh"}, {"k": "column", "op": "-", "a": 1550, "b": 820, "mode": "steps"}, {"k": "estimateline", "from": 800, "to": 1600, "half": True, "ticks": "none", "n": 820}],
        [{"k": "barmodel", "mode": "share", "total": 650, "groups": 2, "each": "?", "unit": "dh"}, {"k": "equalgroups", "groups": 2, "each": "?", "total": 650, "answer": 325}],
        [{"k": "barmodel", "unit": "dh", "mode": "equal", "groups": 2, "each": 480, "total": "?"}, {"k": "barbuilder", "story": "Circle all the totals that are less than QR 10.", "target": {"unit": "dh", "mode": "equal", "groups": 2, "each": 480, "total": "?"}}, {"k": "equalgroups", "groups": 2, "each": 480, "total": "?"}],
        [{"k": "barmodel", "mode": "equal", "groups": 3, "each": 360, "total": "?", "unit": "dh"}, {"k": "barbuilder", "story": "Caps cost QR 3 and 60 dh each. Ali buys 3 caps. The shop takes QR 5 off the total. How much does Ali pay?", "target": {"mode": "equal", "groups": 3, "each": 360, "total": "?", "unit": "dh"}}, {"k": "column", "op": "x", "a": 360, "b": 3, "mode": "steps"}],
        [{"k": "barmodel", "mode": "partwhole", "whole": 1500, "parts": [950, "?"], "unit": "dh"}, {"k": "barbuilder", "story": "Sara has QR 15. She buys 2 books for QR 4 and 75 dh each. She shares the money left equally with her brother. How much does each get?", "target": {"mode": "partwhole", "whole": 1500, "parts": [950, "?"], "unit": "dh"}}, {"k": "numberline", "from": 0, "to": 1500, "step": 100, "labels": "ends", "jumps": [[0, 950, "+950"], [950, 1500, "+550"]], "label": "dh"}],
    ],
    "exit": [
        [{"k": "barmodel", "unit": "dh", "mode": "compare", "bars": [{"label": "A", "value": 845}, {"label": "B", "value": 370}], "diff": "?"}, {"k": "column", "op": "-", "a": 845, "b": 370, "mode": "steps"}, {"k": "estimateline", "from": 300, "to": 900, "half": True, "ticks": "none", "n": 370}],
        [{"k": "barmodel", "unit": "dh", "mode": "partwhole", "whole": "?", "parts": [150, 150, 425]}, {"k": "barbuilder", "story": "Rosie buys 2 drinks for QR 1 and 50 dh each and a sandwich for QR 4 and 25 dh. How much does she spend?", "target": {"unit": "dh", "mode": "partwhole", "whole": "?", "parts": [150, 150, 425]}}, {"k": "column", "op": "+", "a": 150, "b": 150, "mode": "steps"}],
    ],
})
set_support_tools(L, {
    "warm": [
        ({"k": "array", "rows": 4, "cols": 9, "showTotal": True}, {"k": "array", "rows": 4, "cols": 9, "showTotal": True}),
        ({"k": "base10", "a": 345, "b": 230, "op": "+", "cols": ["H", "T", "O"]}, {"k": "pvchart", "digits": 575}),
        ({"k": "convert", "pair": "m-cm", "rows": [1, 2]}, {"k": "doublenumberline", "top": {"from": 0, "to": 3, "step": 1, "label": "m"}, "bottom": {"from": 0, "to": 300, "step": 100, "label": "cm"}}),
        ({"k": "equalgroups", "groups": 4, "each": 9, "total": 36}, {"k": "equalgroups", "groups": 4, "each": 9, "total": 36}),
    ],
    "prereq": [
        ({"k": "coins", "bills": [1], "coins": [], "grade": 3}, {"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": "ends", "jumps": [[0, 50, "+50"], [50, 100, "+50"]], "label": "dh"}),
        ({"k": "coins", "bills": [], "coins": [25, 10], "grade": 3}, {"k": "numberline", "from": 30, "to": 100, "step": 5, "labels": "all", "jumps": [[35, 40, "+5"], [40, 100, "+60"]]}),
        ({"k": "equalgroups", "groups": 3, "each": 200, "total": "?"}, {"k": "barmodel", "mode": "equal", "groups": 3, "each": 200, "total": "?", "unit": "dh"}),
    ],
    "ido": [
        ({"k": "barmodel", "unit": "dh", "mode": "partwhole", "whole": "?", "parts": [240, 300]}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "A", "value": 240}, {"label": "B", "value": 540}], "diff": "?", "unit": "dh"}),
        ({"k": "barmodel", "unit": "dh", "mode": "equal", "groups": 3, "each": 360, "total": "?"}, {"k": "barmodel", "mode": "equal", "groups": 3, "each": 360, "total": "?", "unit": "dh"}),
        ({"k": "coins", "bills": [5, 1, 1, 1], "coins": [25, 10, 10], "grade": 3}, {"k": "numberline", "from": 370, "to": 850, "step": 10, "labels": "ends", "jumps": [[370, 400, "+30 dh"], [400, 800, "+QR 4"], [800, 845, "+45 dh"]]}),
    ],
    "wedo": [
        ({"k": "barmodel", "unit": "dh", "mode": "partwhole", "whole": "?", "parts": [150, 150, 425]}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [150, 150, 425], "unit": "dh"}),
        ({"k": "equalgroups", "groups": 5, "each": "?", "total": 1550, "answer": 310}, {"k": "barmodel", "mode": "share", "total": 1550, "groups": 5, "each": "?", "unit": "dh"}),
        ({"k": "barmodel", "unit": "dh", "mode": "partwhole", "whole": 1000, "parts": [675, "?"]}, {"k": "barmodel", "mode": "partwhole", "whole": 1000, "parts": [675, "?"], "unit": "dh"}),
        ({"k": "barmodel", "unit": "dh", "mode": "compare", "bars": [{"label": "A", "value": 795}, {"label": "B", "value": 450}], "diff": "?"}, {"k": "numberline", "from": 400, "to": 800, "step": 10, "labels": "ends", "marks": [450, 795]}),
    ],
    "youdo": [
        ({"k": "barmodel", "unit": "dh", "mode": "partwhole", "whole": "?", "parts": [225, 350]}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [225, 350], "unit": "dh"}),
        ({"k": "barmodel", "unit": "dh", "mode": "partwhole", "whole": 1000, "parts": [640, "?"]}, {"k": "barmodel", "mode": "partwhole", "whole": 1000, "parts": [640, "?"], "unit": "dh"}),
        ({"k": "barmodel", "unit": "dh", "mode": "equal", "groups": 4, "each": 125, "total": "?"}, {"k": "barmodel", "mode": "equal", "groups": 4, "each": 125, "total": "?", "unit": "dh"}),
        ({"k": "barmodel", "unit": "dh", "mode": "compare", "bars": [{"label": "A", "value": 1550}, {"label": "B", "value": 820}], "diff": "?"}, {"k": "numberline", "from": 800, "to": 1600, "step": 10, "labels": "ends", "marks": [820, 1550]}),
        ({"k": "equalgroups", "groups": 2, "each": "?", "total": 650, "answer": 325}, {"k": "barmodel", "mode": "share", "total": 650, "groups": 2, "each": "?", "unit": "dh"}),
        ({"k": "barmodel", "unit": "dh", "mode": "equal", "groups": 2, "each": 480, "total": "?"}, {"k": "barbuilder", "story": "Circle all the totals that are less than QR 10.", "target": {"unit": "dh", "mode": "equal", "groups": 2, "each": 480, "total": "?"}}),
        ({"k": "barmodel", "unit": "dh", "mode": "equal", "groups": 3, "each": 360, "total": "?"}, {"k": "barmodel", "mode": "equal", "groups": 3, "each": 360, "total": "?", "unit": "dh"}),
        ({"k": "equalgroups", "groups": 2, "each": "?", "total": 550, "answer": 275}, {"k": "barmodel", "mode": "partwhole", "whole": 1500, "parts": [950, "?"], "unit": "dh"}),
    ],
    "exit": [
        ({"k": "barmodel", "unit": "dh", "mode": "compare", "bars": [{"label": "A", "value": 845}, {"label": "B", "value": 370}], "diff": "?"}, {"k": "numberline", "from": 300, "to": 900, "step": 10, "labels": "ends", "marks": [370, 845]}),
        ({"k": "barmodel", "unit": "dh", "mode": "partwhole", "whole": "?", "parts": [150, 150, 425]}, {"k": "barmodel", "unit": "dh", "mode": "partwhole", "whole": "?", "parts": [150, 150, 425]}),
    ],
})

# ---------- L3 word problems (Tim, 11 Dec): Read, Circle, Draw, Write, Solve, the same routine as G2. Riyals and
# dirhams are worked one after the other; change is a missing part (M12: the inverse in columns, then add back) ----------
import defs._wordprob as WP  # noqa: E402
_g = "g3"
_R = lambda c, *xs: dict(steps=WP.R(_g, c, *xs))
_diff = lambda a, b, c1, c2, ans: _R(f"{a} and {b}", "Draw a Compare bar.", f"Count on from {a} to {c1}.",
                                     f"Then count on to {b}: {c2}.", f"Solve: {ans}.", "Why? Point to the gap.")
WP.rcdws(L, {}, {
    ("ido", 0): _R("QR 2 and 40 dh, and QR 3 more", "Draw a Compare bar.", "Riyals: 2 + 3 = 5.", "The dirhams stay: 40 dh.",
                   "Solve: QR 5 and 40 dh.", "Why? Point to the longer bar."),
    ("ido", 1): _R("QR 3 and 60 dh, and 3 caps", "Draw an Equal groups bar.", "Riyals: 3 × 3 = 9.",
                   "Dirhams: 3 × 60 = 180 = QR 1 and 80 dh.", "Solve: QR 10 and 80 dh.", "Why? Point to one group."),
    ("ido", 2): _diff("QR 3 and 70 dh", "QR 8 and 45 dh", "QR 4", "30 dh and QR 4 and 45 dh", "QR 4 and 75 dh"),
    ("wedo", 0): _R("2 drinks, QR 1 and 50 dh, and QR 4 and 25 dh", "Draw an Equal groups bar.", "Step 1: 2 × QR 1 and 50 dh = QR 3.",
                    "Draw a Put together bar.", "Step 2: QR 3 + QR 4 and 25 dh.", "Solve: QR 7 and 25 dh.", "Why? Point to the whole."),
    ("wedo", 1): _R("5 and QR 15 and 50 dh", "Draw an Equal groups bar.", "Riyals: 15 ÷ 5 = 3.", "Dirhams: 50 ÷ 5 = 10.",
                    "Solve: QR 3 and 10 dh.", "Why? Point to one group."),
    ("wedo", 2): _R("QR 10 and QR 6 and 75 dh", "QR 10 is 1,000 dh.", "Draw a Take away bar.", "Write 675 + ? = 1,000.",
                    "Solve: use the inverse, ? = 1,000 − 675.", "Circle b: 1,000 dh − 675 dh.", "Check: add back, 675 + 325 = 1,000.",
                    WP.UNDO),
    ("wedo", 3): _R("QR 7 and 95 dh, and QR 4 and 50 dh", "Draw a Compare bar.", "Riyals: 7 − 4 = 3.", "Dirhams: 95 − 50 = 45.",
                    "Solve: QR 3 and 45 dh. Tiny is right.", "Why? Point to the gap."),
    ("youdo", 0): _R("QR 2 and 25 dh, and QR 3 and 50 dh", "Draw a Put together bar.", "Riyals: 2 + 3 = 5.", "Dirhams: 25 + 50 = 75.",
                     "Solve: QR 5 and 75 dh.", "Why? Point to the whole."),
    ("youdo", 1): _R("QR 10 and QR 6 and 40 dh", "QR 10 is 1,000 dh.", "Draw a Take away bar.", "Write 640 + ? = 1,000.",
                     "Solve: use the inverse, ? = 1,000 − 640.", "Subtract in columns: 1,000 − 640 = 360.",
                     "Check: add back, 640 + 360 = 1,000.", WP.UNDO),
    ("youdo", 2): _R("QR 1 and 25 dh, and 4 pencils", "Draw an Equal groups bar.", "Riyals: 4 × 1 = 4.", "Dirhams: 4 × 25 = 100 = QR 1.",
                     "Solve: QR 5.", "Why? Point to one group."),
    ("youdo", 3): _diff("QR 8 and 20 dh", "QR 15 and 50 dh", "QR 9", "80 dh and QR 6 and 50 dh", "QR 7 and 30 dh"),
    ("youdo", 4): _R("QR 6 and 50 dh, and half", "Draw a Times as many bar.", "Riyals: 6 ÷ 2 = 3.", "Dirhams: 50 ÷ 2 = 25.",
                     "Solve: QR 3 and 25 dh. Ali is wrong.", "Why? Point to one bar."),
    ("youdo", 6): dict(steps=WP.two(_g, "3 caps, QR 3 and 60 dh, and QR 5", "Equal groups", "3 × QR 3 and 60 dh = QR 10 and 80 dh",
                                    "Take away", "QR 10 and 80 dh − QR 5 = QR 5 and 80 dh", "Point to QR 10 and 80 dh in both bars.")),
    ("youdo", 7): _R("QR 15, 2 books and QR 4 and 75 dh", "Draw an Equal groups bar.", "Step 1: 2 × QR 4 and 75 dh = QR 9 and 50 dh.",
                     "Draw a Take away bar.", "Step 2: QR 15 − QR 9 and 50 dh = QR 5 and 50 dh.", "Draw an Equal groups bar.",
                     "Step 3: QR 5 and 50 dh ÷ 2 = QR 2 and 75 dh.", "Why? Point to one share."),
    ("exit", 0): _diff("QR 3 and 70 dh", "QR 8 and 45 dh", "QR 4", "30 dh and QR 4 and 45 dh", "QR 4 and 75 dh"),
    ("exit", 1): _R("2 drinks, QR 1 and 50 dh, and QR 4 and 25 dh", "Draw an Equal groups bar.", "Step 1: 2 × QR 1 and 50 dh = QR 3.",
                    "Draw a Put together bar.", "Step 2: QR 3 + QR 4 and 25 dh.", "Solve: QR 7 and 25 dh.", "Why? Point to the whole."),
})
WP.learn(L, _g, "Read, Circle, Draw, Write, Solve.<br>" + L["intro"]["rule"])
WP.vpics(L)
