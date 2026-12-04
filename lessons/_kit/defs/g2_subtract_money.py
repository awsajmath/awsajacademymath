"""Grade 2 · Subtract money (site title "Subtract money (US: dollars & cents)").
Sources: WRM Y3 Summer Block 2 (Money) Step 4 teaching slides, worksheet, answers, true or false, TA pre-teach and its
Guide D teaching guide (Curriculum Hub). Money is Qatari, not US (Tim, 24 Nov): plain riyal (QR) notes and dirham coins,
amounts written "QR 5 and 20 dh" (riyals and dirhams kept apart, like the WRM pounds and pence; 100 dh = QR 1).
Pictures redrawn: notes and coins, price tags, bar models and number lines that count back or count on.
CCSS test formats added: column subtraction (dirhams), 3-option multiple choice, true or false with "Explain why",
a multi-step word problem with its own grid. Year build yb44 (24 Nov)."""
import svg
from lessons import lines
from defs._yb19 import (gd, N, attach, finish_warm, guide, big, fr, pick, wq, Wm, calc, TF, choices,
                        shop, keep_amounts, QD2, bar2, money_svg, col_sum, col, F, INK)

M = lambda notes=(), coins=(): money_svg(notes=list(notes), coins=list(coins))
RED, BLUE = "#c0392b", "#1f4e8c"


def diffq(a, b):
    """a money subtraction on 2 lines so it never runs past the cell: 'a −', 'b =', then 'QR [] and [] dh'."""
    return fr(f"{a} −") + fr(f"{b} =") + QD2


def mline(points, jumps, w=560, fs=20):
    """a money number line. points: [(x 0..1, "label")]; a label with " and " goes on 2 lines; "?" = an empty box.
    jumps: [(i, j, "label", up)] arcs from point i to point j (red = count back, blue = count on)."""
    y0, L = 120, w - 40
    X = lambda t: 20 + t * L
    b = f'<line x1="10" y1="{y0}" x2="{w-10}" y2="{y0}" stroke="{INK}" stroke-width="3"/>'
    write = False
    for t, lab in points:
        x = X(t)
        b += f'<line x1="{x}" y1="{y0-12}" x2="{x}" y2="{y0+12}" stroke="{INK}" stroke-width="2.6"/>'
        if lab == "?":
            write = True
            b += f'<rect x="{x-48}" y="{y0+18}" width="96" height="56" fill="white" stroke="{INK}" stroke-width="2"/>'
            continue
        parts = lab.split(" and ")
        parts = [parts[0] + " and", parts[1]] if len(parts) == 2 else parts
        for k, s in enumerate(parts):
            b += f'<text x="{x}" y="{y0+36+k*(fs+4)}" {F} font-size="{fs}" font-weight="700" text-anchor="middle">{s}</text>'
    for i, j, lab, back in jumps:
        x1, x2 = X(points[i][0]), X(points[j][0])
        c = RED if back else BLUE
        hgt = min(80, 30 + abs(x2 - x1) * 0.25)
        b += (f'<path d="M{x1},{y0-6} Q{(x1+x2)/2},{y0-6-2*hgt} {x2},{y0-6}" fill="none" stroke="{c}" stroke-width="2.6"/>'
              f'<polygon points="{x2},{y0-4} {x2-6 if x2 > x1 else x2+6},{y0-16} {x2+5 if x2 > x1 else x2-5},{y0-14}" fill="{c}"/>'
              f'<text x="{(x1+x2)/2}" y="{y0-hgt-14}" {F} font-size="{fs}" font-weight="700" fill="{c}" text-anchor="middle">{lab}</text>')
    out = svg._svg(w, y0 + 36 + 2 * (fs + 4), b)
    return out.replace('<svg ', '<svg data-write="1" ', 1) if write else out


WARM4 = [
    calc("90 − 30 =", "60", "Subtraction", "fluency"),
    Wm(wq("How much money?", M((2,), (50, 10)), "QR {B} and {B} dh"), "QR 2 and 60 dh", "How much money? QR 2, 50 dh, 10 dh", "Money", "last week"),
    calc("100 − 35 =", "65", "Number bonds", "last month"),
    calc("6 × 5 =", "30", "Multiplication", "last term"),
]

L = dict(
    id="G2_Subtract_money", warm_h=30, check_h=46,
    tools=["coins", "barmodel", "numberline", "column"],
    grade="Grade 2",
    title="Subtract money (riyals and dirhams)",
    slug="g2-subtract-money-us-dollars-cents",  # old title "Subtract money (US: dollars & cents)": the slug keeps the live URL
    ican="I can subtract amounts of money in riyals and dirhams.",
    ccss="2.MD.C.8",
    wrm="WRM Year 3 · Summer Block 2 · Step 4",
    prereq=[
        dict(q=big("100 − 40 = {B}"), a="60", slide="100 − 40 = ___", calc=True),
        dict(q=wq("How many dirhams make 1 riyal?", M((1,)), "QR 1 = {B} dh"), a="100 dh", slide="How many dirhams make 1 riyal? QR 1 = ___ dh"),
        dict(q=big("QR 7 − QR 3 = QR {B}"), a="QR 4", slide="QR 7 − QR 3 = QR ___"),
    ],
    intro=dict(
        vocab=[("subtract", "take away; find what is left"), ("exchange", "swap QR 1 for 100 dh"), ("difference", "how much more one amount is")],
        svg=bar2(["QR 2 and 10 dh", "QR 3 and 40 dh"], whole="QR 5 and 50 dh"),
        rule="Subtract the riyals. Subtract the dirhams. QR 5 − QR 2 = QR 3. 50 dh − 10 dh = 40 dh. QR 3 and 40 dh is left.",
        stem="QR ___ − QR ___ = QR ___. ___ dh − ___ dh = ___ dh. The difference is QR ___ and ___ dh.",
    ),
    ido=[
        dict(prompt="Subtract the money.", svg=M((5,), (50,)), work=diffq("QR 5 and 50 dh", "QR 2 and 10 dh"), a="QR 3 and 40 dh",
             notes="Riyals: 5 − 2 = 3. Dirhams: 50 − 10 = 40. QR 3 and 40 dh is left."),
        dict(prompt="Subtract the money.", svg=M((6,), (10, 10)), work=diffq("QR 6 and 20 dh", "QR 2 and 50 dh"), a="QR 3 and 70 dh",
             notes="Riyals: 6 − 2 = 4. Dirhams: 20 − 50? Not enough. Exchange QR 1 for 100 dh: QR 3 and 120 dh. 120 − 50 = 70. QR 3 and 70 dh."),
        dict(prompt="Count on to find the difference. QR 5 − QR 3 and 65 dh",
             svg=mline([(0.05, "QR 3 and 65 dh"), (0.3, "QR 4"), (0.95, "QR 5")], [(0, 1, "+35 dh", False), (1, 2, "+QR 1", False)]),
             work=QD2, a="QR 1 and 35 dh", notes="Count on from QR 3 and 65 dh: + 35 dh makes QR 4, + QR 1 makes QR 5. Jumps: QR 1 and 35 dh."),
    ],
    wedo=[
        dict(prompt="Count back on the number line. Write the answer. QR 8 − QR 5 and 75 dh",
             svg=mline([(0.05, "?"), (0.25, "QR 3"), (0.95, "QR 8")], [(2, 1, "−QR 5", True), (1, 0, "−75 dh", True)]),
             work=QD2, a="QR 2 and 25 dh", notes="Count back QR 5 from QR 8: QR 3. Count back 75 dh from QR 3: QR 2 and 25 dh."),
        dict(prompt="Omar has QR 4 and 80 dh. He buys a cap. How much money is left?", svg=shop([("cap", "QR 2 and 65 dh")], s=110, fs=26),
             work=QD2, a="QR 2 and 15 dh", notes="Left means subtract. Riyals: 4 − 2 = 2. Dirhams: 80 − 65 = 15."),
        dict(prompt="Subtract the money.", work=diffq("QR 3 and 50 dh", "QR 1 and 60 dh"), a="QR 1 and 90 dh",
             notes="50 − 60: not enough dirhams. Exchange QR 1: QR 2 and 150 dh. Riyals: 2 − 1 = 1. Dirhams: 150 − 60 = 90."),
    ],
    youdo=[
        dict(stars=1, prompt="Subtract the money.", work=diffq("QR 7 and 90 dh", "QR 4 and 40 dh"), a="QR 3 and 50 dh"),
        dict(stars=1, prompt="Sara has this money. She puts QR 2 and 50 dh in her money box. How much is left?",
             svg=M((1, 1, 1, 1, 1), (50, 25)), work=QD2, a="QR 3 and 25 dh"),
        dict(stars=1, prompt="Subtract in columns. 85 dh − 37 dh", work=col_sum(85, 37, "-"), a="48 dh"),
        dict(stars=2, prompt="Complete the bar model. Write the missing part.", svg=bar2(["QR 7 and 96 dh", "?"], whole="QR 8 and 86 dh", w=330, h=62, fs=24),
             work=fr("{S} dh"), a="90 dh"),
        dict(stars=2, prompt="QR 3 and 50 dh − QR 1 and 60 dh. Circle the answer.",
             work=choices(["QR 2 and 10 dh", "QR 1 and 90 dh", "QR 2 and 90 dh"]), a="QR 1 and 90 dh"),
        dict(stars=2, prompt="True or false? QR 6 − QR 2 and 40 dh = QR 4 and 40 dh. Explain why.",
             work=TF + fr("because") + lines(1), a="False. QR 6 − QR 2 and 40 dh = QR 3 and 60 dh."),
        dict(stars=3, prompt="Huda has QR 10. She buys a book for QR 4 and 50 dh. She buys juice for QR 2 and 25 dh. How much money is left?",
             work=QD2, a="QR 3 and 25 dh", multistep=True),
        dict(stars=3, prompt="Find the difference: QR 5 and QR 4 and 85 dh. Count on or count back? Explain.",
             work=fr("{S} dh") + fr(pick("count on", "count back")) + lines(1), a="15 dh. Count on: the amounts are close."),
    ],
    exit=[
        dict(wide=True, prompt="Subtract the money.", work=diffq("QR 6 and 75 dh", "QR 2 and 40 dh"), a="QR 4 and 35 dh"),
        dict(wide=True, prompt="Ali has QR 4 and 80 dh. He spends QR 1 and 90 dh. How much is left?", work=QD2, a="QR 2 and 90 dh", multistep=False),
    ],
)
L["student_intro"] = "In this lesson we will subtract amounts of money. We subtract the riyals, then the dirhams."
finish_warm(L, WARM4, "Use rods for 90 − 30; count coins from the biggest; use a bead string for 100 − 35; count in 5s.")

L["guide_src"] = "Guide D · WRM Y3 · Summer · Block 2 · Step 4 · Subtract money"
L["guide_url"] = "https://drive.google.com/file/d/1AuLIng7dh0V7sRR26O3B6JHPi0u4qS1P/view"
L["guide"] = guide(
    one="To subtract money we subtract the riyals, then the dirhams (exchange QR 1 for 100 dh when the dirhams are too few), or count on or back on a number line: “The difference is QR ___ and ___ dh.”",
    dnm="riyals from riyals and dirhams from dirhams. Not enough dirhams? Exchange QR 1 for 100 dh first; never take the smaller digit from the bigger.",
    model="Plain QR notes and dirham coins on a part-whole mat, a bar model, then a number line that counts back or counts on.",
    avoid="“Bigger minus smaller” in the dirhams (20 − 50 written as 30). Saying “borrow”: say “exchange”. Decimal points (QR 3.20 is for Grade 3).",
    strands=["subtraction (fluency)", "money (last week)", "number bonds (last month)", "multiplication (last term)"],
    checks=["100 − 40 = 60.", "QR 1 = 100 dh.", "QR 7 − QR 3 = QR 4."],
    gate="if bonds to 100 or QR 1 = 100 dh are shaky, exchange fails: run the instructional assistant pre-teach (subtract riyals only, then dirhams only, with real coins).",
    vocab=[("subtract", "take away; find what is left"), ("exchange", "swap QR 1 for 100 dh"), ("difference", "how much more one amount is")],
    words=["“Subtract the riyals first. How many riyals are left?”", "“Now the dirhams. Are there enough dirhams?”",
           "“Not enough? Exchange QR 1 for 100 dh.”", "“Count on or count back: which is easier here? Why?”"],
    routine="Read the whole and the part, subtract riyals, subtract dirhams (exchange if needed), say the answer.",
    route=["Make QR 5 and 50 dh with a note and a coin.", "Take QR 2, then 10 dh: QR 3 and 40 dh.",
           "QR 6 and 20 dh − QR 2 and 50 dh: not enough dirhams.", "Exchange QR 1 for 100 dh: QR 3 and 120 dh. 120 − 50 = 70.",
           "Count on from QR 3 and 65 dh to QR 5: + 35 dh, + QR 1."],
    ido_watch=["<b>Writes 30 dh for 20 − 50:</b> “Are there 50 dirhams to take? Exchange first.”",
               "<b>Forgets the riyal after exchanging:</b> “You swapped QR 1. How many riyals now?”"],
    talk="Partner A subtracts the riyals, partner B the dirhams. Together say “The difference is ___.” Swap.",
    wedo_watch=["<b>Counts back the wrong way:</b> “Take away: jump to the left.”", "<b>Adds the 2 prices:</b> “Left means subtract.”"],
    stuck="Use real plain notes and coins: take the part away, exchange a QR 1 note for 100 dh of coins when needed.",
    indep="Check every student's first ★ problem within 2 minutes. Keep notes, coins and number lines on the tables. Read each question aloud.",
    skip="Protect: subtract with no exchange. Leave the ★★★ problems until subtracting is secure.",
    exits=["QR 4 and 35 dh: subtracts riyals and dirhams.", "QR 2 and 90 dh: exchanges QR 1 for 100 dh."],
    show="Show QR 3 and 50 dh − QR 1 and 60 dh = QR 2 and 10 dh. “Is this right? Why not?” (50 − 60: exchange; QR 1 and 90 dh.)",
    stems="“QR ___ − QR ___ = QR ___.” “___ dh − ___ dh = ___ dh.” “I exchanged QR 1 for 100 dh.”",
    support="Plain QR notes, dirham coins, part-whole mats and 0 to 100 number lines on the tables.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: subtract, exchange, difference.",
                      point="We subtract riyals from riyals and dirhams from dirhams. When the dirhams are too few, we exchange QR 1 for 100 dh. The bar shows the whole and the 2 parts.",
                      ell="Take a coin away: “subtract”. Swap a note for coins: “exchange”. Hold 2 amounts apart: “difference”. Students echo.",
                      student="“QR 5 − QR 2 = QR 3. 50 dh − 10 dh = 40 dh. QR 3 and 40 dh is left.” Choral, partner, alone.",
                      tier2="Make QR 5 and 50 dh with a note and a coin. Take away QR 2, then 10 dh. Count what is left.")

C = lambda bills=(), coins=(), **k: {"k": "coins", "bills": list(bills), "coins": list(coins), **k}
PW = lambda whole, a, b="?": {"k": "barmodel", "mode": "partwhole", "whole": whole, "parts": [a, b], "unit": "QR"}
NL = lambda a, b, jumps: {"k": "numberline", "from": a, "to": b, "step": 1, "labels": "ends", "jumps": jumps}
attach(L, {
    "prereq": [
        N("In this problem we use a bond to 100.", "40 and 60 make 100, so 100 − 40 = 60.", ["Start at 100.", "Take 4 tens.", "6 tens are left: 60."],
          "Frame: “100 − 40 = 60.”", "Use a bead string of 100.", "Writing 70 (counts the start). Response: “Count the jumps: 40.”",
          tools=[NL(0, 100, [[100, 60, "−40"]])]),
        N("In this problem we exchange a riyal.", "1 riyal is worth 100 dirhams.", ["Look at the QR 1 note.", "Say “QR 1 is 100 dh.”", "Write 100."],
          "Hold up a note and coins: “QR 1 = 100 dh.”", "Swap a QR 1 note for two 50 dh coins.", "Writing 1 or 10. Response: “How many dirhams?”",
          tools=[C((1,), (50, 50))]),
        N("In this problem we subtract riyals.", "7 riyals take away 3 riyals leaves 4 riyals.", ["Start at 7.", "Count back 3.", "QR 4."],
          "Frame: “QR 7 − QR 3 = QR 4.”", "Take 3 notes away from 7.", "Writing QR 10 (adds). Response: “Take away: fewer.”",
          stuck="Gate: if this is not secure, run the instructional assistant pre-teach first.", tools=[C((1, 1, 1, 1, 1, 1, 1))]),
    ],
    "ido": [
        N("In this problem we subtract 2 amounts.", "Subtract riyals from riyals, dirhams from dirhams.", ["Riyals: 5 − 2 = 3.", "Dirhams: 50 − 10 = 40.", "QR 3 and 40 dh."],
          "Point to “QR” and “dh” in each amount.", "Make QR 5 and 50 dh with a note and a coin. Take away QR 2 and 10 dh.",
          "Writing QR 3 and 60 dh (adds the dirhams). Response: “Take away 10.”",
          say="“Subtract the riyals. Then the dirhams.”", student="“QR 3 and 40 dh is left.”", tools=[C((5,), (50,)), PW("QR 5 and 50 dh", "QR 2 and 10 dh")]),
        N("In this problem there are not enough dirhams.", "20 dh is less than 50 dh, so we exchange QR 1 for 100 dh: now 120 dh.",
          ["Riyals first: we need dirhams, so exchange.", "QR 6 and 20 dh = QR 5 and 120 dh.", "Riyals: 5 − 2 = 3.", "Dirhams: 120 − 50 = 70.", "QR 3 and 70 dh."],
          "Pre-teach “exchange” = swap. Frame: “I exchanged QR 1 for 100 dh.”", "Swap a QR 1 note for two 50 dh coins on the mat.",
          "Writing 30 dh (50 − 20). Response: “Are there 50 dirhams to take away?”", student="“The answer is QR 3 and 70 dh.”", tools=[C((5, 1), (10, 10))]),
        N("In this problem we count on.", "The amounts are close, so count on from the smaller to the bigger: the jumps are the difference.",
          ["Start at QR 3 and 65 dh.", "+ 35 dh to QR 4.", "+ QR 1 to QR 5.", "Add the jumps: QR 1 and 35 dh."],
          "Frame: “The difference is QR 1 and 35 dh.”", "Count on with coins: 35 dh, then a QR 1 note.", "Writing QR 2 and 35 dh. Response: “Add only the jumps.”",
          tools=[NL(3, 5, [[3.65, 4, "+35 dh"], [4, 5, "+QR 1"]])]),
    ],
    "wedo": [
        N("In this problem we count back.", "Take away the riyals, then the dirhams: QR 8 − QR 5 = QR 3, QR 3 − 75 dh = QR 2 and 25 dh.",
          ["Jump back QR 5: QR 3.", "Jump back 75 dh.", "QR 3 is QR 2 and 100 dh. 100 − 75 = 25.", "QR 2 and 25 dh."],
          "Frame: “I count back ___.”", "Use coins for the 75 dh jump.", "Writing QR 3 and 75 dh. Response: “Back means less.”",
          tools=[NL(2, 8, [[8, 3, "−QR 5"], [3, 2.25, "−75 dh"]])]),
        N("In this problem Omar buys a cap.", "Left means subtract the price from his money.", ["Riyals: 4 − 2 = 2.", "Dirhams: 80 − 65 = 15.", "QR 2 and 15 dh."],
          "Pre-teach “left” = still there.", "Act it out with notes and coins.", "Adding the price. Response: “He spends money: less is left.”",
          tools=[C((1, 1, 1, 1), (50, 25, 5)), PW("QR 4 and 80 dh", "QR 2 and 65 dh")]),
        N("In this problem we exchange.", "50 dh is less than 60 dh, so exchange QR 1: QR 2 and 150 dh.", ["Exchange: QR 2 and 150 dh.", "Riyals: 2 − 1 = 1.", "Dirhams: 150 − 60 = 90.", "QR 1 and 90 dh."],
          "Frame: “I exchanged QR 1 for 100 dh.”", "Swap a note for coins.", "Writing QR 2 and 10 dh (60 − 50). Response: “Is there enough to take 60?”",
          tools=[C((1, 1, 1), (50,))]),
    ],
    "youdo": [
        N("In this problem we subtract 2 amounts.", "No exchange: riyals 7 − 4, dirhams 90 − 40.", ["Riyals: 3.", "Dirhams: 50.", "QR 3 and 50 dh."],
          "Say each part aloud.", "Use notes and coins.", "Writing QR 11 (adds). Response: “Take away.”", tell="“Riyals first. Then dirhams.”",
          tools=[PW("QR 7 and 90 dh", "QR 4 and 40 dh")]),
        N("In this problem Sara saves some money.", "Count her money: QR 5 and 75 dh. Take away QR 2 and 50 dh.", ["Count: QR 5 and 75 dh.", "Riyals: 5 − 2 = 3.", "Dirhams: 75 − 50 = 25.", "QR 3 and 25 dh."],
          "Pre-teach “money box”.", "Move the coins she saves away.", "Writing QR 8 and 25 dh (adds). Response: “She puts money away: less is left.”",
          tell="“Count the money first. Then take away.”", tools=[C((1, 1, 1, 1, 1), (50, 25))]),
        N("In this problem we subtract in columns.", "5 ones take 7 ones: not enough, so exchange 1 ten for 10 ones: 15 − 7 = 8, 7 − 3 = 4.",
          ["Ones: 5 − 7? Exchange a ten.", "15 − 7 = 8.", "Tens: 7 − 3 = 4.", "48 dh."],
          "Frame: “I exchanged 1 ten for 10 ones.”", "Make 85 with 10 dh and 1 dh coins.", "Writing 52 (7 − 5 in the ones). Response: “Top take bottom. Is there enough?”",
          tell="“Start with the ones. Not enough? Exchange.”", tools=[col("-", 85, 37)]),
        N("In this problem we find a missing part.", "The whole take away one part is the other part: QR 8 and 86 dh − QR 7 and 96 dh.",
          ["Count on from QR 7 and 96 dh.", "+4 dh to QR 8.", "+86 dh to QR 8 and 86 dh.", "4 + 86 = 90 dh."],
          "Frame: “The missing part is ___.”", "Point to the whole, then the part.", "Writing QR 1 and 10 dh (bigger minus smaller). Response: “Count on.”",
          tell="“The top is the whole. Find the other part.”", tools=[PW("QR 8 and 86 dh", "QR 7 and 96 dh")]),
        N("In this problem we choose the answer.", "50 − 60 needs an exchange: QR 2 and 150 dh − QR 1 and 60 dh = QR 1 and 90 dh.",
          ["Not enough dirhams: exchange.", "Riyals: 2 − 1 = 1.", "Dirhams: 150 − 60 = 90.", "Circle QR 1 and 90 dh."],
          "Read each choice aloud.", "Swap QR 1 for coins.", "Circling QR 2 and 10 dh. Response: “Can you take 60 from 50?”",
          tell="“Work it out first. Then circle.”", tools=[C((1, 1, 1), (50,))]),
        N("In this problem we check a subtraction.", "QR 6 − QR 2 = QR 4, but the 40 dh must come from a riyal too: QR 3 and 60 dh.",
          ["Exchange: QR 5 and 100 dh.", "Riyals: 5 − 2 = 3.", "Dirhams: 100 − 40 = 60.", "False: QR 3 and 60 dh."],
          "Frame: “It is false because ___.”", "Use a QR 6 set of notes; take QR 2 and 40 dh.", "Circling true. Response: “Did you take away the 40 dh?”",
          tell="“Work it out. Then decide. Write why.”", tools=[C((1, 1, 1, 1, 1, 1))]),
        N("In this problem Huda buys 2 things.", "Two steps: add the 2 prices, then subtract from QR 10.",
          ["Add: QR 4 and 50 dh + QR 2 and 25 dh = QR 6 and 75 dh.", "Subtract: QR 10 − QR 6 and 75 dh.", "Count on: + 25 dh to QR 7, + QR 3 to QR 10.", "QR 3 and 25 dh."],
          "Frame: “Step 1: she spends ___. Step 2: ___ is left.”", "Use notes and coins; draw a bar model on the grid.",
          "Subtracting only one price. Response: “She buys 2 things.”", tell="“Step 1: add. Step 2: subtract. Use the grid.”",
          reveals="Plans 2 steps. Skip if overloaded.", tools=[PW("QR 10", "QR 6 and 75 dh")]),
        N("In this problem we choose a method.", "QR 4 and 85 dh is close to QR 5, so count on: + 15 dh.", ["Start at QR 4 and 85 dh.", "+15 dh to QR 5.", "15 dh. Count on."],
          "Frame: “I count on because the amounts are close.”", "Show both on a number line.", "Counting back QR 4 and 85 dh. Response: “Which is quicker?”",
          tell="“Close amounts: count on.”", reveals="Chooses a sensible method. Skip if overloaded.", tools=[NL(4, 5, [[4.85, 5, "+15 dh"]])]),
    ],
    "exit": [
        N("In this problem we subtract 2 amounts.", "QR 4 and 35 dh.", ["Riyals: 4.", "Dirhams: 35."], "Read the question aloud.", "Read aloud.",
          "Writing QR 8 and 115 dh (adds). Note it; do not correct now.", reveals="Subtracts riyals and dirhams apart."),
        N("In this problem Ali spends money.", "QR 2 and 90 dh.", ["Exchange: QR 3 and 180 dh.", "Riyals: 2. Dirhams: 90."], "Read the question aloud.", "Read aloud.",
          "Writing QR 3 and 10 dh (bigger minus smaller). Note it for tomorrow.", reveals="Exchanges QR 1 for 100 dh."),
    ],
})

keep_amounts(L)


# ---- 27 Nov (G2 gaps, half B): Visual / concrete support card on every problem; tools on every problem;
# teacher wording and pre-loaded tools for each of the 4 warm-up boxes (defs/_g2b.py)
from defs._g2b import S, sup, W as Wn, warm, NL, EQ, ARR, BUN, PW, MONEY, COL


def _qd(q, d):
    return f"QR {q} and {d} dh" if d else f"QR {q}"


def _coins(d):
    out = []
    for c in (50, 25, 10, 5, 1):
        while d >= c: out.append(c); d -= c
    return out


def _sub(q1, d1, q2, d2):
    t = (q1 * 100 + d1) - (q2 * 100 + d2)
    rq, rd = divmod(t, 100)
    ex = d1 < d2
    if ex:
        steps = [f"Make {_qd(q1, d1)} with play notes and coins.", f"Not enough dirhams: change QR 1 for 100 dh. Now QR {q1 - 1} and {d1 + 100} dh.",
                 f"Take away QR {q2} and {d2} dh. Count what is left: {_qd(rq, rd)}."]
    else:
        steps = [f"Make {_qd(q1, d1)} with play notes and coins.", f"Take away QR {q2}: QR {q1 - q2} is left.", f"Take away {d2} dh: {d1 - d2} dh is left. {_qd(rq, rd)}."]
    return S(steps,
             [f"Draw a bar: {_qd(q1, d1)}. Cut off {_qd(q2, d2)}.", f"The part left is {_qd(rq, rd)}."],
             "“Take away the riyals, then the dirhams. Change QR 1 for 100 dh if you need to.”" if ex else "“Take away the riyals. Take away the dirhams.”",
             [MONEY(coins=_coins(d1), bills=[1] * q1), PW(_qd(q1, d1), [_qd(q2, d2), "?"], "QR", answer=_qd(rq, rd))])


def _on(q1, q2, d2):
    gap = 100 - d2
    rq = q1 - q2 - 1
    ans = _qd(rq, gap) if rq else f"{gap} dh"
    return S([f"Put QR {q2} and {d2} dh on the table.", f"Add coins to make the next riyal: {gap} dh.", f"Add QR {rq} to reach QR {q1}. In all: {ans}." if rq else f"You reach QR {q1}. The difference is {ans}."],
             [f"Draw a number line from QR {q2} and {d2} dh to QR {q1}.", f"Jump {gap} dh to QR {q2 + 1}" + (f", then QR {rq}." if rq else ".")],
             "“Count on to the next riyal, then in riyals.”", [MONEY(coins=_coins(d2), bills=[1] * q2), NL(q2, q1, 1, labels="all")])


sup(L, {
    "prereq": [
        S(["Make 100 dh with ten 10 dh coins.", "Take away 4 coins: 60 dh."], ["Jump back 4 tens from 100: 90, 80, 70, 60."], "“10 tens take away 4 tens is 6 tens.”",
          [NL(0, 100, 10, jumps=[[100, 60, "−40"]]), BUN(100)]),
        S(["Put a QR 1 note next to two 50 dh coins.", "They are worth the same: 100 dh."], ["Draw QR 1 = 50 dh + 50 dh."], "“QR 1 is 100 dirhams.”",
          [MONEY(coins=[50, 50], bills=[1])]),
        S(["Lay out 7 QR 1 notes. Take away 3.", "4 are left: QR 4."], ["Draw 7 notes. Cross out 3."], "“7 take away 3 is 4.”", [MONEY(bills=[1] * 7)]),
    ],
    "ido": [_sub(5, 50, 2, 10), _sub(6, 20, 2, 50), _on(5, 3, 65)],
    "wedo": [
        S(["Make QR 8 with notes. Take away QR 5: QR 3.", "Change QR 1 for 100 dh. Take away 75 dh: 25 dh.", "QR 2 and 25 dh is left."],
          ["Draw a number line: jump back QR 5 from QR 8 to QR 3.", "Jump back 75 dh to QR 2 and 25 dh."], "“Take the riyals. Then take the dirhams.”",
          [MONEY(bills=[1] * 8), NL(2, 8, 1, labels="all")]),
        _sub(4, 80, 2, 65), _sub(3, 50, 1, 60)],
    "youdo": [_sub(7, 90, 4, 40), _sub(5, 75, 2, 50),
              S(["Make 85 dh with coins. Change a 10 dh coin for ten 1 dh coins.", "Take away 37 dh. 48 dh is left."], ["Write the column: 85 − 37. 15 − 7 = 8, 7 − 3 = 4."],
                "“Not enough ones: exchange a ten.”", [COL("-", 85, 37), MONEY(coins=[50, 25, 10])]),
              S(["Make QR 8 and 86 dh. Take away QR 7 and 96 dh.", "Not enough dirhams: change QR 1 for 100 dh. 186 − 96 = 90 dh."],
                ["Draw the bar: whole QR 8 and 86 dh, part QR 7 and 96 dh.", "Count on from QR 7 and 96 dh: 4 dh to QR 8, then 86 dh. 90 dh."],
                "“Count on to the next riyal, then on.”", [PW("QR 8 and 86 dh", ["QR 7 and 96 dh", "?"], "QR", answer="90 dh"), MONEY(coins=[50, 25, 10, 1], bills=[1] * 8)]),
              _sub(3, 50, 1, 60),
              S(["Make QR 6 with notes. Change QR 1 for 100 dh.", "Take away QR 2 and 40 dh. QR 3 and 60 dh is left."], ["Count on from QR 2 and 40 dh: 60 dh to QR 3, then QR 3 more."],
                "“QR 6 − QR 2 is QR 4, but we also take 40 dh.”", [MONEY(bills=[1] * 6), PW("QR 6", ["QR 2 and 40 dh", "?"], "QR", answer="QR 3 and 60 dh")]),
              S(["Make QR 10. Pay QR 4 and 50 dh, then QR 2 and 25 dh.", "Count what is left: QR 3 and 25 dh."], ["Draw a bar of QR 10. Cut off both prices.", "Or add the prices first: QR 6 and 75 dh."],
                "“Take away one price at a time.”", [MONEY(bills=[10]), PW("QR 10", ["QR 4 and 50 dh", "QR 2 and 25 dh", "?"], "QR", answer="QR 3 and 25 dh")]),
              _on(5, 4, 85)],
    "exit": [_sub(6, 75, 2, 40), _sub(4, 80, 1, 90)],
})

warm(L, [
    Wn("In this box we subtract 30 from 90.", ["90 is 9 tens.", "Take away 3 tens: 6 tens.", "Write 60."], "9 − 3 = 6, so 9 tens − 3 tens = 6 tens.",
       "Frame: “9 tens take away 3 tens is ___ tens.”", "Give 9 rods. Take away 3.", "Writing 87 (took 3 ones). Response: “30 is 3 tens.”",
       [BUN(90), NL(0, 100, 10, jumps=[[90, 60, "−30"]])],
       S(["Lay out 9 rods. Take away 3. Count: 60."], ["Jump back 3 tens from 90: 80, 70, 60."], "“9 − 3 = 6, so 90 − 30 = 60.”", [BUN(90)])),
    Wn("In this box we count riyals and dirhams.", ["Count the notes: QR 2.", "Count the coins: 50, 60 dh.", "QR 2 and 60 dh."], "Count the riyals, then the dirhams.",
       "Frame: “It is QR ___ and ___ dh.”", "Play notes and coins.", "Adding 2 + 50 + 10 = 62. Response: “Riyals and dirhams are different. Count each.”",
       [MONEY(coins=[50, 10], bills=[1, 1])],
       S(["Sort the money: notes in one pile, coins in another.", "Count the notes: QR 2. Count the coins: 60 dh."], ["Draw 2 notes and 2 coins. Write QR 2 and 60 dh."],
         "“Riyals first, then dirhams.”", [MONEY(coins=[50, 10], bills=[1, 1])])),
    Wn("In this box we find 100 − 35.", ["Count on from 35 to 40: 5.", "Count on from 40 to 100: 60.", "5 + 60 = 65."], "100 − 35 is the bond: 35 and 65 make 100.",
       "Frame: “35 and ___ make 100.”", "Use a 100 bead string or a number line.", "Writing 75 (forgot the ones). Response: “35 to 40 is 5 more.”",
       [NL(30, 100, 5, jumps=[[35, 40, "+5"], [40, 100, "+60"]]), PW(100, [35, "?"], answer=65)],
       S(["Put a counter on 35. Hop to 40: 5. Hop to 100 in 10s: 60.", "Add the hops: 65."], ["Draw a bar of 100. Mark 35. The rest is 65."], "“Count on to the next ten, then to 100.”",
         [PW(100, [35, "?"], answer=65)])),
    Wn("In this box we find 6 × 5.", ["6 groups of 5.", "Count in 5s: 5, 10 ... 30.", "Write 30."], "6 × 5 is 6 equal groups of 5.", "Frame: “6 groups of 5 is ___.”",
       "Count in 5s on fingers.", "Writing 11 (6 + 5). Response: “× means groups.”", [EQ(6, 5), ARR(6, 5)],
       S(["Make 6 groups of 5 counters. Count in 5s."], ["Draw 6 rows of 5 dots."], "“6 fives is 30.”", [ARR(6, 5)])),
])

# ---------- best tools (best-tools wave G2; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# Coins first, then the bar model, then counting back or up on a number line.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "bundles", "tens": 9, "ones": 0}, {"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": "all", "jumps": [[90, 60, "−30"]]}, {"k": "base10", "a": 90, "b": 30, "op": "-"}],
        [{"k": "coins", "coins": [50, 10], "bills": [1, 1]}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": [0, 50, 60], "jumps": [[0, 50, "+50"], [50, 60, "+10"]], "label": "dirhams"}, {"k": "convert", "from": "QR", "to": "dh", "factor": 100, "rows": [1, 2]}],
        [{"k": "numberline", "from": 30, "to": 100, "step": 5, "labels": "all", "jumps": [[35, 40, "+5"], [40, 100, "+60"]]}, {"k": "barmodel", "mode": "partwhole", "whole": 100, "parts": [35, "?"], "answer": 65}, {"k": "base10", "a": 100, "b": 35, "op": "-"}],
        [{"k": "equalgroups", "groups": 6, "each": 5, "total": "?", "answer": 30}, {"k": "array", "rows": 6, "cols": 5, "showTotal": True}, {"k": "numberline", "from": 0, "to": 30, "step": 5, "labels": "all", "jumps": [[0, 5, "+5"], [5, 10, "+5"], [10, 15, "+5"], [15, 20, "+5"], [20, 25, "+5"], [25, 30, "+5"]]}],
    ],
    "prereq": [
        [{"k": "numberline", "from": 0, "to": 100, "step": 1, "labels": "ends", "jumps": [[100, 60, "−40"]]}, {"k": "bundles", "tens": 10, "ones": 0}],
        [{"k": "coins", "bills": [1], "coins": [50, 50]}, {"k": "numberline", "from": 0, "to": 100, "step": 5, "labels": [0, 50, 100], "jumps": [[0, 50, "+50"], [50, 100, "+50"]], "label": "dirhams"}],
        [{"k": "coins", "bills": [1, 1, 1, 1, 1, 1, 1], "coins": []}, {"k": "numberline", "from": 0, "to": 7, "step": 1, "labels": [0, 1, 2, 3, 4, 5, 6, 7], "jumps": [[0, 1, "+1"], [1, 2, "+1"], [2, 3, "+1"], [3, 4, "+1"], [4, 5, "+1"], [5, 6, "+1"], [6, 7, "+1"]], "label": "riyals (QR)"}],
    ],
    "ido": [
        [{"k": "coins", "bills": [5], "coins": [50]}, {"k": "barmodel", "mode": "partwhole", "whole": "QR 5 and 50 dh", "parts": ["QR 2 and 10 dh", "?"], "unit": "QR"}, {"k": "numberline", "from": 0, "to": 5, "step": 1, "labels": [0, 1, 2, 3, 4, 5], "jumps": [[0, 1, "+1"], [1, 2, "+1"], [2, 3, "+1"], [3, 4, "+1"], [4, 5, "+1"]], "label": "riyals (QR)"}],
        [{"k": "coins", "bills": [5, 1], "coins": [10, 10]}, {"k": "barmodel", "mode": "partwhole", "whole": "QR 6 and 20 dh", "parts": ["QR 2 and 50 dh", "?"], "unit": "QR", "answer": "QR 3 and 70 dh"}, {"k": "numberline", "from": 0, "to": 20, "step": 5, "labels": [0, 10, 20], "jumps": [[0, 10, "+10"], [10, 20, "+10"]], "label": "dirhams"}],
        [{"k": "coins", "coins": [50, 10, 5], "bills": [1, 1, 1]}, {"k": "numberline", "from": 3, "to": 5, "step": 1, "labels": "ends", "jumps": [[3.65, 4, "+35 dh"], [4, 5, "+QR 1"]]}],
    ],
    "wedo": [
        [{"k": "numberline", "from": 2, "to": 8, "step": 1, "labels": "ends", "jumps": [[8, 3, "−QR 5"], [3, 2.25, "−75 dh"]]}, {"k": "coins", "bills": [1, 1, 1, 1, 1, 1, 1, 1]}],
        [{"k": "coins", "bills": [1, 1, 1, 1], "coins": [50, 25, 5]}, {"k": "barmodel", "mode": "partwhole", "whole": "QR 4 and 80 dh", "parts": ["QR 2 and 65 dh", "?"], "unit": "QR"}, {"k": "numberline", "from": 0, "to": 80, "step": 5, "labels": [0, 50, 75, 80], "jumps": [[0, 50, "+50"], [50, 75, "+25"], [75, 80, "+5"]], "label": "dirhams"}],
        [{"k": "coins", "bills": [1, 1, 1], "coins": [50]}, {"k": "barmodel", "mode": "partwhole", "whole": "QR 3 and 50 dh", "parts": ["QR 1 and 60 dh", "?"], "unit": "QR", "answer": "QR 1 and 90 dh"}, {"k": "numberline", "from": 0, "to": 3, "step": 1, "labels": [0, 1, 2, 3], "jumps": [[0, 1, "+1"], [1, 2, "+1"], [2, 3, "+1"]], "label": "riyals (QR)"}],
    ],
    "youdo": [
        [{"k": "coins", "coins": [50, 25, 10, 5], "bills": [1, 1, 1, 1, 1, 1, 1]}, {"k": "barmodel", "mode": "partwhole", "whole": "QR 7 and 90 dh", "parts": ["QR 4 and 40 dh", "?"], "unit": "QR"}, {"k": "numberline", "from": 0, "to": 90, "step": 5, "labels": [0, 50, 75, 85, 90], "jumps": [[0, 50, "+50"], [50, 75, "+25"], [75, 85, "+10"], [85, 90, "+5"]], "label": "dirhams"}],
        [{"k": "coins", "bills": [1, 1, 1, 1, 1], "coins": [50, 25]}, {"k": "barmodel", "mode": "partwhole", "whole": "QR 5 and 75 dh", "parts": ["QR 2 and 50 dh", "?"], "unit": "QR", "answer": "QR 3 and 25 dh"}, {"k": "numberline", "from": 0, "to": 75, "step": 5, "labels": [0, 50, 75], "jumps": [[0, 50, "+50"], [50, 75, "+25"]], "label": "dirhams"}],
        [{"k": "column", "op": "-", "a": 85, "b": 37}, {"k": "coins", "coins": [50, 25, 10]}, {"k": "barmodel", "mode": "partwhole", "whole": 85, "parts": [37, "?"], "answer": 48}],
        [{"k": "barmodel", "mode": "partwhole", "whole": "QR 8 and 86 dh", "parts": ["QR 7 and 96 dh", "?"], "unit": "QR"}, {"k": "coins", "coins": [50, 25, 10, 1], "bills": [1, 1, 1, 1, 1, 1, 1, 1]}, {"k": "numberline", "from": 0, "to": 86, "step": 1, "labels": [0, 50, 75, 85, 86], "jumps": [[0, 50, "+50"], [50, 75, "+25"], [75, 85, "+10"], [85, 86, "+1"]], "label": "dirhams"}],
        [{"k": "coins", "bills": [1, 1, 1], "coins": [50]}, {"k": "barmodel", "mode": "partwhole", "whole": "QR 3 and 50 dh", "parts": ["QR 1 and 60 dh", "?"], "unit": "QR", "answer": "QR 1 and 90 dh"}, {"k": "numberline", "from": 0, "to": 3, "step": 1, "labels": [0, 1, 2, 3], "jumps": [[0, 1, "+1"], [1, 2, "+1"], [2, 3, "+1"]], "label": "riyals (QR)"}],
        [{"k": "coins", "bills": [1, 1, 1, 1, 1, 1], "coins": []}, {"k": "barmodel", "mode": "partwhole", "whole": "QR 6", "parts": ["QR 2 and 40 dh", "?"], "unit": "QR", "answer": "QR 3 and 60 dh"}, {"k": "numberline", "from": 0, "to": 6, "step": 1, "labels": [0, 1, 2, 3, 4, 5, 6], "jumps": [[0, 1, "+1"], [1, 2, "+1"], [2, 3, "+1"], [3, 4, "+1"], [4, 5, "+1"], [5, 6, "+1"]], "label": "riyals (QR)"}],
        [{"k": "coins", "bills": [10]}, {"k": "barmodel", "mode": "partwhole", "whole": "QR 10", "parts": ["QR 6 and 75 dh", "?"], "unit": "QR"}, {"k": "barbuilder", "story": "Huda has QR&nbsp;10. She buys a book for QR&nbsp;4&nbsp;and&nbsp;50&nbsp;dh. She buys juice for QR&nbsp;2&nbsp;and&nbsp;25&nbsp;dh. How much money is left?", "target": {"mode": "partwhole", "whole": "QR 10", "parts": ["QR 6 and 75 dh", "?"], "unit": "QR"}}],
        [{"k": "coins", "coins": [50, 25, 10], "bills": [1, 1, 1, 1]}, {"k": "numberline", "from": 4, "to": 5, "step": 1, "labels": "ends", "jumps": [[4.85, 5, "+15 dh"]]}],
    ],
    "exit": [
        [{"k": "coins", "coins": [50, 25], "bills": [1, 1, 1, 1, 1, 1]}, {"k": "barmodel", "mode": "partwhole", "whole": "QR 6 and 75 dh", "parts": ["QR 2 and 40 dh", "?"], "unit": "QR", "answer": "QR 4 and 35 dh"}, {"k": "numberline", "from": 0, "to": 75, "step": 5, "labels": [0, 50, 75], "jumps": [[0, 50, "+50"], [50, 75, "+25"]], "label": "dirhams"}],
        [{"k": "coins", "coins": [50, 25, 5], "bills": [1, 1, 1, 1]}, {"k": "barmodel", "mode": "partwhole", "whole": "QR 4 and 80 dh", "parts": ["QR 1 and 90 dh", "?"], "unit": "QR", "answer": "QR 2 and 90 dh"}, {"k": "numberline", "from": 0, "to": 80, "step": 5, "labels": [0, 50, 75, 80], "jumps": [[0, 50, "+50"], [50, 75, "+25"], [75, 80, "+5"]], "label": "dirhams"}],
    ],
})
# the Visual / concrete support card's own tools: (concrete_tool, visual_tool) per problem
set_support_tools(L, {
    "warm": [
        ([{"k": "base10", "a": 90, "b": 30, "op": "-"}, {"k": "bundles", "tens": 9, "ones": 0}], {"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": "all", "jumps": [[90, 60, "−30"]]}),
        ({"k": "coins", "coins": [50, 10], "bills": [1, 1]}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": [0, 50, 60], "jumps": [[0, 50, "+50"], [50, 60, "+10"]], "label": "dirhams"}),
        ({"k": "barmodel", "mode": "partwhole", "whole": 100, "parts": [35, "?"], "answer": 65}, {"k": "numberline", "from": 30, "to": 100, "step": 5, "labels": "all", "jumps": [[35, 40, "+5"], [40, 100, "+60"]]}),
        ({"k": "equalgroups", "groups": 6, "each": 5, "total": "?", "answer": 30}, {"k": "array", "rows": 6, "cols": 5, "showTotal": True}),
    ],
    "prereq": [
        ({"k": "bundles", "tens": 10, "ones": 0}, {"k": "numberline", "from": 0, "to": 100, "step": 1, "labels": "ends", "jumps": [[100, 60, "−40"]]}),
        ({"k": "coins", "bills": [1], "coins": [50, 50]}, {"k": "numberline", "from": 0, "to": 100, "step": 5, "labels": [0, 50, 100], "jumps": [[0, 50, "+50"], [50, 100, "+50"]], "label": "dirhams"}),
        ({"k": "coins", "bills": [1, 1, 1, 1, 1, 1, 1], "coins": []}, {"k": "numberline", "from": 0, "to": 7, "step": 1, "labels": [0, 1, 2, 3, 4, 5, 6, 7], "jumps": [[0, 1, "+1"], [1, 2, "+1"], [2, 3, "+1"], [3, 4, "+1"], [4, 5, "+1"], [5, 6, "+1"], [6, 7, "+1"]], "label": "riyals (QR)"}),
    ],
    "ido": [
        ({"k": "coins", "bills": [5], "coins": [50]}, {"k": "barmodel", "mode": "partwhole", "whole": "QR 5 and 50 dh", "parts": ["QR 2 and 10 dh", "?"], "unit": "QR"}),
        ({"k": "coins", "bills": [5, 1], "coins": [10, 10]}, {"k": "barmodel", "mode": "partwhole", "whole": "QR 6 and 20 dh", "parts": ["QR 2 and 50 dh", "?"], "unit": "QR", "answer": "QR 3 and 70 dh"}),
        ({"k": "coins", "coins": [50, 10, 5], "bills": [1, 1, 1]}, {"k": "numberline", "from": 3, "to": 5, "step": 1, "labels": "ends", "jumps": [[3.65, 4, "+35 dh"], [4, 5, "+QR 1"]]}),
    ],
    "wedo": [
        ({"k": "coins", "bills": [1, 1, 1, 1, 1, 1, 1, 1]}, {"k": "numberline", "from": 2, "to": 8, "step": 1, "labels": "ends", "jumps": [[8, 3, "−QR 5"], [3, 2.25, "−75 dh"]]}),
        ({"k": "coins", "bills": [1, 1, 1, 1], "coins": [50, 25, 5]}, {"k": "barmodel", "mode": "partwhole", "whole": "QR 4 and 80 dh", "parts": ["QR 2 and 65 dh", "?"], "unit": "QR"}),
        ({"k": "coins", "bills": [1, 1, 1], "coins": [50]}, {"k": "barmodel", "mode": "partwhole", "whole": "QR 3 and 50 dh", "parts": ["QR 1 and 60 dh", "?"], "unit": "QR", "answer": "QR 1 and 90 dh"}),
    ],
    "youdo": [
        ({"k": "coins", "coins": [50, 25, 10, 5], "bills": [1, 1, 1, 1, 1, 1, 1]}, {"k": "barmodel", "mode": "partwhole", "whole": "QR 7 and 90 dh", "parts": ["QR 4 and 40 dh", "?"], "unit": "QR"}),
        ({"k": "coins", "bills": [1, 1, 1, 1, 1], "coins": [50, 25]}, {"k": "barmodel", "mode": "partwhole", "whole": "QR 5 and 75 dh", "parts": ["QR 2 and 50 dh", "?"], "unit": "QR", "answer": "QR 3 and 25 dh"}),
        ({"k": "coins", "coins": [50, 25, 10]}, {"k": "column", "op": "-", "a": 85, "b": 37}),
        ({"k": "coins", "coins": [50, 25, 10, 1], "bills": [1, 1, 1, 1, 1, 1, 1, 1]}, {"k": "barmodel", "mode": "partwhole", "whole": "QR 8 and 86 dh", "parts": ["QR 7 and 96 dh", "?"], "unit": "QR"}),
        ({"k": "coins", "bills": [1, 1, 1], "coins": [50]}, {"k": "barmodel", "mode": "partwhole", "whole": "QR 3 and 50 dh", "parts": ["QR 1 and 60 dh", "?"], "unit": "QR", "answer": "QR 1 and 90 dh"}),
        ({"k": "coins", "bills": [1, 1, 1, 1, 1, 1], "coins": []}, {"k": "barmodel", "mode": "partwhole", "whole": "QR 6", "parts": ["QR 2 and 40 dh", "?"], "unit": "QR", "answer": "QR 3 and 60 dh"}),
        ({"k": "coins", "bills": [10]}, {"k": "barmodel", "mode": "partwhole", "whole": "QR 10", "parts": ["QR 6 and 75 dh", "?"], "unit": "QR"}),
        ({"k": "coins", "coins": [50, 25, 10], "bills": [1, 1, 1, 1]}, {"k": "numberline", "from": 4, "to": 5, "step": 1, "labels": "ends", "jumps": [[4.85, 5, "+15 dh"]]}),
    ],
    "exit": [
        ({"k": "coins", "coins": [50, 25], "bills": [1, 1, 1, 1, 1, 1]}, {"k": "barmodel", "mode": "partwhole", "whole": "QR 6 and 75 dh", "parts": ["QR 2 and 40 dh", "?"], "unit": "QR", "answer": "QR 4 and 35 dh"}),
        ({"k": "coins", "coins": [50, 25, 5], "bills": [1, 1, 1, 1]}, {"k": "barmodel", "mode": "partwhole", "whole": "QR 4 and 80 dh", "parts": ["QR 1 and 90 dh", "?"], "unit": "QR", "answer": "QR 2 and 90 dh"}),
    ],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 90 − 30 with your number cards.', choices=[50, 60, 70], answer=60, correct_when='Shows 60 (the number cards): 60', tool={'k': 'bundles', 'tens': 9, 'ones': 0}),
        dict(mode='tap', card='word', prompt='Point to how much money.', choices=['QR 2 and 50 dh', 'QR 2 and 60 dh', 'QR 2 and 70 dh'], answer='QR 2 and 60 dh', correct_when='Points to or taps QR 2 and 60 dh: QR 2 and 60 dh', tool={'k': 'coins', 'coins': [50, 10], 'bills': [1, 1]}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 100 − 35 with your number cards.', choices=[64, 65, 66], answer=65, correct_when='Shows 65 (the number cards): 65', tool={'k': 'numberline', 'from': 30, 'to': 100, 'step': 5, 'labels': 'all', 'jumps': [[35, 40, '+5'], [40, 100, '+60']]}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 6 × 5 with your number cards.', choices=[20, 30, 40], answer=30, correct_when='Shows 30 (the number cards): 30', tool={'k': 'equalgroups', 'groups': 6, 'each': 5, 'total': '?', 'answer': 30}),
    ],
    "prereq": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 100 − 40 with your number cards.', choices=[50, 60, 70], answer=60, correct_when='Shows 60 (the number cards): 60', tool={'k': 'numberline', 'from': 0, 'to': 100, 'step': 1, 'labels': 'ends', 'jumps': [[100, 60, '−40']]}),
        dict(mode='tap', card='word', prompt='Point to the right amount.', choices=['90 dh', '100 dh', '110 dh'], answer='100 dh', correct_when='Points to or taps 100 dh: 100 dh', tool={'k': 'coins', 'bills': [1], 'coins': [50, 50]}),
        dict(mode='tap', card='word', prompt='Point to the right amount.', choices=['QR 3', 'QR 4', 'QR 5'], answer='QR 4', correct_when='Points to or taps QR 4: QR 4', tool={'k': 'coins', 'bills': [1, 1, 1, 1, 1, 1, 1], 'coins': []}),
    ],
    "ido": [
        dict(mode='tap', card='word', prompt='Point to the right amount.', choices=['QR 3 and 30 dh', 'QR 3 and 40 dh', 'QR 3 and 50 dh'], answer='QR 3 and 40 dh', correct_when='Points to or taps QR 3 and 40 dh: QR 3 and 40 dh', tool={'k': 'coins', 'bills': [5], 'coins': [50]}),
        dict(mode='tap', card='word', prompt='Point to the right amount.', choices=['QR 3 and 60 dh', 'QR 3 and 70 dh', 'QR 3 and 80 dh'], answer='QR 3 and 70 dh', correct_when='Points to or taps QR 3 and 70 dh: QR 3 and 70 dh', tool={'k': 'coins', 'bills': [5, 1], 'coins': [10, 10]}),
        dict(mode='tap', card='word', prompt='Point to how much money.', choices=['QR 1 and 25 dh', 'QR 1 and 35 dh', 'QR 1 and 45 dh'], answer='QR 1 and 35 dh', correct_when='Points to or taps QR 1 and 35 dh: QR 1 and 35 dh', tool={'k': 'coins', 'coins': [50, 10, 5], 'bills': [1, 1, 1]}),
    ],
    "wedo": [
        dict(mode='tap', card='word', prompt='Point to how much money.', choices=['QR 2 and 15 dh', 'QR 2 and 25 dh', 'QR 2 and 35 dh'], answer='QR 2 and 25 dh', correct_when='Points to or taps QR 2 and 25 dh: QR 2 and 25 dh', tool={'k': 'numberline', 'from': 2, 'to': 8, 'step': 1, 'labels': 'ends', 'jumps': [[8, 3, '−QR 5'], [3, 2.25, '−75 dh']]}),
        dict(mode='tap', card='word', prompt='Point to how much money.', choices=['QR 2 and 5 dh', 'QR 2 and 15 dh', 'QR 2 and 25 dh'], answer='QR 2 and 15 dh', correct_when='Points to or taps QR 2 and 15 dh: QR 2 and 15 dh', tool={'k': 'coins', 'bills': [1, 1, 1, 1], 'coins': [50, 25, 5]}),
        dict(mode='tap', card='word', prompt='Point to the right amount.', choices=['QR 1 and 89 dh', 'QR 1 and 90 dh', 'QR 1 and 91 dh'], answer='QR 1 and 90 dh', correct_when='Points to or taps QR 1 and 90 dh: QR 1 and 90 dh', tool={'k': 'coins', 'bills': [1, 1, 1], 'coins': [50]}),
    ],
    "youdo": [
        dict(mode='tap', card='word', prompt='Point to the right amount.', choices=['QR 3 and 40 dh', 'QR 3 and 50 dh', 'QR 3 and 60 dh'], answer='QR 3 and 50 dh', correct_when='Points to or taps QR 3 and 50 dh: QR 3 and 50 dh', tool={'k': 'coins', 'coins': [50, 25, 10, 5], 'bills': [1, 1, 1, 1, 1, 1, 1]}),
        dict(mode='tap', card='word', prompt='Point to how much money.', choices=['QR 3 and 15 dh', 'QR 3 and 25 dh', 'QR 3 and 35 dh'], answer='QR 3 and 25 dh', correct_when='Points to or taps QR 3 and 25 dh: QR 3 and 25 dh', tool={'k': 'coins', 'bills': [1, 1, 1, 1, 1], 'coins': [50, 25]}),
        dict(mode='tap', card='word', prompt='Point to the right amount.', choices=['38 dh', '48 dh', '58 dh'], answer='48 dh', correct_when='Points to or taps 48 dh: 48 dh', tool={'k': 'coins', 'coins': [50, 25, 10]}),
        dict(mode='tap', card='word', prompt='Point to the right amount.', choices=['80 dh', '90 dh', '100 dh'], answer='90 dh', correct_when='Points to or taps 90 dh: 90 dh', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': 'QR 8 and 86 dh', 'parts': ['QR 7 and 96 dh', '?'], 'unit': 'QR'}),
        dict(mode='tap', card='word', prompt='Point to the right amount.', choices=['QR 1 and 89 dh', 'QR 1 and 90 dh', 'QR 1 and 91 dh'], answer='QR 1 and 90 dh', correct_when='Points to or taps QR 1 and 90 dh: QR 1 and 90 dh', tool={'k': 'coins', 'bills': [1, 1, 1], 'coins': [50]}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='false', correct_when='Shows false: False. QR 6 − QR 2 and 40 dh = QR 3 and 60 dh.', tool={'k': 'coins', 'bills': [1, 1, 1, 1, 1, 1], 'coins': []}),
        dict(mode='tap', card='word', prompt='Point to how much money.', choices=['QR 3 and 15 dh', 'QR 3 and 25 dh', 'QR 3 and 35 dh'], answer='QR 3 and 25 dh', correct_when='Points to or taps QR 3 and 25 dh: QR 3 and 25 dh', tool={'k': 'coins', 'bills': [10]}),
        dict(mode='tap', card='word', prompt='Point to how much money.', choices=['14 dh', '15 dh', '16 dh'], answer='15 dh', correct_when='Points to or taps 15 dh: 15 dh. Count on: the amounts are close.', tool={'k': 'coins', 'coins': [50, 25, 10], 'bills': [1, 1, 1, 1]}),
    ],
    "exit": [
        dict(mode='tap', card='word', prompt='Point to the right amount.', choices=['QR 4 and 25 dh', 'QR 4 and 35 dh', 'QR 4 and 45 dh'], answer='QR 4 and 35 dh', correct_when='Points to or taps QR 4 and 35 dh: QR 4 and 35 dh', tool={'k': 'coins', 'coins': [50, 25], 'bills': [1, 1, 1, 1, 1, 1]}),
        dict(mode='tap', card='word', prompt='Point to how much money.', choices=['QR 2 and 89 dh', 'QR 2 and 90 dh', 'QR 2 and 91 dh'], answer='QR 2 and 90 dh', correct_when='Points to or taps QR 2 and 90 dh: QR 2 and 90 dh', tool={'k': 'coins', 'coins': [50, 25, 5], 'bills': [1, 1, 1, 1]}),
    ],
})
