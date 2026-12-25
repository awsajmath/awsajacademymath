"""Grade 3 · Compare amounts of money.
Sources: WRM Y4 Summer Block 2 (Money) Step 3 teaching slides, worksheet, answers, true or false, TA pre-teach and
its Guide D teaching guide (Curriculum Hub). Money is Qatari, not UK or US (Tim, 24 Nov): plain QR notes and plain
coins labeled in dirhams (50 dh, 25 dh, 10 dh, 5 dh, 1 dh). Grade 3 writes money with NO decimal point (CCSS:
decimals start in Grade 4; Tim, 27 Nov): amounts are riyals and dirhams (QR 6 and 75 dh), so comparing is: riyals
first (tens, then ones), and only when the riyals are the same, the dirhams (tens, then ones).
Pictures redrawn: two money boxes to compare, a riyals and dirhams chart with the amounts lined up and the deciding
column shaded, a 0 to 10 riyal number line, lettered amount cards to order. Test formats added: lettered multiple
choice, circle all that apply, true or false with "Explain why", a 2-step word problem with its own grid.
Year build yb50 (24 Nov), no decimals 27 Nov."""
from lessons import lines
from defs._yb18 import N, attach, finish_warm, guide, gd, big, fr, wq, Wm, calc, TF, choices, pick
from defs._yb22 import mc
from defs._yb19 import keep_amounts
from defs._yb42_dec import nline
from defs._yb37 import _t, INK
from defs.g3_pounds_tens_ones_and_pence import mbox, rdrows, COINS, PVD
import svg

CL = lambda a, b: fr(f"{_nb(a)} {{B}} {_nb(b)}")   # 'QR 7 and 43 dh [ ] QR 7 and 34 dh': write <, > or =
_nb = lambda t: t.replace(" ", "\u00a0")   # picture fixes G3: an amount never splits across 2 lines
ROW4 = fr("{B}, {B}, {B}, {B}")
CMP = lambda a, b: {"k": "compare", "a": a, "b": b, "towers": False}       # amounts in dirhams
NLQ = lambda lo, hi, step=1, marks=(): {"k": "numberline", "from": lo, "to": hi, "step": step, "labels": "all", "marks": list(marks)}


def lcards(vals, letters="ABCD", h=74, fs=24, gap=18, fill="#fdeebd"):
    """lettered amount cards to order: "QR 13 and 40 dh" on 2 lines ("QR 13" over "and 40 dh"), a letter above each."""
    rows = [v.split(" and ") for v in vals]
    rows = [[r[0], "and " + r[1]] if len(r) == 2 else r for r in rows]
    cw = max(120, max(len(t) for r in rows for t in r) * fs * 0.58 + 26)
    b, x = "", 4
    for lab, r in zip(letters, rows):
        b += _t(x + cw / 2, 30, lab, 28, "#2f6fd1")
        b += f'<rect data-cell="0" x="{x:.1f}" y="40" width="{cw:.1f}" height="{h}" rx="8" fill="{fill}" stroke="{INK}" stroke-width="2.4"/>'
        for j, t in enumerate(r):
            y = 40 + h / 2 + fs * 0.36 + (j - (len(r) - 1) / 2) * (fs + 6)
            b += _t(x + cw / 2, y, t, fs)
        x += cw + gap
    return svg._svg(x - gap + 4, h + 44, b)


WARM4 = [
    calc("9 × 6 =", "54", "Multiplication", "fluency"),
    Wm(big("QR 5 and 8 dh = {B} dh"), "508", "QR 5 and 8 dh = ___ dh", "Money", "last week"),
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
        dict(q=wq("Write &lt;, &gt; or =.", None, "651 {B} 372"), a=">", slide="Write &lt;, &gt; or =. 651 ___ 372"),
        dict(q=big("What is the 2 worth in QR 3 and 24 dh? {B}"), a="20 dh", slide="What is the 2 worth in QR 3 and 24 dh?"),
        dict(q=big("QR 1 = {B} dh"), a="100", slide="How many dirhams make QR 1?"),
    ],
    intro=dict(
        vocab=[("greater than", "more: 7 > 3"), ("less than", "fewer, smaller: 3 < 7"), ("ascending", "in order from smallest to greatest")],
        svg=rdrows([(6, 19), (6, 75)], cw=96, hl=2, labels=["A", "B"]),
        rule="Riyals first. Same? Then the dirhams. QR 6 and 19 dh < QR 6 and 75 dh.",
        stem="QR ___ and ___ dh is greater than QR ___ and ___ dh.",
    ),
    ido=[
        dict(prompt="Write what the 3 is worth.", work=fr("QR 3 and 24 dh: {B}") + fr("QR 13 and 52 dh: {B}") + fr("QR 5 and 35 dh: {B}"),
             a="QR 3. QR 3. 30 dh", notes="The place gives the value: ones of riyals (QR 3), ones of riyals (QR 3), tens of dirhams (30 dh)."),
        dict(wide=True, prompt="Count each box. Then write <, > or =.", svg=mbox([((5, 1), (10, 5, 1, 1, 1, 1)), ((5, 1), (50, 25))], per=4),
             work=fr("A {B} B"), a="A < B (QR 6 and 19 dh < QR 6 and 75 dh)",
             notes="Both have QR 6. Dirhams: 19 is less than 75. QR 6 and 19 dh < QR 6 and 75 dh."),
        dict(prompt="Which is more money: 4 notes of QR 1 or 10 coins of 25 dh? Circle one.",
             svg=mbox([((1, 1, 1, 1), ()), ((), (25,) * 10)], per=5), work=fr(pick("A", "B")), a="A (QR 4 is more than QR 2 and 50 dh)",
             notes="Count each: A is QR 4. B is 10 × 25 dh = 250 dh = QR 2 and 50 dh. More coins does not mean more money."),
    ],
    wedo=[
        dict(prompt="Write &lt;, &gt; or =.", work=CL("QR 37 and 40 dh", "QR 37 and 4 dh"), a=">",
             notes="Riyals are the same (37). Dirhams: 40 is more than 4. QR 37 and 40 dh > QR 37 and 4 dh."),
        dict(wide=True, prompt="Write the letter for each amount.", svg=nline(0, 10, n=10, dp=0, labels="all", arrows={1.99: "A", 4.5: "B", 6: "C", 9.3: "D"}, top=74, fs=30),
             work=fr("QR 4 and 50 dh = {B}") + fr("QR 9 and 30 dh = {B}") + fr("QR 1 and 99 dh = {B}") + fr("QR 6 = {B}"),
             a="QR 4 and 50 dh = B. QR 9 and 30 dh = D. QR 1 and 99 dh = A. QR 6 = C.",
             notes="QR 1 and 99 dh is just under QR 2. QR 4 and 50 dh is halfway from 4 to 5. QR 9 and 30 dh is just past 9."),
        dict(prompt="Order from smallest to greatest. Write the letters.", svg=lcards(["QR 13 and 40 dh", "QR 3 and 4 dh", "QR 13 and 4 dh", "QR 3 and 44 dh"]), work=ROW4,
             a="B, D, C, A (QR 3 and 4 dh, QR 3 and 44 dh, QR 13 and 4 dh, QR 13 and 40 dh)", notes="Riyals first: 3 and 3 are smaller than 13. Then the dirhams."),
        dict(prompt="Class 3A saves QR 24 and 17 dh. Class 3B saves QR 27 and 41 dh. Which class saves more?", work=fr(pick("3A", "3B")),
             a="3B", notes="Riyals: 27 is more than 24. QR 27 and 41 dh > QR 24 and 17 dh. The dirhams do not matter."),
    ],
    youdo=[
        dict(stars=1, wide=True, prompt="Write &lt;, &gt; or =.", work=CL("QR 7 and 43 dh", "QR 7 and 34 dh"), a=">"),
        dict(stars=1, wide=True, prompt="Write &lt;, &gt; or =.", work=CL("QR 4 and 7 dh", "QR 4 and 70 dh"), a="<"),
        dict(stars=1, prompt="Write &lt;, &gt; or =.", svg=mbox([((10,), (50, 5)), ((5, 5), (50, 5))], per=2), work=fr("A {B} B"), a="= (both QR 10 and 55 dh)"),
        dict(stars=2, prompt="Which amount is the greatest? Circle one.", work=mc(["QR 4 and 65 dh", "QR 46 and 50 dh", "QR 6 and 45 dh", "QR 45 and 60 dh"]), a="b) QR 46 and 50 dh"),
        dict(stars=2, prompt="Order from greatest to smallest. Write the letters.", svg=lcards(["QR 5 and 5 dh", "QR 50 and 50 dh", "QR 5 and 50 dh", "QR 55 and 5 dh"]), work=ROW4,
             a="D, B, C, A (QR 55 and 5 dh, QR 50 and 50 dh, QR 5 and 50 dh, QR 5 and 5 dh)"),
        dict(stars=2, prompt="True or false? QR 3 and 8 dh > QR 3 and 80 dh. Explain why.", work=TF + fr("because") + lines(1),
             a="False. The riyals are the same. 8 dh is less than 80 dh, so QR 3 and 8 dh < QR 3 and 80 dh."),
        dict(stars=3, prompt="Noor has a QR 5 note and 2 coins of 50 dh. Omar has 3 notes of QR 1 and 10 coins of 25 dh. Who has more money?",
             work=fr("Noor: {B} dh") + fr("Omar: {B} dh") + fr(pick("Noor", "Omar") + " has more."), a="Noor 600 dh (QR 6). Omar 550 dh (QR 5 and 50 dh). Noor has more.",
             multistep=True),
        dict(stars=3, prompt="Hamad has QR 6 and 55 dh. Ali has QR 6 and 73 dh. Sara has more than Hamad but less than Ali. Circle all the amounts Sara could have.",
             work=choices(["QR 6 and 50 dh", "QR 6 and 60 dh", "QR 6 and 70 dh", "QR 6 and 80 dh"]), a="QR 6 and 60 dh and QR 6 and 70 dh"),
    ],
    exit=[
        dict(wide=True, prompt="Write &lt;, &gt; or =.", work=CL("QR 40 and 7 dh", "QR 40 and 3 dh"), a=">"),
        dict(wide=True, prompt="Order from smallest to greatest. Write the letters.", svg=lcards(["QR 7 and 20 dh", "QR 2 and 70 dh", "QR 27", "QR 20 and 7 dh"]), work=ROW4,
             a="B, A, D, C (QR 2 and 70 dh, QR 7 and 20 dh, QR 20 and 7 dh, QR 27)"),
    ],
)
L["student_intro"] = "In this lesson we will compare amounts of money. We compare the riyals first, then the dirhams."
finish_warm(L, WARM4, "Use a times table for 9 × 6; QR 5 is 500 dh, then add 8 dh; draw the rectangle and label 4 sides; use a number line from 2,740 to 2,750 for rounding.")

L["guide_src"] = "Guide D · WRM Y4 · Summer · Block 2 · Step 3 · Compare amounts of money"
L["guide_url"] = "https://drive.google.com/file/d/12CulG6j0biXKbtjpxW85QtWIDrK1n9vc/view"
L["guide"] = guide(
    one="To compare amounts of money we line up riyals under riyals and dirhams under dirhams and compare the riyals first; only when the riyals are the same do we compare the dirhams: “QR ___ and ___ dh is greater than / less than QR ___ and ___ dh.”",
    dnm="compare riyals first; only look at the dirhams when the riyals are the same. More coins or more digits does not mean more money.",
    model="Two money boxes counted and written in riyals and dirhams, then a riyals and dirhams chart with the amounts lined up (the deciding column shaded), then a 0 to 10 riyal number line for ordering.",
    avoid="Judging by the number of coins or digits. Adding the 2 amounts when the question only asks which is more. Saying the open side of the sign “eats”: say “the open side faces the greater amount”.",
    strands=["multiplication (fluency)", "money (last week)", "perimeter (last month)", "place value (last term)"],
    checks=["651 > 372.", "The 2 in QR 3 and 24 dh is worth 20 dh.", "QR 1 = 100 dh."],
    gate="if students cannot compare 3-digit numbers (651 and 372), comparing money is unsafe: run the instructional assistant pre-teach with place value counters first.",
    vocab=[("greater than", "more: 7 > 3"), ("less than", "fewer, smaller: 3 < 7"), ("ascending", "in order from smallest to greatest")],
    words=["“Riyals under riyals. Dirhams under dirhams.”", "“Compare the riyals first. Are they the same?”",
           "“Which is greater? How do you know?”", "“The open side faces the greater amount.”"],
    routine="Read both amounts, line them up in the chart, compare the riyals first, then the dirhams, say the sentence, write the sign.",
    route=["The same digit has a different value in a different place (QR 3 and 24 dh, QR 13 and 52 dh, QR 5 and 35 dh).",
           "Count 2 money boxes: QR 6 and 19 dh and QR 6 and 75 dh. Riyals the same, dirhams 19 < 75.",
           "4 notes of QR 1 or 10 coins of 25 dh: count, do not judge by how many.",
           "Place amounts on a 0 to 10 riyal number line.", "Order smallest to greatest (ascending), then greatest to smallest."],
    ido_watch=["<b>Says B is more because it has more coins:</b> “Count the value, not the coins.”",
               "<b>Compares the dirhams first:</b> “Start with the riyals. Same? Then the dirhams.”"],
    talk="Partner A reads both amounts and says the riyals. Partner B decides and says “QR ___ and ___ dh is greater than QR ___ and ___ dh.” Swap.",
    wedo_watch=["<b>Thinks QR 37 and 4 dh > QR 37 and 40 dh (sees 4 and 0):</b> “40 dh or 4 dh: which is more?”",
                "<b>Orders QR 13 and 4 dh before QR 3 and 44 dh:</b> “Line them up: 13 riyals or 3 riyals?”"],
    stuck="Compare the riyals only first (forced choice “more or less?”), then use the riyals and dirhams chart with the amounts lined up.",
    indep="Check every student's first ★ problem within 2 minutes. Keep riyals and dirhams charts, number lines and coins on the tables. Read each question aloud.",
    skip="Protect: compare 2 amounts with <, > or =. Leave the ★★★ problems until single comparisons are secure.",
    exits=["QR 40 and 7 dh > QR 40 and 3 dh: riyals the same, so compares the dirhams.", "B, A, D, C: orders by the riyals first, not by the number of digits."],
    show="Show QR 3 and 8 dh and QR 3 and 80 dh. “Which is greater? How do you know?” (QR 3 and 80 dh: the riyals are the same and 80 dh is more than 8 dh.)",
    stems="“QR ___ and ___ dh is greater than QR ___ and ___ dh.” “The riyals are the same, so I compare the dirhams.” “Ascending is smallest to greatest.”",
    support="Riyals and dirhams charts (riyals: QR 10 · QR 1 | dirhams: 10 dh · 1 dh), a 0 to 10 riyal number line, plain notes and coins on the tables.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: greater than, less than, ascending.",
                      point="We line up riyals under riyals and dirhams under dirhams. Both amounts have QR 6, so the dirhams decide: 19 dh is less than 75 dh, so QR 6 and 19 dh < QR 6 and 75 dh.",
                      ell="Hands wide: “greater than”. Hands close: “less than”. Hand climbs stairs: “ascending”. Students echo.",
                      student="“QR 6 and 19 dh is less than QR 6 and 75 dh.” Choral, partner, alone.",
                      tier2="Write both amounts in the riyals and dirhams chart, one under the other. Cover the dirhams and compare the riyals, then show the dirhams.")

attach(L, {
    "prereq": [
        N("In this problem we compare 3-digit numbers.", "Hundreds first: 6 is more than 3, so 651 > 372.", ["Look at the hundreds.", "6 > 3.", "Write >."],
          "Frame: “651 is greater than 372.”", "Put both in a place value chart.", "Writing < because 72 > 51. Response: “Which place do we check first?”",
          tools=[CMP(651, 372)]),
        N("In this problem we find the value of a digit.", "The 2 is the tens digit of the dirhams, so it is worth 20 dh.", ["Find the dirhams: 24.", "The 2 is in the tens.", "20 dh."],
          "Point: riyals, then dirhams tens and ones.", "Put QR 3 and 24 dh in the riyals and dirhams chart.", "Writing 2 dh. Response: “Is the 2 a ten or a one?”",
          tools=[COINS((1, 1, 1), (10, 10, 1, 1, 1, 1))]),
        N("In this problem we remember riyals and dirhams.", "100 dirhams make QR 1.", ["Say “QR 1 = 100 dh.”", "Write 100."], "Hold up a note and coins.",
          "Swap a QR 1 note for two 50 dh coins.", "Writing 10. Response: “How many 1 dh coins make QR 1?”",
          stuck="Gate: if this is not secure, run the instructional assistant pre-teach first.", tools=[COINS((1,), (50, 50))]),
    ],
    "ido": [
        N("In this problem the same digit has different values.", "The place gives the value: a 3 in the ones of the riyals is QR 3; a 3 in the tens of the dirhams is 30 dh.",
          ["QR 3 and 24 dh: QR 3.", "QR 13 and 52 dh: QR 3.", "QR 5 and 35 dh: 30 dh."],
          "Frame: “The 3 is in the ___ place. It is worth ___.”", "Put each amount in the riyals and dirhams chart.", "Writing QR 3 for all. Response: “Is it riyals or dirhams?”",
          say="“Where is the digit? That gives its value.”", student="“The 3 is worth 30 dh.”", tools=[PVD(535)]),
        N("In this problem we count 2 boxes and compare.", "Both boxes have QR 6, so the riyals do not decide. Dirhams: 19 dh < 75 dh, so A < B.",
          ["Count A: QR 6 and 19 dh.", "Count B: QR 6 and 75 dh.", "Riyals: 6 and 6, the same.", "Dirhams: 19 < 75.", "A < B."],
          "Frame: “The riyals are the same, so I compare the dirhams.”", "Count notes, then coins from the biggest.", "Saying A is more (more coins). Response: “Count the value.”",
          student="“QR 6 and 19 dh is less than QR 6 and 75 dh.”", tools=[COINS((5, 1), (10, 5, 1, 1, 1, 1)), COINS((5, 1), (50, 25))]),
        N("In this problem we compare notes and coins.", "4 notes of QR 1 = QR 4. 10 coins of 25 dh = 250 dh = QR 2 and 50 dh. QR 4 is more, even with fewer pieces.",
          ["A: 4 × QR 1 = QR 4.", "B: 4 coins of 25 dh make QR 1, so 10 coins make QR 2 and 50 dh.", "QR 4 > QR 2 and 50 dh.", "Circle A."],
          "Frame: “A has QR ___. B has QR ___ and ___ dh.”", "Group the 25 dh coins in 4s: each group is QR 1.", "Circling B (more pieces). Response: “What is each worth?”",
          tools=[COINS((1, 1, 1, 1), ()), COINS((), (25,) * 10)]),
    ],
    "wedo": [
        N("In this problem we compare 2 amounts.", "37 riyals and 37 riyals: the same. Dirhams: 40 > 4, so QR 37 and 40 dh > QR 37 and 4 dh.",
          ["Line up the amounts.", "Riyals: same.", "Dirhams: 40 > 4.", "Write >."], "Frame: “QR 37 and 40 dh is greater than QR 37 and 4 dh.”",
          "Write both in the riyals and dirhams chart.", "Writing < (sees 4 and 0). Response: “Is it 4 dh or 40 dh?”", tools=[CMP(3740, 3704)]),
        N("In this problem we use a number line.", "Each step is QR 1. An amount sits between the whole riyals around it: QR 4 and 50 dh is halfway between 4 and 5.",
          ["QR 1 and 99 dh: just under 2: A.", "QR 4 and 50 dh: halfway 4 to 5: B.", "QR 6: on 6: C.", "QR 9 and 30 dh: just past 9: D."],
          "Frame: “QR ___ and ___ dh is between ___ and ___.”", "Count the steps with a finger.", "Putting QR 1 and 99 dh near 1. Response: “1 dh more makes QR 2.”",
          tools=[NLQ(0, 10, 1)]),
        N("In this problem we order 4 amounts.", "Riyals first: 3, 3, 13, 13. Then the dirhams sort each pair.", ["Smallest riyals: QR 3 and 4 dh, QR 3 and 44 dh.", "Dirhams: 4 < 44.", "Then QR 13 and 4 dh, QR 13 and 40 dh.", "B, D, C, A."],
          "Pre-teach “smallest to greatest” with stairs going up.", "Write all 4 in the riyals and dirhams chart.", "Ordering by the dirhams first. Response: “Riyals first.”",
          tools=[CMP(1340, 1304)]),
        N("In this problem 2 classes save money.", "Line up the amounts: riyals 24 and 27. 27 > 24, so 3B saves more. The dirhams do not matter.",
          ["Riyals: 24 and 27.", "27 > 24.", "3B saves more."], "Pre-teach “saves” = keeps money.", "Put both in the riyals and dirhams chart.",
          "Choosing 3A (sees 17 and 41). Response: “Check the riyals first.”", tools=[CMP(2417, 2741)]),
    ],
    "youdo": [
        N("In this problem we compare 2 amounts.", "Riyals the same (7). Dirhams: 43 > 34. QR 7 and 43 dh > QR 7 and 34 dh.", ["Riyals: same.", "Dirhams: 43 > 34.", "Write >."],
          "Frame: “___ is greater than ___.”", "Use the riyals and dirhams chart.", "Writing <. Response: “The open side faces the greater amount.”",
          tell="“Riyals first. Then dirhams.”", tools=[CMP(743, 734)]),
        N("In this problem we compare 2 amounts.", "Riyals the same (4). Dirhams: 7 < 70. QR 4 and 7 dh < QR 4 and 70 dh.", ["Riyals: same.", "Dirhams: 7 < 70.", "Write <."],
          "Frame: “___ is less than ___.”", "Use the riyals and dirhams chart.", "Writing > (sees 7 and 7). Response: “Is it 7 dh or 70 dh?”",
          tell="“Look for the first place that is different.”", tools=[CMP(407, 470)]),
        N("In this problem we count and compare.", "A: QR 10 + 50 dh + 5 dh = QR 10 and 55 dh. B: QR 5 + QR 5 + 50 dh + 5 dh = QR 10 and 55 dh. Equal.",
          ["Count A: QR 10 and 55 dh.", "Count B: QR 10 and 55 dh.", "Same: write =."], "Frame: “A is equal to B.”", "Count notes, then coins.",
          "Writing < (B has more pieces). Response: “Count the value.”", tell="“Count each box first.”",
          tools=[COINS((10,), (50, 5)), COINS((5, 5), (50, 5))]),
        N("In this problem we find the greatest.", "QR 46 and 50 dh and QR 45 and 60 dh have 4 tens of riyals; the others have 0 tens. Ones: 6 > 5, so QR 46 and 50 dh.",
          ["Riyals tens: 4, 4 and 0, 0.", "Riyals ones of the 4 tens: 6 > 5.", "Circle QR 46 and 50 dh."], "Read each choice aloud.", "Write all 4 in the riyals and dirhams chart.",
          "Circling QR 6 and 45 dh (sees 6 first). Response: “How many riyals?”", tell="“Riyals first. Start with the tens.”", tools=[CMP(4650, 4560)]),
        N("In this problem we order from greatest.", "Riyals first: 55, 50, 5, 5. Then the dirhams sort the pair with QR 5.", ["QR 55 and 5 dh > QR 50 and 50 dh.", "QR 5: 50 dh > 5 dh.", "D, B, C, A."],
          "Pre-teach “greatest to smallest” with stairs going down.", "Write all 4 in the riyals and dirhams chart.", "Ordering smallest first. Response: “Read the question: greatest first.”",
          tell="“Greatest first. Riyals first.”", tools=[CMP(5505, 5050)]),
        N("In this problem we check a statement.", "Riyals the same. Dirhams: 8 < 80, so QR 3 and 8 dh < QR 3 and 80 dh. False.", ["Riyals: same.", "Dirhams: 8 and 80.", "8 < 80.", "False."],
          "Frame: “It is false because ___.”", "Use the riyals and dirhams chart.", "Circling true (8 looks big). Response: “Is the 8 a ten or a one?”",
          tell="“Work it out. Then decide. Write why.”", tools=[CMP(308, 380)]),
        N("In this problem Noor and Omar count money.", "Two steps: count each amount in dirhams, then compare. Noor 600 dh (QR 6). Omar 300 dh + 250 dh = 550 dh (QR 5 and 50 dh). 600 dh is more.",
          ["Noor: 500 dh + 50 dh + 50 dh = 600 dh.", "Omar: 300 dh + 10 coins of 25 dh = 550 dh.", "600 > 550.", "Noor has more."],
          "Frame: “Noor has ___ dh. Omar has ___ dh. ___ has more.”", "Use play money; group the 25 dh coins in 4s on the grid.",
          "Choosing Omar (more pieces). Response: “Count the value.”", tell="“Step 1: count each. Step 2: compare. Use the grid.”",
          reveals="Plans 2 steps. Skip if overloaded.", tools=[COINS((5,), (50, 50)), COINS((1, 1, 1), (25,) * 10)]),
        N("In this problem we find amounts between 2 amounts.", "Sara's amount is greater than QR 6 and 55 dh and less than QR 6 and 73 dh: QR 6 and 60 dh and QR 6 and 70 dh fit.",
          ["Riyals are all 6: compare the dirhams.", "50 dh: less than 55, no.", "60 dh: yes. 70 dh: yes.", "80 dh: more than 73, no."],
          "Frame: “QR 6 and ___ dh is between QR 6 and 55 dh and QR 6 and 73 dh.”", "Mark 55 and 73 on a number line of dirhams.", "Circling only one. Response: “Check every choice.”",
          tell="“There can be more than 1 answer.”", reveals="Reasons about between. Skip if overloaded.", tools=[NLQ(50, 80, 5, [55, 73])]),
    ],
    "exit": [
        N("In this problem we compare 2 amounts.", ">", ["Riyals the same.", "Dirhams: 7 > 3."], "Read the question aloud.", "Read aloud.",
          "Writing <. Note it; do not correct now.", reveals="Compares the dirhams when the riyals are the same."),
        N("In this problem we order 4 amounts.", "B, A, D, C: QR 2 and 70 dh, QR 7 and 20 dh, QR 20 and 7 dh, QR 27.", ["Riyals first: 2, 7, 20, 27."], "Read the question aloud.", "Read aloud.",
          "Putting QR 20 and 7 dh last (more digits). Note it for tomorrow.", reveals="Orders by the riyals, not by the number of digits."),
    ],
})
keep_amounts(L)

# R7 (page cap: answer-sized boxes made the sheet longer; the last I Do is taught on the slides only)
L["ido"][-1]["sheet"] = False

# ---------- 27 Nov gap fix: warm-up box notes, a support card on every problem (defs/_g3gap.py)
from defs._g3gap import done, S, W, wmul, PV, MON, CMP, NL, GRID  # noqa: E402


def amt(r, d):
    return f"QR {r} and {d} dh" if d else f"QR {r}"


def cmpm(r1, d1, r2, d2):
    """support card: compare 2 amounts in riyals and dirhams."""
    a, b = amt(r1, d1), amt(r2, d2)
    sym = ">" if r1 * 100 + d1 > r2 * 100 + d2 else "<" if r1 * 100 + d1 < r2 * 100 + d2 else "="
    if r1 != r2:
        step = f"Compare the riyals: {r1} and {r2}. {max(r1, r2)} riyals is more, so we do not need the dirhams."
    else:
        step = f"The riyals are the same: {r1}. Compare the dirhams: {d1} dh and {d2} dh."
    return S([f"Make {a} and {b} with play notes and coins.", step, f"{a} {sym} {b}."],
             [f"Write both amounts in dirhams on a place value chart: {r1 * 100 + d1} dh and {r2 * 100 + d2} dh.", "Compare from the left: the biggest place first."],
             "“Riyals first. Then dirhams.”", [CMP(r1 * 100 + d1, r2 * 100 + d2)])


def order(items, big_first=False):
    """support card: order amounts (list of (riyals, dirhams))."""
    s = sorted(items, key=lambda x: x[0] * 100 + x[1], reverse=big_first)
    return S(["Write each amount on a card. Make each with play money.", "Sort the cards by the riyals first.", "Same riyals? Sort those by the dirhams."],
             ["Write each amount in dirhams: " + ", ".join(f"{r * 100 + d} dh" for r, d in items) + ".", ("Greatest" if big_first else "Smallest") + " first: " + ", ".join(amt(r, d) for r, d in s) + "."],
             "“Riyals first. Then dirhams.”", [CMP(s[0][0] * 100 + s[0][1], s[1][0] * 100 + s[1][1]), CMP(s[2][0] * 100 + s[2][1], s[3][0] * 100 + s[3][1])])


done(L, warm=[
    wmul(9, 6),
    W("In this box we change QR 5 and 8 dh to dirhams.", ["QR 1 is 100 dh, so QR 5 is 500 dh.", "Add the 8 dh.", "508 dh."],
      "Riyals are hundreds of dirhams. 8 dh goes in the ones: 508, not 580.", "Frame: “QR 5 and 8 dh is ___ dh.”", "Show 5 play QR 1 notes and 8 coins of 1 dh.",
      "Writing 58 or 580. Response: “QR 5 is 500 dh. 8 dh is 8 ones. Where does the 8 go?”", [MON([1, 1, 1, 1, 1], [5, 1, 1, 1]), PV(508, ["H", "T", "O"])],
      S(["Lay 5 QR 1 notes and 8 dh in coins.", "Count the notes in hundreds: 100, 200 … 500. Then 8 more."], ["Draw an H T O chart. 5 in the hundreds, 0 tens, 8 ones.", "Read: 508."],
        "“5 riyals is 500 dirhams. 8 dirhams more is 508.”", [PV(508, ["H", "T", "O"])])),
    W("In this box we find the perimeter of a rectangle 5 cm by 3 cm.", ["Label all 4 sides: 5, 3, 5, 3.", "Add them: 5 + 3 + 5 + 3.", "16 cm."],
      "Perimeter is the distance all the way around: add every side.", "Frame: “The perimeter is ___ cm.”", "Draw the rectangle on cm grid paper and count around the edge.",
      "Writing 8 (2 sides only) or 15 (multiplied). Response: “Walk a finger around. How many sides?”", [GRID(5, 3)],
      S(["Make the rectangle with straws: 2 straws of 5 cm and 2 of 3 cm.", "Lay the straws end to end. Measure: 16 cm."], ["Draw the rectangle. Write 5, 3, 5, 3 on the sides.", "Check off each side as you add it."],
        "“All 4 sides. Opposite sides are equal.”", [GRID(5, 3)])),
    W("In this box we round 2,748 to the nearest 10.", ["2,748 is between 2,740 and 2,750.", "The ones digit is 8: 5 or more rounds up.", "2,750."],
      "Find the two tens on each side. Which is nearer?", "Frame: “2,748 is nearer ___.”", "Use a number line from 2,740 to 2,750.",
      "Writing 2,700 (rounds to 100). Response: “Nearest 10: look at the ones.”", [NL(2740, 2750, 1, labels="ends", marks=[2748])],
      S(["Make a floor line from 2,740 to 2,750 with 10 steps.", "Stand on 2,748. Which end is nearer? 2,750."], ["Draw the line. Mark the halfway 2,745.", "2,748 is past halfway: round up."],
        "“2,748 is nearer 2,750.”", [NL(2740, 2750, 1, labels="ends", marks=[2745, 2748])])),
], sup={
    "prereq": [
        S(["Build 651 and 372 with base 10 blocks.", "Compare the hundreds first: 6 is more than 3."], ["Write both in an H T O chart.", "Compare the hundreds digits: 6 > 3."],
          "“Compare the biggest place first.”", [CMP(651, 372)]),
        S(["Make QR 3 and 24 dh with play money: 3 notes, 2 coins of 10 dh, 4 coins of 1 dh.", "The 2 is 2 coins of 10 dh: 20 dh."], ["Draw an H T O chart in dirhams: 324.", "The 2 is in the tens: 20 dh."],
          "“The 2 is 2 tens of dirhams: 20 dh.”", [MON([1, 1, 1], [10, 10, 1, 1, 1, 1]), PV(324, ["H", "T", "O"])]),
        S(["Put a QR 1 note next to 2 coins of 50 dh.", "They are worth the same: 100 dh."], ["Draw the note and 100 dh in coins.", "Write QR 1 = 100 dh."], "“100 dirhams make 1 riyal.”", [MON([1], [50, 50])]),
    ],
    "ido": [
        S(["Make QR 5 and 35 dh with play money.", "The 3 can be 3 notes of QR 1, or 3 coins of 10 dh."], ["Write the amounts in the chart.", "Point to the 3. Read its column: riyals or tens of dirhams."],
          "“Where is the 3? That tells you what it is worth.”", [PV(535, ["H", "T", "O"])]),
        cmpm(6, 19, 6, 75),
        S(["Lay 4 QR 1 notes in a row.", "Make 10 coins of 25 dh. Group 4 coins: each group is QR 1. 2 groups and 2 coins: QR 2 and 50 dh."], ["Draw 4 notes and 10 coins.", "Ring each 4 coins: QR 1."],
          "“4 coins of 25 dh make QR 1.”", [MON([1, 1, 1, 1], []), MON([], [25] * 10), CMP(400, 250)]),
    ],
    "wedo": [
        cmpm(37, 40, 37, 4),
        S(["Make a floor number line from QR 0 to QR 10.", "Stand at each amount: QR 1 and 99 dh is just before 2; QR 4 and 50 dh is halfway from 4 to 5; QR 6 is on 6; QR 9 and 30 dh is just past 9."],
          ["Draw the line in dirhams: 0 to 1,000 dh, one mark for each 100 dh (QR 1).", "Mark 199 dh, 450 dh, 600 dh and 930 dh."], "“The riyals tell you the gap. The dirhams tell you where in the gap.”",
          [NL(0, 1000, 100, labels="all", marks=[199, 450, 600, 930])]),
        order([(13, 40), (3, 4), (13, 4), (3, 44)]),
        cmpm(24, 17, 27, 41),
    ],
    "youdo": [
        cmpm(7, 43, 7, 34), cmpm(4, 7, 4, 70),
        S(["Make box A: a QR 10 note, 50 dh and 5 dh. Make box B: 2 QR 5 notes, 50 dh and 5 dh.", "2 QR 5 notes are QR 10. Both are QR 10 and 55 dh."], ["Draw both boxes. Write the total under each.", "The totals match: =."],
          "“Different notes can make the same amount.”", [MON([10], [50, 5]), MON([5, 5], [50, 5])]),
        S(["Make each amount with play money or write it in dirhams.", "Look at the riyals: 4, 46, 6, 45. 46 is the most riyals."], ["Write each in dirhams: 465, 4,650, 645, 4,560.", "Compare the biggest place first."],
          "“The most riyals wins.”", [CMP(4650, 4560)]),
        order([(5, 5), (50, 50), (5, 50), (55, 5)], big_first=True),
        cmpm(3, 8, 3, 80),
        S(["Noor: QR 5 note and 2 coins of 50 dh. 2 coins of 50 dh make QR 1. Noor has QR 6.", "Omar: 3 QR 1 notes and 10 coins of 25 dh. 4 coins make QR 1: QR 2 and 50 dh. Omar has QR 5 and 50 dh."],
          ["Draw each purse. Write the total in dirhams: 600 dh and 550 dh.", "Compare: 600 > 550."], "“Count each purse. Then compare.”",
          [MON([5], [50, 50]), MON([1, 1, 1], [25] * 10), CMP(600, 550)]),
        S(["Make a floor line from QR 6 and 50 dh to QR 6 and 80 dh in steps of 5 dh.", "Stand on 55 dh (Hamad) and 73 dh (Ali). Step between them."], ["Draw the line. Mark 55 and 73.", "Circle the amounts that sit between the 2 marks."],
          "“More than Hamad and less than Ali: between them.”", [NL(650, 680, 5, labels="all", marks=[655, 673])]),
    ],
    "exit": [
        cmpm(40, 7, 40, 3),
        order([(7, 20), (2, 70), (27, 0), (20, 7)]),
    ],
})

# ---------- best tools (G3 best-tools wave, 27 Nov; handoff/team/BESTTOOLS.md) ----------
# Each problem's 2-3 best tools, best first, pre-loaded with its own numbers (rank 1 = the model that shows the
# problem's structure; planned tools show as coming soon, at least one built tool in every row), then the Visual /
# concrete support card's (concrete_tool, visual_tool). Called last, after any no_slash / post-processing.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "array", "rows": 9, "cols": 6, "showTotal": True}, {"k": "countingstick", "step": 6, "ask": [9]}, {"k": "multchart", "col": 6, "hit": [9, 6]}],
        [{"k": "coins", "bills": [1, 1, 1, 1, 1], "coins": [5, 1, 1, 1], "grade": 3}, {"k": "doublenumberline", "top": {"from": 0, "to": 6, "step": 1, "label": "QR"}, "bottom": {"from": 0, "to": 600, "step": 100, "label": "dh"}, "pairs": [["QR 5 and 8 dh", "?"]], "answers": [508]}, {"k": "base10", "a": 508, "op": "show", "cols": ["H", "T", "O"]}],
        [{"k": "grid", "cols": 5, "rows": 3}, {"k": "areatiles", "cols": 5, "rows": 3}, {"k": "geoboard", "size": 6}],
        [{"k": "numberline", "from": 2740, "to": 2750, "step": 1, "labels": "ends", "marks": [2748]}, {"k": "zoomline", "n": 2748, "from": 2740, "to": 2750, "showHalf": True}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 2748}],
    ],
    "prereq": [
        [{"k": "compare", "a": 651, "b": 372, "towers": False}, {"k": "numberline", "from": 300, "to": 700, "step": 100, "labels": "ends", "marks": [651, 372]}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 651}],
        [{"k": "coins", "bills": [1, 1, 1], "coins": [10, 10, 1, 1, 1, 1], "grade": 3}, {"k": "doublenumberline", "top": {"from": 0, "to": 4, "step": 1, "label": "QR"}, "bottom": {"from": 0, "to": 400, "step": 100, "label": "dh"}, "pairs": [["QR 3 and 24 dh", "?"]], "answers": [324]}, {"k": "base10", "a": 324, "op": "show", "cols": ["H", "T", "O"]}],
        [{"k": "coins", "bills": [1], "coins": [50, 50], "grade": 3}, {"k": "numberline", "from": 0, "to": 200, "step": 10, "labels": "ends", "jumps": [[0, 100, "+100"], [100, 150, "+50"], [150, 200, "+50"]], "label": "dh"}, {"k": "doublenumberline", "top": {"from": 0, "to": 2, "step": 1, "label": "QR"}, "bottom": {"from": 0, "to": 200, "step": 100, "label": "dh"}, "pairs": [[2, "?"]], "answers": [200]}],
    ],
    "ido": [
        [{"k": "pvchart", "cols": ["H", "T", "O"], "digits": 535}, {"k": "base10", "a": 535, "op": "show", "cols": ["H", "T", "O"]}, {"k": "arrowcards", "n": 535, "split": True}],
        [{"k": "coins", "bills": [5, 1], "coins": [10, 5, 1, 1, 1, 1], "grade": 3}, {"k": "numberline", "from": 0, "to": 700, "step": 100, "labels": "ends", "jumps": [[0, 500, "+500"], [500, 600, "+100"], [600, 650, "+50"], [650, 675, "+25"]], "label": "dh"}, {"k": "doublenumberline", "top": {"from": 0, "to": 7, "step": 1, "label": "QR"}, "bottom": {"from": 0, "to": 700, "step": 100, "label": "dh"}, "pairs": [["QR 6 and 19 dh", "?"]], "answers": [619]}],
        [{"k": "coins", "bills": [1, 1, 1, 1], "coins": [], "grade": 3}, {"k": "doublenumberline", "top": {"from": 0, "to": 4, "step": 1, "label": "QR"}, "bottom": {"from": 0, "to": 400, "step": 100, "label": "dh"}, "pairs": [[4, "?"]], "answers": [400]}, {"k": "numberline", "from": 200, "to": 400, "step": 10, "labels": "ends", "marks": [400, 250]}],
    ],
    "wedo": [
        [{"k": "compare", "a": 3740, "b": 3704, "towers": False}, {"k": "numberline", "from": 3700, "to": 3740, "step": 10, "labels": "ends", "marks": [3740, 3704]}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 3740}],
        [{"k": "numberline", "from": 0, "to": 10, "step": 1, "labels": "all", "marks": []}, {"k": "estimateline", "from": 0, "to": 1000, "half": True, "ticks": "none", "n": 199}, {"k": "compare", "a": 199, "b": 450, "towers": True}],
        [{"k": "compare", "a": 1340, "b": 1304, "towers": False}, {"k": "numberline", "from": 1300, "to": 1340, "step": 10, "labels": "ends", "marks": [1340, 1304]}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 1340}],
        [{"k": "compare", "a": 2417, "b": 2741, "towers": False}, {"k": "numberline", "from": 2400, "to": 2800, "step": 100, "labels": "ends", "marks": [2417, 2741]}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 2417}],
    ],
    "youdo": [
        [{"k": "compare", "a": 743, "b": 734, "towers": False}, {"k": "numberline", "from": 734, "to": 743, "step": 1, "labels": "ends", "marks": [743, 734]}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 743}],
        [{"k": "compare", "a": 407, "b": 470, "towers": False}, {"k": "numberline", "from": 400, "to": 470, "step": 10, "labels": "ends", "marks": [407, 470]}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 407}],
        [{"k": "coins", "bills": [10], "coins": [50, 5], "grade": 3}, {"k": "numberline", "from": 0, "to": 1100, "step": 100, "labels": "ends", "jumps": [[0, 1000, "+1000"], [1000, 1050, "+50"], [1050, 1055, "+5"]], "label": "dh"}, {"k": "doublenumberline", "top": {"from": 0, "to": 11, "step": 1, "label": "QR"}, "bottom": {"from": 0, "to": 1100, "step": 100, "label": "dh"}, "pairs": [["QR 10 and 55 dh", "?"]], "answers": [1055]}],
        [{"k": "compare", "a": 4650, "b": 4560, "towers": False}, {"k": "numberline", "from": 4560, "to": 4650, "step": 10, "labels": "ends", "marks": [4650, 4560]}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 4650}],
        [{"k": "compare", "a": 5505, "b": 5050, "towers": False}, {"k": "numberline", "from": 5000, "to": 5600, "step": 100, "labels": "ends", "marks": [5505, 5050]}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 5505}],
        [{"k": "compare", "a": 308, "b": 380, "towers": False}, {"k": "numberline", "from": 300, "to": 380, "step": 10, "labels": "ends", "marks": [308, 380]}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 308}],
        [{"k": "coins", "bills": [5], "coins": [50, 50], "grade": 3}, {"k": "numberline", "from": 0, "to": 600, "step": 100, "labels": "ends", "jumps": [[0, 500, "+500"], [500, 550, "+50"], [550, 600, "+50"]], "label": "dh"}, {"k": "doublenumberline", "top": {"from": 0, "to": 6, "step": 1, "label": "QR"}, "bottom": {"from": 0, "to": 600, "step": 100, "label": "dh"}, "pairs": [[6, "?"]], "answers": [600]}],
        [{"k": "numberline", "from": 50, "to": 80, "step": 5, "labels": "all", "marks": [55, 73]}, {"k": "coins", "bills": [], "coins": [50, 10, 10, 1, 1, 1], "grade": 3}, {"k": "compare", "a": 55, "b": 73, "towers": True}],
    ],
    "exit": [
        [{"k": "compare", "a": 4007, "b": 4003, "towers": False}, {"k": "numberline", "from": 4003, "to": 4007, "step": 1, "labels": "ends", "marks": [4007, 4003]}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 4007}],
        [{"k": "compare", "a": 270, "b": 720, "towers": False}, {"k": "numberline", "from": 200, "to": 800, "step": 100, "labels": "ends", "marks": [270, 720]}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 270}],
    ],
})
set_support_tools(L, {
    "warm": [
        ({"k": "array", "rows": 9, "cols": 6, "showTotal": True}, {"k": "array", "rows": 9, "cols": 6, "showTotal": True}),
        ({"k": "coins", "bills": [1, 1, 1, 1, 1], "coins": [5, 1, 1, 1], "grade": 3}, {"k": "pvchart", "digits": 508, "cols": ["H", "T", "O"]}),
        ({"k": "geoboard", "size": 6}, {"k": "grid", "cols": 5, "rows": 3}),
        ({"k": "numberline", "from": 2740, "to": 2750, "step": 1, "labels": "ends", "marks": [2748]}, {"k": "numberline", "from": 2740, "to": 2750, "step": 1, "labels": "ends", "marks": [2748]}),
    ],
    "prereq": [
        ({"k": "base10", "a": 651, "op": "show", "cols": ["H", "T", "O"]}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 651}),
        ({"k": "coins", "bills": [1, 1, 1], "coins": [10, 10, 1, 1, 1, 1], "grade": 3}, {"k": "pvchart", "digits": 324, "cols": ["H", "T", "O"]}),
        ({"k": "coins", "bills": [1], "coins": [50, 50], "grade": 3}, {"k": "numberline", "from": 0, "to": 200, "step": 10, "labels": "ends", "jumps": [[0, 100, "+100"], [100, 150, "+50"], [150, 200, "+50"]], "label": "dh"}),
    ],
    "ido": [
        ({"k": "pvchart", "digits": 535, "cols": ["H", "T", "O"]}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 535}),
        ({"k": "coins", "bills": [5, 1], "coins": [10, 5, 1, 1, 1, 1], "grade": 3}, {"k": "numberline", "from": 0, "to": 700, "step": 100, "labels": "ends", "jumps": [[0, 500, "+500"], [500, 600, "+100"], [600, 650, "+50"], [650, 675, "+25"]], "label": "dh"}),
        ({"k": "coins", "bills": [1, 1, 1, 1], "coins": [], "grade": 3}, {"k": "doublenumberline", "top": {"from": 0, "to": 4, "step": 1, "label": "QR"}, "bottom": {"from": 0, "to": 400, "step": 100, "label": "dh"}, "pairs": [[4, "?"]], "answers": [400]}),
    ],
    "wedo": [
        ({"k": "compare", "a": 3740, "b": 3704, "towers": False}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 3740}),
        ({"k": "numberline", "from": 0, "to": 10, "step": 1, "labels": "all", "marks": []}, {"k": "numberline", "from": 0, "to": 10, "step": 1, "labels": "all", "marks": []}),
        ({"k": "compare", "a": 304, "b": 344, "towers": False}, {"k": "numberline", "from": 1300, "to": 1340, "step": 10, "labels": "ends", "marks": [1340, 1304]}),
        ({"k": "compare", "a": 2417, "b": 2741, "towers": False}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 2417}),
    ],
    "youdo": [
        ({"k": "compare", "a": 743, "b": 734, "towers": False}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 743}),
        ({"k": "compare", "a": 407, "b": 470, "towers": False}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 407}),
        ({"k": "coins", "bills": [10], "coins": [50, 5], "grade": 3}, {"k": "numberline", "from": 0, "to": 1100, "step": 100, "labels": "ends", "jumps": [[0, 1000, "+1000"], [1000, 1050, "+50"], [1050, 1055, "+5"]], "label": "dh"}),
        ({"k": "compare", "a": 4650, "b": 4560, "towers": False}, {"k": "numberline", "from": 4560, "to": 4650, "step": 10, "labels": "ends", "marks": [4650, 4560]}),
        ({"k": "compare", "a": 5505, "b": 5050, "towers": False}, {"k": "numberline", "from": 5000, "to": 5600, "step": 100, "labels": "ends", "marks": [5505, 5050]}),
        ({"k": "compare", "a": 308, "b": 380, "towers": False}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 308}),
        ({"k": "coins", "bills": [5], "coins": [50, 50], "grade": 3}, {"k": "numberline", "from": 0, "to": 600, "step": 100, "labels": "ends", "jumps": [[0, 500, "+500"], [500, 550, "+50"], [550, 600, "+50"]], "label": "dh"}),
        ({"k": "coins", "bills": [], "coins": [50, 10, 10, 1, 1, 1], "grade": 3}, {"k": "numberline", "from": 50, "to": 80, "step": 5, "labels": "all", "marks": [55, 73]}),
    ],
    "exit": [
        ({"k": "compare", "a": 4007, "b": 4003, "towers": False}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 4007}),
        ({"k": "compare", "a": 270, "b": 720, "towers": False}, {"k": "numberline", "from": 200, "to": 800, "step": 100, "labels": "ends", "marks": [270, 720]}),
    ],
})
