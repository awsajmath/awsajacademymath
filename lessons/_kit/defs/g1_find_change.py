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
from defs._yb43 import clk

C = lambda *v: coins_svg(list(v))
NT = lambda *v: notes_svg(list(v), w=110, h=60)

WARM4 = [
    calc("12 − 5 =", "7", "Subtract within 20", "fluency"),
    Wm(wq("What time is it?", clk(4, 30, r=50), "half past {B}"), "4", "What time is it? half past ___", "Time", "last week"),
    Wm(wq("Count in 10s.", trk([30, 40, 50, None, None], cell=64, h=60, fs=30)), "60, 70", "Count in 10s: 30, 40, 50, ___, ___", "Count in 10s", "last term"),
    Wm(big("Half of 14 = {B}"), "7", "Half of 14 = ___", "Halves", "last month"),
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
        dict(prompt="A pear costs 28 dh. Tariq pays with QR 1. How much change does he get?", svg=jline(28, 100, [30], ["+2", "+70"]),
             work=fr("100 dh − 28 dh = {B} dh"), a="72 dh",
             notes="QR 1 is 100 dh. Count on from 28 to 30: 2. Then 30 to 100: 70. Change: 72 dh."),
    ],
    wedo=[
        dict(prompt="An apple costs 30 dh. Joud pays with QR 1. How much change?", svg=shop([("apple", "30 dh")], s=80),
             work=fr("100 dh − 30 dh = {B} dh"), a="70 dh", notes="30 and 70 are a bond to 100. Change: 70 dh."),
        dict(prompt="A cap costs QR 6. Rami pays with a QR 10 note. How much change?", svg=row_of([shop([("cap", "QR 6")], s=80), NT(10)], 50),
             work=fr("QR 10 − QR 6 = QR {B}"), a="QR 4", notes="No need to swap the note: 6 + 4 = 10, so 10 − 6 = 4. QR 4."),
        dict(prompt="A juice costs 45 dh. You pay QR 1. Subtract in columns.", svg=col_sum(100, 45, "−"), a="55 dh",
             notes="100 dh − 45 dh. Ones: exchange, 10 − 5 = 5. Tens: 9 − 4 = 5. 55 dh."),
        dict(prompt="A book costs 35 dh. Mona pays QR 1. Nouf says: “The change is 75 dh.” True or false? Explain.", svg=shop([("book", "35 dh")], s=80),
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
        dict(stars=2, prompt="A book costs QR 40. Saad pays with a QR 50 note. How much change?", svg=row_of([shop([("book", "QR 40")], s=80), NT(50)], 50),
             work=fr("QR 50 − QR 40 = QR {B}"), a="QR 10"),
        dict(stars=3, prompt="Eman buys a pencil for 36 dh. She pays QR 1. She says: “My change is 74 dh.” True or false? Explain.",
             work=TF + fr("The change is {B} dh.") + fr("I know because ___.") + lines(1), a="False. 36 + 64 = 100, so the change is 64 dh."),
        dict(stars=3, prompt="Huda buys an apple for 36 dh and a juice for 18 dh. She pays with QR 1. How much change does she get?",
             svg=shop([("apple", "36 dh"), ("juice", "18 dh")], s=70), work=True, multistep=True, a="Total 54 dh. Change 46 dh."),
    ],
    exit=[
        dict(wide=True, prompt="Tariq has QR 1. He spends 40 dh. How much change does he get?", work=fr("100 dh − 40 dh = {B} dh"), a="60 dh"),
        dict(wide=True, prompt="A toy costs 65 dh. Amal pays with QR 1. Count on to find the change.", svg=jline(65, 100, [70], [None, None]),
             work=fr("Change: {B} dh"), a="35 dh"),
    ],
)
L["student_intro"] = "In this lesson we will find change. We count on from the cost to the money we pay."
finish_warm(L, WARM4, "Give counters for box 1, a geared clock for box 2, a hundred square for box 3 and 14 cubes with 2 plates for box 4.")

L["guide_src"] = "Guide D · WRM Y2 · Spring · Block 1 · Step 9 · Find change"
L["guide_url"] = "https://drive.google.com/file/d/1VpkE2hba2Iypbr5e-gQU43tnVlINs9Zd/view"
L["guide"] = guide(
    one="Change is what is left after paying, so we subtract the cost from what we pay: “QR 1 − ___ dh = ___ dh, so the change from QR 1 is ___ dh.”",
    dnm="swap QR 1 for 100 dh first, so the change is in dirhams. Use bonds to 100, or count on to the next ten and then to 100.",
    model="A number line from the cost to 100 (2 jumps), a bar with the money paid as the whole; plain coins and notes.",
    avoid="Answering in riyals when the change is dirhams; swapping a QR 10 note when a bond works (10 − 6 = 4); decimal points.",
    strands=["subtract within 20 (fluency)", "time (last week)", "count in 10s (last term)", "halves (last month)"],
    checks=["QR 1 = 100 dh.", "60 + 40 = 100.", "100 − 60 = 40."],
    gate="if QR 1 = 100 dh or bonds to 100 are not secure, stop: make QR 1 with coins, take the spent coins away, count what is left (instructional assistant pre-teach).",
    vocab=[("cost", "the price"), ("pay", "give money"), ("change", "the money we get back")],
    words=["“What does it cost? What do you pay?”", "“QR 1 is 100 dh.”", "“Count on to the next ten first.”", "“What is the change?”"],
    routine="Say the cost and the money paid, swap QR 1 for 100 dh, count on (or use a bond), say the stem.",
    route=["Act a shop: pay, get the change back.", "Change from money we have: take the cost away.", "Swap QR 1 for 100 dh.",
           "Count on from the cost to 100.", "See change as a bond to 100 (30 and 70).", "Whole riyals: 10 − 6 = 4, no swap."],
    ido_watch=["<b>Writes QR 72:</b> “Swap QR 1 for 100 dh first. The change is in dirhams.”", "<b>Stuck at 28 to 100:</b> “Go to the next ten first: 30.”"],
    talk="Partner A is the shopkeeper. Partner B pays QR 1. Partner A counts the change into B's hand. Swap.",
    wedo_watch=["<b>Swaps the QR 10 note into coins:</b> “Use the bond: 6 + 4 = 10.”", "<b>Agrees with Nouf:</b> “Count on and check: 35 to 100.”"],
    stuck="Use play coins: make 100 dh, take away the cost, count what is left.",
    indep="Check every student's first ★ problem within 2 minutes. Play coins, notes and number lines on the tables. Read each question aloud.",
    skip="Protect: change from QR 1 with a bond to 100 and by counting on. Leave Eman's check and Huda's 2 items until counting on is secure.",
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
          stuck="Gate: if bonds to 100 are not secure, run the instructional assistant pre-teach first.", tools=[NL(0, 100, [[100, 60, "−40"]])]),
    ],
    "ido": [
        N("In this problem Ali spends some money.", "Change from money we have: take the cost away, 60 then 3.", ["Count: 70 dh.", "70 − 60 = 10.", "10 − 3 = 7.", "7 dh left."],
          "Act it with play coins.", "Take the coins away one by one.", "Adding: 133. Response: “Does he have more or less after he buys?”",
          say="“The money left is the change.”", student="“Ali has 7 dh left.”", tools=[CO((), (50, 10, 10), "63 dh")]),
        N("In this problem Tariq pays with QR 1.", "Swap QR 1 for 100 dh, then count on: 2 to 30, 70 to 100.", ["QR 1 = 100 dh.", "28 to 30: 2.", "30 to 100: 70.", "72 dh."],
          "Frame: “My change is 72 dh.”", "Use a 100 bead string.", "Writing QR 72. Response: “The change is in dirhams.”",
          say="“Count on to the next ten first.”", student="“It costs 28 dh. I pay QR 1. My change is 72 dh.”", tools=[NL(20, 100, [[28, 30, "+2"], [30, 100, "+70"]], 2)]),
    ],
    "wedo": [
        N("In this problem Joud pays QR 1.", "30 and 70 are a bond to 100.", ["QR 1 = 100 dh.", "30 + 70 = 100.", "70 dh."], "Partner A shopkeeper, B buyer.",
          "Use 10 dh coins.", "Writing 130. Response: “Change is less than you pay.”", tools=[CO((1,), (), "30 dh")]),
        N("In this problem Rami pays with QR 10.", "6 + 4 = 10, so the change is QR 4. No swap needed.", ["6 + 4 = 10.", "10 − 6 = 4.", "QR 4."],
          "Frame: “My change is QR 4.”", "Count on fingers from 6.", "Swapping into 1000 dh. Response: “Use the bond.”", tools=[CO((10,), (), "QR 6")]),
        N("In this problem we subtract in columns.", "100 − 45: exchange 1 hundred for 10 tens, then 1 ten for 10 ones.", ["Ones: 0 − 5? Exchange.", "10 − 5 = 5.", "Tens: 9 − 4 = 5.", "55 dh."],
          "Say “exchange”.", "Use base 10: 1 flat.", "Writing 65 or 145. Response: “Can we take 5 from 0?”", tools=[{"k": "column", "op": "-", "a": 100, "b": 45}]),
        N("In this problem we check Nouf.", "35 + 65 = 100, so the change is 65 dh: false.", ["35 to 40: 5.", "40 to 100: 60.", "65 dh. False."],
          "Frame: “False. The change is 65 dh.”", "Count on with coins.", "Saying true. Response: “Count on and check.”",
          reveals="Checks change by counting on.", tools=[NL(30, 100, [[35, 40, "+5"], [40, 100, "+60"]], 5)]),
    ],
    "youdo": [
        N("In this problem we pay QR 1.", "4 + 6 = 10, so 40 + 60 = 100.", ["QR 1 = 100 dh.", "40 + 60 = 100.", "60 dh."], "Frame: “My change is 60 dh.”",
          "Use 10 dh coins.", "Writing 140. Response: “Take away.”", tell="“QR 1 is 100 dh.”", tools=[CO((1,), (), "40 dh")]),
        N("In this problem we pay QR 10.", "8 + 2 = 10, so the change is QR 2.", ["8 + 2 = 10.", "QR 2."], "Frame: “My change is QR 2.”",
          "Count on fingers.", "Writing QR 18. Response: “Change is less.”", tell="“Use your bonds to 10.”", tools=[CO((10,), (), "QR 8")]),
        N("In this problem we count on.", "56 to 60 is 4; 60 to 100 is 40; 44.", ["Write 4 on the first jump.", "Write 40 on the second.", "4 + 40 = 44 dh."],
          "Frame: “My change is 44 dh.”", "Use a hundred square.", "Writing 54. Response: “60 to 100 is 4 tens.”", tell="“Jump to the next ten first.”",
          tools=[NL(50, 100, [[56, 60, "+4"], [60, 100, "+40"]], 2)]),
        N("In this problem we choose the change.", "72 to 80 is 8; 80 to 100 is 20; 28.", ["To 80: 8.", "To 100: 20.", "Circle 28 dh."], "Read each choice aloud.",
          "Use a number line.", "Circling 172 (added). Response: “Is change more than you pay?”", tell="“Work it out. Then circle.”", tools=[CO((1,), (), "72 dh")]),
        N("In this problem we subtract in columns.", "Exchange twice: 100 − 64 = 36.", ["Ones: exchange, 10 − 4 = 6.", "Tens: 9 − 6 = 3.", "36 dh."], "Say “exchange”.",
          "Use base 10.", "Writing 64 or 44. Response: “Start with the ones.”", tell="“Start with the ones.”", tools=[{"k": "column", "op": "-", "a": 100, "b": 64}]),
        N("In this problem Saad pays QR 50.", "5 − 4 = 1, so 50 − 40 = 10.", ["5 − 4 = 1.", "50 − 40 = 10.", "QR 10."], "Frame: “My change is QR 10.”",
          "Use notes.", "Writing QR 90. Response: “Take away.”", tell="“Use 5 − 4 to help.”", tools=[CO((50,), (), "QR 40")]),
        N("In this problem we check Eman.", "36 + 64 = 100, so the change is 64 dh, not 74: false.", ["36 to 40: 4.", "40 to 100: 60.", "64 dh. False."],
          "Frame: “False. The change is ___ because ___.”", "Count on with coins.", "Saying true. Response: “Count on from 36.”",
          tell="“Work it out first. Then check.”", reveals="Checks a claim. Skip if overloaded.", tools=[NL(30, 100, [[36, 40, "+4"], [40, 100, "+60"]], 2)]),
        N("In this problem Huda buys 2 things.", "Two steps: add the prices, then count on to 100.", ["36 + 18 = 54 dh.", "54 to 60: 6.", "60 to 100: 40.", "Change 46 dh."],
          "Frame: “The total is ___. The change is ___.”", "Draw a bar: 100 dh is the whole.", "Stopping at the total. Response: “What is the change?”",
          tell="“Step 1: add. Step 2: find the change.”", reveals="Plans 2 steps. Skip if overloaded.", tools=[CO((1,), (), "54 dh"), {"k": "barmodel", "mode": "partwhole", "whole": 100, "parts": [36, 18, "?"], "unit": "dh", "answer": 46}]),
    ],
    "exit": [
        N("In this problem Tariq spends 40 dh.", "60 dh.", ["QR 1 = 100 dh.", "100 − 40 = 60."], "Read the question aloud.", "Read aloud; no prompting.",
          "Writing QR 60. Note it.", reveals="Change from QR 1 with a bond to 100.", tools=[CO((1,), (), "40 dh"), NL(0, 100, [[40, 100, "+60"]])]),
        N("In this problem Amal pays QR 1.", "65 to 70 is 5; 70 to 100 is 30; 35.", ["To 70: 5.", "To 100: 30."], "Read the question aloud.", "Read aloud.",
          "Writing 45. Note it for tomorrow.", reveals="Counts on across a ten; answers in dirhams.", tools=[NL(60, 100, [[65, 70, "+5"], [70, 100, "+30"]], 5)]),
    ],
})
from defs._yb19 import keep_amounts
keep_amounts(L)
finish(L)

# 26 Nov (Tim): a visual / concrete support card on every problem and teacher wording + tools for each warm-up box.
from lessons import _gd  # noqa: E402


def S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return _gd(support=d)


def QR1(cost):
    """support card: change from QR 1 for a cost in dirhams, by swapping and counting on."""
    nxt = -(-cost // 10) * 10
    j = ([[cost, nxt, f"+{nxt - cost}"]] if nxt != cost else []) + [[nxt, 100, f"+{100 - nxt}"]]
    steps = [f"Swap QR 1 for 10 coins of 10 dh: 100 dh.", f"Pay {cost} dh: " + (f"give {cost // 10} coins of 10 dh." if cost % 10 == 0 else f"change 1 coin of 10 dh for 1 dh coins, give {cost} dh."),
             f"Count the coins left: {100 - cost} dh."]
    return S(steps, [f"Draw a number line from {cost} to 100.", "Jump to the next ten, then to 100." if nxt != cost else "Jump in tens to 100.", f"Add the jumps: {100 - cost} dh."],
             f"“{cost} and {100 - cost} make 100. The change is {100 - cost} dh.”", [CO((1,), (), f"{cost} dh"), NL(min(cost, nxt) // 10 * 10, 100, j, 5 if cost % 5 == 0 else 2)])


def QRN(note, cost):
    """support card: change from a riyal note with a bond."""
    return S([f"Lay {note} paper QR 1 notes in a row: QR {note}.", f"Take away {cost} for the cost.", f"Count the notes left: QR {note - cost}."],
             [f"Draw a bar: QR {note} is the whole.", f"Write {cost} in one part.", f"The other part is {note - cost}."],
             f"“{cost} + {note - cost} = {note}, so the change is QR {note - cost}.”", [CO((note,), (), f"QR {cost}"), {"k": "partwhole", "whole": note, "parts": [cost, "?"]}])


SUP = {
    "prereq": [
        S(["Lay a QR 1 note next to 10 coins of 10 dh.", "Count the coins in 10s: 100."], ["Draw a bar: QR 1 on top.", "Split it into 10 parts of 10 dh."], "“QR 1 has the same value as 100 dh.”", [CO((1,), (10,) * 10)]),
        S(["Take 6 ten rods: 60.", "Add rods until you have 10 rods: 4 more.", "4 rods is 40."], ["Draw a number line in 10s.", "Jump from 60 to 100: 40."], "“6 + 4 = 10, so 60 + 40 = 100.”", [NL(0, 100, [[60, 100, "+40"]]), {"k": "bundles", "tens": 6, "ones": 0}]),
        S(["Take 10 ten rods: 100.", "Take away 6 rods.", "Count the rods left: 40."], ["Draw a number line in 10s.", "Jump back 60 from 100: land on 40."], "“60 and 40 make 100, so 100 − 60 = 40.”", [NL(0, 100, [[100, 40, "−60"]])]),
    ],
    "ido": [
        S(["Make 70 dh with play coins: 50, 10, 10.", "Pay 63 dh: swap 1 coin of 10 dh for 1 dh coins.", "Count what is left: 7 dh."], ["Draw a number line from 63 to 70.", "Count the jumps: 7."],
          "“The money left is the change. 63 and 7 make 70.”", [CO((), (50, 10, 10), "63 dh"), NL(60, 70, [[63, 70, "+7"]], 1)]),
        QR1(28)],
    "wedo": [QR1(30), QRN(10, 6),
             S(["Show 100 with 1 hundred flat.", "Exchange the flat for 10 rods, then 1 rod for 10 cubes.", "Take away 4 rods and 5 cubes: 5 rods and 5 cubes are left."],
               ["Write 100 − 45 in columns.", "Show each exchange with a small number.", "Check: 45 + 55 = 100."], "“We exchange so there are ones to take away.”",
               [{"k": "column", "op": "-", "a": 100, "b": 45}, {"k": "bundles", "tens": 10, "ones": 0}]),
             QR1(35)],
    "youdo": [QR1(40), QRN(10, 8), QR1(56), QR1(72),
              S(["Show 100 with 10 rods. Exchange 1 rod for 10 cubes.", "Take away 6 rods and 4 cubes.", "Count what is left: 3 rods and 6 cubes: 36."],
                ["Write 100 − 64 in columns.", "Check: 64 + 36 = 100."], "“We exchange so there are ones to take away.”", [{"k": "column", "op": "-", "a": 100, "b": 64}]),
              S(["Lay 5 paper QR 10 notes: QR 50.", "Take away 4 notes for the book.", "1 note is left: QR 10."], ["Draw a bar of 50 in 5 parts of 10.", "Cross out 4 parts."],
                "“5 − 4 = 1, so 5 tens − 4 tens = 1 ten: QR 10.”", [CO((50,), (), "QR 40"), {"k": "partwhole", "whole": 50, "parts": [40, "?"]}]),
              QR1(36),
              S(["Put out 36 dh and 18 dh in play coins.", "Count them together: 54 dh.", "Make 100 dh; take 54 dh away: 46 dh left."], ["Draw a bar of 100: parts 36, 18 and the change.", "36 + 18 = 54. 54 to 60 is 6, 60 to 100 is 40."],
                "“First find the total. Then find the change from 100.”", [{"k": "barmodel", "mode": "partwhole", "whole": 100, "parts": [36, 18, "?"], "unit": "dh", "answer": 46}, NL(50, 100, [[54, 60, "+6"], [60, 100, "+40"]], 2)])],
    "exit": [QR1(40), QR1(65)],
}
for sec in SUP:
    assert len(SUP[sec]) == len(L[sec]), sec
    for p, c in zip(L[sec], SUP[sec]): p["guide"] = p["guide"] + c

L["warm4_guides"] = [
    _gd(intro="In this box we take 5 from 12.", steps=["Start at 12.", "Take 2 to get to 10.", "Take 3 more: 7."], point="12 − 5: take 2 to make 10, then 3 more. 5 is 2 and 3.",
        ell="Frame: “12 − 5 = 7.”", tier2="Give 12 counters on 2 ten frames.", watch="Answering 8. Response: “Say the numbers you jump to.”", tools=[{"k": "tenframe", "count": 10, "count2": 2}],
        support=dict(concrete=["Put 12 counters on 2 ten frames: 10 and 2.", "Take away the 2, then 3 from the full frame.", "Count what is left: 7."], visual=["Draw a number line 5 to 12.", "Jump back 2 to 10, then 3 to 7."],
                     say="“Back to 10 first, then the rest.”", tools=[{"k": "tenframe", "count": 10, "count2": 2}, {"k": "numberline", "from": 5, "to": 13, "jumps": [[12, 10, "−2"], [10, 7, "−3"]]}])),
    _gd(intro="In this box we read half past 4.", steps=["The long hand points to 6: half past.", "The short hand is past 4.", "Write 4."], point="At half past, the long hand has gone half way around from 12.",
        ell="Frame: “It is half past 4.”", tier2="Use a geared clock.", watch="Writing 6 (the long hand). Response: “The short hand tells the hour.”", tools=[{"k": "clock", "time": "4:30"}],
        support=dict(concrete=["Set a geared clock to 4 o'clock.", "Turn the long hand half way around to 6.", "The short hand moves half way to 5."], visual=["Draw a clock. Shade the half the long hand went around."],
                     say="“Half past 4 is half an hour after 4 o'clock.”", tools=[{"k": "clock", "time": "4:00", "to": "4:30"}])),
    _gd(intro="In this box we count in 10s.", steps=["Read 30, 40, 50.", "10 more: 60.", "10 more: 70."], point="Counting in 10s adds 1 ten each time.",
        ell="Count aloud together with a clap on each number.", tier2="Lay down ten rods.", watch="Writing 51, 52. Response: “We count in 10s.”", tools=[{"k": "hundred", "multiples": 10}],
        support=dict(concrete=["Lay down 5 ten rods: 50.", "Add 1 rod: 60. Add 1 more: 70."], visual=["Point down the 10s column of a 100 square.", "50, 60, 70."],
                     say="“1 more ten each time.”", tools=[{"k": "bundles", "tens": 7, "ones": 0}, {"k": "hundred", "multiples": 10}])),
    _gd(intro="In this box we find half of 14.", steps=["Share 14 onto 2 plates.", "1 each, again and again.", "7 on each plate."], point="Half is 1 of 2 equal groups: 7 + 7 = 14.",
        ell="Frame: “Half of 14 is 7.”", tier2="Give 14 cubes and 2 plates.", watch="Writing 12 (taking 2 away). Response: “Share into 2 equal groups.”",
        tools=[{"k": "equalgroups", "groups": 2, "each": 7, "total": 14}],
        support=dict(concrete=["Take 14 cubes and 2 plates.", "Deal 1 to each plate until none are left.", "Count 1 plate: 7."], visual=["Draw 14 dots in 2 rows of 7.", "Ring 1 row."],
                     say="“Double 7 is 14, so half of 14 is 7.”", tools=[{"k": "equalgroups", "groups": 2, "each": 7, "total": 14}])),
]
for w, g in zip(L["warm4"], L["warm4_guides"]): w["guide"] = g

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 1 CCSS: Giving change is money, Grade 2 (2.MD.C.8)."

# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 12 − 5 on your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): 7', tool={'k': 'tenframe', 'count': 10, 'count2': 2}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'clock', 'time': '4:30'}),
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': 'Show the 1st missing number.', 'choices': [59, 60, 61], 'answer': 60, 'card': 'number'}, {'prompt': 'Show the 2nd missing number.', 'choices': [69, 70, 71], 'answer': 70, 'card': 'number'}], correct_when='Says 60 and 70 (or holds up the cards): 60, 70', tool={'k': 'hundred', 'multiples': 10}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): 7', tool={'k': 'equalgroups', 'groups': 2, 'each': 7, 'total': 14}),
    ],
    "prereq": [
        dict(mode='tap', card='word', prompt='Point to the right amount.', choices=['90 dh', '100 dh', '110 dh'], answer='100 dh', correct_when='Points to or taps 100 dh: 100 dh', tool={'k': 'coins', 'bills': [1], 'coins': [10, 10, 10, 10, 10, 10, 10, 10, 10, 10]}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[39, 40, 41], answer=40, correct_when='Shows 40 (the number cards): 40', tool={'k': 'numberline', 'from': 0, 'to': 100, 'step': 10, 'labels': 'all', 'jumps': [[60, 100, '+40']]}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 100 − 60 with your number cards.', choices=[39, 40, 41], answer=40, correct_when='Shows 40 (the number cards): 40', tool={'k': 'numberline', 'from': 0, 'to': 100, 'step': 10, 'labels': 'all', 'jumps': [[100, 60, '−40']]}),
    ],
    "ido": [
        dict(mode='tap', card='word', prompt='Point to the right amount.', choices=['6 dh', '7 dh', '8 dh'], answer='7 dh', correct_when='Points to or taps 7 dh: 7 dh', tool={'k': 'coins', 'bills': [], 'coins': [50, 10, 10], 'price': '63 dh'}),
        dict(mode='tap', card='word', prompt='Point to the right amount.', choices=['71 dh', '72 dh', '73 dh'], answer='72 dh', correct_when='Points to or taps 72 dh: 72 dh', tool={'k': 'numberline', 'from': 20, 'to': 100, 'step': 2, 'labels': 'all', 'jumps': [[28, 30, '+2'], [30, 100, '+70']]}),
    ],
    "wedo": [
        dict(mode='tap', card='word', prompt='Point to the right amount.', choices=['69 dh', '70 dh', '71 dh'], answer='70 dh', correct_when='Points to or taps 70 dh: 70 dh', tool={'k': 'coins', 'bills': [1], 'coins': [], 'price': '30 dh'}),
        dict(mode='tap', card='word', prompt='Point to the right amount.', choices=['QR 3', 'QR 4', 'QR 5'], answer='QR 4', correct_when='Points to or taps QR 4: QR 4', tool={'k': 'coins', 'bills': [10], 'coins': [], 'price': 'QR 6'}),
        dict(mode='tap', card='word', prompt='Point to the right amount.', choices=['54 dh', '55 dh', '56 dh'], answer='55 dh', correct_when='Points to or taps 55 dh: 55 dh', tool={'k': 'bundles', 'tens': 10, 'ones': 0}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='false', correct_when='Shows false: False. 35 + 65 = 100, so the change is 65 dh.', tool={'k': 'numberline', 'from': 30, 'to': 100, 'step': 5, 'labels': 'all', 'jumps': [[35, 40, '+5'], [40, 100, '+60']]}),
    ],
    "youdo": [
        dict(mode='tap', card='word', prompt='Point to the right amount.', choices=['59 dh', '60 dh', '61 dh'], answer='60 dh', correct_when='Points to or taps 60 dh: 60 dh', tool={'k': 'coins', 'bills': [1], 'coins': [], 'price': '40 dh'}),
        dict(mode='tap', card='word', prompt='Point to the right amount.', choices=['QR 1', 'QR 2', 'QR 3'], answer='QR 2', correct_when='Points to or taps QR 2: QR 2', tool={'k': 'coins', 'bills': [10], 'coins': [], 'price': 'QR 8'}),
        dict(mode='tap', card='word', prompt='Point to the right amount.', choices=['43 dh', '44 dh', '45 dh'], answer='44 dh', correct_when='Points to or taps 44 dh: 44 dh', tool={'k': 'numberline', 'from': 50, 'to': 100, 'step': 2, 'labels': 'all', 'jumps': [[56, 60, '+4'], [60, 100, '+40']]}),
        dict(mode='tap', card='word', prompt='Point to the right one.', choices=['28 dh', '38 dh', '172 dh'], answer='28 dh', correct_when='Points to or taps 28 dh: a) 28 dh', tool={'k': 'coins', 'bills': [1], 'coins': [], 'price': '72 dh'}),
        dict(mode='tap', card='word', prompt='Point to the right amount.', choices=['35 dh', '36 dh', '37 dh'], answer='36 dh', correct_when='Points to or taps 36 dh: 36 dh'),
        dict(mode='tap', card='word', prompt='Point to the right amount.', choices=['QR 9', 'QR 10', 'QR 11'], answer='QR 10', correct_when='Points to or taps QR 10: QR 10', tool={'k': 'coins', 'bills': [50], 'coins': [], 'price': 'QR 40'}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='false', correct_when='Shows false: False. 36 + 64 = 100, so the change is 64 dh.', tool={'k': 'numberline', 'from': 30, 'to': 100, 'step': 2, 'labels': 'all', 'jumps': [[36, 40, '+4'], [40, 100, '+60']]}),
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': 'Total ___ dh.', 'choices': [53, 54, 55], 'answer': 54, 'card': 'number'}, {'prompt': 'Change ___ dh.', 'choices': [45, 46, 47], 'answer': 46, 'card': 'number'}], correct_when='Says it (or points while the adult says it): Total 54 dh. Change 46 dh.', tool={'k': 'coins', 'bills': [1], 'coins': [], 'price': '54 dh'}),
    ],
    "exit": [
        dict(mode='tap', card='word', prompt='Point to the right amount.', choices=['59 dh', '60 dh', '61 dh'], answer='60 dh', correct_when='Points to or taps 60 dh: 60 dh', tool={'k': 'coins', 'bills': [1], 'coins': [], 'price': '40 dh'}),
        dict(mode='tap', card='word', prompt='Point to the right amount.', choices=['34 dh', '35 dh', '36 dh'], answer='35 dh', correct_when='Points to or taps 35 dh: 35 dh', tool={'k': 'numberline', 'from': 60, 'to': 100, 'step': 5, 'labels': 'all', 'jumps': [[65, 70, '+5'], [70, 100, '+30']]}),
    ],
})

# ---------- L3 word problems (Tim, 11 Dec): Read, Circle, Draw, Write, Solve; G1 reads as a class echo. The change is
# a missing part (cost + ? = what we pay), so M12: count on in small jumps when it is 8 or less, otherwise the inverse
# in columns, checked by adding back ----------
import defs._wordprob as WP  # noqa: E402
_g = "g1"
Q1 = ["QR 1 is 100 dh."]
_chg = lambda c, w, circ, pre=(): dict(steps=WP.mis(_g, c, w, "Take away", circ, pre, "Point to the change."))
WP.rcdws(L, {}, {
    ("ido", 0): _chg(63, 70, "63 dh", ["Count Ali's money: 70 dh."]),
    ("ido", 1): _chg(28, 100, "28 dh and QR 1", Q1),
    ("wedo", 0): _chg(30, 100, "30 dh and QR 1", Q1),
    ("wedo", 1): _chg(6, 10, "QR 6 and QR 10"),
    ("wedo", 2): _chg(45, 100, "45 dh and QR 1", Q1),
    ("wedo", 3): dict(steps=WP.mis(_g, 35, 100, "Take away", "35 dh and QR 1", Q1) + ["False: the change is 65 dh."]),
    ("youdo", 0): _chg(40, 100, "40 dh and QR 1", Q1),
    ("youdo", 1): _chg(8, 10, "QR 8 and QR 10"),
    ("youdo", 2): dict(steps=WP.R(_g, "56 dh and QR 1", *Q1, "Draw a Take away bar.", "Write 56 + ? = 100.",
                                  "Count on: 56 + 4 = 60.", "Count on: 60 + 40 = 100.", "Solve: 4 + 40 = 44 dh.",
                                  "Why? Point to the change.")),
    ("youdo", 3): _chg(72, 100, "72 dh and QR 1", Q1),
    ("youdo", 4): _chg(64, 100, "64 dh and QR 1", Q1),
    ("youdo", 5): _chg(40, 50, "QR 40 and QR 50"),
    ("youdo", 6): dict(steps=WP.mis(_g, 36, 100, "Take away", "36 dh and QR 1", Q1) + ["False: the change is 64 dh."]),
    ("youdo", 7): dict(steps=WP.R(_g, "36, 18 and QR 1", *Q1, "Draw a Put together bar.", "Step 1: 36 + 18 = 54.",
                                  "Draw a Take away bar.", "Step 2: 100 − 54 = 46.", "Why? Point to the change.")),
    ("exit", 0): _chg(40, 100, "QR 1 and 40 dh", Q1),
    ("exit", 1): dict(steps=WP.R(_g, "65 dh and QR 1", *Q1, "Draw a Take away bar.", "Write 65 + ? = 100.",
                                 "Count on: 65 + 5 = 70.", "Count on: 70 + 30 = 100.", "Solve: 5 + 30 = 35 dh.",
                                 "Why? Point to the change.")),
})
WP.learn(L, _g, "Read, Circle, Draw, Write, Solve.<br>QR 1 is 100 dh.<br>Cost + change = what we pay.")
WP.vpics(L)
