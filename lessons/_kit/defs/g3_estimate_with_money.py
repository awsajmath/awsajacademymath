"""Grade 3 · Estimate with money (US: dollars & cents) (3.NBT.A.1, 4.MD.A.2), taught in Qatari money (QR 4.85).
Sources: WRM Y4 Summer Block 2 (Money) Step 4 teaching slides, worksheet, answers, true or false, TA pre-teach and its
Guide D teaching guide (Curriculum Hub). Round an amount to the nearest riyal or the nearest 10 dirhams on a number line
with the halfway point marked, then use rounded amounts to estimate totals and change. Pictures redrawn: rounding number
lines (ends, halfway, a red arrow), shop items with price tags. Test formats added: 3-option multiple choice, circle all
that apply, true or false with "Explain why", 2-step problems with their own grid. Year build yb53 (24 Nov)."""
from defs._yb53 import (gd, N, attach, finish_warm, guide, big, fr, pick, wq, Wm, calc, TF, choices, keep_amounts,
                        mc, lines, shop, rline)

NLT = lambda a, b, t: {"k": "numberline", "from": a, "to": b, "step": 0.1, "labels": "ends", "marks": [t]}
C = lambda bills=(), coins=(), **k: {"k": "coins", "bills": list(bills), "coins": list(coins), "grade": 3, **k}

WARM4 = [
    calc("7 × 8 =", "56", "Multiplication", "fluency"),
    Wm(big("QR 2.45 = {B} dh"), "245", "QR 2.45 = ___ dh", "Money", "last week"),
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
        dict(q=wq("What is halfway between 6 and 7?", None, "{B}"), a="6.5", slide="What is halfway between 6 and 7?"),
        dict(q=big("QR 3.40 =") + big("{B} dh"), a="340", slide="QR 3.40 = ___ dh"),
    ],
    intro=dict(
        vocab=[("estimate", "a close answer, not exact"), ("round", "change to the nearest riyal or 10 dh"), ("halfway", "the middle of 2 numbers")],
        svg=rline("QR 6", "QR 7", 0.55, "QR 6.55", mid="QR 6.50"),
        rule="QR 6.55 is past halfway (QR 6.50). It is closer to QR 7. QR 6.55 rounds to QR 7.",
        stem="___ is closer to ___ than ___, so it is about ___.",
    ),
    ido=[
        dict(prompt="Round QR 6.55 to the nearest riyal.", svg=rline("QR 6", "QR 7", 0.55, "QR 6.55", mid="QR 6.50"), work=fr("about QR {B}"), a="QR 7",
             notes="Halfway is QR 6.50. QR 6.55 is past halfway, so it is closer to QR 7."),
        dict(prompt="Round QR 2.34 to the nearest 10 dirhams.", svg=rline("QR 2.30", "QR 2.40", 0.4, "QR 2.34", mid="QR 2.35"), work=fr("about QR {B}"),
             a="QR 2.30", notes="Between QR 2.30 and QR 2.40. Halfway is QR 2.35. QR 2.34 is before halfway: QR 2.30."),
        dict(prompt="Estimate the total cost. Round each price to the nearest riyal.", svg=shop([("juice", "QR 4.85"), ("book", "QR 2.70")], s=90, fs=26),
             work=fr("QR {S} + QR {S} = QR {S}"), a="QR 5 + QR 3 = QR 8", notes="QR 4.85 rounds to QR 5. QR 2.70 rounds to QR 3. 5 + 3 = 8: about QR 8."),
    ],
    wedo=[
        dict(prompt="Round QR 8.49 to the nearest riyal.", svg=rline("QR 8", "QR 9", 0.49, "QR 8.49", mid="QR 8.50"), work=fr("about QR {B}"), a="QR 8",
             notes="QR 8.49 is just before halfway (QR 8.50), so it is closer to QR 8."),
        dict(prompt="Round QR 3.95 to the nearest 10 dirhams.", svg=rline("QR 3.90", "QR 4.00", 0.5, "QR 3.95", mid=None), work=fr("about QR {B}"),
             a="QR 4.00", notes="QR 3.95 is exactly halfway between QR 3.90 and QR 4.00. Halfway rounds up: QR 4.00."),
        dict(prompt="Sara has QR 10. She wants these 2 things. Estimate. Is QR 10 enough?", svg=shop([("cap", "QR 6.95"), ("pencil", "QR 2.80")], s=90, fs=26),
             work=fr("about QR {S} + QR {S} = QR {S}") + fr(pick("yes", "no")), a="about QR 7 + QR 3 = QR 10; yes (exact QR 9.75)",
             notes="Round: QR 7 and QR 3, about QR 10. Both prices rounded up, so the real total is less than QR 10: yes."),
        dict(prompt="What is the best estimate? QR 4.12 + QR 5.89", work=mc(["QR 9", "QR 10", "QR 11"]), a="b) QR 10",
             notes="QR 4.12 rounds to QR 4. QR 5.89 rounds to QR 6. 4 + 6 = 10."),
    ],
    youdo=[
        dict(stars=1, prompt="Round QR 5.20 to the nearest riyal.", svg=rline("QR 5", "QR 6", 0.2, "QR 5.20", mid="QR 5.50"), work=fr("about QR {B}"), a="QR 5"),
        dict(stars=1, prompt="Round QR 7.80 to the nearest riyal.", svg=rline("QR 7", "QR 8", 0.8, "QR 7.80", mid="QR 7.50"), work=fr("about QR {B}"), a="QR 8"),
        dict(stars=1, prompt="Round QR 1.46 to the nearest 10 dirhams.", svg=rline("QR 1.40", "QR 1.50", 0.6, "QR 1.46", mid="QR 1.45"), work=fr("about QR {B}"), a="QR 1.50"),
        dict(stars=2, prompt="Estimate the total. QR 3.10 + QR 4.95", work=fr("QR {S} + QR {S} = QR {S}"), a="QR 3 + QR 5 = QR 8"),
        dict(stars=2, prompt="True or false? QR 6.50 rounds to QR 6. Explain why.", work=TF + fr("because") + lines(1),
             a="False. QR 6.50 is halfway, and halfway rounds up to QR 7."),
        dict(stars=2, prompt="Circle all the amounts that round to QR 4.", work=choices(["QR 3.60", "QR 4.45", "QR 4.50", "QR 3.49"]), a="QR 3.60 and QR 4.45"),
        dict(stars=3, prompt="Omar has QR 12. He wants a book for QR 5.85, a juice for QR 2.10 and a cap for QR 3.90. Estimate. Is QR 12 enough?",
             work=fr("about QR {B}") + fr(pick("yes", "no")), a="about QR 6 + QR 2 + QR 4 = QR 12; yes (exact QR 11.85)", multistep=True),
        dict(stars=3, prompt="Huda pays for a bag with QR 20. The bag costs QR 8.95. Estimate her change.",
             work=fr("about QR {B}"), a="about QR 11 (QR 20 − QR 9)", multistep=True),
    ],
    exit=[
        dict(wide=True, prompt="Round QR 6.55 to the nearest riyal.", work=fr("about QR {B}"), a="QR 7"),
        dict(wide=True, prompt="Estimate: QR 4.85 + QR 2.70. Round to the nearest riyal.", work=fr("about QR {B}"), a="QR 8"),
    ],
)
L["student_intro"] = "In this lesson we will round amounts of money and use them to estimate."
finish_warm(L, WARM4, "Use 7 × 8 = 56 from the 8s; build QR 2.45 with notes and coins; mark halfway (350) on a number line; count on from 350 to 1,000.")

L["guide_src"] = "Guide D · WRM Y4 · Summer · Block 2 · Step 4 · Estimate with money"
L["guide_url"] = "https://drive.google.com/file/d/1Cd2KdOOcAa-Yx3nLhFpSMLX3sd0hw6aK/view"
L["guide"] = guide(
    one="We estimate with money by rounding each amount to the nearest riyal or 10 dh on a number line (which end is closer?), then calculating with the rounded amounts: “___ is closer to ___ than ___, so it is about ___.”",
    dnm="mark the halfway point first. Past halfway rounds up, before halfway rounds down, exactly halfway rounds up.",
    model="A number line from one riyal to the next with the halfway point marked and a red arrow at the amount; price tags for totals.",
    avoid="Rounding by looking only at the first digit after the point without the line. Saying an estimate is “wrong” because it is not exact.",
    strands=["multiplication (fluency)", "money (last week)", "rounding (last month)", "subtraction (last term)"],
    checks=["46 rounds to 50.", "Halfway between 6 and 7 is 6.5.", "QR 3.40 = 340 dh."],
    gate="if students cannot find the halfway point, rounding is guesswork: mark halfway on the line first (TA pre-teach), then judge which end is closer.",
    vocab=[("estimate", "a close answer, not exact"), ("round", "change to the nearest riyal or 10 dh"), ("halfway", "the middle of 2 numbers")],
    words=["“Which 2 riyals is it between?”", "“Where is halfway?”", "“Is it before or past halfway? So which end is closer?”", "“About how much is the total?”"],
    routine="Find the 2 ends, mark halfway, place the amount, say which end is closer, write “about QR ___”.",
    route=["Recall: rounding 46 to 50 on a number line.", "Round QR 6.55 to the nearest riyal: ends QR 6 and QR 7, halfway QR 6.50.",
           "Round to the nearest 10 dh: QR 2.34 is between QR 2.30 and QR 2.40.", "Exactly halfway rounds up (QR 3.95 to QR 4.00).",
           "Estimate totals with rounded prices.", "Use an estimate to decide: is it enough? About how much change?"],
    ido_watch=["<b>Rounds QR 6.55 to QR 6 (looks at the 6):</b> “Which end is closer? Is it past halfway?”",
               "<b>Rounds QR 2.34 to QR 2 when asked for 10 dirhams:</b> “The ends are QR 2.30 and QR 2.40.”"],
    talk="Partner A says the 2 ends. Partner B says halfway. Together: “___ is closer to ___, so it is about ___.” Swap.",
    wedo_watch=["<b>Rounds QR 8.49 up:</b> “Is 49 past 50?”", "<b>Adds the exact prices to decide enough:</b> “Estimate first: round each one.”"],
    stuck="Use the number line tool: mark the ends and halfway, place the amount, then point to the closer end.",
    indep="Check every student's first ★ problem within 2 minutes. Keep number lines and coins on the tables. Read each question aloud.",
    skip="Protect: round to the nearest riyal on a number line. Leave the ★★★ shopping problems until rounding is secure.",
    exits=["QR 7: rounds past halfway up.", "QR 8: rounds each price, then adds."],
    show="Show QR 8.49 rounded to QR 9. “Is this right? Why not?” (QR 8.49 is before halfway QR 8.50: about QR 8.)",
    stems="“___ is closer to ___ than ___, so it is about ___.” “The total is about QR ___.”",
    support="Blank number lines with halfway marked, plain notes and coins, price tags.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: estimate, round, halfway.",
                      point="An estimate is a close answer. We round on a number line: find the ends and halfway, then see which end the amount is closer to.",
                      ell="Point to the middle of the line: “halfway”. Move the arrow to the closer end: “round”. Say “about QR 7”: “estimate”. Students echo.",
                      student="“QR 6.55 is closer to QR 7 than QR 6, so it is about QR 7.” Choral, partner, alone.",
                      tier2="Walk a finger along a number line from QR 6 to QR 7. Stop at halfway. Is the arrow past it?")

attach(L, {
    "prereq": [
        N("In this problem we round to the nearest 10.", "46 is between 40 and 50; halfway is 45; 46 is past halfway.",
          ["Ends: 40 and 50.", "Halfway: 45.", "46 is past 45: 50."], "Frame: “46 is closer to 50.”", "Use a 40 to 50 number line.",
          "Writing 40. Response: “Is 46 before or past 45?”", tools=[{"k": "numberline", "from": 40, "to": 50, "step": 1, "labels": "ends", "marks": [46]}]),
        N("In this problem we find halfway.", "Halfway between 6 and 7 is 6 and a half: 6.5.", ["Ends: 6 and 7.", "The middle: 6.5."],
          "Frame: “Halfway is 6.5.”", "Fold a paper strip from 6 to 7.", "Writing 6.7. Response: “Fold the strip: where is the middle?”",
          tools=[NLT(6, 7, 6.5)]),
        N("In this problem we convert to dirhams.", "QR 3 = 300 dh, + 40 dh = 340 dh.", ["QR 3 = 300 dh.", "+ 40 = 340."],
          "Frame: “QR 3.40 = 340 dh.”", "Build it with notes and coins.", "Writing 34. Response: “How many dirhams in QR 3?”",
          stuck="Gate: if halfway is not secure, run the TA pre-teach first.", tools=[C((1, 1, 1), (25, 10, 5))]),
    ],
    "ido": [
        N("In this problem we round to the nearest riyal.", "QR 6.55 is between QR 6 and QR 7; it is past halfway (QR 6.50), so closer to QR 7.",
          ["Ends: QR 6 and QR 7.", "Halfway: QR 6.50.", "QR 6.55 is past halfway.", "About QR 7."], "Point: “ends”, “halfway”, “closer”.",
          "Walk a finger along the line to the arrow.", "Writing QR 6 (keeps the riyal). Response: “Past halfway: which end is closer?”",
          say="“Is it before or past halfway?”", student="“QR 6.55 is about QR 7.”", tools=[NLT(6, 7, 6.55)]),
        N("In this problem we round to the nearest 10 dirhams.", "The ends are the 10s of dirhams around it: QR 2.30 and QR 2.40. Halfway is QR 2.35.",
          ["Ends: QR 2.30 and QR 2.40.", "Halfway: QR 2.35.", "QR 2.34 is before halfway.", "About QR 2.30."], "Frame: “QR 2.34 is closer to QR 2.30.”",
          "Use 10 dh coins and 1 dh coins.", "Writing QR 2 (nearest riyal). Response: “Nearest 10 dirhams: the ends are QR 2.30 and QR 2.40.”",
          tools=[NLT(2.3, 2.4, 2.34)]),
        N("In this problem we estimate a total.", "Round each price, then add the rounded amounts: about QR 8. An estimate is quick and close.",
          ["QR 4.85 rounds to QR 5.", "QR 2.70 rounds to QR 3.", "5 + 3 = 8.", "About QR 8."], "Frame: “The total is about QR ___.”",
          "Draw both rounding lines.", "Adding the exact amounts. Response: “Round first. Then add.”", tools=[{"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [5, 3], "unit": "QR"}]),
    ],
    "wedo": [
        N("In this problem we round QR 8.49.", "QR 8.49 is just before halfway (QR 8.50), so it rounds down to QR 8.",
          ["Ends: QR 8 and QR 9.", "Halfway: QR 8.50.", "QR 8.49 is before halfway.", "About QR 8."], "Frame: “It is before halfway.”",
          "Count on 1 dh from QR 8.49 to QR 8.50.", "Writing QR 9. Response: “Is 49 past 50?”", tools=[NLT(8, 9, 8.49)]),
        N("In this problem the amount is exactly halfway.", "QR 3.95 is halfway between QR 3.90 and QR 4.00. Halfway rounds up.",
          ["Ends: QR 3.90 and QR 4.00.", "QR 3.95 is halfway.", "Halfway rounds up: QR 4.00."], "Frame: “Halfway rounds up.”",
          "Mark halfway on the line.", "Writing QR 3.90. Response: “Halfway goes up.”", tools=[NLT(3.9, 4, 3.95)]),
        N("In this problem we use an estimate to decide.", "Round each price: QR 7 + QR 3 = QR 10. Both were rounded up, so the real cost is a little less: QR 10 is enough.",
          ["QR 6.95 is about QR 7.", "QR 2.80 is about QR 3.", "About QR 10.", "Both rounded up: yes, enough."], "Frame: “It is about ___, so ___.”",
          "Use notes to show QR 10.", "Saying no (estimate = 10 exactly). Response: “Did we round up or down?”", tools=[C((5, 5))]),
        N("In this problem we choose the best estimate.", "Round each: QR 4 and QR 6. 4 + 6 = 10.", ["QR 4.12 is about QR 4.", "QR 5.89 is about QR 6.", "Circle b) QR 10."],
          "Read each choice aloud.", "Round each on a line.", "Circling QR 9 (rounds both down). Response: “Is QR 5.89 closer to 5 or 6?”"),
    ],
    "youdo": [
        N("In this problem we round to the nearest riyal.", "QR 5.20 is before halfway (QR 5.50): about QR 5.", ["Ends: QR 5, QR 6.", "Before halfway.", "QR 5."],
          "Frame: “It is about QR 5.”", "Point along the line.", "Writing QR 6. Response: “Is it past halfway?”", tell="“Find halfway first.”", tools=[NLT(5, 6, 5.2)]),
        N("In this problem we round to the nearest riyal.", "QR 7.80 is past halfway: about QR 8.", ["Ends: QR 7, QR 8.", "Past halfway.", "QR 8."],
          "Frame: “It is about QR 8.”", "Point along the line.", "Writing QR 7. Response: “Which end is closer?”", tell="“Which end is closer?”", tools=[NLT(7, 8, 7.8)]),
        N("In this problem we round to the nearest 10 dirhams.", "Ends QR 1.40 and QR 1.50; QR 1.46 is past halfway (QR 1.45).",
          ["Ends: QR 1.40, QR 1.50.", "Halfway: QR 1.45.", "Past halfway: QR 1.50."], "Frame: “It is about QR 1.50.”", "Use 10 dh and 1 dh coins.",
          "Writing QR 1 (nearest riyal). Response: “Nearest 10 dirhams.”", tell="“Look at the ends of the line.”", tools=[NLT(1.4, 1.5, 1.46)]),
        N("In this problem we estimate a total.", "Round each amount to the nearest riyal, then add: 3 + 5 = 8.", ["QR 3.10 is about QR 3.", "QR 4.95 is about QR 5.", "About QR 8."],
          "Frame: “The total is about QR 8.”", "Draw 2 quick rounding lines.", "Writing QR 8.05 (exact). Response: “Estimate: round first.”",
          tell="“Round each amount. Then add.”", tools=[{"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [3, 5], "unit": "QR"}]),
        N("In this problem we check a statement.", "QR 6.50 is exactly halfway, and halfway rounds up to QR 7.", ["Ends: QR 6, QR 7.", "QR 6.50 is halfway.", "Rounds up: false."],
          "Frame: “It is false because ___.”", "Mark halfway on a line.", "Circling true. Response: “What do we do at halfway?”",
          tell="“Halfway rounds up.”", tools=[NLT(6, 7, 6.5)]),
        N("In this problem we circle all that apply.", "Round each: QR 3.60 → 4, QR 4.45 → 4, QR 4.50 → 5, QR 3.49 → 3.",
          ["QR 3.60: yes.", "QR 4.45: yes.", "QR 4.50: no, 5.", "QR 3.49: no, 3."], "Frame: “___ rounds to QR 4.”", "Round each on a line from QR 3 to QR 5.",
          "Circling only amounts that start with 4. Response: “QR 3.60 is close to 4 too.”", tell="“Round every amount. Circle all that match.”", tools=[NLT(3, 5, 4)]),
        N("In this problem Omar buys 3 things.", "Round each price, add the estimates, compare with QR 12.",
          ["QR 5.85 is about 6, QR 2.10 about 2, QR 3.90 about 4.", "6 + 2 + 4 = 12.", "2 of 3 rounded up: about QR 12, yes."],
          "Frame: “Step 1: round. Step 2: add. Step 3: compare.”", "Use the grid for the 3 steps.", "Adding exact prices slowly. Response: “Estimate: round first.”",
          tell="“Round. Add. Compare with QR 12.”", reveals="Uses estimates to decide.", tools=[C((10, 1, 1))]),
        N("In this problem Huda gets change.", "Round QR 8.95 to QR 9, then subtract from QR 20: about QR 11.", ["QR 8.95 is about QR 9.", "20 − 9 = 11.", "About QR 11."],
          "Frame: “The change is about QR ___.”", "Count on from QR 9 to QR 20 on a line.", "Adding instead of subtracting. Response: “Change: what is left?”",
          tell="“Round. Then subtract from QR 20.”", reveals="Estimates change. Skip if overloaded.", tools=[{"k": "barmodel", "mode": "partwhole", "whole": 20, "parts": [9, "?"], "unit": "QR"}]),
    ],
    "exit": [
        N("In this problem we round.", "QR 7.", ["Past halfway: up."], "Read the question aloud.", "Read aloud.",
          "Writing QR 6. Note it; do not correct now.", reveals="Rounds to the nearest riyal."),
        N("In this problem we estimate a total.", "QR 8.", ["5 + 3."], "Read the question aloud.", "Read aloud.",
          "Writing QR 7.55 (exact). Note it for tomorrow.", reveals="Rounds, then adds."),
    ],
})
keep_amounts(L)
