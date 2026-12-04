"""Grade 3 · Estimate with money (US: dollars & cents) (3.NBT.A.1, 4.MD.A.2), taught in Qatari money (QR 4 and 85 dh), no decimal point in Grade 3 (Tim, 27 Nov).
Sources: WRM Y4 Summer Block 2 (Money) Step 4 teaching slides, worksheet, answers, true or false, TA pre-teach and its
Guide D teaching guide (Curriculum Hub). Round an amount to the nearest riyal or the nearest 10 dirhams on a number line
with the halfway point marked, then use rounded amounts to estimate totals and change. Pictures redrawn: rounding number
lines (ends, halfway, a red arrow), shop items with price tags. Test formats added: 3-option multiple choice, circle all
that apply, true or false with "Explain why", 2-step problems with their own grid. Year build yb53 (24 Nov)."""
from defs._yb53 import (gd, N, attach, finish_warm, guide, big, fr, pick, wq, Wm, calc, TF, choices, keep_amounts,
                        mc, lines, shop, rline)

NLT = lambda a, b, t, step=10: {"k": "numberline", "from": a, "to": b, "step": step, "labels": "ends", "marks": [t]}   # in dirhams
C = lambda bills=(), coins=(), **k: {"k": "coins", "bills": list(bills), "coins": list(coins), "grade": 3, **k}

WARM4 = [
    calc("7 × 8 =", "56", "Multiplication", "fluency"),
    Wm(big("QR 2 and 45 dh = {B} dh"), "245", "QR 2 and 45 dh = ___ dh", "Money", "last week"),
    Wm(big("Round 352 to the nearest 100.") + big("{B}"), "400", "Round 352 to the nearest 100.", "Rounding", "last month"),
    calc("1,000 − 350 =", "650", "Subtraction", "last term"),
]

L = dict(
    id="G3_Estimate_with_money", warm_h=30, check_h=46,
    tools=["numberline", "coins", "barmodel"],
    grade="Grade 3",
    title="Estimate with money (US: dollars & cents)",
    ican="I can round amounts of money and estimate totals.",
    ccss="3.NBT.A.1, 4.MD.A.2",
    wrm="WRM Year 4 · Summer Block 2 · Step 4",
    prereq=[
        dict(q=wq("Round 46 to the nearest 10.", None, "{B}"), a="50", slide="Round 46 to the nearest 10."),
        dict(q=wq("What is halfway between QR 6 and QR 7?", None, "QR {B} and {B} dh"), a="QR 6 and 50 dh", slide="What is halfway between QR 6 and QR 7?"),
        dict(q=big("QR 3 + 40 dh =") + big("{B} dh"), a="340", slide="QR 3 and 40 dh = ___ dh"),
    ],
    intro=dict(
        vocab=[("estimate", "a close answer, not exact"), ("round", "change to the nearest riyal or 10 dh"), ("halfway", "the middle of 2 numbers")],
        svg=rline("QR 6", "QR 7", 0.55, "QR 6 and 55 dh", mid="QR 6 and 50 dh"),
        rule="QR 6 and 55 dh is past halfway (QR 6 and 50 dh). It is closer to QR 7. QR 6 and 55 dh is about QR 7.",
        stem="___ is closer to ___ than ___, so it is about ___.",
    ),
    ido=[
        dict(prompt="Round QR 6 and 55 dh to the nearest riyal.", svg=rline("QR 6", "QR 7", 0.55, "QR 6 and 55 dh", mid="QR 6 and 50 dh"), work=fr("about QR {B}"), a="QR 7",
             notes="Halfway is QR 6 and 50 dh. QR 6 and 55 dh is past halfway, so it is closer to QR 7."),
        dict(prompt="Round 234 dh to the nearest 10 dirhams.", svg=rline("230 dh", "240 dh", 0.4, "234 dh", mid="235 dh"), work=fr("about {B} dh"),
             a="230 dh", notes="Between 230 dh and 240 dh. Halfway is 235 dh. 234 dh is before halfway: 230 dh."),
        dict(prompt="Estimate the total cost. Round each price to the nearest riyal.", svg=shop([("juice", "QR 4 and 85 dh"), ("book", "QR 2 and 70 dh")], s=90, fs=26),
             work=fr("QR {S} + QR {S} = QR {S}"), a="QR 5 + QR 3 = QR 8", notes="QR 4 and 85 dh is about QR 5. QR 2 and 70 dh is about QR 3. 5 + 3 = 8: about QR 8."),
    ],
    wedo=[
        dict(prompt="Round QR 8 and 49 dh to the nearest riyal.", svg=rline("QR 8", "QR 9", 0.49, "QR 8 and 49 dh", mid="QR 8 and 50 dh"), work=fr("about QR {B}"), a="QR 8",
             notes="QR 8 and 49 dh is just before halfway (QR 8 and 50 dh), so it is closer to QR 8."),
        dict(prompt="Round 395 dh to the nearest 10 dirhams.", svg=rline("390 dh", "400 dh", 0.5, "395 dh", mid=None), work=fr("about {B} dh"),
             a="400 dh", notes="395 dh is exactly halfway between 390 dh and 400 dh. Halfway rounds up: 400 dh (QR 4)."),
        dict(prompt="Sara has QR 10. She wants these 2 things. Estimate. Is QR 10 enough?", svg=shop([("cap", "QR 6 and 95 dh"), ("pencil", "QR 2 and 80 dh")], s=90, fs=26),
             work=fr("about QR {S} + QR {S} = QR {S}") + fr(pick("yes", "no")), a="about QR 7 + QR 3 = QR 10; yes (exact QR 9 and 75 dh)",
             notes="Round: QR 7 and QR 3, about QR 10. Both prices rounded up, so the real total is less than QR 10: yes."),
        dict(prompt="What is the best estimate? QR 4 and 12 dh + QR 5 and 89 dh", work=mc(["QR 9", "QR 10", "QR 11"]), a="b) QR 10",
             notes="QR 4 and 12 dh is about QR 4. QR 5 and 89 dh is about QR 6. 4 + 6 = 10."),
    ],
    youdo=[
        dict(stars=1, prompt="Round QR 5 and 20 dh to the nearest riyal.", svg=rline("QR 5", "QR 6", 0.2, "QR 5 and 20 dh", mid="QR 5 and 50 dh"), work=fr("about QR {B}"), a="QR 5"),
        dict(stars=1, prompt="Round QR 7 and 80 dh to the nearest riyal.", svg=rline("QR 7", "QR 8", 0.8, "QR 7 and 80 dh", mid="QR 7 and 50 dh"), work=fr("about QR {B}"), a="QR 8"),
        dict(stars=1, prompt="Round 146 dh to the nearest 10 dirhams.", svg=rline("140 dh", "150 dh", 0.6, "146 dh", mid="145 dh"), work=fr("about {B} dh"), a="150 dh"),
        dict(stars=2, prompt="Estimate the total. Round to the nearest riyal. QR 3 and 10 dh + QR 4 and 95 dh", work=fr("about QR {B}"), a="about QR 8 (QR 3 + QR 5)"),
        dict(stars=2, prompt="True or false? QR 6 and 50 dh rounds to QR 6. Explain why.", work=TF + fr("because") + lines(1),
             a="False. QR 6 and 50 dh is halfway, and halfway rounds up to QR 7."),
        dict(stars=2, prompt="Circle all the amounts that round to QR 4.", work=choices(["QR 3 and 60 dh", "QR 4 and 45 dh", "QR 4 and 50 dh", "QR 3 and 49 dh"]),
             a="QR 3 and 60 dh and QR 4 and 45 dh"),
        dict(stars=3, prompt="Omar has QR 12. He wants a book for QR 5 and 85 dh, a juice for QR 2 and 10 dh and a cap for QR 3 and 90 dh. Estimate. Is QR 12 enough?",
             work=fr("about QR {B}") + fr(pick("yes", "no")), a="about QR 6 + QR 2 + QR 4 = QR 12; yes (exact QR 11 and 85 dh)", multistep=True),
        dict(stars=3, prompt="Huda pays for a bag with QR 20. The bag costs QR 8 and 95 dh. Estimate her change.",
             work=fr("about QR {B}"), a="about QR 11 (QR 20 − QR 9)", multistep=True),
    ],
    exit=[
        dict(wide=True, prompt="Round QR 6 and 55 dh to the nearest riyal.", work=fr("about QR {B}"), a="QR 7"),
        dict(wide=True, prompt="Estimate: QR 4 and 85 dh + QR 2 and 70 dh. Round to the nearest riyal.", work=fr("about QR {B}"), a="QR 8"),
    ],
)
L["student_intro"] = "In this lesson we will round amounts of money and use them to estimate."
finish_warm(L, WARM4, "Use 7 × 8 = 56 from the 8s; build QR 2 and 45 dh with notes and coins; mark halfway (350) on a number line; count on from 350 to 1,000.")

L["guide_src"] = "Guide D · WRM Y4 · Summer · Block 2 · Step 4 · Estimate with money"
L["guide_url"] = "https://drive.google.com/file/d/1Cd2KdOOcAa-Yx3nLhFpSMLX3sd0hw6aK/view"
L["guide"] = guide(
    one="We estimate with money by rounding each amount to the nearest riyal or 10 dh on a number line (which end is closer?), then calculating with the rounded amounts: “___ is closer to ___ than ___, so it is about ___.”",
    dnm="mark the halfway point first. Past halfway rounds up, before halfway rounds down, exactly halfway rounds up.",
    model="A number line from one riyal to the next with the halfway point marked and a red arrow at the amount; price tags for totals.",
    avoid="Rounding by looking only at the riyals without the line (QR 6 and 55 dh is not about QR 6). Saying an estimate is “wrong” because it is not exact.",
    strands=["multiplication (fluency)", "money (last week)", "rounding (last month)", "subtraction (last term)"],
    checks=["46 rounds to 50.", "Halfway between QR 6 and QR 7 is QR 6 and 50 dh.", "QR 3 and 40 dh = 340 dh."],
    gate="if students cannot find the halfway point, rounding is guesswork: mark halfway on the line first (instructional assistant pre-teach), then judge which end is closer.",
    vocab=[("estimate", "a close answer, not exact"), ("round", "change to the nearest riyal or 10 dh"), ("halfway", "the middle of 2 numbers")],
    words=["“Which 2 riyals is it between?”", "“Where is halfway?”", "“Is it before or past halfway? So which end is closer?”", "“About how much is the total?”"],
    routine="Find the 2 ends, mark halfway, place the amount, say which end is closer, write “about QR ___”.",
    route=["Recall: rounding 46 to 50 on a number line.", "Round QR 6 and 55 dh to the nearest riyal: ends QR 6 and QR 7, halfway QR 6 and 50 dh.",
           "Round to the nearest 10 dh: 234 dh is between 230 dh and 240 dh.", "Exactly halfway rounds up (395 dh to 400 dh).",
           "Estimate totals with rounded prices.", "Use an estimate to decide: is it enough? About how much change?"],
    ido_watch=["<b>Rounds QR 6 and 55 dh to QR 6 (looks at the 6):</b> “Which end is closer? Is it past halfway?”",
               "<b>Rounds 234 dh to 200 dh when asked for 10 dirhams:</b> “The ends are 230 dh and 240 dh.”"],
    talk="Partner A says the 2 ends. Partner B says halfway. Together: “___ is closer to ___, so it is about ___.” Swap.",
    wedo_watch=["<b>Rounds QR 8 and 49 dh up:</b> “Is 49 dh past 50 dh?”", "<b>Adds the exact prices to decide enough:</b> “Estimate first: round each one.”"],
    stuck="Use the number line tool: mark the ends and halfway, place the amount, then point to the closer end.",
    indep="Check every student's first ★ problem within 2 minutes. Keep number lines and coins on the tables. Read each question aloud.",
    skip="Protect: round to the nearest riyal on a number line. Leave the ★★★ shopping problems until rounding is secure.",
    exits=["QR 7: rounds past halfway up.", "QR 8: rounds each price, then adds."],
    show="Show QR 8 and 49 dh rounded to QR 9. “Is this right? Why not?” (QR 8 and 49 dh is before halfway, QR 8 and 50 dh: about QR 8.)",
    stems="“___ is closer to ___ than ___, so it is about ___.” “The total is about QR ___.”",
    support="Blank number lines with halfway marked, plain notes and coins, price tags.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: estimate, round, halfway.",
                      point="An estimate is a close answer. We round on a number line: find the ends and halfway, then see which end the amount is closer to.",
                      ell="Point to the middle of the line: “halfway”. Move the arrow to the closer end: “round”. Say “about QR 7”: “estimate”. Students echo.",
                      student="“QR 6 and 55 dh is closer to QR 7 than QR 6, so it is about QR 7.” Choral, partner, alone.",
                      tier2="Walk a finger along a number line from QR 6 to QR 7. Stop at halfway. Is the arrow past it?")

attach(L, {
    "prereq": [
        N("In this problem we round to the nearest 10.", "46 is between 40 and 50; halfway is 45; 46 is past halfway.",
          ["Ends: 40 and 50.", "Halfway: 45.", "46 is past 45: 50."], "Frame: “46 is closer to 50.”", "Use a 40 to 50 number line.",
          "Writing 40. Response: “Is 46 before or past 45?”", tools=[{"k": "numberline", "from": 40, "to": 50, "step": 1, "labels": "ends", "marks": [46]}]),
        N("In this problem we find halfway.", "QR 6 = 600 dh and QR 7 = 700 dh. Halfway is 650 dh: QR 6 and 50 dh.", ["Ends: QR 6 and QR 7.", "100 dh apart.", "Half of 100 dh is 50 dh.", "QR 6 and 50 dh."],
          "Frame: “Halfway is QR 6 and 50 dh.”", "Fold a paper strip from QR 6 to QR 7.", "Writing QR 6 and 5 dh. Response: “Half of 100 dh is how many dirhams?”",
          tools=[NLT(600, 700, 650)]),
        N("In this problem we convert to dirhams.", "QR 3 = 300 dh, + 40 dh = 340 dh.", ["QR 3 = 300 dh.", "+ 40 = 340."],
          "Frame: “QR 3 and 40 dh = 340 dh.”", "Build it with notes and coins.", "Writing 34. Response: “How many dirhams in QR 3?”",
          stuck="Gate: if halfway is not secure, run the instructional assistant pre-teach first.", tools=[C((1, 1, 1), (25, 10, 5))]),
    ],
    "ido": [
        N("In this problem we round to the nearest riyal.", "QR 6 and 55 dh is between QR 6 and QR 7; it is past halfway (QR 6 and 50 dh), so closer to QR 7.",
          ["Ends: QR 6 and QR 7.", "Halfway: QR 6 and 50 dh.", "55 dh is past 50 dh.", "About QR 7."], "Point: “ends”, “halfway”, “closer”.",
          "Walk a finger along the line to the arrow.", "Writing QR 6 (keeps the riyal). Response: “Past halfway: which end is closer?”",
          say="“Is it before or past halfway?”", student="“QR 6 and 55 dh is about QR 7.”", tools=[NLT(600, 700, 655)]),
        N("In this problem we round to the nearest 10 dirhams.", "The ends are the 10s of dirhams around it: 230 dh and 240 dh. Halfway is 235 dh.",
          ["Ends: 230 dh and 240 dh.", "Halfway: 235 dh.", "234 dh is before halfway.", "About 230 dh."], "Frame: “234 dh is closer to 230 dh.”",
          "Use 10 dh coins and 1 dh coins.", "Writing 200 dh (nearest 100). Response: “Nearest 10 dirhams: the ends are 230 dh and 240 dh.”",
          tools=[NLT(230, 240, 234, 1)]),
        N("In this problem we estimate a total.", "Round each price, then add the rounded amounts: about QR 8. An estimate is quick and close.",
          ["QR 4 and 85 dh is about QR 5.", "QR 2 and 70 dh is about QR 3.", "5 + 3 = 8.", "About QR 8."], "Frame: “The total is about QR ___.”",
          "Draw both rounding lines.", "Adding the exact amounts. Response: “Round first. Then add.”", tools=[{"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [5, 3], "unit": "QR"}]),
    ],
    "wedo": [
        N("In this problem we round QR 8 and 49 dh.", "QR 8 and 49 dh is just before halfway (QR 8 and 50 dh), so it rounds down to QR 8.",
          ["Ends: QR 8 and QR 9.", "Halfway: QR 8 and 50 dh.", "49 dh is before 50 dh.", "About QR 8."], "Frame: “It is before halfway.”",
          "Count on 1 dh from QR 8 and 49 dh to QR 8 and 50 dh.", "Writing QR 9. Response: “Is 49 past 50?”", tools=[NLT(800, 900, 849)]),
        N("In this problem the amount is exactly halfway.", "395 dh is halfway between 390 dh and 400 dh. Halfway rounds up.",
          ["Ends: 390 dh and 400 dh.", "395 dh is halfway.", "Halfway rounds up: 400 dh."], "Frame: “Halfway rounds up.”",
          "Mark halfway on the line.", "Writing 390 dh. Response: “Halfway goes up.”", tools=[NLT(390, 400, 395, 1)]),
        N("In this problem we use an estimate to decide.", "Round each price: QR 7 + QR 3 = QR 10. Both were rounded up, so the real cost is a little less: QR 10 is enough.",
          ["QR 6 and 95 dh is about QR 7.", "QR 2 and 80 dh is about QR 3.", "About QR 10.", "Both rounded up: yes, enough."], "Frame: “It is about ___, so ___.”",
          "Use notes to show QR 10.", "Saying no (estimate = 10 exactly). Response: “Did we round up or down?”", tools=[C((5, 5))]),
        N("In this problem we choose the best estimate.", "Round each: QR 4 and QR 6. 4 + 6 = 10.", ["QR 4 and 12 dh is about QR 4.", "QR 5 and 89 dh is about QR 6.", "Circle b) QR 10."],
          "Read each choice aloud.", "Round each on a line.", "Circling QR 9 (rounds both down). Response: “Is QR 5 and 89 dh closer to QR 5 or QR 6?”"),
    ],
    "youdo": [
        N("In this problem we round to the nearest riyal.", "QR 5 and 20 dh is before halfway (QR 5 and 50 dh): about QR 5.", ["Ends: QR 5, QR 6.", "Before halfway.", "QR 5."],
          "Frame: “It is about QR 5.”", "Point along the line.", "Writing QR 6. Response: “Is it past halfway?”", tell="“Find halfway first.”", tools=[NLT(500, 600, 520)]),
        N("In this problem we round to the nearest riyal.", "QR 7 and 80 dh is past halfway: about QR 8.", ["Ends: QR 7, QR 8.", "Past halfway.", "QR 8."],
          "Frame: “It is about QR 8.”", "Point along the line.", "Writing QR 7. Response: “Which end is closer?”", tell="“Which end is closer?”", tools=[NLT(700, 800, 780)]),
        N("In this problem we round to the nearest 10 dirhams.", "Ends 140 dh and 150 dh; 146 dh is past halfway (145 dh).",
          ["Ends: 140 dh, 150 dh.", "Halfway: 145 dh.", "Past halfway: 150 dh."], "Frame: “It is about 150 dh.”", "Use 10 dh and 1 dh coins.",
          "Writing 100 dh (nearest 100). Response: “Nearest 10 dirhams.”", tell="“Look at the ends of the line.”", tools=[NLT(140, 150, 146, 1)]),
        N("In this problem we estimate a total.", "Round each amount to the nearest riyal, then add: 3 + 5 = 8.", ["QR 3 and 10 dh is about QR 3.", "QR 4 and 95 dh is about QR 5.", "About QR 8."],
          "Frame: “The total is about QR 8.”", "Draw 2 quick rounding lines.", "Writing QR 8 and 5 dh (exact). Response: “Estimate: round first.”",
          tell="“Round each amount. Then add.”", tools=[{"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [3, 5], "unit": "QR"}]),
        N("In this problem we check a statement.", "QR 6 and 50 dh is exactly halfway, and halfway rounds up to QR 7.", ["Ends: QR 6, QR 7.", "QR 6 and 50 dh is halfway.", "Rounds up: false."],
          "Frame: “It is false because ___.”", "Mark halfway on a line.", "Circling true. Response: “What do we do at halfway?”",
          tell="“Halfway rounds up.”", tools=[NLT(600, 700, 650)]),
        N("In this problem we circle all that apply.", "Round each: QR 3 and 60 dh → 4, QR 4 and 45 dh → 4, QR 4 and 50 dh → 5, QR 3 and 49 dh → 3.",
          ["QR 3 and 60 dh: yes.", "QR 4 and 45 dh: yes.", "QR 4 and 50 dh: no, 5.", "QR 3 and 49 dh: no, 3."], "Frame: “___ rounds to QR 4.”", "Round each on a line from QR 3 to QR 5.",
          "Circling only amounts that start with QR 4. Response: “QR 3 and 60 dh is close to QR 4 too.”", tell="“Round every amount. Circle all that match.”", tools=[NLT(300, 500, 400)]),
        N("In this problem Omar buys 3 things.", "Round each price, add the estimates, compare with QR 12.",
          ["QR 5 and 85 dh is about 6, QR 2 and 10 dh about 2, QR 3 and 90 dh about 4.", "6 + 2 + 4 = 12.", "2 of 3 rounded up: about QR 12, yes."],
          "Frame: “Step 1: round. Step 2: add. Step 3: compare.”", "Use the grid for the 3 steps.", "Adding exact prices slowly. Response: “Estimate: round first.”",
          tell="“Round. Add. Compare with QR 12.”", reveals="Uses estimates to decide.", tools=[C((10, 1, 1))]),
        N("In this problem Huda gets change.", "Round QR 8 and 95 dh to QR 9, then subtract from QR 20: about QR 11.", ["QR 8 and 95 dh is about QR 9.", "20 − 9 = 11.", "About QR 11."],
          "Frame: “The change is about QR ___.”", "Count on from QR 9 to QR 20 on a line.", "Adding instead of subtracting. Response: “Change: what is left?”",
          tell="“Round. Then subtract from QR 20.”", reveals="Estimates change. Skip if overloaded.", tools=[{"k": "barmodel", "mode": "partwhole", "whole": 20, "parts": [9, "?"], "unit": "QR"}]),
    ],
    "exit": [
        N("In this problem we round.", "QR 7.", ["Past halfway: up."], "Read the question aloud.", "Read aloud.",
          "Writing QR 6. Note it; do not correct now.", reveals="Rounds to the nearest riyal."),
        N("In this problem we estimate a total.", "QR 8.", ["5 + 3."], "Read the question aloud.", "Read aloud.",
          "Writing QR 7 and 55 dh (exact). Note it for tomorrow.", reveals="Rounds, then adds."),
    ],
})
keep_amounts(L)

# ---------- 27 Nov gap fix: warm-up box notes, a support card on every problem (defs/_g3gap.py)
from defs._g3gap import done, S, W, wmul, wsub, NL, MON, PV, BAR  # noqa: E402


def amt(r, d):
    return f"QR {r} and {d} dh" if d else f"QR {r}"


def rr(r, d):
    """support card: round QR r and d dh to the nearest riyal."""
    to = r + 1 if d >= 50 else r
    side = "50 dh or more: round up" if d >= 50 else "less than 50 dh: round down"
    return S([f"Make a floor line from QR {r} to QR {r + 1}. Put a sticky note at the halfway, QR {r} and 50 dh.", f"Stand on {amt(r, d)}: {side}.", f"It rounds to QR {to}."],
             [f"Draw the line in dirhams: {r * 100} to {(r + 1) * 100}. Mark {r * 100 + 50}.", f"Mark {r * 100 + d}. Which end is nearer?"],
             "“50 dh or more rounds up.”", [NL(r * 100, (r + 1) * 100, 10, labels="ends", marks=[r * 100 + 50, r * 100 + d])])


def r10(n):
    lo = n // 10 * 10
    to = lo + 10 if n % 10 >= 5 else lo
    return S([f"Make a floor line from {lo} dh to {lo + 10} dh. Stand on {n} dh.", f"Walk to the nearer end: {to} dh."], [f"Draw the line. Mark the halfway {lo + 5}.", f"{n} is {'past' if n % 10 >= 5 else 'before'} halfway."],
             f"“{n} dh is nearer {to} dh.”", [NL(lo, lo + 10, 1, labels="ends", marks=[lo + 5, n])])


def tot(items, enough=None):
    rs = [r + (1 if d >= 50 else 0) for r, d in items]
    st = [f"Round each price to the nearest riyal: " + ", ".join(f"{amt(r, d)} is about QR {x}" for (r, d), x in zip(items, rs)) + ".", f"Add the rounded riyals: {' + '.join(map(str, rs))} = {sum(rs)}."]
    if enough: st.append(f"Compare with QR {enough}.")
    return S(st, ["Draw a bar model. Write each rounded price in a part.", "The whole is the estimate."], "“Round first. Then add.”", [BAR(rs, unit="QR")])


done(L, warm=[
    wmul(7, 8),
    W("In this box we change QR 2 and 45 dh to dirhams.", ["QR 1 is 100 dh, so QR 2 is 200 dh.", "Add the 45 dh.", "245 dh."],
      "Riyals are hundreds of dirhams.", "Frame: “QR 2 and 45 dh is ___ dh.”", "Show 2 play QR 1 notes and 45 dh in coins.",
      "Writing 2,45 or 47. Response: “QR 2 is 200 dh. Then add 45.”", [MON([1, 1], [25, 10, 10]), PV(245, ["H", "T", "O"])],
      S(["Lay 2 QR 1 notes and 45 dh in coins.", "Count: 100, 200, then 45 more: 245."], ["Draw an H T O chart: 2, 4, 5.", "Read: 245."], "“2 riyals is 200 dirhams.”", [PV(245, ["H", "T", "O"])])),
    W("In this box we round 352 to the nearest 100.", ["352 is between 300 and 400.", "The tens digit is 5: 5 or more rounds up.", "400."],
      "Find the 2 hundreds on each side. Which is nearer?", "Frame: “352 is nearer ___.”", "Use a number line from 300 to 400.",
      "Writing 300 or 350. Response: “Is 352 past the halfway, 350?”", [NL(300, 400, 10, labels="ends", marks=[350, 352])],
      S(["Make a floor line from 300 to 400. Stand on 352.", "It is just past halfway: walk to 400."], ["Draw the line. Mark the halfway 350.", "352 is past 350: round up."], "“352 is nearer 400.”", [NL(300, 400, 10, labels="ends", marks=[350, 352])])),
    wsub(1000, 350),
], sup={
    "prereq": [
        r10(46),
        S(["Make a floor line from QR 6 to QR 7.", "Fold it in half: QR 6 and 50 dh."], ["Draw the line in dirhams: 600 to 700.", "Halfway is 650."], "“Half of 100 dh is 50 dh.”", [NL(600, 700, 10, labels="ends", marks=[650])]),
        S(["Lay 3 QR 1 notes and 40 dh in coins.", "Count: 100, 200, 300, then 40 more: 340 dh."], ["Draw an H T O chart: 3, 4, 0.", "Read: 340."], "“3 riyals is 300 dirhams.”", [MON([1, 1, 1], [25, 10, 5]), PV(340, ["H", "T", "O"])]),
    ],
    "ido": [rr(6, 55), r10(234), tot([(4, 85), (2, 70)])],
    "wedo": [
        rr(8, 49), r10(395),
        S(["Round each thing to the nearest riyal: QR 6 and 95 dh is about QR 7. QR 2 and 80 dh is about QR 3.", "Add: 7 + 3 = 10. Both rounded up, so the real total is less than QR 10: enough."], ["Draw a bar model: 7 and 3. The whole is 10.", "Put QR 10 under it."], "“Round first. Then compare.”", [MON([5, 5], []), BAR([7, 3], unit="QR")]),
        tot([(4, 12), (5, 89)]),
    ],
    "youdo": [
        rr(5, 20), rr(7, 80), r10(146), tot([(3, 10), (4, 95)]), rr(6, 50),
        S(["Make a floor line from QR 3 to QR 5. Mark QR 3 and 50 dh and QR 4 and 50 dh.", "Every amount between those 2 marks rounds to QR 4."], ["Draw the line in dirhams: 300 to 500. Mark 350 and 450.", "Circle the amounts between them."],
          "“QR 4 is the nearest riyal for everything from QR 3 and 50 dh to just under QR 4 and 50 dh.”", [NL(300, 500, 10, labels="ends", marks=[350, 400, 450])]),
        tot([(5, 85), (2, 10), (3, 90)], enough=12),
        S(["Round the bag to the nearest riyal: QR 9.", "Count on from QR 9 to QR 20 with play notes: 11."], ["Draw a bar of QR 20. Mark QR 9 for the bag.", "The other part is the change: about QR 11."], "“Round first. Then subtract.”", [BAR([9, "?"], whole=20, unit="QR")]),
    ],
    "exit": [rr(6, 55), tot([(4, 85), (2, 70)])],
})

# ---------- best tools (G3 best-tools wave, 27 Nov; handoff/team/BESTTOOLS.md) ----------
# Each problem's 2-3 best tools, best first, pre-loaded with its own numbers (rank 1 = the model that shows the
# problem's structure; planned tools show as coming soon, at least one built tool in every row), then the Visual /
# concrete support card's (concrete_tool, visual_tool). Called last, after any no_slash / post-processing.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "array", "rows": 7, "cols": 8, "showTotal": True}, {"k": "countingstick", "step": 8, "ask": [7]}, {"k": "multchart", "col": 8, "hit": [7, 8]}],
        [{"k": "coins", "bills": [1, 1], "coins": [25, 10, 10], "grade": 3}, {"k": "numberline", "from": 0, "to": 250, "step": 10, "labels": "ends", "jumps": [[0, 100, "+100"], [100, 200, "+100"], [200, 225, "+25"], [225, 235, "+10"], [235, 245, "+10"]], "label": "dh"}, {"k": "doublenumberline", "top": {"from": 0, "to": 3, "step": 1, "label": "QR"}, "bottom": {"from": 0, "to": 300, "step": 100, "label": "dh"}, "pairs": [["QR 2 and 45 dh", "?"]], "answers": [245]}],
        [{"k": "numberline", "from": 300, "to": 400, "step": 10, "labels": "ends", "marks": [350, 352]}, {"k": "compare", "a": 350, "b": 352, "towers": True}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 350}],
        [{"k": "base10", "a": 1000, "b": 350, "op": "-", "cols": ["Th", "H", "T", "O"]}, {"k": "column", "op": "-", "a": 1000, "b": 350, "mode": "steps"}, {"k": "pvchart", "digits": 1000}],
    ],
    "prereq": [
        [{"k": "numberline", "from": 40, "to": 50, "step": 1, "labels": "ends", "marks": [46]}, {"k": "zoomline", "n": 46, "from": 40, "to": 50, "round": "10", "showHalf": True}, {"k": "compare", "a": 45, "b": 46, "towers": True}],
        [{"k": "numberline", "from": 600, "to": 700, "step": 10, "labels": "ends", "marks": [650]}, {"k": "coins", "bills": [5, 1], "coins": [50], "grade": 3}, {"k": "estimateline", "from": 600, "to": 700, "half": True, "ticks": "none", "n": 650}],
        [{"k": "coins", "bills": [1, 1, 1], "coins": [25, 10, 5], "grade": 3}, {"k": "numberline", "from": 0, "to": 400, "step": 100, "labels": "ends", "jumps": [[0, 100, "+100"], [100, 200, "+100"], [200, 300, "+100"], [300, 325, "+25"], [325, 335, "+10"], [335, 340, "+5"]], "label": "dh"}, {"k": "doublenumberline", "top": {"from": 0, "to": 4, "step": 1, "label": "QR"}, "bottom": {"from": 0, "to": 400, "step": 100, "label": "dh"}, "pairs": [["QR 3 and 40 dh", "?"]], "answers": [340]}],
    ],
    "ido": [
        [{"k": "numberline", "from": 600, "to": 700, "step": 10, "labels": "ends", "marks": [655]}, {"k": "coins", "bills": [5, 1], "coins": [50, 5], "grade": 3}, {"k": "zoomline", "n": 655, "from": 600, "to": 700, "round": "100", "showHalf": True}],
        [{"k": "numberline", "from": 230, "to": 240, "step": 1, "labels": "ends", "marks": [234]}, {"k": "coins", "bills": [1, 1], "coins": [25, 5, 1, 1, 1, 1], "grade": 3}, {"k": "zoomline", "n": 234, "from": 230, "to": 240, "round": "10", "showHalf": True}],
        [{"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [5, 3], "unit": "QR"}, {"k": "numberline", "from": 0, "to": 8, "step": 1, "labels": "ends", "jumps": [[0, 5, "+5"], [5, 8, "+3"]], "label": "QR"}, {"k": "column", "op": "+", "a": 5, "b": 3, "mode": "steps"}],
    ],
    "wedo": [
        [{"k": "numberline", "from": 800, "to": 900, "step": 10, "labels": "ends", "marks": [849]}, {"k": "coins", "bills": [5, 1, 1, 1], "coins": [25, 10, 10, 1, 1, 1, 1], "grade": 3}, {"k": "zoomline", "n": 849, "from": 800, "to": 900, "round": "100", "showHalf": True}],
        [{"k": "numberline", "from": 390, "to": 400, "step": 1, "labels": "ends", "marks": [395]}, {"k": "coins", "bills": [1, 1, 1], "coins": [50, 25, 10, 10], "grade": 3}, {"k": "zoomline", "n": 395, "from": 390, "to": 400, "round": "10", "showHalf": True}],
        [{"k": "coins", "bills": [5, 5], "coins": [], "grade": 3}, {"k": "doublenumberline", "top": {"from": 0, "to": 10, "step": 1, "label": "QR"}, "bottom": {"from": 0, "to": 1000, "step": 100, "label": "dh"}, "pairs": [[10, "?"]], "answers": [1000]}, {"k": "barmodel", "mode": "partwhole", "parts": [7, 3], "whole": "?", "unit": "QR"}],
        [{"k": "barmodel", "mode": "partwhole", "parts": [4, 6], "whole": "?", "unit": "QR"}, {"k": "numberline", "from": 0, "to": 10, "step": 1, "labels": "ends", "jumps": [[0, 4, "+4"], [4, 10, "+6"]], "label": "QR"}, {"k": "column", "op": "+", "a": 4, "b": 6, "mode": "steps"}],
    ],
    "youdo": [
        [{"k": "numberline", "from": 500, "to": 600, "step": 10, "labels": "ends", "marks": [520]}, {"k": "coins", "bills": [5], "coins": [10, 10], "grade": 3}, {"k": "zoomline", "n": 520, "from": 500, "to": 600, "round": "100", "showHalf": True}],
        [{"k": "numberline", "from": 700, "to": 800, "step": 10, "labels": "ends", "marks": [780]}, {"k": "coins", "bills": [5, 1, 1], "coins": [50, 25, 5], "grade": 3}, {"k": "zoomline", "n": 780, "from": 700, "to": 800, "round": "100", "showHalf": True}],
        [{"k": "numberline", "from": 140, "to": 150, "step": 1, "labels": "ends", "marks": [146]}, {"k": "coins", "bills": [1], "coins": [25, 10, 10, 1], "grade": 3}, {"k": "zoomline", "n": 146, "from": 140, "to": 150, "round": "10", "showHalf": True}],
        [{"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [3, 5], "unit": "QR"}, {"k": "barbuilder", "story": "Estimate the total. Round to the nearest riyal. QR 3 and 10 dh + QR 4 and 95 dh", "target": {"mode": "partwhole", "whole": "?", "parts": [3, 5], "unit": "QR"}}, {"k": "numberline", "from": 0, "to": 8, "step": 1, "labels": "ends", "jumps": [[0, 3, "+3"], [3, 8, "+5"]], "label": "QR"}],
        [{"k": "numberline", "from": 600, "to": 700, "step": 10, "labels": "ends", "marks": [650]}, {"k": "coins", "bills": [5, 1], "coins": [50], "grade": 3}, {"k": "estimateline", "from": 600, "to": 700, "half": True, "ticks": "none", "n": 650}],
        [{"k": "numberline", "from": 300, "to": 500, "step": 10, "labels": "ends", "marks": [400]}, {"k": "coins", "bills": [1, 1, 1, 1], "coins": [], "grade": 3}, {"k": "estimateline", "from": 300, "to": 500, "half": True, "ticks": "none", "n": 400}],
        [{"k": "coins", "bills": [10, 1, 1], "coins": [], "grade": 3}, {"k": "doublenumberline", "top": {"from": 0, "to": 12, "step": 1, "label": "QR"}, "bottom": {"from": 0, "to": 1200, "step": 100, "label": "dh"}, "pairs": [[12, "?"]], "answers": [1200]}, {"k": "barmodel", "mode": "partwhole", "parts": [6, 2, 4], "whole": "?", "unit": "QR"}],
        [{"k": "barmodel", "mode": "partwhole", "whole": 20, "parts": [9, "?"], "unit": "QR"}, {"k": "barbuilder", "story": "Huda pays for a bag with QR 20. The bag costs QR 8 and 95 dh. Estimate her change.", "target": {"mode": "partwhole", "whole": 20, "parts": [9, "?"], "unit": "QR"}}, {"k": "numberline", "from": 0, "to": 20, "step": 1, "labels": "ends", "jumps": [[0, 9, "+9"], [9, 20, "+11"]], "label": "QR"}],
    ],
    "exit": [
        [{"k": "numberline", "from": 600, "to": 700, "step": 10, "labels": "ends", "marks": [650, 655]}, {"k": "coins", "bills": [5, 1], "coins": [50, 5], "grade": 3}, {"k": "zoomline", "n": 655, "from": 600, "to": 700, "round": "100", "showHalf": True}],
        [{"k": "barmodel", "mode": "partwhole", "parts": [5, 3], "whole": "?", "unit": "QR"}, {"k": "numberline", "from": 0, "to": 8, "step": 1, "labels": "ends", "jumps": [[0, 5, "+5"], [5, 8, "+3"]], "label": "QR"}, {"k": "column", "op": "+", "a": 5, "b": 3, "mode": "steps"}],
    ],
})
set_support_tools(L, {
    "warm": [
        ({"k": "array", "rows": 7, "cols": 8, "showTotal": True}, {"k": "array", "rows": 7, "cols": 8, "showTotal": True}),
        ({"k": "coins", "bills": [1, 1], "coins": [25, 10, 10], "grade": 3}, {"k": "pvchart", "digits": 245, "cols": ["H", "T", "O"]}),
        ({"k": "numberline", "from": 300, "to": 400, "step": 10, "labels": "ends", "marks": [350, 352]}, {"k": "numberline", "from": 300, "to": 400, "step": 10, "labels": "ends", "marks": [350, 352]}),
        ({"k": "base10", "a": 1000, "b": 350, "op": "-", "cols": ["Th", "H", "T", "O"]}, {"k": "pvchart", "digits": 1000}),
    ],
    "prereq": [
        ({"k": "numberline", "from": 40, "to": 50, "step": 1, "labels": "ends", "marks": [46]}, {"k": "numberline", "from": 40, "to": 50, "step": 1, "labels": "ends", "marks": [46]}),
        ({"k": "coins", "bills": [5, 1], "coins": [50], "grade": 3}, {"k": "numberline", "from": 600, "to": 700, "step": 10, "labels": "ends", "marks": [650]}),
        ({"k": "coins", "bills": [1, 1, 1], "coins": [25, 10, 5], "grade": 3}, {"k": "pvchart", "digits": 340, "cols": ["H", "T", "O"]}),
    ],
    "ido": [
        ({"k": "coins", "bills": [5, 1], "coins": [50, 5], "grade": 3}, {"k": "numberline", "from": 600, "to": 700, "step": 10, "labels": "ends", "marks": [655]}),
        ({"k": "coins", "bills": [1, 1], "coins": [25, 5, 1, 1, 1, 1], "grade": 3}, {"k": "numberline", "from": 230, "to": 240, "step": 1, "labels": "ends", "marks": [234]}),
        ({"k": "barmodel", "mode": "partwhole", "parts": [5, 3], "whole": "?", "unit": "QR"}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [5, 3], "unit": "QR"}),
    ],
    "wedo": [
        ({"k": "coins", "bills": [5, 1, 1, 1], "coins": [25, 10, 10, 1, 1, 1, 1], "grade": 3}, {"k": "numberline", "from": 800, "to": 900, "step": 10, "labels": "ends", "marks": [849]}),
        ({"k": "coins", "bills": [1, 1, 1], "coins": [50, 25, 10, 10], "grade": 3}, {"k": "numberline", "from": 390, "to": 400, "step": 1, "labels": "ends", "marks": [395]}),
        ({"k": "coins", "bills": [5, 5], "coins": [], "grade": 3}, {"k": "barmodel", "mode": "partwhole", "parts": [7, 3], "whole": "?", "unit": "QR"}),
        ({"k": "barmodel", "mode": "partwhole", "parts": [4, 6], "whole": "?", "unit": "QR"}, {"k": "barmodel", "mode": "partwhole", "parts": [4, 6], "whole": "?", "unit": "QR"}),
    ],
    "youdo": [
        ({"k": "coins", "bills": [5], "coins": [10, 10], "grade": 3}, {"k": "numberline", "from": 500, "to": 600, "step": 10, "labels": "ends", "marks": [520]}),
        ({"k": "coins", "bills": [5, 1, 1], "coins": [50, 25, 5], "grade": 3}, {"k": "numberline", "from": 700, "to": 800, "step": 10, "labels": "ends", "marks": [780]}),
        ({"k": "coins", "bills": [1], "coins": [25, 10, 10, 1], "grade": 3}, {"k": "numberline", "from": 140, "to": 150, "step": 1, "labels": "ends", "marks": [146]}),
        ({"k": "barmodel", "mode": "partwhole", "parts": [3, 5], "whole": "?", "unit": "QR"}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [3, 5], "unit": "QR"}),
        ({"k": "coins", "bills": [5, 1], "coins": [50], "grade": 3}, {"k": "numberline", "from": 600, "to": 700, "step": 10, "labels": "ends", "marks": [650]}),
        ({"k": "coins", "bills": [1, 1, 1, 1], "coins": [], "grade": 3}, {"k": "numberline", "from": 300, "to": 500, "step": 10, "labels": "ends", "marks": [400]}),
        ({"k": "coins", "bills": [10, 1, 1], "coins": [], "grade": 3}, {"k": "barmodel", "mode": "partwhole", "parts": [6, 2, 4], "whole": "?", "unit": "QR"}),
        ({"k": "barmodel", "mode": "partwhole", "parts": [9, "?"], "whole": 20, "unit": "QR"}, {"k": "barmodel", "mode": "partwhole", "whole": 20, "parts": [9, "?"], "unit": "QR"}),
    ],
    "exit": [
        ({"k": "coins", "bills": [5, 1], "coins": [50, 5], "grade": 3}, {"k": "numberline", "from": 600, "to": 700, "step": 10, "labels": "ends", "marks": [650, 655]}),
        ({"k": "barmodel", "mode": "partwhole", "parts": [5, 3], "whole": "?", "unit": "QR"}, {"k": "barmodel", "mode": "partwhole", "parts": [5, 3], "whole": "?", "unit": "QR"}),
    ],
})
