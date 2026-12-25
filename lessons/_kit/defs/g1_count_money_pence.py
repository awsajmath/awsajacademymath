"""Grade 1 · Count money - pence (site title "Count money - pence (US: dollars & cents)"), taught in dirhams.
Sources: WRM Y2 Spring Block 1 (Money) Step 1 teaching slides and its Guide D teaching guide (Curriculum Hub).
Pence become dirhams: plain gray coins marked 1 dh, 5 dh, 10 dh, 25 dh, 50 dh (lessons.coins_svg), no real designs.
A coin's value is what it is worth, not its size; count on in that value, the coin worth the most first.
CCSS test type added (gaps_by_lesson.md, MD test Q9, 2.MD.C.8): total a written list of coins with no picture.
Test formats: 4-option multiple choice, true or false with "Explain", column addition. Year build yb41 (24 Nov)."""
from defs._yb41 import (N, attach, finish_warm, guide, gd, finish, vis, big, fr, choices, TF, wq, Wm, calc, nc, lines,
                        labeled, coins_svg, named_rows, col_sum, row_of, rect_parts)  # noqa: F401
from defs._k_w09 import trk

import svg
from lessons import _COIN, COIN_FILL, _note
from defs._yb41 import F, INK

G = "Grade 1"


def C(*v, per=3, k=1.7, gap=16, nw=150, nh=80):
    """big plain coins (and QR notes for values of 100 or more, in whole riyals) in rows of `per`, so the picture is
    tall enough to fill its cell. Coins show "25 dh"."""
    items = []
    for x in v:
        if x >= 100: items.append(("n", x // 100, nw, nh))
        else:
            r = _COIN.get(x, 30) * k
            items.append(("c", x, 2 * r, 2 * r))
    rows = [items[i:i + per] for i in range(0, len(items), per)]
    b, y, W = "", 4, 0
    for row in rows:
        h = max(it[3] for it in row)
        x = 4
        for kind, val, w, hh in row:
            if kind == "n":
                b += _note(x, y + (h - hh) / 2, val, w, hh)
            else:
                r = w / 2
                b += (f'<circle cx="{x + r}" cy="{y + h / 2}" r="{r}" fill="{COIN_FILL}" stroke="{INK}" stroke-width="2.5" data-cell="0"/>'
                      f'<text x="{x + r}" y="{y + h / 2 + r * 0.3:.1f}" {F} font-size="{r * 0.56:.0f}" font-weight="700" text-anchor="middle">{val} dh</text>')
            x += w + gap
        W = max(W, x - gap)
        y += h + gap
    return svg._svg(W + 4, y - gap + 4, b)



WARM4 = [
    calc("7 + 8 =", "15", "Add within 20", "fluency"),
    Wm(wq("Count in 10s.", trk([10, 20, 30, None, None], cell=64, h=60, fs=30)), "40, 50", "Count in 10s: 10, 20, 30, ___, ___", "Count in 10s", "last month"),
    Wm(wq("What part is shaded?", rect_parts([1, 1, 1, 1], shaded=(0, 1, 2), w=260, h=90)) + choices(["1 quarter", "3 quarters"]), "3 quarters",
       "What part is shaded: 1 quarter or 3 quarters?", "Fractions", "last week"),
    calc("20 + 10 =", "30", "Add tens", "last term"),
]

L = dict(
    id="G1_Count_money_pence", warm_h=30, check_h=46,
    tools=["coins", "numbertrack", "hundred", "numberline"],
    grade="Grade 1",
    title="Count money - dirhams",
    slug="g1-count-money-pence-us-dollars-cents",  # old title "Count money - pence (US: dollars & cents)": the slug keeps the live URL
    ican="I can count coins to find how much money.",
    ccss="2.MD.C.8",
    wrm="WRM Year 2 · Spring Block 1 · Step 1",
    prereq=[
        dict(q=wq("Count in 5s.", trk([5, 10, 15, None], cell=66, h=62, fs=30)), a="20", slide="Count in 5s: 5, 10, 15, ___"),
        dict(q=wq("What is this coin worth?", C(10)) + choices(["1 dh", "10 dh"]), a="10 dh", slide="What is this coin worth: 1 dh or 10 dh?"),
        dict(q=wq("Count in 2s.", trk([2, 4, 6, None], cell=66, h=62, fs=30)), a="8", slide="Count in 2s: 2, 4, 6, ___"),
    ],
    intro=dict(
        vocab=[("coin", "a round piece of money"), ("value", "how much it is worth"), ("dirham (dh)", "the coins we count")],
        svg=C(1, 5, 10, 25, 50, per=5),
        rule="Count the value, not the coins. Start with the coin worth the most: 10, 20, 30, 35, 36.",
        stem="There are ___ coins of ___ dh. The total is ___ dh.",
    ),
    ido=[
        dict(prompt="How much money?", svg=C(10, 10, 10, 10), work=fr("4 coins of 10 dh") + big("{B} dh"), a="40 dh",
             notes="Each coin is worth 10 dh, so count in 10s: 10, 20, 30, 40. 4 coins, 40 dh."),
        dict(prompt="How much money?", svg=C(1, 10, 5, 10, 10), work=big("{B} dh"), a="36 dh",
             notes="Put the coins in order, the most first: 10, 10, 10, 5, 1. Count on: 10, 20, 30, 35, 36 dh."),
    ],
    wedo=[
        dict(prompt="How much money?", svg=C(5, 5, 5, 5, 5, 5), work=big("{B} dh"), a="30 dh",
             notes="Count in 5s: 5, 10, 15, 20, 25, 30 dh. 6 coins, but 30 dh."),
        dict(prompt="How much money?", svg=C(25, 10, 50, 1), work=big("{B} dh"), a="86 dh",
             notes="Most first: 50, then 25 makes 75, then 10 makes 85, then 1 makes 86 dh."),
        dict(prompt="How much money?", svg=C(25, 25, 10, 5, 1), work=big("{B} dh"), a="66 dh",
             notes="No picture: read each coin. 25 and 25 make 50. 50, 60, 65, 66 dh."),
        dict(prompt="Box A has 3 coins. Box B has 2 coins. True or false? Box A has more money. Explain.",
             svg=named_rows([("A", C(10, 10, 10, per=4)), ("B", C(25, 10, per=4))], fs=28, lw=50),
             work=TF + fr("I know because ___."), a="False. A has 30 dh. B has 35 dh. B has more.",
             notes="More coins does not mean more money. A: 10, 20, 30 dh. B: 25, 35 dh. B has more."),
    ],
    youdo=[
        dict(stars=1, prompt="How much money?", svg=C(10, 10, 10, 10, 10), work=big("{B} dh"), a="50 dh"),
        dict(stars=1, prompt="How much money?", svg=C(5, 5, 5, 5), work=big("{B} dh"), a="20 dh"),
        dict(stars=1, prompt="Circle the coin worth the most.", svg=C(5, 1, 25, 10, per=4), work=choices(["5 dh", "1 dh", "25 dh", "10 dh"]), a="25 dh"),
        dict(stars=2, prompt="How much money?", svg=C(10, 1, 25, 10), work=big("{B} dh"), a="46 dh"),
        dict(stars=2, prompt="Find the total. 50 dh, 25 dh, 10 dh, 5 dh, 5 dh, 1 dh", work=big("{B} dh"), a="96 dh"),
        dict(stars=2, prompt="Ali has 25 dh. Huda has 36 dh. Add in columns. How much money in all?", svg=col_sum(25, 36), a="61 dh"),
        dict(stars=3, prompt="Who has more money? Explain.", svg=named_rows([("Sara", C(10, 10, 10, 10, per=2, k=1.5)), ("Omar", C(25, 10, 5, 1, per=2, k=1.5))], fs=26, lw=80),
             work=choices(["Sara", "Omar"]) + fr("I know because ___."), a="Omar (41 dh). Sara has 40 dh."),
        dict(stars=3, prompt="Noor has 3 coins of 10 dh and 1 coin of 25 dh. She finds a 5 dh coin. How much money does she have now?",
             svg=C(10, 10, 10, 25), multistep=True, work=True, a="60 dh (30 + 25 + 5)"),
    ],
    exit=[
        dict(wide=True, prompt="How much money?", svg=C(10, 5, 25, 1, 10), work=big("{B} dh"), a="51 dh"),
        dict(wide=True, prompt="Circle the coin worth more. Explain.", svg=C(25, 5), work=choices(["5 dh", "25 dh"]) + fr("I know because ___."),
             a="25 dh: its value is more, size does not matter."),
    ],
)
L["student_intro"] = "In this lesson we will count coins. We count the value of each coin."
finish_warm(L, WARM4, "Give cubes for box 1, a hundred square for box 2, a paper strip to fold for box 3 and ten rods for box 4.")

L["guide_src"] = "Guide D · WRM Y2 · Spring · Block 1 · Step 1 · Count money (pence, taught in dirhams)"
L["guide_url"] = "https://drive.google.com/file/d/1_Qwlh2dPY9lkRC8W7NL_5rzbwiUJRfBB/view"
L["guide"] = guide(
    one="A coin's value is what it is worth, not its size; we find the total by counting on in the value of each coin, the coin worth the most first: “There are ___ coins of ___ dh. The total is ___ dh.”",
    dnm="count the VALUE, not the number of coins. Order the coins, the most first, then count on.",
    model="Plain coins (1, 5, 10, 25, 50 dh) on a number track; count in 5s and 10s along it.",
    avoid="Riyal notes and mixed riyals and dirhams (next steps). Real coin designs.",
    strands=["add within 20 (fluency)", "count in 10s (last month)", "fractions (last week)", "add tens (last term)"],
    checks=["5, 10, 15, 20.", "A 10 dh coin is worth 10 dh.", "2, 4, 6, 8."],
    gate="if coin values are not secure, stop: run the instructional assistant pre-teach (name each coin and its value; how many 1 dh coins make 5 dh, 10 dh).",
    vocab=[("coin", "a round piece of money"), ("value", "how much it is worth"), ("dirham (dh)", "the coins we count")],
    words=["“What is this coin worth?”", "“Start with the coin worth the most.”", "“Count on in its value.”", "“How much money in total?”"],
    routine="Name each coin's value, put them in order, count on, say the total with “dh”.",
    route=["Name each coin and its value.", "Same coins: count in that step (10s, 5s).", "Say the stem together.",
           "Mixed coins: most first, then count on.", "Read a written list of coins.", "Compare 2 amounts: count the value."],
    ido_watch=["<b>Says 4 (counts the coins):</b> “What is each coin worth? Count in 10s.”", "<b>Thinks the big coin is worth most:</b> “Read the value, not the size.”"],
    talk="Partner A puts out coins. Partner B counts on, the coin worth the most first. Swap.",
    wedo_watch=["<b>Says Box A because it has more coins:</b> “Count the value of each box.”", "<b>Loses the place in a list:</b> “Touch each coin as you count.”"],
    stuck="Give a number track: jump along it for each coin's value.",
    indep="Check every student's first ★ problem within 2 minutes. Keep coins and number tracks on the tables. Read each question aloud.",
    skip="Protect: same coins and mixed coins, the most first. Leave the column sum and the 2-step problem until counting is secure.",
    exits=["51 dh: orders by value and counts on.", "25 dh: value, not size."],
    show="Show 10, 10, 5, 1, 1 dh. “Fatima says 5 dh. Is Fatima right? How do you know?” (No: 27 dh, count the value.)",
    stems="“There are ___ coins of ___ dh.” “The total is ___ dh.” “I start with the coin worth the most.”",
    support="Plain coins, coin value cards, number tracks in 5s and 10s, a hundred square.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: coin, value, dirham.",
                      point="Every coin has a value. A bigger coin is not always worth more: we read the value.",
                      ell="Hold up each coin: “This coin is worth 10 dh.” Students echo. Point to the number on the coin.",
                      student="“This coin is worth ___ dh.” Rehearse: choral, partner, on your own.",
                      tier2="Match each coin to a value card. Swap a 5 dh coin for 5 one-dirham coins to see its value.",
                      watch="Students who say a coin is worth 1 because it is 1 coin. Response: “What is it worth?”")

CO = lambda *v: {"k": "coins", "coins": list(v)}
TR = lambda a, b, step=1: {"k": "numberline", "from": a, "to": b, "step": step, "labels": "all"}
attach(L, {
    "prereq": [
        N("In this problem we count in 5s.", "Each jump is 5 more.", ["Say 5, 10, 15.", "Next: 20."], "Clap on each 5.", "Use a hundred square: shade the 5s.",
          "Writing 16. Response: “We jump 5 each time.”", tools=[TR(0, 30, 5)]),
        N("In this problem we read a coin.", "The number on the coin is its value: 10 dh.", ["Read the number.", "Circle 10 dh."], "Frame: “This coin is worth 10 dh.”",
          "Hold a real plain coin.", "Circling 1 dh (1 coin). Response: “Read the number on it.”",
          stuck="Gate: if coin values are not secure, run the instructional assistant pre-teach first.", tools=[CO(10)]),
        N("In this problem we count in 2s.", "Each jump is 2 more.", ["Say 2, 4, 6.", "Next: 8."], "Whisper 1, say 2, whisper 3, say 4.", "Use cubes in pairs.",
          "Writing 7. Response: “Jump 2.”", tools=[TR(0, 10, 2)]),
    ],
    "ido": [
        N("In this problem all the coins are 10 dh.", "Each coin is 10, so we count in 10s, not in 1s.", ["Read: 10 dh each.", "Count 10, 20, 30, 40.", "40 dh."],
          "Point and say each value.", "Jump on a number track in 10s.", "Writing 4 dh. Response: “What is each coin worth?”",
          say="“Count the value, not the coins.”", student="“There are 4 coins of 10 dh. The total is 40 dh.”", tools=[CO(10, 10, 10, 10)]),
        N("In this problem the coins are mixed.", "Order them, the most first, then count on in each value.", ["Order: 10, 10, 10, 5, 1.", "Count 10, 20, 30.", "Then 35, 36.", "36 dh."],
          "Frame: “I start with ___.”", "Move real coins into a line, most first.", "Counting 1, 2, 3, 4, 5. Response: “Read each value.”",
          say="“Start with the coin worth the most.”", student="“The total is 36 dh.”", tools=[CO(10, 10, 10, 5, 1)]),
    ],
    "wedo": [
        N("In this problem all the coins are 5 dh.", "Count in 5s: 6 coins make 30 dh.", ["5, 10, 15.", "20, 25, 30.", "30 dh."], "Partner counts, touching each coin.",
          "Use a 5s number track.", "Writing 6. Response: “Count in 5s.”", tools=[CO(5, 5, 5, 5, 5, 5)]),
        N("In this problem the coins are mixed.", "Most first: 50, 75, 85, 86.", ["Order: 50, 25, 10, 1.", "50 + 25 = 75.", "85, 86.", "86 dh."],
          "Frame: “I start with 50.”", "Use a hundred square to count on.", "Starting with 1. Response: “Which coin is worth the most?”", tools=[CO(50, 25, 10, 1)]),
        N("In this problem the coins are written, not drawn.", "Read each coin's value; 25 and 25 make 50, then count on.", ["25 + 25 = 50.", "60, 65, 66.", "66 dh."],
          "Read the list aloud together.", "Lay real coins for the list first.", "Adding the digits 2 + 5. Response: “Each coin is worth 25 dh.”",
          reveals="Reads a written list (assessment format).", tools=[CO(25, 25, 10, 5, 1)]),
        N("In this problem we test an idea.", "A has more coins but less money: 30 dh and 35 dh.", ["A: 10, 20, 30.", "B: 25, 35.", "False."],
          "Frame: “It is false because ___.”", "Count both sets with real coins.", "Saying true (3 coins). Response: “Count the value.”", tools=[CO(10, 10, 10), CO(25, 10)]),
    ],
    "youdo": [
        N("In this problem all the coins are 10 dh.", "Count in 10s: 50 dh.", ["10, 20, 30, 40, 50.", "50 dh."], "Frame: “The total is 50 dh.”",
          "Jump in 10s on a track.", "Writing 5. Response: “Each coin is 10.”", tell="“Count the value, not the coins.”", tools=[CO(10, 10, 10, 10, 10)]),
        N("In this problem all the coins are 5 dh.", "Count in 5s: 20 dh.", ["5, 10, 15, 20.", "20 dh."], "Frame: “The total is 20 dh.”",
          "Use a 5s track.", "Writing 4. Response: “Count in 5s.”", tell="“Each coin is 5 dh.”", tools=[CO(5, 5, 5, 5)]),
        N("In this problem we find the coin worth the most.", "Read the values; 25 is the most.", ["Read 5, 1, 25, 10.", "25 is the most.", "Circle 25 dh."],
          "Read each choice aloud.", "Put value cards in order.", "Circling the biggest picture. Response: “Read the number.”", tell="“Read the number, not the size.”", tools=[CO(5, 1, 25, 10)]),
        N("In this problem the coins are mixed.", "Most first: 25, 35, 45, 46.", ["Order: 25, 10, 10, 1.", "25, 35, 45.", "46 dh."], "Frame: “I start with 25.”",
          "Move coins into order first.", "Writing 4. Response: “Count the value.”", tell="“Start with the coin worth the most.”", tools=[CO(25, 10, 10, 1)]),
        N("In this problem the coins are written.", "50 + 25 = 75, then 85, 90, 95, 96.", ["50, 75.", "85, 90, 95.", "96."], "Read the list aloud.",
          "Check off each coin as you count.", "Missing a 5. Response: “Check off each one.”", tell="“Check off each coin as you count it.”", tools=[CO(50, 25, 10, 5, 5, 1)]),
        N("In this problem we add in columns.", "Ones first: 5 + 6 = 11 ones = 1 ten and 1 one; write 1, exchange 10 ones for 1 ten; tens: 2 + 3 + 1 = 6.", ["Ones: 5 + 6 = 11.", "Write 1. Exchange 10 ones for 1 ten.", "Tens: 2 + 3 + 1 = 6.", "61 dh."],
          "Say “ones, tens”.", "Build with base 10.", "Writing 511. Response: “11 ones: 1 ten and 1 one.”", tell="“Start with the ones.”", tools=[{"k": "column", "op": "+", "a": 25, "b": 36}]),
        N("In this problem we compare 2 amounts.", "Sara 40 dh, Omar 41 dh: Omar has more, with the same number of coins.", ["Sara: 10, 20, 30, 40.", "Omar: 25, 35, 40, 41.", "Omar."],
          "Frame: “Omar has more because ___.”", "Count each row with real coins.", "Saying the same (4 coins each). Response: “Count the value.”",
          tell="“Count each row. Then compare.”", reveals="Compares by value. Skip if overloaded.", tools=[CO(10, 10, 10, 10), CO(25, 10, 5, 1)]),
        N("In this problem Noor finds more money.", "2 steps: count what she has, then add 5.", ["3 coins of 10: 30 dh.", "Add 25: 55 dh.", "Add 5: 60 dh."],
          "Frame: “She has ___. Then ___.”", "Lay the coins, then add the new one.", "Stopping at 55. Response: “She finds a 5 dh coin.”",
          tell="“Step 1: count. Step 2: add the new coin.”", reveals="Plans 2 steps. Skip if overloaded.", tools=[CO(10, 10, 10, 25, 5)]),
    ],
    "exit": [
        N("In this problem we count mixed coins.", "Most first: 25, then 10s, 5, 1: 51 dh.", ["Order the coins: 25, 10, 10, 5, 1.", "Count on: 25, 35, 45, 50, 51."], "Read the question aloud.", "Read aloud; no prompting.",
          "Writing 5 (coins). Note it.", reveals="Orders by value and counts on."),
        N("In this problem we compare 2 coins.", "25 dh: its value is more.", ["Read the values.", "Circle 25 dh."], "Read the choices aloud.", "Read aloud.",
          "Circling 5 dh. Note it for tomorrow.", reveals="Value, not size."),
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


def JL(vals, top=None):
    """a number line with one jump for each coin value, in order."""
    js, a = [], 0
    for v in vals:
        js.append([a, a + v, f"+{v}"]); a += v
    return {"k": "numberline", "from": 0, "to": top or (a + 9) // 10 * 10, "step": 5 if a > 20 else 1, "jumps": js}


ORD = "Put the coins in a line, the coin worth the most first."
add_support(L, {
    "prereq": [
        S(["Put out 4 coins of 5 dh.", "Touch each coin: 5, 10, 15, 20."], ["Draw jumps of 5 on a number line."], "“Each coin is 5 more. 20.”", [JL([5, 5, 5, 5])]),
        S(["Put 10 coins of 1 dh next to a 10 dh coin.", "Count the 1 dh coins: 10."], ["Draw 1 coin and a bar of 10 ones beside it."], "“This coin is worth the same as 10 coins of 1 dh.”", [CO(10), CO(*[1] * 10)]),
        S(["Put cubes in pairs.", "Touch each pair: 2, 4, 6, 8."], ["Draw jumps of 2 on a number line."], "“2 more each time: 8.”", [TR(0, 10, 2)]),
    ],
    "ido": [
        S(["Put out 4 coins of 10 dh.", "Swap each coin for a ten rod.", "Count in 10s: 40."], ["Draw 4 jumps of 10 on a number line."], "“4 coins, but 40 dirhams.”", [CO(10, 10, 10, 10), JL([10] * 4)]),
        S([ORD, "Count on: 10, 20, 30, 35, 36."], ["Draw jumps 10, 10, 10, 5, 1 on a number line."], "“Most first, then count on. 36 dh.”", [CO(10, 10, 10, 5, 1), JL([10, 10, 10, 5, 1])]),
    ],
    "wedo": [
        S(["Put out 6 coins of 5 dh.", "Pair them: 2 coins of 5 make 10.", "3 pairs: 30."], ["Draw 6 jumps of 5 on a number line."], "“6 coins, but 30 dirhams.”", [CO(5, 5, 5, 5, 5, 5), JL([5] * 6)]),
        S([ORD, "Count on: 50, 75, 85, 86."], ["Draw jumps 50, 25, 10, 1 on a number line to 90."], "“Start with 50. 86 dh.”", [CO(50, 25, 10, 1), JL([50, 25, 10, 1])]),
        S(["Lay out real coins for the list.", ORD, "Count on: 25, 50, 60, 65, 66."], ["Draw jumps for each coin on a number line."], "“25 and 25 make 50. Then 60, 65, 66.”", [CO(25, 25, 10, 5, 1), JL([25, 25, 10, 5, 1])]),
        S(["Lay out box A and box B.", "Count A: 10, 20, 30. Count B: 25, 35.", "Line up the totals with cubes: 35 is longer."], ["Draw a bar for A (30) and a bar for B (35)."],
          "“More coins is not more money. B has 35 dh.”", [{"k": "barmodel", "mode": "compare", "bars": [{"label": "A", "value": 30}, {"label": "B", "value": 35}], "diff": "?", "unit": "dh"}, CO(10, 10, 10), CO(25, 10)]),
    ],
    "youdo": [
        S(["Put out 5 coins of 10 dh.", "Count in 10s: 50."], ["Draw 5 jumps of 10."], "“5 coins of 10 dh: 50 dh.”", [CO(10, 10, 10, 10, 10), JL([10] * 5)]),
        S(["Put out 4 coins of 5 dh.", "Count in 5s: 20."], ["Draw 4 jumps of 5."], "“4 coins of 5 dh: 20 dh.”", [CO(5, 5, 5, 5), JL([5] * 4)]),
        S(["Match each coin to that many cubes: 5, 1, 25, 10.", "The tallest tower is 25."], ["Draw a bar for each value.", "Circle the longest bar."], "“Read the number. 25 dh is worth the most.”",
          [CO(5, 1, 25, 10), {"k": "barmodel", "mode": "compare", "bars": [{"label": "25 dh", "value": 25}, {"label": "10 dh", "value": 10}], "unit": "dh"}]),
        S([ORD, "Count on: 25, 35, 45, 46."], ["Draw jumps 25, 10, 10, 1."], "“Start with 25. 46 dh.”", [CO(25, 10, 10, 1), JL([25, 10, 10, 1])]),
        S(["Lay out coins for the list.", "Check off each one as you count.", "50, 75, 85, 90, 95, 96."], ["Draw jumps for each coin."], "“96 dh.”", [CO(50, 25, 10, 5, 5, 1), JL([50, 25, 10, 5, 5, 1], 100)]),
        S(["Build 25 and 36 with ten rods and cubes.", "Put the ones together: 11.", "Exchange 10 ones for 1 ten.", "Count: 6 tens and 1 one."], ["Draw tens as sticks and ones as dots.", "Ring 10 ones: 1 new ten."],
          "“11 ones is 1 ten and 1 one. 61 dh.”", [{"k": "column", "op": "+", "a": 25, "b": 36}, {"k": "bundles", "tens": 5, "ones": 11}]),
        S(["Count Sara's coins: 40. Count Omar's: 25, 35, 40, 41.", "Build both with cubes and compare."], ["Draw a bar for 40 and a bar for 41."], "“Same number of coins. Omar has 1 dh more.”",
          [CO(10, 10, 10, 10), CO(25, 10, 5, 1), {"k": "barmodel", "mode": "compare", "bars": [{"label": "Sara", "value": 40}, {"label": "Omar", "value": 41}], "diff": "?", "unit": "dh"}]),
        S(["Lay 3 coins of 10 dh and 1 of 25 dh: 55.", "Add the 5 dh coin.", "Count: 60."], ["Draw jumps 10, 10, 10, 25, then 5."], "“Step 1: 55 dh. Step 2: 55 and 5 is 60 dh.”", [CO(10, 10, 10, 25, 5), JL([10, 10, 10, 25, 5])]),
    ],
    "exit": [
        S([ORD, "Count on: 25, 35, 45, 50, 51."], ["Draw jumps 25, 10, 10, 5, 1."], "“Start with 25. 51 dh.”", [CO(25, 10, 10, 5, 1), JL([25, 10, 10, 5, 1])]),
        S(["Match 5 dh to 5 cubes and 25 dh to 25 cubes.", "Compare the towers."], ["Draw a bar of 5 and a bar of 25."], "“25 dh is worth more. Size does not matter.”", [CO(25, 5)]),
    ],
})

L["warm4_guides"] = [
    _gd(intro="In this box we add 7 and 8.", steps=["Start at 8.", "Make 10: 8 + 2.", "Add the 5 left: 15."],
        point="8 needs 2 to make 10, so we split 7 into 2 and 5: 10 + 5 = 15.", ell="Frame: “7 + 8 = 15.”", tier2="Give 2 ten frames and counters.",
        watch="Writing 14. Response: “Make 10 first.”", tools=[{"k": "tenframe", "count": 8, "count2": 7}],
        support=S(["Put 8 counters in a ten frame.", "Add 7: 2 fill the frame, 5 go in the next."], ["Draw 2 ten frames with 8 and 7 dots."], "“8 and 2 make 10. 10 and 5 make 15.”",
                  [{"k": "tenframe", "count": 8, "count2": 7}])),
    _gd(intro="In this box we count in 10s.", steps=["Read 10, 20, 30.", "Add 10: 40.", "Add 10: 50."],
        point="Each ten rod is 10 more, so the tens digit goes up by 1 and the ones stay 0.", ell="Choral: “forty, fifty”.", tier2="Give ten rods.",
        watch="Writing 31. Response: “Add 10, not 1.”", tools=[{"k": "numberline", "from": 0, "to": 50, "step": 10, "jumps": [[30, 40, "+10"], [40, 50, "+10"]]}],
        support=S(["Lay 5 ten rods in a row.", "Count in 10s: 10, 20, 30, 40, 50."], ["Draw 5 long sticks."], "“30, then 40, then 50.”", [{"k": "bundles", "tens": 5, "ones": 0}])),
    _gd(intro="In this box we name the shaded part.", steps=["Count the equal parts: 4.", "Count the shaded parts: 3.", "Circle 3 quarters."],
        point="The whole has 4 equal parts, so each is a quarter; 3 are shaded, so 3 quarters.", ell="Frame: “3 quarters are shaded.”", tier2="Fold a paper strip into 4.",
        watch="Circling 1 quarter. Response: “How many parts are shaded?”", tools=[{"k": "fractionbar", "den": 4, "shaded": 3}],
        support=S(["Fold a paper strip in half, then in half again: 4 parts.", "Color 3 parts."], ["Draw a bar of 4 equal parts.", "Shade 3."], "“4 equal parts. 3 are shaded: 3 quarters.”",
                  [{"k": "fractionbar", "den": 4, "shaded": 3}])),
    _gd(intro="In this box we add tens: 20 + 10.", steps=["Show 2 tens.", "Add 1 ten.", "3 tens is 30."],
        point="2 tens and 1 ten make 3 tens, like 2 + 1 = 3, so 20 + 10 = 30.", ell="Frame: “2 tens and 1 ten make 3 tens.”", tier2="Give 3 ten rods.",
        watch="Writing 21. Response: “We add a whole ten.”", tools=[{"k": "bundles", "tens": 2, "ones": 0}],
        support=S(["Put out 2 ten rods.", "Add 1 ten rod.", "Count in tens: 30."], ["Draw 2 sticks and 1 stick."], "“2 tens and 1 ten: 30.”", [{"k": "bundles", "tens": 3, "ones": 0}])),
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
        dict(mode='hold_up', card='number', prompt='Show the answer to 7 + 8 with your number cards.', choices=[14, 15, 16], answer=15, correct_when='Shows 15 (the number cards): 15', tool={'k': 'tenframe', 'count': 8, 'count2': 7}),
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': 'Show the 1st missing number.', 'choices': [39, 40, 41], 'answer': 40, 'card': 'number'}, {'prompt': 'Show the 2nd missing number.', 'choices': [49, 50, 51], 'answer': 50, 'card': 'number'}], correct_when='Says 40 and 50 (or holds up the cards): 40, 50', tool={'k': 'numberline', 'from': 0, 'to': 50, 'step': 10, 'jumps': [[30, 40, '+10'], [40, 50, '+10']]}),
        dict(mode='tap', card='picture', prompt='Point to the fraction that is shaded.', choices=['1 quarter', '2 quarters', '3 quarters'], answer='3 quarters', correct_when='Points to or taps 3 quarters: 3 quarters', tool={'k': 'fractionbar', 'den': 4, 'shaded': 3}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 20 + 10 with your number cards.', choices=[29, 30, 31], answer=30, correct_when='Shows 30 (the number cards): 30', tool={'k': 'bundles', 'tens': 2, 'ones': 0}),
    ],
    "prereq": [
        dict(mode='hold_up', card='number', prompt='Show the next number with your number cards.', choices=[15, 20, 25], answer=20, correct_when='Shows 20 (the number cards): 20', tool={'k': 'numberline', 'from': 0, 'to': 30, 'step': 5, 'labels': 'all'}),
        dict(mode='tap', card='word', prompt='Point to the right amount.', choices=['1 dh', '10 dh'], answer='10 dh', correct_when='Points to or taps 10 dh: 10 dh', tool={'k': 'coins', 'coins': [10]}),
        dict(mode='hold_up', card='fingers', prompt='Show the next number on your fingers or a card.', choices=[6, 8, 10], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8', tool={'k': 'numberline', 'from': 0, 'to': 10, 'step': 2, 'labels': 'all'}),
    ],
    "ido": [
        dict(mode='tap', card='word', prompt='Point to the right amount.', choices=['30 dh', '40 dh', '50 dh'], answer='40 dh', correct_when='Points to or taps 40 dh: 40 dh', tool={'k': 'coins', 'coins': [10, 10, 10, 10]}),
        dict(mode='tap', card='word', prompt='Point to the right amount.', choices=['35 dh', '36 dh', '37 dh'], answer='36 dh', correct_when='Points to or taps 36 dh: 36 dh', tool={'k': 'coins', 'coins': [10, 10, 10, 5, 1]}),
    ],
    "wedo": [
        dict(mode='tap', card='word', prompt='Point to the right amount.', choices=['20 dh', '30 dh', '40 dh'], answer='30 dh', correct_when='Points to or taps 30 dh: 30 dh', tool={'k': 'coins', 'coins': [5, 5, 5, 5, 5, 5]}),
        dict(mode='tap', card='word', prompt='Point to the right amount.', choices=['85 dh', '86 dh', '87 dh'], answer='86 dh', correct_when='Points to or taps 86 dh: 86 dh', tool={'k': 'coins', 'coins': [50, 25, 10, 1]}),
        dict(mode='tap', card='word', prompt='Point to the right amount.', choices=['65 dh', '66 dh', '67 dh'], answer='66 dh', correct_when='Points to or taps 66 dh: 66 dh', tool={'k': 'coins', 'coins': [25, 25, 10, 5, 1]}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='false', correct_when='Shows false: False. A has 30 dh. B has 35 dh. B has more.', tool={'k': 'coins', 'coins': [10, 10, 10]}),
    ],
    "youdo": [
        dict(mode='tap', card='word', prompt='Point to the right amount.', choices=['40 dh', '50 dh', '60 dh'], answer='50 dh', correct_when='Points to or taps 50 dh: 50 dh', tool={'k': 'coins', 'coins': [10, 10, 10, 10, 10]}),
        dict(mode='tap', card='word', prompt='Point to the right amount.', choices=['10 dh', '20 dh', '30 dh'], answer='20 dh', correct_when='Points to or taps 20 dh: 20 dh', tool={'k': 'coins', 'coins': [5, 5, 5, 5]}),
        dict(mode='tap', card='word', prompt='Point to the right amount.', choices=['5 dh', '1 dh', '25 dh', '10 dh'], answer='25 dh', correct_when='Points to or taps 25 dh: 25 dh', tool={'k': 'coins', 'coins': [5, 1, 25, 10]}),
        dict(mode='tap', card='word', prompt='Point to the right amount.', choices=['45 dh', '46 dh', '47 dh'], answer='46 dh', correct_when='Points to or taps 46 dh: 46 dh', tool={'k': 'coins', 'coins': [25, 10, 10, 1]}),
        dict(mode='tap', card='word', prompt='Point to the right amount.', choices=['95 dh', '96 dh', '97 dh'], answer='96 dh', correct_when='Points to or taps 96 dh: 96 dh', tool={'k': 'coins', 'coins': [50, 25, 10, 5, 5, 1]}),
        dict(mode='tap', card='word', prompt='Point to the right amount.', choices=['60 dh', '61 dh', '62 dh'], answer='61 dh', correct_when='Points to or taps 61 dh: 61 dh', tool={'k': 'bundles', 'tens': 5, 'ones': 11}),
        dict(mode='tap', card='word', prompt='Point to the right name.', choices=['Sara', 'Omar'], answer='Omar', correct_when='Points to or taps Omar: Omar (41 dh). Sara has 40 dh.', tool={'k': 'coins', 'coins': [10, 10, 10, 10]}),
        dict(mode='tap', card='word', prompt='Point to the right amount.', choices=['50 dh', '60 dh', '70 dh'], answer='60 dh', correct_when='Points to or taps 60 dh: 60 dh (30 + 25 + 5)', tool={'k': 'coins', 'coins': [10, 10, 10, 25, 5]}),
    ],
    "exit": [
        dict(mode='tap', card='word', prompt='Point to the right amount.', choices=['50 dh', '51 dh', '52 dh'], answer='51 dh', correct_when='Points to or taps 51 dh: 51 dh', tool={'k': 'coins', 'coins': [25, 10, 10, 5, 1]}),
        dict(mode='tap', card='word', prompt='Point to the right amount.', choices=['24 dh', '25 dh', '26 dh'], answer='25 dh', correct_when='Points to or taps 25 dh: 25 dh: its value is more, size does not matter.', tool={'k': 'coins', 'coins': [25, 5]}),
    ],
})
