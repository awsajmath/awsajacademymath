"""Grade 1 · Make a pound (site title), taught in Qatari money as "make QR 1".
Sources: WRM Y2 Spring Block 1 (Money) Step 8 teaching slides and its Guide D teaching guide (Curriculum Hub).
100 dirhams make 1 riyal (100 dh = QR 1). Make QR 1 with equal coins (10 × 10 dh, 4 × 25 dh, 2 × 50 dh) and with mixed
coins, and find how much more makes QR 1 with bonds to 100 and by counting on along a number line (to the next ten
first). Plain dirham coins (1, 5, 10, 25, 50 dh) and a plain QR 1 note, no real designs. Test formats: 3-option
multiple choice, true or false with "Explain", a 2-step word problem with a working grid. Year build yb41 (24 Nov)."""
import svg
from defs._yb41 import (N, attach, finish_warm, guide, gd, finish, vis, big, fr, frs, choices, TF, wq, Wm, calc, nc, lines,
                        mc, money_svg, coins_svg, notes_svg, T, INK, row_of)  # noqa: F401
from defs._k_w09 import trk

C = lambda *v: coins_svg(list(v))


def jline(lo, hi, stops, labels=None, unit=None, fs=24, W=560):
    """a number line from lo to hi with tick marks at `stops` (between lo and hi) and an orange jump arc between each
    pair of marks. labels: one per jump ("+2", "+40", None = an empty box to write in); a stop given as None in
    `stops` is shown as an empty box under its tick (to write the number)."""
    pts = [lo] + list(stops) + [hi]
    vals = [p for p in pts if p is not None]
    span = hi - lo
    x0, y0 = 30, 124
    # place a None stop halfway between its neighbors
    filled = []
    for i, p in enumerate(pts):
        if p is None:
            a = pts[i - 1]; b = next(q for q in pts[i + 1:] if q is not None)
            p = (a + b) / 2
        filled.append(p)
    wts = [max(filled[i + 1] - filled[i], span * 0.3) for i in range(len(filled) - 1)]
    pos, x = [x0], x0
    for wt in wts:
        x += wt / sum(wts) * (W - 2 * x0); pos.append(x)
    b = f'<line x1="{x0-10}" y1="{y0}" x2="{W-x0+10}" y2="{y0}" stroke="{INK}" stroke-width="3"/>'
    for i, (p, x) in enumerate(zip(pts, pos)):
        b += f'<line x1="{x:.1f}" y1="{y0-14}" x2="{x:.1f}" y2="{y0+14}" stroke="{INK}" stroke-width="3"/>'
        if p is None:
            b += f'<rect x="{x-30:.1f}" y="{y0+20}" width="60" height="40" fill="white" stroke="{INK}" stroke-width="2"/>'
        else:
            b += T(x, y0 + 44, p, fs)
    for i in range(len(pts) - 1):
        xa, xb = pos[i], pos[i + 1]
        xm, top = (xa + xb) / 2, y0 - 16 - min(52, (xb - xa) * 0.35)
        b += f'<path d="M{xa:.1f},{y0-10} Q{xm:.1f},{top - 18:.1f} {xb:.1f},{y0-10}" fill="none" stroke="#e07a1f" stroke-width="4" data-cell="0"/>'
        b += f'<polygon points="{xb-9:.1f},{y0-20} {xb+3:.1f},{y0-8} {xb-12:.1f},{y0-6}" fill="#e07a1f"/>'
        lab = (labels or [None] * (len(pts) - 1))[i]
        if lab is None:
            b += f'<rect x="{xm-30:.1f}" y="{top-48:.1f}" width="60" height="38" fill="white" stroke="{INK}" stroke-width="2"/>'
        else:
            b += T(xm, top - 20, lab, fs, fill="#b35a00")
    out = svg._svg(W, y0 + 60, b)
    return out.replace('<svg ', '<svg data-write="1" ', 1) if (None in pts or labels is None or None in labels) else nc(out)


WARM4 = [
    calc("7 + 3 =", "10", "Bonds to 10", "fluency"),
    Wm(wq("Count in 10s.", trk([40, 50, 60, None, None], cell=64, h=60, fs=30)), "70, 80", "Count in 10s: 40, 50, 60, ___, ___", "Count in 10s", "last term"),
    Wm(wq("How much money?", C(10, 10, 5, 1)) + fr("{B} dh"), "26 dh", "How much money? 10 dh, 10 dh, 5 dh, 1 dh", "Count money", "last week"),
    Wm(big("30 + {B} = 100"), "70", "30 + ___ = 100", "Bonds to 100", "last month"),
]

L = dict(
    id="G1_Make_a_pound", warm_h=30, check_h=46,
    tools=["coins", "numberline", "hundred", "partwhole"],
    grade="Grade 1",
    title="Make a riyal",
    slug="g1-make-a-pound",  # old title "Make a pound": the slug keeps the live URL
    ican="I can make 1 riyal with coins. 100 dirhams make QR 1.",
    ccss="2.MD.C.8",
    wrm="WRM Year 2 · Spring Block 1 · Step 8",
    prereq=[
        dict(q=big("6 + {B} = 10"), a="4", slide="6 + ___ = 10"),
        dict(q=big("60 + {B} = 100"), a="40", slide="60 + ___ = 100"),
        dict(q=wq("How much money?", C(25, 10, 10)) + fr("{B} dh"), a="45 dh", slide="How much money? 25 dh, 10 dh, 10 dh"),
    ],
    intro=dict(
        vocab=[("riyal", "QR 1 is 100 dirhams"), ("equal to", "the same value"), ("how much more", "what we still need")],
        svg=row_of([C(50, 50), notes_svg([1], w=110, h=62)], 60),
        rule="100 dirhams is equal to QR 1. Coins that make 100 dh make 1 riyal.",
        stem="___ dh is equal to QR 1. I need ___ more to make QR 1.",
    ),
    ido=[
        dict(prompt="Count the coins. Do they make QR 1?", svg=C(10, 10, 10, 10, 10, 10, 10, 10, 10, 10),
             work=fr("{B} dh") + choices(["Yes, QR 1", "No"]), a="100 dh. Yes, it makes QR 1.",
             notes="Count in 10s: 10, 20, ... 100. 100 dirhams is equal to QR 1."),
        dict(prompt="Lina has 32 dh. How much more does she need to make QR 1?", svg=jline(32, 100, [40], ["+8", "+60"]),
             work=fr("32 dh + {B} dh = 100 dh"), a="68 dh",
             notes="Count on to the next ten first: 32 to 40 is 8. Then 40 to 100 is 60. 8 and 60 make 68 dh."),
    ],
    wedo=[
        dict(prompt="How many 25 dh coins make QR 1?", svg=C(25, 25, 25, 25), work=fr("{B} coins"), a="4 coins",
             notes="Count in 25s: 25, 50, 75, 100. 4 coins make 100 dh: QR 1."),
        dict(prompt="Find how much more to make QR 1.", svg=C(50, 10, 10), work=fr("70 dh + {B} dh = 100 dh"), a="30 dh",
             notes="50, 60, 70. 7 and 3 make 10, so 70 and 30 make 100. 30 dh more."),
        dict(prompt="Count on to find how much more makes QR 1.", svg=jline(56, 100, [60], [None, None]), work=fr("56 dh + {B} dh = 100 dh"), a="44 dh",
             notes="56 to 60 is 4. 60 to 100 is 40. 4 and 40 make 44 dh."),
        dict(prompt="True or false? 50 dh + 25 dh + 25 dh is equal to QR 1. Explain.", svg=C(50, 25, 25),
             work=TF + fr("I know because ___.") + lines(1), a="True. 50 + 25 + 25 = 100 dh = QR 1.",
             notes="50 and 25 make 75. 75 and 25 make 100. 100 dh is QR 1. True."),
    ],
    youdo=[
        dict(stars=1, prompt="How many 50 dh coins make QR 1?", svg=C(50, 50), work=fr("{B} coins"), a="2 coins"),
        dict(stars=1, prompt="Complete the number bond.", work=fr("20 dh + {B} dh = 100 dh"), a="80 dh"),
        dict(stars=1, prompt="Count the coins. Circle the answer.", svg=C(25, 25, 25, 10, 10, 5), work=choices(["90 dh", "100 dh", "110 dh"]), a="100 dh"),
        dict(stars=2, prompt="Count on to find how much more makes QR 1.", svg=jline(45, 100, [50], [None, None]), work=fr("45 dh + {B} dh = 100 dh"), a="55 dh"),
        dict(stars=2, prompt="Which coins make QR 1? Circle.",
             work=mc(["50 dh, 25 dh, 10 dh", "50 dh, 25 dh, 25 dh", "25 dh, 25 dh, 10 dh"]), a="b) 50 dh, 25 dh, 25 dh"),
        dict(stars=2, prompt="Sami has 64 dh. How much more does he need to make QR 1?", work=fr("64 dh + {B} dh = 100 dh"), a="36 dh"),
        dict(stars=3, prompt="Draw coins to make QR 1. Use 3 coins.", svg=nc(svg._svg(420, 120, '<rect x="4" y="4" width="412" height="112" rx="10" fill="white" stroke="#222" stroke-width="2" stroke-dasharray="8 6"/>')).replace('<svg ', '<svg data-write="1" ', 1),
             a="50 dh, 25 dh, 25 dh"),
        dict(stars=3, prompt="Omar has 57 dh. He wants to buy 2 balls. Each ball costs QR 1. How much more money does he need?",
             work=True, multistep=True, a="43 dh to make QR 1, then QR 1 more: QR 1 and 43 dh"),
    ],
    exit=[
        dict(wide=True, prompt="How many 10 dh coins make QR 1?", svg=C(10), work=fr("{B} coins"), a="10 coins"),
        dict(wide=True, prompt="Ben has 58 dh. How much more does he need to make QR 1?", work=fr("58 dh + {B} dh = 100 dh"), a="42 dh"),
    ],
)
L["student_intro"] = "In this lesson we will make 1 riyal. 100 dirhams make QR 1."
finish_warm(L, WARM4, "Give a ten frame for box 1, a hundred square for box 2, play coins for box 3 and base 10 tens for box 4.")

L["guide_src"] = "Guide D · WRM Y2 · Spring · Block 1 · Step 8 · Make a pound (taught as make QR 1)"
L["guide_url"] = "https://drive.google.com/file/d/1ghhtARWYyol5DiNvWM8WC7USJlzj3qyf/view"
L["guide"] = guide(
    one="100 dirhams is equal to 1 riyal, so coins that total 100 dh make QR 1, and a number bond to 100 tells how much more we need: “I need ___ more to make QR 1.”",
    dnm="100 dh = QR 1. Count the value of the coins, not how many. Count on to the next ten first (32 to 40), then in tens to 100.",
    model="Coins that total 100 dh beside a QR 1 note; a bar with QR 1 as the whole; a number line to 100.",
    avoid="Writing QR 1 as “1 dh”; decimal points; counting each coin as 1.",
    strands=["bonds to 10 (fluency)", "count in 10s (last term)", "count money (last week)", "bonds to 100 (last month)"],
    checks=["6 + 4 = 10.", "60 + 40 = 100.", "25 + 10 + 10 = 45 dh."],
    gate="if bonds to 100 in tens are shaky, stop: 7 + 3 = 10, so 70 + 30 = 100, so 70 dh + 30 dh = 100 dh = QR 1 (TA pre-teach).",
    vocab=[("riyal", "QR 1 is 100 dirhams"), ("equal to", "the same value"), ("how much more", "what we still need")],
    words=["“How many dirhams make 1 riyal?”", "“Count the value, not the coins.”", "“Count on to the next ten first.”", "“How much more to make QR 1?”"],
    routine="Count the coins, say the total, find the bond to 100, say the stem.",
    route=["100 dh = QR 1 with 10 dh coins.", "Equal coins: 10 × 10 dh, 4 × 25 dh, 2 × 50 dh.", "Mixed coins that make QR 1.",
           "How much more: bonds to 100.", "Count on along a number line, to the next ten first."],
    ido_watch=["<b>Says 10 coins is 10 dh:</b> “What is each coin worth? Count in 10s.”", "<b>Jumps 32 to 100 in tens (and gets 70):</b> “Go to the next ten first: 40.”"],
    talk="Partner A puts out some coins. Partner B says how much more makes QR 1. Swap.",
    wedo_watch=["<b>Adds 30 to 70 and writes 100:</b> “What do we still need? The missing part.”", "<b>Says false for 3 coins:</b> “Count the value: 50, 75, 100.”"],
    stuck="Put the coins on a hundred square: cover up to the total, count the empty squares to 100.",
    indep="Check every student's first ★ problem within 2 minutes. Play coins and number lines on the tables. Read each question aloud.",
    skip="Protect: 100 dh = QR 1 and bonds to 100 in tens. Leave the 3 coins and the 2 balls problems until counting on is secure.",
    exits=["10 coins: knows 100 dh = QR 1.", "42 dh: counts on to QR 1 through the next ten."],
    show="Show 58 dh. “Is it 52 more? How do you know?” (58 to 60 is 2, 60 to 100 is 40: 42.)",
    stems="“___ dh is equal to QR 1.” “I need ___ more to make QR 1.” “There are ___ ___ dh coins in QR 1.”",
    support="Play dirham coins, a QR 1 note, a hundred square, number lines to 100, base 10 tens.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: riyal, equal to, how much more.",
                      point="100 dirhams have the same value as 1 riyal. A number bond to 100 shows how much more we need.",
                      ell="Hold up a QR 1 note and 10 coins of 10 dh: “equal to”. Students echo each word.",
                      student="“100 dh is equal to QR 1.” Rehearse: choral, partner, on your own.",
                      tier2="Lay 10 coins of 10 dh on a ten frame. Full frame: QR 1. Swap it for the note.",
                      watch="Students who think the note is worth more than 100 dh of coins. Response: “Count the coins. Same value.”")

CO = lambda coins=(), price=None, **k: {"k": "coins", "coins": list(coins), **({"price": price} if price else {}), **k}
NL = lambda a, b, j, step=10: {"k": "numberline", "from": a, "to": b, "step": step, "labels": "all", "jumps": j}
attach(L, {
    "prereq": [
        N("In this problem we find a bond to 10.", "6 and 4 make 10.", ["Start at 6.", "Count on to 10.", "4."], "Frame: “6 and 4 make 10.”",
          "Use a ten frame.", "Writing 16. Response: “What makes 10?”", tools=[{"k": "tenframe", "n": 6}]),
        N("In this problem we find a bond to 100.", "6 and 4 make 10, so 60 and 40 make 100.", ["6 + 4 = 10.", "So 60 + 40 = 100.", "40."], "Frame: “60 and 40 make 100.”",
          "Use base 10 tens.", "Writing 4. Response: “We are counting tens.”", tools=[NL(0, 100, [[60, 100, "+40"]])]),
        N("In this problem we count coins.", "Start with the greatest coin: 25, 35, 45.", ["Start at 25.", "Add 10: 35.", "Add 10: 45."], "Frame: “There are 45 dirhams.”",
          "Touch each coin and say its value.", "Writing 3 (the coins). Response: “What is each coin worth?”",
          stuck="Gate: if bonds to 100 are shaky, run the TA pre-teach first.", tools=[CO((25, 10, 10))]),
    ],
    "ido": [
        N("In this problem we count 10 coins.", "Each coin is worth 10 dh, so count in 10s to 100: QR 1.", ["Count in 10s.", "100 dh.", "100 dh = QR 1."],
          "Frame: “100 dh is equal to QR 1.”", "Lay coins on a ten frame.", "Writing 10. Response: “Count the value, not the coins.”",
          say="“How many dirhams make 1 riyal?”", student="“100 dh is equal to QR 1.”", tools=[CO((10,) * 10)]),
        N("In this problem we count on to QR 1.", "Go to the next ten first, then in tens: 8 and 60 make 68.", ["32 to 40: 8.", "40 to 100: 60.", "8 + 60 = 68."],
          "Frame: “I need 68 dh more.”", "Use a hundred square.", "Writing 78 or 70. Response: “Next ten first: 40.”",
          say="“How much more to make QR 1?”", student="“32 dh and 68 dh make QR 1.”", tools=[NL(30, 100, [[32, 40, "+8"], [40, 100, "+60"]], 2)]),
    ],
    "wedo": [
        N("In this problem we count 25 dh coins.", "25, 50, 75, 100: 4 coins make QR 1.", ["Count in 25s.", "Stop at 100.", "4 coins."], "Partner counts aloud.",
          "Use 4 play coins.", "Writing 25. Response: “How many coins?”", tools=[CO((25, 25, 25, 25))]),
        N("In this problem we find the missing part.", "7 and 3 make 10, so 70 and 30 make 100.", ["Count: 70 dh.", "70 + ? = 100.", "30 dh."], "Frame: “I need 30 dh more.”",
          "Use base 10 tens.", "Writing 100. Response: “What is missing?”", tools=[{"k": "partwhole", "whole": 100, "parts": [70, "?"]}]),
        N("In this problem we count on.", "56 to 60 is 4; 60 to 100 is 40; 44.", ["To 60: 4.", "To 100: 40.", "44 dh."], "Frame: “56 dh and 44 dh make QR 1.”",
          "Use a hundred square.", "Writing 54. Response: “60 to 100 is how many tens?”", tools=[NL(50, 100, [[56, 60, "+4"], [60, 100, "+40"]], 2)]),
        N("In this problem we test an idea.", "50 + 25 + 25 = 100, so it is QR 1: true.", ["50 + 25 = 75.", "75 + 25 = 100.", "True."], "Frame: “It is true because ___.”",
          "Count play coins.", "Saying false (only 3 coins). Response: “Count the value.”", reveals="Value, not the number of coins.", tools=[CO((50, 25, 25))]),
    ],
    "youdo": [
        N("In this problem we count 50 dh coins.", "50 and 50 make 100: 2 coins.", ["Count in 50s.", "50, 100.", "2 coins."], "Frame: “2 coins make QR 1.”",
          "Use play coins.", "Writing 50. Response: “How many coins?”", tell="“Count until you reach 100.”", tools=[CO((50, 50))]),
        N("In this problem we find a bond to 100.", "2 and 8 make 10, so 20 and 80 make 100.", ["2 + 8 = 10.", "20 + 80 = 100.", "80 dh."], "Frame: “20 and 80 make 100.”",
          "Use base 10 tens.", "Writing 8. Response: “Count in tens.”", tell="“Use your bonds to 10.”", tools=[NL(0, 100, [[20, 100, "+80"]])]),
        N("In this problem we count mixed coins.", "25, 50, 75, 85, 95, 100.", ["Start with the 25s.", "Then the 10s.", "Then 5: 100."], "Read each choice aloud.",
          "Touch each coin.", "Circling 110. Response: “Count again, greatest first.”", tell="“Start with the greatest coin.”", tools=[CO((25, 25, 25, 10, 10, 5))]),
        N("In this problem we count on to QR 1.", "45 to 50 is 5; 50 to 100 is 50; 55.", ["To 50: 5.", "To 100: 50.", "55 dh."], "Frame: “I need 55 dh more.”",
          "Use a hundred square.", "Writing 65. Response: “Next ten first.”", tell="“Jump to the next ten first.”", tools=[NL(40, 100, [[45, 50, "+5"], [50, 100, "+50"]], 5)]),
        N("In this problem we choose the coins.", "Add each set: only 50 + 25 + 25 makes 100.", ["a) 85.", "b) 100.", "c) 60.", "Circle b."], "Read each choice aloud.",
          "Build each set with coins.", "Circling a. Response: “Add them. Is it 100?”", tell="“Add each set. Find 100.”", tools=[CO((50, 25, 25))]),
        N("In this problem Sami counts on to QR 1.", "64 to 70 is 6; 70 to 100 is 30; 36.", ["To 70: 6.", "To 100: 30.", "36 dh."], "Frame: “Sami needs 36 dh more.”",
          "Draw a number line.", "Writing 46. Response: “64 to 70 is how many?”", tell="“Draw a number line.”", tools=[NL(60, 100, [[64, 70, "+6"], [70, 100, "+30"]], 2)]),
        N("In this problem we use 3 coins.", "Try the big coin first: 50, then 2 coins that make 50.", ["Draw 50 dh.", "50 more: 25 and 25.", "50 + 25 + 25 = 100."],
          "Frame: “50 dh, 25 dh and 25 dh make QR 1.”", "Give play coins to try.", "Drawing 4 coins. Response: “Use 3 coins.”",
          tell="“Start with the biggest coin.”", reveals="Makes QR 1 a new way. Skip if overloaded.", tools=[CO((50, 25, 25))]),
        N("In this problem Omar needs QR 2.", "Two steps: 57 to 100 is 43 dh (QR 1), then 1 more riyal.", ["57 to 60: 3.", "60 to 100: 40. 43 dh.", "Then QR 1 more.", "QR 1 and 43 dh."],
          "Frame: “He needs ___ to make QR 1. Then ___ more.”", "Draw 2 bars of QR 1.", "Stopping at 43 dh. Response: “He buys 2 balls.”",
          tell="“Step 1: make QR 1. Step 2: 1 more riyal.”", reveals="Plans 2 steps. Skip if overloaded.", tools=[NL(50, 100, [[57, 60, "+3"], [60, 100, "+40"]], 5)]),
    ],
    "exit": [
        N("In this problem we count 10 dh coins.", "10 coins.", ["Count in 10s to 100."], "Read the question aloud.", "Read aloud; no prompting.",
          "Writing 100. Note it.", reveals="Knows 100 dh = QR 1."),
        N("In this problem Ben counts on.", "58 to 60 is 2; 60 to 100 is 40; 42.", ["To 60: 2.", "To 100: 40."], "Read the question aloud.", "Read aloud.",
          "Writing 52. Note it for tomorrow.", reveals="Counts on through the next ten."),
    ],
})
from defs._yb19 import keep_amounts
keep_amounts(L)
finish(L)
