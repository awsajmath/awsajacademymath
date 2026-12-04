"""Kindergarten · Unitising.
Sources: WRM Y1 Summer Block 5 (Money) Step 1 teaching slides and its Guide D teaching guide (Curriculum Hub).
Kindergarten support-block lesson. One counter can be worth more than 1: big round counters show their value as dots
(1, 2, 5 or 10), and the total of a set is found by counting in that value. Qatari money only (Tim, 24 Nov): WRM's
1p, 2p, 5p, 10p coins become plain gray dirham coins "1 dh", "5 dh", "10 dh" (there is no 2 dh coin, so the
2-counters stay counters). One kind of coin at a time; no mixed totals or change. Year build yb23 (24 Nov)."""
import svg
from defs._k_w09 import trk
from defs.k_number_bonds_to_10 import wshapes
from defs._yb23 import calc
from lessons import coins_svg
from defs._yb23 import (N, attach, finish_warm, guide, gd, vis, big, fr, choices, TF, wq, Wm, nc, counters, labeled,
                        group, towers, notes, F, INK)


def coins(vals, s=1.0):
    return nc(coins_svg(vals, gap=18, grade="Kindergarten"))


VAL = "The value is {B}."
TOT = "The total is {B}."

WARM4 = [
    Wm(wq("Count the apples.", group("apple", 7, s=50, per=4), "{B}"), "7", "Count the apples.", "Counting", "fluency"),
    Wm(wq("Circle the square.", wshapes("circle", "square", "tri")), "the square (in the middle)", "Circle the square.", "Shape", "last term"),
    Wm(wq("What comes next?", trk([17, 18, 19, None], cell=64, h=60, fs=30)), "20", "17, 18, 19, ___", "Count to 50", "last month"),
    calc("3 + 2 =", "5", "Addition", "last week"),
]

L = dict(
    id="K_Unitising", warm_h=30, check_h=48,
    tools=["dotcards", "coins", "counters", "hundred"],
    grade="Kindergarten",
    title="Unitising",
    ican="I can say the value of a counter or a coin. I can count in its value to find the total.",
    ccss="K.CC.A.1, 2.MD.C.8 (readiness)",
    wrm="WRM Year 1 · Summer Block 5 · Step 1",
    prereq=[
        dict(q=wq("Count the dots.", counters([4], r=60), "{B}"), a="4", slide="Count the dots."),
        dict(q=wq("Count in 2s.", trk([2, 4, 6, None], cell=64, h=60, fs=30)), a="8", slide="Count in 2s: 2, 4, 6, ___"),
        dict(q=wq("Count in 10s.", trk([10, 20, 30, None], cell=64, h=60, fs=30)), a="40", slide="Count in 10s: 10, 20, 30, ___"),
    ],
    intro=dict(
        vocab=[("value", "how much it is worth"), ("counter", "a round piece we count with"), ("coin", "metal money")],
        svg=counters([1, 2, 5, 10], r=48),
        rule="Count the dots on a counter. That is its value. To find the total, count in the value.",
        stem="The value is ___. The total is ___.",
    ),
    ido=[
        dict(prompt="What is the value of the counter?", svg=counters([5], r=80), work=fr(VAL), a="5",
             notes="Count the dots: 5. It is 1 counter, but its value is 5."),
        dict(prompt="What is the total value? Count in 5s.", svg=counters([5, 5, 5, 5], r=50, per=2), work=fr(TOT), a="20",
             notes="4 counters, but each has a value of 5. Count in 5s: 5, 10, 15, 20."),
    ],
    wedo=[
        dict(prompt="Circle the coin with the same value as the counter.", svg=nc(svg.side_by_side(counters([10], r=64), coins([1, 5, 10]), gap=70)),
             work="", a="the 10 dh coin",
             notes="The counter has 10 dots: value 10. The 10 dh coin is worth 10 dirhams."),
        dict(prompt="What is the total value? Count in 2s.", svg=counters([2, 2, 2], r=46), work=fr(TOT), a="6",
             notes="Each counter has a value of 2. Count in 2s: 2, 4, 6."),
        dict(prompt="What is the total value? Count in 10s.", svg=counters([10, 10, 10], r=50, per=2), work=fr(TOT), a="30",
             notes="Each counter is worth 10. Count in 10s: 10, 20, 30."),
        dict(prompt="Tiny says: “The total is 4.” Circle True or False.", svg=counters([2, 2, 2, 2], r=46, per=2),
             work=TF + fr(TOT), a="False. The total value is 8.",
             notes="Tiny counted the counters. Each has a value of 2. Count in 2s: 2, 4, 6, 8."),
    ],
    youdo=[
        dict(stars=1, prompt="What is the value of the counter?", svg=counters([2], r=70), work=fr(VAL), a="2"),
        dict(stars=1, prompt="What is the value of the counter?", svg=counters([10], r=70), work=fr(VAL), a="10"),
        dict(stars=1, prompt="What is the total value?", svg=counters([1, 1, 1], r=46), work=fr(TOT), a="3"),
        dict(stars=2, prompt="What is the total value? Count in 2s.", svg=counters([2, 2, 2, 2], r=42, per=2), work=fr(TOT), a="8"),
        dict(stars=2, prompt="What is the total value? Count in 5s.", svg=counters([5, 5, 5], r=50, per=2), work=fr(TOT), a="15"),
        dict(stars=2, prompt="Circle the coin with the same value as the counter.", svg=nc(svg.side_by_side(counters([5], r=60), coins([10, 1, 5]), gap=70)),
             work="", a="the 5 dh coin"),
        dict(stars=3, prompt="What is the total value? Count in 10s.", svg=nc(coins_svg([[10, 10], [10, 10]], gap=18, sep=18, grade="Kindergarten")),
             work=fr("{B} dirhams"), a="40 dirhams"),
        dict(stars=3, prompt="Circle the set with a total value of 10.", svg=labeled([counters([5, 5], r=40), counters([2, 2, 2], r=40)], gap=60),
             work=choices(["A", "B"]), a="A (5, 10). B is 6."),
    ],
    exit=[
        dict(wide=True, prompt="What is the total value? Count in 2s.", svg=counters([2, 2, 2, 2, 2], r=44), work=fr(TOT), a="10"),
        dict(wide=True, prompt="Circle the coin with the same value as the counter.", svg=nc(svg.side_by_side(counters([1], r=56), coins([5, 10, 1]), gap=70)),
             work="", a="the 1 dh coin"),
    ],
)
L["student_intro"] = "In this lesson we will find the value of a counter. One counter can be worth more than 1. We count in its value."
finish_warm(L, WARM4, "Touch each apple once; trace each shape and count its sides; show 3 fingers and 2 more; say the numbers along a number track.")

# ---------- Guide D (Y1 Sum B5 Step 1), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y1 · Summer · Block 5 · Step 1 · Unitising (dirham coins)"
L["guide_url"] = "https://drive.google.com/file/d/1kEzBC-yw5gM4UWII1hKpwQuv9q060rYX/view"
L["guide"] = guide(
    one="One counter can be worth more than 1: its dots show its value, so we find the total by counting in that value: “The value is ___.”",
    dnm="count in the value (2s, 5s, 10s), not the counters. Four 5-counters are worth 20, not 4.",
    model="Big dot counters (1, 2, 5, 10) next to dirham coins (1 dh, 5 dh, 10 dh): read the value, then count in it.",
    avoid="Counting every counter as 1. Mixing different coins in one total (later).",
    strands=["counting (fluency)", "shape (last term)", "count to 50 (last month)", "addition (last week)"],
    checks=["A counter with 4 dots: 4.", "Count in 2s: 2, 4, 6, 8.", "Count in 10s: 10, 20, 30, 40."],
    gate="if students count every counter as 1, stay with one counter: “How many dots? What is its value?” Match it to a number card.",
    vocab=[("value", "how much it is worth"), ("counter", "a round piece we count with"), ("coin", "metal money")],
    words=["“How many dots? What is the value of this counter?”", "“One counter can be worth more than 1.”",
           "“Count in fives to find the total: 5, 10, 15.”"],
    routine="See the dots, say the value, count in the value.",
    route=["Look at one counter: how many dots?", "Say its value: “The value is ___.”", "Match it to a coin with the same value.",
           "A set of counters: count in the value (1s, 2s, 5s, 10s).", "Say the total value."],
    ido_watch=["<b>Says 4 for four 5-counters:</b> “What is each counter worth? Count in 5s.”",
               "<b>Counts every dot one by one:</b> fine at first; then “Say 5, then count on in 5s.”"],
    talk="Partner A points to each counter and says its value. Partner B counts in that value. Swap.",
    wedo_watch=["<b>Picks the 1 dh coin for the 10-counter:</b> “Read the coin. Which says 10?”",
                "<b>Agrees with Tiny (4):</b> “Tiny counted the counters. What is each one worth?”"],
    stuck="Give a forced choice: “Is this counter worth 1 or 5?” Then count in that value on a number track.",
    indep="Check every student's first ★ problem within 2 minutes. Keep dot counters and play coins on the tables. Read each question aloud.",
    skip="Protect: read a counter's value, total a set of the same counters. Leave the ★★★ problems and 10s until 2s and 5s are secure.",
    exits=["10: counts in 2s, not the 5 counters.", "1 dh coin: links a counter to a coin of the same value."],
    show="Show four 5-counters. “What is the total value? How do you know?” (5, 10, 15, 20.)",
    stems="“The value is ___.” “It is the same as a ___ dirham coin.” “The total is ___.”",
    support="Dot counters, play dirham coins, a hundred square and a number track on the tables.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: value, counter, coin.",
                      point="One counter can stand for more than 1. Its value is the number of dots. A coin works the same way: 1 coin, value 5.",
                      ell="Hold up a 5-counter: “1 counter, value 5.” Point to the dots, then to a 5 dh coin. Students echo.",
                      student="“The value is 5.” Rehearse: choral, partner, on your own.",
                      tier2="Put 5 cubes on the 5-counter, then take them off: 1 counter stands for 5 cubes.")

DC = lambda v: {"k": "dotcards", "n": v, "layout": "dice"} if v <= 6 else {"k": "dotcards", "n": v, "layout": "frame"}
CO = lambda *c: {"k": "coins", "coins": list(c), "grade": "K"}
HS = lambda m, upto=None: {"k": "hundred", "multiples": m}
attach(L, {
    "prereq": [
        N("In this problem we count the dots.", "The number of dots is how many.", ["Touch each dot.", "Count 1, 2, 3, 4.", "Write 4."],
          "Frame: “There are 4 dots.”", "Put a cube on each dot.", "Writing 1 (one counter). Response: “Count the dots.”",
          stuck="Gate: if students count the counter as 1, stay with dots and number cards.", tools=[DC(4)]),
        N("In this problem we count in 2s.", "Counting in 2s helps us count 2-counters.", ["Say 2, 4, 6.", "What comes next?", "Write 8."],
          "Choral count, whisper the odd numbers.", "Use a hundred square with the 2s shaded.", "Writing 7. Response: “Jump 2: 6, 7, 8.”", tools=[HS(2)]),
        N("In this problem we count in 10s.", "Counting in 10s helps us count 10-counters.", ["Say 10, 20, 30.", "What comes next?", "Write 40."],
          "Choral count with a clap on each ten.", "Point down the 10s column of a hundred square.", "Writing 31. Response: “We jump 10.”", tools=[HS(10)]),
    ],
    "ido": [
        N("In this problem 1 counter has 5 dots.", "It is 1 counter, but its value is 5, because it has 5 dots.",
          ["Count the dots: 5.", "Say “The value is 5.”", "Write 5."], "Frame: “The value is 5.”",
          "Put 5 cubes on the counter.", "Writing 1. Response: “1 counter. What is it worth?”",
          say="“How many dots? What is the value of this counter?”", student="“The value is 5.”", tools=[DC(5)]),
        N("In this problem 4 counters have 5 dots each.", "4 counters, but each is worth 5, so we count in 5s: 20.",
          ["Each counter: value 5.", "Count in 5s: 5, 10, 15, 20.", "Write 20."], "Frame: “The total is 20.”",
          "Put up 1 hand (5 fingers) for each counter.", "Writing 4. Response: “What is each one worth?”",
          say="“One counter can be worth more than 1.”", tools=[HS(5), CO(5, 5, 5, 5)]),
    ],
    "wedo": [
        N("In this problem we match a counter to a coin.", "The counter is worth 10. The 10 dh coin is worth 10 dirhams.",
          ["Count the dots: 10.", "Read each coin.", "Circle the 10 dh coin."], "Frame: “It is the same as a 10 dirham coin.”",
          "Put real play coins beside the counter.", "Circling the 1 dh coin (1 counter). Response: “What is the counter worth?”", tools=[DC(10), CO(1, 5, 10)]),
        N("In this problem each counter is worth 2.", "We count in 2s: 2, 4, 6.", ["Each counter: value 2.", "Count 2, 4, 6.", "Write 6."],
          "Partner A points, partner B counts in 2s.", "Put 2 cubes on each counter.", "Writing 3. Response: “Count in 2s.”", tools=[HS(2)]),
        N("In this problem each counter is worth 10.", "We count in 10s: 10, 20, 30.", ["Each counter: value 10.", "Count 10, 20, 30.", "Write 30."],
          "Choral count in 10s.", "Use ten frames: 1 full frame for each counter.", "Writing 3. Response: “What is each worth?”",
          tools=[{"k": "bundles", "tens": 3, "ones": 0}, HS(10)]),
        N("In this problem we check Tiny's idea.", "Tiny counted the counters. Each is worth 2, so the total is 8.",
          ["Each counter: value 2.", "Count 2, 4, 6, 8.", "Tiny said 4: False.", "Write 8."], "Frame: “False. The total value is 8.”",
          "Put 2 cubes on each counter.", "Circling True. Response: “What is each counter worth?”", tools=[HS(2)]),
    ],
    "youdo": [
        N("In this problem 1 counter has 2 dots.", "Its value is 2.", ["Count the dots: 2.", "Write 2."], "Frame: “The value is 2.”",
          "Touch each dot.", "Writing 1. Response: “Count the dots.”", tell="“Count the dots, not the counter.”", tools=[DC(2)]),
        N("In this problem 1 counter has 10 dots.", "Its value is 10.", ["Count the top row: 5.", "Count on: 6 to 10.", "Write 10."],
          "Frame: “The value is 10.”", "Count the dots with a finger.", "Writing 5 (one row). Response: “Count both rows.”",
          tell="“Count both rows of dots.”", tools=[DC(10)]),
        N("In this problem each counter is worth 1.", "Count in 1s: 3.", ["Each counter: value 1.", "Count 1, 2, 3.", "Write 3."],
          "Frame: “The total is 3.”", "Touch each counter.", "Writing 1. Response: “Count all 3.”", tell="“Touch each one.”", tools=[{"k": "counters", "n": 3}]),
        N("In this problem each counter is worth 2.", "Count in 2s: 2, 4, 6, 8.", ["Each counter: value 2.", "Count 2, 4, 6, 8.", "Write 8."],
          "Frame: “The total is 8.”", "Put 2 cubes on each counter.", "Writing 4. Response: “Count in 2s.”",
          tell="“Count in 2s, not 1s.”", tools=[HS(2)]),
        N("In this problem each counter is worth 5.", "Count in 5s: 5, 10, 15.", ["Each counter: value 5.", "Count 5, 10, 15.", "Write 15."],
          "Frame: “The total is 15.”", "Hold up a hand of 5 for each counter.", "Writing 3. Response: “Count in 5s.”",
          tell="“Count in 5s.”", tools=[HS(5)]),
        N("In this problem we match a counter to a coin.", "The counter is worth 5, so it matches the 5 dh coin.",
          ["Count the dots: 5.", "Read the coins.", "Circle the 5 dh coin."], "Frame: “It is the same as a 5 dirham coin.”",
          "Hold the play coins.", "Circling 1 dh. Response: “What is the counter worth?”", tell="“Read the number on each coin.”", tools=[DC(5), CO(10, 1, 5)]),
        N("In this problem 4 coins are worth 10 dirhams each.", "Each coin is worth 10, so count in 10s: 40 dirhams.",
          ["Each coin: 10 dirhams.", "Count 10, 20, 30, 40.", "Write 40."], "Frame: “The total is 40 dirhams.”",
          "Use play 10 dh coins.", "Writing 4. Response: “What is each coin worth?”", tell="“Count in 10s.”",
          reveals="Unitises with coins. Skip if overloaded.", tools=[CO(10, 10, 10, 10)]),
        N("In this problem we find a total of 10.", "A: 5, 10. B: 2, 4, 6. Only A makes 10.",
          ["Count A in 5s: 5, 10.", "Count B in 2s: 2, 4, 6.", "Circle A."], "Frame: “A has a total value of 10.”",
          "Put cubes on each counter.", "Circling B (more counters). Response: “Count in the value.”", tell="“Count each set in its value.”",
          reveals="Compares totals, not counters. Skip if overloaded.", tools=[HS(5)]),
    ],
    "exit": [
        N("In this problem each counter is worth 2.", "Count in 2s: 10.", ["Count 2, 4, 6, 8, 10.", "Write 10."],
          "Read the question aloud.", "Read aloud; no prompting.", "Writing 5. Note it for tomorrow.", reveals="10: counts in the value.", tools=[HS(2)]),
        N("In this problem we match a counter to a coin.", "The counter has 1 dot: value 1, the 1 dh coin.", ["Count the dots.", "Circle the 1 dh coin."],
          "Read the question aloud.", "Read aloud.", "Circling 10 dh (the biggest). Note it.", reveals="Links a counter to a coin.", tools=[DC(1), CO(5, 10, 1)]),
    ],
})

# ---------- Visual / concrete support cards + warm-up wording and tools (QA qw1, 26 Nov additions) ----------
from lessons import _gd


def S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _support(L, cards):
    for sec, lst in cards.items():
        assert len(lst) == len(L[sec]), (sec, len(lst), len(L[sec]))
        for p, c in zip(L[sec], lst):
            kw = dict(getattr(p["guide"], "kw", {}) or {}); kw["support"] = c; p["guide"] = gd(**kw)


def VALUE(v):
    return S([f"Put a big counter on the table. Put {v} cube{'s' if v > 1 else ''} on it, one on each dot.", f"1 counter, {v} cubes: its value is {v}."],
             [f"Touch each dot on the counter: {', '.join(str(i) for i in range(1, v + 1))}.", f"Write {v} under it."],
             f"“1 counter. The value is {v}.”", [DC(v), {"k": "counters", "n": v}])


def TOTAL(v, n, coin=False):
    run = ", ".join(str(v * i) for i in range(1, n + 1))
    thing = "coin" if coin else "counter"
    return S([f"Make {n} cube towers of {v}, one for each {thing}." if v > 1 else f"Put 1 cube on each of the {n} counters.",
              f"Touch each tower and count in {v}s: {run}." if v > 1 else f"Count the cubes: {run}."],
             [f"Write {v} under each {thing}.", f"Count in {v}s along a number track: {run}."],
             f"“Each {thing} is worth {v}. Count in {v}s: {v * n}.”",
             [{"k": "hundred", "multiples": v, "window": [1, 50]} if v > 1 else {"k": "counters", "n": n}, CO(*([v] * n)) if v in (1, 5, 10) else {"k": "equalgroups", "groups": n, "each": v}])


def MATCH(v, order):
    return S([f"Put {v} cube{'s' if v > 1 else ''} on the counter.", "Put play coins in a row: " + ", ".join(f"{c} dh" for c in order) + ".", f"Find the coin that says {v}."],
             [f"Count the dots: {v}.", f"Point to each coin. Circle the one with {v} on it."], f"“The counter and the {v} dh coin are worth the same.”", [DC(v), CO(*order)])


_support(L, {
    "prereq": [VALUE(4),
               S(["Make cube pairs: 2, 4, 6.", "Add 1 more pair: 8."], ["Draw 4 pairs of dots.", "Write 2, 4, 6, 8 under them."], "“Each pair is 2. Count in 2s.”",
                 [HS(2), {"k": "numbertrack", "from": 0, "to": 10, "hide": [8]}]),
               S(["Lay down bundles of 10 straws: 10, 20, 30.", "One more bundle: 40."], ["Point down the 10s column of a hundred square."], "“Each bundle is 10.”",
                 [HS(10), {"k": "bundles", "tens": 4, "ones": 0}])],
    "ido": [VALUE(5), TOTAL(5, 4)],
    "wedo": [MATCH(10, [1, 5, 10]), TOTAL(2, 3), TOTAL(10, 3), TOTAL(2, 4)],
    "youdo": [VALUE(2), VALUE(10), TOTAL(1, 3), TOTAL(2, 4), TOTAL(5, 3), MATCH(5, [10, 1, 5]), TOTAL(10, 4, coin=True),
              S(["Build A: 2 towers of 5 cubes. Build B: 3 towers of 2.", "Count A in 5s: 5, 10. Count B in 2s: 2, 4, 6.", "A makes 10."],
                ["Write the value under each counter.", "Count each set in its value. Circle the set that makes 10."], "“More counters is not always more value.”",
                [HS(5), {"k": "equalgroups", "groups": 2, "each": 5}, {"k": "equalgroups", "groups": 3, "each": 2}])],
    "exit": [TOTAL(2, 5), MATCH(1, [5, 10, 1])],
})

L["warm4_guides"] = [
    _gd(intro="Count the apples.", steps=["Touch each apple once.", "Say one number for each apple.", "Write 7."], point="The last number we say tells how many.",
        ell="Frame: “There are 7 apples.”", tier2="Put a counter on each apple.", watch="Counting an apple twice. Response: “Touch each one once.”",
        tools=[{"k": "objects", "kind": "apple", "n": 7}],
        support=S(["Put 7 counters on a ten frame.", "Count: 5, then 6, 7."], ["Cross off each apple as you count."], "“Touch, then say the number.”", [{"k": "tenframe", "count": 7}])),
    _gd(intro="Find the square.", steps=["Look at each shape.", "Count the sides: 4 equal sides.", "Circle the square."],
        point="A square has 4 straight sides, all the same length, and 4 corners.", ell="Frame: “This is a square. It has 4 sides.”",
        tier2="Hold a real square block.", watch="Circling the triangle. Response: “Count the sides.”",
        tools=[{"k": "shapes2d", "shapes": ["circle", "square", "triangle"]}],
        support=S(["Feel a square, a circle and a triangle block.", "Count the sides of each."], ["Number the sides of the square: 1, 2, 3, 4."],
                  "“A square has 4 sides the same.”", [{"k": "shapes2d", "shape": "square", "show": ["sides"]}])),
    _gd(intro="What comes after 19?", steps=["Say 17, 18, 19.", "After 19 comes a new ten.", "Write 20."], point="After 19 comes 20: 2 tens.",
        ell="Frame: “After 19 comes 20.”", tier2="Point along a number track.", watch="Writing 110. Response: “19, then twenty.”",
        tools=[{"k": "numbertrack", "from": 15, "to": 22, "hide": [20]}],
        support=S(["Step along a floor number track: 17, 18, 19.", "One more step: 20."], ["Point to each number on a track. The next box is 20."], "“After 19 comes 20.”",
                  [{"k": "rekenrek", "beads": 20, "show": 19}])),
    _gd(intro="Add 3 and 2.", steps=["Show 3 fingers.", "Put up 2 more.", "Count: 5.", "Write 5."], point="3 and 2 more make 5.",
        ell="Frame: “3 and 2 make 5.”", tier2="Use 3 red and 2 yellow cubes.", watch="Writing 32. Response: “3 and 2 more. Count them.”",
        tools=[{"k": "fingers", "n": 5}, {"k": "tenframe", "count": 5}],
        support=S(["Put 3 red and 2 yellow counters on a five frame.", "Count them all: 5."], ["Draw 3 dots and 2 dots.", "Count all: 5."], "“3 and 2 more is 5.”",
                  [{"k": "tenframe", "count": 5}])),
]

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Kindergarten CCSS: Coin values and counting in their value are money, Grade 2 (2.MD.C.8)."

# ---------- best tools (27 Nov; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# Unitising: one counter (or coin) can stand for 2, 5 or 10. The value of one counter: its dot card (the counter's
# number seen at once) first, then the counter's value as a coin or ones (counters) second. A total: the counters as
# equal groups of that value first, the skip count as jumps on a number line second, the coins of that value third.
from lessons import set_best, set_support_tools  # noqa: E402
DC = lambda v: {"k": "dotcards", "n": v, "layout": "frame" if v == 10 else "dice"}
CO = lambda *c: {"k": "coins", "coins": list(c), "grade": "K"}
EG = lambda g, v: {"k": "equalgroups", "groups": g, "each": v, "total": "?", "answer": g * v}
NJ = lambda g, v: {"k": "numberline", "from": 0, "to": max(10, g * v), "step": v, "labels": "all", "jumps": [[i * v, (i + 1) * v, f"+{v}"] for i in range(g)], "marks": [{"at": g * v, "show": "?", "answer": g * v}]}
TOT = lambda g, v: [EG(g, v), NJ(g, v), CO(*[v] * g)]
VAL = lambda v: [DC(v), {"k": "counters", "n": v, "rows": 5}, CO(v)]
MATCH = lambda v, coins: [DC(v), CO(*coins), {"k": "counters", "n": v, "rows": 5}]
set_best(L, {
    "warm": [
        [{"k": "countmat", "n": 7, "kind": "apple", "layout": "scatter"}, {"k": "objects", "kind": "apple", "n": 7}, {"k": "tenframe", "count": 7}],
        [{"k": "shapes2d", "shapes": ["circle", "square", "triangle"], "show": ["sides"]}, {"k": "patternblocks", "pieces": ["square", "triangle"]}],
        [{"k": "numbertrack", "from": 15, "to": 22, "hide": [20], "marker": 19}, {"k": "rekenrek", "beads": 20, "show": 19}, {"k": "tenframe", "count": 10, "count2": 9, "frames": 2}],
        [{"k": "tenframe", "count": 3, "count2": 2}, {"k": "fingers", "n": 5}, {"k": "partwhole", "whole": "?", "parts": [3, 2], "answer": 5}],
    ],
    "prereq": [
        [DC(4), {"k": "flashdots", "n": 4, "style": "dice", "seconds": 2}, {"k": "counters", "n": 4}],
        [NJ(4, 2), {"k": "hundred", "multiples": 2, "window": [1, 20]}, {"k": "cube", "towers": [2, 2, 2, 2]}],
        [NJ(4, 10), {"k": "bundles", "tens": 4, "ones": 0}, {"k": "hundred", "multiples": 10}],
    ],
    "ido": [VAL(5), TOT(4, 5)],
    "wedo": [MATCH(10, [1, 5, 10]), TOT(3, 2), TOT(3, 10), [EG(4, 2), NJ(4, 2), {"k": "counters", "n": 8, "rows": 2}]],
    "youdo": [VAL(2), VAL(10), [{"k": "counters", "n": 3}, CO(1, 1, 1), NJ(3, 1)], TOT(4, 2), TOT(3, 5), MATCH(5, [10, 1, 5]), TOT(4, 10),
              [EG(2, 5), EG(3, 2), NJ(2, 5)]],
    "exit": [TOT(5, 2), MATCH(1, [5, 10, 1])],
})
set_support_tools(L, {
    "warm": [
        ({"k": "tenframe", "count": 7}, {"k": "objects", "kind": "apple", "n": 7}),
        ({"k": "patternblocks", "pieces": ["square", "triangle"]}, {"k": "shapes2d", "shape": "square", "show": ["sides"]}),
        ({"k": "rekenrek", "beads": 20, "show": 19}, {"k": "numbertrack", "from": 17, "to": 20, "hide": [20]}),
        ({"k": "tenframe", "count": 3, "count2": 2}, {"k": "dotcards", "n": 5, "layout": "line", "parts": [3, 2]}),
    ],
    "prereq": [({"k": "counters", "n": 4}, DC(4)), ({"k": "cube", "towers": [2, 2, 2, 2]}, NJ(4, 2)), ({"k": "bundles", "tens": 4, "ones": 0}, NJ(4, 10))],
    "ido": [({"k": "counters", "n": 5}, DC(5)), (CO(5, 5, 5, 5), NJ(4, 5))],
    "wedo": [(CO(1, 5, 10), DC(10)), (EG(3, 2), NJ(3, 2)), (CO(10, 10, 10), NJ(3, 10)), (EG(4, 2), NJ(4, 2))],
    "youdo": [({"k": "counters", "n": 2}, DC(2)), ({"k": "counters", "n": 10, "rows": 5}, DC(10)), (CO(1, 1, 1), {"k": "counters", "n": 3}), (EG(4, 2), NJ(4, 2)),
              (CO(5, 5, 5), NJ(3, 5)), (CO(10, 1, 5), DC(5)), (CO(10, 10, 10, 10), NJ(4, 10)), ([EG(2, 5), EG(3, 2)], NJ(2, 5))],
    "exit": [(EG(5, 2), NJ(5, 2)), (CO(5, 10, 1), DC(1))],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show how many apples with your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): 7', tool={'k': 'countmat', 'n': 7, 'kind': 'apple', 'layout': 'scatter'}),
        dict(mode='point', prompt='Point to the square.', at='middle', correct_when='Points to the square (in the middle)', tool={'k': 'shapes2d', 'shapes': ['circle', 'square', 'triangle'], 'show': ['sides']}),
        dict(mode='tap', card='number', prompt='Point to the number that comes next.', choices=[19, 20, 21], answer=20, correct_when='Points to or taps 20: 20', tool={'k': 'numbertrack', 'from': 15, 'to': 22, 'hide': [20], 'marker': 19}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'tenframe', 'count': 3, 'count2': 2}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show how many dots with your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'dotcards', 'n': 4, 'layout': 'dice'}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[6, 8, 10], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8', tool={'k': 'numberline', 'from': 0, 'to': 10, 'step': 2, 'labels': 'all', 'jumps': [[0, 2, '+2'], [2, 4, '+2'], [4, 6, '+2'], [6, 8, '+2']], 'marks': [{'at': 8, 'show': '?', 'answer': 8}]}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[30, 40, 50], answer=40, correct_when='Shows the 40 card: 40', tool={'k': 'numberline', 'from': 0, 'to': 40, 'step': 10, 'labels': 'all', 'jumps': [[0, 10, '+10'], [10, 20, '+10'], [20, 30, '+10'], [30, 40, '+10']], 'marks': [{'at': 40, 'show': '?', 'answer': 40}]}),
    ],
    "ido": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'dotcards', 'n': 5, 'layout': 'dice'}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for the total.', choices=[15, 20, 25], answer=20, correct_when='Shows the 20 card: 20', tool={'k': 'equalgroups', 'groups': 4, 'each': 5, 'total': '?', 'answer': 20}),
    ],
    "wedo": [
        dict(mode='point', prompt='Point to the coin with the same value as the counter.', correct_when='Points to the 10 dh coin', tool={'k': 'dotcards', 'n': 10, 'layout': 'frame'}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[4, 6, 8], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'equalgroups', 'groups': 3, 'each': 2, 'total': '?', 'answer': 6}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for the total.', choices=[20, 30, 40], answer=30, correct_when='Shows the 30 card: 30', tool={'k': 'equalgroups', 'groups': 3, 'each': 10, 'total': '?', 'answer': 30}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Tiny right?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): False. The total value is 8.', tool={'k': 'equalgroups', 'groups': 4, 'each': 2, 'total': '?', 'answer': 8}),
    ],
    "youdo": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 (fingers or the 2 card): 2', tool={'k': 'dotcards', 'n': 2, 'layout': 'dice'}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 (fingers or the 10 card): 10', tool={'k': 'dotcards', 'n': 10, 'layout': 'frame'}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3', tool={'k': 'counters', 'n': 3}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[6, 8, 10], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8', tool={'k': 'equalgroups', 'groups': 4, 'each': 2, 'total': '?', 'answer': 8}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for the total.', choices=[10, 15, 20], answer=15, correct_when='Shows the 15 card: 15', tool={'k': 'equalgroups', 'groups': 3, 'each': 5, 'total': '?', 'answer': 15}),
        dict(mode='point', prompt='Point to the coin with the same value as the counter.', correct_when='Points to the 5 dh coin', tool={'k': 'dotcards', 'n': 5, 'layout': 'dice'}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for the total.', choices=[30, 40, 50], answer=40, correct_when='Shows the 40 card: 40 dirhams', tool={'k': 'equalgroups', 'groups': 4, 'each': 10, 'total': '?', 'answer': 40}),
        dict(mode='point', prompt='Point to the set with a total value of 10.', at=1, correct_when='Points to A (5, 10). B is 6.', tool={'k': 'equalgroups', 'groups': 2, 'each': 5, 'total': '?', 'answer': 10}),
    ],
    "exit": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[8, 10, 12], answer=10, correct_when='Shows 10 (fingers or the 10 card): 10', tool={'k': 'equalgroups', 'groups': 5, 'each': 2, 'total': '?', 'answer': 10}),
        dict(mode='point', prompt='Point to the coin with the same value as the counter.', correct_when='Points to the 1 dh coin', tool={'k': 'dotcards', 'n': 1, 'layout': 'dice'}),
    ],
})
