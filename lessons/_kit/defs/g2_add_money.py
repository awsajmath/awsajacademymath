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
        dict(q=big("QR 4 + QR 3 =") + big("QR {B}"), a="QR 7", slide="QR 4 + QR 3 = QR ___"),
    ],
    intro=dict(
        vocab=[("riyal", "QR: 100 dirhams"), ("dirham", "dh: the coins"), ("total", "all added together")],
        svg=shop([("book", "QR 2 and 20 dh"), ("book", "QR 2 and 15 dh")], s=60),
        rule="Add the dirhams. Add the riyals. 20 dh + 15 dh = 35 dh. QR 2 + QR 2 = QR 4. Total: QR 4 and 35 dh.",
        stem="___ dh + ___ dh = ___ dh. QR ___ + QR ___ = QR ___. The total is QR ___ and ___ dh.",
    ),
    ido=[
        dict(prompt="Dana buys 2 books. How much does she spend?", svg=shop([("book", "QR 2 and 20 dh"), ("book", "QR 2 and 15 dh")], s=60),
             work=QD2, a="QR 4 and 35 dh",
             notes="Break apart each price into riyals and dirhams. Dirhams: 20 + 15 = 35. Riyals: 2 + 2 = 4. Put them together: QR 4 and 35 dh."),
        dict(prompt="Add the money.", work=sumq("QR 2 and 50 dh", "QR 7 and 50 dh"), a="QR 10 and 0 dh (QR 10)",
             notes="Dirhams: 50 + 50 = 100. Riyals: 2 + 7 = 9. 100 dh is QR 1, so exchange: QR 9 + QR 1 = QR 10."),
    ],
    wedo=[
        dict(prompt="Add the money.", work=sumq("QR 3 and 12 dh", "QR 5 and 20 dh"), a="QR 8 and 32 dh", notes="Dirhams: 12 + 20 = 32. Riyals: 3 + 5 = 8."),
        dict(prompt="Add the money.", work=sumq("QR 6 and 30 dh", "QR 1 and 41 dh"), a="QR 7 and 71 dh", notes="Dirhams: 30 + 41 = 71. Riyals: 6 + 1 = 7."),
        dict(prompt="Ali has QR 6 and 55 dh. Huda has QR 2 and 25 dh. How much money do they have altogether?",
             work=QD2, a="QR 8 and 80 dh", multistep=True, notes="The ? is the whole: add. Dirhams: 55 + 25 = 80. Riyals: 6 + 2 = 8."),
        dict(prompt="Add the money.", work=sumq("QR 4 and 50 dh", "QR 5 and 75 dh"), a="QR 10 and 25 dh",
             notes="Dirhams: 50 + 75 = 125. 125 dh is QR 1 and 25 dh. Riyals: 4 + 5 + 1 = 10: QR 10 and 25 dh."),
    ],
    youdo=[
        dict(stars=1, prompt="How much money? QR 1, QR 1, 25 dh, 25 dh, 10 dh, 5 dh, 1 dh", work=QD2, a="QR 2 and 66 dh"),
        dict(stars=1, prompt="Find the total cost.", svg=shop([("ball", "QR 3 and 20 dh"), ("car", "QR 2 and 40 dh")], s=60), work=QD2, a="QR 5 and 60 dh"),
        dict(stars=1, prompt="Add the money.", work=sumq("QR 5 and 10 dh", "QR 3 and 45 dh"), a="QR 8 and 55 dh"),
        dict(stars=2, prompt="Complete the bar model. Write the total at the top.", svg=bar2(["QR 2 and 50 dh", "QR 3 and 40 dh"], w=300, h=70, fs=15), work=QD2, a="QR 5 and 90 dh"),
        dict(stars=2, prompt="QR 1 and 50 dh + QR 1 and 50 dh. Circle the total.", work=choices(["QR 2", "QR 3", "QR 2 and 50 dh"]), a="QR 3"),
        dict(stars=2, prompt="True or false? QR 2 and 60 dh + QR 1 and 30 dh = QR 3 and 90 dh", work=TF, a="True. QR 3 and 90 dh."),
        dict(stars=3, prompt="Eman has QR 6. Circle 2 things she can buy.",
             svg=shop([("ball", "QR 3 and 80 dh"), ("cap", "QR 2 and 50 dh"), ("pencil", "99 dh"), ("book", "QR 1 and 35 dh")], s=80, gap=20), wide=True,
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
L["student_intro"] = "In this lesson we will add amounts of money. We add the dirhams, then the riyals."
finish_warm(L, WARM4, "Use rods for 60 + 30; compare with counters in a chart; count coins from the biggest; count in 10s.")

L["guide_src"] = "Guide D · WRM Y3 · Summer · Block 2 · Step 3 · Add money"
L["guide_url"] = "https://drive.google.com/file/d/1TjSwFfL73QvBXz9zxhcrvF2BAZkURKzm/view"
L["guide"] = guide(
    one="To add money we break apart each amount into riyals and dirhams, add each part, then put them together: “The total is QR ___ and ___ dh.”",
    dnm="riyals add to riyals and dirhams to dirhams. When the dirhams make 100 or more, exchange 100 dh for QR 1.",
    model="Plain QR notes and dirham coins in a part-whole model, then the written form “QR 3 and 20 dh”.",
    avoid="Adding riyals to dirhams (QR 3 + 20 dh = 23). Writing QR 9 and 100 dh as the answer. Decimal points (QR 3.20 is for Grade 3).",
    strands=["addition (fluency)", "place value (last month)", "money (last term)", "multiplication (last week)"],
    checks=["50 dh, 25 dh and 10 dh = 85 dh.", "50 dh + 30 dh = 80 dh.", "QR 4 + QR 3 = QR 7."],
    gate="if a student cannot count a mix of notes and coins, stop: run the instructional assistant pre-teach (sort notes and coins, count the notes, then the coins).",
    vocab=[("riyal", "QR: 100 dirhams"), ("dirham", "dh: the coins"), ("total", "all added together")],
    words=["“Break apart each amount: riyals and dirhams.”", "“Add the dirhams. Add the riyals.”", "“Is it 100 dirhams or more? Exchange.”", "“What is the total?”"],
    routine="Break apart, add the dirhams, add the riyals, exchange if 100 dh or more, say the total.",
    route=["Read both prices.", "Break apart: QR 2 and 20 dh, QR 2 and 15 dh.", "Dirhams: 35. Riyals: 4.", "Say “QR 4 and 35 dh”.",
           "Then 50 dh + 50 dh = 100 dh: exchange for QR 1."],
    ido_watch=["<b>Writes QR 9 and 100 dh:</b> “100 dirhams is 1 riyal. Exchange.”", "<b>Adds 2 + 20:</b> “Riyals with riyals.”"],
    talk="Partner A adds the dirhams, partner B adds the riyals. Together say the total. Swap.",
    wedo_watch=["<b>125 dh left as dirhams:</b> “Take 100 dh out: that is QR 1.”", "<b>Forgets the new riyal:</b> “Add it to the riyals.”"],
    stuck="Use real plain notes and coins in a part-whole mat: notes on one side, coins on the other.",
    indep="Check every student's first ★ problem within 2 minutes. Keep plain notes, coins and part-whole mats on the tables. Read each question aloud.",
    skip="Protect: add 2 amounts with no exchange. Leave the ★★★ menu and the “circle 2” item until adding is secure.",
    exits=["QR 6 and 55 dh: adds riyals and dirhams.", "QR 5 and 85 dh: counts notes and coins."],
    show="Show QR 2 and 50 dh + QR 7 and 50 dh. “Is the answer QR 9 and 100 dh? Why not?” (100 dh is QR 1: QR 10.)",
    stems="“___ dh + ___ dh = ___ dh.” “QR ___ + QR ___ = QR ___.” “100 dirhams is 1 riyal, so I exchange.”",
    support="Plain QR notes, dirham coins, part-whole mats and 0 to 100 number lines on the tables.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: riyal, dirham, total.",
                      point="An amount has 2 parts: riyals (notes) and dirhams (coins). We add each part. 100 dirhams make 1 riyal.",
                      ell="Hold up a note: “riyal”. Hold up a coin: “dirham”. Push both piles together: “total”. Students echo.",
                      student="“20 dh + 15 dh = 35 dh. QR 2 + QR 2 = QR 4. The total is QR 4 and 35 dh.” Choral, partner, alone.",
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
          "Count on with fingers.", "Writing 43. Response: “Add them.”", stuck="Gate: if counting money is not secure, run the instructional assistant pre-teach first.", tools=[C((1, 1, 1, 1, 1, 1, 1))]),
    ],
    "ido": [
        N("In this problem Dana buys 2 books.", "Break apart each price; add dirhams, then riyals.", ["Dirhams: 20 + 15 = 35.", "Riyals: 2 + 2 = 4.", "Total: QR 4 and 35 dh."],
          "Point to “QR” and “dh” in each price.", "Make each price with notes and coins on a mat.", "Writing QR 37 (2 + 20 + 15). Response: “Riyals with riyals.”",
          say="“Add the dirhams. Add the riyals.”", student="“The total is QR 4 and 35 dh.”", tools=[C((2, 2), (10, 10, 10, 5)), PW("QR 2 and 20 dh", "QR 2 and 15 dh")]),
        N("In this problem the dirhams make 100.", "100 dh is QR 1, so we exchange: QR 9 + QR 1 = QR 10.", ["Dirhams: 50 + 50 = 100.", "Riyals: 2 + 7 = 9.", "Exchange 100 dh for QR 1.", "QR 10."],
          "Pre-teach “exchange” = swap. Frame: “100 dirhams is 1 riyal.”", "Swap 2 coins of 50 dh for a QR 1 note.", "Writing QR 9 and 100 dh. Response: “Can we exchange?”",
          student="“The total is QR 10.”", tools=[C((2, 7), (50, 50))]),
    ],
    "wedo": [
        N("In this problem we add 2 amounts.", "Dirhams 12 + 20 = 32; riyals 3 + 5 = 8.", ["Riyals: 8.", "Dirhams: 32.", "QR 8 and 32 dh."], "Partner A riyals, B dirhams.",
          "Use a part-whole mat.", "Writing QR 40 and 0 dh. Response: “Keep them apart.”", tools=[C((3, 5), (10, 1, 1, 10, 10))]),
        N("In this problem we add 2 amounts.", "Dirhams 30 + 41 = 71; riyals 6 + 1 = 7.", ["Riyals: 7.", "Dirhams: 71.", "QR 7 and 71 dh."], "Frame: “The total is QR 7 and 71 dh.”",
          "Add the dirham ones, then tens.", "Writing 61 dh. Response: “30 + 41: ones, then tens.”", tools=[PW("QR 6 and 30 dh", "QR 1 and 41 dh")]),
        N("In this problem we find money altogether.", "Put together: QR 8 and 80 dh.", ["Dirhams: 55 + 25 = 80.", "Riyals: 6 + 2 = 8.", "QR 8 and 80 dh."],
          "Pre-teach “altogether”.", "Draw a bar with 2 parts.", "Subtracting. Response: “The ? is the whole: add.”", tools=[PW("QR 6 and 55 dh", "QR 2 and 25 dh")]),
        N("In this problem the dirhams are more than 100.", "125 dh is QR 1 and 25 dh. Add the QR 1 to the riyals.", ["Dirhams: 50 + 75 = 125.", "Riyals: 4 + 5 = 9.", "125 dh = QR 1 and 25 dh.", "QR 10 and 25 dh."],
          "Frame: “125 dirhams is QR 1 and 25 dh.”", "Swap 100 dh of coins for a QR 1 note.", "Writing QR 9 and 125 dh. Response: “100 dh is QR 1.”", tools=[C((4, 5), (50, 50, 25))]),
    ],
    "youdo": [
        N("In this problem we count a list of money.", "2 riyal notes and 66 dh of coins: QR 2 and 66 dh.", ["Count the notes: QR 2.", "Coins: 25, 50, 60, 65, 66.", "QR 2 and 66 dh."],
          "Read the list aloud.", "Lay out real notes and coins for the list.", "Writing QR 7 (counting items). Response: “What is each worth?”",
          tell="“Count the notes. Then count the coins from the biggest.”", tools=[C((1, 1), (25, 25, 10, 5, 1))]),
        N("In this problem we add 2 prices.", "Dirhams 20 + 40 = 60; riyals 3 + 2 = 5.", ["Riyals: 5.", "Dirhams: 60.", "QR 5 and 60 dh."], "Frame: “The total is QR 5 and 60 dh.”",
          "Use a mat.", "Writing QR 65. Response: “Keep the parts apart.”", tell="“Dirhams first. Then riyals.”", tools=[PW("QR 3 and 20 dh", "QR 2 and 40 dh")]),
        N("In this problem we add 2 amounts.", "Dirhams 10 + 45 = 55; riyals 5 + 3 = 8.", ["Riyals: 8.", "Dirhams: 55.", "QR 8 and 55 dh."], "Say each part aloud.",
          "Use coins for the dirhams.", "Writing 45 dh. Response: “Add the 10 too.”", tell="“Add both parts.”", tools=[C((5, 3), (10, 25, 10, 10))]),
        N("In this problem we complete a bar model.", "The whole bar is the total: QR 5 and 90 dh.", ["Dirhams: 50 + 40 = 90.", "Riyals: 2 + 3 = 5.", "Write it at the top."],
          "Frame: “The whole is QR 5 and 90 dh.”", "Point to the parts, then the whole.", "Writing in a part. Response: “The top is the total.”",
          tell="“The top of the bar is the total.”", tools=[PW("QR 2 and 50 dh", "QR 3 and 40 dh")]),
        N("In this problem we choose the total.", "50 + 50 = 100 dh = QR 1. QR 2 + QR 1 = QR 3.", ["Riyals: 2.", "Dirhams: 100 = QR 1.", "QR 3. Circle it."],
          "Read each choice aloud.", "Swap 2 coins of 50 dh for QR 1.", "Circling QR 2 (forgets the exchange). Response: “What do 100 dirhams make?”",
          tell="“Check the dirhams. 100 or more?”", tools=[C((1, 1), (50, 50))]),
        N("In this problem we check a sum.", "Riyals 3, dirhams 90: the sum is true.", ["Dirhams: 60 + 30 = 90.", "Riyals: 2 + 1 = 3.", "True."],
          "Frame: “It is true because ___.”", "Use a mat.", "Circling false. Response: “Work it out first.”", tell="“Work it out. Then decide.”", tools=[PW("QR 2 and 60 dh", "QR 1 and 30 dh")]),
        N("In this problem Eman chooses 2 things.", "Add 2 prices; the total must be QR 6 or less.", ["Pick 2 tags.", "Add them.", "QR 6 or less? Circle them."],
          "Frame: “___ and ___ cost ___.”", "Try pairs with notes and coins.", "Choosing ball and cap (QR 6 and 30 dh). Response: “Is that more than QR 6?”",
          tell="“Add. Then check: is it QR 6 or less?”", reveals="Adds and checks a limit. Skip if overloaded.", tools=[C((3, 2), (50, 25, 5, 50))]),
        N("In this problem Mariam checks her money.", "Two steps: add the 2 prices, then compare with QR 10.", ["Dirhams: 75 + 75 = 150 = QR 1 and 50 dh.", "Riyals: 7 + 1 = 8. Add the QR 1: 9.", "Total QR 9 and 50 dh.", "Less than QR 10: yes."],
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

# ---------- qw3 (27 Nov): visual / concrete support card on every problem, warm-up guides, tools preloaded ----------
from lessons import _gd as _g0  # noqa: E402


def _S(c, v, s, *t, i=None):
    d = dict(concrete=c, visual=v, say=s, tools=list(t))
    if i: d["ideas"] = i
    return d


def _sup(L, sups):
    for sec, lst in sups.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            kw = getattr(p.get("guide"), "kw", None)
            if kw is not None:
                kw = dict(kw); kw.setdefault("tools", s["tools"])
                p["guide"] = _g0(**{**kw, "support": s})
            else:
                p["guide"] = p.get("guide", "") + _g0(support=s)


def _split(n, vals):
    out = []
    for v in vals:
        while n >= v: out.append(v); n -= v
    return out


def _cash(r, d):
    """the coins tool loaded with QR r (notes) and d dh (coins)"""
    return {"k": "coins", "bills": _split(r, (10, 5, 1)), "coins": _split(d, (50, 25, 10, 5, 1)), "total": False}


def _m(r1, d1, r2, d2):
    """support card for QR r1 and d1 dh + QR r2 and d2 dh"""
    ex = d1 + d2 >= 100
    return _S([f"Make QR {r1} and {d1} dh with notes and coins. Make QR {r2} and {d2} dh under it.",
               "Push the notes together. Count the riyals.", "Push the coins together. Count the dirhams."
               + (" 100 dh? Swap them for a QR 1 note." if ex else "")],
              ["Draw a part-whole model: 2 parts, 1 whole.", "Write the riyals in one row and the dirhams in another.", "Add each row."],
              "“Riyals add to riyals. Dirhams add to dirhams." + (" 100 dirhams make 1 riyal.”" if ex else "”"),
              _cash(r1 + r2, d1 + d2), {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [f"QR {r1} and {d1} dh", f"QR {r2} and {d2} dh"]})


def _count(r, coins):
    return _S(["Sort: notes in one pile, coins in another.", "Count the notes in riyals.", "Count the coins from the biggest: " + ", ".join(str(sum(coins[:i + 1])) for i in range(len(coins))) + "."],
              ["Draw the notes and coins in a row, biggest first.", "Write the running total under each coin."],
              "“Each coin has a value. We count the value, not the coins.”", {"k": "coins", "bills": [1] * r if r < 5 else [r], "coins": list(coins)})


_sup(L, {
    "prereq": [_count(0, (50, 25, 10)),
               _S(["Make 50 dh with 5 coins of 10 dh.", "Add 3 more coins of 10 dh. Count in 10s: 10, 20 ... 80."], ["Draw 5 tens and 3 tens on a number line in 10s.", "Jump +30 from 50 to 80."],
                  "“5 tens and 3 tens make 8 tens. 80 dh.”", {"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": "all", "jumps": [[50, 80, "+30"]]}),
               _S(["Put down 4 QR 1 notes. Add 3 more.", "Count on from 4: 5, 6, 7."], ["Draw 4 notes and 3 notes.", "Count them all."], "“4 riyals and 3 riyals make 7 riyals.”",
                  {"k": "coins", "bills": [1, 1, 1, 1, 1, 1, 1]})],
    "ido": [_m(2, 20, 2, 15), _m(2, 50, 7, 50)],
    "wedo": [_m(3, 12, 5, 20), _m(6, 30, 1, 41), _m(6, 55, 2, 25), _m(4, 50, 5, 75)],
    "youdo": [_count(2, (25, 25, 10, 5, 1)), _m(3, 20, 2, 40), _m(5, 10, 3, 45), _m(2, 50, 3, 40), _m(1, 50, 1, 50), _m(2, 60, 1, 30),
              _S(["Make each price with notes and coins.", "Pick 2 prices. Put them together.", "Is it QR 6 or less? Then she can buy them."],
                 ["Draw a bar of QR 6.", "Draw the 2 prices under it. Do they fit?"], "“She can buy them if the total is not more than QR 6.”",
                 {"k": "coins", "bills": [1, 1, 1], "coins": [50, 25, 5], "label": "Ball: QR 3 and 80 dh"}, {"k": "coins", "bills": [1], "coins": [25, 10], "label": "Book: QR 1 and 35 dh"}),
              _S(["Make QR 7 and 75 dh and QR 1 and 75 dh with notes and coins.", "Put them together. Swap 100 dh for QR 1: QR 9 and 50 dh.", "Put QR 10 beside it. Which is more?"],
                 ["Draw a bar of QR 10.", "Draw the total bar under it: QR 9 and 50 dh is shorter."], "“First find the total. Then compare it with QR 10.”",
                 _cash(8, 150), {"k": "barmodel", "mode": "compare", "bars": [{"label": "Money", "value": 1000}, {"label": "Food", "value": 950}], "diff": "?", "answer": 50, "unit": "dh"})],
    "exit": [_m(4, 25, 2, 30), _count(5, (50, 25, 10))],
})

L["warm4_guides"] = [
    _g0(intro="We add tens.", steps=["60 is 6 tens. 30 is 3 tens.", "6 tens + 3 tens = 9 tens.", "9 tens is 90."],
        point="We add tens like ones because each ten is one group of 10.", ell="Frame: “6 tens and 3 tens is ___ tens.”", tier2="Give 9 rods to count in 10s.",
        watch="Writing 9. Response: “9 tens. What is 9 tens?”", tools=[{"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": "all", "jumps": [[60, 90, "+30"]]}],
        support=_S(["Make 60 with 6 rods. Add 3 rods.", "Count in 10s: 10, 20 ... 90."], ["Draw 6 sticks and 3 sticks.", "Count the sticks in 10s."], "“6 tens and 3 tens make 9 tens.”",
                   {"k": "bundles", "tens": 9, "ones": 0})),
    _g0(intro="We compare 384 and 348.", steps=["Hundreds: 3 and 3, the same.", "Tens: 8 and 4.", "8 tens is more: 384 > 348."],
        point="We start with the biggest place, because 1 ten is more than 9 ones.", ell="Frame: “___ is greater than ___.”", tier2="Build both numbers with base 10.",
        watch="Choosing by the ones (4 > 8?). Response: “Hundreds first, then tens.”", tools=[{"k": "compare", "a": 384, "b": 348}],
        support=_S(["Build 384 and 348 with base 10.", "Match the flats. Then compare the rods."], ["Draw both on place value charts.", "Ring the tens: 8 and 4."],
                   "“Same hundreds. 8 tens is more than 4 tens.”", {"k": "pvchart", "digits": 384}, {"k": "pvchart", "digits": 348})),
    _g0(intro="We count coins.", steps=["Start with the biggest coin: 25.", "Count on 25: 50.", "Count on 10: 60."],
        point="We count the value of each coin, not how many coins.", ell="Frame: “There are ___ dirhams.”", tier2="Touch each coin and say the total so far.",
        watch="Writing 3 (counted coins). Response: “What is this coin worth?”", tools=[{"k": "coins", "coins": [25, 25, 10]}],
        support=_count(0, (25, 25, 10))),
    _g0(intro="We multiply by 10.", steps=["4 × 10 is 4 groups of 10.", "Count in 10s 4 times: 10, 20, 30, 40.", "Write 40."],
        point="4 groups of 10 make 4 tens, which is 40.", ell="Frame: “4 groups of 10 is ___.”", tier2="Count 4 rods in 10s.",
        watch="Writing 14. Response: “4 groups of 10. Count in 10s.”", tools=[{"k": "equalgroups", "groups": 4, "each": 10, "total": 40}],
        support=_S(["Put out 4 rods of 10 cubes.", "Count in 10s."], ["Draw 4 sticks of 10.", "Count 10, 20, 30, 40."], "“4 tens is 40.”", {"k": "bundles", "tens": 4, "ones": 0})),
]

# ---------- best tools (best-tools wave G2; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# Coins and notes first, then the bar model of the total, then counting on along a number line.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": "all", "jumps": [[60, 90, "+30"]]}, {"k": "bundles", "tens": 9, "ones": 0}, {"k": "base10", "a": 60, "b": 30, "op": "+"}],
        [{"k": "compare", "a": 384, "b": 348}, {"k": "pvchart", "digits": 384}, {"k": "numberline", "from": 300, "to": 400, "step": 100, "labels": "ends", "marks": [384, 348]}],
        [{"k": "coins", "coins": [25, 25, 10]}, {"k": "numberline", "from": 25, "to": 60, "step": 5, "labels": [25, 50, 60], "jumps": [[25, 50, "+25"], [50, 60, "+10"]]}],
        [{"k": "equalgroups", "groups": 4, "each": 10, "total": 40}, {"k": "bundles", "tens": 4, "ones": 0}, {"k": "array", "rows": 4, "cols": 10}],
    ],
    "prereq": [
        [{"k": "coins", "bills": [], "coins": [50, 25, 10]}, {"k": "numberline", "from": 50, "to": 85, "step": 5, "labels": [50, 75, 85], "jumps": [[50, 75, "+25"], [75, 85, "+10"]]}],
        [{"k": "coins", "bills": [], "coins": [50, 10, 10, 10]}, {"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": "all", "jumps": [[50, 80, "+30"]]}],
        [{"k": "coins", "bills": [1, 1, 1, 1, 1, 1, 1], "coins": []}, {"k": "numberline", "from": 0, "to": 7, "step": 1, "labels": [0, 1, 2, 3, 4, 5, 6, 7], "jumps": [[0, 1, "+1"], [1, 2, "+1"], [2, 3, "+1"], [3, 4, "+1"], [4, 5, "+1"], [5, 6, "+1"], [6, 7, "+1"]], "label": "riyals (QR)"}],
    ],
    "ido": [
        [{"k": "coins", "bills": [2, 2], "coins": [10, 10, 10, 5]}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": ["QR 2 and 20 dh", "QR 2 and 15 dh"], "unit": "QR"}, {"k": "numberline", "from": 0, "to": 35, "step": 5, "labels": [0, 10, 20, 30, 35], "jumps": [[0, 10, "+10"], [10, 20, "+10"], [20, 30, "+10"], [30, 35, "+5"]], "label": "dirhams"}],
        [{"k": "coins", "bills": [2, 7], "coins": [50, 50]}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": ["QR 2 and 50 dh", "QR 7 and 50 dh"]}, {"k": "numberline", "from": 0, "to": 100, "step": 5, "labels": [0, 50, 100], "jumps": [[0, 50, "+50"], [50, 100, "+50"]], "label": "dirhams"}],
    ],
    "wedo": [
        [{"k": "coins", "bills": [3, 5], "coins": [10, 1, 1, 10, 10]}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": ["QR 3 and 12 dh", "QR 5 and 20 dh"]}, {"k": "numberline", "from": 0, "to": 32, "step": 1, "labels": [0, 10, 11, 12, 22, 32], "jumps": [[0, 10, "+10"], [10, 11, "+1"], [11, 12, "+1"], [12, 22, "+10"], [22, 32, "+10"]], "label": "dirhams"}],
        [{"k": "coins", "bills": [5, 1, 1], "coins": [50, 10, 10, 1], "total": False}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": ["QR 6 and 30 dh", "QR 1 and 41 dh"], "unit": "QR"}, {"k": "numberline", "from": 0, "to": 71, "step": 1, "labels": [0, 50, 60, 70, 71], "jumps": [[0, 50, "+50"], [50, 60, "+10"], [60, 70, "+10"], [70, 71, "+1"]], "label": "dirhams"}],
        [{"k": "coins", "bills": [5, 1, 1, 1], "coins": [50, 25, 5], "total": False}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": ["QR 6 and 55 dh", "QR 2 and 25 dh"], "unit": "QR"}, {"k": "numberline", "from": 0, "to": 80, "step": 5, "labels": [0, 50, 75, 80], "jumps": [[0, 50, "+50"], [50, 75, "+25"], [75, 80, "+5"]], "label": "dirhams"}],
        [{"k": "coins", "bills": [4, 5], "coins": [50, 50, 25]}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": ["QR 4 and 50 dh", "QR 5 and 75 dh"]}, {"k": "numberline", "from": 0, "to": 125, "step": 5, "labels": [0, 50, 100, 125], "jumps": [[0, 50, "+50"], [50, 100, "+50"], [100, 125, "+25"]], "label": "dirhams"}],
    ],
    "youdo": [
        [{"k": "coins", "bills": [1, 1], "coins": [25, 25, 10, 5, 1]}, {"k": "numberline", "from": 0, "to": 66, "step": 1, "labels": [0, 25, 50, 60, 65, 66], "jumps": [[0, 25, "+25"], [25, 50, "+25"], [50, 60, "+10"], [60, 65, "+5"], [65, 66, "+1"]], "label": "dirhams"}],
        [{"k": "coins", "bills": [5], "coins": [50, 10], "total": False}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": ["QR 3 and 20 dh", "QR 2 and 40 dh"], "unit": "QR"}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": [0, 50, 60], "jumps": [[0, 50, "+50"], [50, 60, "+10"]], "label": "dirhams"}],
        [{"k": "coins", "bills": [5, 3], "coins": [10, 25, 10, 10]}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": ["QR 5 and 10 dh", "QR 3 and 45 dh"]}, {"k": "numberline", "from": 0, "to": 55, "step": 5, "labels": [0, 10, 35, 45, 55], "jumps": [[0, 10, "+10"], [10, 35, "+25"], [35, 45, "+10"], [45, 55, "+10"]], "label": "dirhams"}],
        [{"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": ["QR 2 and 50 dh", "QR 3 and 40 dh"], "unit": "QR"}, {"k": "coins", "bills": [5], "coins": [50, 25, 10, 5], "total": False}, {"k": "numberline", "from": 0, "to": 90, "step": 5, "labels": [0, 50, 75, 85, 90], "jumps": [[0, 50, "+50"], [50, 75, "+25"], [75, 85, "+10"], [85, 90, "+5"]], "label": "dirhams"}],
        [{"k": "coins", "bills": [1, 1], "coins": [50, 50]}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": ["QR 1 and 50 dh", "QR 1 and 50 dh"]}, {"k": "numberline", "from": 0, "to": 100, "step": 5, "labels": [0, 50, 100], "jumps": [[0, 50, "+50"], [50, 100, "+50"]], "label": "dirhams"}],
        [{"k": "coins", "bills": [1, 1, 1], "coins": [50, 25, 10, 5], "total": False}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": ["QR 2 and 60 dh", "QR 1 and 30 dh"], "unit": "QR"}, {"k": "numberline", "from": 0, "to": 90, "step": 5, "labels": [0, 50, 75, 85, 90], "jumps": [[0, 50, "+50"], [50, 75, "+25"], [75, 85, "+10"], [85, 90, "+5"]], "label": "dirhams"}],
        [{"k": "coins", "bills": [3, 2], "coins": [50, 25, 5, 50]}, {"k": "numberline", "from": 0, "to": 130, "step": 5, "labels": [0, 50, 75, 80, 130], "jumps": [[0, 50, "+50"], [50, 75, "+25"], [75, 80, "+5"], [80, 130, "+50"]], "label": "dirhams"}],
        [{"k": "coins", "bills": [7, 1], "coins": [50, 25, 50, 25]}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "Money", "value": 1000}, {"label": "Food", "value": 950}], "diff": "?", "answer": 50, "unit": "dh"}, {"k": "numberline", "from": 0, "to": 150, "step": 5, "labels": [0, 50, 75, 125, 150], "jumps": [[0, 50, "+50"], [50, 75, "+25"], [75, 125, "+50"], [125, 150, "+25"]], "label": "dirhams"}],
    ],
    "exit": [
        [{"k": "coins", "bills": [5, 1], "coins": [50, 5], "total": False}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": ["QR 4 and 25 dh", "QR 2 and 30 dh"]}, {"k": "numberline", "from": 0, "to": 55, "step": 5, "labels": [0, 50, 55], "jumps": [[0, 50, "+50"], [50, 55, "+5"]], "label": "dirhams"}],
        [{"k": "coins", "bills": [5], "coins": [50, 25, 10]}, {"k": "numberline", "from": 0, "to": 85, "step": 5, "labels": [0, 50, 75, 85], "jumps": [[0, 50, "+50"], [50, 75, "+25"], [75, 85, "+10"]], "label": "dirhams"}],
    ],
})
# the Visual / concrete support card's own tools: (concrete_tool, visual_tool) per problem
set_support_tools(L, {
    "warm": [
        ([{"k": "base10", "a": 60, "b": 30, "op": "+"}, {"k": "pvchart", "digits": 60}], {"k": "bundles", "tens": 9, "ones": 0}),
        ([{"k": "base10", "a": 384, "op": "show"}, {"k": "pvchart", "digits": 384}], {"k": "pvchart", "digits": 384}),
        ({"k": "coins", "coins": [25, 25, 10]}, {"k": "numberline", "from": 25, "to": 60, "step": 5, "labels": [25, 50, 60], "jumps": [[25, 50, "+25"], [50, 60, "+10"]]}),
        ([{"k": "base10", "a": 40, "op": "show"}, {"k": "pvchart", "digits": 40}], {"k": "bundles", "tens": 4, "ones": 0}),
    ],
    "prereq": [
        ({"k": "coins", "bills": [], "coins": [50, 25, 10]}, {"k": "numberline", "from": 50, "to": 85, "step": 5, "labels": [50, 75, 85], "jumps": [[50, 75, "+25"], [75, 85, "+10"]]}),
        ({"k": "coins", "bills": [], "coins": [50, 10, 10, 10]}, {"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": "all", "jumps": [[50, 80, "+30"]]}),
        ({"k": "coins", "bills": [1, 1, 1, 1, 1, 1, 1], "coins": []}, {"k": "numberline", "from": 0, "to": 7, "step": 1, "labels": [0, 1, 2, 3, 4, 5, 6, 7], "jumps": [[0, 1, "+1"], [1, 2, "+1"], [2, 3, "+1"], [3, 4, "+1"], [4, 5, "+1"], [5, 6, "+1"], [6, 7, "+1"]], "label": "riyals (QR)"}),
    ],
    "ido": [
        ({"k": "coins", "bills": [2, 2], "coins": [10, 10, 10, 5]}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": ["QR 2 and 20 dh", "QR 2 and 15 dh"]}),
        ({"k": "coins", "bills": [2, 7], "coins": [50, 50]}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": ["QR 2 and 50 dh", "QR 7 and 50 dh"]}),
    ],
    "wedo": [
        ({"k": "coins", "bills": [3, 5], "coins": [10, 1, 1, 10, 10]}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": ["QR 3 and 12 dh", "QR 5 and 20 dh"]}),
        ({"k": "coins", "bills": [5, 1, 1], "coins": [50, 10, 10, 1], "total": False}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": ["QR 6 and 30 dh", "QR 1 and 41 dh"]}),
        ({"k": "coins", "bills": [5, 1, 1, 1], "coins": [50, 25, 5], "total": False}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": ["QR 6 and 55 dh", "QR 2 and 25 dh"]}),
        ({"k": "coins", "bills": [4, 5], "coins": [50, 50, 25]}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": ["QR 4 and 50 dh", "QR 5 and 75 dh"]}),
    ],
    "youdo": [
        ({"k": "coins", "bills": [1, 1], "coins": [25, 25, 10, 5, 1]}, {"k": "numberline", "from": 0, "to": 66, "step": 1, "labels": [0, 25, 50, 60, 65, 66], "jumps": [[0, 25, "+25"], [25, 50, "+25"], [50, 60, "+10"], [60, 65, "+5"], [65, 66, "+1"]], "label": "dirhams"}),
        ({"k": "coins", "bills": [5], "coins": [50, 10], "total": False}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": ["QR 3 and 20 dh", "QR 2 and 40 dh"]}),
        ({"k": "coins", "bills": [5, 3], "coins": [10, 25, 10, 10]}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": ["QR 5 and 10 dh", "QR 3 and 45 dh"]}),
        ({"k": "coins", "bills": [5], "coins": [50, 25, 10, 5], "total": False}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": ["QR 2 and 50 dh", "QR 3 and 40 dh"]}),
        ({"k": "coins", "bills": [1, 1], "coins": [50, 50]}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": ["QR 1 and 50 dh", "QR 1 and 50 dh"]}),
        ({"k": "coins", "bills": [1, 1, 1], "coins": [50, 25, 10, 5], "total": False}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": ["QR 2 and 60 dh", "QR 1 and 30 dh"]}),
        ({"k": "coins", "bills": [3, 2], "coins": [50, 25, 5, 50]}, {"k": "numberline", "from": 0, "to": 130, "step": 5, "labels": [0, 50, 75, 80, 130], "jumps": [[0, 50, "+50"], [50, 75, "+25"], [75, 80, "+5"], [80, 130, "+50"]], "label": "dirhams"}),
        ({"k": "coins", "bills": [7, 1], "coins": [50, 25, 50, 25]}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "Money", "value": 1000}, {"label": "Food", "value": 950}], "diff": "?", "answer": 50, "unit": "dh"}),
    ],
    "exit": [
        ({"k": "coins", "bills": [5, 1], "coins": [50, 5], "total": False}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": ["QR 4 and 25 dh", "QR 2 and 30 dh"]}),
        ({"k": "coins", "bills": [5], "coins": [50, 25, 10]}, {"k": "numberline", "from": 0, "to": 85, "step": 5, "labels": [0, 50, 75, 85], "jumps": [[0, 50, "+50"], [50, 75, "+25"], [75, 85, "+10"]], "label": "dirhams"}),
    ],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 60 + 30 with your number cards.', choices=[80, 90, 100], answer=90, correct_when='Shows 90 (the number cards): 90', tool={'k': 'numberline', 'from': 0, 'to': 100, 'step': 10, 'labels': 'all', 'jumps': [[60, 90, '+30']]}),
        dict(mode='hold_up', card='word', prompt='Show the sign: greater than, less than or equal to.', choices=['<', '=', '>'], answer='>', correct_when='Shows > (greater than): >', tool={'k': 'compare', 'a': 384, 'b': 348}),
        dict(mode='tap', card='word', prompt='Point to how much money.', choices=['50 dh', '60 dh', '70 dh'], answer='60 dh', correct_when='Points to or taps 60 dh: 60 dh', tool={'k': 'coins', 'coins': [25, 25, 10]}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 4 × 10 with your number cards.', choices=[30, 40, 50], answer=40, correct_when='Shows 40 (the number cards): 40', tool={'k': 'equalgroups', 'groups': 4, 'each': 10, 'total': 40}),
    ],
    "prereq": [
        dict(mode='tap', card='word', prompt='Point to how much money.', choices=['75 dh', '85 dh', '95 dh'], answer='85 dh', correct_when='Points to or taps 85 dh: 85 dh', tool={'k': 'coins', 'bills': [], 'coins': [50, 25, 10]}),
        dict(mode='tap', card='word', prompt='Point to the right amount.', choices=['70 dh', '80 dh', '90 dh'], answer='80 dh', correct_when='Points to or taps 80 dh: 80 dh', tool={'k': 'coins', 'bills': [], 'coins': [50, 10, 10, 10]}),
        dict(mode='tap', card='word', prompt='Point to the right amount.', choices=['QR 6', 'QR 7', 'QR 8'], answer='QR 7', correct_when='Points to or taps QR 7: QR 7', tool={'k': 'coins', 'bills': [1, 1, 1, 1, 1, 1, 1], 'coins': []}),
    ],
    "ido": [
        dict(mode='tap', card='word', prompt='Point to how much money.', choices=['QR 4 and 25 dh', 'QR 4 and 35 dh', 'QR 4 and 45 dh'], answer='QR 4 and 35 dh', correct_when='Points to or taps QR 4 and 35 dh: QR 4 and 35 dh', tool={'k': 'coins', 'bills': [2, 2], 'coins': [10, 10, 10, 5]}),
        dict(mode='tap', card='word', prompt='Point to the right amount.', choices=['QR 9', 'QR 10', 'QR 11'], answer='QR 10', correct_when='Points to or taps QR 10: QR 10 and 0 dh (QR 10)', tool={'k': 'coins', 'bills': [2, 7], 'coins': [50, 50]}),
    ],
    "wedo": [
        dict(mode='tap', card='word', prompt='Point to the right amount.', choices=['QR 8 and 22 dh', 'QR 8 and 32 dh', 'QR 8 and 42 dh'], answer='QR 8 and 32 dh', correct_when='Points to or taps QR 8 and 32 dh: QR 8 and 32 dh', tool={'k': 'coins', 'bills': [3, 5], 'coins': [10, 1, 1, 10, 10]}),
        dict(mode='tap', card='word', prompt='Point to the right amount.', choices=['QR 7 and 61 dh', 'QR 7 and 71 dh', 'QR 7 and 81 dh'], answer='QR 7 and 71 dh', correct_when='Points to or taps QR 7 and 71 dh: QR 7 and 71 dh', tool={'k': 'coins', 'bills': [5, 1, 1], 'coins': [50, 10, 10, 1], 'total': False}),
        dict(mode='tap', card='word', prompt='Point to how much money.', choices=['QR 8 and 70 dh', 'QR 8 and 80 dh', 'QR 8 and 90 dh'], answer='QR 8 and 80 dh', correct_when='Points to or taps QR 8 and 80 dh: QR 8 and 80 dh', tool={'k': 'coins', 'bills': [5, 1, 1, 1], 'coins': [50, 25, 5], 'total': False}),
        dict(mode='tap', card='word', prompt='Point to the right amount.', choices=['QR 10 and 15 dh', 'QR 10 and 25 dh', 'QR 10 and 35 dh'], answer='QR 10 and 25 dh', correct_when='Points to or taps QR 10 and 25 dh: QR 10 and 25 dh', tool={'k': 'coins', 'bills': [4, 5], 'coins': [50, 50, 25]}),
    ],
    "youdo": [
        dict(mode='tap', card='word', prompt='Point to how much money.', choices=['QR 2 and 56 dh', 'QR 2 and 66 dh', 'QR 2 and 76 dh'], answer='QR 2 and 66 dh', correct_when='Points to or taps QR 2 and 66 dh: QR 2 and 66 dh', tool={'k': 'coins', 'bills': [1, 1], 'coins': [25, 25, 10, 5, 1]}),
        dict(mode='tap', card='word', prompt='Point to how much money.', choices=['QR 5 and 50 dh', 'QR 5 and 60 dh', 'QR 5 and 70 dh'], answer='QR 5 and 60 dh', correct_when='Points to or taps QR 5 and 60 dh: QR 5 and 60 dh', tool={'k': 'coins', 'bills': [5], 'coins': [50, 10], 'total': False}),
        dict(mode='tap', card='word', prompt='Point to the right amount.', choices=['QR 8 and 45 dh', 'QR 8 and 55 dh', 'QR 8 and 65 dh'], answer='QR 8 and 55 dh', correct_when='Points to or taps QR 8 and 55 dh: QR 8 and 55 dh', tool={'k': 'coins', 'bills': [5, 3], 'coins': [10, 25, 10, 10]}),
        dict(mode='tap', card='word', prompt='Point to how much money.', choices=['QR 5 and 89 dh', 'QR 5 and 90 dh', 'QR 5 and 91 dh'], answer='QR 5 and 90 dh', correct_when='Points to or taps QR 5 and 90 dh: QR 5 and 90 dh', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': '?', 'parts': ['QR 2 and 50 dh', 'QR 3 and 40 dh'], 'unit': 'QR'}),
        dict(mode='tap', card='word', prompt='Point to how much money.', choices=['QR 2', 'QR 3', 'QR 4'], answer='QR 3', correct_when='Points to or taps QR 3: QR 3', tool={'k': 'coins', 'bills': [1, 1], 'coins': [50, 50]}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='true', correct_when='Shows true: True. QR 3 and 90 dh.', tool={'k': 'coins', 'bills': [1, 1, 1], 'coins': [50, 25, 10, 5], 'total': False}),
        dict(mode='point', prompt='Point to 2 things she can buy.', correct_when='Points to Any 2 except the ball and the cap (QR 6 and 30 dh is too much).', tool={'k': 'coins', 'bills': [3, 2], 'coins': [50, 25, 5, 50]}),
        dict(mode='tap', card='word', prompt='Point to the right amount.', choices=['QR 9 and 40 dh', 'QR 9 and 50 dh', 'QR 9 and 60 dh'], answer='QR 9 and 50 dh', correct_when='Points to or taps QR 9 and 50 dh: QR 9 and 50 dh. Yes, it is less than QR 10.', tool={'k': 'coins', 'bills': [7, 1], 'coins': [50, 25, 50, 25]}),
    ],
    "exit": [
        dict(mode='tap', card='word', prompt='Point to the right amount.', choices=['QR 6 and 45 dh', 'QR 6 and 55 dh', 'QR 6 and 65 dh'], answer='QR 6 and 55 dh', correct_when='Points to or taps QR 6 and 55 dh: QR 6 and 55 dh', tool={'k': 'coins', 'bills': [5, 1], 'coins': [50, 5], 'total': False}),
        dict(mode='tap', card='word', prompt='Point to how much money.', choices=['QR 5 and 75 dh', 'QR 5 and 85 dh', 'QR 5 and 95 dh'], answer='QR 5 and 85 dh', correct_when='Points to or taps QR 5 and 85 dh: QR 5 and 85 dh', tool={'k': 'coins', 'bills': [5], 'coins': [50, 25, 10]}),
    ],
})
