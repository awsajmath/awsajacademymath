"""Grade 1 · Find change (site title "Find change (US: dollars & cents)"), taught in Qatari money.
Sources: WRM Y2 Spring Block 1 (Money) Step 9 teaching slides and its Guide D teaching guide (Curriculum Hub).
Change is the money left after paying: from money we have, from QR 1 (swap QR 1 for 100 dh first, then a bond to 100
or counting on to the next ten and then to 100) and from whole riyals with bonds (QR 10 − QR 6: 6 + 4 = 10).
Plain notes (QR 1, 5, 10, 50) and dirham coins, items with price tags; no real designs, no decimal points. Test
formats: column subtraction, 3-option multiple choice, true or false with "Explain", a 2-step word problem with a
working grid. Year build yb41 (24 Nov)."""
from defs._yb41 import (N, attach, finish_warm, guide, gd, finish, vis, big, fr, choices, TF, wq, Wm, calc, nc, lines,
                        mc, money_svg, coins_svg, notes_svg, shop, col_sum, row_of)  # noqa: F401
from defs.g1_make_a_pound import jline
from defs._k_w09 import trk

C = lambda *v: coins_svg(list(v))
NT = lambda *v: notes_svg(list(v), w=110, h=60)

WARM4 = [
    calc("12 − 5 =", "7", "Subtract within 20", "fluency"),
    Wm(wq("How many 25 dh coins make QR 1?", C(25)) + fr("{B} coins"), "4 coins", "How many 25 dh coins make QR 1?", "Make QR 1", "last week"),
    Wm(wq("Count in 10s.", trk([30, 40, 50, None, None], cell=64, h=60, fs=30)), "60, 70", "Count in 10s: 30, 40, 50, ___, ___", "Count in 10s", "last term"),
    Wm(big("40 + {B} = 100"), "60", "40 + ___ = 100", "Bonds to 100", "last month"),
]

L = dict(
    id="G1_Find_change", warm_h=30, check_h=46,
    tools=["coins", "numberline", "partwhole", "column"],
    grade="Grade 1",
    title="Find change (riyals and dirhams)",
    slug="g1-find-change-us-dollars-cents",  # old title "Find change (US: dollars & cents)": the slug keeps the live URL
    ican="I can find change from QR 1 and from riyals.",
    ccss="2.MD.C.8",
    wrm="WRM Year 2 · Spring Block 1 · Step 9",
    prereq=[
        dict(q=big("QR 1 = {B} dh"), a="100 dh", slide="QR 1 = ___ dh"),
        dict(q=big("60 + {B} = 100"), a="40", slide="60 + ___ = 100"),
        dict(q=big("100 − 60 = {B}"), a="40", slide="100 − 60 = ___", calc=False),
    ],
    intro=dict(
        vocab=[("cost", "the price"), ("pay", "give money"), ("change", "the money we get back")],
        svg=row_of([shop([("apple", "30 dh")], s=80), notes_svg([1], w=120, h=66)], 60),
        rule="Change = what we pay − the cost. QR 1 is 100 dh, so 100 − 30 = 70: the change is 70 dh.",
        stem="It costs ___. I pay ___. My change is ___.",
    ),
    ido=[
        dict(prompt="Ali has this money. He buys a ball for 63 dh. How much money is left?", svg=row_of([C(50, 10, 10), shop([("ball", "63 dh")], s=70)], 50),
             work=fr("70 dh − 63 dh = {B} dh"), a="7 dh",
             notes="Ali has 70 dh. Take away 60, then 3: 10, then 7. 7 dh is left."),
        dict(prompt="A pear costs 28 dh. Tom pays with QR 1. How much change does he get?", svg=jline(28, 100, [30], ["+2", "+70"]),
             work=fr("100 dh − 28 dh = {B} dh"), a="72 dh",
             notes="QR 1 is 100 dh. Count on from 28 to 30: 2. Then 30 to 100: 70. Change: 72 dh."),
    ],
    wedo=[
        dict(prompt="An apple costs 30 dh. Jo pays with QR 1. How much change?", svg=shop([("apple", "30 dh")], s=80),
             work=fr("100 dh − 30 dh = {B} dh"), a="70 dh", notes="30 and 70 are a bond to 100. Change: 70 dh."),
        dict(prompt="A cap costs QR 6. Rami pays with a QR 10 note. How much change?", svg=row_of([shop([("cap", "QR 6")], s=80), NT(10)], 50),
             work=fr("QR 10 − QR 6 = QR {B}"), a="QR 4", notes="No need to swap the note: 6 + 4 = 10, so 10 − 6 = 4. QR 4."),
        dict(prompt="A juice costs 45 dh. You pay QR 1. Subtract in columns.", svg=col_sum(100, 45, "−"), a="55 dh",
             notes="100 dh − 45 dh. Ones: exchange, 10 − 5 = 5. Tens: 9 − 4 = 5. 55 dh."),
        dict(prompt="A book costs 35 dh. Mona pays QR 1. Tiny says: “The change is 75 dh.” True or false? Explain.", svg=shop([("book", "35 dh")], s=80),
             work=TF + fr("The change is {B} dh.") + fr("I know because ___.") + lines(1), a="False. 35 + 65 = 100, so the change is 65 dh.",
             notes="Count on: 35 to 40 is 5, 40 to 100 is 60. 65 dh, not 75 dh. False."),
    ],
    youdo=[
        dict(stars=1, prompt="A pencil costs 40 dh. You pay QR 1. How much change?", svg=shop([("pencil", "40 dh")], s=80), work=fr("100 dh − 40 dh = {B} dh"), a="60 dh"),
        dict(stars=1, prompt="A kite costs QR 8. You pay with a QR 10 note. How much change?", svg=shop([("kite", "QR 8")], s=80), work=fr("QR 10 − QR 8 = QR {B}"), a="QR 2"),
        dict(stars=1, prompt="A ruler costs 56 dh. You pay QR 1. Count on to find the change.", svg=jline(56, 100, [60], [None, None]),
             work=fr("Change: {B} dh"), a="44 dh"),
        dict(stars=2, prompt="A bag costs 72 dh. You pay QR 1. Circle the change.", svg=shop([("bag", "72 dh")], s=80), work=mc(["28 dh", "38 dh", "172 dh"]), a="a) 28 dh"),
        dict(stars=2, prompt="A drink costs 64 dh. You pay QR 1. Subtract in columns.", svg=col_sum(100, 64, "−"), a="36 dh"),
        dict(stars=2, prompt="A book costs QR 40. Sam pays with a QR 50 note. How much change?", svg=row_of([shop([("book", "QR 40")], s=80), NT(50)], 50),
             work=fr("QR 50 − QR 40 = QR {B}"), a="QR 10"),
        dict(stars=3, prompt="Eva buys a pencil for 36 dh. She pays QR 1. She says: “My change is 74 dh.” True or false? Explain.",
             work=TF + fr("The change is {B} dh.") + fr("I know because ___.") + lines(1), a="False. 36 + 64 = 100, so the change is 64 dh."),
        dict(stars=3, prompt="Huda buys an apple for 36 dh and a juice for 18 dh. She pays with QR 1. How much change does she get?",
             svg=shop([("apple", "36 dh"), ("juice", "18 dh")], s=70), work=True, multistep=True, a="Total 54 dh. Change 46 dh."),
    ],
    exit=[
        dict(wide=True, prompt="Tom has QR 1. He spends 40 dh. How much change does he get?", work=fr("100 dh − 40 dh = {B} dh"), a="60 dh"),
        dict(wide=True, prompt="A toy costs 65 dh. Ann pays with QR 1. Count on to find the change.", svg=jline(65, 100, [70], [None, None]),
             work=fr("Change: {B} dh"), a="35 dh"),
    ],
)
L["student_intro"] = "In this lesson we will find change. We count on from the cost to the money we pay."
finish_warm(L, WARM4, "Give counters for box 1, play coins for box 2, a hundred square for box 3 and base 10 tens for box 4.")

L["guide_src"] = "Guide D · WRM Y2 · Spring · Block 1 · Step 9 · Find change"
L["guide_url"] = "https://drive.google.com/file/d/1VpkE2hba2Iypbr5e-gQU43tnVlINs9Zd/view"
L["guide"] = guide(
    one="Change is what is left after paying, so we subtract the cost from what we pay: “QR 1 − ___ dh = ___ dh, so the change from QR 1 is ___ dh.”",
    dnm="swap QR 1 for 100 dh first, so the change is in dirhams. Use bonds to 100, or count on to the next ten and then to 100.",
    model="A number line from the cost to 100 (2 jumps), a bar with the money paid as the whole; plain coins and notes.",
    avoid="Answering in riyals when the change is dirhams; swapping a QR 10 note when a bond works (10 − 6 = 4); decimal points.",
    strands=["subtract within 20 (fluency)", "make QR 1 (last week)", "count in 10s (last term)", "bonds to 100 (last month)"],
    checks=["QR 1 = 100 dh.", "60 + 40 = 100.", "100 − 60 = 40."],
    gate="if QR 1 = 100 dh or bonds to 100 are not secure, stop: make QR 1 with coins, take the spent coins away, count what is left (TA pre-teach).",
    vocab=[("cost", "the price"), ("pay", "give money"), ("change", "the money we get back")],
    words=["“What does it cost? What do you pay?”", "“QR 1 is 100 dh.”", "“Count on to the next ten first.”", "“What is the change?”"],
    routine="Say the cost and the money paid, swap QR 1 for 100 dh, count on (or use a bond), say the stem.",
    route=["Act a shop: pay, get the change back.", "Change from money we have: take the cost away.", "Swap QR 1 for 100 dh.",
           "Count on from the cost to 100.", "See change as a bond to 100 (30 and 70).", "Whole riyals: 10 − 6 = 4, no swap."],
    ido_watch=["<b>Writes QR 72:</b> “Swap QR 1 for 100 dh first. The change is in dirhams.”", "<b>Stuck at 28 to 100:</b> “Go to the next ten first: 30.”"],
    talk="Partner A is the shopkeeper. Partner B pays QR 1. Partner A counts the change into B's hand. Swap.",
    wedo_watch=["<b>Swaps the QR 10 note into coins:</b> “Use the bond: 6 + 4 = 10.”", "<b>Agrees with Tiny:</b> “Count on and check: 35 to 100.”"],
    stuck="Use play coins: make 100 dh, take away the cost, count what is left.",
    indep="Check every student's first ★ problem within 2 minutes. Play coins, notes and number lines on the tables. Read each question aloud.",
    skip="Protect: change from QR 1 with a bond to 100 and by counting on. Leave Eva's check and Huda's 2 items until counting on is secure.",
    exits=["60 dh: change from QR 1 with a bond to 100.", "35 dh: counts on across a ten."],
    show="Show a 65 dh price and QR 1. “Is the change 45 dh? How do you know?” (65 to 70 is 5, 70 to 100 is 30: 35.)",
    stems="“It costs ___. I pay ___. My change is ___.” “QR 1 − ___ dh = ___ dh.”",
    support="Play coins, QR 1, 5, 10 and 50 notes, a 100 bead string, number lines to 100.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: cost, pay, change.",
                      point="Change is the difference between what we pay and what it costs. We find it with a bond to 100 or by counting on.",
                      ell="Act a shop: “It costs 30 dh. I pay QR 1. My change is 70 dh.” Students echo each word with a gesture.",
                      student="“It costs ___. I pay ___. My change is ___.” Rehearse: choral, partner, on your own.",
                      tier2="Swap a QR 1 note for 10 coins of 10 dh. Take away the cost. Count the coins left.",
                      watch="Students who add the cost and the money paid. Response: “Do we get more back, or less?”")

CO = lambda notes=(), coins=(), price=None: {"k": "coins", "bills": list(notes), "coins": list(coins), **({"price": price} if price else {})}
NL = lambda a, b, j, step=10: {"k": "numberline", "from": a, "to": b, "step": step, "labels": "all", "jumps": j}
attach(L, {
    "prereq": [
        N("In this problem we swap QR 1 for dirhams.", "QR 1 has the same value as 100 dh.", ["Think: how many dirhams in QR 1?", "100."], "Frame: “QR 1 is 100 dh.”",
          "Lay 10 coins of 10 dh next to a QR 1 note.", "Writing 10. Response: “Count the coins in 10s.”", tools=[CO((1,), (10,) * 10)]),
        N("In this problem we find a bond to 100.", "6 + 4 = 10, so 60 + 40 = 100.", ["6 + 4 = 10.", "60 + 40 = 100."], "Frame: “60 and 40 make 100.”",
          "Use base 10 tens.", "Writing 4. Response: “Count in tens.”", tools=[NL(0, 100, [[60, 100, "+40"]])]),
        N("In this problem we subtract from 100.", "60 and 40 make 100, so 100 − 60 = 40.", ["Use the bond.", "40."], "Frame: “100 take away 60 is 40.”",
          "Count back in 10s on a bead string.", "Writing 160. Response: “Take away gives less.”",
          stuck="Gate: if bonds to 100 are not secure, run the TA pre-teach first.", tools=[NL(0, 100, [[100, 60, "−40"]])]),
    ],
    "ido": [
        N("In this problem Ali spends some money.", "Change from money we have: take the cost away, 60 then 3.", ["Count: 70 dh.", "70 − 60 = 10.", "10 − 3 = 7.", "7 dh left."],
          "Act it with play coins.", "Take the coins away one by one.", "Adding: 133. Response: “Does he have more or less after he buys?”",
          say="“The money left is the change.”", student="“Ali has 7 dh left.”", tools=[CO((), (50, 10, 10), 63)]),
        N("In this problem Tom pays with QR 1.", "Swap QR 1 for 100 dh, then count on: 2 to 30, 70 to 100.", ["QR 1 = 100 dh.", "28 to 30: 2.", "30 to 100: 70.", "72 dh."],
          "Frame: “My change is 72 dh.”", "Use a 100 bead string.", "Writing QR 72. Response: “The change is in dirhams.”",
          say="“Count on to the next ten first.”", student="“It costs 28 dh. I pay QR 1. My change is 72 dh.”", tools=[NL(20, 100, [[28, 30, "+2"], [30, 100, "+70"]], 2)]),
    ],
    "wedo": [
        N("In this problem Jo pays QR 1.", "30 and 70 are a bond to 100.", ["QR 1 = 100 dh.", "30 + 70 = 100.", "70 dh."], "Partner A shopkeeper, B buyer.",
          "Use 10 dh coins.", "Writing 130. Response: “Change is less than you pay.”", tools=[CO((1,), (), 30)]),
        N("In this problem Rami pays with QR 10.", "6 + 4 = 10, so the change is QR 4. No swap needed.", ["6 + 4 = 10.", "10 − 6 = 4.", "QR 4."],
          "Frame: “My change is QR 4.”", "Count on fingers from 6.", "Swapping into 1000 dh. Response: “Use the bond.”", tools=[CO((10,), (), 600)]),
        N("In this problem we subtract in columns.", "100 − 45: exchange 1 hundred for 10 tens, then 1 ten for 10 ones.", ["Ones: 0 − 5? Exchange.", "10 − 5 = 5.", "Tens: 9 − 4 = 5.", "55 dh."],
          "Say “exchange”.", "Use base 10: 1 flat.", "Writing 65 or 145. Response: “Can we take 5 from 0?”", tools=[{"k": "column", "op": "-", "a": 100, "b": 45}]),
        N("In this problem we check Tiny.", "35 + 65 = 100, so the change is 65 dh: false.", ["35 to 40: 5.", "40 to 100: 60.", "65 dh. False."],
          "Frame: “False. The change is 65 dh.”", "Count on with coins.", "Saying true. Response: “Count on and check.”",
          reveals="Checks change by counting on.", tools=[NL(30, 100, [[35, 40, "+5"], [40, 100, "+60"]], 5)]),
    ],
    "youdo": [
        N("In this problem we pay QR 1.", "4 + 6 = 10, so 40 + 60 = 100.", ["QR 1 = 100 dh.", "40 + 60 = 100.", "60 dh."], "Frame: “My change is 60 dh.”",
          "Use 10 dh coins.", "Writing 140. Response: “Take away.”", tell="“QR 1 is 100 dh.”", tools=[CO((1,), (), 40)]),
        N("In this problem we pay QR 10.", "8 + 2 = 10, so the change is QR 2.", ["8 + 2 = 10.", "QR 2."], "Frame: “My change is QR 2.”",
          "Count on fingers.", "Writing QR 18. Response: “Change is less.”", tell="“Use your bonds to 10.”", tools=[CO((10,), (), 800)]),
        N("In this problem we count on.", "56 to 60 is 4; 60 to 100 is 40; 44.", ["Write 4 on the first jump.", "Write 40 on the second.", "4 + 40 = 44 dh."],
          "Frame: “My change is 44 dh.”", "Use a hundred square.", "Writing 54. Response: “60 to 100 is 4 tens.”", tell="“Jump to the next ten first.”",
          tools=[NL(50, 100, [[56, 60, "+4"], [60, 100, "+40"]], 2)]),
        N("In this problem we choose the change.", "72 to 80 is 8; 80 to 100 is 20; 28.", ["To 80: 8.", "To 100: 20.", "Circle 28 dh."], "Read each choice aloud.",
          "Use a number line.", "Circling 172 (added). Response: “Is change more than you pay?”", tell="“Work it out. Then circle.”", tools=[CO((1,), (), 72)]),
        N("In this problem we subtract in columns.", "Exchange twice: 100 − 64 = 36.", ["Ones: exchange, 10 − 4 = 6.", "Tens: 9 − 6 = 3.", "36 dh."], "Say “exchange”.",
          "Use base 10.", "Writing 64 or 44. Response: “Start with the ones.”", tell="“Start with the ones.”", tools=[{"k": "column", "op": "-", "a": 100, "b": 64}]),
        N("In this problem Sam pays QR 50.", "5 − 4 = 1, so 50 − 40 = 10.", ["5 − 4 = 1.", "50 − 40 = 10.", "QR 10."], "Frame: “My change is QR 10.”",
          "Use notes.", "Writing QR 90. Response: “Take away.”", tell="“Use 5 − 4 to help.”", tools=[CO((50,), (), 4000)]),
        N("In this problem we check Eva.", "36 + 64 = 100, so the change is 64 dh, not 74: false.", ["36 to 40: 4.", "40 to 100: 60.", "64 dh. False."],
          "Frame: “False. The change is ___ because ___.”", "Count on with coins.", "Saying true. Response: “Count on from 36.”",
          tell="“Work it out first. Then check.”", reveals="Checks a claim. Skip if overloaded.", tools=[NL(30, 100, [[36, 40, "+4"], [40, 100, "+60"]], 2)]),
        N("In this problem Huda buys 2 things.", "Two steps: add the prices, then count on to 100.", ["36 + 18 = 54 dh.", "54 to 60: 6.", "60 to 100: 40.", "Change 46 dh."],
          "Frame: “The total is ___. The change is ___.”", "Draw a bar: 100 dh is the whole.", "Stopping at the total. Response: “What is the change?”",
          tell="“Step 1: add. Step 2: find the change.”", reveals="Plans 2 steps. Skip if overloaded.", tools=[CO((1,), (), 54)]),
    ],
    "exit": [
        N("In this problem Tom spends 40 dh.", "60 dh.", ["QR 1 = 100 dh.", "100 − 40 = 60."], "Read the question aloud.", "Read aloud; no prompting.",
          "Writing QR 60. Note it.", reveals="Change from QR 1 with a bond to 100."),
        N("In this problem Ann pays QR 1.", "65 to 70 is 5; 70 to 100 is 30; 35.", ["To 70: 5.", "To 100: 30."], "Read the question aloud.", "Read aloud.",
          "Writing 45. Note it for tomorrow.", reveals="Counts on across a ten; answers in dirhams."),
    ],
})
from defs._yb19 import keep_amounts
keep_amounts(L)
finish(L)
