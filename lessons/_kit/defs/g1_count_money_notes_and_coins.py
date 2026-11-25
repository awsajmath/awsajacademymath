"""Grade 1 · Count money - notes and coins (site title "Count money - notes and coins (US: dollars & cents)"), taught in
Qatari money. Sources: WRM Y2 Spring Block 1 (Money) Step 2 teaching slides, worksheet and its Guide D teaching guide
(Curriculum Hub). WRM counts pound notes AND pound coins together; in Qatar riyals are notes only, so here the coins
are dirham coins that make whole riyals (50 dh + 50 dh = QR 1, 4 coins of 25 dh = QR 1). Count the notes first, the
note worth the most first, then make QR 1 with the coins and count on; a few sets leave dirhams over ("QR 16 and
15 dh"). Plain notes and coins (C from g1_count_money_pence), no real designs. The site title says "dollars", which
check_layout fails, so the title is in riyals and dirhams and the slug keeps the site's US title.
CCSS 2.MD.C.8. Test formats: a written list with no picture, 4-option multiple choice, "circle all", true or false
with "Explain", column addition, a 2-step word problem with a working grid. Year build yb59."""
from defs._yb41 import (N, attach, finish_warm, guide, gd, finish, big, fr, choices, TF, wq, Wm, calc, mc, named_rows,  # noqa: F401
                        col_sum, rect_parts)
from defs._k_w09 import trk
from defs.g1_count_money_pence import C
from defs._yb19 import keep_amounts

QD = "QR {B} and {B} dh"

WARM4 = [
    calc("9 + 6 =", "15", "Add within 20", "fluency"),
    Wm(wq("What part is shaded?", rect_parts([1, 1], shaded=(0,), w=260, h=90)) + choices(["1 half", "1 quarter"]), "1 half",
       "What part is shaded: 1 half or 1 quarter?", "Fractions", "last month"),
    Wm(wq("Count in 5s.", trk([5, 10, 15, None, None], cell=64, h=60, fs=30)), "20, 25", "Count in 5s: 5, 10, 15, ___, ___", "Count in 5s", "last week"),
    calc("63 − 10 =", "53", "Subtract 10", "last term"),
]

L = dict(
    id="G1_Count_money_notes_and_coins", warm_h=30, check_h=46,
    tools=["coins", "numbertrack", "hundred", "column"],
    grade="Grade 1",
    title="Count money - notes and coins (riyals and dirhams)",
    slug="g1-count-money-notes-and-coins-us-dollars-cents",  # site title "Count money - notes and coins (US: dollars & cents)": the slug keeps the site link
    ican="I can count notes and coins to find how much money.",
    ccss="2.MD.C.8",
    wrm="WRM Year 2 · Spring Block 1 · Step 2",
    prereq=[
        dict(q=wq("How many 50 dh coins make QR 1?", C(50, 50)) + fr("{B} coins"), a="2 coins", slide="How many 50 dh coins make QR 1?"),
        dict(q=big("QR 1 = {B} dh"), a="100 dh", slide="QR 1 = ___ dh"),
        dict(q=wq("Count in 25s.", trk([25, 50, 75, None], cell=70, h=62, fs=30)), a="100", slide="Count in 25s: 25, 50, 75, ___"),
    ],
    intro=dict(
        vocab=[("note", "paper money in riyals (QR)"), ("coin", "metal money in dirhams (dh)"), ("total", "all the money together")],
        svg=C(1000, 500, 50, 50, per=4),
        rule="Count the notes first, the note worth the most first. Then make QR 1 with the coins. Count on.",
        stem="The notes make QR ___. The coins make QR ___. The total is QR ___.",
    ),
    ido=[
        dict(prompt="How much money?", svg=C(500, 100, 50, 50, per=4),
             work=big("QR {B}"), a="QR 7",
             notes="Notes first: 5, 6. The 2 coins of 50 dh make 100 dh, that is QR 1. Count on: 7. QR 7."),
        dict(prompt="How much money?", svg=C(1000, 500, 25, 25, 25, 25, per=3), work=big("QR {B}"), a="QR 16",
             notes="Notes: 10, 15. 4 coins of 25 dh: 25, 50, 75, 100 dh, so QR 1. Count on: 16. QR 16."),
    ],
    wedo=[
        dict(prompt="How much money?", svg=C(1000, 1000, 50, 50, per=4), work=big("QR {B}"), a="QR 21",
             notes="Notes: 10, 20. 50 dh and 50 dh make QR 1. Count on: 21. QR 21."),
        dict(prompt="Find the total. QR 10, QR 5, 50 dh, 25 dh, 25 dh", work=big("QR {B}"), a="QR 16",
             notes="No picture: read the list. Notes 10, 15. Coins 50, 75, 100 dh: QR 1. QR 16."),
        dict(prompt="How much money? Circle the total.", svg=C(500, 100, 50, 25, 25, per=3), work=mc(["QR 6", "QR 7", "QR 106", "QR 9"]),
             a="b) QR 7", notes="Notes: 5, 6. Coins: 50, 75, 100 dh, so QR 1. QR 7."),
        dict(prompt="Tiny says: “QR 10 and 4 coins of 25 dh is QR 14.” True or false? Explain.", svg=C(1000, 25, 25, 25, 25, per=5),
             work=TF + fr("The total is QR {B}.") + fr("I know because ___."), a="False. 4 coins of 25 dh make 100 dh, that is QR 1. QR 11.",
             notes="Tiny counted the coins as 4 riyals. 25, 50, 75, 100 dh is QR 1. QR 10 + QR 1 = QR 11. False."),
    ],
    youdo=[
        dict(stars=1, prompt="How much money?", svg=C(500, 50, 50, per=3), work=big("QR {B}"), a="QR 6"),
        dict(stars=1, prompt="How much money?", svg=C(1000, 100, 25, 25, 25, 25, per=3), work=big("QR {B}"), a="QR 12"),
        dict(stars=1, prompt="Circle all the sets that make QR 1.",
             svg=named_rows([("A", C(50, 50, per=4)), ("B", C(50, 25, per=4)), ("C", C(25, 25, 25, 25, per=4))], fs=34, lw=56, gap=20),
             work=choices(["A", "B", "C"]), a="A and C"),
        dict(stars=2, prompt="How much money? Notes first.", svg=C(1000, 500, 50, 50, 10, 5, per=3), work=fr(QD), a="QR 16 and 15 dh"),
        dict(stars=2, prompt="Find the total. QR 50, QR 10, 50 dh, 50 dh, 25 dh", work=fr(QD), a="QR 61 and 25 dh"),
        dict(stars=2, prompt="Amna has QR 36. Ali has QR 27. Add in columns. How much money in all?", svg=col_sum(36, 27), a="QR 63"),
        dict(stars=3, prompt="Who has more money? Explain.",
             svg=named_rows([("Sara", C(500, 50, 50, per=3)), ("Omar", C(100, 100, 100, 100, 25, 25, per=3))], fs=34, lw=110, gap=24),
             work=choices(["Sara", "Omar"]) + fr("I know because ___."), a="Sara (QR 6). Omar has QR 4 and 50 dh."),
        dict(stars=3, prompt="Huda has a QR 10 note and 2 coins of 50 dh. Her mom gives her QR 5. How much money does she have now?",
             multistep=True, work=True, a="QR 16 (QR 10 + QR 1 = QR 11, then QR 11 + QR 5)"),
    ],
    exit=[
        dict(wide=True, prompt="How much money?", svg=C(500, 100, 50, 25, 25, per=5), work=big("QR {B}"), a="QR 7"),
        dict(wide=True, prompt="Find the total. QR 10, QR 10, 50 dh, 50 dh, 25 dh", work=fr(QD), a="QR 21 and 25 dh"),
    ],
)
L["student_intro"] = "In this lesson we will count notes and coins together. We make QR 1 with the coins."
finish_warm(L, WARM4, "Give counters for box 1, a paper strip to fold for box 2, a 5s number track for box 3 and a hundred square for box 4.")

L["guide_src"] = "Guide D · WRM Y2 · Spring · Block 1 · Step 2 · Count money (notes and coins, taught in riyals and dirhams)"
L["guide_url"] = "https://drive.google.com/file/d/1-EzOv34a_VZ8azZKojnBSsNgOwB2BIPs/view"
L["guide"] = guide(
    one="To count notes and coins we count the notes first, the note worth the most first, then make QR 1 with the coins and count on: “The notes make QR ___. The coins make QR ___. The total is QR ___.”",
    dnm="100 dh is QR 1, so 2 coins of 50 dh or 4 coins of 25 dh make 1 riyal, not 2 or 4 riyals. Count the value, not the number of coins.",
    model="Plain QR notes and dh coins sorted into 2 groups (notes, coins); a 25s and 50s number track to 100 for the coins.",
    avoid="Counting each coin as 1 riyal; real note and coin designs; decimal points (QR 1.50); totals over QR 100.",
    strands=["add within 20 (fluency)", "fractions (last month)", "count in 5s (last week)", "subtract 10 (last term)"],
    checks=["2 coins of 50 dh make QR 1.", "QR 1 = 100 dh.", "25, 50, 75, 100."],
    gate="if QR 1 = 100 dh is not secure, stop: make QR 1 with play coins (50 + 50, 25 + 25 + 25 + 25) before mixed sets.",
    vocab=[("note", "paper money in riyals (QR)"), ("coin", "metal money in dirhams (dh)"), ("total", "all the money together")],
    words=["“Notes first. Which note is worth the most?”", "“Do the coins make QR 1?”", "“100 dh is QR 1.”", "“Count on. Say the total with QR.”"],
    routine="Sort notes and coins, count the notes (most first), make QR 1 with the coins, count on, say the total with QR.",
    route=["Sort the money: notes in one group, coins in another.", "Count the notes, the most first.", "Make QR 1 with coins: 50 + 50, then 25 + 25 + 25 + 25.",
           "Count on 1 riyal for each QR 1 of coins.", "Read a written list of notes and coins.", "Coins left over: write QR ___ and ___ dh."],
    ido_watch=["<b>Says QR 8 for QR 6 and 2 coins:</b> “What are the coins worth together? 100 dh is QR 1.”",
               "<b>Starts with the coins:</b> “Notes first, the note worth the most.”"],
    talk="Partner A lays out notes and coins. Partner B sorts, counts the notes, then makes QR 1 with the coins. Swap.",
    wedo_watch=["<b>Agrees with Tiny:</b> “Count the coins in 25s. Do you reach 100?”", "<b>Writes QR 106:</b> “100 dh is QR 1, not QR 100.”"],
    stuck="Put the coins on a 100 dh mat (a QR 1 note outline): when the mat is full, swap it for QR 1.",
    indep="Check every student's first ★ problem within 2 minutes. Keep play notes, coins and QR 1 mats on the tables. Read each question aloud.",
    skip="Protect: notes plus coins that make QR 1. Leave the column sum, Sara and Omar, and Huda's 2 steps until counting is secure.",
    exits=["QR 7: notes first, 50 + 25 + 25 dh makes QR 1.", "QR 21 and 25 dh: a written list with dirhams left over."],
    show="Show QR 10 and 4 coins of 25 dh. “Is it QR 14? How do you know?” (No: 4 coins of 25 dh are 100 dh, QR 1. QR 11.)",
    stems="“The notes make QR ___. The coins make QR ___. The total is QR ___.” “___ dh and ___ dh make QR 1.”",
    support="Play QR notes and dh coins, a QR 1 mat (100 dh), number tracks in 25s and 50s, a hundred square.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: note, coin, total.",
                      point="Notes are worth riyals, coins are worth dirhams. 100 dh is QR 1, so coins can make whole riyals.",
                      ell="Hold up a note: “note, riyals”. Hold up a coin: “coin, dirhams”. Students echo and point.",
                      student="“The notes make QR ___. The coins make QR ___. The total is QR ___.” Rehearse: choral, partner, on your own.",
                      tier2="Fill a QR 1 mat with coins (2 of 50 dh). Swap the full mat for a QR 1 note.",
                      watch="Students who count every coin as 1 riyal. Response: “What is this coin worth? Count in dirhams.”")

CO = lambda notes=(), coins=(): {"k": "coins", "bills": list(notes), "coins": list(coins)}
TR = lambda a, b, step=1: {"k": "numberline", "from": a, "to": b, "step": step, "labels": "all"}
attach(L, {
    "prereq": [
        N("In this problem we make QR 1.", "50 dh and 50 dh make 100 dh, and 100 dh is QR 1.", ["Count 50, 100.", "2 coins."], "Frame: “2 coins of 50 dh make QR 1.”",
          "Put 2 play coins on a QR 1 mat.", "Writing 50. Response: “How many coins fill the mat?”", tools=[CO((), (50, 50))]),
        N("In this problem we swap QR 1 for dirhams.", "QR 1 has the same value as 100 dh.", ["Think: dirhams in QR 1.", "100."], "Frame: “QR 1 is 100 dh.”",
          "Lay 10 coins of 10 dh next to a QR 1 note.", "Writing 10. Response: “Count the coins in 10s.”",
          stuck="Gate: if QR 1 = 100 dh is not secure, make QR 1 with play coins first.", tools=[CO((1,), (10,) * 10)]),
        N("In this problem we count in 25s.", "4 jumps of 25 reach 100.", ["Say 25, 50, 75.", "Next: 100."], "Clap on each 25.", "Use 25 dh play coins on a track.",
          "Writing 80. Response: “75 and 25 more.”", tools=[TR(0, 100, 25)]),
    ],
    "ido": [
        N("In this problem we count notes and coins.", "Notes first: QR 6. 50 dh and 50 dh make QR 1. QR 6 and QR 1 is QR 7.",
          ["Sort: notes, coins.", "Notes: 5, 6.", "Coins: 50, 100 dh = QR 1.", "Count on: 7. QR 7."],
          "Point to each note, then each coin, and say its value.", "Move the 2 coins onto a QR 1 mat.", "Writing QR 8 (each coin 1). Response: “100 dh is QR 1.”",
          say="“Notes first. Then make QR 1 with the coins.”", student="“The notes make QR 6. The coins make QR 1. The total is QR 7.”", tools=[CO((5, 1), (50, 50))]),
        N("In this problem the coins are 25 dh.", "4 coins of 25 dh: 25, 50, 75, 100 dh, so QR 1. Notes QR 15 and QR 1 is QR 16.",
          ["Notes: 10, 15.", "Coins: 25, 50, 75, 100.", "That is QR 1.", "QR 16."], "Frame: “4 coins of 25 dh make QR 1.”",
          "Count the coins on a 25s track.", "Writing QR 19. Response: “Count the coins in dirhams first.”",
          say="“Do the coins make QR 1?”", student="“The total is QR 16.”", tools=[CO((10, 5), (25, 25, 25, 25))]),
    ],
    "wedo": [
        N("In this problem there are 2 notes of QR 10.", "10, 20. 50 dh and 50 dh make QR 1. QR 21.", ["Notes: 10, 20.", "Coins: QR 1.", "QR 21."],
          "Partner counts, touching each note and coin.", "Use a QR 1 mat for the coins.", "Writing QR 22. Response: “2 coins, but how many riyals?”",
          tools=[CO((10, 10), (50, 50))]),
        N("In this problem the money is written, not drawn.", "Notes 10, 15. Coins 50, 75, 100 dh: QR 1. QR 16.", ["Underline the notes.", "Notes: QR 15.", "Coins: 100 dh = QR 1.", "QR 16."],
          "Read the list aloud together.", "Lay play money for the list first.", "Adding 10 + 5 + 50 + 25 + 25 as riyals. Response: “Which are notes? Which are coins?”",
          reveals="Reads a written list (test format).", tools=[CO((10, 5), (50, 25, 25))]),
        N("In this problem we choose the total.", "Notes QR 6; coins 50, 75, 100 dh is QR 1; QR 7.", ["Notes: 5, 6.", "Coins: QR 1.", "Circle QR 7."],
          "Read each choice aloud.", "Count with play money.", "Circling QR 106 (100 dh as QR 100). Response: “100 dh is QR 1.”", tools=[CO((5, 1), (50, 25, 25))]),
        N("In this problem we check Tiny.", "4 coins of 25 dh are 100 dh, QR 1, not QR 4. QR 11: false.", ["Coins: 25, 50, 75, 100 dh.", "That is QR 1.", "QR 10 + QR 1 = QR 11.", "False."],
          "Frame: “False. The total is QR 11 because ___.”", "Put the 4 coins on a QR 1 mat.", "Saying true. Response: “Is a 25 dh coin worth 1 riyal?”",
          reveals="Values coins in dirhams.", tools=[CO((10,), (25, 25, 25, 25))]),
    ],
    "youdo": [
        N("In this problem we count a note and 2 coins.", "QR 5, and 50 dh + 50 dh = QR 1: QR 6.", ["1. Note: 5.", "2. Coins: QR 1.", "3. Count on: 6."], "Frame: “The total is QR 6.”",
          "Use a QR 1 mat.", "Writing QR 7. Response: “The 2 coins make 1 riyal.”", tell="“2 coins of 50 dh make QR 1.”", tools=[CO((5,), (50, 50))]),
        N("In this problem the coins are 25 dh.", "QR 11 in notes, 4 coins of 25 dh = QR 1: QR 12.", ["1. Notes: 10, 11.", "2. Coins: 25, 50, 75, 100.", "3. QR 12."],
          "Frame: “The total is QR 12.”", "Count the coins on a 25s track.", "Writing QR 15. Response: “Count the coins in dirhams.”",
          tell="“Notes first. Then the coins.”", tools=[CO((10, 1), (25, 25, 25, 25))]),
        N("In this problem we find sets that make QR 1.", "A: 50 + 50 = 100. C: 25 + 25 + 25 + 25 = 100. B is 75 dh.", ["1. Count each set in dirhams.", "2. Is it 100?", "3. Circle A and C."],
          "Read “circle all” aloud: more than one.", "Put each set on a QR 1 mat.", "Circling only A. Response: “Circle all. Check C too.”",
          tell="“Circle all. There can be more than one.”", tools=[CO((), (50, 50)), CO((), (25, 25, 25, 25))]),
        N("In this problem some dirhams are left over.", "Notes QR 15. 50 + 50 = QR 1, so QR 16. 10 + 5 = 15 dh left: QR 16 and 15 dh.",
          ["1. Notes: 10, 15.", "2. 50 + 50 dh = QR 1: QR 16.", "3. Left: 10 + 5 = 15 dh.", "4. QR 16 and 15 dh."],
          "Frame: “QR ___ and ___ dh.”", "Sort coins: the ones that make QR 1, the rest.", "Writing QR 16 and 115 dh. Response: “Swap 100 dh for QR 1.”",
          tell="“Make QR 1 first. Then count the coins left.”", tools=[CO((10, 5), (50, 50, 10, 5))]),
        N("In this problem the money is written.", "Notes 50, 60. 50 + 50 dh = QR 1: QR 61. 25 dh left.", ["1. Notes: 50, 60.", "2. 50 + 50 dh: QR 61.", "3. 25 dh left."],
          "Read the list aloud.", "Tick each item as you count it.", "Writing QR 61 and 125 dh. Response: “Which coins make QR 1?”",
          tell="“Tick each note and coin.”", tools=[CO((50, 10), (50, 50, 25))]),
        N("In this problem we add in columns.", "Ones: 6 + 7 = 13, write 3, carry 1 ten; tens: 3 + 2 + 1 = 6. QR 63.",
          ["1. Ones: 6 + 7 = 13.", "2. Write 3, carry 1.", "3. Tens: 3 + 2 + 1 = 6.", "4. QR 63."], "Say “ones, tens”.", "Build with base 10.",
          "Writing 513. Response: “13 ones is 1 ten and 3 ones.”", tell="“Start with the ones.”", tools=[{"k": "column", "op": "+", "a": 36, "b": 27}]),
        N("In this problem we compare 2 amounts.", "Sara: QR 5 and QR 1 = QR 6. Omar: QR 4 and 50 dh. Sara has more.",
          ["1. Count Sara: QR 6.", "2. Count Omar: QR 4 and 50 dh.", "3. Compare the riyals: 6 is more."],
          "Frame: “Sara has more because ___.”", "Count each row with play money.", "Saying Omar (more notes). Response: “Count the value.”",
          tell="“Count each row. Then compare.”", reveals="Compares by value. Skip if overloaded.", tools=[CO((5,), (50, 50)), CO((1, 1, 1, 1), (25, 25))]),
        N("In this problem Huda gets more money.", "Step 1: QR 10 and 2 coins of 50 dh is QR 11. Step 2: add QR 5: QR 16.",
          ["1. 50 + 50 dh = QR 1.", "2. QR 10 + QR 1 = QR 11.", "3. QR 11 + QR 5 = QR 16."], "Frame: “She has ___. Then ___.”",
          "Lay the money, then add the new note.", "Stopping at QR 11. Response: “Her mom gives her QR 5.”",
          tell="“Step 1: count. Step 2: add QR 5.”", reveals="Plans 2 steps. Skip if overloaded.", tools=[CO((10, 5), (50, 50))]),
    ],
    "exit": [
        N("In this problem we count notes and coins.", "QR 7.", ["Notes: 5, 6.", "Coins 50 + 25 + 25 dh = QR 1."], "Read the question aloud.", "Read aloud; no prompting.",
          "Writing QR 9 (each coin 1). Note it.", reveals="Makes QR 1 with coins."),
        N("In this problem the money is written.", "QR 21 and 25 dh.", ["Notes: QR 20.", "50 + 50 dh = QR 1.", "25 dh left."], "Read the list aloud.", "Read aloud.",
          "Writing QR 20 and 125 dh. Note it for tomorrow.", reveals="Reads a written list; writes QR and dh."),
    ],
})
keep_amounts(L)
finish(L)
