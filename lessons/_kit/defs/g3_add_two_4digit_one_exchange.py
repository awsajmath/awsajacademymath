"""G3 · Add two 4-digit numbers - one exchange (support block, G3 W08).
Sources: WRM Y4 Autumn Block 2 (Addition and subtraction) Step 3 teaching slides and its Guide D teaching guide
(Curriculum Hub; site Grade 3 resources, block 2 step 3). Pictures are redrawn (defs/_yb24.py): a Thousands /
Hundreds / Tens / Ones chart with labeled place value counters (a dashed ring round the 10 that are exchanged) and the
column method on a Th H T O grid with the small exchanged 1 under the next column. One exchange in any column."""
from lessons import _gd, coins_svg, SBOX
from defs._yb24 import colm, pvc, vstack, choices, fr, pick, finish, calc, Wm, wq, PVT, COLT

TF = '<p class="frame"><span class="pick">True</span> <span class="pick">False</span></p>'
C = lambda a, b: COLT(a, b, "+")
P = lambda v: PVT(v)
IN = lambda a, b: [C(a, b), P(a)]

L = dict(
    id="G3_Add_two_4digit_numbers_one_exchange", warm_h=30, check_h=48,
    tools=["column", "pvchart", "pv1", "pv10"],
    grade="Grade 3",
    title="Add two 4-digit numbers - one exchange",
    ican="I can add two 4-digit numbers with one exchange.",
    ccss="3.NBT.A.2, 4.NBT.B.4",
    wrm="WRM Year 4 · Autumn Block 2 · Step 3",
    warm_domains=["Multiplication facts", "Money", "Fractions", "Place value"],
    prereq=[
        dict(q=f'<p class="big">355 + 137 = {SBOX}</p>', a="492", slide="355 + 137 = ___", calc=False),
        dict(q='How many tens are in 25 ones?' + fr("{S} tens"), a="2 (and 5 ones)", slide="How many tens are in 25 ones?"),
        dict(q='How many hundreds make 1 thousand?' + fr("{S} hundreds"), a="10", slide="How many hundreds make 1 thousand?"),
    ],
    intro=dict(
        vocab=[("column method", "line up the digits and add each column"), ("exchange", "swap 10 of one place for 1 of the next place"),
               ("place value", "what a digit is worth")],
        svg=colm("2151", "4352", "+", ans="6503", carry={1: "1"}),
        rule="Start with the ones. 10 or more in a column? Exchange 10 for 1 of the next place. Write the small 1 under the next column, then add it in.",
        stem="I have ___ tens, so I do need to make an exchange.",
    ),
    ido=[
        dict(wide=True, prompt="Work out 2,151 + 4,352. Use the counters.", svg=pvc([(2, 1, 5, 1), (4, 3, 5, 2)], ring=[(1, 2)], cw=128, r=11), work=fr("2,151 + 4,352 = {B}"), a="6,503",
             notes="SAY: 'Ones: 1 + 2 = 3. Tens: 5 + 5 = 10 tens. 10 tens is 1 hundred: exchange.' Ring the 10 tens, move 1 hundred counter. 'Hundreds: 1 + 3 + 1 = 5. Thousands: 2 + 4 = 6.' 6,503."),
        dict(prompt="Work out 1,025 + 2,346.", svg=colm("1025", "2346", "+"), work="", a="3,371 (ones 11: write 1, exchange 1 ten)",
             notes="Choral: 'Ones: 5 + 6 = 11. I have 11 ones, so I do need to make an exchange.' Write 1 in the ones, small 1 under the tens. 'Tens: 2 + 4 + 1 = 7. Hundreds: 0 + 3 = 3. Thousands: 1 + 2 = 3.' 3,371."),
        dict(prompt="Tiny says 2,146 + 2,336 = 44,712. Find the mistake.", svg=colm("2146", "2336", "+"), work=fr("2,146 + 2,336 = {B}"), a="Tiny wrote 12 in the ones. Exchange: write 2, small 1 under the tens. 4,482",
             notes="ASK: 'Ones: 6 + 6 = 12. Can 12 stay in the ones column?' (No.) 'Write 2 ones and exchange 10 ones for 1 ten.' Tens 4 + 3 + 1 = 8. 4,482. SAY: 'A column holds one digit.'"),
    ],
    wedo=[
        dict(prompt="Which column needs an exchange? Circle one.", svg=colm("3245", "1326", "+", ans="    "), work=choices(["ones", "tens", "hundreds", "thousands"]), a="ones (5 + 6 = 11). 4,571",
             notes="Partners check each column: 'I have ___ ones, so I do / do not need to make an exchange.' Only the ones: 11. Then work it out: 4,571."),
        dict(prompt="Work out 4,563 + 2,281.", svg=colm("4563", "2281", "+"), work="", a="6,844 (tens 14: write 4, exchange 1 hundred)",
             notes="Partner A says the stem for each column; partner B writes. Tens: 6 + 8 = 14: write 4, small 1 under the hundreds. Hundreds: 5 + 2 + 1 = 8. 6,844."),
        dict(prompt="Ali runs 1,351 m. Sara runs 2,263 m. How far do they run altogether?", svg="", work=fr("1,351 + 2,263 = {B} m"), a="3,614 m", calc=False,
             notes="ASK: 'Altogether: add.' Line up in columns. Tens: 5 + 6 = 11: exchange. Hundreds: 3 + 2 + 1 = 6. 3,614 m."),
        dict(wide=True, prompt="Find the missing digit.", svg=colm("2?14", "3256", "+", ans="5470"), work="", a="2 (2,214 + 3,256 = 5,470)",
             notes="Work from the ones: 4 + 6 = 10, write 0, exchange. Tens: 1 + 5 + 1 = 7. Hundreds: ? + 2 = 4, so ? is 2. Check: 2 + 3 = 5."),
    ],
    youdo=[
        dict(stars=1, prompt="Complete the column addition.", svg=colm("3427", "2355", "+"), work="", a="5,782"),
        dict(stars=1, prompt="Complete the column addition.", svg=colm("1264", "4173", "+"), work="", a="5,437"),
        dict(stars=1, prompt="Work out.", work='<p class="big">4,825 + 3,641 =</p>', a="8,466", calc=True),
        dict(stars=2, prompt="A school has 2,346 books. It buys 1,528 more books. How many books does it have now?", svg="", work=fr("2,346 + 1,528 = {B} books"), a="3,874 books", calc=False),
        dict(stars=2, prompt="Which sum needs an exchange in the hundreds? Circle one.", svg="", work=choices(["2,315 + 1,421", "3,650 + 2,730", "1,204 + 3,152"]), a="3,650 + 2,730 (6 + 7 = 13 hundreds) = 6,380"),
        dict(stars=2, prompt="True or false? Circle one.", work='<p class="big">3,509 + 2,416 = 5,925</p>' + TF, a="True (ones 15: exchange)"),
        dict(stars=3, prompt="Mo has 1,215 stickers. Amir has 2,130 more stickers than Mo. How many stickers do they have altogether?", svg="", work=True, a="Amir: 1,215 + 2,130 = 3,345. Altogether: 1,215 + 3,345 = 4,560"),
        dict(stars=3, prompt="Find the missing digit.", svg=colm("3?47", "2516", "+", ans="5763"), work="", a="2 (3,247 + 2,516 = 5,763)"),
    ],
    exit=[
        dict(wide=True, prompt="Work out. Use the column method.", work='<p class="big">2,437 + 3,218 =</p>', a="5,655", calc=True),
        dict(wide=True, prompt="Which column needs an exchange in 4,652 + 1,734? Circle one.", svg="", work=choices(["ones", "tens", "hundreds", "thousands"]), a="hundreds (6 + 7 = 13). 6,386"),
    ],
)

L["warm4"] = [
    calc("8 × 7 =", "56", "Multiplication facts", "fluency"),
    Wm(wq("Count the money.", coins_svg([100, 50, 25, 5], grade="Grade 3"), "QR {B} and {B} dh"), "QR 1 and 80 dh",
       "Count the money: QR 1, 50 dh, 25 dh, 5 dh. QR ___ and ___ dh", "Money", "last term"),
    Wm("Circle the greater fraction." + choices(["3/5", "3/8"]), "3/5", "Which is greater, 3/5 or 3/8?", "Fractions", "last week"),
    Wm(wq("What is the value of the 6 in 4,682?", None, "{B}"), "600", "What is the value of the 6 in 4,682?", "Place value", "last month"),
]
L["student_intro"] = "In this lesson we will add two 4-digit numbers. We line up the digits, start with the ones, and exchange when a column has 10 or more."

# ---------- Guide D (Y4 Aut B2 Step 3), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y4 · Autumn · Block 2 · Step 3 · Add two 4-digit numbers - one exchange"
L["guide_url"] = "https://drive.google.com/file/d/1ivY4jT9EJmPkJWg3eWcPPCwjZpHSeaTo/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>When a column adds to 10 or more, exchange 10 of that place for 1 of the next place and write it as a small 1 under the next column: “I have ___ ones, so I do / do not need to make an exchange.”</p>
<div class="dnm"><b>Do not miss:</b> a column holds one digit. Add the exchanged 1 into the next column.</div>
<h4>Key model</h4><p>Place value counters on a Th H T O chart beside the column method.</p>
<h4>Avoid</h4><p>More than one exchange (next lesson). “Carry the 1” with no meaning: say “exchange 10 ones for 1 ten”.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: multiplication facts (fluency), money (last term), fractions (last week), place value (last month).</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>3-digit add with one exchange: 355 + 137 = 492.</li><li>25 ones has 2 tens.</li><li>10 hundreds make 1 thousand.</li></ul>
<div class="dnm"><b>Gate:</b> if exchanging 10 ones for 1 ten in a 3-digit sum is not secure, run 355 + 137 with counters on the chart before any 4-digit work.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>column method</b> = line up the digits and add each column</li><li><b>exchange</b> = swap 10 of one place for 1 of the next place</li><li><b>place value</b> = what a digit is worth</li></ul>
<h4>Teacher words</h4><ul><li>“Which column do we add first?”</li><li>“Can 12 ones stay in the ones column?”</li><li>“Where does the exchanged 1 go?”</li></ul>
<h4>Routine</h4><p>Line up Th H T O, start with the ones, say the stem for each column, exchange, add the small 1, read the answer back.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>2,151 + 4,352 with counters: 10 tens become 1 hundred.</li><li>1,025 + 2,346 in columns: an exchange in the ones.</li><li>Tiny's 44,712: 12 written in one column.</li></ol>
<h4>Watch for</h4><ul><li><b>Writing 11 in a column:</b> “A column holds one digit. Exchange.”</li><li><b>Forgetting the small 1:</b> “Did you add the exchanged ten?”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A says the stem for each column, partner B writes; swap each problem.</p>
<h4>Watch for</h4><ul><li><b>Exchanging every column:</b> “Only when there are 10 or more.”</li><li><b>Missing digit worked from the left:</b> “Start with the ones.”</li></ul>
<h4>If stuck</h4><p>Build both numbers with counters on the chart and move the 10 counters.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Counters and a Th H T O chart on the tables. Plain calculations and the stickers problem have grid paper: write the column method on it.</p>
<h4>Skip if overloaded</h4><p>Protect: columns, one exchange, add the small 1. Leave the stickers problem and the missing digit (★★★) until one exchange is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>2,437 + 3,218 = 5,655. Shows: exchanges in the ones.</li><li>Hundreds. Shows: predicts where the exchange is.</li></ul>
<h4>Show call</h4><p>Show 2,146 + 2,336 = 44,712. “Whose method is right? What went wrong?”</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: the 4 warm-up boxes and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“I have ___ ones, so I do / do not need to make an exchange.” “10 ones is 1 ten.”</p><h4>Support</h4><p>Place value counters and a Th H T O chart.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier, 3 and 4 harder.",
    ell="Read each box aloud once. Point to the key word.", tier2="Multiplication chart, play coins, fraction strips, a place value chart.",
    watch="Students who stop at box 1. Response: “Do box 2 next. Then try box 3.”")
L["learn_guide"] = _gd(intro="In this part we learn 3 words: column method, exchange, place value.",
    point="A place can hold 0 to 9. Ten of one place is worth 1 of the next place, so we exchange and the total does not change.",
    ell="Gesture “exchange”: 10 fingers become 1 finger moved left. Students copy and say it.",
    student="“I have 11 ones, so I do need to make an exchange.” Choral, partner, alone.",
    tier2="Counters on a Th H T O chart: make 10 ones, swap them for 1 ten counter.")

for p, g in zip(L["prereq"], [
    _gd(intro="In this problem we add two 3-digit numbers.", steps=["Ones: 5 + 7 = 12. Exchange: write 2, small 1.", "Tens: 5 + 3 + 1 = 9.", "Hundreds: 3 + 1 = 4.", "Write 492."], tools=[C(355, 137)],
        point="The same exchange works for any place.", ell="Frame: “I have 12 ones, so I exchange.”", tier2="Counters on an H T O chart.",
        watch="Writing 4812. Response: “A column holds one digit.”", stuck="Gate: if this is not secure, practice it with counters first."),
    _gd(intro="In this problem we find the tens in 25 ones.", steps=["10 ones make 1 ten.", "25 ones: 2 groups of 10 and 5 left.", "Write 2."], tools=[{"k": "pvchart", "cols": ["T", "O"], "digits": 25}],
        point="25 ones and 2 tens 5 ones are the same amount.", ell="Frame: “25 ones is ___ tens and ___ ones.”", tier2="25 cubes: make towers of 10.",
        watch="Writing 25 tens. Response: “How many groups of 10?”"),
    _gd(intro="In this problem we find the hundreds in a thousand.", steps=["Count in hundreds to 1,000.", "That is 10 hundreds.", "Write 10."], tools=[{"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 1000}],
        point="Ten of one place is 1 of the next place, every time.", ell="Frame: “10 hundreds is 1 thousand.”", tier2="10 hundred counters on the chart.",
        watch="Writing 1. Response: “Count the hundreds to 1,000.”"),
]): p["guide"] = g

for p, g in zip(L["ido"], [
    _gd(intro="In this problem we add 2,151 and 4,352 with counters.", steps=["Ones: 1 + 2 = 3.", "Tens: 5 + 5 = 10 tens: exchange.", "10 tens become 1 hundred.", "Hundreds: 1 + 3 + 1 = 5. Thousands: 6. Write 6,503."], tools=IN(2151, 4352),
        point="10 tens and 1 hundred are the same value, so we move 1 hundred counter and the total does not change.", say="“I have 10 tens, so I do need to make an exchange.”",
        student="“10 tens is 1 hundred.”", ell="Point to each column as you say its name.", tier2="Students build both numbers and do the swap.",
        watch="Writing 10 in the tens. Response: “Can 10 tens stay in the tens column?”"),
    _gd(intro="In this problem we add 1,025 and 2,346 in columns.", steps=["Ones: 5 + 6 = 11.", "Write 1, small 1 under the tens.", "Tens: 2 + 4 + 1 = 7.", "Hundreds 3, thousands 3. Write 3,371."], tools=[C(1025, 2346)],
        point="The small 1 is 1 ten made from 10 ones; it must be added in the tens.", say="“I have 11 ones, so I do need to make an exchange.”",
        student="“I write 1 one and exchange 10 ones for 1 ten.”", ell="Frame: “I have ___ ones, so I ___.”", tier2="Counters beside the columns.",
        watch="Tens 6 (forgot the small 1). Response: “Did you add the exchanged ten?”"),
    _gd(intro="In this problem we find Tiny's mistake.", steps=["Ones: 6 + 6 = 12.", "Tiny wrote 12 in one column.", "Write 2, exchange 1 ten.", "Work it out: 4,482."], tools=[C(2146, 2336)],
        point="A 5-digit answer from two small 4-digit numbers is a warning: a column holds one digit.", say="“Can 12 stay in the ones column?”",
        student="“Tiny wrote 12. Tiny needed to exchange.”", ell="Frame: “Tiny wrote ___. Tiny needed to ___.”", tier2="12 ones counters: swap 10 for a ten.",
        watch="Agreeing with Tiny. Response: “Is 2,000 + 2,000 near 44,000?”"),
]): p["guide"] = g

for p, g in zip(L["wedo"], [
    _gd(intro="In this problem we find the column with an exchange.", steps=["Ones: 5 + 6 = 11: yes.", "Tens: 4 + 2 + 1 = 7: no.", "Hundreds: 2 + 3 = 5: no.", "Circle ones."], tools=[C(3245, 1326)],
        point="Check each column before adding: 10 or more means exchange.", student="“I have 11 ones, so I do need to make an exchange.”",
        ell="Pre-teach the 4 choices: point to each column name.", tier2="Cover all but one column at a time.",
        watch="Circling tens because of the small 1. Response: “Which column made 10 or more?”"),
    _gd(intro="In this problem we add 4,563 and 2,281.", steps=["Ones: 3 + 1 = 4.", "Tens: 6 + 8 = 14: write 4, small 1.", "Hundreds: 5 + 2 + 1 = 8.", "Thousands: 6. Write 6,844."], tools=[C(4563, 2281)],
        point="The exchange can be in any column: here 14 tens is 1 hundred and 4 tens.", student="“I have 14 tens, so I do need to make an exchange.”",
        ell="Partners say the stem for each column.", tier2="Counters on the chart for the tens only.",
        watch="Writing 14 in the tens. Response: “14 tens: how many hundreds and tens?”"),
    _gd(intro="In this problem Ali and Sara run.", steps=["Altogether: add.", "Line up 1,351 and 2,263.", "Tens: 5 + 6 = 11: exchange.", "Write 3,614 m."], tools=[C(1351, 2263), {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [1351, 2263]}],
        point="Altogether means add the two parts to find the whole.", student="“They run 3,614 m altogether.”",
        ell="Pre-teach “altogether” with a gesture: two hands come together.", tier2="Draw a bar: two parts, ? on top.",
        watch="Misaligned digits. Response: “Ones under ones.”"),
    _gd(intro="In this problem a digit is missing.", steps=["Start with the ones: 4 + 6 = 10. Exchange.", "Tens: 1 + 5 + 1 = 7.", "Hundreds: ? + 2 = 4.", "The digit is 2."], tools=[C(2214, 3256)],
        point="Work from the ones so you know if an exchange went into the next column.", student="“The missing digit is 2 because 2 + 2 = 4.”",
        ell="Frame: “The missing digit is ___ because ___.”", tier2="Try digits with counters.",
        watch="Writing 3 (forgets no exchange went into the hundreds). Response: “Was there a small 1 under the hundreds?”"),
]): p["guide"] = g

for p, g in zip(L["youdo"], [
    _gd(intro="In this problem we add 3,427 and 2,355.", tools=[C(3427, 2355)], point="One exchange in the ones.",
        steps="1. Ones: 7 + 5 = 12: write 2, small 1. 2. Tens: 2 + 5 + 1 = 8. 3. Hundreds: 7. 4. Thousands: 5. 5. 5,782.",
        tell="“Say the stem for every column.”", ell="Frame: “I have ___ ones, so I ___.”", tier2="Counters on the chart.",
        watch="Writing 12 in the ones. Response: “A column holds one digit.”"),
    _gd(intro="In this problem we add 1,264 and 4,173.", tools=[C(1264, 4173)], point="One exchange in the tens.",
        steps="1. Ones: 4 + 3 = 7. 2. Tens: 6 + 7 = 13: write 3, small 1. 3. Hundreds: 2 + 1 + 1 = 4. 4. Thousands: 5. 5. 5,437.",
        tell="“Check every column: 10 or more?”", ell="Frame: “I have 13 tens, so I exchange.”", tier2="Counters for the tens.",
        watch="Hundreds 3 (forgot the small 1). Response: “Add the exchanged hundred.”"),
    _gd(intro="In this problem we add on grid paper.", tools=[C(4825, 3641)], point="Line up the digits on the grid, one digit in each square.",
        steps="1. Write 4,825. 2. Write 3,641 under it, ones under ones. 3. Ones: 6. Tens: 6. 4. Hundreds: 8 + 6 = 14: write 4, small 1. 5. Thousands: 4 + 3 + 1 = 8. 6. 8,466.",
        tell="“One digit in each square.”", ell="Frame: “I line up the ones.”", tier2="Write Th H T O above the grid columns.",
        watch="Digits not lined up. Response: “Ones under ones.”"),
    _gd(intro="In this problem a school buys more books.", tools=[C(2346, 1528)], point="More books: add.",
        steps="1. Add 2,346 and 1,528. 2. Ones: 6 + 8 = 14: exchange. 3. Tens: 4 + 2 + 1 = 7. 4. Hundreds 8, thousands 3. 5. 3,874 books.",
        tell="“Write books after the number.”", ell="Pre-teach “buys more”. Frame: “The school has ___ books now.”", tier2="Bar model: 2,346 and 1,528.",
        watch="Subtracting. Response: “Does the school have more or less now?”"),
    _gd(intro="In this problem we choose the sum with an exchange in the hundreds.", tools=[C(3650, 2730)], point="Look at the hundreds digits only: 6 + 7 = 13.",
        steps="1. Look at the hundreds in each sum. 2. 3 + 4 = 7, 6 + 7 = 13, 2 + 1 = 3. 3. 13 is 10 or more. 4. Circle 3,650 + 2,730.",
        tell="“You do not need to work out the whole sum.”", ell="Frame: “6 + 7 = 13, so I exchange.”", tier2="Point to the hundreds digit in each number.",
        watch="Looking at the thousands. Response: “Which digits are the hundreds?”"),
    _gd(intro="In this problem we check if a sum is true.", tools=[C(3509, 2416)], point="Work it out, then compare: 3,509 + 2,416 is 5,925.",
        steps="1. Ones: 9 + 6 = 15: write 5, small 1. 2. Tens: 0 + 1 + 1 = 2. 3. Hundreds: 9. 4. Thousands: 5. 5. 5,925: True.",
        tell="“Work it out first. Then circle.”", ell="Pre-teach “true” and “false” with a thumbs up and down.", tier2="Column grid on the desk.",
        watch="Circling False because of the 0. Response: “0 + 1 + the exchanged 1?”"),
    _gd(intro="In this problem Mo and Amir have stickers.", tools=[C(1215, 2130), {"k": "barmodel", "mode": "compare", "bars": [{"label": "Mo", "value": 1215}, {"label": "Amir", "value": 3345}], "diff": 2130}],
        point="Two steps: first find Amir's stickers, then add both amounts.",
        steps="1. Amir: 1,215 + 2,130 = 3,345. 2. Altogether: 1,215 + 3,345. 3. Ones: 5 + 5 = 10: exchange. 4. 4,560 stickers.",
        tell="“Use the grid paper. 2 steps: Amir first, then altogether.”",
        ell="Pre-teach “more than”. Frame: “Amir has ___. Altogether they have ___.”", tier2="Draw two bars: Mo, and Amir longer by 2,130.",
        watch="Writing 3,345 (stops after step 1). Response: “That is Amir. What about altogether?”", reveals="A multi-step problem. Skip if overloaded."),
    _gd(intro="In this problem a digit is missing.", tools=[C(3247, 2516)], point="Work from the ones: the exchange from the ones goes into the tens.",
        steps="1. Ones: 7 + 6 = 13: exchange. 2. Tens: 4 + 1 + 1 = 6. 3. Hundreds: ? + 5 = 7. 4. The digit is 2.",
        tell="“Start with the ones, like always.”", ell="Frame: “The missing digit is ___ because ___.”", tier2="Try digits with counters.",
        watch="Writing 7. Response: “The answer has 7 hundreds. What do you add to 5?”", reveals="Reasons backward. Skip if overloaded."),
]): p["guide"] = g

for p, g in zip(L["exit"], [
    _gd(intro="In this problem we add with one exchange.", steps=["Ones: 7 + 8 = 15: exchange.", "Tens: 3 + 1 + 1 = 5.", "Write 5,655."], tools=[C(2437, 3218)],
        point="Add with one exchange.", ell="Read the task aloud once.", tier2="Chart on the desk; no adult prompting.",
        watch="5,645 (forgot the small 1). Note it for tomorrow.", reveals="Exchanges and adds the small 1."),
    _gd(intro="In this problem we find the column with an exchange.", steps=["Check each column.", "Hundreds: 6 + 7 = 13.", "Circle hundreds."], tools=[C(4652, 1734)],
        point="Predict the exchange.", ell="Read the task aloud once.", tier2="No adult prompting.",
        watch="Circling thousands. Note who for tomorrow.", reveals="Knows when an exchange is needed."),
]): p["guide"] = g
finish(L)

# ---------- 27 Nov gap fix: warm-up box notes, a support card on every problem (defs/_g3gap.py)
from defs._g3gap import done, S, W, wmul, addcol, PV, COL, FB, MON, BAR  # noqa: E402

done(L, warm=[
    wmul(8, 7),
    W("In this box we count money.", ["Start with the note: QR 1.", "Count the coins: 50, 75, 80 dh.", "QR 1 and 80 dh."],
      "Count the biggest amount first. 100 dh make QR 1.", "Frame: “QR ___ and ___ dh.”", "Give play money: a QR 1 note and 50, 25 and 5 dh coins.",
      "Writing 81 (counting each coin as 1). Response: “Read the number on each coin. Count on: 50, 75, 80.”", [MON([1], [50, 25, 5])],
      S(["Lay out the QR 1 note and the coins.", "Count on from 50: 75, 80 dh."], ["Draw the note and 3 circles: 50, 25, 5.", "Write the running total under each: 50, 75, 80."],
        "“The note is QR 1. The coins make 80 dh.”", [MON([1], [50, 25, 5])])),
    W("In this box we compare 3 fifths and 3 eighths.", ["Both have 3 parts.", "Fifths are bigger parts than eighths.", "3 fifths is greater."],
      "Same numerator: fewer parts in the whole means bigger parts.", "Frame: “3 fifths is greater than 3 eighths.”", "Fold 2 strips: 5 parts and 8 parts. Shade 3 of each.",
      "Circling 3 eighths because 8 is bigger. Response: “More parts means smaller parts.”", [FB(5, 3), FB(8, 3)],
      S(["Fold one strip into 5 parts and one into 8 parts.", "Shade 3 parts of each. Lay them side by side."], ["Draw 2 bars the same length: 5 parts and 8 parts.", "Shade 3 of each. Which is longer?"],
        "“Fifths are bigger than eighths, so 3 fifths is more.”", [FB(5, 3), FB(8, 3)])),
    W("In this box we find the value of the 6 in 4,682.", ["Say the columns: thousands, hundreds, tens, ones.", "The 6 is in the hundreds.", "It is worth 600."],
      "A digit's value depends on its column.", "Frame: “The 6 is in the ___ column. It is worth ___.”", "Put 4,682 on a place value chart with counters.",
      "Writing 6. Response: “6 what? Which column is it in?”", [PV(4682)],
      S(["Build 4,682 with place value counters.", "Point to the 6 hundreds counters: 600."], ["Write 4,682 in a Th H T O chart.", "Circle the 6. Read the column name."],
        "“6 in the hundreds is 600.”", [PV(4682)])),
], sup={
    "prereq": [
        addcol(355, 137),
        S(["Count out 25 cubes.", "Make towers of 10: 2 towers and 5 left."], ["Draw 25 dots.", "Ring groups of 10: 2 rings, 5 dots left."], "“25 ones is 2 tens and 5 ones.”", [PV(25, ["T", "O"])]),
        S(["Count 10 hundred flats.", "Stack them: the same as 1 thousand cube."], ["Draw 10 hundreds in the hundreds column.", "Ring them. Draw 1 thousand."], "“10 hundreds make 1 thousand.”", [PV(1000, ["Th", "H", "T", "O"])]),
    ],
    "ido": [addcol(2151, 4352), addcol(1025, 2346),
            S(["Build 2,146 and 2,336 with counters.", "Ones: 6 + 6 = 12. Swap 10 ones for 1 ten. 2 ones stay.", "Only 1 digit goes in each column: 4,482."],
              ["Draw the column sum.", "Write 2 in the ones. Write a small 1 under the tens.", "Tiny wrote 12 in one column: that gives 44,712."],
              "“Only 1 digit in each column. Exchange the ten.”", [COL("+", 2146, 2336), PV(4482)])],
    "wedo": [addcol(3245, 1326), addcol(4563, 2281), addcol(1351, 2263, "m"),
             S(["Build 3,256 with counters. Build 2 thousands, 1 ten and 4 ones next to it.", "Stop when the hundreds make the total 5,470."],
               ["Draw the column sum. Ones: 4 + 6 = 10: write 0, exchange 1 ten.", "Tens: 1 + 5 + 1 = 7. Hundreds: ? + 2 = 4."], "“Work from the ones. Use the total.”", [COL("+", 2214, 3256)])],
    "youdo": [
        addcol(3427, 2355), addcol(1264, 4173), addcol(4825, 3641), addcol(2346, 1528, "books"), addcol(3650, 2730), addcol(3509, 2416),
        S(["Build Mo: 1,215. Build Amir: 1,215 and 2,130 more: 3,345.", "Push both piles together: 4,560."],
          ["Draw 2 bars. Mo: 1,215. Amir: the same and 2,130 more.", "Add Amir first, then add both bars."], "“First find Amir. Then add both.”",
          [BAR([1215, 3345]), COL("+", 1215, 2130), COL("+", 1215, 3345)]),
        S(["Build 2,516 with counters. Build 3 thousands, 4 tens and 7 ones next to it.", "Add hundreds 1 at a time until the total is 5,763."],
          ["Draw the column sum. Ones: 7 + 6 = 13: write 3, exchange 1 ten.", "Tens: 4 + 1 + 1 = 6. Hundreds: ? + 5 = 7."], "“Work from the ones. Use the total.”", [COL("+", 3247, 2516)]),
    ],
    "exit": [addcol(2437, 3218), addcol(4652, 1734)],
})

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 3 CCSS: Adding 4-digit numbers is Grade 4 (4.NBT.B.4)."
