"""Grade 3 · Convert between pounds and pence (2.MD.C.8, 4.MD.A.1), taught in Qatari money: riyals (QR) and dirhams.
Sources: WRM Y4 Summer Block 2 (Money) Step 2 teaching slides, worksheet, answers, true or false, TA pre-teach and its
Guide D teaching guide (Curriculum Hub). QR 1 = 100 dh: riyals to dirhams, multiply the riyals by 100 and add the
dirhams; dirhams to riyals, split off the hundreds (387 dh = 300 dh + 87 dh = QR 3 and 87 dh). Grade 3 writes money
with NO decimal point (CCSS: decimals start in Grade 4; Tim, 27 Nov): QR 3 and 87 dh, QR 4 and 5 dh, or all dirhams.
Pictures redrawn: plain notes and coins labeled in dirhams (25 dh), part-whole
models, a conversion table. Test formats added: 3-option multiple choice, circle all that apply, true or false with
"Explain why", a 2-step problem with its own grid. Year build yb53 (24 Nov)."""
import svg
from defs._yb53 import (gd, N, attach, finish_warm, guide, big, fr, pick, wq, Wm, calc, TF, choices, keep_amounts,
                        clk, gm, mc, lines, bar2)
from defs._yb48 import table

PW = lambda whole, parts: svg.part_whole(whole, parts, r=52, gap=30)
CV = lambda rows=(1, 2, 3): {"k": "convert", "from": "riyals", "to": "dirhams", "factor": 100, "rows": list(rows)}
C = lambda bills=(), coins=(): {"k": "coins", "bills": list(bills), "coins": list(coins), "grade": 3}

WARM4 = [
    calc("9 × 6 =", "54", "Multiplication", "fluency"),
    Wm(wq("What time is it?", clk(7, 45, r=80), "{B}"), "7:45", "What time is it? (clock shows 7:45)", "Time", "last week"),
    Wm(big("Round 68 to the nearest 10.") + big("{B}"), "70", "Round 68 to the nearest 10.", "Rounding", "last month"),
    calc("435 + 287 =", "722", "Addition", "last term"),
]

L = dict(
    id="G3_Convert_between_pounds_and_pence", warm_h=30, check_h=46,
    tools=["coins", "convert", "partwhole", "pvchart"],
    grade="Grade 3",
    title="Convert between pounds and pence",
    ican="I can convert between riyals and dirhams.",
    ccss="2.MD.C.8, 4.MD.A.1",
    wrm="WRM Year 4 · Summer Block 2 · Step 2",
    prereq=[
        dict(q=big("522 = 500 + {B}"), a="22", slide="522 = 500 + ___"),
        dict(q=wq("How many 100s are in 300?", None, "{B}"), a="3", slide="How many 100s are in 300?"),
        dict(q=wq("How many dirhams make QR 1?", None, "{B} dh"), a="100 dh", slide="How many dirhams make QR 1?"),
    ],
    intro=dict(
        vocab=[("riyal", "QR; 1 riyal is 100 dirhams"), ("dirham", "dh; 100 dirhams make QR 1"), ("convert", "change to another unit")],
        svg=PW("215 dh", ["200 dh", "15 dh"]),
        rule="QR 2 and 15 dh. QR 2 = 200 dh. 200 dh + 15 dh = 215 dh.",
        stem="QR ___ and ___ dh = ___ dh, because QR ___ = ___ dh.",
    ),
    ido=[
        dict(prompt="Convert to dirhams.", svg=gm((1, 1, 1, 1)), work=fr("QR 4 = {B} dh"), a="400 dh",
             notes="QR 1 = 100 dh. 4 notes: 100, 200, 300, 400. QR 4 = 400 dh."),
        dict(prompt="Convert to dirhams.", svg=gm((1, 1), (10, 5)), work=fr("QR 2 and 15 dh = {B} dh"), a="215 dh",
             notes="QR 2 = 200 dh. 200 dh + 15 dh = 215 dh. The part-whole model shows the 2 parts."),
        dict(prompt="Convert 387 dh to riyals.", svg=PW("387 dh", ["300 dh", "87 dh"]), work=fr("387 dh = {B} dh + {B} dh") + fr("= QR {B} and {B} dh"),
             a="300 dh + 87 dh = QR 3 and 87 dh", notes="Split off the hundreds: 300 dh is QR 3. 87 dh is left. QR 3 and 87 dh."),
    ],
    wedo=[
        dict(prompt="Convert QR 3 and 65 dh to dirhams.", svg=PW("? dh", ["QR 3", "65 dh"]), work=fr("QR 3 and 65 dh = {B} dh"), a="365 dh",
             notes="QR 3 = 300 dh. 300 + 65 = 365 dh."),
        dict(prompt="Convert 405 dh to riyals and dirhams.", svg=PW("405 dh", ["400 dh", "5 dh"]), work=fr("405 dh = QR {B} and {B} dh"), a="QR 4 and 5 dh",
             notes="400 dh = QR 4. 5 dh is left. QR 4 and 5 dh (not QR 4 and 50 dh)."),
        dict(prompt="Which is equal to 250 dh? Circle the answer.", work=mc(["QR 25", "QR 2 and 50 dh", "QR 2 and 5 dh"]), a="b) QR 2 and 50 dh",
             notes="250 dh = 200 dh + 50 dh = QR 2 and 50 dh."),
        dict(prompt="Count the money. Write it 2 ways.", svg=gm((), (50, 50, 25, 25, 10)), work=fr("{B} dh") + fr("QR {B} and {B} dh"),
             a="160 dh; QR 1 and 60 dh", notes="50 + 50 = 100, + 25 + 25 = 150, + 10 = 160 dh. 100 dh is QR 1, so QR 1 and 60 dh."),
    ],
    youdo=[
        dict(stars=1, prompt="Convert to dirhams.", work=fr("QR 6 = {B} dh"), a="600 dh"),
        dict(stars=1, prompt="Convert to dirhams.", svg=gm((5,), (25, 10, 5)), work=fr("QR 5 and 40 dh = {B} dh"), a="540 dh"),
        dict(stars=1, prompt="Convert to riyals.", svg=PW("724 dh", ["700 dh", "24 dh"]), work=fr("724 dh = QR {B} and {B} dh"), a="QR 7 and 24 dh"),
        dict(stars=2, prompt="Complete the table.", svg=table(["riyals and dirhams", "dirhams"], [["QR 2 and 30 dh", "?"], ["?", "905 dh"]], cw=[300, 190], rh=64, fs=30),
             work=fr("QR 2 and 30 dh = {B} dh") + fr("905 dh = QR {B} and {B} dh"), a="230 dh; QR 9 and 5 dh"),
        dict(stars=2, prompt="True or false? QR 4 and 5 dh = 450 dh. Explain why.", work=TF + fr("because") + lines(1),
             a="False. QR 4 and 5 dh = 400 dh + 5 dh = 405 dh."),
        dict(stars=2, prompt="Circle all the amounts equal to 120 dh.", work=choices(["QR 12", "100 dh + 20 dh", "QR 1 and 20 dh", "QR 1 and 2 dh"]),
             a="100 dh + 20 dh and QR 1 and 20 dh"),
        dict(stars=3, prompt="Ali has 3 notes of QR 1 and 250 dh in coins. How much money does he have in riyals and dirhams?",
             work=fr("QR {B} and {B} dh"), a="QR 5 and 50 dh", multistep=True),
        dict(stars=3, prompt="Order the amounts. Start with the smallest. 315 dh, QR 3 and 50 dh, QR 3 and 5 dh",
             work=fr("{B}, {B}, {B}"), a="QR 3 and 5 dh (305 dh), 315 dh, QR 3 and 50 dh (350 dh)", multistep=True),
    ],
    exit=[
        dict(wide=True, prompt="Convert QR 3 and 65 dh to dirhams.", work=fr("{B} dh"), a="365 dh"),
        dict(wide=True, prompt="Convert 458 dh to riyals and dirhams.", work=fr("QR {B} and {B} dh"), a="QR 4 and 58 dh"),
    ],
)
L["student_intro"] = "In this lesson we will convert between riyals and dirhams. QR 1 is 100 dirhams."
finish_warm(L, WARM4, "Use the 6s for 9 × 6; count in 5s on a clock; find the halfway number for rounding; add the hundreds, tens and ones.")

L["guide_src"] = "Guide D · WRM Y4 · Summer · Block 2 · Step 2 · Convert between pounds and pence"
L["guide_url"] = "https://drive.google.com/file/d/1xYjg6FH4pQZm95S_AdIvFbIJUiDLO10_/view"
L["guide"] = guide(
    one="Because QR 1 = 100 dh, riyals to dirhams is × 100 (then add the dirhams) and dirhams to riyals splits off the hundreds: “QR ___ and ___ dh = ___ dh, because QR ___ = ___ dh.”",
    dnm="split off the hundreds and keep what is left as dirhams: 405 dh = QR 4 and 5 dh, never QR 4 and 50 dh; QR 4 and 5 dh = 405 dh, never 450 dh.",
    model="Plain notes and coins, a part-whole model (riyals as hundreds of dirhams + the dirhams), a 2-column conversion table.",
    avoid="A digit trick without the meaning (QR 2 and 15 dh is not 20015 dh): always say “QR 1 is 100 dh”. Writing riyals and dirhams as one number with a dot: Grade 3 writes “QR 3 and 87 dh”.",
    strands=["multiplication (fluency)", "time (last week)", "rounding (last month)", "addition (last term)"],
    checks=["522 = 500 + 22.", "300 ÷ 100 = 3.", "QR 1 = 100 dh."],
    gate="if students cannot split 522 into 500 + 22 or do not know QR 1 = 100 dh, run the instructional assistant pre-teach (partition, × and ÷ 100) first.",
    vocab=[("riyal", "QR; 1 riyal is 100 dirhams"), ("dirham", "dh; 100 dirhams make QR 1"), ("convert", "change to another unit")],
    words=["“How many dirhams in QR 1? So in QR 4?”", "“Split it: the riyals and the dirhams.”",
           "“How many hundreds? That is the riyals. What is left? That is the dirhams.”", "“5 dirhams or 50 dirhams? How do you know?”"],
    routine="Say QR 1 = 100 dh, split the amount into riyals and dirhams, convert each part, put the parts together.",
    route=["Whole riyals: QR 1 = 100 dh, so QR 4 = 400 dh.", "Riyals and dirhams to dirhams: QR 2 and 15 dh = 200 + 15 = 215 dh.",
           "Dirhams to riyals: 387 dh = 300 + 87 = QR 3 and 87 dh.", "Both ways: QR 3 and 65 dh = 365 dh.",
           "Watch zero tens of dirhams: 405 dh = QR 4 and 5 dh."],
    ido_watch=["<b>Writes QR 2 and 15 dh = 2,15 or 2015 dh:</b> “QR 2 is 200 dh. Add 15: 215.”",
               "<b>Writes 387 dh = QR 38 and 7 dh:</b> “How many hundreds in 387? That is the riyals.”"],
    talk="Partner A says the riyals part, partner B the dirhams part. Together: “___ dh = QR ___.” Swap.",
    wedo_watch=["<b>Writes 405 dh = QR 4 and 50 dh:</b> “Is it 50 dirhams or 5 dirhams? 405 has 0 tens.”", "<b>Circles QR 25 for 250 dh:</b> “25 riyals is 2,500 dirhams. Too many.”"],
    stuck="Build it: QR 1 notes for the hundreds, coins for the rest. Convert each part, then put them together.",
    indep="Check every student's first ★ problem within 2 minutes. Keep notes, coins and part-whole mats on the tables. Read each question aloud.",
    skip="Protect: convert both ways with a part-whole model. Leave the ★★★ order problem until converting is secure.",
    exits=["365 dh: riyals × 100, then add the dirhams.", "QR 4 and 58 dh: splits off 400 dh as QR 4."],
    show="Show 405 dh = QR 4 and 50 dh. “Is this right? Why not?” (QR 4 and 50 dh is 450 dh. 405 dh = QR 4 and 5 dh.)",
    stems="“QR ___ and ___ dh = ___ dh.” “___ dh = QR ___ because QR ___ = ___ dh.”",
    support="Plain QR 1 notes and coins, part-whole mats, a 2-column riyals / dirhams table.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: riyal, dirham, convert.",
                      point="QR 1 is 100 dh, so riyals are hundreds of dirhams. To convert we split into riyals and dirhams and change each part.",
                      ell="Hold up a QR 1 note: “riyal”. Hold up coins: “dirham”. Swap a note for 100 dh of coins: “convert”. Students echo.",
                      student="“QR 2 and 15 dh = 215 dh, because QR 2 = 200 dh.” Choral, partner, alone.",
                      tier2="Put 2 QR 1 notes and 15 dh of coins on a part-whole mat. Swap each note for 100 dh. Count all the dirhams.")

attach(L, {
    "prereq": [
        N("In this problem we split a number.", "522 is 500 and 22 more.", ["Hundreds: 500.", "The rest: 22."], "Frame: “522 is 500 and ___.”",
          "Build 522 with base 10.", "Writing 2. Response: “What is left after 500?”", tools=[{"k": "pvchart", "digits": 522}]),
        N("In this problem we divide by 100.", "300 is 3 hundreds, so 300 ÷ 100 = 3.", ["How many hundreds in 300?", "3."], "Frame: “300 is 3 hundreds.”",
          "Show 3 hundred squares.", "Writing 30. Response: “How many groups of 100?”", tools=[{"k": "pvchart", "digits": 300}]),
        N("In this problem we remember QR 1.", "QR 1 is worth 100 dirhams.", ["Look at a QR 1 note.", "100 dh."], "Frame: “QR 1 = 100 dh.”",
          "Swap a QR 1 note for 100 dh of coins.", "Writing 10. Response: “Count the coins: 100.”", stuck="Gate: if this is not secure, run the instructional assistant pre-teach first.",
          tools=[C((1,), (50, 50))]),
    ],
    "ido": [
        N("In this problem we convert riyals to dirhams.", "Each QR 1 is 100 dh, so 4 riyals are 4 hundreds of dirhams.",
          ["QR 1 = 100 dh.", "Count the notes: 100, 200, 300, 400.", "QR 4 = 400 dh."], "Point to each note: “100 dh”.",
          "Swap each note for 100 dh of coins.", "Writing 40 dh. Response: “Each note is 100.”",
          say="“How many dirhams in QR 1? So in QR 4?”", student="“QR 4 = 400 dh.”", tools=[C((1, 1, 1, 1)), CV((1, 2, 3, 4))]),
        N("In this problem we convert riyals and dirhams.", "Convert the riyals (QR 2 = 200 dh), then add the dirhams: the whole is 215 dh.",
          ["QR 2 = 200 dh.", "Add 15 dh.", "200 + 15 = 215 dh."], "Frame: “QR 2 and 15 dh = 215 dh.”", "Part-whole mat: notes in one part, coins in the other.",
          "Writing 2015 dh. Response: “QR 2 is 200, not 2,000.”", tools=[C((1, 1), (10, 5))]),
        N("In this problem we convert dirhams to riyals and dirhams.", "Split 387 into 300 and 87: 300 dh is QR 3, 87 dh stays. QR 3 and 87 dh.",
          ["Split: 300 + 87.", "300 dh = QR 3.", "87 dh stays.", "QR 3 and 87 dh."], "Frame: “387 dh = QR 3 and 87 dh.”", "Group coins into 100s.",
          "Writing QR 38 and 7 dh. Response: “How many hundreds? Those are riyals.”", tools=[{"k": "pvchart", "digits": 387}]),
    ],
    "wedo": [
        N("In this problem we convert riyals and dirhams.", "QR 3 and 65 dh: 300 + 65 = 365 dh.", ["QR 3 = 300 dh.", "Add 65.", "365 dh."],
          "Frame: “QR 3 and 65 dh = 365 dh.”", "Build it with 3 notes and coins.", "Writing 3,065 dh. Response: “How many dirhams in QR 3?”",
          tools=[C((1, 1, 1), (50, 10, 5))]),
        N("In this problem the dirhams are less than 10.", "405 dh = 400 dh + 5 dh = QR 4 and 5 dh. There are 0 tens, so it is 5 dh, not 50 dh.",
          ["Split: 400 + 5.", "400 dh = QR 4.", "QR 4 and 5 dh."], "Frame: “405 dh is QR 4 and 5 dh.”", "Use a place value chart: hundreds, tens, ones.",
          "Writing QR 4 and 50 dh. Response: “How many tens in 405?”", tools=[{"k": "pvchart", "cols": ["H", "T", "O"], "digits": 405}]),
        N("In this problem we choose the equal amount.", "250 dh = 200 dh + 50 dh = QR 2 and 50 dh.", ["Split: 200 + 50.", "QR 2 and 50 dh.", "Circle b)."],
          "Read each choice aloud.", "Build 250 dh with coins; group 100s.", "Circling QR 25. Response: “QR 25 is 2,500 dh.”", tools=[CV((2, 25))]),
        N("In this problem we count coins.", "Count from the biggest coin: 160 dh. 100 dh is QR 1, so QR 1 and 60 dh.",
          ["50, 100.", "125, 150.", "160 dh.", "QR 1 and 60 dh."], "Frame: “I have ___ dh. That is QR ___ and ___ dh.”", "Move each coin as you count.",
          "Writing QR 160. Response: “How many hundreds in 160?”", tools=[C((), (50, 50, 25, 25, 10))]),
    ],
    "youdo": [
        N("In this problem we convert riyals to dirhams.", "6 riyals are 6 hundreds of dirhams.", ["QR 1 = 100 dh.", "QR 6 = 600 dh."],
          "Frame: “QR 6 = 600 dh.”", "Use a conversion table.", "Writing 60. Response: “Each riyal is 100.”", tell="“Each riyal is 100 dirhams.”", tools=[CV((1, 6))]),
        N("In this problem we convert riyals and dirhams.", "QR 5 = 500 dh, then add 40 dh.", ["QR 5 = 500 dh.", "+ 40 = 540 dh."],
          "Frame: “QR 5 and 40 dh = ___ dh.”", "Part-whole mat.", "Writing 545 (adds the coin count). Response: “Add the dirhams: 25 + 10 + 5.”",
          tell="“Riyals first. Then add the dirhams.”", tools=[C((5,), (25, 10, 5))]),
        N("In this problem we convert dirhams to riyals and dirhams.", "700 dh is QR 7; 24 dh stays: QR 7 and 24 dh.", ["Split 724: 700 + 24.", "700 dh = QR 7.", "QR 7 and 24 dh."],
          "Frame: “724 dh = QR 7 and 24 dh.”", "Use the part-whole model.", "Writing QR 72 and 4 dh. Response: “How many hundreds?”",
          tell="“Find the hundreds. They are the riyals.”", tools=[{"k": "pvchart", "digits": 724}]),
        N("In this problem we complete a table.", "Row 1: QR 2 and 30 dh = 230 dh. Row 2: 905 dh = 900 dh + 5 dh = QR 9 and 5 dh.",
          ["QR 2 = 200, + 30 = 230 dh.", "905 = 900 + 5.", "QR 9 and 5 dh."], "Frame: “QR ___ and ___ dh = ___ dh.”", "Do one row at a time; cover the other.",
          "Writing QR 9 and 50 dh. Response: “How many tens in 905?”", tell="“Watch the zero: 905 has 0 tens.”", tools=[CV((2, 9))]),
        N("In this problem we check a statement.", "QR 4 and 5 dh is 400 dh + 5 dh = 405 dh, not 450 dh.", ["QR 4 = 400 dh.", "+ 5 dh.", "405 dh. False."],
          "Frame: “It is false because ___.”", "Build QR 4 and 5 dh with notes and coins.", "Circling true. Response: “Is it 5 or 50 dirhams?”",
          tell="“Split it first. Then decide.”", tools=[{"k": "pvchart", "cols": ["H", "T", "O"], "digits": 405}]),
        N("In this problem we circle all that apply.", "120 dh = 100 dh + 20 dh = QR 1 and 20 dh. More than 1 answer is right.",
          ["QR 12: no (1,200 dh).", "100 dh + 20 dh: yes.", "QR 1 and 20 dh: yes.", "QR 1 and 2 dh: no (102 dh)."], "Frame: “___ is equal because ___.”",
          "Convert each to dirhams.", "Circling only 1. Response: “Check every amount.”", tell="“Change each to dirhams. Circle all that match.”", tools=[CV((1, 12))]),
        N("In this problem Ali has a note and coins.", "Two steps: convert 250 dh to QR 2 and 50 dh, then add QR 3.", ["250 dh = QR 2 and 50 dh.", "QR 3 + QR 2 = QR 5. Keep 50 dh.", "QR 5 and 50 dh."],
          "Frame: “Step 1: 250 dh = QR ___ and ___ dh. Step 2: ___ in all.”", "Use the grid for the 2 steps.", "Writing QR 253. Response: “Change dirhams to riyals first.”",
          tell="“Same unit first. Then add.”", reveals="Converts before adding.", tools=[C((1, 1, 1), (50, 50, 50, 50, 50))]),
        N("In this problem we order amounts.", "Change all to dirhams: 315, 350, 305. Then order.", ["QR 3 and 50 dh = 350 dh.", "QR 3 and 5 dh = 305 dh.", "305, 315, 350."],
          "Frame: “___ is the smallest.”", "Write each in dirhams on the grid.", "Putting QR 3 and 50 dh first (the 3 is small). Response: “Change to dirhams first.”",
          tell="“Make them all dirhams. Then order.”", reveals="Compares in one unit. Skip if overloaded.", tools=[CV((3,))]),
    ],
    "exit": [
        N("In this problem we convert to dirhams.", "365 dh.", ["QR 3 = 300 dh.", "+ 65."], "Read the question aloud.", "Read aloud.",
          "Writing 3,065 dh. Note it; do not correct now.", reveals="Riyals to dirhams."),
        N("In this problem we convert to riyals and dirhams.", "QR 4 and 58 dh.", ["400 dh = QR 4.", "58 dh."], "Read the question aloud.", "Read aloud.",
          "Writing QR 45 and 8 dh. Note it for tomorrow.", reveals="Dirhams to riyals and dirhams."),
    ],
})
keep_amounts(L)

# ---------- 27 Nov gap fix: warm-up box notes, a support card on every problem (defs/_g3gap.py)
from defs._g3gap import done, S, W, wmul, wadd, PV, MON, CLK, NL, PW  # noqa: E402

CONV = lambda *rows: {"k": "convert", "from": "riyals", "to": "dirhams", "factor": 100, "rows": list(rows)}


def coins_for(d):
    out = []
    for c in (50, 25, 10, 5, 1):
        while d >= c: out.append(c); d -= c
    return out


def r2d(r, d=0):
    """support card: riyals (and dirhams) to dirhams."""
    t = r * 100 + d
    a = f"QR {r} and {d} dh" if d else f"QR {r}"
    return S([f"Lay {r} play QR 1 note{'s' if r > 1 else ''}" + (f" and {d} dh in coins." if d else "."), f"Each note is 100 dh: count in hundreds to {r * 100}." + (f" Count on the coins: {t}." if d else ""), f"{a} = {t} dh."],
             [f"Draw an H T O chart. {r} in the hundreds" + (f", then {d} as tens and ones." if d else ", 0 tens, 0 ones."), f"Read it: {t} dh."],
             "“Each riyal is 100 dirhams.”", [MON([1] * r, coins_for(d)), PV(t, ["H", "T", "O"])])


def d2r(t):
    r, d = divmod(t, 100)
    return S([f"Count out {t} dh in coins.", f"Make piles of 100 dh. Swap each pile for a QR 1 note: {r} notes.", f"{d} dh are left: QR {r} and {d} dh."],
             [f"Draw a part-whole model: {t} dh = {r * 100} dh + {d} dh.", f"{r * 100} dh is QR {r}."], "“Every 100 dirhams makes 1 riyal.”",
             [PW(f"{t} dh", [f"{r * 100} dh", f"{d} dh"]), PV(t, ["H", "T", "O"])])


done(L, warm=[
    wmul(9, 6),
    W("In this box we read the time 7:45.", ["The hour hand is between 7 and 8: 7.", "The minute hand is on 9: count in 5s to 45.", "7:45."],
      "Read the hour, then the minutes past.", "Frame: “It is ___ : ___.”", "Set a real clock to 7:45 and count the minutes in 5s.",
      "Writing 8:45 (reads the nearer number). Response: “Has the hour hand reached 8 yet?”", [CLK("7:45")],
      S(["Set a real clock to 7:45.", "Count the minute hand in 5s: 45. The hour hand has not reached 8: 7."], ["Draw a clock. Write 5, 10 … 45 to the 9.", "Write 7:45."],
        "“Hour first. Then the minutes past.”", [CLK("7:45")])),
    W("In this box we round 68 to the nearest 10.", ["68 is between 60 and 70.", "The ones digit is 8: 5 or more rounds up.", "70."],
      "Find the 2 tens on each side. Which is nearer?", "Frame: “68 is nearer ___.”", "Use a number line from 60 to 70.",
      "Writing 60. Response: “Is 68 past halfway, 65?”", [NL(60, 70, 1, labels="ends", marks=[68])],
      S(["Make a floor line from 60 to 70. Stand on 68.", "Walk to the nearer end: 70."], ["Draw the line. Mark the halfway 65.", "68 is past halfway: round up."],
        "“68 is nearer 70.”", [NL(60, 70, 1, labels="ends", marks=[65, 68])])),
    wadd(435, 287),
], sup={
    "prereq": [
        S(["Build 522 with base 10: 5 hundreds, 2 tens, 2 ones.", "Take away the 5 hundreds. What is left? 22."], ["Draw a part-whole model: 522 = 500 + ?.", "Write the tens and ones: 22."], "“522 is 500 and 22.”", [PW(522, [500, "?"]), PV(522)]),
        S(["Build 300 with hundred flats.", "Count the flats: 3."], ["Draw 300 in an H T O chart.", "3 is in the hundreds."], "“300 is 3 hundreds.”", [PV(300)]),
        S(["Put a QR 1 note next to 2 coins of 50 dh.", "They are worth the same."], ["Draw the note. Write = 100 dh.", "Draw 2 coins of 50 dh: 50 + 50 = 100."], "“100 dirhams make 1 riyal.”", [MON([1], [50, 50])]),
    ],
    "ido": [r2d(4), r2d(2, 15), d2r(387)],
    "wedo": [
        r2d(3, 65), d2r(405),
        S(["Count out 250 dh in coins.", "Make piles of 100 dh: 2 piles and 50 dh left.", "250 dh = QR 2 and 50 dh."], ["Draw 250 in an H T O chart.", "2 hundreds is QR 2. 50 is left."],
          "“Every 100 dirhams makes 1 riyal.”", [CONV(2, 25), PV(250, ["H", "T", "O"])]),
        S(["Lay the coins: 50, 50, 25, 25, 10.", "Count on: 50, 100, 125, 150, 160 dh.", "100 dh is QR 1: QR 1 and 60 dh."], ["Draw the coins. Write the running total under each.", "Split 160 into 100 and 60."],
          "“Count the big coins first.”", [MON([], [50, 50, 25, 25, 10])]),
    ],
    "youdo": [
        r2d(6), r2d(5, 40), d2r(724),
        S(["Make QR 2 and 30 dh with play money. Count in dirhams: 230.", "Count out 905 dh in coins. Make piles of 100 dh: 9 piles and 5 dh left."], ["Draw 230 and 905 in an H T O chart.", "Hundreds are riyals. Tens and ones are dirhams."],
          "“The hundreds are the riyals.”", [CONV(2, 9), PV(905, ["H", "T", "O"])]),
        S(["Make QR 4 and 5 dh: 4 notes and one 5 dh coin.", "Count: 400, then 5 more: 405, not 450."], ["Draw 405 in an H T O chart.", "5 dh is 5 ones. The tens are 0."],
          "“5 dirhams is 5 ones, not 5 tens.”", [PV(405, ["H", "T", "O"]), PV(450, ["H", "T", "O"])]),
        S(["Make 120 dh with coins. Make each card's amount.", "Put the matching piles together: 100 dh + 20 dh and QR 1 and 20 dh."], ["Write each card in dirhams: 1,200, 120, 120, 102.", "Circle the cards that say 120."],
          "“Change each amount to dirhams. Then compare.”", [CONV(1, 12), PV(120, ["H", "T", "O"])]),
        S(["Lay 3 QR 1 notes and 250 dh in coins.", "Make piles of 100 dh from the coins: QR 2 and 50 dh.", "3 + 2 = 5 riyals. QR 5 and 50 dh."], ["Draw a bar: QR 3 and 250 dh.", "Change 250 dh to QR 2 and 50 dh. Add the riyals."],
          "“Change the dirhams to riyals first.”", [MON([1, 1, 1], [50, 50, 50, 50, 50]), PV(550, ["H", "T", "O"])]),
        S(["Write each amount in dirhams: 315, 350, 305.", "Make each with play money and line them up."], ["Draw the 3 numbers in an H T O chart, one under the other.", "Hundreds the same. Compare the tens: 0, 1, 5."],
          "“Change them all to dirhams. Then compare.”", [CONV(3), NL(300, 360, 10, labels="all", marks=[305, 315, 350])]),
    ],
    "exit": [r2d(3, 65), d2r(458)],
})

# ---------- best tools (G3 best-tools wave, 27 Nov; handoff/team/BESTTOOLS.md) ----------
# Each problem's 2-3 best tools, best first, pre-loaded with its own numbers (rank 1 = the model that shows the
# problem's structure; planned tools show as coming soon, at least one built tool in every row), then the Visual /
# concrete support card's (concrete_tool, visual_tool). Called last, after any no_slash / post-processing.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "array", "rows": 9, "cols": 6, "showTotal": True}, {"k": "countingstick", "step": 6, "ask": [9]}, {"k": "multchart", "col": 6, "hit": [9, 6]}],
        [{"k": "clock", "time": "7:45"}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "all", "marks": [{"at": 45, "show": "?", "answer": 45}], "label": "Minutes past the hour"}, {"k": "countingstick", "step": 5, "ask": [9]}],
        [{"k": "numberline", "from": 60, "to": 70, "step": 1, "labels": "ends", "marks": [68]}, {"k": "zoomline", "n": 68, "from": 60, "to": 70, "showHalf": True}, {"k": "pvchart", "cols": ["T", "O"], "digits": 68}],
        [{"k": "base10", "a": 435, "b": 287, "op": "+", "cols": ["H", "T", "O"]}, {"k": "column", "op": "+", "a": 435, "b": 287, "mode": "steps"}, {"k": "pvchart", "digits": 722}],
    ],
    "prereq": [
        [{"k": "pvchart", "digits": 522}, {"k": "partwhole", "whole": 522, "parts": [500, "?"]}, {"k": "base10", "a": 522, "op": "show", "cols": ["H", "T", "O"]}],
        [{"k": "pvchart", "digits": 300}, {"k": "base10", "a": 300, "op": "show", "cols": ["H", "T", "O"]}, {"k": "arrowcards", "n": 300, "split": True}],
        [{"k": "coins", "bills": [1], "coins": [50, 50], "grade": 3}, {"k": "doublenumberline", "top": {"from": 0, "to": 2, "step": 1, "label": "QR"}, "bottom": {"from": 0, "to": 200, "step": 100, "label": "dh"}, "pairs": [[2, "?"]], "answers": [200]}, {"k": "numberline", "from": 0, "to": 200, "step": 10, "labels": "ends", "jumps": [[0, 100, "+100"], [100, 150, "+50"], [150, 200, "+50"]], "label": "dh"}],
    ],
    "ido": [
        [{"k": "coins", "bills": [1, 1, 1, 1], "coins": [], "grade": 3}, {"k": "doublenumberline", "top": {"from": 0, "to": 4, "step": 1, "label": "QR"}, "bottom": {"from": 0, "to": 400, "step": 100, "label": "dh"}, "pairs": [[4, "?"]], "answers": [400]}, {"k": "pvchart", "digits": 400, "cols": ["H", "T", "O"]}],
        [{"k": "coins", "bills": [1, 1], "coins": [10, 5], "grade": 3}, {"k": "doublenumberline", "top": {"from": 0, "to": 3, "step": 1, "label": "QR"}, "bottom": {"from": 0, "to": 300, "step": 100, "label": "dh"}, "pairs": [["QR 2 and 15 dh", "?"]], "answers": [215]}, {"k": "numberline", "from": 0, "to": 220, "step": 10, "labels": "ends", "jumps": [[0, 100, "+100"], [100, 200, "+100"], [200, 210, "+10"], [210, 215, "+5"]], "label": "dh"}],
        [{"k": "pvchart", "digits": 387}, {"k": "partwhole", "whole": "387 dh", "parts": ["300 dh", "87 dh"]}, {"k": "base10", "a": 387, "op": "show", "cols": ["H", "T", "O"]}],
    ],
    "wedo": [
        [{"k": "coins", "bills": [1, 1, 1], "coins": [50, 10, 5], "grade": 3}, {"k": "doublenumberline", "top": {"from": 0, "to": 4, "step": 1, "label": "QR"}, "bottom": {"from": 0, "to": 400, "step": 100, "label": "dh"}, "pairs": [["QR 3 and 65 dh", "?"]], "answers": [365]}, {"k": "numberline", "from": 0, "to": 400, "step": 100, "labels": "ends", "jumps": [[0, 100, "+100"], [100, 200, "+100"], [200, 300, "+100"], [300, 350, "+50"], [350, 360, "+10"], [360, 365, "+5"]], "label": "dh"}],
        [{"k": "pvchart", "cols": ["H", "T", "O"], "digits": 405}, {"k": "partwhole", "whole": "405 dh", "parts": ["400 dh", "5 dh"]}, {"k": "base10", "a": 405, "op": "show", "cols": ["H", "T", "O"]}],
        [{"k": "convert", "from": "riyals", "to": "dirhams", "factor": 100, "rows": [2, 25]}, {"k": "doublenumberline", "top": {"from": 0, "to": 12, "step": 1, "label": "QR"}, "bottom": {"from": 0, "to": 1200, "step": 100, "label": "dh"}}, {"k": "pvchart", "digits": 250, "cols": ["H", "T", "O"]}],
        [{"k": "coins", "bills": [], "coins": [50, 50, 25, 25, 10], "grade": 3}, {"k": "numberline", "from": 0, "to": 160, "step": 10, "labels": "ends", "jumps": [[0, 50, "+50"], [50, 100, "+50"], [100, 125, "+25"], [125, 150, "+25"], [150, 160, "+10"]], "label": "dh"}],
    ],
    "youdo": [
        [{"k": "convert", "from": "riyals", "to": "dirhams", "factor": 100, "rows": [1, 6]}, {"k": "doublenumberline", "top": {"from": 0, "to": 6, "step": 1, "label": "QR"}, "bottom": {"from": 0, "to": 600, "step": 100, "label": "dh"}}, {"k": "coins", "bills": [1, 1, 1, 1, 1, 1], "coins": [], "grade": 3}],
        [{"k": "coins", "bills": [5], "coins": [25, 10, 5], "grade": 3}, {"k": "doublenumberline", "top": {"from": 0, "to": 6, "step": 1, "label": "QR"}, "bottom": {"from": 0, "to": 600, "step": 100, "label": "dh"}, "pairs": [["QR 5 and 40 dh", "?"]], "answers": [540]}, {"k": "numberline", "from": 0, "to": 600, "step": 100, "labels": "ends", "jumps": [[0, 500, "+500"], [500, 525, "+25"], [525, 535, "+10"], [535, 540, "+5"]], "label": "dh"}],
        [{"k": "pvchart", "digits": 724}, {"k": "partwhole", "whole": "724 dh", "parts": ["700 dh", "24 dh"]}, {"k": "base10", "a": 724, "op": "show", "cols": ["H", "T", "O"]}],
        [{"k": "convert", "from": "riyals", "to": "dirhams", "factor": 100, "rows": [2, 9]}, {"k": "doublenumberline", "top": {"from": 0, "to": 9, "step": 1, "label": "QR"}, "bottom": {"from": 0, "to": 900, "step": 100, "label": "dh"}}, {"k": "pvchart", "digits": 905, "cols": ["H", "T", "O"]}],
        [{"k": "pvchart", "cols": ["H", "T", "O"], "digits": 405}, {"k": "base10", "a": 405, "op": "show", "cols": ["H", "T", "O"]}, {"k": "arrowcards", "n": 405, "split": True}],
        [{"k": "convert", "from": "riyals", "to": "dirhams", "factor": 100, "rows": [1, 12]}, {"k": "doublenumberline", "top": {"from": 0, "to": 12, "step": 1, "label": "QR"}, "bottom": {"from": 0, "to": 1200, "step": 100, "label": "dh"}}, {"k": "pvchart", "digits": 120, "cols": ["H", "T", "O"]}],
        [{"k": "coins", "bills": [1, 1, 1], "coins": [50, 50, 50, 50, 50], "grade": 3}, {"k": "doublenumberline", "top": {"from": 0, "to": 6, "step": 1, "label": "QR"}, "bottom": {"from": 0, "to": 600, "step": 100, "label": "dh"}, "pairs": [["QR 3 and 250 dh", "?"]], "answers": [550]}, {"k": "pvchart", "digits": 550, "cols": ["H", "T", "O"]}],
        [{"k": "convert", "from": "riyals", "to": "dirhams", "factor": 100, "rows": [3]}, {"k": "doublenumberline", "top": {"from": 0, "to": 3, "step": 1, "label": "QR"}, "bottom": {"from": 0, "to": 300, "step": 100, "label": "dh"}}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 305}],
    ],
    "exit": [
        [{"k": "coins", "bills": [1, 1, 1], "coins": [50, 10, 5], "grade": 3}, {"k": "doublenumberline", "top": {"from": 0, "to": 4, "step": 1, "label": "QR"}, "bottom": {"from": 0, "to": 400, "step": 100, "label": "dh"}, "pairs": [["QR 3 and 65 dh", "?"]], "answers": [365]}, {"k": "numberline", "from": 0, "to": 400, "step": 100, "labels": "ends", "jumps": [[0, 100, "+100"], [100, 200, "+100"], [200, 300, "+100"], [300, 350, "+50"], [350, 360, "+10"], [360, 365, "+5"]], "label": "dh"}],
        [{"k": "partwhole", "whole": "458 dh", "parts": ["400 dh", "58 dh"]}, {"k": "barmodel", "mode": "partwhole", "whole": "458 dh", "parts": ["400 dh", "58 dh"]}, {"k": "arrowcards", "n": 458, "split": True}],
    ],
})
set_support_tools(L, {
    "warm": [
        ({"k": "array", "rows": 9, "cols": 6, "showTotal": True}, {"k": "array", "rows": 9, "cols": 6, "showTotal": True}),
        ({"k": "clock", "time": "7:45"}, {"k": "clock", "time": "7:45"}),
        ({"k": "numberline", "from": 60, "to": 70, "step": 1, "labels": "ends", "marks": [68]}, {"k": "numberline", "from": 60, "to": 70, "step": 1, "labels": "ends", "marks": [68]}),
        ({"k": "base10", "a": 435, "b": 287, "op": "+", "cols": ["H", "T", "O"]}, {"k": "pvchart", "digits": 722}),
    ],
    "prereq": [
        ({"k": "partwhole", "whole": 522, "parts": [500, "?"]}, {"k": "partwhole", "whole": 522, "parts": [500, "?"]}),
        ({"k": "base10", "a": 300, "op": "show", "cols": ["H", "T", "O"]}, {"k": "pvchart", "digits": 300}),
        ({"k": "coins", "bills": [1], "coins": [50, 50], "grade": 3}, {"k": "doublenumberline", "top": {"from": 0, "to": 2, "step": 1, "label": "QR"}, "bottom": {"from": 0, "to": 200, "step": 100, "label": "dh"}, "pairs": [[2, "?"]], "answers": [200]}),
    ],
    "ido": [
        ({"k": "coins", "bills": [1, 1, 1, 1], "coins": [], "grade": 3}, {"k": "pvchart", "digits": 400, "cols": ["H", "T", "O"]}),
        ({"k": "coins", "bills": [1, 1], "coins": [10, 5], "grade": 3}, {"k": "pvchart", "digits": 215, "cols": ["H", "T", "O"]}),
        ({"k": "partwhole", "whole": "387 dh", "parts": ["300 dh", "87 dh"]}, {"k": "partwhole", "whole": "387 dh", "parts": ["300 dh", "87 dh"]}),
    ],
    "wedo": [
        ({"k": "coins", "bills": [1, 1, 1], "coins": [50, 10, 5], "grade": 3}, {"k": "pvchart", "digits": 365, "cols": ["H", "T", "O"]}),
        ({"k": "partwhole", "whole": "405 dh", "parts": ["400 dh", "5 dh"]}, {"k": "partwhole", "whole": "405 dh", "parts": ["400 dh", "5 dh"]}),
        ({"k": "convert", "from": "riyals", "to": "dirhams", "factor": 100, "rows": [2, 25]}, {"k": "pvchart", "digits": 250, "cols": ["H", "T", "O"]}),
        ({"k": "coins", "bills": [], "coins": [50, 50, 25, 25, 10], "grade": 3}, {"k": "numberline", "from": 0, "to": 160, "step": 10, "labels": "ends", "jumps": [[0, 50, "+50"], [50, 100, "+50"], [100, 125, "+25"], [125, 150, "+25"], [150, 160, "+10"]], "label": "dh"}),
    ],
    "youdo": [
        ({"k": "coins", "bills": [1, 1, 1, 1, 1, 1], "coins": [], "grade": 3}, {"k": "pvchart", "digits": 600, "cols": ["H", "T", "O"]}),
        ({"k": "coins", "bills": [5], "coins": [25, 10, 5], "grade": 3}, {"k": "pvchart", "digits": 540, "cols": ["H", "T", "O"]}),
        ({"k": "partwhole", "whole": "724 dh", "parts": ["700 dh", "24 dh"]}, {"k": "partwhole", "whole": "724 dh", "parts": ["700 dh", "24 dh"]}),
        ({"k": "convert", "from": "riyals", "to": "dirhams", "factor": 100, "rows": [2, 9]}, {"k": "pvchart", "digits": 905, "cols": ["H", "T", "O"]}),
        ({"k": "pvchart", "digits": 405, "cols": ["H", "T", "O"]}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 405}),
        ({"k": "convert", "from": "riyals", "to": "dirhams", "factor": 100, "rows": [1, 12]}, {"k": "doublenumberline", "top": {"from": 0, "to": 12, "step": 1, "label": "QR"}, "bottom": {"from": 0, "to": 1200, "step": 100, "label": "dh"}}),
        ({"k": "coins", "bills": [1, 1, 1], "coins": [50, 50, 50, 50, 50], "grade": 3}, {"k": "doublenumberline", "top": {"from": 0, "to": 6, "step": 1, "label": "QR"}, "bottom": {"from": 0, "to": 600, "step": 100, "label": "dh"}, "pairs": [["QR 3 and 250 dh", "?"]], "answers": [550]}),
        ({"k": "convert", "from": "riyals", "to": "dirhams", "factor": 100, "rows": [3]}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 305}),
    ],
    "exit": [
        ({"k": "coins", "bills": [1, 1, 1], "coins": [50, 10, 5], "grade": 3}, {"k": "pvchart", "digits": 365, "cols": ["H", "T", "O"]}),
        ({"k": "partwhole", "whole": "458 dh", "parts": ["400 dh", "58 dh"]}, {"k": "partwhole", "whole": "458 dh", "parts": ["400 dh", "58 dh"]}),
    ],
})

# Picture fixes G3 (Tim, 4 Dec: clocks): every analog clock prints at least 3.5 cm across (defs/_pic_size.py).
from defs._pic_size import clocks_on_paper as _clocks  # noqa: E402
_clocks(L)
