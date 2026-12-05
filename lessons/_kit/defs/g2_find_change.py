"""Grade 2 · Find change (site title "Find change (US: dollars & cents)").
Sources: WRM Y3 Summer Block 2 (Money) Step 5 teaching slides, worksheet, answers, true or false, TA pre-teach and its
Guide D teaching guide (Curriculum Hub). Money is Qatari, not US (Tim, 24 Nov): plain riyal (QR) notes and dirham coins,
amounts written "QR 2 and 40 dh" (100 dh = QR 1). Change is found by counting up from the price to the money paid.
Pictures redrawn: items with price tags, notes, a breakfast menu. CCSS test formats added: column subtraction,
3-option multiple choice, true or false, "Explain". Year build yb19 (24 Nov)."""
from lessons import lines
from defs._yb19 import (gd, N, attach, finish_warm, guide, vis, big, fr, frs, pick, wq, Wm, calc, TF, choices,
                        shop, menu, keep_amounts, QD2, QDV, money_svg, notes_svg, col_sum, QD)

NOTE = lambda *v: notes_svg(list(v), w=96, h=50)

WARM4 = [
    calc("100 − 40 =", "60", "Subtraction", "fluency"),
    Wm(big("50 + {B} = 100"), "50", "50 + ___ = 100", "Number bonds", "last month"),
    Wm(wq("Write &lt;, &gt; or =.", None, "512 {B} 521"), "<", "512 ___ 521", "Place value", "last week"),
    Wm(big("5 × 10 = {B}"), "50", "5 × 10 = ___", "Multiplication", "last term"),
]

L = dict(
    id="G2_Find_change", warm_h=30, check_h=46,
    tools=["coins", "numberline", "barmodel", "column"],
    grade="Grade 2",
    title="Find change (riyals and dirhams)",
    slug="g2-find-change-us-dollars-cents",  # old title "Find change (US: dollars & cents)": the slug keeps the live URL
    ican="I can find change by counting up.",
    ccss="1.OA.A.1, 2.MD.C.8",
    wrm="WRM Year 3 · Summer Block 2 · Step 5",
    prereq=[
        dict(q=big("100 − 65 = {B}"), a="35", slide="100 − 65 = ___", calc=True),
        dict(q=big("QR 10 − QR 4 = QR {B}"), a="QR 6", slide="QR 10 − QR 4 = QR ___"),
        dict(q=wq("How much money?", money_svg(coins=[50, 25, 10, 5]), "{B} dh"), a="90 dh", slide="How much money? 50 dh, 25 dh, 10 dh, 5 dh"),
    ],
    intro=dict(
        vocab=[("change", "money you get back"), ("cost", "the price"), ("difference", "how much more")],
        svg=shop([("bag", "QR 6")], s=70),
        rule="Change = money you pay − the cost. Count up from the cost: QR 6 to QR 10 is QR 4.",
        stem="It costs ___. I pay ___. My change is ___.",
    ),
    ido=[
        dict(prompt="A bag costs QR 6. Amir pays with a QR 10 note. How much change does he get?",
             work=fr("QR 10 − QR 6 = QR {B}"), multistep=False, a="QR 4",
             notes="Change is the difference between what we pay and the cost. Count up from 6 to 10: 7, 8, 9, 10. QR 4."),
        dict(prompt="A hot chocolate costs QR 2 and 60 dh. Hamad pays with a QR 5 note. How much change?",
             work=QD2, a="40 dh, QR 2. Change: QR 2 and 40 dh.",
             multistep=False, notes="Count up in 2 jumps. 60 dh to 100 dh (QR 3) is 40 dh. QR 3 to QR 5 is QR 2. Change: QR 2 and 40 dh."),
    ],
    wedo=[
        dict(prompt="An ice cream costs QR 2. You pay with a QR 10 note. How much change?", svg=shop([("icecream", "QR 2")], s=60),
             work=fr("QR 10 − QR 2 = QR {B}"), multistep=False, a="QR 8", notes="Count up from 2 to 10: 8."),
        dict(prompt="A teddy costs QR 8 and 50 dh. You pay with QR 10. How much change?", svg=shop([("bear", "QR 8 and 50 dh")], s=60),
             work=QD2, multistep=False, a="QR 1 and 50 dh", notes="50 dh to QR 9 is 50 dh. QR 9 to QR 10 is QR 1. QR 1 and 50 dh."),
        dict(prompt="Crayons cost QR 5 and 25 dh. Noor pays QR 6. She gets 75 dh change. True or false? Explain.",
             work=TF + lines(1), multistep=False, a="True. QR 5 and 25 dh + 75 dh = QR 6.", notes="Count up from 25 dh to 100 dh: 75 dh. That makes QR 6. True."),
        dict(prompt="Dana pays with a QR 5 note. She gets QR 3 and 40 dh change. How much does the juice cost?",
             work=QD2, a="QR 1 and 60 dh", multistep=False,
             notes="Cost = what she paid − the change. Count up from QR 3 and 40 dh to QR 5: 60 dh and QR 1. The juice costs QR 1 and 60 dh."),
    ],
    youdo=[
        dict(stars=1, prompt="A ball costs QR 4. You pay with a QR 10 note. How much change?", svg=shop([("ball", "QR 4")], s=60),
             work=fr("QR 10 − QR 4 = QR {B}"), multistep=False, a="QR 6"),
        dict(stars=1, prompt="A pen costs 70 dh. You pay with QR 1. How much change?", work=fr("100 dh − 70 dh = {B} dh"), multistep=False, a="30 dh"),
        dict(stars=1, prompt="A drink costs 35 dh. You pay 100 dh. Subtract in columns to find the change.", svg=col_sum(100, 35, "−"), a="65 dh"),
        dict(stars=2, prompt="A teddy costs QR 8 and 75 dh. You pay with QR 10. How much change?", svg=shop([("bear", "QR 8 and 75 dh")], s=60),
             work=QD2, multistep=False, a="QR 1 and 25 dh"),
        dict(stars=2, prompt="A book costs QR 3 and 60 dh. You pay QR 5. Circle the change.",
             work=choices(["QR 1 and 40 dh", "QR 2 and 40 dh", "QR 2 and 60 dh"]), multistep=False, a="QR 1 and 40 dh"),
        dict(stars=2, prompt="A cake costs QR 2 and 50 dh. Mona pays QR 5. True or false? Her change is QR 2 and 50 dh.", work=TF, multistep=False, a="True"),
        dict(stars=3, prompt="Ms Noor has QR 9. She buys 1 breakfast. She gets QR 4 and 25 dh change. Which breakfast does she buy?",
             svg=menu([("Waffles", "QR 4 and 75 dh"), ("Omelet", "QR 5 and 75 dh")], w=340), work=fr("She buys the " + pick("waffles", "omelet") + "."),
             a="Waffles (QR 9 − QR 4 and 25 dh = QR 4 and 75 dh)", multistep=False),
        dict(stars=3, prompt="A train ticket costs QR 3 and 60 dh. A bus ticket costs QR 2 and 85 dh. Mr Khan buys both. He pays with a QR 10 note. How much change?",
             work=fr("Total:") + QD2 + fr("Change:") + QD2, a="Total QR 6 and 45 dh. Change QR 3 and 55 dh.", multistep=True),
    ],
    exit=[
        dict(wide=True, prompt="A cap costs QR 6. You pay QR 10. How much change?", work=fr("QR 10 − QR 6 = QR {B}"), multistep=False, a="QR 4"),
        dict(wide=True, prompt="A pencil costs QR 1 and 30 dh. You pay QR 5. How much change?", work=QD2, multistep=False, a="QR 3 and 70 dh"),
    ],
)
L["student_intro"] = "In this lesson we will find change. We count up from the cost to the money we pay."
finish_warm(L, WARM4, "Count back in 10s from 100; use a bead string to 100; compare with counters; count in 10s.")

L["guide_src"] = "Guide D · WRM Y3 · Summer · Block 2 · Step 5 · Find change"
L["guide_url"] = "https://drive.google.com/file/d/1X97sWveqXqlm50WBwQ27pFcx1TbUL1hP/view"
L["guide"] = guide(
    one="Change is the difference between the money we pay and the cost, so we count up from the cost: “It costs ___. I pay ___. My change is ___.”",
    dnm="count up to the next whole riyal first (60 dh to 100 dh), then count the riyals. 100 dh = QR 1.",
    model="A number line from the cost to the money paid, with a jump to the next riyal and a jump in riyals; plain notes and coins.",
    avoid="Subtracting riyals and dirhams the wrong way (QR 5 − QR 2 and 60 dh = QR 3 and 60 dh). Decimal points (Grade 3).",
    strands=["subtraction (fluency)", "number bonds (last month)", "place value (last week)", "multiplication (last term)"],
    checks=["100 − 65 = 35.", "QR 10 − QR 4 = QR 6.", "50 dh, 25 dh, 10 dh, 5 dh = 90 dh."],
    gate="if a student cannot find bonds to 100 in 5s and 10s, stop: run the instructional assistant pre-teach (count up to 100 dh with coins).",
    vocab=[("change", "money you get back"), ("cost", "the price"), ("difference", "how much more")],
    words=["“What does it cost? What do you pay?”", "“Count up to the next riyal.”", "“Now count the riyals.”", "“What is the change?”"],
    routine="Say the cost and the money paid, count up to the next riyal, count up in riyals, add the jumps.",
    route=["Whole riyals: QR 6 to QR 10 is QR 4.", "With dirhams: QR 2 and 60 dh.", "Jump to QR 3: 40 dh.", "Jump to QR 5: QR 2.",
           "Add the jumps: QR 2 and 40 dh."],
    ido_watch=["<b>Writes QR 3 and 60 dh:</b> “Count up from 60 dh to 100 dh.”", "<b>Adds the cost and the money:</b> “Change: count up from the cost.”"],
    talk="Partner A says the cost and the money paid. Partner B counts up with coins. Swap.",
    wedo_watch=["<b>Finding the cost: adds the change to QR 5:</b> “Cost = paid − change.”", "<b>Says false without checking:</b> “Count up first.”"],
    stuck="Use real plain coins: lay the price, then add coins until it makes the money paid. Those coins are the change.",
    indep="Check every student's first ★ problem within 2 minutes. Keep notes, coins and number lines on the tables. Read each question aloud.",
    skip="Protect: change from whole riyals and from QR 10 with dirhams. Leave the ★★★ two tickets and the menu until counting up is secure.",
    exits=["QR 4: change in whole riyals.", "QR 3 and 70 dh: counts up through the next riyal."],
    show="Show QR 2 and 60 dh paid with QR 5. “Is the change QR 3 and 60 dh? How do you know?” (Count up: 40 dh, then QR 2.)",
    stems="“It costs ___. I pay ___.” “I count up to ___.” “My change is ___.”",
    support="Plain QR notes, dirham coins, number lines and 100 dh bead strings on the tables.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: change, cost, difference.",
                      point="Change is the difference between what we pay and what it costs. We find it by counting up from the cost.",
                      ell="Act it out: “buy” a bag for QR 6 with a QR 10 note; hand back QR 4: “change”. Students echo each word.",
                      student="“It costs QR 6. I pay QR 10. My change is QR 4.” Choral, partner, alone.",
                      tier2="Role-play the shop with real plain notes and coins. Count the change into the hand: 7, 8, 9, 10.")

C = lambda bills=(), coins=(), **k: {"k": "coins", "bills": list(bills), "coins": list(coins), **k}
NL = lambda a, b, j, step=1: {"k": "numberline", "from": a, "to": b, "step": step, "labels": "all", "jumps": j}
attach(L, {
    "prereq": [
        N("In this problem we find a bond to 100.", "Count up from 65: 5 to 70, 30 to 100: 35.", ["65 to 70: 5.", "70 to 100: 30.", "35."], "Frame: “65 and 35 make 100.”",
          "Use a bead string.", "Writing 45. Response: “Count up again.”", tools=[NL(60, 100, [[65, 70, "+5"], [70, 100, "+30"]], 5)]),
        N("In this problem we subtract riyals.", "10 take 4 is 6.", ["Start at 4.", "Count up to 10.", "QR 6."], "Frame: “QR 10 − QR 4 = QR 6.”",
          "Count up on fingers.", "Writing QR 14. Response: “Take away.”", tools=[NL(0, 10, [[4, 10, "+6"]])]),
        N("In this problem we count coins.", "Count from the biggest coin: 50, 75, 85, 90.", ["Start with 50.", "Add 25: 75.", "Add 10: 85.", "Add 5: 90."], "Frame: “There are 90 dirhams.”",
          "Touch each coin and say its value.", "Writing 4 (counting coins). Response: “What is each coin worth?”", stuck="Gate: if bonds to 100 are not secure, run the instructional assistant pre-teach first.",
          tools=[C((), (50, 25, 10, 5))]),
    ],
    "ido": [
        N("In this problem Amir buys a bag.", "Change is the difference between QR 10 and QR 6: QR 4.", ["Cost: QR 6.", "Paid: QR 10.", "Count up: 7, 8, 9, 10.", "Change QR 4."],
          "Act it out with a note.", "Count the change into a hand.", "Writing QR 16. Response: “Do we get more or less back?”",
          say="“It costs QR 6. I pay QR 10. My change is QR 4.”", student="“My change is QR 4.”", tools=[C((10,), price=600), NL(0, 10, [[6, 10, "+4"]])]),
        N("In this problem the cost has dirhams.", "Count up to the next riyal, then in riyals: 40 dh and QR 2.", ["QR 2 and 60 dh to QR 3: 40 dh.", "QR 3 to QR 5: QR 2.", "Change: QR 2 and 40 dh."],
          "Frame: “I count up to QR 3. Then to QR 5.”", "Lay coins on top of 60 dh until 100 dh.", "Writing QR 3 and 60 dh. Response: “Count up from 60 dh.”",
          student="“My change is QR 2 and 40 dh.”", tools=[C((5,), price=260), NL(200, 500, [[260, 300, "+40 dh"], [300, 500, "+QR 2"]], 20)]),
    ],
    "wedo": [
        N("In this problem we find change from QR 10.", "Count up 2 to 10: QR 8.", ["Cost QR 2.", "Count up to 10.", "QR 8."], "Partner A shopkeeper, B buyer.",
          "Count the change into a hand.", "Writing QR 12. Response: “Count up.”", tools=[NL(0, 10, [[2, 10, "+8"]])]),
        N("In this problem the cost is QR 8 and 50 dh.", "50 dh to QR 9, then QR 1 to QR 10: QR 1 and 50 dh.", ["To QR 9: 50 dh.", "To QR 10: QR 1.", "QR 1 and 50 dh."],
          "Frame: “My change is QR 1 and 50 dh.”", "Use 50 dh coins.", "Writing QR 2 and 50 dh. Response: “QR 9 to QR 10 is 1.”", tools=[C((10,), price=850)]),
        N("In this problem we check change.", "25 dh + 75 dh = 100 dh, so QR 5 and 25 dh + 75 dh = QR 6: true.", ["Count up from 25 dh to 100 dh: 75 dh.", "That makes QR 6.", "True."],
          "Frame: “It is true because ___.”", "Lay the coins and count up.", "Saying false (75 is big). Response: “Count up and check.”", tools=[C((5, 1), (75,))]),
        N("In this problem we find the cost.", "Cost = money paid − change. Count up from QR 3 and 40 dh to QR 5.", ["To QR 4: 60 dh.", "To QR 5: QR 1.", "Cost: QR 1 and 60 dh."],
          "Pre-teach “cost”. Frame: “The juice costs ___.”", "Draw a bar: QR 5 is the whole, change is one part.", "Adding: QR 8 and 40 dh. Response: “Did she pay more or less than QR 5?”",
          tools=[{"k": "barmodel", "mode": "partwhole", "whole": "QR 5", "parts": ["?", "QR 3 and 40 dh"]}]),
    ],
    "youdo": [
        N("In this problem we find change from QR 10.", "Count up 4 to 10: QR 6.", ["Cost QR 4.", "Count up to 10.", "QR 6."], "Frame: “My change is QR 6.”",
          "Count on fingers.", "Writing QR 14. Response: “Count up.”", tell="“Count up from the cost.”", tools=[NL(0, 10, [[4, 10, "+6"]])]),
        N("In this problem we find change in dirhams.", "QR 1 is 100 dh. 70 to 100 is 30.", ["QR 1 = 100 dh.", "Count up 70 to 100.", "30 dh."], "Frame: “My change is 30 dh.”",
          "Use 10 dh coins.", "Writing 170. Response: “Change is less than you pay.”", tell="“QR 1 is 100 dirhams.”", tools=[NL(0, 100, [[70, 100, "+30"]], 10)]),
        N("In this problem we subtract in columns.", "100 − 35: exchange 1 hundred for 10 tens, then 1 ten for 10 ones.", ["Ones: 0 − 5? Exchange.", "10 − 5 = 5.", "Tens: 9 − 3 = 6.", "65 dh."],
          "Say “exchange”.", "Use base 10: 1 flat.", "Writing 135 or 75. Response: “Can we take 5 from 0?”", tell="“Start with the ones.”",
          tools=[{"k": "column", "op": "-", "a": 100, "b": 35}]),
        N("In this problem the cost is QR 8 and 75 dh.", "75 dh to QR 9 is 25 dh; QR 9 to QR 10 is QR 1.", ["To QR 9: 25 dh.", "To QR 10: QR 1.", "QR 1 and 25 dh."],
          "Frame: “My change is QR 1 and 25 dh.”", "Use coins.", "Writing QR 2 and 25 dh. Response: “QR 9 to QR 10 is 1.”", tell="“Count up to the next riyal first.”",
          tools=[C((10,), price=875)]),
        N("In this problem we choose the change.", "60 dh to QR 4 is 40 dh; QR 4 to QR 5 is QR 1.", ["To QR 4: 40 dh.", "To QR 5: QR 1.", "Circle QR 1 and 40 dh."],
          "Read each choice aloud.", "Use a number line 3 to 5.", "Circling QR 2 and 40 dh (5 − 3). Response: “Count up from QR 3 and 60 dh.”",
          tell="“Work it out. Then circle.”", tools=[C((5,), price=360)]),
        N("In this problem we check change.", "50 dh to QR 3, then QR 2 to QR 5: QR 2 and 50 dh. True.", ["To QR 3: 50 dh.", "To QR 5: QR 2.", "True."],
          "Frame: “It is true because ___.”", "Count coins up.", "Circling false. Response: “Count up and check.”", tell="“Work it out first.”", tools=[C((5,), price=250)]),
        N("In this problem we find which breakfast.", "Cost = QR 9 − change: count up from QR 4 and 25 dh to QR 9.", ["To QR 5: 75 dh.", "To QR 9: QR 4.", "Cost QR 4 and 75 dh: waffles."],
          "Frame: “She buys the waffles because ___.”", "Try each price: add the change.", "Choosing omelet. Response: “QR 5 and 75 dh + QR 4 and 25 dh = QR 10.”",
          tell="“Find the cost first.”", reveals="Works backward from change. Skip if overloaded.", tools=[C((9,), price=475)]),
        N("In this problem Mr Khan buys 2 tickets.", "Two steps: add the tickets, then count up to QR 10.", ["Riyals 5, dirhams 145: QR 6 and 45 dh.", "To QR 7: 55 dh.", "To QR 10: QR 3.", "QR 3 and 55 dh."],
          "Frame: “The total is ___. The change is ___.”", "Draw a bar: QR 10 whole.", "Stopping at the total. Response: “What is the change?”",
          tell="“Step 1: add. Step 2: count up to QR 10.”", reveals="Plans 2 steps. Skip if overloaded.", tools=[C((10,), price=645)]),
    ],
    "exit": [
        N("In this problem we find change from QR 10.", "QR 4.", ["Count up 6 to 10.", "QR 4."], "Read the question aloud.", "Read aloud.",
          "Writing QR 16. Note it; do not correct now.", reveals="Finds change in riyals."),
        N("In this problem the cost has dirhams.", "70 dh to QR 2, then QR 3: QR 3 and 70 dh.", ["To QR 2: 70 dh.", "To QR 5: QR 3."], "Read the question aloud.", "Read aloud.",
          "Writing QR 4 and 30 dh. Note it for tomorrow.", reveals="Counts up through the next riyal."),
    ],
})

keep_amounts(L)


# ---- 27 Nov (player QA gaps): Visual / concrete support card on every problem; wording and tools for each warm-up box
from defs._g2gap import S, close_gaps, NLJ, PV, BUN, ARR, BAR_PW, COL  # noqa: E402


def _money(bills, coins=()):
    return {"k": "coins", "bills": list(bills), "coins": list(coins)}


def _up(price, paid, unit="dh"):
    """count up from price to paid (in dirhams): to the next riyal, then the riyals."""
    nxt = -(-price // 100) * 100
    j = []
    if nxt > price: j.append([price, nxt, f"+{nxt - price} dh"])
    if paid > nxt: j.append([nxt, paid, f"+QR {(paid - nxt) // 100}"])
    return NLJ(price - price % 100, paid, 10, j, labels=sorted({price - price % 100, price, nxt, paid}))


def _ch(price, paid, say="“Count up from the cost to what you paid.”"):
    p, q = price, paid
    nxt = -(-p // 100) * 100
    first = [f"Lay out the cost with play money. Add coins to make the next riyal: {nxt - p} dh."] if nxt > p else []
    return S(["Play shop: the teacher sells, the student pays."] + first + [f"Add riyal notes up to what was paid. The coins and notes you added are the change."],
             ["Draw a line from the cost to what was paid.", "Jump to the next riyal, then jump the riyals. Add the jumps."], say, [_up(p, q), _money([q // 100])])


close_gaps(L, {
    "prereq": [
        S(["Build 65 with base 10. Add cubes to 70: 5.", "Add rods to 100: 3 rods. 5 + 30 = 35."], ["Draw a line 65, 70, 100. Jump +5, then +30."], "“Count up to 100.”", [NLJ(60, 100, 5, [[65, 70, "+5"], [70, 100, "+30"]])]),
        S(["Put out 10 one-riyal notes. Take away 4.", "6 are left."], ["Draw 10 notes. Cross out 4."], "“10 take away 4 is 6.”", [NLJ(0, 10, 1, [[4, 10, "+6"]]), _money([1] * 10)]),
        S(["Count play coins: 50, 75, 85, 90."], ["Draw the coins. Write the total under each."], "“Biggest coin first, then count on.”", [{"k": "coins", "bills": [], "coins": [50, 25, 10, 5]}]),
    ],
    "ido": [
        S(["Play shop: the bag costs QR 6. Pay with a QR 10 note.", "Count up from 6 with QR 1 notes: 7, 8, 9, 10. 4 notes."], ["Draw a line 0 to 10. Jump from 6 to 10: +4."], "“Count up from the cost to what you paid.”", [NLJ(0, 10, 1, [[6, 10, "+4"]]), _money([10])]),
        _ch(260, 500),
    ],
    "wedo": [
        S(["Play shop: ice cream QR 2. Pay QR 10.", "Count up with QR 1 notes from 2 to 10: 8."], ["Draw a line. Jump from 2 to 10."], "“Count up: 8 riyals.”", [NLJ(0, 10, 1, [[2, 10, "+8"]]), _money([10])]),
        _ch(850, 1000),
        S(["Lay out QR 5 and 25 dh. Add 75 dh in coins.", "Swap 100 dh for QR 1: QR 6."], ["Draw a line: QR 5 and 25 dh to QR 6. One jump of 75 dh."], "“25 dh and 75 dh make 100 dh, 1 riyal.”", [_up(525, 600), {"k": "coins", "bills": [5], "coins": [25, 50, 25]}]),
        S(["Lay out QR 5. Take away the change: QR 3 and 40 dh.", "What is left is the cost."], ["Draw a bar: QR 5 is the whole. The change is one part. The cost is the other."], "“Cost and change make what you paid.”", [BAR_PW("500 dh", ["?", 340], "dh"), _up(160, 500)]),
    ],
    "youdo": [
        S(["Play shop: ball QR 4. Pay QR 10. Count up with QR 1 notes: 6."], ["Draw a line. Jump from 4 to 10."], "“Count up from the cost.”", [NLJ(0, 10, 1, [[4, 10, "+6"]]), _money([10])]),
        S(["QR 1 is 100 dh. Lay out 70 dh. Add 10 dh coins to 100: 30."], ["Draw a line 0 to 100. Jump from 70 to 100."], "“1 riyal is 100 dirhams.”", [NLJ(0, 100, 10, [[70, 100, "+30"]]), {"k": "coins", "coins": [50, 10, 10]}]),
        S(["Build 100 with base 10. Take away 35: swap a rod for 10 cubes first.", "65 is left."], ["Draw the column. Exchange from the hundreds, then the tens."], "“Count up to check: 35 + 65 = 100.”", [COL("-", 100, 35), NLJ(30, 100, 5, [[35, 40, "+5"], [40, 100, "+60"]])]),
        _ch(875, 1000),
        _ch(360, 500, "“Count up, then pick the match.”"),
        _ch(250, 500, "“Count up: is it QR 2 and 50 dh?”"),
        S(["Lay out QR 9. Take away QR 4 and 25 dh change.", "What is left is the cost: QR 4 and 75 dh. Find it on the menu."], ["Draw a bar: QR 9 is the whole. Change and cost are the parts."], "“Cost and change make what she had.”", [BAR_PW("900 dh", ["?", 425], "dh"), _up(475, 900)]),
        S(["Step 1: add the 2 tickets with play money: QR 6 and 45 dh.", "Step 2: count up to QR 10: 55 dh, then QR 3."], ["Draw a bar for the 2 tickets. Then a line from QR 6 and 45 dh to QR 10."], "“Add the costs first. Then count up.”", [_up(645, 1000), _money([10])]),
    ],
    "exit": [
        S(["Play shop: cap QR 6. Pay QR 10. Count up with QR 1 notes."], ["Draw a line. Jump from 6 to 10."], "“Count up from the cost.”", [NLJ(0, 10, 1, [[6, 10, "+4"]])]),
        _ch(130, 500),
    ],
}, [
    dict(intro="In this box we find 100 − 40.", steps=["10 tens take away 4 tens.", "6 tens: 60."], point="Use the fact 10 − 4 = 6.",
         ell="Frame: “100 − 40 = ___.”", tier2="Use 10 rods.", watch="Writing 6. Response: “6 tens. Write 60.”", tools=[BUN(100), NLJ(0, 100, 10, [[100, 60, "−40"]])],
         support=S(["Put out 10 rods. Take away 4: 6 rods."], ["Draw 10 sticks. Cross out 4."], "“10 − 4 = 6, so 100 − 40 = 60.”", [BUN(100)])),
    dict(intro="In this box we find what makes 100 with 50.", steps=["5 tens and how many tens make 10 tens?", "5 tens: 50."], point="5 and 5 make 10, so 50 and 50 make 100.",
         ell="Frame: “50 and ___ make 100.”", tier2="Use 10 rods.", watch="Writing 5. Response: “5 tens. Write 50.”", tools=[NLJ(0, 100, 10, [[50, 100, "+50"]])],
         support=S(["Put out 5 rods. Add rods to make 10: 5 more."], ["Draw a bar of 100 split in 2 halves."], "“2 fifties make 100.”", [BAR_PW(100, [50, "?"])])),
    dict(intro="In this box we compare 512 and 521.", steps=["Hundreds: 5 and 5, the same.", "Tens: 1 and 2. 1 is less.", "512 < 521."], point="Same hundreds: compare the tens.",
         ell="Frame: “512 is less than 521.”", tier2="Build both with base 10.", watch="Writing > because 2 ones is more than 1. Response: “Tens first.”", tools=[PV(512), PV(521)],
         support=S(["Build 512 and 521. Same flats. Rods: 1 and 2."], ["Draw both on a chart. Ring the tens."], "“Fewer tens: less.”", [PV(512), PV(521)])),
    dict(intro="In this box we find 5 × 10.", steps=["5 groups of 10.", "Count in 10s: 10, 20, 30, 40, 50."], point="5 tens is 50.",
         ell="Frame: “5 groups of 10 is ___.”", tier2="Use 5 rods.", watch="Writing 15. Response: “5 groups of 10. Count in 10s.”", tools=[BUN(50)],
         support=S(["Put out 5 rods. Count in 10s."], ["Draw 5 sticks of 10."], "“5 tens is 50.”", [BUN(50), ARR(5, 10)])),
])

# ---------- best tools (best-tools wave G2; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# Coins first, then counting up on a number line from the price, then the bar model.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "bundles", "tens": 10, "ones": 0}, {"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": "all", "jumps": [[100, 60, "−40"]]}, {"k": "base10", "a": 100, "b": 40, "op": "-"}],
        [{"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": "all", "jumps": [[50, 100, "+50"]]}, {"k": "barmodel", "mode": "partwhole", "whole": 100, "parts": [50, "?"]}, {"k": "base10", "a": 50, "b": 50, "op": "+"}],
        [{"k": "pvchart", "digits": 512}, {"k": "base10", "a": 512, "op": "show"}, {"k": "arrowcards", "n": 512, "split": True}],
        [{"k": "bundles", "tens": 5, "ones": 0}, {"k": "array", "rows": 5, "cols": 10, "showTotal": True}, {"k": "base10", "a": 50, "op": "show"}],
    ],
    "prereq": [
        [{"k": "numberline", "from": 60, "to": 100, "step": 5, "labels": "all", "jumps": [[65, 70, "+5"], [70, 100, "+30"]]}, {"k": "pvchart", "digits": 65}],
        [{"k": "coins", "bills": [1, 1, 1, 1, 1, 1, 1, 1, 1, 1], "coins": []}, {"k": "numberline", "from": 0, "to": 10, "step": 1, "labels": "all", "jumps": [[4, 10, "+6"]]}],
        [{"k": "coins", "bills": [], "coins": [50, 25, 10, 5]}, {"k": "numberline", "from": 50, "to": 90, "step": 5, "labels": [50, 75, 85, 90], "jumps": [[50, 75, "+25"], [75, 85, "+10"], [85, 90, "+5"]]}],
    ],
    "ido": [
        [{"k": "coins", "bills": [10], "coins": [], "price": 600}, {"k": "numberline", "from": 0, "to": 10, "step": 1, "labels": "all", "jumps": [[6, 10, "+4"]]}],
        [{"k": "coins", "bills": [5], "coins": [], "price": 260}, {"k": "numberline", "from": 200, "to": 500, "step": 20, "labels": "all", "jumps": [[260, 300, "+40 dh"], [300, 500, "+QR 2"]]}],
    ],
    "wedo": [
        [{"k": "coins", "bills": [10], "coins": []}, {"k": "numberline", "from": 0, "to": 10, "step": 1, "labels": "all", "jumps": [[2, 10, "+8"]]}],
        [{"k": "coins", "bills": [10], "coins": [], "price": 850}, {"k": "numberline", "from": 800, "to": 1000, "step": 10, "labels": [800, 850, 900, 1000], "jumps": [[850, 900, "+50 dh"], [900, 1000, "+QR 1"]]}],
        [{"k": "coins", "bills": [5, 1], "coins": [75]}, {"k": "numberline", "from": 500, "to": 600, "step": 10, "labels": [500, 525, 600], "jumps": [[525, 600, "+75 dh"]]}],
        [{"k": "numberline", "from": 100, "to": 500, "step": 10, "labels": [100, 160, 200, 500], "jumps": [[160, 200, "+40 dh"], [200, 500, "+QR 3"]]}, {"k": "barmodel", "mode": "partwhole", "whole": "QR 5", "parts": ["?", "QR 3 and 40 dh"]}],
    ],
    "youdo": [
        [{"k": "coins", "bills": [10], "coins": []}, {"k": "numberline", "from": 0, "to": 10, "step": 1, "labels": "all", "jumps": [[4, 10, "+6"]]}],
        [{"k": "coins", "coins": [50, 10, 10]}, {"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": "all", "jumps": [[70, 100, "+30"]]}],
        [{"k": "column", "op": "-", "a": 100, "b": 35}, {"k": "numberline", "from": 30, "to": 100, "step": 5, "labels": "all", "jumps": [[35, 40, "+5"], [40, 100, "+60"]]}, {"k": "barmodel", "mode": "partwhole", "whole": 100, "parts": [35, "?"], "answer": 65}],
        [{"k": "coins", "bills": [10], "coins": [], "price": 875}, {"k": "numberline", "from": 800, "to": 1000, "step": 10, "labels": [800, 875, 900, 1000], "jumps": [[875, 900, "+25 dh"], [900, 1000, "+QR 1"]]}],
        [{"k": "coins", "bills": [5], "coins": [], "price": 360}, {"k": "numberline", "from": 300, "to": 500, "step": 10, "labels": [300, 360, 400, 500], "jumps": [[360, 400, "+40 dh"], [400, 500, "+QR 1"]]}],
        [{"k": "coins", "bills": [5], "coins": [], "price": 250}, {"k": "numberline", "from": 200, "to": 500, "step": 10, "labels": [200, 250, 300, 500], "jumps": [[250, 300, "+50 dh"], [300, 500, "+QR 2"]]}],
        [{"k": "coins", "bills": [9], "coins": [], "price": 475}, {"k": "numberline", "from": 400, "to": 900, "step": 10, "labels": [400, 475, 500, 900], "jumps": [[475, 500, "+25 dh"], [500, 900, "+QR 4"]]}, {"k": "barmodel", "mode": "partwhole", "whole": "900 dh", "parts": ["?", 425], "unit": "dh"}],
        [{"k": "coins", "bills": [10], "coins": [], "price": 645}, {"k": "numberline", "from": 600, "to": 1000, "step": 10, "labels": [600, 645, 700, 1000], "jumps": [[645, 700, "+55 dh"], [700, 1000, "+QR 3"]]}],
    ],
    "exit": [
        [{"k": "numberline", "from": 0, "to": 10, "step": 1, "labels": "all", "jumps": [[6, 10, "+4"]]}, {"k": "hundred", "shade": [6, 10], "window": [1, 10]}],
        [{"k": "coins", "bills": [5], "coins": []}, {"k": "numberline", "from": 100, "to": 500, "step": 10, "labels": [100, 130, 200, 500], "jumps": [[130, 200, "+70 dh"], [200, 500, "+QR 3"]]}],
    ],
})
# the Visual / concrete support card's own tools: (concrete_tool, visual_tool) per problem
set_support_tools(L, {
    "warm": [
        ([{"k": "base10", "a": 100, "b": 40, "op": "-"}, {"k": "pvchart", "digits": 100}], {"k": "bundles", "tens": 10, "ones": 0}),
        ([{"k": "base10", "a": 50, "b": 50, "op": "+"}, {"k": "bundles", "tens": 5, "ones": 0}], {"k": "barmodel", "mode": "partwhole", "whole": 100, "parts": [50, "?"]}),
        ([{"k": "base10", "a": 512, "op": "show"}, {"k": "pvchart", "digits": 512}], {"k": "pvchart", "digits": 512}),
        ([{"k": "base10", "a": 50, "op": "show"}, {"k": "pvchart", "digits": 50}], {"k": "bundles", "tens": 5, "ones": 0}),
    ],
    "prereq": [
        ({"k": "numberline", "from": 60, "to": 100, "step": 5, "labels": "all", "jumps": [[65, 70, "+5"], [70, 100, "+30"]]}, {"k": "numberline", "from": 60, "to": 100, "step": 5, "labels": "all", "jumps": [[65, 70, "+5"], [70, 100, "+30"]]}),
        ({"k": "coins", "bills": [1, 1, 1, 1, 1, 1, 1, 1, 1, 1], "coins": []}, {"k": "numberline", "from": 0, "to": 10, "step": 1, "labels": "all", "jumps": [[4, 10, "+6"]]}),
        ({"k": "coins", "bills": [], "coins": [50, 25, 10, 5]}, {"k": "numberline", "from": 50, "to": 90, "step": 5, "labels": [50, 75, 85, 90], "jumps": [[50, 75, "+25"], [75, 85, "+10"], [85, 90, "+5"]]}),
    ],
    "ido": [
        ({"k": "coins", "bills": [10], "coins": [], "price": 600}, {"k": "numberline", "from": 0, "to": 10, "step": 1, "labels": "all", "jumps": [[6, 10, "+4"]]}),
        ({"k": "coins", "bills": [5], "coins": [], "price": 260}, {"k": "numberline", "from": 200, "to": 500, "step": 20, "labels": "all", "jumps": [[260, 300, "+40 dh"], [300, 500, "+QR 2"]]}),
    ],
    "wedo": [
        ({"k": "coins", "bills": [10], "coins": []}, {"k": "numberline", "from": 0, "to": 10, "step": 1, "labels": "all", "jumps": [[2, 10, "+8"]]}),
        ({"k": "coins", "bills": [10], "coins": [], "price": 850}, {"k": "numberline", "from": 800, "to": 1000, "step": 10, "labels": [800, 850, 900, 1000], "jumps": [[850, 900, "+50 dh"], [900, 1000, "+QR 1"]]}),
        ({"k": "coins", "bills": [5, 1], "coins": [75]}, {"k": "numberline", "from": 500, "to": 600, "step": 10, "labels": [500, 525, 600], "jumps": [[525, 600, "+75 dh"]]}),
        ({"k": "barmodel", "mode": "partwhole", "whole": "500 dh", "parts": ["?", 340], "unit": "dh"}, {"k": "numberline", "from": 100, "to": 500, "step": 10, "labels": [100, 160, 200, 500], "jumps": [[160, 200, "+40 dh"], [200, 500, "+QR 3"]]}),
    ],
    "youdo": [
        ({"k": "coins", "bills": [10], "coins": []}, {"k": "numberline", "from": 0, "to": 10, "step": 1, "labels": "all", "jumps": [[4, 10, "+6"]]}),
        ({"k": "coins", "coins": [50, 10, 10]}, {"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": "all", "jumps": [[70, 100, "+30"]]}),
        ({"k": "column", "op": "-", "a": 100, "b": 35, "mode": "steps"}, {"k": "numberline", "from": 30, "to": 100, "step": 5, "labels": "all", "jumps": [[35, 40, "+5"], [40, 100, "+60"]]}),
        ({"k": "coins", "bills": [10], "coins": [], "price": 875}, {"k": "numberline", "from": 800, "to": 1000, "step": 10, "labels": [800, 875, 900, 1000], "jumps": [[875, 900, "+25 dh"], [900, 1000, "+QR 1"]]}),
        ({"k": "coins", "bills": [5], "coins": [], "price": 360}, {"k": "numberline", "from": 300, "to": 500, "step": 10, "labels": [300, 360, 400, 500], "jumps": [[360, 400, "+40 dh"], [400, 500, "+QR 1"]]}),
        ({"k": "coins", "bills": [5], "coins": [], "price": 250}, {"k": "numberline", "from": 200, "to": 500, "step": 10, "labels": [200, 250, 300, 500], "jumps": [[250, 300, "+50 dh"], [300, 500, "+QR 2"]]}),
        ({"k": "coins", "bills": [9], "coins": [], "price": 475}, {"k": "barmodel", "mode": "partwhole", "whole": "900 dh", "parts": ["?", 425], "unit": "dh"}),
        ({"k": "coins", "bills": [10], "coins": [], "price": 645}, {"k": "numberline", "from": 600, "to": 1000, "step": 10, "labels": [600, 645, 700, 1000], "jumps": [[645, 700, "+55 dh"], [700, 1000, "+QR 3"]]}),
    ],
    "exit": [
        ({"k": "numberline", "from": 0, "to": 10, "step": 1, "labels": "all", "jumps": [[6, 10, "+4"]]}, {"k": "numberline", "from": 0, "to": 10, "step": 1, "labels": "all", "jumps": [[6, 10, "+4"]]}),
        ({"k": "coins", "bills": [5], "coins": []}, {"k": "numberline", "from": 100, "to": 500, "step": 10, "labels": [100, 130, 200, 500], "jumps": [[130, 200, "+70 dh"], [200, 500, "+QR 3"]]}),
    ],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 100 − 40 with your number cards.', choices=[50, 60, 70], answer=60, correct_when='Shows 60 (the number cards): 60', tool={'k': 'bundles', 'tens': 10, 'ones': 0}),
        dict(mode='hold_up', card='number', prompt='Show the missing number with your number cards.', choices=[40, 50, 60], answer=50, correct_when='Shows 50 (the number cards): 50', tool={'k': 'numberline', 'from': 0, 'to': 100, 'step': 10, 'labels': 'all', 'jumps': [[50, 100, '+50']]}),
        dict(mode='hold_up', card='word', prompt='Show the sign: greater than, less than or equal to.', choices=['<', '=', '>'], answer='<', correct_when='Shows < (less than): <', tool={'k': 'pvchart', 'digits': 512}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 5 × 10 with your number cards.', choices=[40, 50, 60], answer=50, correct_when='Shows 50 (the number cards): 50', tool={'k': 'bundles', 'tens': 5, 'ones': 0}),
    ],
    "prereq": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 100 − 65 with your number cards.', choices=[34, 35, 36], answer=35, correct_when='Shows 35 (the number cards): 35', tool={'k': 'numberline', 'from': 60, 'to': 100, 'step': 5, 'labels': 'all', 'jumps': [[65, 70, '+5'], [70, 100, '+30']]}),
        dict(mode='tap', card='word', prompt='Point to the right amount.', choices=['QR 5', 'QR 6', 'QR 7'], answer='QR 6', correct_when='Points to or taps QR 6: QR 6', tool={'k': 'coins', 'bills': [1, 1, 1, 1, 1, 1, 1, 1, 1, 1], 'coins': []}),
        dict(mode='tap', card='word', prompt='Point to how much money.', choices=['80 dh', '90 dh', '100 dh'], answer='90 dh', correct_when='Points to or taps 90 dh: 90 dh', tool={'k': 'coins', 'bills': [], 'coins': [50, 25, 10, 5]}),
    ],
    "ido": [
        dict(mode='tap', card='word', prompt='Point to the change.', choices=['QR 3', 'QR 4', 'QR 5'], answer='QR 4', correct_when='Points to or taps QR 4: QR 4', tool={'k': 'coins', 'bills': [10], 'coins': [], 'price': 600}),
        dict(mode='say', prompt='Tell me your answer.', frame='My change is QR 2 and ___ dh.', correct_when='Says it (or points while the adult says it): 40 dh, QR 2. Change: QR 2 and 40 dh.', tool={'k': 'coins', 'bills': [5], 'coins': [], 'price': 260}),
    ],
    "wedo": [
        dict(mode='tap', card='word', prompt='An ice cream costs QR 2 and you pay with QR 10: point to the change.', choices=['QR 7', 'QR 8', 'QR 9'], answer='QR 8', correct_when='Points to or taps QR 8: QR 8', tool={'k': 'coins', 'bills': [10], 'coins': []}),
        dict(mode='tap', card='word', prompt='Point to the change.', choices=['QR 1 and 40 dh', 'QR 1 and 50 dh', 'QR 1 and 60 dh'], answer='QR 1 and 50 dh', correct_when='Points to or taps QR 1 and 50 dh: QR 1 and 50 dh', tool={'k': 'coins', 'bills': [10], 'coins': [], 'price': 850}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='true', correct_when='Shows true: True. QR 5 and 25 dh + 75 dh = QR 6.', tool={'k': 'coins', 'bills': [5, 1], 'coins': [75]}),
        dict(mode='tap', card='word', prompt='Point to the change.', choices=['QR 1 and 50 dh', 'QR 1 and 60 dh', 'QR 1 and 70 dh'], answer='QR 1 and 60 dh', correct_when='Points to or taps QR 1 and 60 dh: QR 1 and 60 dh', tool={'k': 'numberline', 'from': 100, 'to': 500, 'step': 10, 'labels': [100, 160, 200, 500], 'jumps': [[160, 200, '+40 dh'], [200, 500, '+QR 3']]}),
    ],
    "youdo": [
        dict(mode='tap', card='word', prompt='Point to the change.', choices=['QR 5', 'QR 6', 'QR 7'], answer='QR 6', correct_when='Points to or taps QR 6: QR 6', tool={'k': 'coins', 'bills': [10], 'coins': []}),
        dict(mode='tap', card='word', prompt='Point to the change.', choices=['20 dh', '30 dh', '40 dh'], answer='30 dh', correct_when='Points to or taps 30 dh: 30 dh', tool={'k': 'coins', 'coins': [50, 10, 10]}),
        dict(mode='tap', card='word', prompt='Point to the change.', choices=['55 dh', '65 dh', '75 dh'], answer='65 dh', correct_when='Points to or taps 65 dh: 65 dh', tool={'k': 'numberline', 'from': 30, 'to': 100, 'step': 5, 'labels': 'all', 'jumps': [[35, 40, '+5'], [40, 100, '+60']]}),
        dict(mode='tap', card='word', prompt='Point to the change.', choices=['QR 1 and 15 dh', 'QR 1 and 25 dh', 'QR 1 and 35 dh'], answer='QR 1 and 25 dh', correct_when='Points to or taps QR 1 and 25 dh: QR 1 and 25 dh', tool={'k': 'coins', 'bills': [10], 'coins': [], 'price': 875}),
        dict(mode='tap', card='word', prompt='Point to the change.', choices=['QR 1 and 30 dh', 'QR 1 and 40 dh', 'QR 1 and 50 dh'], answer='QR 1 and 40 dh', correct_when='Points to or taps QR 1 and 40 dh: QR 1 and 40 dh', tool={'k': 'coins', 'bills': [5], 'coins': [], 'price': 360}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='true', correct_when='Shows true: True', tool={'k': 'coins', 'bills': [5], 'coins': [], 'price': 250}),
        dict(mode='point', prompt='Point to the one: which breakfast does she buy?', correct_when='Points to Waffles (QR 9 − QR 4 and 25 dh = QR 4 and 75 dh)', tool={'k': 'coins', 'bills': [9], 'coins': [], 'price': 475}),
        dict(mode='tap', card='word', prompt='Tickets cost QR 3 and 60 dh and QR 2 and 85 dh, and Mr Khan pays QR 10: point to each answer, one at a time.', steps=[{'prompt': 'The total is ___.', 'choices': ['QR 6 and 35 dh', 'QR 6 and 45 dh', 'QR 6 and 55 dh'], 'answer': 'QR 6 and 45 dh', 'card': 'word'}, {'prompt': 'The change is ___.', 'choices': ['QR 3 and 45 dh', 'QR 3 and 55 dh', 'QR 3 and 65 dh'], 'answer': 'QR 3 and 55 dh', 'card': 'word'}], correct_when='Points to the total QR 6 and 45 dh, then the change QR 3 and 55 dh', tool={'k': 'coins', 'bills': [10], 'coins': [], 'price': 645}),
    ],
    "exit": [
        dict(mode='tap', card='word', prompt='Point to the change.', choices=['QR 3', 'QR 4', 'QR 5'], answer='QR 4', correct_when='Points to or taps QR 4: QR 4', tool={'k': 'numberline', 'from': 0, 'to': 10, 'step': 1, 'labels': 'all', 'jumps': [[6, 10, '+4']]}),
        dict(mode='tap', card='word', prompt='Point to the change.', choices=['QR 3 and 60 dh', 'QR 3 and 70 dh', 'QR 3 and 80 dh'], answer='QR 3 and 70 dh', correct_when='Points to or taps QR 3 and 70 dh: QR 3 and 70 dh', tool={'k': 'coins', 'bills': [5], 'coins': []}),
    ],
})
