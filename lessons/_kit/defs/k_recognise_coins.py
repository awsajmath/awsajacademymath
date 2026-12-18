"""Kindergarten · Recognize coins (site: "Recognise coins (US: dollars & cents)").
Sources: WRM Y1 Summer Block 5 (Money) Step 2 teaching slides, worksheet, true or false, TA pre-teach and its Guide D
teaching guide (Curriculum Hub). Money is Qatari, as Tim set (24 Nov, Q7, Q8, Q15c): plain gray dirham coins (1, 5, 10, 25,
50 dh) and riyal notes (QR 1, QR 5), no real designs; K amounts in dirhams. The site title "(US: dollars & cents)" fails the
money-word check, so the title here is "Recognize coins"; the site entry needs renaming to link it (flagged). Built by year batch yb22 in the new design."""
from lessons import BOX, choices, yes_no, _gd
from defs.k_number_bonds_to_10 import wshapes
from defs._w07_k import objs
from defs._yb22 import add_intros, add_tools, kcoins, kmoney, kfr, warm_guide

M = lambda coins=(), notes=(): {"k": "coins", "coins": list(coins), "bills": list(notes)}

L = dict(
    id="K_Recognise_coins", warm_h=30, check_h=46,
    tools=["coins", "counters", "numcards"],
    grade="Kindergarten",
    title="Recognize coins (dirhams)",
    slug="k-recognise-coins",  # site title renamed to "Recognise coins (dirhams)" (was "(US: dollars & cents)", Tim Q7-Q8)
    ican="I can name coins and say their value in dirhams.",
    ccss="",
    wrm="WRM Year 1 · Summer Block 5 · Step 2",
    student_intro="In this lesson we will name coins and say what each coin is worth.",
    warm4=[
        dict(q=f'How many apples?<div class="vis">{objs("apple", 7, per=4, s=40)}</div><p class="big">{BOX}</p>', a="7", slide="How many apples?", strand="Count", when="fluency", calc=False),
        dict(q=f'Circle the <b>square</b>.<div class="vis">{wshapes("circle", "square", "tri")}</div>', a="the square (2nd shape)", slide="Circle the square.", strand="Shape", when="last term", calc=False),
        dict(q=f'10, 20, 30, ? Circle.{choices([31, 40])}', a="40", slide="10, 20, 30, ___ : 31 or 40?", strand="Count in 10s", when="last week", calc=False),
        dict(q=f'Circle the <b>greater</b> number.{choices([25, 52])}', a="52", slide="Which is greater: 25 or 52?", strand="Compare", when="last month", calc=False),
    ],
    prereq=[
        dict(q=f'Circle the number <b>25</b>.{choices([52, 25])}', a="25", slide="Which number is 25: 52 or 25?"),
        dict(q=f'Circle the number <b>50</b>.{choices([5, 50])}', a="50", slide="Which number is 50: 5 or 50?"),
        dict(q=f'Which is <b>more</b>? Circle.{choices([10, 1])}', a="10", slide="Which is more: 10 or 1?"),
    ],
    intro=dict(
        vocab=[("coin", "round money"), ("note", "paper money"), ("value", "what it is worth")],
        svg=kmoney([1], [1, 5, 10, 25, 50]),
        rule="Each coin shows its value: 25 dh means 25 dirhams. A note is paper money: QR 1 means 1 riyal.",
        stem="This is a ___ dirham coin. Its value is ___ dirhams.",
    ),
    ido=[
        dict(wide=True, prompt="Name each coin. Circle the 10 dh coin.", svg=kcoins(1, 5, 10, 25, 50), work=kfr("This is a {B} dirham coin."),
             a="Circle the 10 dh coin. This is a 10 dirham coin.",
             notes="DO: Point to each coin. SAY: “This is a 1 dirham coin. This is a 5 dirham coin.” Read the number on each coin. ASK: “Which coin says 10?”"),
        dict(wide=True, prompt="Coins and notes. How many coins? How many notes?", svg=kmoney([1, 5], [25, 10, 1]),
             work=kfr("{B} coins") + kfr("{B} notes"), a="3 coins. 2 notes.",
             notes="SAY: “Coins are round. Notes are paper.” Sort: touch each coin, then each note. “3 coins. 2 notes.”"),
    ],
    wedo=[
        dict(wide=True, prompt="Circle the 25 dh coin.", svg=kcoins(5, 25, 1, 50), a="the 2nd coin (25 dh)",
             notes="Partners: A reads each coin aloud, B points to 25. ASK: “What is its value?” 25 dirhams."),
        dict(wide=True, prompt="How many 5 dh coins?", svg=kcoins(5, 10, 5, 1, 5), work=kfr("{B} coins"), a="3",
             notes="ASK: “Read each coin. Touch only the 5 dh coins.” Count together: 1, 2, 3."),
        dict(wide=True, prompt="Circle the coin with the greatest value.", svg=kcoins(10, 50, 5), a="the 50 dh coin",
             notes="SAY: “Value is the number on the coin.” ASK: “Which number is the greatest?” 50. “It is worth the most.”"),
    ],
    youdo=[
        dict(stars=1, wide=True, prompt="Circle the 1 dh coin.", svg=kcoins(10, 25, 1, 5), a="the 3rd coin (1 dh)"),
        dict(stars=1, wide=True, prompt="How many 10 dh coins?", svg=kcoins(10, 1, 10, 50, 10, 10), work=kfr("{B} coins"), a="4"),
        dict(stars=2, wide=True, prompt="Circle all the 50 dh coins.", svg=kcoins(50, 5, 50, 25, 1, 50), a="the 1st, 3rd and 6th coins (3 coins)"),
        dict(stars=2, wide=True, prompt="Circle the coin with the smallest value.", svg=kcoins(25, 5, 10, 1), a="the 1 dh coin"),
        dict(stars=3, wide=True, prompt="Tamim says: “QR 1 is a coin.” Is Tamim right?", svg=kmoney([1], [1]), work=yes_no(),
             a="No. QR 1 is a note (paper money). The 1 dh coin is round."),
    ],
    exit=[
        dict(wide=True, prompt="Circle the 50 dh coin.", svg=kcoins(5, 50, 10), a="the 50 dh coin (2nd)"),
        dict(wide=True, prompt="How many 25 dh coins?", svg=kcoins(25, 1, 25), work=kfr("{B} coins"), a="2"),
    ],
)

L["guide_src"] = "Guide D · WRM Y1 · Summer · Block 5 · Step 2 · Recognize coins (adapted to Qatari dirhams)"
L["guide_url"] = "https://drive.google.com/file/d/1BTXBuKH1V_36TEn4w_NpiuPpzBgFbTXI/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>Each coin has a name and a value, read from the number on it: “This is a ___ dirham coin. Its value is ___ dirhams.”</p>
<div class="dnm"><b>Do not miss:</b> read the number, not the size. Coins are round; notes are paper. Our coins are plain circles with only the value (Qatari dirhams).</div>
<h4>Key model</h4><p>A row of plain coins 1, 5, 10, 25, 50 dh, and QR notes.</p>
<h4>Avoid</h4><p>US coins and their names. Judging value by size.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: count objects (fluency), shape (last term), count in 10s (last week), compare numbers (last month).</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Find 25.</li><li>Find 50.</li><li>10 is more than 1.</li></ul>
<div class="dnm"><b>Gate:</b> if students cannot read 25 and 50, read the coins with them and use number cards.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>coin</b> = round money</li><li><b>note</b> = paper money</li><li><b>value</b> = what it is worth</li></ul>
<h4>Routine</h4><p>Point to the coin → read the number → say “This is a ___ dirham coin.”</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Name each coin by reading its number.</li><li>Sort coins and notes.</li></ol>
<h4>Watch for</h4><ul><li><b>Calls a coin “25” with no unit:</b> “25 what? 25 dirhams.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>A reads each coin. B points and says the stem. Swap.</p>
<h4>Watch for</h4><ul><li><b>Counts all coins:</b> “Touch only the 5 dh coins.”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Read each question aloud. Real or paper coins on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: naming each coin by its value. Leave Tamim (★★★) for later.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>Finds the 50 dh coin.</li><li>Counts the 25 dh coins: 2.</li></ul>
<h4>Show call</h4><p>Hold up a 5 dh and a 10 dh coin. “Which has the greater value? How do you know?” (10: read the number.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: the 4 warm-up boxes and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“This is a ___ dirham coin.” “Its value is ___ dirhams.”</p><h4>Support</h4><p>Paper coins 1, 5, 10, 25, 50 dh and QR notes.</p>""",
}
L["warm_guide"] = warm_guide("Touch and count each apple once; trace each shape; count in 10s on the hundred square; build 25 and 52 with rods.")
L["learn_guide"] = _gd(intro="In this part we learn 3 words: coin, note and value.",
                       point="The number on a coin is its value. 25 dh is worth 25 dirhams because the number says so, not because of its size.",
                       ell="Pre-teach coin (show a round coin), note (show paper money), value. Frame: “This is a ___ dirham coin.”",
                       student="“This is a ___ dirham coin. Its value is ___ dirhams.” Choral, partner, alone.",
                       tier2="Real or paper coins: hold each one, read the number, say the stem.")
for p, g in zip(L["prereq"], [
    _gd(point="Read 25.", say="“Find 2 tens and 5 ones: 25.”", ell="Say “twenty-five” together.", tier2="Number cards 25 and 52.", watch="Circling 52. Response: “Read the first digit: 2 tens.”"),
    _gd(point="Read 50.", say="“5 tens is 50.”", ell="Say “fifty” together.", tier2="5 ten frames: count in 10s.", watch="Circling 5. Response: “50 has 2 digits: 5 and 0.”"),
    _gd(point="10 is more than 1.", say="“Which is more?”", ell="Frame: “___ is more.”", tier2="10 cubes and 1 cube side by side.", watch="Circling 1. Response: “Count: 1 cube or 10 cubes?”"),
]): p["guide"] = g
for p, g in zip(L["ido"], [
    _gd(point="Name a coin by the number on it.", say="“This is a 10 dirham coin. Its value is 10 dirhams.”", student="“This is a 10 dirham coin.”",
        steps=["Point to a coin.", "Read the number.", "Say the stem."], ell="Point and read each coin together.", tier2="Hold real or paper coins.",
        watch="Saying “10” only. Response: “10 dirhams. Say the whole name.”", tools=[M([1, 5, 10, 25, 50])]),
    _gd(point="Coins are round; notes are paper.", say="“Touch the coins. Touch the notes.”", student="“There are 3 coins and 2 notes.”",
        steps=["Touch each round coin: 3.", "Touch each note: 2."], ell="Teach coin and note with real examples.", tier2="Sort paper money into 2 trays.",
        watch="Counting the notes as coins. Response: “Is it round? Coins are round.”", tools=[M([25, 10, 1], [1, 5])]),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="Find a coin by its value.", say="“Read each coin. Which says 25?”", ell="Frame: “This is a 25 dirham coin.”", tier2="Forced choice: 25 or 5?",
        watch="Circling 5. Response: “Read both digits: 2 and 5.”", tools=[M([5, 25, 1, 50])]),
    _gd(point="Count only one kind of coin.", say="“Touch only the 5 dh coins.”", ell="Frame: “There are ___ 5 dirham coins.”", tier2="Cover the other coins with a hand.",
        watch="Counting all 5 coins. Response: “Read each one first. Is it 5?”", tools=[M([5, 10, 5, 1, 5])]),
    _gd(point="Value is the number on the coin: 50 is the greatest.", say="“Which number is the greatest?”", ell="Teach greatest = worth the most.", tier2="Number cards 10, 50, 5 in order.",
        watch="Choosing by size. Response: “Read the number. Size does not tell value.”", tools=[M([10, 50, 5])]),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="★ Find the 1 dh coin.", steps=["Read each coin.", "Find the number 1.", "Circle it."], tell="“Read the number on each coin.”",
        ell="Frame: “This is a 1 dirham coin.”", tier2="Paper coins to match.", watch="Circling 10. Response: “10 has 2 digits. Find just 1.”", tools=[M([10, 25, 1, 5])]),
    _gd(point="★ Count the 10 dh coins: 4.", steps=["Read each coin.", "Touch each 10 dh coin.", "Count: 1, 2, 3, 4."], tell="“Count only the 10 dh coins.”",
        ell="Frame: “There are ___ 10 dirham coins.”", tier2="Put a counter on each 10 dh coin.", watch="Writing 6 (all coins). Response: “Read each one: is it 10?”", tools=[M([10, 1, 10, 50, 10, 10])]),
    _gd(point="★★ Circle all: 3 coins of 50 dh.", steps=["Read each coin.", "Circle every 50 dh coin.", "Check: 3 circles."], tell="“Circle all, not just one.”",
        ell="Teach “all” = every one.", tier2="Touch each coin and say yes or no.", watch="Circling 1 coin only. Response: “Are there more 50 dh coins?”", tools=[M([50, 5, 50, 25, 1, 50])]),
    _gd(point="★★ Smallest value: 1 dh.", steps=["Read the numbers: 25, 5, 10, 1.", "Find the smallest number.", "Circle it."], tell="“Smallest value means the smallest number.”",
        ell="Teach smallest = worth the least.", tier2="Number cards in order.", watch="Circling 5 or 10. Response: “Which number is the smallest?”", tools=[M([25, 5, 10, 1])]),
    _gd(point="★★★ QR 1 is a note, not a coin.", steps=["Look: is it round or paper?", "QR 1 is paper: a note.", "Circle No."], tell="“Coins are round. Notes are paper.”",
        ell="Frame: “Tamim is not right because ___.”", tier2="Hold a paper note and a coin.", watch="Saying yes because it says 1. Response: “Is it round?”",
        reveals="Tells coins and notes apart. Skip if overloaded.", tools=[M([1], [1])]),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="Find the 50 dh coin.", reveals="Reads the value on a coin.", ell="Read it aloud.", tier2="Allow paper coins.", watch="Circling 5. Note it.", tools=[M([5, 50, 10])]),
    _gd(point="Count the 25 dh coins: 2.", reveals="Counts one kind of coin.", ell="Read it aloud.", tier2="Allow a finger to touch each coin.", watch="Writing 3 (all). Note it.", tools=[M([25, 1, 25])]),
]): p["guide"] = g
add_intros(L,
    prereq=["In this problem we find 25.", "In this problem we find 50.", "In this problem we find the number that is more."],
    ido=["In this problem we name each coin.", "In this problem we count coins and notes."],
    wedo=["In this problem we find the 25 dh coin.", "In this problem we count the 5 dh coins.", "In this problem we find the greatest value."],
    youdo=["In this problem we find the 1 dh coin.", "In this problem we count the 10 dh coins.", "In this problem we circle all the 50 dh coins.",
           "In this problem we find the smallest value.", "In this problem we check Tamim's idea."],
    exit=["In this problem we find the 50 dh coin.", "In this problem we count the 25 dh coins."])

# ---------- 26 Nov additions (QA qw1 w4): per-problem tools + Visual / concrete support card ----------


def _find(coins, v, how="find"):
    """Support: find (or count) the v dh coins in a row of coins."""
    k = coins.count(v)
    if how == "count":
        con = [f"Lay out paper coins: {', '.join(str(c) for c in coins)} dh.", f"Read each coin. Move every {v} dh coin to a tray.", f"Count the tray: {k}."]
        vis = [f"Read each coin aloud.", f"Put a tick on each {v} dh coin.", f"Count the ticks: {k}."]
        say = f"“Read the number first. Only the {v} dh coins count. There are {k}.”"
    else:
        con = [f"Lay out paper coins: {', '.join(str(c) for c in coins)} dh.", "Touch each coin and read its number.", f"Pick up the coin that says {v}."]
        vis = ["Point to each coin and read the number.", f"Ring the coin with {v} on it."]
        say = f"“The number on the coin is its value. This is a {v} dirham coin.”"
    return dict(concrete=con, visual=vis, say=say, tools=[M(coins)])


def _cmpv(coins, most=True):
    v = max(coins) if most else min(coins)
    return dict(concrete=[f"Lay out paper coins: {', '.join(str(c) for c in coins)} dh.", "Put matching number cards under them in order.",
                          f"The {'biggest' if most else 'smallest'} number is {v}: that coin."],
                visual=["Write the number of each coin on a number line 0 to 50.", f"The one {'furthest along' if most else 'nearest 0'} is {v}."],
                say=f"“Value is the number, not the size. {v} dh is worth the {'most' if most else 'least'}.”",
                tools=[M(coins), {"k": "numcards", "from": min(coins), "to": max(coins)} if max(coins) - min(coins) <= 19 else {"k": "numberline", "from": 0, "to": 50, "step": 5, "marks": list(coins)}])


_SUP = {
    "prereq": [dict(concrete=["Build 25 with 2 rods and 5 cubes.", "Build 52 with 5 rods and 2 cubes.", "25 has 2 tens."], visual=["Write 25 and 52.", "Ring the one that starts with 2: 25."],
                    say="“25 is 2 tens and 5 ones.”", tools=[{"k": "bundles", "tens": 2, "ones": 5}]),
               dict(concrete=["Show 5 rods: 10, 20, 30, 40, 50.", "Show 5 cubes: 5."], visual=["Write 5 and 50.", "50 has 2 digits: 5 and 0."],
                    say="“50 is 5 tens. 5 is just 5 ones.”", tools=[{"k": "bundles", "tens": 5, "ones": 0}]),
               dict(concrete=["Build a tower of 10 cubes and a tower of 1.", "The 10 tower is taller: more."], visual=["Draw 10 dots and 1 dot.", "10 has more dots."],
                    say="“10 is more than 1.”", tools=[{"k": "compare", "a": 10, "b": 1}])],
    "ido": [_find([1, 5, 10, 25, 50], 10),
            dict(concrete=["Mix paper coins (25, 10, 1 dh) and notes (QR 1, QR 5).", "Sort: round coins in one tray, paper notes in the other.", "Count each tray: 3 coins, 2 notes."],
                 visual=["Ring the round ones: coins.", "Box the paper ones: notes.", "Count the rings and the boxes."], say="“Coins are round. Notes are paper. 3 coins and 2 notes.”",
                 tools=[M([25, 10, 1], [1, 5])])],
    "wedo": [_find([5, 25, 1, 50], 25), _find([5, 10, 5, 1, 5], 5, "count"), _cmpv([10, 50, 5])],
    "youdo": [_find([10, 25, 1, 5], 1), _find([10, 1, 10, 50, 10, 10], 10, "count"),
              dict(concrete=["Lay out paper coins: 50, 5, 50, 25, 1, 50 dh.", "Read each coin. Move every 50 dh coin to a tray.", "There are 3."],
                   visual=["Read each coin aloud.", "Ring every coin that says 50: 3 rings."], say="“Circle all: every 50 dh coin, not just one.”", tools=[M([50, 5, 50, 25, 1, 50])]),
              _cmpv([25, 5, 10, 1], most=False),
              dict(concrete=["Hold a paper QR 1 note and a 1 dh coin.", "Feel them: the coin is round and hard, the note is paper."], visual=["Ring the round one: coin.", "Box the paper one: note."],
                   say="“QR 1 is paper, so it is a note. Tamim is not right.”", tools=[M([1], [1])])],
    "exit": [_find([5, 50, 10], 50), _find([25, 1, 25], 25, "count")],
}
for _k, _lst in _SUP.items():
    assert len(_lst) == len(L[_k]), (_k, len(_lst), len(L[_k]))
    for _p, _s in zip(L[_k], _lst):
        _g = _p["guide"]
        if not _g.startswith('<div class="gtools"'): _g = _gd(tools=_s["tools"]) + _g
        _p["guide"] = _g + _gd(support=_s)

L["warm4_guides"] = [
    _gd(intro="In this box we count 7 apples.", steps=["Touch each apple once.", "Count: 1 to 7.", "Write 7."],
        point="The last number we say tells how many: 7.", ell="Frame: “There are 7 apples.”", tier2="Count 7 real objects.",
        watch="Counting an apple twice. Say: “Touch each one once.”", tools=[{"k": "objects", "kind": "apple", "n": 7}],
        support=dict(concrete=["Put 7 cubes in a line.", "Move each one as you count."], visual=["Cross out each apple as you count.", "Write 7."],
                     say="“The last number tells how many: 7.”", tools=[{"k": "tenframe", "count": 7}])),
    _gd(intro="In this box we find the square.", steps=["Look at each shape.", "Count the sides: 4, all the same.", "Circle the square."],
        point="A square has 4 straight sides, all the same length.", ell="Frame: “This is a square. It has 4 sides.”", tier2="Trace a real square block.",
        watch="Circling the triangle. Say: “Count the sides.”", tools=[{"k": "shapes2d", "shapes": ["circle", "square", "triangle"]}],
        support=dict(concrete=["Give a circle, square and triangle block.", "Trace each side and count."], visual=["Put a dot on each side.", "4 dots: the square."],
                     say="“A square has 4 sides.”", tools=[{"k": "shapes2d", "shapes": ["circle", "square", "triangle"], "show": ["sides"]}])),
    _gd(intro="In this box we count in 10s.", steps=["Say 10, 20, 30.", "Say the next ten: 40.", "Circle 40."],
        point="Counting in 10s, each number is 10 more.", ell="Frame: “After 30 comes 40.”", tier2="Count rods of 10.",
        watch="Circling 31. Say: “10 more, not 1 more.”", tools=[{"k": "hundred", "multiples": 10, "window": [1, 40]}],
        support=dict(concrete=["Give 4 rods of 10.", "Touch each rod: 10, 20, 30, 40."], visual=["Draw 4 sticks.", "Write 10, 20, 30, 40."],
                     say="“Each rod is 10 more: 40.”", tools=[{"k": "bundles", "tens": 4, "ones": 0}])),
    _gd(intro="In this box we compare 25 and 52.", steps=["Look at the tens: 2 and 5.", "5 tens is more.", "Circle 52."],
        point="52 has 5 tens; 25 has 2 tens. More tens is greater.", ell="Frame: “52 is greater than 25.”", tier2="Build both with rods and cubes.",
        watch="Circling 25 (same digits). Say: “Which has more tens?”", tools=[{"k": "compare", "a": 25, "b": 52}],
        support=dict(concrete=["Build 25: 2 rods, 5 cubes.", "Build 52: 5 rods, 2 cubes.", "52 has more rods."], visual=["Draw 2 sticks and 5 dots. Draw 5 sticks and 2 dots.", "More sticks: 52."],
                     say="“52 has 5 tens. 25 has 2 tens. 52 is greater.”", tools=[{"k": "compare", "a": 25, "b": 52}, {"k": "bundles", "tens": 5, "ones": 2}])),
]

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Kindergarten CCSS: Money is Grade 2 (2.MD.C.8); not in the Kindergarten CCSS."

# ---------- best tools (27 Nov; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# Recognising coins and notes by the number on them: the money tool with the problem's exact coins and notes first;
# sorting them into trays by value or coin / note (sorter) second; for "greatest / smallest value" the coin values on a
# 0 to 50 number line (the bigger number is further along), for "how many" counting the picked coins (tally).
from lessons import set_best, set_support_tools  # noqa: E402
CO = lambda cs, bills=(): {"k": "coins", "coins": list(cs), "bills": list(bills)}
SO = lambda cs, groups: {"k": "sorter", "items": [f"{c} dh" for c in cs], "groups": groups}
NL = lambda cs: {"k": "numberline", "from": 0, "to": 50, "step": 5, "marks": list(cs)}
HOWMANY = lambda cs, v: [CO(cs), SO(cs, [f"{v} dh", "not " + f"{v} dh"]), {"k": "tally", "cats": [f"{v} dh"], "counts": [cs.count(v)], "hide": True}]
FIND = lambda cs, v: [CO(cs), SO(cs, [f"{v} dh", "other coins"]), NL(cs)]
set_best(L, {
    "warm": [
        [{"k": "countmat", "n": 7, "kind": "apple", "layout": "line"}, {"k": "objects", "kind": "apple", "n": 7}, {"k": "tenframe", "count": 7}],
        [{"k": "shapes2d", "shapes": ["circle", "square", "triangle"], "show": ["sides"]}, {"k": "patternblocks", "pieces": ["square", "triangle"]}],
        [{"k": "hundred", "multiples": 10, "window": [1, 40]}, {"k": "rod", "n": 4}, {"k": "numberline", "from": 0, "to": 50, "step": 10, "marks": [10, 20, 30, {"at": 40, "show": "?", "answer": 40}]}],
        [{"k": "bundles", "tens": 5, "ones": 2}, {"k": "compare", "a": 25, "b": 52}, {"k": "hundred", "shade": [25, 52]}],
    ],
    "prereq": [
        [{"k": "bundles", "tens": 2, "ones": 5}, {"k": "pvchart", "cols": ["T", "O"], "digits": 25}, {"k": "hundred", "shade": [25, 52]}],
        [{"k": "bundles", "tens": 5, "ones": 0}, {"k": "numberline", "from": 0, "to": 50, "step": 5, "marks": [5, 50]}],
        [{"k": "compare", "a": 10, "b": 1}, {"k": "cube", "towers": [10, 1]}, CO([10, 1])],
    ],
    "ido": [FIND([1, 5, 10, 25, 50], 10), [CO([25, 10, 1], [1, 5]), {"k": "sorter", "items": ["25 dh", "10 dh", "1 dh", "QR 1", "QR 5"], "groups": ["coins", "notes"]}, {"k": "tally", "cats": ["coins", "notes"], "counts": [3, 2], "hide": True}]],
    "wedo": [FIND([5, 25, 1, 50], 25), HOWMANY([5, 10, 5, 1, 5], 5), [CO([10, 50, 5]), NL([10, 50, 5]), {"k": "cube", "towers": [10, 50, 5]}]],
    "youdo": [
        FIND([10, 25, 1, 5], 1),
        HOWMANY([10, 1, 10, 50, 10, 10], 10),
        HOWMANY([50, 5, 50, 25, 1, 50], 50),
        [CO([25, 5, 10, 1]), NL([25, 5, 10, 1]), {"k": "numcards", "from": 1, "to": 25}],
        [CO([1], [1]), {"k": "sorter", "items": ["1 dh", "QR 1"], "groups": ["coins", "notes"]}],
    ],
    "exit": [FIND([5, 50, 10], 50), HOWMANY([25, 1, 25], 25)],
})
set_support_tools(L, {
    "warm": [
        ({"k": "cube", "n": 7}, {"k": "objects", "kind": "apple", "n": 7}),
        ({"k": "patternblocks", "pieces": ["square", "triangle"]}, {"k": "shapes2d", "shapes": ["circle", "square", "triangle"], "show": ["sides"]}),
        ({"k": "rod", "n": 4}, {"k": "numberline", "from": 0, "to": 40, "step": 10, "labels": "all"}),
        ({"k": "bundles", "tens": 5, "ones": 2}, {"k": "bundles", "tens": 2, "ones": 5}),
    ],
    "prereq": [({"k": "bundles", "tens": 2, "ones": 5}, {"k": "pvchart", "cols": ["T", "O"], "digits": 25}), ({"k": "bundles", "tens": 5, "ones": 0}, {"k": "pvchart", "cols": ["T", "O"], "digits": 50}),
               ({"k": "cube", "towers": [10, 1]}, {"k": "dotcards", "n": 10, "layout": "frame"})],
    "ido": [(CO([1, 5, 10, 25, 50]), CO([1, 5, 10, 25, 50])), ({"k": "sorter", "items": ["25 dh", "10 dh", "1 dh", "QR 1", "QR 5"], "groups": ["coins", "notes"]}, CO([25, 10, 1], [1, 5]))],
    "wedo": [(CO([5, 25, 1, 50]), CO([5, 25, 1, 50])), (SO([5, 10, 5, 1, 5], ["5 dh", "not 5 dh"]), CO([5, 10, 5, 1, 5])), (CO([10, 50, 5]), NL([10, 50, 5]))],
    "youdo": [(CO([10, 25, 1, 5]), CO([10, 25, 1, 5])), (SO([10, 1, 10, 50, 10, 10], ["10 dh", "not 10 dh"]), CO([10, 1, 10, 50, 10, 10])),
              (SO([50, 5, 50, 25, 1, 50], ["50 dh", "not 50 dh"]), CO([50, 5, 50, 25, 1, 50])), (CO([25, 5, 10, 1]), NL([25, 5, 10, 1])),
              (CO([1], [1]), {"k": "sorter", "items": ["1 dh", "QR 1"], "groups": ["coins", "notes"]})],
    "exit": [(CO([5, 50, 10]), CO([5, 50, 10])), (SO([25, 1, 25], ["25 dh", "not 25 dh"]), CO([25, 1, 25]))],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show how many apples with your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): 7', tool={'k': 'countmat', 'n': 7, 'kind': 'apple', 'layout': 'line'}),
        dict(mode='point', prompt='Point to the square.', at=2, correct_when='Points to the square (2nd shape)', tool={'k': 'shapes2d', 'shapes': ['circle', 'square', 'triangle'], 'show': ['sides']}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[31, 40], answer=40, correct_when='Points to or taps 40: 40', tool={'k': 'hundred', 'multiples': 10, 'window': [1, 40]}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[25, 52], answer=52, correct_when='Points to or taps 52: 52', tool={'k': 'bundles', 'tens': 5, 'ones': 2}),
    ],
    "prereq": [
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[52, 25], answer=25, correct_when='Points to or taps 25: 25', tool={'k': 'bundles', 'tens': 2, 'ones': 5}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[5, 50], answer=50, correct_when='Points to or taps 50: 50', tool={'k': 'bundles', 'tens': 5, 'ones': 0}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[10, 1], answer=10, correct_when='Points to or taps 10: 10', tool={'k': 'compare', 'a': 10, 'b': 1}),
    ],
    "ido": [
        dict(mode='point', prompt='Point to the 10 dh coin.', correct_when='Points to Circle the 10 dh coin. This is a 10 dirham coin.', tool={'k': 'coins', 'coins': [1, 5, 10, 25, 50], 'bills': []}),
        dict(mode='hold_up', card='fingers', prompt='Show how many coins with your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3 coins. 2 notes.', tool={'k': 'coins', 'coins': [25, 10, 1], 'bills': [1, 5]}),
    ],
    "wedo": [
        dict(mode='point', prompt='Point to the 25 dh coin.', at=2, correct_when='Points to the 2nd coin (25 dh)', tool={'k': 'coins', 'coins': [5, 25, 1, 50], 'bills': []}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3', tool={'k': 'coins', 'coins': [5, 10, 5, 1, 5], 'bills': []}),
        dict(mode='point', prompt='Point to the coin with the greatest value.', correct_when='Points to the 50 dh coin', tool={'k': 'coins', 'coins': [10, 50, 5], 'bills': []}),
    ],
    "youdo": [
        dict(mode='point', prompt='Point to the 1 dh coin.', at=3, correct_when='Points to the 3rd coin (1 dh)', tool={'k': 'coins', 'coins': [10, 25, 1, 5], 'bills': []}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'coins', 'coins': [10, 1, 10, 50, 10, 10], 'bills': []}),
        dict(mode='point', prompt='Point to all the 50 dh coins.', at=1, correct_when='Points to the 1st, 3rd and 6th coins (3 coins)', tool={'k': 'coins', 'coins': [50, 5, 50, 25, 1, 50], 'bills': []}),
        dict(mode='point', prompt='Point to the coin with the smallest value.', correct_when='Points to the 1 dh coin', tool={'k': 'coins', 'coins': [25, 5, 10, 1], 'bills': []}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Tamim right?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): No. QR 1 is a note (paper money). The 1 dh coin is round.', tool={'k': 'coins', 'coins': [1], 'bills': [1]}),
    ],
    "exit": [
        dict(mode='point', prompt='Point to the 50 dh coin.', at=2, correct_when='Points to the 50 dh coin (2nd)', tool={'k': 'coins', 'coins': [5, 50, 10], 'bills': []}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 (fingers or the 2 card): 2', tool={'k': 'coins', 'coins': [25, 1, 25], 'bills': []}),
    ],
})
