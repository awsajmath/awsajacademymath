"""Grade 1 · Count money - pounds and pence, taught as riyals and dirhams.
Sources: WRM Y2 Spring Block 1 (Money) Step 3 teaching slides and its Guide D teaching guide (Curriculum Hub).
A mixed set is hard to count jumbled, so sort it first: riyal notes together, dirham coins together; count the riyals,
then the dirhams, and write "QR 6 and 80 dh" (no exchange of 100 dh for QR 1 yet, no decimal point). Plain notes and
coins (lessons coins and notes), no real designs. CCSS test type (gaps_by_lesson.md, MD test Q9, 2.MD.C.8): total a
written list of notes and coins, answer "QR 2 and 66 dh". Test formats: 4-option multiple choice, true or false with
"Explain", a missing note, a 2-step word problem with a working grid. Year build yb41 (24 Nov)."""
from defs._yb41 import (N, attach, finish_warm, guide, gd, finish, big, fr, choices, TF, wq, Wm, calc, named_rows)  # noqa: F401
from defs._k_w09 import trk
from defs.g1_count_money_pence import C

QD = "QR {B} and {B} dh"

WARM4 = [
    calc("16 − 8 =", "8", "Subtract within 20", "fluency"),
    Wm(wq("How much money?", C(10, 10, 5)) + big("{B} dh"), "25 dh", "How much money? 10 dh, 10 dh, 5 dh", "Money", "last week"),
    Wm(wq("Count in 5s.", trk([35, 40, 45, None, None], cell=64, h=60, fs=30)), "50, 55", "Count in 5s: 35, 40, 45, ___, ___", "Count in 5s", "last month"),
    calc("3 + 7 =", "10", "Number bonds", "last term"),
]

L = dict(
    id="G1_Count_money_pounds_and_pence", warm_h=30, check_h=46,
    tools=["coins", "partwhole", "numbertrack", "hundred"],
    grade="Grade 1",
    title="Count money - riyals and dirhams",
    slug="g1-count-money-pounds-and-pence",  # old title "Count money - pounds and pence": the slug keeps the live URL
    ican="I can count riyals and dirhams and write QR ___ and ___ dh.",
    ccss="2.MD.C.8",
    wrm="WRM Year 2 · Spring Block 1 · Step 3",
    prereq=[
        dict(q=wq("How much money?", C(25, 10, 5, 1, per=4)) + big("{B} dh"), a="41 dh", slide="How much money? 25 dh, 10 dh, 5 dh, 1 dh"),
        dict(q=wq("How much money?", C(1000, 500, 100, per=2)) + big("QR {B}"), a="QR 16", slide="How much money? QR 10, QR 5, QR 1"),
        dict(q=wq("Circle the riyals.", C(500, 5, per=2)) + choices(["QR 5", "5 dh"]), a="QR 5", slide="Which is riyals: QR 5 or 5 dh?"),
    ],
    intro=dict(
        vocab=[("riyals (QR)", "the notes"), ("dirhams (dh)", "the coins"), ("altogether", "all of it together")],
        svg=C(500, 100, 50, 25, 5, per=5),
        rule="Sort first: riyals together, dirhams together. Count the riyals. Then count the dirhams.",
        stem="There is QR ___ and ___ dh altogether.",
    ),
    ido=[
        dict(prompt="How much money?", svg=C(10, 500, 1, 100, 10), work=fr(QD), a="QR 6 and 21 dh",
             notes="Sort it. Riyals: QR 5 and QR 1 make QR 6. Dirhams: 10, 20, 21. QR 6 and 21 dh."),
        dict(prompt="How much money? Sort it first.", svg=C(50, 100, 5, 500, 25), work=fr(QD), a="QR 6 and 80 dh",
             notes="Riyals part: QR 5, QR 6. Dirhams part: 50, 75, 80. The whole: QR 6 and 80 dh."),
    ],
    wedo=[
        dict(prompt="How much money?", svg=C(1000, 50, 100, 25), work=fr(QD), a="QR 11 and 75 dh",
             notes="Riyals: 10, 11. Dirhams: 50, 75. QR 11 and 75 dh."),
        dict(prompt="How much money? QR 10, QR 5, 25 dh, 10 dh, 1 dh", work=fr(QD), a="QR 15 and 36 dh",
             notes="No picture: find the riyals (QR 10, QR 5) and the dirhams (25, 10, 1). QR 15 and 36 dh."),
        dict(prompt="Find the missing note.", work=fr("QR 10 + QR {B} + 50 dh = QR 15 and 50 dh"), a="QR 5",
             notes="The riyals make QR 15. QR 10 and QR 5 make 15. The missing note is QR 5."),
        dict(prompt="Tiny says: “QR 5 and 10 dh is 15 dh.” True or false? Explain.", svg=C(500, 10, per=2),
             work=TF + fr("I know because ___."), a="False. Riyals and dirhams are not the same. It is QR 5 and 10 dh.",
             notes="QR 5 is 5 riyals, a note. 10 dh is a coin. We cannot add 5 and 10 into one number."),
    ],
    youdo=[
        dict(stars=1, prompt="How much money?", svg=C(500, 100, 10, 5), work=fr(QD), a="QR 6 and 15 dh"),
        dict(stars=1, prompt="How much money?", svg=C(1000, 1000, 50, 1), work=fr(QD), a="QR 20 and 51 dh"),
        dict(stars=1, prompt="Circle the amount.", svg=C(500, 25, 25), work=choices(["QR 5 and 50 dh", "QR 55", "55 dh", "QR 5 and 25 dh"]), a="QR 5 and 50 dh"),
        dict(stars=2, prompt="How much money? Sort it first.", svg=C(10, 500, 25, 100, 100, 5), work=fr(QD), a="QR 7 and 40 dh"),
        dict(stars=2, prompt="Find the total. QR 1, QR 1, 25 dh, 25 dh, 10 dh, 5 dh, 1 dh", work=fr(QD), a="QR 2 and 66 dh"),
        dict(stars=2, prompt="Find the missing note.", work=fr("QR 10 + QR {B} + 25 dh = QR 11 and 25 dh"), a="QR 1"),
        dict(stars=3, prompt="Who has more money? Explain.", svg=named_rows([("Huda", C(500, 50)), ("Ali", C(100, 100, 100, 50, 25))], fs=30, lw=90, gap=24),
             work=choices(["Huda", "Ali"]) + fr("I know because ___."), a="Huda: QR 5 and 50 dh. Ali has QR 3 and 75 dh. Huda has more riyals."),
        dict(stars=3, prompt="Ahmed has QR 5 and 20 dh. He gets QR 1 and 30 dh more. How much money does he have now?",
             multistep=True, work=True, a="QR 6 and 50 dh"),
    ],
    exit=[
        dict(wide=True, prompt="How much money?", svg=C(500, 25, 100, 100, 10, 1, per=6), work=fr(QD), a="QR 7 and 36 dh"),
        dict(wide=True, prompt="Find the missing note.", work=fr("QR 10 + QR {B} + QR 1 + 50 dh = QR 16 and 50 dh"), a="QR 5"),
    ],
)
L["student_intro"] = "In this lesson we will count riyals and dirhams. We sort the money first."
finish_warm(L, WARM4, "Give plain coins for box 2, a hundred square for box 3 and a ten frame with counters for box 4.")

L["guide_src"] = "Guide D · WRM Y2 · Spring · Block 1 · Step 3 · Count money (pounds and pence, taught in riyals and dirhams)"
L["guide_url"] = "https://drive.google.com/file/d/1HcQDGobDeTE5eCnY4INWZDFegS5HrJyi/view"
L["guide"] = guide(
    one="A mixed amount is counted by sorting the riyals together and the dirhams together, counting the riyals, then the dirhams: “There is QR ___ and ___ dh altogether.”",
    dnm="riyals and dirhams are 2 parts: never add them into one number (QR 5 and 10 dh is not 15).",
    model="Sort real notes and coins into 2 trays (riyals, dirhams), then a part-whole: riyals part, dirhams part.",
    avoid="Exchanging 100 dh for QR 1 (later step); decimal points such as QR 1.50 (Grade 3).",
    strands=["subtract within 20 (fluency)", "money (last week)", "count in 5s (last month)", "number bonds (last term)"],
    checks=["41 dh in coins.", "QR 16 in notes.", "QR 5 is riyals; 5 dh is dirhams."],
    gate="if counting dirhams only and riyals only is not secure, stop: secure each one alone before mixing them.",
    vocab=[("riyals (QR)", "the notes"), ("dirhams (dh)", "the coins"), ("altogether", "all of it together")],
    words=["“Which are riyals? Which are dirhams?”", "“Sort them first.”", "“Count the riyals. Now count the dirhams.”", "“Say QR ___ and ___ dh.”"],
    routine="Sort, count the riyals, count the dirhams, write QR ___ and ___ dh.",
    route=["Count dirhams only, then riyals only.", "Show a jumbled set: hard to count.", "Sort: riyals together, dirhams together.",
           "Count riyals, then dirhams; say the stem.", "Part-whole: riyals part, dirhams part.", "Written lists and a missing note."],
    ido_watch=["<b>Writes 27 (adds QR 6 and 21 dh):</b> “Riyals and dirhams are different. Sort them.”", "<b>Counts a note as dirhams:</b> “Is it a note or a coin?”"],
    talk="Partner A mixes up notes and coins. Partner B sorts them and says the amount. Swap.",
    wedo_watch=["<b>Agrees with Tiny (15 dh):</b> “Is QR 5 a coin? Can we add them?”", "<b>Missing note: writes QR 15:</b> “QR 10 and what make QR 15?”"],
    stuck="Give 2 trays labeled QR and dh. Sort first, then count each tray.",
    indep="Check every student's first ★ problem within 2 minutes. Keep sorting trays, notes and coins on the tables. Read each question aloud.",
    skip="Protect: sort, then count riyals and dirhams. Leave the compare and the 2-step problem until sorting is secure.",
    exits=["QR 7 and 36 dh: sorts, counts riyals then dirhams.", "QR 5: part-whole reasoning on the riyals."],
    show="Show QR 5, 10 dh. “Tiny says 15 dh. Is Tiny right?” (No: QR 5 and 10 dh.)",
    stems="“The riyals are QR ___.” “The dirhams are ___ dh.” “There is QR ___ and ___ dh altogether.”",
    support="Plain notes and coins, sorting trays labeled QR and dh, a part-whole mat, number tracks.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: riyals, dirhams, altogether.",
                      point="Riyals and dirhams are different units, so we count them in 2 parts and write both.",
                      ell="Hold up a note: “riyals”. Hold up a coin: “dirhams”. Students echo and point. Say “altogether” with a sweep of the hand.",
                      student="“There is QR 6 and 80 dh altogether.” Rehearse: choral, partner, on your own.",
                      tier2="Sort real notes and coins into 2 trays first. Count one tray at a time.",
                      watch="Students who add riyals and dirhams together. Response: “Sort them. Are they the same?”")

CO = lambda bills=(), coins=(): {"k": "coins", "bills": list(bills), "coins": list(coins)}
PW = lambda whole, a, b: {"k": "partwhole", "whole": whole, "parts": [a, b]}
attach(L, {
    "prereq": [
        N("In this problem we count dirhams.", "Most first: 25, 35, 40, 41.", ["Start at 25.", "35, 40, 41.", "41 dh."], "Frame: “The total is 41 dh.”",
          "Move coins into order.", "Writing 4. Response: “Count the value.”", tools=[CO((), (25, 10, 5, 1))]),
        N("In this problem we count riyals.", "Most first: 10, 15, 16.", ["Start at 10.", "15, 16.", "QR 16."], "Frame: “The total is QR 16.”",
          "Point to each note.", "Writing 16 dh. Response: “Notes are riyals.”", tools=[CO((10, 5, 1))]),
        N("In this problem we find the riyals.", "Riyals are the notes; dirhams are the coins.", ["Find the note.", "Circle QR 5."], "Frame: “The note is riyals.”",
          "Sort a pile into notes and coins.", "Circling 5 dh. Response: “Is it a note or a coin?”",
          stuck="Gate: if counting each one alone is not secure, practice that first.", tools=[CO((5,), (5,))]),
    ],
    "ido": [
        N("In this problem the money is mixed up.", "Sort first, because riyals and dirhams are different.", ["Riyals: QR 5, QR 1: QR 6.", "Dirhams: 10, 20, 21.", "QR 6 and 21 dh."],
          "Point: note, coin, note, coin.", "Move notes to one tray, coins to another.", "Writing 27. Response: “Can we add riyals and dirhams?”",
          say="“Sort them first. Count the riyals. Now count the dirhams.”", student="“There is QR 6 and 21 dh altogether.”", tools=[CO((5, 1), (10, 10, 1))]),
        N("In this problem we use 2 parts.", "Riyals part QR 6, dirhams part 80 dh, the whole is QR 6 and 80 dh.", ["Riyals: QR 6.", "Dirhams: 50, 75, 80.", "QR 6 and 80 dh."],
          "Frame: “The riyals are ___. The dirhams are ___.”", "Use a part-whole mat.", "Forgetting the riyals. Response: “What is in the other part?”",
          student="“There is QR 6 and 80 dh altogether.”", tools=[PW("QR 6 and 80 dh", "QR 6", "80 dh")]),
    ],
    "wedo": [
        N("In this problem we sort and count.", "Riyals 11, dirhams 75.", ["Riyals: 10, 11.", "Dirhams: 50, 75.", "QR 11 and 75 dh."], "Partner says the stem.",
          "Sort into 2 trays.", "Writing 86. Response: “Sort first.”", tools=[CO((10, 1), (50, 25))]),
        N("In this problem the money is written.", "Find the QR words first, then the dh words.", ["Riyals: QR 10, QR 5: QR 15.", "Dirhams: 25, 35, 36.", "QR 15 and 36 dh."],
          "Read the list; point to each QR.", "Lay real money for the list.", "Writing 51. Response: “Which are riyals?”", reveals="Reads a written list (test format).",
          tools=[CO((10, 5), (25, 10, 1))]),
        N("In this problem a note is missing.", "The riyals make QR 15; QR 10 and QR 5 make 15.", ["Look at the riyals: QR 15.", "10 + ? = 15.", "QR 5."],
          "Frame: “The missing note is ___.”", "Use a part-whole: 15 is the whole, 10 is a part.", "Writing QR 15. Response: “What goes with 10 to make 15?”",
          tools=[PW("QR 15", "QR 10", "?")]),
        N("In this problem we check Tiny.", "QR 5 and 10 dh are different units, so it is not 15 dh.", ["QR 5 is a note.", "10 dh is a coin.", "False."],
          "Frame: “It is false because ___.”", "Hold a note in one hand, a coin in the other.", "Saying true. Response: “Is QR 5 the same as 5 dh?”", tools=[CO((5,), (10,))]),
    ],
    "youdo": [
        N("In this problem we sort and count.", "Riyals QR 6, dirhams 15.", ["Riyals: 5, 6.", "Dirhams: 10, 15.", "QR 6 and 15 dh."], "Frame: “QR 6 and 15 dh.”",
          "Sort into 2 trays.", "Writing 21. Response: “Sort first.”", tell="“Count the notes. Then count the coins.”", tools=[CO((5, 1), (10, 5))]),
        N("In this problem we sort and count.", "Riyals 20, dirhams 51.", ["Riyals: 10, 20.", "Dirhams: 50, 51.", "QR 20 and 51 dh."], "Frame: “QR 20 and 51 dh.”",
          "Sort into 2 trays.", "Writing 71. Response: “Riyals and dirhams are different.”", tell="“Write both parts.”", tools=[CO((10, 10), (50, 1))]),
        N("In this problem we choose the amount.", "QR 5 note and 2 coins of 25 dh: QR 5 and 50 dh.", ["Riyals: QR 5.", "Dirhams: 25, 50.", "Circle QR 5 and 50 dh."],
          "Read each choice aloud.", "Count with real money.", "Circling 55 dh. Response: “Is the note dirhams?”", tell="“Count first. Then circle.”", tools=[CO((5,), (25, 25))]),
        N("In this problem the money is mixed up.", "Sort: riyals 5, 1, 1; dirhams 25, 10, 5.", ["Riyals: QR 7.", "Dirhams: 25, 35, 40.", "QR 7 and 40 dh."],
          "Frame: “The riyals are ___.”", "Cross out each one as you count.", "Missing a QR 1. Response: “Cross out as you count.”", tell="“Sort first. Cross out as you count.”",
          tools=[CO((5, 1, 1), (25, 10, 5))]),
        N("In this problem the money is written.", "Riyals: QR 1, QR 1. Dirhams: 25, 50, 60, 65, 66.", ["Riyals: QR 2.", "Dirhams: 66.", "QR 2 and 66 dh."], "Read the list aloud.",
          "Tick each one.", "Writing 68. Response: “Which are riyals?”", tell="“Find QR first. Then dh.”", tools=[CO((1, 1), (25, 25, 10, 5, 1))]),
        N("In this problem a note is missing.", "The riyals make QR 11; QR 10 and QR 1 make 11.", ["Riyals: QR 11.", "10 + ? = 11.", "QR 1."], "Frame: “The missing note is ___.”",
          "Use a part-whole.", "Writing QR 11. Response: “What goes with 10 to make 11?”", tell="“Look at the riyals only.”", tools=[PW("QR 11", "QR 10", "?")]),
        N("In this problem we compare 2 amounts.", "Huda QR 5 and 50 dh; Ali QR 3 and 75 dh. Compare the riyals first: 5 is more than 3.", ["Huda: QR 5 and 50 dh.", "Ali: QR 3 and 75 dh.", "Huda."],
          "Frame: “Huda has more because ___.”", "Count each row with real money.", "Choosing Ali (more pieces). Response: “Compare the riyals.”",
          tell="“Count each person. Compare the riyals first.”", reveals="Compares mixed amounts. Skip if overloaded.", tools=[CO((5,), (50,)), CO((1, 1, 1), (50, 25))]),
        N("In this problem Ahmed gets more money.", "Add the riyals, then the dirhams: QR 6 and 50 dh.", ["Riyals: 5 + 1 = 6.", "Dirhams: 20 + 30 = 50.", "QR 6 and 50 dh."],
          "Frame: “He has ___. He gets ___.”", "Lay both amounts in 2 trays.", "Writing 56. Response: “Add riyals to riyals.”",
          tell="“Step 1: add the riyals. Step 2: add the dirhams.”", reveals="Adds in 2 parts. Skip if overloaded.", tools=[CO((5, 1), (10, 10, 25, 5))]),
    ],
    "exit": [
        N("In this problem we sort and count.", "Riyals 5, 6, 7; dirhams 25, 35, 36: QR 7 and 36 dh.", ["Riyals: QR 7.", "Dirhams: 36."], "Read the question aloud.", "Read aloud; no prompting.",
          "Writing 43. Note it.", reveals="Sorts, counts riyals then dirhams."),
        N("In this problem a note is missing.", "The riyals make QR 16: 10 + 1 + 5.", ["Riyals: 16.", "10 + 1 + ? = 16.", "QR 5."], "Read the sentence aloud.", "Read aloud.",
          "Writing QR 16. Note it for tomorrow.", reveals="Part-whole reasoning on the riyals."),
    ],
})
finish(L)

# ---- 26 Nov: visual / concrete support card on every problem, warm-up guides, tools pre-loaded (def-only) ----
from lessons import _gd  # noqa: E402


def S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def add_support(L, sups):
    """rebuild each remembered note (defs._yb18.G) with its support card; give tools to notes that had none."""
    for sec, lst in sups.items():
        assert len(lst) == len(L[sec]), (sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            kw = dict(p["guide"].kw)
            kw["support"] = s
            if not kw.get("tools"): kw["tools"] = s["tools"]
            p["guide"] = gd(**kw)


TRAY = "Sort into 2 trays: QR notes in one, dh coins in the other."
TW = "Draw 2 boxes: QR and dh. Draw each piece in its box."
add_support(L, {
    "prereq": [
        S(["Put the coins in a line, the most first.", "Count on: 25, 35, 40, 41."], ["Draw jumps 25, 10, 5, 1 on a number line."], "“Start with 25. 41 dh.”",
          [CO((), (25, 10, 5, 1)), {"k": "numberline", "from": 0, "to": 45, "step": 5, "jumps": [[0, 25, "+25"], [25, 35, "+10"], [35, 40, "+5"], [40, 41, "+1"]]}]),
        S(["Put the notes in a line, the most first.", "Count on: 10, 15, 16."], ["Draw jumps 10, 5, 1."], "“QR 16.”", [CO((10, 5, 1))]),
        S(["Put a pile of notes and coins on the table.", "Move the notes to one side.", "Notes are riyals."], ["Draw a rectangle (note) and a circle (coin).", "Label QR and dh."],
          "“The note is riyals. The coin is dirhams.”", [CO((5,), (5,))]),
    ],
    "ido": [
        S([TRAY, "Count the QR tray: 5, 6.", "Count the dh tray: 10, 20, 21."], [TW, "Write QR 6 and 21 dh."], "“2 kinds of money, 2 parts. QR 6 and 21 dh.”",
          [CO((5, 1), (10, 10, 1)), PW("QR 6 and 21 dh", "QR 6", "21 dh")]),
        S([TRAY, "Count the QR tray: 5, 6.", "Count the dh tray: 50, 75, 80."], ["Draw a part-whole model.", "Write QR 6 in one part and 80 dh in the other."], "“The riyals part and the dirhams part make the whole.”",
          [CO((5, 1), (50, 25, 5)), PW("QR 6 and 80 dh", "QR 6", "80 dh")]),
    ],
    "wedo": [
        S([TRAY, "QR tray: 10, 11.", "dh tray: 50, 75."], [TW], "“QR 11 and 75 dh.”", [CO((10, 1), (50, 25)), PW("QR 11 and 75 dh", "QR 11", "75 dh")]),
        S(["Lay out real money for the list.", TRAY, "Count each tray."], ["Underline QR words. Circle dh words.", "Count each kind."], "“QR 15 and 36 dh.”", [CO((10, 5), (25, 10, 1))]),
        S(["Put QR 10 on a part-whole mat.", "Add QR 1 notes until the notes make QR 15.", "5 notes of QR 1: one QR 5 note."], ["Draw a bar of 15 with a part of 10.", "The other part is 5."],
          "“10 and 5 make 15. The missing note is QR 5.”", [PW(15, 10, "?"), {"k": "barmodel", "mode": "partwhole", "whole": 15, "parts": [10, "?"], "unit": "riyals", "answer": 5}]),
        S(["Hold a QR 5 note in one hand, a 10 dh coin in the other.", "Put them in 2 trays.", "They do not go in one tray."], [TW, "Write QR 5 and 10 dh."],
          "“Riyals and dirhams are different. QR 5 and 10 dh, not 15 dh.”", [CO((5,), (10,))]),
    ],
    "youdo": [
        S([TRAY, "QR: 5, 6. dh: 10, 15."], [TW], "“QR 6 and 15 dh.”", [CO((5, 1), (10, 5)), PW("QR 6 and 15 dh", "QR 6", "15 dh")]),
        S([TRAY, "QR: 10, 20. dh: 50, 51."], [TW], "“QR 20 and 51 dh.”", [CO((10, 10), (50, 1)), PW("QR 20 and 51 dh", "QR 20", "51 dh")]),
        S([TRAY, "QR: 5. dh: 25, 50."], [TW, "Find the choice with both parts."], "“QR 5 and 50 dh.”", [CO((5,), (25, 25))]),
        S([TRAY, "QR: 5, 6, 7. dh: 25, 35, 40."], [TW, "Cross out each as you count."], "“QR 7 and 40 dh.”", [CO((5, 1, 1), (25, 10, 5)), PW("QR 7 and 40 dh", "QR 7", "40 dh")]),
        S(["Lay out real money for the list.", TRAY, "QR: 2. dh: 25, 50, 60, 65, 66."], ["Underline QR words. Circle dh words."], "“QR 2 and 66 dh.”", [CO((1, 1), (25, 25, 10, 5, 1))]),
        S(["Put QR 10 on a part-whole mat.", "Add QR 1 notes until the notes make QR 11.", "Only 1 note: QR 1."], ["Draw a bar of 11 with a part of 10."], "“10 and 1 make 11. The missing note is QR 1.”",
          [PW(11, 10, "?")]),
        S(["Lay out Huda's and Ali's money in trays.", "Compare the QR trays first: 5 and 3.", "5 riyals is more."], ["Draw a bar for each riyals part: 5 and 3."], "“Compare the riyals first. Huda has more.”",
          [CO((5,), (50,)), CO((1, 1, 1), (50, 25)), {"k": "barmodel", "mode": "compare", "bars": [{"label": "Huda", "value": 5}, {"label": "Ali", "value": 3}], "unit": "riyals"}]),
        S(["Put Ahmed's money in 2 trays: QR 5, 20 dh.", "Add QR 1 to the QR tray: 6.", "Add 30 dh to the dh tray: 50."], ["Draw 2 bars: riyals 5 + 1, dirhams 20 + 30."],
          "“Riyals with riyals, dirhams with dirhams. QR 6 and 50 dh.”", [CO((5, 1), (10, 10, 25, 5)), PW("QR 6 and 50 dh", "QR 6", "50 dh")]),
    ],
    "exit": [
        S([TRAY, "QR: 5, 6, 7. dh: 25, 35, 36."], [TW], "“QR 7 and 36 dh.”", [CO((5, 1, 1), (25, 10, 1)), PW("QR 7 and 36 dh", "QR 7", "36 dh")]),
        S(["Put QR 10 and QR 1 on a part-whole mat.", "Add QR 1 notes until the notes make QR 16: 5 more.", "Swap them for a QR 5 note."], ["Draw a bar of 16 with parts 10 and 1."],
          "“10 and 1 make 11. 11 and 5 make 16. QR 5.”", [{"k": "barmodel", "mode": "partwhole", "whole": 16, "parts": [10, 1, "?"], "unit": "riyals", "answer": 5}]),
    ],
})

L["warm4_guides"] = [
    _gd(intro="In this box we take 8 from 16.", steps=["Start at 16.", "Take away 6 to get to 10.", "Take away 2 more: 8."],
        point="8 and 8 make 16 (a double), so 16 take away 8 leaves 8.", ell="Frame: “16 − 8 = 8.”", tier2="Give 2 ten frames and counters.",
        watch="Writing 9. Response: “8 and 8 is 16.”", tools=[{"k": "tenframe", "count": 10, "count2": 6}, {"k": "numberline", "from": 0, "to": 20, "jumps": [[16, 10, "−6"], [10, 8, "−2"]]}],
        support=S(["Show 16 with 2 ten frames: 10 and 6.", "Take away 8 counters.", "Count the rest: 8."], ["Draw 16 dots.", "Cross out 8."], "“8 and 8 make 16, so 16 − 8 = 8.”",
                  [{"k": "tenframe", "count": 10, "count2": 6}])),
    _gd(intro="In this box we count 3 coins.", steps=["Start with 10.", "Count on 10: 20.", "Count on 5: 25 dh."],
        point="We count the value of each coin, not the number of coins: 10, 20, 25.", ell="Frame: “There are 25 dirhams.”", tier2="Give coins to touch.",
        watch="Writing 3. Response: “What is each coin worth?”", tools=[CO((), (10, 10, 5))],
        support=S(["Put out the 3 coins.", "Count on: 10, 20, 25."], ["Draw jumps 10, 10, 5."], "“10, 20, 25 dirhams.”", [CO((), (10, 10, 5))])),
    _gd(intro="In this box we count in 5s from 35.", steps=["Read 35, 40, 45.", "Add 5: 50.", "Add 5: 55."],
        point="Counting in 5s adds 5 each time; the ones digits go 5, 0, 5, 0.", ell="Hold up a hand for each 5.", tier2="Use a hundred square.",
        watch="Writing 46. Response: “Add 5, not 1.”", tools=[{"k": "numberline", "from": 30, "to": 60, "step": 5, "jumps": [[45, 50, "+5"], [50, 55, "+5"]]}],
        support=S(["Put a counter on 45 on a 100 square.", "Hop 5 squares: 50. Hop 5: 55."], ["Draw jumps of 5 from 45."], "“45, then 50, then 55.”",
                  [{"k": "hundred", "multiples": 5, "window": [31, 60]}])),
    _gd(intro="In this box we find a bond to 10.", steps=["Show 3 in a ten frame.", "Add 7.", "The frame is full: 10."],
        point="3 and 7 fill a ten frame, so they are a number bond to 10.", ell="Frame: “3 + 7 = 10.”", tier2="Give a ten frame and counters.",
        watch="Writing 11. Response: “Is the frame full?”", tools=[{"k": "tenframe", "count": 3}],
        support=S(["Put 3 red counters in a ten frame.", "Fill the gaps with 7 yellow.", "Count: 10."], ["Draw a ten frame: 3 dots and 7 dots."], "“3 and 7 make 10.”",
                  [{"k": "tenframe", "count": 3}, {"k": "partwhole", "whole": 10, "parts": [3, 7]}])),
]

# warm-up notes: render_site reads each warm4 box guide
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 1 CCSS: Money is Grade 2 (2.MD.C.8); not in the Grade 1 CCSS."

# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 16 − 8 on your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8', tool={'k': 'tenframe', 'count': 10, 'count2': 6}),
        dict(mode='tap', card='word', prompt='Point to the right amount.', choices=['24 dh', '25 dh', '26 dh'], answer='25 dh', correct_when='Points to or taps 25 dh: 25 dh', tool={'k': 'coins', 'bills': [], 'coins': [10, 10, 5]}),
        dict(mode='hold_up', card='number', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'Show the 1st missing number.', 'choices': [49, 50, 51], 'answer': 50, 'card': 'number'}, {'prompt': 'Show the 2nd missing number.', 'choices': [54, 55, 56], 'answer': 55, 'card': 'number'}], correct_when='Says 50 and 55 (or holds up the cards): 50, 55', tool={'k': 'numberline', 'from': 30, 'to': 60, 'step': 5, 'jumps': [[45, 50, '+5'], [50, 55, '+5']]}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 3 + 7 on your fingers or a card.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 (fingers or the 10 card): 10', tool={'k': 'tenframe', 'count': 3}),
    ],
    "prereq": [
        dict(mode='tap', card='word', prompt='Point to the right amount.', choices=['40 dh', '41 dh', '42 dh'], answer='41 dh', correct_when='Points to or taps 41 dh: 41 dh', tool={'k': 'coins', 'bills': [], 'coins': [25, 10, 5, 1]}),
        dict(mode='tap', card='word', prompt='Point to the right amount.', choices=['QR 15', 'QR 16', 'QR 17'], answer='QR 16', correct_when='Points to or taps QR 16: QR 16', tool={'k': 'coins', 'bills': [10, 5, 1], 'coins': []}),
        dict(mode='tap', card='word', prompt='Point to the right amount.', choices=['QR 4', 'QR 5', 'QR 6'], answer='QR 5', correct_when='Points to or taps QR 5: QR 5', tool={'k': 'coins', 'bills': [5], 'coins': [5]}),
    ],
    "ido": [
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'QR ___ and ... dh.', 'choices': [5, 6, 7], 'answer': 6, 'card': 'fingers'}, {'prompt': 'QR 6 and ___ dh.', 'choices': [20, 21, 22], 'answer': 21, 'card': 'number'}], correct_when='Says 6 and 21 (or holds up the cards): QR 6 and 21 dh', tool={'k': 'coins', 'bills': [5, 1], 'coins': [10, 10, 1]}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'QR ___ and ... dh.', 'choices': [5, 6, 7], 'answer': 6, 'card': 'fingers'}, {'prompt': 'QR 6 and ___ dh.', 'choices': [79, 80, 81], 'answer': 80, 'card': 'number'}], correct_when='Says 6 and 80 (or holds up the cards): QR 6 and 80 dh', tool={'k': 'partwhole', 'whole': 'QR 6 and 80 dh', 'parts': ['QR 6', '80 dh']}),
    ],
    "wedo": [
        dict(mode='hold_up', card='number', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'QR ___ and ... dh.', 'choices': [10, 11, 12], 'answer': 11, 'card': 'number'}, {'prompt': 'QR 11 and ___ dh.', 'choices': [74, 75, 76], 'answer': 75, 'card': 'number'}], correct_when='Says 11 and 75 (or holds up the cards): QR 11 and 75 dh', tool={'k': 'coins', 'bills': [10, 1], 'coins': [50, 25]}),
        dict(mode='hold_up', card='number', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'QR ___ and ... dh.', 'choices': [14, 15, 16], 'answer': 15, 'card': 'number'}, {'prompt': 'QR 15 and ___ dh.', 'choices': [35, 36, 37], 'answer': 36, 'card': 'number'}], correct_when='Says 15 and 36 (or holds up the cards): QR 15 and 36 dh', tool={'k': 'coins', 'bills': [10, 5], 'coins': [25, 10, 1]}),
        dict(mode='tap', card='word', prompt='Point to the right amount.', choices=['QR 4', 'QR 5', 'QR 6'], answer='QR 5', correct_when='Points to or taps QR 5: QR 5', tool={'k': 'partwhole', 'whole': 'QR 15', 'parts': ['QR 10', '?']}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='false', correct_when='Shows false: False. Riyals and dirhams are not the same. It is QR 5 and 10 dh.', tool={'k': 'coins', 'bills': [5], 'coins': [10]}),
    ],
    "youdo": [
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'QR ___ and ... dh.', 'choices': [5, 6, 7], 'answer': 6, 'card': 'fingers'}, {'prompt': 'QR 6 and ___ dh.', 'choices': [14, 15, 16], 'answer': 15, 'card': 'number'}], correct_when='Says 6 and 15 (or holds up the cards): QR 6 and 15 dh', tool={'k': 'coins', 'bills': [5, 1], 'coins': [10, 5]}),
        dict(mode='hold_up', card='number', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'QR ___ and ... dh.', 'choices': [19, 20, 21], 'answer': 20, 'card': 'number'}, {'prompt': 'QR 20 and ___ dh.', 'choices': [50, 51, 52], 'answer': 51, 'card': 'number'}], correct_when='Says 20 and 51 (or holds up the cards): QR 20 and 51 dh', tool={'k': 'coins', 'bills': [10, 10], 'coins': [50, 1]}),
        dict(mode='tap', card='word', prompt='Point to the right amount.', choices=['QR 5 and 50 dh', 'QR 55', '55 dh', 'QR 5 and 25 dh'], answer='QR 5 and 50 dh', correct_when='Points to or taps QR 5 and 50 dh: QR 5 and 50 dh', tool={'k': 'coins', 'bills': [5], 'coins': [25, 25]}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'QR ___ and ... dh.', 'choices': [6, 7, 8], 'answer': 7, 'card': 'fingers'}, {'prompt': 'QR 7 and ___ dh.', 'choices': [39, 40, 41], 'answer': 40, 'card': 'number'}], correct_when='Says 7 and 40 (or holds up the cards): QR 7 and 40 dh', tool={'k': 'coins', 'bills': [5, 1, 1], 'coins': [25, 10, 5]}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'QR ___ and ... dh.', 'choices': [1, 2, 3], 'answer': 2, 'card': 'fingers'}, {'prompt': 'QR 2 and ___ dh.', 'choices': [65, 66, 67], 'answer': 66, 'card': 'number'}], correct_when='Says 2 and 66 (or holds up the cards): QR 2 and 66 dh', tool={'k': 'coins', 'bills': [1, 1], 'coins': [25, 25, 10, 5, 1]}),
        dict(mode='tap', card='word', prompt='Point to the right amount.', choices=['QR 1', 'QR 2', 'QR 3'], answer='QR 1', correct_when='Points to or taps QR 1: QR 1', tool={'k': 'partwhole', 'whole': 'QR 11', 'parts': ['QR 10', '?']}),
        dict(mode='tap', card='word', prompt='Point to the right name.', choices=['Huda', 'Ali'], answer='Huda', correct_when='Points to or taps Huda: Huda: QR 5 and 50 dh. Ali has QR 3 and 75 dh. Huda has more riyals.', tool={'k': 'coins', 'bills': [5], 'coins': [50]}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'QR ___ and ... dh.', 'choices': [5, 6, 7], 'answer': 6, 'card': 'fingers'}, {'prompt': 'QR 6 and ___ dh.', 'choices': [49, 50, 51], 'answer': 50, 'card': 'number'}], correct_when='Says it (or points while the adult says it): QR 6 and 50 dh', tool={'k': 'coins', 'bills': [5, 1], 'coins': [10, 10, 25, 5]}),
    ],
    "exit": [
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'QR ___ and ... dh.', 'choices': [6, 7, 8], 'answer': 7, 'card': 'fingers'}, {'prompt': 'QR 7 and ___ dh.', 'choices': [35, 36, 37], 'answer': 36, 'card': 'number'}], correct_when='Says 7 and 36 (or holds up the cards): QR 7 and 36 dh', tool={'k': 'coins', 'bills': [5, 1, 1], 'coins': [25, 10, 1]}),
        dict(mode='tap', card='word', prompt='Point to the right amount.', choices=['QR 4', 'QR 5', 'QR 6'], answer='QR 5', correct_when='Points to or taps QR 5: QR 5', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': 16, 'parts': [10, 1, '?'], 'unit': 'riyals', 'answer': 5}),
    ],
})
