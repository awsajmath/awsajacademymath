"""Kindergarten · Count in coins (site: "Count in coins (US: dollars & cents)").
Sources: WRM Y1 Summer Block 5 (Money) Step 4 teaching slides, worksheet, true or false, TA pre-teach and its Guide D
teaching guide (Curriculum Hub). Money is Qatari, as Tim set (24 Nov, Q7, Q8, Q15c): plain gray dirham coins, K amounts in
dirhams. WRM counts 2p coins in 2s; we have no 2 dh coin, so we count 1 dh coins in 1s, 5 dh coins in 5s and 10 dh coins in
10s. The site title "(US: dollars & cents)" fails the money-word check, so the title here is "Count in coins"; the site
entry needs renaming to link it (flagged). Built by year batch yb22 in the new design."""
from lessons import BOX, choices, yes_no, _gd
from defs.k_number_bonds_to_10 import wshapes
from defs._w07_k import objs
from defs._k_w09 import trk
from defs._yb22 import add_intros, add_tools, kcoins, kfr, warm_guide
import svg

M = lambda coins: {"k": "coins", "coins": list(coins)}
HS = lambda sh: {"k": "hundred", "window": [1, 50], "shade": sh}
DH = kfr("{B} dirhams")


def row_track(n, v, show=0, cell=None):
    """n coins of v dh, each above a box of the count (show = how many boxes are filled in)."""
    vals = [v * (i + 1) if i < show else None for i in range(n)]
    cell = cell or (60 if n > 4 else 84)
    return svg.stack(kcoins(*[v] * n, gap=cell - 2 * {1: 25, 5: 27, 10: 28}[v] + 4), trk(vals, cell=cell, h=50 if n > 4 else 62, fs=24 if n > 4 else 30), gap=8)


L = dict(
    id="K_Count_in_coins", warm_h=30, check_h=46,
    tools=["coins", "numbertrack", "hundred"],
    grade="Kindergarten",
    title="Count in coins (dirhams)",
    slug="k-count-in-coins",
    ican="I can count coins in 1s, 5s and 10s to find the total.",
    ccss="",
    wrm="WRM Year 1 · Summer Block 5 · Step 4",
    student_intro="In this lesson we will count coins in 1s, 5s and 10s to find the total.",
    warm4=[
        dict(q=f'How many balls?<div class="vis">{objs("ball", 8, per=4, s=40)}</div><p class="big">{BOX}</p>', a="8", slide="How many balls?", strand="Count", when="fluency", calc=False),
        dict(q=f'Circle the <b>triangle</b>.<div class="vis">{wshapes("square", "tri", "circle")}</div>', a="the triangle (2nd shape)", slide="Circle the triangle.", strand="Shape", when="last term", calc=False),
        dict(q=f'Circle the <b>10 dh</b> coin.<div class="vis">{kcoins(5, 10, 1)}</div>', a="the 10 dh coin (2nd)", slide="Circle the 10 dh coin.", strand="Coins", when="last week", calc=False),
        dict(q=f'Circle the greater number.{choices([4, 7])}', a="7", slide="4 or 7: which is greater?", strand="Compare numbers", when="last month", calc=False),
    ],
    prereq=[
        dict(q=f'10, 20, 30, ? Circle.{choices([31, 40])}', a="40", slide="Count in 10s: 10, 20, 30, ___ : 31 or 40?"),
        dict(q=f'5, 10, 15, ? Circle.{choices([20, 16])}', a="20", slide="Count in 5s: 5, 10, 15, ___ : 20 or 16?"),
        dict(q=f'Circle the <b>5 dh</b> coin.<div class="vis">{kcoins(10, 5)}</div>', a="the 5 dh coin", slide="Circle the 5 dh coin."),
    ],
    intro=dict(
        vocab=[("coin", "round money"), ("value", "what it is worth"), ("total", "all of it together")],
        svg=row_track(4, 10, show=4),
        rule="Read the value of the coins. 10 dh coins: count in 10s. 5 dh coins: count in 5s. 1 dh coins: count in 1s. The last number is the total.",
        stem="Each coin is worth ___ dirhams, so I count in ___s. The total is ___ dirhams.",
    ),
    ido=[
        dict(wide=True, prompt="Count the 5 dh coins in 5s. Find the total.", svg=row_track(6, 5, show=2), work=DH, a="5, 10, 15, 20, 25, 30. 30 dirhams.",
             notes="DO: Touch each coin. SAY: “Each coin is worth 5 dirhams, so I count in 5s: 5, 10, 15, 20, 25, 30.” “The last number is the total: 30 dirhams.”"),
        dict(wide=True, prompt="Count the 1 dh coins in 1s. Find the total.", svg=row_track(7, 1, show=2), work=DH, a="7 dirhams.",
             notes="SAY: “Each coin is worth 1 dirham, so I count in 1s.” Count to 7. “The total is 7 dirhams.”"),
    ],
    wedo=[
        dict(wide=True, prompt="Count the 10 dh coins in 10s. Find the total.", svg=row_track(4, 10), work=DH, a="10, 20, 30, 40. 40 dirhams.",
             notes="Partners: A touches each coin, B says the count in 10s. “The total is 40 dirhams.”"),
        dict(wide=True, prompt="Which is more? Circle the bigger total.", svg=kcoins([1, 1, 1], [5]), work=choices(["3 dirhams", "5 dirhams"]),
             a="5 dirhams (one 5 dh coin is more than three 1 dh coins)",
             notes="ASK: “How much are the 1 dh coins?” 3 dirhams. “The 5 dh coin?” 5 dirhams. SAY: “More coins does not always mean more money.”"),
        dict(wide=True, prompt="A ticket costs 20 dirhams. How many 10 dh coins do you need?", svg=kcoins(10, 10, 10, 10), work=kfr("{B} coins"), a="2 (10, 20)",
             notes="Count in 10s and stop at 20: “10, 20.” “2 coins.” ASK: “How many 5 dh coins would you need?” 4."),
    ],
    youdo=[
        dict(stars=1, wide=True, prompt="Count the 1 dh coins. Find the total.", svg=kcoins(1, 1, 1, 1, 1), work=DH, a="5 dirhams"),
        dict(stars=1, wide=True, prompt="Count in 10s. Find the total.", svg=row_track(3, 10), work=DH, a="10, 20, 30. 30 dirhams."),
        dict(stars=2, wide=True, prompt="Count in 5s. Find the total.", svg=row_track(4, 5), work=DH, a="5, 10, 15, 20. 20 dirhams."),
        dict(stars=2, wide=True, prompt="Which is more? Circle.", svg=kcoins([10, 10], [5, 5, 5]), work=choices(["20 dirhams", "15 dirhams"]),
             a="20 dirhams (two 10 dh coins)"),
        dict(stars=3, wide=True, prompt="Fatima says: “There are 6 coins, so there are 6 dirhams.” Is Fatima right?", svg=kcoins(5, 5, 5, 5, 5, 5),
             work=yes_no() + DH, a="No. Each coin is 5 dirhams: 5, 10, 15, 20, 25, 30. 30 dirhams."),
    ],
    exit=[
        dict(wide=True, prompt="Count the 10 dh coins. Find the total.", svg=kcoins(10, 10, 10, 10, 10), work=DH, a="50 dirhams"),
        dict(wide=True, prompt="Which is more? Circle.", svg=kcoins([5, 5], [1, 1, 1, 1]), work=choices(["10 dirhams", "4 dirhams"]), a="10 dirhams"),
    ],
)

L["guide_src"] = "Guide D · WRM Y1 · Summer · Block 5 · Step 4 · Count in coins (adapted to Qatari dirhams)"
L["guide_url"] = "https://drive.google.com/file/d/1Pqw6L1oa1z_UVUw6K2eOFJ62hSXiNF8t/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>Coins of the same value are counted in 1s, 5s or 10s to find the total: “Each coin is worth ___ dirhams, so I count in ___s. The total is ___ dirhams.”</p>
<div class="dnm"><b>Do not miss:</b> the value of the coin decides how we count. The number of coins is not the total (6 coins of 5 dh is 30 dirhams).</div>
<h4>Key model</h4><p>A row of coins over a number track: one coin over each box, the last box is the total.</p>
<h4>Avoid</h4><p>US coins and names. Counting coins in 1s when they are 5 dh or 10 dh.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: count objects (fluency), shape (last term), coins (last week), compare numbers (last month).</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Count in 10s: 40.</li><li>Count in 5s: 20.</li><li>Find the 5 dh coin.</li></ul>
<div class="dnm"><b>Gate:</b> if counting in 5s and 10s is not secure, count on the hundred square first.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>coin</b> = round money</li><li><b>value</b> = what it is worth</li><li><b>total</b> = all of it together</li></ul>
<h4>Routine</h4><p>Read the coin → choose the count (1s, 5s, 10s) → touch and count → the last number is the total.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>5 dh coins: count in 5s to 30.</li><li>1 dh coins: count in 1s to 7.</li></ol>
<h4>Watch for</h4><ul><li><b>Counts the coins (6) for 6 × 5 dh:</b> “Each coin is 5 dirhams. Count in 5s.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>A touches each coin, B says the count. Swap.</p>
<h4>Watch for</h4><ul><li><b>More coins = more money:</b> “Find each total first, then compare.”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Read each question aloud. Paper coins and a 1 to 50 track on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: one kind of coin, counted to a total. Leave Fatima (★★★) for later.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>Five 10 dh coins: 50 dirhams.</li><li>Two 5 dh coins (10 dirhams) is more than four 1 dh coins (4 dirhams).</li></ul>
<h4>Show call</h4><p>Show four 5 dh coins. “Mo says 4 dirhams. True or false?” (False: 20 dirhams.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: the 4 warm-up boxes and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“Each coin is worth ___ dirhams, so I count in ___s.” “The total is ___ dirhams.”</p><h4>Support</h4><p>Paper coins 1, 5, 10 dh, a number track, the hundred square.</p>""",
}
L["warm_guide"] = warm_guide("Touch and count each ball once; trace each shape; read each coin aloud; build towers of 4 and 7.")
L["learn_guide"] = _gd(intro="In this part we learn 3 words: coin, value and total.",
                       point="The value of each coin tells us how to count: 10 dh coins in 10s, because each coin is 10 dirhams.",
                       ell="Pre-teach total: sweep a hand over all the coins. Frame: “The total is ___ dirhams.”",
                       student="“Each coin is worth ___ dirhams, so I count in ___s. The total is ___ dirhams.” Choral, partner, alone.",
                       tier2="Put one paper coin on each box of a number track; read the last box.")
for p, g in zip(L["prereq"], [
    _gd(point="Counting in 10s adds a whole ten each time, so after 30 comes 40, not 31.", say="“10, 20, 30, then?”", ell="Choral count in 10s with a clap.", tier2="Hundred square: the tens column.", watch="Circling 31. Response: “Add a whole ten.”"),
    _gd(point="Counting in 5s adds 5 each time, so after 15 comes 20, not 16.", say="“5, 10, 15, then?”", ell="Choral count in 5s.", tier2="Hand of 5 fingers for each step.", watch="Circling 16. Response: “Add 5, not 1.”"),
    _gd(point="The number on a coin is its value: what it is worth. The 5 dh coin is worth 5 dirhams.", say="“Read the number on each coin.”", ell="Frame: “This is a 5 dirham coin.”", tier2="Hold paper coins 5 and 10.", watch="Circling 10. Response: “Which coin says 5?”"),
]): p["guide"] = g
for p, g in zip(L["ido"], [
    _gd(point="5 dh coins: count in 5s; the last number is the total.", say="“Each coin is worth 5 dirhams, so I count in 5s.”", student="“The total is 30 dirhams.”",
        steps=["Read the coin: 5 dh.", "Count in 5s, one coin each: 5, 10, 15, 20, 25, 30.", "The total is 30 dirhams."],
        ell="Point to each coin and its box as you count.", tier2="Paper coins on a track.", watch="Saying 6. Response: “6 coins. Each is 5 dirhams. Count in 5s.”",
        tools=[M([5] * 6), {"k": "numbertrack", "from": 5, "to": 30}]),
    _gd(point="1 dh coins: count in 1s.", say="“Each coin is worth 1 dirham, so I count in 1s.”", student="“The total is 7 dirhams.”",
        steps=["Read the coin: 1 dh.", "Count in 1s: 1 to 7.", "The total is 7 dirhams."], ell="Count aloud together.", tier2="Move each coin as you count.",
        watch="Counting in 5s. Response: “What does the coin say? 1.”", tools=[M([1] * 7)]),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="10 dh coins: count in 10s to 40.", say="“What does each coin say? So we count in?”", ell="Frame: “The total is ___ dirhams.”", tier2="Hundred square: tens column.",
        watch="Writing 4. Response: “4 coins. Count in 10s.”", tools=[M([10] * 4), HS([10, 20, 30, 40])]),
    _gd(point="Find each total, then compare: 5 is more than 3.", say="“How much are the 1 dh coins? How much is the 5 dh coin?”", ell="Frame: “___ dirhams is more than ___ dirhams.”",
        tier2="Count both on a track.", watch="Choosing 3 coins because there are more coins. Response: “Count the dirhams, not the coins.”", tools=[M([1, 1, 1, 5])]),
    _gd(point="Count in 10s and stop at 20: 2 coins.", say="“Count in 10s. Stop at 20.”", ell="Teach “costs” = the money you pay.", tier2="Move paper coins one at a time.",
        watch="Writing 4 (all coins). Response: “Stop when you reach 20.”", tools=[M([10, 10, 10, 10])]),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="★ 1 dh coins: 5 dirhams.", steps=["Read the coin: 1 dh.", "Count in 1s.", "Write 5."], tell="“Each coin is 1 dirham.”",
        ell="Frame: “The total is 5 dirhams.”", tier2="Touch each coin.", watch="Writing 1. Response: “Count all the coins.”", tools=[M([1] * 5)]),
    _gd(point="★ 10 dh coins: 30 dirhams.", steps=["Read the coin: 10 dh.", "Count in 10s: 10, 20, 30.", "Write 30."], tell="“Write the count in each box.”",
        ell="Frame: “Each coin is worth 10 dirhams.”", tier2="Hundred square: tens column.", watch="Writing 3. Response: “Count in 10s.”", tools=[M([10] * 3)]),
    _gd(point="★★ 5 dh coins: 20 dirhams.", steps=["Read the coin: 5 dh.", "Count in 5s: 5, 10, 15, 20.", "Write 20."], tell="“Count in 5s, one coin each.”",
        ell="Frame: “I count in 5s.”", tier2="Hand of 5 fingers for each coin.", watch="Writing 4. Response: “Each coin is 5 dirhams.”", tools=[M([5] * 4)]),
    _gd(point="★★ Compare totals: 20 is more than 15.", steps=["Count the 10 dh coins: 20.", "Count the 5 dh coins: 15.", "Circle 20 dirhams."],
        tell="“Count the money in each group first.”", ell="Frame: “___ dirhams is more.”", tier2="Count each group on a track.",
        watch="Circling 15 (3 coins is more coins). Response: “Count the dirhams, not the coins.”", tools=[M([10, 10, 5, 5, 5])]),
    _gd(point="★★★ 6 coins of 5 dh is 30 dirhams, not 6.", steps=["Read the coin: 5 dh.", "Count in 5s: 30.", "Circle No.", "Write 30."],
        tell="“Is each coin 1 dirham?”", ell="Frame: “Fatima is not right because ___.”", tier2="Count in 5s on the hundred square.",
        watch="Agreeing with Fatima. Response: “Read the coin. Count in 5s.”", reveals="Knows the value, not the number of coins, gives the total. Skip if overloaded.", tools=[M([5] * 6)]),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="Five 10 dh coins: each is 10 dirhams, so 10, 20, 30, 40, 50: 50 dirhams.", reveals="Counts in 10s to a total.", ell="Read it aloud.", tier2="Allow paper coins.", watch="Writing 5. Note it.", tools=[M([10] * 5)]),
    _gd(point="Two 5 dh coins are 10 dirhams, more than four 1 dh coins (4 dirhams): fewer coins can be more money.", reveals="Compares totals, not the number of coins.", ell="Read it aloud.", tier2="Allow paper coins.", watch="Circling 4 dirhams (more coins). Note it.", tools=[M([5, 5, 1, 1, 1, 1])]),
]): p["guide"] = g
add_intros(L,
    prereq=["In this problem we count in 10s.", "In this problem we count in 5s.", "In this problem we find the 5 dh coin."],
    ido=["In this problem we count 5 dh coins in 5s.", "In this problem we count 1 dh coins in 1s."],
    wedo=["In this problem we count 10 dh coins in 10s.", "In this problem we find which is more money.", "In this problem we pay 20 dirhams with 10 dh coins."],
    youdo=["In this problem we count 1 dh coins.", "In this problem we count 10 dh coins.", "In this problem we count 5 dh coins.",
           "In this problem we find which is more money.", "In this problem we check Fatima's idea."],
    exit=["In this problem we count 10 dh coins.", "In this problem we find which is more money."])
L["ido"].pop(1)  # 1 dh coins in 1s: You Do 1; K cap 4 pages

# ---------- 26 Nov (Tim 1, 2, 3, 9): Visual / concrete support card on every problem, warm-up guides, pre-loaded tools ----------
def S(concrete, visual, say, tools, ideas=None, ptools=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    if ptools: d["_ptools"] = ptools
    return d


def add_support(L, cards):
    """these notes are plain _gd strings: the card is appended; _ptools adds a Tools row first if the note has none."""
    for sec, lst in cards.items():
        assert len(lst) == len(L[sec]), (sec, len(lst), len(L[sec]))
        for p, c in zip(L[sec], lst):
            c = dict(c); g = p.get("guide", "")
            pt = c.pop("_ptools", None)
            if pt and not g.startswith('<div class="gtools"'):
                g = _gd(tools=pt) + g
            p["guide"] = g + _gd(support=c)


def WG(intro, steps, point, ell, tier2, watch, tools, support):
    return _gd(intro=intro, steps=steps, point=point, ell=ell, tier2=tier2, watch=watch, tools=tools, support=support)


TEN = lambda a, b=0: {"k": "numbertrack", "from": a, "to": b} if b else {"k": "numbertrack", "from": 0, "to": a}
add_support(L, {
    "prereq": [
        S(["Make 4 bundles of 10 straws.", "Touch each bundle: 10, 20, 30.", "Touch the last: 40."], ["Draw 4 tens sticks.", "Write 10, 20, 30, 40 under them.", "Circle 40."],
          "“Each bundle is 10 more.”", [{"k": "bundles", "tens": 4, "ones": 0}, HS([10, 20, 30, 40])], ptools=[HS([10, 20, 30, 40])]),
        S(["Hold up 1 hand: 5. Add a hand each time: 10, 15.", "One more hand: 20.", "Circle 20."], ["Draw 4 hands (or 4 rows of 5 dots).", "Write 5, 10, 15, 20.", "Circle 20."],
          "“Each hand is 5 more.”", [HS([5, 10, 15, 20]), {"k": "fingers", "n": 5}], ptools=[HS([5, 10, 15, 20])]),
        S(["Hold a paper 10 dh coin and a paper 5 dh coin.", "Read the number on each.", "Hold up the 5."], ["Draw 2 circles. Write 10 dh and 5 dh in them.", "Circle the 5 dh."],
          "“The number on the coin is its value.”", [M([10, 5])], ptools=[M([10, 5])]),
    ],
    "ido": [
        S(["Put 6 paper 5 dh coins on a number track, one per box.", "Touch each coin and say 5, 10, 15, 20, 25, 30.", "The last number is the total: 30."],
          ["Draw 6 circles with 5 in each.", "Write 5, 10, 15, 20, 25, 30 under them.", "Ring 30."],
          "“6 coins, but each is worth 5 dirhams. The total is 30 dirhams.”", [M([5] * 6), HS([5, 10, 15, 20, 25, 30])]),
    ],
    "wedo": [
        S(["Put 4 paper 10 dh coins in a row.", "Swap each coin for a bundle of 10 straws.", "Count the bundles: 10, 20, 30, 40."],
          ["Draw 4 circles with 10 in each.", "Write 10, 20, 30, 40 under them.", "Ring 40."], "“Each coin is worth 10 dirhams: count in 10s.”",
          [M([10] * 4), {"k": "bundles", "tens": 4, "ones": 0}]),
        S(["Swap each 1 dh coin for 1 cube: 3 cubes.", "Swap the 5 dh coin for 5 cubes.", "Stand the towers side by side: 5 is taller."],
          ["Draw 3 dots for the 1 dh coins.", "Draw 5 dots for the 5 dh coin.", "Match the dots: 5 is more."], "“More coins is not always more money.”",
          [M([1, 1, 1, 5]), {"k": "compare", "a": 3, "b": 5}]),
        S(["Put paper 10 dh coins on the ticket one at a time.", "Count: 10, 20. Stop at 20.", "Count the coins used: 2."], ["Draw the coins.", "Write 10, 20 under them and stop.", "Count the coins: 2."],
          "“Stop counting when you reach the price.”", [M([10, 10]), HS([10, 20])]),
    ],
    "youdo": [
        S(["Put 5 paper 1 dh coins in a row.", "Touch each and count: 1 to 5.", "The total is 5 dirhams."], ["Draw 5 circles with 1 in each.", "Write 1 to 5 under them."],
          "“Each coin is 1 dirham: count in 1s.”", [M([1] * 5), TEN(1, 5)]),
        S(["Swap each 10 dh coin for a bundle of 10.", "Count: 10, 20, 30.", "The total is 30 dirhams."], ["Write 10, 20, 30 in the boxes."],
          "“Each coin is 10 dirhams.”", [M([10] * 3), {"k": "bundles", "tens": 3, "ones": 0}]),
        S(["Put 4 paper 5 dh coins in a row.", "Show a hand of 5 fingers for each: 5, 10, 15, 20.", "The total is 20 dirhams."], ["Write 5, 10, 15, 20 in the boxes.", "Ring 20."],
          "“Each coin is 5 dirhams: count in 5s.”", [M([5] * 4), HS([5, 10, 15, 20])]),
        S(["Count the 10 dh coins: 10, 20.", "Count the 5 dh coins: 5, 10, 15.", "Make cube towers of 20 and 15: 20 is taller."],
          ["Write 10, 20 under the 10 dh coins.", "Write 5, 10, 15 under the 5 dh coins.", "Circle 20 dirhams."], "“Count the dirhams, not the coins.”",
          [M([10, 10, 5, 5, 5]), {"k": "compare", "a": 20, "b": 15}]),
        S(["Put 6 paper 5 dh coins in a row.", "Count in 5s: 5, 10, 15, 20, 25, 30.", "30 dirhams, not 6: Fatima is not right."],
          ["Draw 6 circles with 5 in each.", "Write 5, 10 ... 30 under them.", "Circle No. Write 30."], "“The value of each coin tells us how to count.”",
          [M([5] * 6), HS([5, 10, 15, 20, 25, 30])]),
    ],
    "exit": [
        S(["Swap each 10 dh coin for a bundle of 10.", "Count: 10, 20, 30, 40, 50.", "(Reteach after the exit ticket.)"], ["Write 10, 20, 30, 40, 50 under the coins."],
          "“Each coin is 10 dirhams.”", [M([10] * 5), HS([10, 20, 30, 40, 50])]),
        S(["Swap each coin for cubes: 5 and 5, then 1, 1, 1, 1.", "Make 2 towers: 10 and 4.", "(Reteach after the exit ticket.)"], ["Write 5, 10 under the 5 dh coins.", "Write 1, 2, 3, 4 under the 1 dh coins.", "Circle 10 dirhams."],
          "“2 coins can be more money than 4 coins.”", [M([5, 5, 1, 1, 1, 1]), {"k": "compare", "a": 10, "b": 4}]),
    ],
})

L["warm4_guides"] = [
    WG("In this box we count the balls.", ["Touch each ball once.", "Say one number for each.", "Write 8."], "Each ball gets one number. The last number tells how many.",
       "Frame: “There are ___ balls.”", "Cross out each ball as you count.", "Counting a ball twice. Response: “Touch each one once.”",
       [{"k": "objects", "kind": "ball", "n": 8, "color": "yellow"}],
       S(["Put 8 counters in 2 rows of 4.", "Touch and count each one."], ["Draw 2 rows of 4 dots.", "Count them: 8."], "“The last number tells how many.”", [{"k": "counters", "n": 8, "rows": 4}])),
    WG("In this box we find the triangle.", ["Look at the 3 shapes.", "Count the sides.", "Circle the shape with 3 sides."], "A triangle has 3 straight sides and 3 corners.",
       "Frame: “It is a triangle. It has 3 sides.”", "Trace each shape with a finger.", "Circling the square. Response: “Count the sides.”",
       [{"k": "shapes2d", "shapes": ["square", "triangle", "circle"], "show": ["sides"]}],
       S(["Hold a square, a triangle and a circle block.", "Count the sides of each.", "Hold up the one with 3 sides."], ["Draw the 3 shapes.", "Dot each corner.", "3 dots: triangle."],
         "“3 sides, 3 corners: a triangle.”", [{"k": "shapes2d", "shapes": ["square", "triangle", "circle"], "show": ["sides"]}])),
    WG("In this box we find the 10 dh coin.", ["Read the number on each coin.", "Find 10 dh.", "Circle it."], "The number on a coin is its value.",
       "Frame: “This is a 10 dirham coin.”", "Hold paper coins 1, 5 and 10.", "Circling the biggest-looking coin. Response: “Read the number.”",
       [M([5, 10, 1])], S(["Lay paper coins 5, 10 and 1.", "Read each one aloud.", "Pick up the 10."], ["Draw 3 circles: 5, 10, 1.", "Circle 10."],
                          "“Read the number to know the value.”", [M([5, 10, 1])])),
    WG("In this box we find the greater number.", ["Read 4 and 7.", "Count to 7: 4 comes first.", "Circle 7."], "The greater number comes later when we count, so it is more.",
       "Frame: “7 is greater than 4.”", "Build towers of 4 and 7 cubes.", "Circling 4. Response: “Which tower is taller?”", [{"k": "compare", "a": 4, "b": 7}],
       S(["Build a tower of 4 and a tower of 7.", "Stand them side by side.", "The taller one is 7."], ["Draw 4 dots and 7 dots in 2 rows.", "Match them: 7 has 3 more."],
         "“7 is more than 4.”", [{"k": "compare", "a": 4, "b": 7}])),
]

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Kindergarten CCSS: Counting money in 5s and 10s is Grade 2 (2.MD.C.8, 2.NBT.A.2)."

# ---------- best tools (27 Nov, handoff/team/BESTTOOLS.md, PK/K wave): the lesson's own model first (pre-loaded with ----------
# this problem's numbers), then the concrete or picture bridge, then another view. Planned keys show as "coming soon".
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "objects", "kind": "ball", "n": 8, "color": "yellow"}, {"k": "countmat", "n": 8, "kind": "ball", "layout": "scatter"}, {"k": "tenframe", "count": 8}],
        [{"k": "shapes2d", "shapes": ["square", "triangle", "circle"], "show": ["sides"]}, {"k": "geoboard", "size": 5, "shapes": [[[0, 0], [4, 0], [2, 3]]], "show": ["sides", "vertices"]}, {"k": "patternblocks", "pieces": ["triangle"]}],
        [{"k": "coins", "coins": [5, 10, 1]}, {"k": "hundred", "window": [1, 50]}],
        [{"k": "cube", "towers": [4, 7, 4]}, {"k": "numberline", "from": 0, "to": 10, "labels": "all", "marks": [4, 7, 4]}, {"k": "compare", "a": 4, "b": 7}],
    ],
    "prereq": [
        [{"k": "hundred", "window": [1, 50], "shade": [10, 20, 30, 40]}, {"k": "numberline", "from": 0, "to": 50, "labels": "all", "step": 10, "marks": [10, 20, 30, 40]}, {"k": "bundles", "tens": 1, "ones": 0}],
        [{"k": "hundred", "window": [1, 50], "shade": [5, 10, 15, 20]}, {"k": "numberline", "from": 0, "to": 50, "labels": "all", "step": 10, "marks": [5, 10, 15, 20]}, {"k": "bundles", "tens": 0, "ones": 5}],
        [{"k": "coins", "coins": [10, 5]}, {"k": "sorter", "items": ["5 dh", "10 dh"], "groups": ["5 dh", "not 5 dh"]}],
    ],
    "ido": [
        [{"k": "coins", "coins": [5, 5, 5, 5, 5, 5]}, {"k": "countingstick", "step": 5, "from": 0, "ask": [6]}, {"k": "numberline", "from": 0, "to": 30, "labels": "all", "step": 5, "jumps": [[0, 5, "+5"], [5, 10, "+5"], [10, 15, "+5"], [15, 20, "+5"], [20, 25, "+5"], [25, 30, "+5"]]}],
    ],
    "wedo": [
        [{"k": "coins", "coins": [10, 10, 10, 10]}, {"k": "countingstick", "step": 10, "from": 0, "ask": [4]}, {"k": "numberline", "from": 0, "to": 40, "labels": "all", "step": 10, "jumps": [[0, 10, "+10"], [10, 20, "+10"], [20, 30, "+10"], [30, 40, "+10"]]}],
        [{"k": "coins", "coins": [1, 1, 1, 5]}, {"k": "compare", "a": 3, "b": 5}, {"k": "numberline", "from": 0, "to": 3, "labels": "all", "step": 1, "jumps": [[0, 1, "+1"], [1, 2, "+1"], [2, 3, "+1"]]}],
        [{"k": "coins", "coins": [10, 10, 10, 10]}, {"k": "countingstick", "step": 10, "from": 0, "ask": [4]}, {"k": "numberline", "from": 0, "to": 40, "labels": "all", "step": 10, "jumps": [[0, 10, "+10"], [10, 20, "+10"], [20, 30, "+10"], [30, 40, "+10"]]}],
    ],
    "youdo": [
        [{"k": "coins", "coins": [1, 1, 1, 1, 1]}, {"k": "countmat", "n": 5, "kind": "coin", "layout": "line"}, {"k": "tenframe", "count": 5}],
        [{"k": "coins", "coins": [10, 10, 10]}, {"k": "countingstick", "step": 10, "from": 0, "ask": [3]}, {"k": "numberline", "from": 0, "to": 30, "labels": "all", "step": 10, "jumps": [[0, 10, "+10"], [10, 20, "+10"], [20, 30, "+10"]]}],
        [{"k": "coins", "coins": [5, 5, 5, 5]}, {"k": "countingstick", "step": 5, "from": 0, "ask": [4]}, {"k": "numberline", "from": 0, "to": 20, "labels": "all", "step": 5, "jumps": [[0, 5, "+5"], [5, 10, "+5"], [10, 15, "+5"], [15, 20, "+5"]]}],
        [{"k": "coins", "coins": [10, 10, 5, 5, 5]}, {"k": "compare", "a": 20, "b": 15}, {"k": "numberline", "from": 0, "to": 20, "labels": "all", "step": 10, "jumps": [[0, 10, "+10"], [10, 20, "+10"]]}],
        [{"k": "coins", "coins": [5, 5, 5, 5, 5, 5]}, {"k": "countingstick", "step": 5, "from": 0, "ask": [6]}, {"k": "numberline", "from": 0, "to": 30, "labels": "all", "step": 5, "jumps": [[0, 5, "+5"], [5, 10, "+5"], [10, 15, "+5"], [15, 20, "+5"], [20, 25, "+5"], [25, 30, "+5"]]}],
    ],
    "exit": [
        [{"k": "coins", "coins": [10, 10, 10, 10, 10]}, {"k": "countingstick", "step": 10, "from": 0, "ask": [5]}, {"k": "numberline", "from": 0, "to": 50, "labels": "all", "step": 10, "jumps": [[0, 10, "+10"], [10, 20, "+10"], [20, 30, "+10"], [30, 40, "+10"], [40, 50, "+10"]]}],
        [{"k": "coins", "coins": [5, 5, 1, 1, 1, 1]}, {"k": "compare", "a": 10, "b": 4}, {"k": "numberline", "from": 0, "to": 10, "labels": "all", "step": 5, "jumps": [[0, 5, "+5"], [5, 10, "+5"]]}],
    ],
})
# support card: (concrete_tool = the virtual twin of the hands-on materials, visual_tool = the picture way)
set_support_tools(L, {
    "warm": [
        ({"k": "countmat", "n": 8, "kind": "counter", "layout": "line"}, {"k": "dotcards", "n": 2, "layout": "line"}),
        ({"k": "fingers", "n": 3}, {"k": "shapes2d", "shapes": ["square", "triangle", "circle"], "show": ["sides"]}),
        ({"k": "coins", "coins": [5, 10, 1]}, {"k": "hundred", "window": [1, 50]}),
        ({"k": "cube", "n": 4}, {"k": "compare", "a": 4, "b": 7}),
    ],
    "prereq": [
        ({"k": "bundles", "tens": 1, "ones": 0}, {"k": "hundred", "window": [1, 50], "shade": [10, 20, 30, 40]}),
        ({"k": "fingers", "n": 1}, {"k": "dotcards", "n": 4, "layout": "line"}),
        ({"k": "coins", "coins": [10, 5]}, {"k": "sorter", "items": ["5 dh", "10 dh"], "groups": ["5 dh", "not 5 dh"]}),
    ],
    "ido": [
        ({"k": "coins", "coins": [5, 5, 5, 5, 5, 5]}, {"k": "equalgroups", "groups": 6, "each": 5, "total": "?", "answer": 30}),
    ],
    "wedo": [
        ({"k": "geoboard", "size": 5, "shapes": [[[0, 0], [3, 0], [3, 3], [0, 3]]], "show": ["sides", "vertices"]}, {"k": "equalgroups", "groups": 4, "each": 10, "total": "?", "answer": 40}),
        ({"k": "coins", "coins": [1, 1, 1, 5]}, {"k": "compare", "a": 3, "b": 5}),
        ({"k": "coins", "coins": [10, 10, 10, 10]}, {"k": "countingstick", "step": 10, "from": 0, "ask": [4]}),
    ],
    "youdo": [
        ({"k": "coins", "coins": [1, 1, 1, 1, 1]}, {"k": "equalgroups", "groups": 5, "each": 1, "total": "?", "answer": 5}),
        ({"k": "bundles", "tens": 3, "ones": 0}, {"k": "coins", "coins": [10, 10, 10]}),
        ({"k": "coins", "coins": [5, 5, 5, 5]}, {"k": "countingstick", "step": 5, "from": 0, "ask": [4]}),
        ({"k": "coins", "coins": [10, 10, 5, 5, 5]}, {"k": "compare", "a": 20, "b": 15}),
        ({"k": "coins", "coins": [5, 5, 5, 5, 5, 5]}, {"k": "equalgroups", "groups": 6, "each": 5, "total": "?", "answer": 30}),
    ],
    "exit": [
        ({"k": "bundles", "tens": 1, "ones": 0}, {"k": "coins", "coins": [10, 10, 10, 10, 10]}),
        ({"k": "coins", "coins": [5, 5, 1, 1, 1, 1]}, {"k": "compare", "a": 10, "b": 4}),
    ],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show how many balls with your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8', tool={'k': 'objects', 'kind': 'ball', 'n': 8, 'color': 'yellow'}),
        dict(mode='point', prompt='Point to the triangle.', at=2, correct_when='Points to the triangle (2nd shape)', tool={'k': 'shapes2d', 'shapes': ['square', 'triangle', 'circle'], 'show': ['sides']}),
        dict(mode='point', prompt='Point to the 10 dh coin.', at=2, correct_when='Points to the 10 dh coin (2nd)', tool={'k': 'coins', 'coins': [5, 10, 1]}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[4, 7], answer=7, correct_when='Points to or taps 7: 7', tool={'k': 'cube', 'towers': [4, 7, 4]}),
    ],
    "prereq": [
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[31, 40], answer=40, correct_when='Points to or taps 40: 40', tool={'k': 'hundred', 'window': [1, 50], 'shade': [10, 20, 30, 40]}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[20, 16], answer=20, correct_when='Points to or taps 20: 20', tool={'k': 'hundred', 'window': [1, 50], 'shade': [5, 10, 15, 20]}),
        dict(mode='point', prompt='Point to the 5 dh coin.', correct_when='Points to the 5 dh coin', tool={'k': 'coins', 'coins': [10, 5]}),
    ],
    "ido": [
        dict(mode='hold_up', card='number', prompt='Hold up the number card for the total.', choices=[25, 30, 35], answer=30, correct_when='Shows the 30 card: 5, 10, 15, 20, 25, 30. 30 dirhams.', tool={'k': 'coins', 'coins': [5, 5, 5, 5, 5, 5]}),
    ],
    "wedo": [
        dict(mode='hold_up', card='number', prompt='Hold up the number card for the total.', choices=[30, 40, 50], answer=40, correct_when='Shows the 40 card: 10, 20, 30, 40. 40 dirhams.', tool={'k': 'coins', 'coins': [10, 10, 10, 10]}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5 dirhams (one 5 dh coin is more than three 1 dh coins)', tool={'k': 'coins', 'coins': [1, 1, 1, 5]}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 (fingers or the 2 card): 2 (10, 20)', tool={'k': 'coins', 'coins': [10, 10, 10, 10]}),
    ],
    "youdo": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5 dirhams', tool={'k': 'coins', 'coins': [1, 1, 1, 1, 1]}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for the total.', choices=[20, 30, 40], answer=30, correct_when='Shows the 30 card: 10, 20, 30. 30 dirhams.', tool={'k': 'coins', 'coins': [10, 10, 10]}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for the total.', choices=[15, 20, 25], answer=20, correct_when='Shows the 20 card: 5, 10, 15, 20. 20 dirhams.', tool={'k': 'coins', 'coins': [5, 5, 5, 5]}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[19, 20, 21], answer=20, correct_when='Shows the 20 card: 20 dirhams (two 10 dh coins)', tool={'k': 'coins', 'coins': [10, 10, 5, 5, 5]}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Fatima right?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): No. Each coin is 5 dirhams: 5, 10, 15, 20, 25, 30. 30 dirhams.', tool={'k': 'coins', 'coins': [5, 5, 5, 5, 5, 5]}),
    ],
    "exit": [
        dict(mode='hold_up', card='number', prompt='Hold up the number card for the total.', choices=[49, 50, 51], answer=50, correct_when='Shows the 50 card: 50 dirhams', tool={'k': 'coins', 'coins': [10, 10, 10, 10, 10]}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 (fingers or the 10 card): 10 dirhams', tool={'k': 'coins', 'coins': [5, 5, 1, 1, 1, 1]}),
    ],
})
