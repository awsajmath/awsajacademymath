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
    title="Recognize coins",
    slug="k-recognise-coins",  # site title is "Recognise coins (US: dollars & cents)": lead to rename it (no US money words, Tim Q7-Q8)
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
        dict(stars=3, wide=True, prompt="Tiny says: “QR 1 is a coin.” Is Tiny right?", svg=kmoney([1], [1]), work=yes_no(),
             a="No. QR 1 is a note (paper money). The 1 dh coin is round."),
    ],
    exit=[
        dict(wide=True, prompt="Circle the 50 dh coin.", svg=kcoins(5, 50, 10), a="the 50 dh coin (2nd)"),
        dict(wide=True, prompt="How many 25 dh coins?", svg=kcoins(25, 1, 25), work=kfr("{B} coins"), a="2"),
    ],
)

L["guide_src"] = "Guide D · WRM Y1 · Summer · Block 5 · Step 2 · Recognise coins (adapted to Qatari dirhams)"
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
<h4>Skip if overloaded</h4><p>Protect: naming each coin by its value. Leave Tiny (★★★) for later.</p>""",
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
        steps="1. Point to a coin. 2. Read the number. 3. Say the stem.", ell="Point and read each coin together.", tier2="Hold real or paper coins.",
        watch="Saying “10” only. Response: “10 dirhams. Say the whole name.”", tools=[M([1, 5, 10, 25, 50])]),
    _gd(point="Coins are round; notes are paper.", say="“Touch the coins. Touch the notes.”", student="“There are 3 coins and 2 notes.”",
        steps="1. Touch each round coin: 3. 2. Touch each note: 2.", ell="Teach coin and note with real examples.", tier2="Sort paper money into 2 trays.",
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
    _gd(point="★ Find the 1 dh coin.", steps="1. Read each coin. 2. Find the number 1. 3. Circle it.", tell="“Read the number on each coin.”",
        ell="Frame: “This is a 1 dirham coin.”", tier2="Paper coins to match.", watch="Circling 10. Response: “10 has 2 digits. Find just 1.”", tools=[M([10, 25, 1, 5])]),
    _gd(point="★ Count the 10 dh coins: 4.", steps="1. Read each coin. 2. Touch each 10 dh coin. 3. Count: 1, 2, 3, 4.", tell="“Count only the 10 dh coins.”",
        ell="Frame: “There are ___ 10 dirham coins.”", tier2="Put a counter on each 10 dh coin.", watch="Writing 6 (all coins). Response: “Read each one: is it 10?”", tools=[M([10, 1, 10, 50, 10, 10])]),
    _gd(point="★★ Circle all: 3 coins of 50 dh.", steps="1. Read each coin. 2. Circle every 50 dh coin. 3. Check: 3 circles.", tell="“Circle all, not just one.”",
        ell="Teach “all” = every one.", tier2="Touch each coin and say yes or no.", watch="Circling 1 coin only. Response: “Are there more 50 dh coins?”", tools=[M([50, 5, 50, 25, 1, 50])]),
    _gd(point="★★ Smallest value: 1 dh.", steps="1. Read the numbers: 25, 5, 10, 1. 2. Find the smallest number. 3. Circle it.", tell="“Smallest value means the smallest number.”",
        ell="Teach smallest = worth the least.", tier2="Number cards in order.", watch="Circling 5 or 10. Response: “Which number is the smallest?”", tools=[M([25, 5, 10, 1])]),
    _gd(point="★★★ QR 1 is a note, not a coin.", steps="1. Look: is it round or paper? 2. QR 1 is paper: a note. 3. Circle No.", tell="“Coins are round. Notes are paper.”",
        ell="Frame: “Tiny is not right because ___.”", tier2="Hold a paper note and a coin.", watch="Saying yes because it says 1. Response: “Is it round?”",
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
           "In this problem we find the smallest value.", "In this problem we check Tiny's idea."],
    exit=["In this problem we find the 50 dh coin.", "In this problem we count the 25 dh coins."])
