"""Grade 3 · Compare amounts of money.
Sources: WRM Y4 Summer Block 2 (Money) Step 3 teaching slides, worksheet, answers, true or false, TA pre-teach and
its Guide D teaching guide (Curriculum Hub). Money is Qatari, not UK or US (Tim, 24 Nov): plain QR notes and plain
coins labeled with the riyal decimal (0.50, 0.25, 0.10, 0.05, 0.01); amounts are written in riyals with 2 decimal
places (QR 6.75), so comparing is comparing decimals: riyals first, then tenths, then hundredths.
Pictures redrawn: two money boxes to compare, a money chart with the amounts lined up and the deciding column shaded,
a 0 to 10 riyal number line, amount cards to order. Test formats added: lettered multiple choice, circle all that
apply, true or false with "Explain why", a 2-step word problem with its own grid. Year build yb50 (24 Nov)."""
from lessons import lines
from defs._yb18 import N, attach, finish_warm, guide, gd, big, fr, wq, Wm, calc, TF, choices, pick
from defs._yb22 import mc
from defs._yb19 import keep_amounts
from defs._yb42_dec import nline
from defs._yb50_money import mbox, mrows, cards, COINS, CMP, NLQ

CL = lambda a, b: big(f"{a} {{B}} {b}")          # 'QR 7.43 [ ] QR 7.34': write <, > or =
ROW4 = fr("{B}, {B}, {B}, {B}")
RW = lambda *a: {"k": "pvchart", "cols": ["T", "O", "t", "h"], "digits": a[0]}

WARM4 = [
    calc("9 × 6 =", "54", "Multiplication", "fluency"),
    Wm(big("QR 5 and 8 dh = QR {B}"), "QR 5.08", "Write QR 5 and 8 dh as a decimal.", "Money", "last week"),
    Wm(wq("A rectangle is 5&nbsp;cm long and 3&nbsp;cm wide. Find the perimeter.", None, "{B} cm"), "16 cm",
       "A rectangle is 5 cm long and 3 cm wide. Find the perimeter.", "Perimeter", "last month"),
    Wm(big("Round 2,748 to the nearest 10. {B}"), "2,750", "Round 2,748 to the nearest 10.", "Place value", "last term"),
]

L = dict(
    id="G3_Compare_amounts_of_money", warm_h=30, check_h=46,
    tools=["coins", "pvchart", "compare", "numberline"],
    grade="Grade 3",
    title="Compare amounts of money",
    ican="I can compare and order amounts of money.",
    ccss="2.MD.C.8",
    wrm="WRM Year 4 · Summer Block 2 · Step 3",
    prereq=[
        dict(q=wq("Write <, > or =.", None, "6.51 {B} 3.72"), a=">", slide="Write <, > or =. 6.51 ___ 3.72"),
        dict(q=big("What is the 3 worth in QR 3.24? {B}"), a="QR 3", slide="What is the 3 worth in QR 3.24?"),
        dict(q=big("QR 1 = {B} dh"), a="100", slide="How many dirhams make QR 1?"),
    ],
    intro=dict(
        vocab=[("greater than", "more: 7 > 3"), ("less than", "fewer, smaller: 3 < 7"), ("ascending", "in order from smallest to greatest")],
        svg=mrows(["6.19", "6.75"], cols=("O", "t", "h"), cw=120, hl="t", labels=["A", "B"]),
        rule="Line up the decimal points. Compare the riyals first. Same? Compare the tenths. QR 6.19 < QR 6.75.",
        stem="QR ___ is greater than QR ___. QR ___ is less than QR ___.",
    ),
    ido=[
        dict(prompt="Write what the 3 is worth.", work=fr("QR 3.24: QR {B}") + fr("QR 13.52: QR {B}") + fr("QR 0.35: QR {B}"),
             a="QR 3. QR 3. QR 0.30", notes="The place gives the value: ones (QR 3), ones (QR 3), tenths (QR 0.30)."),
        dict(wide=True, prompt="Write each amount. Then write <, > or =.", svg=mbox([((5, 1), (10, 5, 1, 1, 1, 1)), ((5, 1), (50, 25))], per=4),
             work=fr("QR {B} {B} QR {B}"), a="QR 6.19 < QR 6.75",
             notes="Both have QR 6. Tenths: 1 is less than 7. QR 6.19 < QR 6.75."),
        dict(prompt="Which is more money: 4 notes of QR 1 or 10 coins of 0.25? Circle one.",
             svg=mbox([((1, 1, 1, 1), ()), ((), (25,) * 10)], per=5), work=fr(pick("A", "B")), a="A (QR 4 is more than QR 2.50)",
             notes="Count each: A is QR 4. B is 10 × 25 dh = 250 dh = QR 2.50. More coins does not mean more money."),
    ],
    wedo=[
        dict(prompt="Write <, > or =.", work=CL("QR 37.40", "QR 37.04"), a=">",
             notes="Riyals are the same (37). Tenths: 4 is more than 0. QR 37.40 > QR 37.04."),
        dict(wide=True, prompt="Write the letter for each amount.", svg=nline(0, 10, n=10, dp=0, labels="all", arrows={1.99: "A", 4.5: "B", 6: "C", 9.3: "D"}, top=90),
             work=fr("QR 4.50 = {B}&nbsp;&nbsp; QR 9.30 = {B}&nbsp;&nbsp; QR 1.99 = {B}&nbsp;&nbsp; QR 6 = {B}"), a="QR 4.50 = B. QR 9.30 = D. QR 1.99 = A. QR 6 = C.",
             notes="QR 1.99 is just under QR 2. QR 4.50 is halfway from 4 to 5. QR 9.30 is just past 9."),
        dict(prompt="Order from smallest to greatest.", svg=cards(["QR 13.40", "QR 3.04", "QR 13.04", "QR 3.44"], fs=26), work=ROW4,
             a="QR 3.04, QR 3.44, QR 13.04, QR 13.40", notes="Riyals first: 3 and 3 are smaller than 13. Then the tenths."),
        dict(prompt="Class 3A saves QR 24.17. Class 3B saves QR 27.41. Which class saves more?", work=fr(pick("3A", "3B")),
             a="3B", notes="Tens are the same (2). Ones: 7 is more than 4. QR 27.41 > QR 24.17."),
    ],
    youdo=[
        dict(stars=1, prompt="Write <, > or =.", work=CL("QR 7.43", "QR 7.34"), a=">"),
        dict(stars=1, prompt="Write <, > or =.", work=CL("QR 4.07", "QR 4.70"), a="<"),
        dict(stars=1, prompt="Write <, > or =.", svg=mbox([((10,), (50, 5)), ((5, 5), (50, 5))], per=2), work=fr("A {B} B"), a="= (both QR 10.55)"),
        dict(stars=2, prompt="Which amount is the greatest? Circle one.", work=mc(["QR 4.65", "QR 46.50", "QR 6.45", "QR 45.60"]), a="b) QR 46.50"),
        dict(stars=2, prompt="Order from greatest to smallest.", svg=cards(["QR 5.05", "QR 50.50", "QR 5.50", "QR 55.05"], fs=26), work=ROW4,
             a="QR 55.05, QR 50.50, QR 5.50, QR 5.05"),
        dict(stars=2, prompt="True or false? QR 3.08 > QR 3.80. Explain why.", work=TF + fr("because") + lines(1),
             a="False. 0 tenths is less than 8 tenths, so QR 3.08 < QR 3.80."),
        dict(stars=3, prompt="Noor has a QR 5 note and 2 coins of 0.50. Omar has 3 notes of QR 1 and 10 coins of 0.25. Who has more money?",
             work=fr("Noor: QR {B}") + fr("Omar: QR {B}") + fr(pick("Noor", "Omar") + " has more."), a="Noor QR 6. Omar QR 5.50. Noor has more.",
             multistep=True),
        dict(stars=3, prompt="Hamad has QR 6.55. Ali has QR 6.73. Sara has more than Hamad but less than Ali. Circle all the amounts Sara could have.",
             work=choices(["QR 6.50", "QR 6.60", "QR 6.70", "QR 6.80"]), a="QR 6.60 and QR 6.70"),
    ],
    exit=[
        dict(wide=True, prompt="Write <, > or =.", work=CL("QR 40.07", "QR 40.03"), a=">"),
        dict(wide=True, prompt="Order from smallest to greatest.", svg=cards(["QR 7.20", "QR 2.70", "QR 27", "QR 20.07"], fs=26), work=ROW4,
             a="QR 2.70, QR 7.20, QR 20.07, QR 27"),
    ],
)
L["student_intro"] = "In this lesson we will compare amounts of money. We compare the riyals first, then the dirhams."
finish_warm(L, WARM4, "Use a times table for 9 × 6; use the money chart for QR 5.08; draw the rectangle and label 4 sides; use a number line from 2,740 to 2,750 for rounding.")

L["guide_src"] = "Guide D · WRM Y4 · Summer · Block 2 · Step 3 · Compare amounts of money"
L["guide_url"] = "https://drive.google.com/file/d/12CulG6j0biXKbtjpxW85QtWIDrK1n9vc/view"
L["guide"] = guide(
    one="To compare amounts of money we line up the decimal points and compare from the greatest place: riyals first, then tenths, then hundredths: “QR ___ is greater than / less than QR ___.”",
    dnm="compare riyals first; only look at the dirhams when the riyals are the same. More coins or more digits does not mean more money.",
    model="Two money boxes counted and written in riyals, then a money chart with the amounts lined up (the deciding column shaded), then a 0 to 10 riyal number line for ordering.",
    avoid="Judging by the number of coins or digits. Adding the 2 amounts when the question only asks which is more. Saying the open side of the sign “eats”: say “the open side faces the greater amount”.",
    strands=["multiplication (fluency)", "money (last week)", "perimeter (last month)", "place value (last term)"],
    checks=["6.51 > 3.72.", "The 3 in QR 3.24 is worth QR 3.", "QR 1 = 100 dh."],
    gate="if students cannot compare 2-place decimals (6.51 and 3.72), comparing money is unsafe: run the TA pre-teach with place value counters first.",
    vocab=[("greater than", "more: 7 > 3"), ("less than", "fewer, smaller: 3 < 7"), ("ascending", "in order from smallest to greatest")],
    words=["“Line up the decimal points.”", "“Compare the riyals first. Are they the same?”",
           "“Which is greater? How do you know?”", "“The open side faces the greater amount.”"],
    routine="Read both amounts, line them up, compare the greatest place first, say the sentence, write the sign.",
    route=["The same digit has a different value in a different place (QR 3.24, QR 13.52, QR 0.35).",
           "Count 2 money boxes: QR 6.19 and QR 6.75. Riyals the same, tenths 1 < 7.",
           "4 notes of QR 1 or 10 coins of 0.25: count, do not judge by how many.",
           "Place amounts on a 0 to 10 number line.", "Order smallest to greatest (ascending), then greatest to smallest."],
    ido_watch=["<b>Says B is more because it has more coins:</b> “Count the value, not the coins.”",
               "<b>Compares the hundredths first:</b> “Start with the riyals. Same? Then the tenths.”"],
    talk="Partner A reads both amounts and says the riyals. Partner B decides and says “QR ___ is greater than QR ___.” Swap.",
    wedo_watch=["<b>Thinks QR 37.04 > QR 37.40 (4 > 0 in the hundredths):</b> “Which place do we check first after the riyals?”",
                "<b>Orders QR 13.04 before QR 3.44:</b> “Line them up: 13 riyals or 3 riyals?”"],
    stuck="Compare the riyals only first (forced choice “more or less?”), then use the money chart with the decimal points lined up.",
    indep="Check every student's first ★ problem within 2 minutes. Keep money charts, number lines and coins on the tables. Read each question aloud.",
    skip="Protect: compare 2 amounts with <, > or =. Leave the ★★★ problems until single comparisons are secure.",
    exits=["QR 40.07 > QR 40.03: compares to the hundredths.", "QR 2.70, QR 7.20, QR 20.07, QR 27: orders using place value, not digits."],
    show="Show QR 3.08 and QR 3.80. “Which is greater? How do you know?” (QR 3.80: 8 tenths is more than 0 tenths.)",
    stems="“QR ___ is greater than QR ___.” “The riyals are the same, so I compare the dirhams.” “Ascending is smallest to greatest.”",
    support="Money place value charts (QR 10 · QR 1 · 0.10 · 0.01), a 0 to 10 riyal number line, plain notes and coins on the tables.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: greater than, less than, ascending.",
                      point="We line up the decimal points so each place sits under the same place. Both amounts have QR 6, so the tenths decide: 1 tenth is less than 7 tenths, so QR 6.19 < QR 6.75.",
                      ell="Hands wide: “greater than”. Hands close: “less than”. Hand climbs stairs: “ascending”. Students echo.",
                      student="“QR 6.19 is less than QR 6.75.” Choral, partner, alone.",
                      tier2="Write both amounts in the money chart, one under the other. Cover all columns but the riyals, then show the tenths.")

attach(L, {
    "prereq": [
        N("In this problem we compare decimals.", "Ones first: 6 is more than 3, so 6.51 > 3.72.", ["Look at the ones.", "6 > 3.", "Write >."],
          "Frame: “6.51 is greater than 3.72.”", "Put both in a place value chart.", "Writing < because 72 > 51. Response: “Which place do we check first?”",
          tools=[CMP("6.51", "3.72")]),
        N("In this problem we find the value of a digit.", "The 3 is in the ones place, so it is worth QR 3.", ["Find the decimal point.", "The 3 is just before it: ones.", "QR 3."],
          "Point: tens, ones, point, tenths, hundredths.", "Put QR 3.24 in the money chart.", "Writing 3 dh. Response: “Is the 3 before or after the point?”",
          tools=[RW("3.24")]),
        N("In this problem we remember riyals and dirhams.", "100 dirhams make QR 1.", ["Say “QR 1 = 100 dh.”", "Write 100."], "Hold up a note and coins.",
          "Swap a QR 1 note for two 0.50 coins.", "Writing 10. Response: “How many 0.01 coins make QR 1?”",
          stuck="Gate: if this is not secure, run the TA pre-teach first.", tools=[COINS((1,), (50, 50))]),
    ],
    "ido": [
        N("In this problem the same digit has different values.", "The place gives the value: the 3 in the ones is QR 3; the 3 in the tenths is QR 0.30.",
          ["QR 3.24: ones, QR 3.", "QR 13.52: ones, QR 3.", "QR 0.35: tenths, QR 0.30."],
          "Frame: “The 3 is in the ___ place. It is worth ___.”", "Put each amount in the money chart.", "Writing QR 3 for all. Response: “Which column is it in?”",
          say="“Where is the digit? That gives its value.”", student="“The 3 is worth QR 0.30.”", tools=[RW("0.35")]),
        N("In this problem we count 2 boxes and compare.", "Both boxes have QR 6, so the riyals do not decide. Tenths: 1 tenth < 7 tenths, so A < B.",
          ["Count A: QR 6.19.", "Count B: QR 6.75.", "Riyals: 6 and 6, the same.", "Tenths: 1 < 7.", "QR 6.19 < QR 6.75."],
          "Frame: “The riyals are the same, so I compare the tenths.”", "Count notes, then coins from the biggest.", "Saying A is more (more coins). Response: “Count the value.”",
          student="“QR 6.19 is less than QR 6.75.”", tools=[COINS((5, 1), (10, 5, 1, 1, 1, 1)), COINS((5, 1), (50, 25))]),
        N("In this problem we compare notes and coins.", "4 notes of QR 1 = QR 4. 10 coins of 0.25 = QR 2.50. QR 4 > QR 2.50, even with fewer pieces.",
          ["A: 4 × QR 1 = QR 4.", "B: 4 coins of 0.25 make QR 1, so 10 coins make QR 2.50.", "QR 4 > QR 2.50.", "Circle A."],
          "Frame: “A has QR ___. B has QR ___.”", "Group the 0.25 coins in 4s: each group is QR 1.", "Circling B (more pieces). Response: “What is each worth?”",
          tools=[COINS((1, 1, 1, 1), ()), COINS((), (25,) * 10)]),
    ],
    "wedo": [
        N("In this problem we compare 2 amounts.", "37 riyals and 37 riyals: the same. Tenths: 4 > 0, so QR 37.40 > QR 37.04.",
          ["Line up the points.", "Riyals: same.", "Tenths: 4 > 0.", "Write >."], "Frame: “QR 37.40 is greater than QR 37.04.”",
          "Write both in the money chart.", "Writing < (4 > 0 in the hundredths). Response: “Tenths come first.”", tools=[CMP("37.40", "37.04")]),
        N("In this problem we use a number line.", "Each step is QR 1. An amount sits between the whole riyals around it: QR 4.50 is halfway between 4 and 5.",
          ["QR 1.99: just under 2: A.", "QR 4.50: halfway 4 to 5: B.", "QR 6: on 6: C.", "QR 9.30: just past 9: D."],
          "Frame: “QR ___ is between ___ and ___.”", "Count the steps with a finger.", "Putting QR 1.99 near 1 (reads 1). Response: “Is 1.99 closer to 1 or 2?”",
          tools=[NLQ(0, 10, 1, [1.99, 4.5, 6, 9.3])]),
        N("In this problem we order 4 amounts.", "Riyals first: 3, 3, 13, 13. Then tenths sort each pair.", ["Smallest riyals: 3.04 and 3.44.", "Tenths: 0 < 4.", "Then 13.04 and 13.40.", "QR 3.04, QR 3.44, QR 13.04, QR 13.40."],
          "Pre-teach “smallest to greatest” with stairs going up.", "Write all 4 in the money chart.", "Ordering by the last digits. Response: “Riyals first.”",
          tools=[RW("13.40")]),
        N("In this problem 2 classes save money.", "Line up the amounts: tens the same, ones 7 > 4, so QR 27.41 > QR 24.17.",
          ["Tens: 2 and 2.", "Ones: 4 and 7.", "7 > 4: 3B saves more."], "Pre-teach “saves” = keeps money.", "Put both in the money chart.",
          "Choosing 3A (sees 17 and 41). Response: “Check the riyals first.”", tools=[CMP("24.17", "27.41")]),
    ],
    "youdo": [
        N("In this problem we compare 2 amounts.", "Riyals the same (7). Tenths: 4 > 3. QR 7.43 > QR 7.34.", ["Riyals: same.", "Tenths: 4 > 3.", "Write >."],
          "Frame: “___ is greater than ___.”", "Use the money chart.", "Writing <. Response: “The open side faces the greater amount.”",
          tell="“Riyals first. Then tenths.”", tools=[CMP("7.43", "7.34")]),
        N("In this problem we compare 2 amounts.", "Riyals the same (4). Tenths: 0 < 7. QR 4.07 < QR 4.70.", ["Riyals: same.", "Tenths: 0 < 7.", "Write <."],
          "Frame: “___ is less than ___.”", "Use the money chart.", "Writing > (7 hundredths vs 0). Response: “Tenths come before hundredths.”",
          tell="“Look for the first place that is different.”", tools=[CMP("4.07", "4.70")]),
        N("In this problem we count and compare.", "A: QR 10 + 0.50 + 0.05 = QR 10.55. B: QR 5 + QR 5 + 0.50 + 0.05 = QR 10.55. Equal.",
          ["Count A: QR 10.55.", "Count B: QR 10.55.", "Same: write =."], "Frame: “A is equal to B.”", "Count notes, then coins.",
          "Writing < (B has more pieces). Response: “Count the value.”", tell="“Count each box first.”",
          tools=[COINS((10,), (50, 5)), COINS((5, 5), (50, 5))]),
        N("In this problem we find the greatest.", "QR 46.50 and QR 45.60 have 4 tens; the others have 0 tens. Ones: 6 > 5, so QR 46.50.",
          ["Tens: 4, 4 and 0, 0.", "Ones of the 4 tens: 6 > 5.", "Circle QR 46.50."], "Read each choice aloud.", "Write all 4 in the money chart.",
          "Circling QR 6.45 (sees 6 first). Response: “How many tens?”", tell="“Line up the points. Start with the tens.”", tools=[RW("46.50")]),
        N("In this problem we order from greatest.", "Tens first: 5, 5, 0, 0. Then ones and tenths sort each pair.", ["Tens 5: QR 55.05 > QR 50.50.", "No tens: QR 5.50 > QR 5.05.", "QR 55.05, QR 50.50, QR 5.50, QR 5.05."],
          "Pre-teach “greatest to smallest” with stairs going down.", "Write all 4 in the money chart.", "Ordering smallest first. Response: “Read the question: greatest first.”",
          tell="“Greatest first. Line up the points.”", tools=[RW("55.05")]),
        N("In this problem we check a statement.", "Riyals the same. Tenths: 0 < 8, so QR 3.08 < QR 3.80. False.", ["Riyals: same.", "Tenths: 0 and 8.", "0 < 8.", "False."],
          "Frame: “It is false because ___.”", "Use the money chart.", "Circling true (8 > 0). Response: “Is the 8 in the tenths or hundredths?”",
          tell="“Work it out. Then decide. Write why.”", tools=[CMP("3.08", "3.80")]),
        N("In this problem Noor and Omar count money.", "Two steps: count each amount, then compare. Noor QR 6. Omar QR 3 + QR 2.50 = QR 5.50. QR 6 > QR 5.50.",
          ["Noor: QR 5 + 0.50 + 0.50 = QR 6.", "Omar: QR 3 + 10 × 0.25 = QR 5.50.", "Compare: QR 6 > QR 5.50.", "Noor has more."],
          "Frame: “Noor has ___. Omar has ___. ___ has more.”", "Use play money; group the 0.25 coins in 4s on the grid.",
          "Choosing Omar (more pieces). Response: “Count the value.”", tell="“Step 1: count each. Step 2: compare. Use the grid.”",
          reveals="Plans 2 steps. Skip if overloaded.", tools=[COINS((5,), (50, 50)), COINS((1, 1, 1), (25,) * 10)]),
        N("In this problem we find amounts between 2 amounts.", "Sara's amount is greater than QR 6.55 and less than QR 6.73: QR 6.60 and QR 6.70 fit.",
          ["Check QR 6.50: less than QR 6.55, no.", "QR 6.60: yes.", "QR 6.70: yes.", "QR 6.80: more than QR 6.73, no."],
          "Frame: “QR ___ is between QR 6.55 and QR 6.73.”", "Mark QR 6.55 and QR 6.73 on a number line.", "Circling only one. Response: “Check every choice.”",
          tell="“There can be more than 1 answer.”", reveals="Reasons about between. Skip if overloaded.", tools=[NLQ(6.5, 6.8, 0.05, [6.55, 6.73])]),
    ],
    "exit": [
        N("In this problem we compare 2 amounts.", ">", ["Riyals and tenths the same.", "Hundredths: 7 > 3."], "Read the question aloud.", "Read aloud.",
          "Writing <. Note it; do not correct now.", reveals="Compares to the hundredths."),
        N("In this problem we order 4 amounts.", "QR 2.70, QR 7.20, QR 20.07, QR 27.", ["Riyals first: 2, 7, 20, 27."], "Read the question aloud.", "Read aloud.",
          "Putting QR 20.07 last (more digits). Note it for tomorrow.", reveals="Orders by place value, not by digits."),
    ],
})
keep_amounts(L)

# R7 (page cap: answer-sized boxes made the sheet longer; the last I Do is taught on the slides only)
L["ido"][-1]["sheet"] = False
