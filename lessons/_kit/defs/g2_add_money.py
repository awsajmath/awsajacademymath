"""Grade 2 · Add money (site title "Add money (US: dollars & cents)").
Sources: WRM Y3 Summer Block 2 (Money) Step 3 teaching slides, worksheet, answers, true or false, TA pre-teach and its
Guide D teaching guide (Curriculum Hub). Money is Qatari, not US (Tim, 24 Nov): plain riyal (QR) notes and dirham coins,
amounts written "QR 3 and 20 dh" (riyals and dirhams kept apart, like the WRM pounds and pence; 100 dh = QR 1).
Pictures redrawn: notes and coins, price tags, a part-whole bar, a menu board. CCSS test formats added: a written list of
notes and coins (MD test Q9 style), 3-option multiple choice, true or false. Year build yb19 (24 Nov)."""
from lessons import lines
from defs._yb19 import (gd, N, attach, finish_warm, guide, vis, big, fr, frs, pick, wq, Wm, calc, TF, choices,
                        shop, menu, keep_amounts, QD2, QDV, bar2, money_svg, cmp_line, QD)

M = lambda notes=(), coins=(): money_svg(notes=list(notes), coins=list(coins))


def sumq(a, b):
    """a money addition set out on 2 lines so it never runs past the cell: the sum, then '= QR [] and [] dh'."""
    return fr(f"{a} +") + fr(f"{b} =") + QD2


WARM4 = [
    calc("60 + 30 =", "90", "Addition", "fluency"),
    Wm(wq("Write &lt;, &gt; or =.", None, "384 {B} 348"), ">", "384 ___ 348", "Place value", "last month"),
    Wm(wq("How much money?", M(coins=(25, 25, 10)), "{B} dh"), "60 dh", "How much money? 25 dh, 25 dh, 10 dh", "Money", "last term"),
    Wm(big("4 × 10 = {B}"), "40", "4 × 10 = ___", "Multiplication", "last week"),
]

L = dict(
    id="G2_Add_money", warm_h=30, check_h=46,
    tools=["coins", "barmodel", "partwhole", "numberline"],
    grade="Grade 2",
    title="Add money (riyals and dirhams)",
    slug="g2-add-money-us-dollars-cents",  # old title "Add money (US: dollars & cents)": the slug keeps the live URL
    ican="I can add amounts of money in riyals and dirhams.",
    ccss="2.MD.C.8",
    wrm="WRM Year 3 · Summer Block 2 · Step 3",
    prereq=[
        dict(q=wq("How much money?", M((), (50, 25, 10)), "{B} dh"), a="85 dh", slide="How much money? 50 dh, 25 dh, 10 dh"),
        dict(q=big("50 dh + 30 dh = {B} dh"), a="80 dh", slide="50 dh + 30 dh = ___ dh"),
        dict(q=big("QR 4 + QR 3 = QR {B}"), a="QR 7", slide="QR 4 + QR 3 = QR ___"),
    ],
    intro=dict(
        vocab=[("riyal", "QR: 100 dirhams"), ("dirham", "dh: the coins"), ("total", "all added together")],
        svg=shop([("book", "QR 2 and 20 dh"), ("book", "QR 2 and 15 dh")], s=60),
        rule="Add the riyals. Add the dirhams. QR 2 + QR 2 = QR 4. 20 dh + 15 dh = 35 dh. Total: QR 4 and 35 dh.",
        stem="QR ___ + QR ___ = QR ___. ___ dh + ___ dh = ___ dh. The total is QR ___ and ___ dh.",
    ),
    ido=[
        dict(prompt="Dana buys 2 cards. How much does she spend?", svg=shop([("book", "QR 2 and 20 dh"), ("book", "QR 2 and 15 dh")], s=60),
             work=QD2, a="QR 4 and 35 dh",
             notes="Partition each price into riyals and dirhams. Riyals: 2 + 2 = 4. Dirhams: 20 + 15 = 35. Put them together: QR 4 and 35 dh."),
        dict(prompt="Add the money.", work=sumq("QR 2 and 50 dh", "QR 7 and 50 dh"), a="QR 10 and 0 dh (QR 10)",
             notes="Riyals: 2 + 7 = 9. Dirhams: 50 + 50 = 100. 100 dh is QR 1, so exchange: QR 9 + QR 1 = QR 10."),
    ],
    wedo=[
        dict(prompt="Add the money.", work=sumq("QR 3 and 12 dh", "QR 5 and 20 dh"), a="QR 8 and 32 dh", notes="Riyals: 3 + 5 = 8. Dirhams: 12 + 20 = 32."),
        dict(prompt="Add the money.", work=sumq("QR 6 and 30 dh", "QR 1 and 41 dh"), a="QR 7 and 71 dh", notes="Riyals: 6 + 1 = 7. Dirhams: 30 + 41 = 71."),
        dict(prompt="Ali has QR 6 and 55 dh. Huda has QR 2 and 25 dh. How much money do they have altogether?",
             work=QD2, a="QR 8 and 80 dh", multistep=True, notes="Altogether means add. Riyals: 6 + 2 = 8. Dirhams: 55 + 25 = 80."),
        dict(prompt="Add the money.", work=sumq("QR 4 and 50 dh", "QR 5 and 75 dh"), a="QR 10 and 25 dh",
             notes="Riyals: 9. Dirhams: 50 + 75 = 125. 125 dh is QR 1 and 25 dh. 9 + 1 = 10: QR 10 and 25 dh."),
    ],
    youdo=[
        dict(stars=1, prompt="How much money? QR 1, QR 1, 25 dh, 25 dh, 10 dh, 5 dh, 1 dh", work=QD2, a="QR 2 and 66 dh"),
        dict(stars=1, prompt="Find the total cost.", svg=shop([("ball", "QR 3 and 20 dh"), ("car", "QR 2 and 40 dh")], s=60), work=QD2, a="QR 5 and 60 dh"),
        dict(stars=1, prompt="Add the money.", work=sumq("QR 5 and 10 dh", "QR 3 and 45 dh"), a="QR 8 and 55 dh"),
        dict(stars=2, prompt="Complete the bar model. Write the total at the top.", svg=bar2(["QR 2 and 50 dh", "QR 3 and 40 dh"]), work=QD2, a="QR 5 and 90 dh"),
        dict(stars=2, prompt="QR 1 and 50 dh + QR 1 and 50 dh. Circle the total.", work=choices(["QR 2", "QR 3", "QR 2 and 50 dh"]), a="QR 3"),
        dict(stars=2, prompt="True or false? QR 2 and 60 dh + QR 1 and 30 dh = QR 3 and 90 dh", work=TF, a="True. QR 3 and 90 dh."),
        dict(stars=3, prompt="Eva has QR 6. Circle 2 things she can buy.",
             svg=shop([("ball", "QR 3 and 80 dh"), ("cap", "QR 2 and 50 dh"), ("pencil", "99 dh"), ("book", "QR 1 and 35 dh")], s=54, gap=16),
             a="Any 2 except the ball and the cap (QR 6 and 30 dh is too much)."),
        dict(stars=3, prompt="Mariam has QR 10. She buys potato wedges and a vegetable pizza. Does she have enough money? Explain.",
             svg=menu([("Tomato pizza", "QR 5 and 40 dh"), ("Vegetable pizza", "QR 7 and 75 dh"), ("Potato wedges", "QR 1 and 75 dh")], w=400),
             work=fr("Total:") + QD2 + fr(pick("Yes", "No")) + lines(1), a="QR 9 and 50 dh. Yes, it is less than QR 10.", multistep=True),
    ],
    exit=[
        dict(wide=True, prompt="Add the money.", work=sumq("QR 4 and 25 dh", "QR 2 and 30 dh"), a="QR 6 and 55 dh"),
        dict(wide=True, prompt="How much money?", svg=M((5,), (50, 25, 10)), work=QD2, a="QR 5 and 85 dh"),
    ],
)
L["student_intro"] = "In this lesson we will add amounts of money. We add the riyals, then the dirhams."
finish_warm(L, WARM4, "Use rods for 60 + 30; compare with counters in a chart; count coins from the biggest; count in 10s.")

L["guide_src"] = "Guide D · WRM Y3 · Summer · Block 2 · Step 3 · Add money"
L["guide_url"] = "https://drive.google.com/file/d/1TjSwFfL73QvBXz9zxhcrvF2BAZkURKzm/view"
L["guide"] = guide(
    one="To add money we partition each amount into riyals and dirhams, add each part, then put them together: “The total is QR ___ and ___ dh.”",
    dnm="riyals add to riyals and dirhams to dirhams. When the dirhams make 100 or more, exchange 100 dh for QR 1.",
    model="Plain QR notes and dirham coins in a part-whole model, then the written form “QR 3 and 20 dh”.",
    avoid="Adding riyals to dirhams (QR 3 + 20 dh = 23). Writing QR 9 and 100 dh as the answer. Decimal points (QR 3.20 is for Grade 3).",
    strands=["addition (fluency)", "place value (last month)", "money (last term)", "multiplication (last week)"],
    checks=["50 dh, 25 dh and 10 dh = 85 dh.", "50 dh + 30 dh = 80 dh.", "QR 4 + QR 3 = QR 7."],
    gate="if a student cannot count a mix of notes and coins, stop: run the TA pre-teach (sort notes and coins, count the notes, then the coins).",
    vocab=[("riyal", "QR: 100 dirhams"), ("dirham", "dh: the coins"), ("total", "all added together")],
    words=["“Partition each amount: riyals and dirhams.”", "“Add the riyals. Add the dirhams.”", "“Is it 100 dirhams or more? Exchange.”", "“What is the total?”"],
    routine="Partition, add the riyals, add the dirhams, exchange if 100 dh or more, say the total.",
    route=["Read both prices.", "Partition: QR 2 and 20 dh, QR 2 and 15 dh.", "Riyals: 4. Dirhams: 35.", "Say “QR 4 and 35 dh”.",
           "Then 50 dh + 50 dh = 100 dh: exchange for QR 1."],
    ido_watch=["<b>Writes QR 9 and 100 dh:</b> “100 dirhams is 1 riyal. Exchange.”", "<b>Adds 2 + 20:</b> “Riyals with riyals.”"],
    talk="Partner A adds the riyals, partner B adds the dirhams. Together say the total. Swap.",
    wedo_watch=["<b>125 dh left as dirhams:</b> “Take 100 dh out: that is QR 1.”", "<b>Forgets the new riyal:</b> “Add it to the riyals.”"],
    stuck="Use real plain notes and coins in a part-whole mat: notes on one side, coins on the other.",
    indep="Check every student's first ★ problem within 2 minutes. Keep plain notes, coins and part-whole mats on the tables. Read each question aloud.",
    skip="Protect: add 2 amounts with no exchange. Leave the ★★★ menu and the “circle 2” item until adding is secure.",
    exits=["QR 6 and 55 dh: adds riyals and dirhams.", "QR 5 and 85 dh: counts notes and coins."],
    show="Show QR 2 and 50 dh + QR 7 and 50 dh. “Is the answer QR 9 and 100 dh? Why not?” (100 dh is QR 1: QR 10.)",
    stems="“QR ___ + QR ___ = QR ___.” “___ dh + ___ dh = ___ dh.” “100 dirhams is 1 riyal, so I exchange.”",
    support="Plain QR notes, dirham coins, part-whole mats and 0 to 100 number lines on the tables.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: riyal, dirham, total.",
                      point="An amount has 2 parts: riyals (notes) and dirhams (coins). We add each part. 100 dirhams make 1 riyal.",
                      ell="Hold up a note: “riyal”. Hold up a coin: “dirham”. Push both piles together: “total”. Students echo.",
                      student="“QR 2 + QR 2 = QR 4. 20 dh + 15 dh = 35 dh. The total is QR 4 and 35 dh.” Choral, partner, alone.",
                      tier2="Put each price in notes and coins on a part-whole mat. Move the notes together, then the coins.")

C = lambda bills=(), coins=(), **k: {"k": "coins", "bills": list(bills), "coins": list(coins), **k}
PW = lambda a, b: {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [a, b], "unit": "QR"}
attach(L, {
    "prereq": [
        N("In this problem we count coins.", "Count from the biggest coin: 50, 75, 85.", ["Start with 50.", "Add 25: 75.", "Add 10: 85."],
          "Frame: “There are 85 dirhams.”", "Touch each coin and say its value.", "Writing 3 (counting coins). Response: “What is each coin worth?”",
          tools=[C((), (50, 25, 10))]),
        N("In this problem we add dirhams.", "5 tens and 3 tens make 8 tens: 80 dh.", ["50 + 30.", "5 tens + 3 tens = 8 tens.", "80 dh."], "Frame: “50 dh + 30 dh = 80 dh.”",
          "Use 10 dh coins.", "Writing 53. Response: “Add the tens.”", tools=[C((), (50, 10, 10, 10))]),
        N("In this problem we add riyals.", "4 and 3 more is 7: QR 7.", ["Start at 4.", "Count on 3.", "QR 7."], "Frame: “QR 4 + QR 3 = QR 7.”",
          "Count on with fingers.", "Writing 43. Response: “Add them.”", stuck="Gate: if counting money is not secure, run the TA pre-teach first.", tools=[C((1, 1, 1, 1, 1, 1, 1))]),
    ],
    "ido": [
        N("In this problem Dana buys 2 cards.", "Partition each price; add riyals, then dirhams.", ["Riyals: 2 + 2 = 4.", "Dirhams: 20 + 15 = 35.", "Total: QR 4 and 35 dh."],
          "Point to “QR” and “dh” in each price.", "Make each price with notes and coins on a mat.", "Writing QR 37 (2 + 20 + 15). Response: “Riyals with riyals.”",
          say="“Add the riyals. Add the dirhams.”", student="“The total is QR 4 and 35 dh.”", tools=[C((2, 2), (10, 10, 10, 5)), PW("QR 2 and 20 dh", "QR 2 and 15 dh")]),
        N("In this problem the dirhams make 100.", "100 dh is QR 1, so we exchange: QR 9 + QR 1 = QR 10.", ["Riyals: 2 + 7 = 9.", "Dirhams: 50 + 50 = 100.", "Exchange 100 dh for QR 1.", "QR 10."],
          "Pre-teach “exchange” = swap. Frame: “100 dirhams is 1 riyal.”", "Swap 2 coins of 50 dh for a QR 1 note.", "Writing QR 9 and 100 dh. Response: “Can we exchange?”",
          student="“The total is QR 10.”", tools=[C((2, 7), (50, 50))]),
    ],
    "wedo": [
        N("In this problem we add 2 amounts.", "Riyals 3 + 5 = 8; dirhams 12 + 20 = 32.", ["Riyals: 8.", "Dirhams: 32.", "QR 8 and 32 dh."], "Partner A riyals, B dirhams.",
          "Use a part-whole mat.", "Writing QR 40 and 0 dh. Response: “Keep them apart.”", tools=[C((3, 5), (10, 1, 1, 10, 10))]),
        N("In this problem we add 2 amounts.", "Riyals 6 + 1 = 7; dirhams 30 + 41 = 71.", ["Riyals: 7.", "Dirhams: 71.", "QR 7 and 71 dh."], "Frame: “The total is QR 7 and 71 dh.”",
          "Add the dirham tens, then ones.", "Writing 61 dh. Response: “30 + 41: tens then ones.”", tools=[PW("QR 6 and 30 dh", "QR 1 and 41 dh")]),
        N("In this problem we find money altogether.", "Altogether means add: QR 8 and 80 dh.", ["Riyals: 6 + 2 = 8.", "Dirhams: 55 + 25 = 80.", "QR 8 and 80 dh."],
          "Pre-teach “altogether”.", "Draw a bar with 2 parts.", "Subtracting. Response: “Altogether: add.”", tools=[PW("QR 6 and 55 dh", "QR 2 and 25 dh")]),
        N("In this problem the dirhams are more than 100.", "125 dh is QR 1 and 25 dh. Add the QR 1 to the riyals.", ["Riyals: 4 + 5 = 9.", "Dirhams: 50 + 75 = 125.", "125 dh = QR 1 and 25 dh.", "QR 10 and 25 dh."],
          "Frame: “125 dirhams is QR 1 and 25 dh.”", "Swap 100 dh of coins for a QR 1 note.", "Writing QR 9 and 125 dh. Response: “100 dh is QR 1.”", tools=[C((4, 5), (50, 50, 25, 50))]),
    ],
    "youdo": [
        N("In this problem we count a list of money.", "2 riyal notes and 66 dh of coins: QR 2 and 66 dh.", ["Count the notes: QR 2.", "Coins: 25, 50, 60, 65, 66.", "QR 2 and 66 dh."],
          "Read the list aloud.", "Lay out real notes and coins for the list.", "Writing QR 7 (counting items). Response: “What is each worth?”",
          tell="“Count the notes. Then count the coins from the biggest.”", tools=[C((1, 1), (25, 25, 10, 5, 1))]),
        N("In this problem we add 2 prices.", "Riyals 3 + 2 = 5; dirhams 20 + 40 = 60.", ["Riyals: 5.", "Dirhams: 60.", "QR 5 and 60 dh."], "Frame: “The total is QR 5 and 60 dh.”",
          "Use a mat.", "Writing QR 65. Response: “Keep the parts apart.”", tell="“Riyals first. Then dirhams.”", tools=[PW("QR 3 and 20 dh", "QR 2 and 40 dh")]),
        N("In this problem we add 2 amounts.", "Riyals 5 + 3 = 8; dirhams 10 + 45 = 55.", ["Riyals: 8.", "Dirhams: 55.", "QR 8 and 55 dh."], "Say each part aloud.",
          "Use coins for the dirhams.", "Writing 45 dh. Response: “Add the 10 too.”", tell="“Add both parts.”", tools=[C((5, 3), (10, 25, 10, 10))]),
        N("In this problem we complete a bar model.", "The whole bar is the total: QR 5 and 90 dh.", ["Riyals: 2 + 3 = 5.", "Dirhams: 50 + 40 = 90.", "Write it at the top."],
          "Frame: “The whole is QR 5 and 90 dh.”", "Point to the parts, then the whole.", "Writing in a part. Response: “The top is the total.”",
          tell="“The top of the bar is the total.”", tools=[PW("QR 2 and 50 dh", "QR 3 and 40 dh")]),
        N("In this problem we choose the total.", "50 + 50 = 100 dh = QR 1. QR 2 + QR 1 = QR 3.", ["Riyals: 2.", "Dirhams: 100 = QR 1.", "QR 3. Circle it."],
          "Read each choice aloud.", "Swap 2 coins of 50 dh for QR 1.", "Circling QR 2 (forgets the exchange). Response: “What do 100 dirhams make?”",
          tell="“Check the dirhams. 100 or more?”", tools=[C((1, 1), (50, 50))]),
        N("In this problem we check a sum.", "Riyals 3, dirhams 90: the sum is true.", ["Riyals: 2 + 1 = 3.", "Dirhams: 60 + 30 = 90.", "True."],
          "Frame: “It is true because ___.”", "Use a mat.", "Circling false. Response: “Work it out first.”", tell="“Work it out. Then decide.”", tools=[PW("QR 2 and 60 dh", "QR 1 and 30 dh")]),
        N("In this problem Eva chooses 2 things.", "Add 2 prices; the total must be QR 6 or less.", ["Pick 2 tags.", "Add them.", "QR 6 or less? Circle them."],
          "Frame: “___ and ___ cost ___.”", "Try pairs with notes and coins.", "Choosing ball and cap (QR 6 and 30 dh). Response: “Is that more than QR 6?”",
          tell="“Add. Then check: is it QR 6 or less?”", reveals="Adds and checks a limit. Skip if overloaded.", tools=[C((3, 2), (50, 25, 5))]),
        N("In this problem Mariam checks her money.", "Two steps: add the 2 prices, then compare with QR 10.", ["Riyals: 7 + 1 = 8.", "Dirhams: 75 + 75 = 150 = QR 1 and 50 dh.", "Total QR 9 and 50 dh.", "Less than QR 10: yes."],
          "Frame: “Yes, because QR 9 and 50 dh is less than QR 10.”", "Use notes and coins.", "Saying no (sees 2 big prices). Response: “Find the total first.”",
          tell="“Step 1: add. Step 2: compare with QR 10.”", reveals="Plans 2 steps. Skip if overloaded.", tools=[C((7, 1), (50, 25, 50, 25))]),
    ],
    "exit": [
        N("In this problem we add 2 amounts.", "QR 6 and 55 dh.", ["Riyals: 6.", "Dirhams: 55."], "Read the question aloud.", "Read aloud.",
          "Writing QR 61. Note it; do not correct now.", reveals="Adds riyals and dirhams apart."),
        N("In this problem we count notes and coins.", "QR 5 and 85 dh.", ["Note: QR 5.", "Coins: 50, 75, 85."], "Read the question aloud.", "Read aloud.",
          "Writing QR 8. Note it for tomorrow.", reveals="Counts mixed money."),
    ],
})

keep_amounts(L)
