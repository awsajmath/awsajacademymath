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
        dict(q=f'5, 10, 15, ? Circle.{choices([16, 20])}', a="20", slide="5, 10, 15, ___ : 16 or 20?", strand="Count in 5s", when="last month", calc=False),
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
        dict(stars=3, wide=True, prompt="Tiny says: “There are 6 coins, so there are 6 dirhams.” Is Tiny right?", svg=kcoins(5, 5, 5, 5, 5, 5),
             work=yes_no() + DH, a="No. Each coin is 5 dirhams: 5, 10, 15, 20, 25, 30. 30 dirhams."),
    ],
    exit=[
        dict(wide=True, prompt="Count the 10 dh coins. Find the total.", svg=kcoins(10, 10, 10), work=DH, a="30 dirhams"),
        dict(wide=True, prompt="Which is more? Circle.", svg=kcoins([1, 1, 1], [5]), work=choices(["3 dirhams", "5 dirhams"]), a="5 dirhams"),
    ],
)

L["guide_src"] = "Guide D · WRM Y1 · Summer · Block 5 · Step 4 · Count in coins (adapted to Qatari dirhams)"
L["guide_url"] = "https://drive.google.com/file/d/1Pqw6L1oa1z_UVUw6K2eOFJ62hSXiNF8t/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>Coins of the same value are counted in 1s, 5s or 10s to find the total: “Each coin is worth ___ dirhams, so I count in ___s. The total is ___ dirhams.”</p>
<div class="dnm"><b>Do not miss:</b> the value of the coin decides how we count. The number of coins is not the total (6 coins of 5 dh is 30 dirhams).</div>
<h4>Key model</h4><p>A row of coins over a number track: one coin over each box, the last box is the total.</p>
<h4>Avoid</h4><p>US coins and names. Counting coins in 1s when they are 5 dh or 10 dh.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: count objects (fluency), shape (last term), coins (last week), count in 5s (last month).</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Count in 10s: 40.</li><li>Count in 5s: 20.</li><li>Find the 5 dh coin.</li></ul>
<div class="dnm"><b>Gate:</b> if counting in 5s and 10s is not secure, count on the hundred square first.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>coin</b> = round money</li><li><b>value</b> = what it is worth</li><li><b>total</b> = all of it together</li></ul>
<h4>Routine</h4><p>Read the coin → choose the count (1s, 5s, 10s) → touch and count → the last number is the total.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>5 dh coins: count in 5s to 30.</li><li>1 dh coins: count in 1s to 7.</li></ol>
<h4>Watch for</h4><ul><li><b>Counts the coins (6) for 6 × 5 dh:</b> “Each coin is 5 dirhams. Count in 5s.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>A touches each coin, B says the count. Swap.</p>
<h4>Watch for</h4><ul><li><b>More coins = more money:</b> “Find each total first, then compare.”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Read each question aloud. Paper coins and a 1 to 50 track on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: one kind of coin, counted to a total. Leave Tiny (★★★) for later.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>Three 10 dh coins: 30 dirhams.</li><li>One 5 dh coin is more than three 1 dh coins.</li></ul>
<h4>Show call</h4><p>Show four 5 dh coins. “Mo says 4 dirhams. True or false?” (False: 20 dirhams.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: the 4 warm-up boxes and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“Each coin is worth ___ dirhams, so I count in ___s.” “The total is ___ dirhams.”</p><h4>Support</h4><p>Paper coins 1, 5, 10 dh, a number track, the hundred square.</p>""",
}
L["warm_guide"] = warm_guide("Touch and count each ball once; trace each shape; read each coin aloud; count in 5s on the hundred square.")
L["learn_guide"] = _gd(intro="In this part we learn 3 words: coin, value and total.",
                       point="The value of each coin tells us how to count: 10 dh coins in 10s, because each coin is 10 dirhams.",
                       ell="Pre-teach total: sweep a hand over all the coins. Frame: “The total is ___ dirhams.”",
                       student="“Each coin is worth ___ dirhams, so I count in ___s. The total is ___ dirhams.” Choral, partner, alone.",
                       tier2="Put one paper coin on each box of a number track; read the last box.")
for p, g in zip(L["prereq"], [
    _gd(point="Count in 10s.", say="“10, 20, 30, then?”", ell="Choral count in 10s with a clap.", tier2="Hundred square: the tens column.", watch="Circling 31. Response: “Add a whole ten.”"),
    _gd(point="Count in 5s.", say="“5, 10, 15, then?”", ell="Choral count in 5s.", tier2="Hand of 5 fingers for each step.", watch="Circling 16. Response: “Add 5, not 1.”"),
    _gd(point="Read a coin's value.", say="“Read the number on each coin.”", ell="Frame: “This is a 5 dirham coin.”", tier2="Hold paper coins 5 and 10.", watch="Circling 10. Response: “Which coin says 5?”"),
]): p["guide"] = g
for p, g in zip(L["ido"], [
    _gd(point="5 dh coins: count in 5s; the last number is the total.", say="“Each coin is worth 5 dirhams, so I count in 5s.”", student="“The total is 30 dirhams.”",
        steps="1. Read the coin: 5 dh. 2. Count in 5s, one coin each: 5, 10, 15, 20, 25, 30. 3. The total is 30 dirhams.",
        ell="Point to each coin and its box as you count.", tier2="Paper coins on a track.", watch="Saying 6. Response: “6 coins. Each is 5 dirhams. Count in 5s.”",
        tools=[M([5] * 6), {"k": "numbertrack", "from": 5, "to": 30}]),
    _gd(point="1 dh coins: count in 1s.", say="“Each coin is worth 1 dirham, so I count in 1s.”", student="“The total is 7 dirhams.”",
        steps="1. Read the coin: 1 dh. 2. Count in 1s: 1 to 7. 3. The total is 7 dirhams.", ell="Count aloud together.", tier2="Move each coin as you count.",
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
    _gd(point="★ 1 dh coins: 5 dirhams.", steps="1. Read the coin: 1 dh. 2. Count in 1s. 3. Write 5.", tell="“Each coin is 1 dirham.”",
        ell="Frame: “The total is 5 dirhams.”", tier2="Touch each coin.", watch="Writing 1. Response: “Count all the coins.”", tools=[M([1] * 5)]),
    _gd(point="★ 10 dh coins: 30 dirhams.", steps="1. Read the coin: 10 dh. 2. Count in 10s: 10, 20, 30. 3. Write 30.", tell="“Write the count in each box.”",
        ell="Frame: “Each coin is worth 10 dirhams.”", tier2="Hundred square: tens column.", watch="Writing 3. Response: “Count in 10s.”", tools=[M([10] * 3)]),
    _gd(point="★★ 5 dh coins: 20 dirhams.", steps="1. Read the coin: 5 dh. 2. Count in 5s: 5, 10, 15, 20. 3. Write 20.", tell="“Count in 5s, one coin each.”",
        ell="Frame: “I count in 5s.”", tier2="Hand of 5 fingers for each coin.", watch="Writing 4. Response: “Each coin is 5 dirhams.”", tools=[M([5] * 4)]),
    _gd(point="★★ Compare totals: 20 is more than 15.", steps="1. Count the 10 dh coins: 20. 2. Count the 5 dh coins: 15. 3. Circle 20 dirhams.",
        tell="“Count the money in each group first.”", ell="Frame: “___ dirhams is more.”", tier2="Count each group on a track.",
        watch="Circling 15 (3 coins is more coins). Response: “Count the dirhams, not the coins.”", tools=[M([10, 10, 5, 5, 5])]),
    _gd(point="★★★ 6 coins of 5 dh is 30 dirhams, not 6.", steps="1. Read the coin: 5 dh. 2. Count in 5s: 30. 3. Circle No. 4. Write 30.",
        tell="“Is each coin 1 dirham?”", ell="Frame: “Tiny is not right because ___.”", tier2="Count in 5s on the hundred square.",
        watch="Agreeing with Tiny. Response: “Read the coin. Count in 5s.”", reveals="Knows the value, not the number of coins, gives the total. Skip if overloaded.", tools=[M([5] * 6)]),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="Three 10 dh coins: 30 dirhams.", reveals="Counts in 10s to a total.", ell="Read it aloud.", tier2="Allow paper coins.", watch="Writing 3. Note it.", tools=[M([10] * 3)]),
    _gd(point="5 dirhams is more than 3 dirhams.", reveals="Compares totals, not the number of coins.", ell="Read it aloud.", tier2="Allow paper coins.", watch="Circling 3. Note it.", tools=[M([1, 1, 1, 5])]),
]): p["guide"] = g
add_intros(L,
    prereq=["In this problem we count in 10s.", "In this problem we count in 5s.", "In this problem we find the 5 dh coin."],
    ido=["In this problem we count 5 dh coins in 5s.", "In this problem we count 1 dh coins in 1s."],
    wedo=["In this problem we count 10 dh coins in 10s.", "In this problem we find which is more money.", "In this problem we pay 20 dirhams with 10 dh coins."],
    youdo=["In this problem we count 1 dh coins.", "In this problem we count 10 dh coins.", "In this problem we count 5 dh coins.",
           "In this problem we find which is more money.", "In this problem we check Tiny's idea."],
    exit=["In this problem we count 10 dh coins.", "In this problem we find which is more money."])
L["ido"].pop(1)  # 1 dh coins in 1s: You Do 1; K cap 4 pages
