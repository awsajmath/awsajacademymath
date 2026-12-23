"""G3 · Add two 3-digit numbers - one exchange (support block, G3 W08).
Restored and adapted (27 Nov, Tim: "as long as it does not add to our CCSS gaps"): the White Rose step adds 4-digit
numbers (Grade 4, 4.NBT.B.4); every problem now adds two 3-digit numbers within 1,000 (3.NBT.A.2), same problem types,
an H T O chart and column method (defs/_g3_3dig.py). Title "4-digit" -> "3-digit" (slug kept).
Sources: WRM Y4 Autumn Block 2 (Addition and subtraction) Step 3 teaching slides and its Guide D teaching guide
(Curriculum Hub; site Grade 3 resources, block 2 step 3). Pictures are redrawn (defs/_yb24.py): a
Hundreds / Tens / Ones chart with labeled place value counters (a dashed ring around the 10 that are exchanged) and the
column method on an H T O grid with the small exchanged 1 under the next column. One exchange in any column."""
from lessons import _gd, coins_svg, SBOX
from defs._yb24 import colm, pvc, vstack, choices, fr, pick, finish, calc, Wm, wq, PVT, COLT
from defs._g3_3dig import colm, pvc, PVT, hto  # noqa: F811 (3-digit: H T O)

TF = '<p class="frame"><span class="pick">True</span> <span class="pick">False</span></p>'
C = lambda a, b: COLT(a, b, "+")
P = lambda v: PVT(v)
IN = lambda a, b: [C(a, b), P(a)]

L = dict(
    id="G3_Add_two_4digit_numbers_one_exchange", slug="g3-add-two-4-digit-numbers-one-exchange", warm_h=30, check_h=48,
    tools=["column", "pvchart", "pv1", "pv10"],
    grade="Grade 3",
    title="Add two 3-digit numbers - one exchange",
    ican="I can add two 3-digit numbers with one exchange.",
    ccss="3.NBT.A.2",
    wrm="WRM Year 4 · Autumn Block 2 · Step 3",
    warm_domains=["Multiplication facts", "Money", "Fractions", "Place value"],
    prereq=[
        dict(q=f'<p class="big">55 + 37 = {SBOX}</p>', a="92", slide="55 + 37 = ___", calc=False),
        dict(q='How many tens are in 25 ones?' + fr("{S} tens"), a="2 (and 5 ones)", slide="How many tens are in 25 ones?"),
        dict(q='How many tens make 1 hundred?' + fr("{S} tens"), a="10", slide="How many tens make 1 hundred?"),
    ],
    intro=dict(
        vocab=[("column method", "line up the digits and add each column"), ("exchange", "swap 10 of one place for 1 of the next place"),
               ("place value", "what a digit is worth")],
        svg=colm("151", "352", "+", ans="503", carry={1: "1"}),
        rule="Start with the ones. 10 or more in a column? Exchange 10 for 1 of the next place. Write the small 1 under the next column, then add it in.",
        stem="I have ___ tens, so I do need to make an exchange.",
    ),
    ido=[
        dict(wide=True, prompt="Work out 151 + 352. Use the counters.", svg=pvc([(1, 5, 1), (3, 5, 2)], ring=[(1, 2)], cw=128, r=11), work=fr("151 + 352 = {B}"), a="503",
             notes="SAY: 'Ones: 1 + 2 = 3. Tens: 5 + 5 = 10 tens. 10 tens is 1 hundred: exchange.' Ring the 10 tens, move 1 hundred counter. 'Hundreds: 1 + 3 + 1 = 5.' 503."),
        dict(prompt="Work out 125 + 346.", svg=colm("125", "346", "+"), work="", a="471 (ones 11: write 1, exchange 1 ten)",
             notes="Choral: 'Ones: 5 + 6 = 11. I have 11 ones, so I do need to make an exchange.' Write 1 in the ones, small 1 under the tens. 'Tens: 2 + 4 + 1 = 7. Hundreds: 1 + 3 = 4.' 471."),
        dict(prompt="Nouf says 146 + 336 = 4,712. Find the mistake.", svg=colm("146", "336", "+"), work=fr("146 + 336 = {B}"), a="Nouf wrote 12 in the ones. Exchange: write 2, small 1 under the tens. 482",
             notes="ASK: 'Ones: 6 + 6 = 12. Can 12 stay in the ones column?' (No.) 'Write 2 ones and exchange 10 ones for 1 ten.' Tens 4 + 3 + 1 = 8. 482. SAY: 'A column holds one digit.'"),
    ],
    wedo=[
        dict(prompt="Which column needs an exchange? Circle one.", svg=colm("245", "326", "+", ans="    "), work=choices(["ones", "tens", "hundreds"]), a="ones (5 + 6 = 11). 571",
             notes="Partners check each column: 'I have ___ ones, so I do / do not need to make an exchange.' Only the ones: 11. Then work it out: 571."),
        dict(prompt="Work out 563 + 281.", svg=colm("563", "281", "+"), work="", a="844 (tens 14: write 4, exchange 1 hundred)",
             notes="Partner A says the stem for each column; partner B writes. Tens: 6 + 8 = 14: write 4, small 1 under the hundreds. Hundreds: 5 + 2 + 1 = 8. 844."),
        dict(prompt="Ali runs 351 m. Sara runs 263 m. How far do they run altogether?", svg="", work=fr("351 + 263 = {B} m"), a="614 m", calc=False,
             notes="ASK: 'Put together: add.' Line up in columns. Tens: 5 + 6 = 11: exchange. Hundreds: 3 + 2 + 1 = 6. 614 m."),
        dict(wide=True, prompt="Find the missing digit.", svg=colm("?14", "256", "+", ans="470"), work="", a="2 (214 + 256 = 470)",
             notes="Work from the ones: 4 + 6 = 10, write 0, exchange. Tens: 1 + 5 + 1 = 7. Hundreds: ? + 2 = 4, so ? is 2. Check: 214 + 256 = 470."),
    ],
    youdo=[
        dict(stars=1, prompt="Complete the column addition.", svg=colm("427", "355", "+"), work="", a="782"),
        dict(stars=1, prompt="Complete the column addition.", svg=colm("264", "173", "+"), work="", a="437"),
        dict(stars=1, prompt="Work out.", work='<p class="big">482 + 365 =</p>', a="847", calc=True),
        dict(stars=2, prompt="A school has 346 books. It buys 528 more books. How many books does it have now?", svg="", work=fr("346 + 528 = {B} books"), a="874 books", calc=False),
        dict(stars=2, prompt="Which sum needs an exchange in the tens? Circle one.", svg="", work=choices(["315 + 421", "365 + 273", "204 + 152"]), a="365 + 273 (6 + 7 = 13 tens) = 638"),
        dict(stars=2, prompt="True or false? Circle one.", work='<p class="big">509 + 416 = 925</p>' + TF, a="True (ones 15: exchange)"),
        dict(stars=3, prompt="Mo has 215 stickers. Amir has 130 more stickers than Mo. How many stickers do they have altogether?", svg="", work=True, a="Amir: 215 + 130 = 345. Altogether: 215 + 345 = 560"),
        dict(stars=3, prompt="Find the missing digit.", svg=colm("?47", "516", "+", ans="763"), work="", a="2 (247 + 516 = 763)"),
    ],
    exit=[
        dict(wide=True, prompt="Work out. Use the column method.", work='<p class="big">437 + 218 =</p>', a="655", calc=True),
        dict(wide=True, prompt="Which column needs an exchange in 465 + 273? Circle one.", svg="", work=choices(["ones", "tens", "hundreds"]), a="tens (6 + 7 = 13). 738"),
    ],
)

L["warm4"] = [
    calc("8 × 7 =", "56", "Multiplication facts", "fluency"),
    Wm(wq("Count the money.", coins_svg([100, 50, 25, 5], grade="Grade 3"), "QR {B} and {B} dh"), "QR 1 and 80 dh",
       "Count the money: QR 1, 50 dh, 25 dh, 5 dh. QR ___ and ___ dh", "Money", "last term"),
    Wm("Circle the greater fraction." + choices(["3/5", "3/8"]), "3/5", "Which is greater, 3/5 or 3/8?", "Fractions", "last week"),
    Wm(wq("What is the value of the 6 in 682?", None, "{B}"), "600", "What is the value of the 6 in 682?", "Place value", "last month"),
]
L["student_intro"] = "In this lesson we will add two 3-digit numbers. We line up the digits, start with the ones, and exchange when a column has 10 or more."

# ---------- Guide D (Y4 Aut B2 Step 3), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y4 · Autumn · Block 2 · Step 3 · Add two 4-digit numbers - one exchange"
L["guide_url"] = "https://drive.google.com/file/d/1ivY4jT9EJmPkJWg3eWcPPCwjZpHSeaTo/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>When a column adds to 10 or more, exchange 10 of that place for 1 of the next place and write it as a small 1 under the next column: “I have ___ ones, so I do / do not need to make an exchange.”</p>
<div class="dnm"><b>Do not miss:</b> a column holds one digit. Add the exchanged 1 into the next column.</div>
<h4>Key model</h4><p>Place value counters on an H T O chart beside the column method.</p>
<h4>Avoid</h4><p>4-digit numbers (Grade 4) and totals over 1,000. More than one exchange (next lesson). “Carry the 1” with no meaning: say “exchange 10 ones for 1 ten”.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: multiplication facts (fluency), money (last term), fractions (last week), place value (last month).</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>2-digit add with one exchange: 55 + 37 = 92.</li><li>25 ones has 2 tens.</li><li>10 tens make 1 hundred.</li></ul>
<div class="dnm"><b>Gate:</b> if exchanging 10 ones for 1 ten in a 2-digit sum is not secure, run 55 + 37 with counters on the chart before any 3-digit work.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>column method</b> = line up the digits and add each column</li><li><b>exchange</b> = swap 10 of one place for 1 of the next place</li><li><b>place value</b> = what a digit is worth</li></ul>
<h4>Teacher words</h4><ul><li>“Which column do we add first?”</li><li>“Can 12 ones stay in the ones column?”</li><li>“Where does the exchanged 1 go?”</li></ul>
<h4>Routine</h4><p>Line up Th H T O, start with the ones, say the stem for each column, exchange, add the small 1, read the answer back.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>151 + 352 with counters: 10 tens become 1 hundred.</li><li>125 + 346 in columns: an exchange in the ones.</li><li>Nouf's 4,712: 12 written in one column.</li></ol>
<h4>Watch for</h4><ul><li><b>Writing 11 in a column:</b> “A column holds one digit. Exchange.”</li><li><b>Forgetting the small 1:</b> “Did you add the exchanged ten?”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A says the stem for each column, partner B writes; swap each problem.</p>
<h4>Watch for</h4><ul><li><b>Exchanging every column:</b> “Only when there are 10 or more.”</li><li><b>Missing digit worked from the left:</b> “Start with the ones.”</li></ul>
<h4>If stuck</h4><p>Build both numbers with counters on the chart and move the 10 counters.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Counters and a Th H T O chart on the tables. Plain calculations and the stickers problem have grid paper: write the column method on it.</p>
<h4>Skip if overloaded</h4><p>Protect: columns, one exchange, add the small 1. Leave the stickers problem and the missing digit (★★★) until one exchange is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>437 + 218 = 655. Shows: exchanges in the ones.</li><li>Hundreds. Shows: predicts where the exchange is.</li></ul>
<h4>Show call</h4><p>Show 146 + 336 = 4,712. “Whose method is right? What went wrong?”</p>""",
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
    _gd(intro="In this problem we add two 2-digit numbers.", steps=["Ones: 5 + 7 = 12. Exchange: write 2, small 1.", "Tens: 5 + 3 + 1 = 9.", "Write 92."], tools=[C(55, 37)],
        point="The same exchange works for any place.", ell="Frame: “I have 12 ones, so I exchange.”", tier2="Counters on a T O chart.",
        watch="Writing 812. Response: “A column holds one digit.”", stuck="Gate: if this is not secure, practice it with counters first."),
    _gd(intro="In this problem we find the tens in 25 ones.", steps=["10 ones make 1 ten.", "25 ones: 2 groups of 10 and 5 left.", "Write 2."], tools=[{"k": "pvchart", "cols": ["T", "O"], "digits": 25}],
        point="25 ones and 2 tens 5 ones are the same amount.", ell="Frame: “25 ones is ___ tens and ___ ones.”", tier2="25 cubes: make towers of 10.",
        watch="Writing 25 tens. Response: “How many groups of 10?”"),
    _gd(intro="In this problem we find the tens in a hundred.", steps=["Count in tens to 100.", "That is 10 tens.", "Write 10."], tools=[{"k": "pvchart", "cols": ["H", "T", "O"], "digits": 100}],
        point="Ten of one place is 1 of the next place, every time.", ell="Frame: “10 tens is 1 hundred.”", tier2="10 ten rods on the chart.",
        watch="Writing 1. Response: “Count the tens to 100.”"),
]): p["guide"] = g

for p, g in zip(L["ido"], [
    _gd(intro="In this problem we add 151 and 352 with counters.", steps=["Ones: 1 + 2 = 3.", "Tens: 5 + 5 = 10 tens: exchange.", "10 tens become 1 hundred.", "Hundreds: 1 + 3 + 1 = 5. Write 503."], tools=IN(151, 352),
        point="10 tens and 1 hundred are the same value, so we move 1 hundred counter and the total does not change.", say="“I have 10 tens, so I do need to make an exchange.”",
        student="“10 tens is 1 hundred.”", ell="Point to each column as you say its name.", tier2="Students build both numbers and do the swap.",
        watch="Writing 10 in the tens. Response: “Can 10 tens stay in the tens column?”"),
    _gd(intro="In this problem we add 125 and 346 in columns.", steps=["Ones: 5 + 6 = 11.", "Write 1, small 1 under the tens.", "Tens: 2 + 4 + 1 = 7.", "Hundreds: 1 + 3 = 4. Write 471."], tools=[C(125, 346)],
        point="The small 1 is 1 ten made from 10 ones; it must be added in the tens.", say="“I have 11 ones, so I do need to make an exchange.”",
        student="“I write 1 one and exchange 10 ones for 1 ten.”", ell="Frame: “I have ___ ones, so I ___.”", tier2="Counters beside the columns.",
        watch="Tens 6 (forgot the small 1). Response: “Did you add the exchanged ten?”"),
    _gd(intro="In this problem we find Nouf's mistake.", steps=["Ones: 6 + 6 = 12.", "Nouf wrote 12 in one column.", "Write 2, exchange 1 ten.", "Work it out: 482."], tools=[C(146, 336)],
        point="A 4-digit answer from two small 3-digit numbers is a warning: a column holds one digit.", say="“Can 12 stay in the ones column?”",
        student="“Nouf wrote 12. Nouf needed to exchange.”", ell="Frame: “Nouf wrote ___. Nouf needed to ___.”", tier2="12 ones counters: swap 10 for a ten.",
        watch="Agreeing with Nouf. Response: “Is 100 + 300 near 4,712?”"),
]): p["guide"] = g

for p, g in zip(L["wedo"], [
    _gd(intro="In this problem we find the column with an exchange.", steps=["Ones: 5 + 6 = 11: yes.", "Tens: 4 + 2 + 1 = 7: no.", "Hundreds: 2 + 3 = 5: no.", "Circle ones."], tools=[C(245, 326)],
        point="Check each column before adding: 10 or more means exchange.", student="“I have 11 ones, so I do need to make an exchange.”",
        ell="Pre-teach the 4 choices: point to each column name.", tier2="Cover all but one column at a time.",
        watch="Circling tens because of the small 1. Response: “Which column made 10 or more?”"),
    _gd(intro="In this problem we add 563 and 281.", steps=["Ones: 3 + 1 = 4.", "Tens: 6 + 8 = 14: write 4, small 1.", "Hundreds: 5 + 2 + 1 = 8.", "Write 844."], tools=[C(563, 281)],
        point="The exchange can be in any column: here 14 tens is 1 hundred and 4 tens.", student="“I have 14 tens, so I do need to make an exchange.”",
        ell="Partners say the stem for each column.", tier2="Counters on the chart for the tens only.",
        watch="Writing 14 in the tens. Response: “14 tens: how many hundreds and tens?”"),
    _gd(intro="In this problem Ali and Sara run.", steps=["Put together: add.", "Line up 351 and 263.", "Tens: 5 + 6 = 11: exchange.", "Write 614 m."], tools=[C(351, 263), {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [351, 263]}],
        point="Put together: add the two parts to find the whole.", student="“They run 614 m altogether.”",
        ell="Pre-teach “altogether” with a gesture: two hands come together.", tier2="Draw a bar: two parts, ? on top.",
        watch="Misaligned digits. Response: “Ones under ones.”"),
    _gd(intro="In this problem a digit is missing.", steps=["Start with the ones: 4 + 6 = 10. Exchange.", "Tens: 1 + 5 + 1 = 7.", "Hundreds: ? + 2 = 4.", "The digit is 2."], tools=[C(214, 256)],
        point="Work from the ones so you know if an exchange went into the next column.", student="“The missing digit is 2 because 2 + 2 = 4.”",
        ell="Frame: “The missing digit is ___ because ___.”", tier2="Try digits with counters.",
        watch="Writing 3 (forgets no exchange went into the hundreds). Response: “Was there a small 1 under the hundreds?”"),
]): p["guide"] = g

for p, g in zip(L["youdo"], [
    _gd(intro="In this problem we add 427 and 355.", tools=[C(427, 355)], point="One exchange in the ones.",
        steps="1. Ones: 7 + 5 = 12: write 2, small 1. 2. Tens: 2 + 5 + 1 = 8. 3. Hundreds: 4 + 3 = 7. 4. 782.",
        tell="“Say the stem for every column.”", ell="Frame: “I have ___ ones, so I ___.”", tier2="Counters on the chart.",
        watch="Writing 12 in the ones. Response: “A column holds one digit.”"),
    _gd(intro="In this problem we add 264 and 173.", tools=[C(264, 173)], point="One exchange in the tens.",
        steps="1. Ones: 4 + 3 = 7. 2. Tens: 6 + 7 = 13: write 3, small 1. 3. Hundreds: 2 + 1 + 1 = 4. 4. 437.",
        tell="“Check every column: 10 or more?”", ell="Frame: “I have 13 tens, so I exchange.”", tier2="Counters for the tens.",
        watch="Hundreds 3 (forgot the small 1). Response: “Add the exchanged hundred.”"),
    _gd(intro="In this problem we add on grid paper.", tools=[C(482, 365)], point="Line up the digits on the grid, one digit in each square.",
        steps="1. Write 482. 2. Write 365 under it, ones under ones. 3. Ones: 2 + 5 = 7. 4. Tens: 8 + 6 = 14: write 4, small 1. 5. Hundreds: 4 + 3 + 1 = 8. 6. 847.",
        tell="“One digit in each square.”", ell="Frame: “I line up the ones.”", tier2="Write H T O above the grid columns.",
        watch="Digits not lined up. Response: “Ones under ones.”"),
    _gd(intro="In this problem a school buys more books.", tools=[C(346, 528)], point="More books: add.",
        steps="1. Add 346 and 528. 2. Ones: 6 + 8 = 14: exchange. 3. Tens: 4 + 2 + 1 = 7. 4. Hundreds: 3 + 5 = 8. 5. 874 books.",
        tell="“Write books after the number.”", ell="Pre-teach “buys more”. Frame: “The school has ___ books now.”", tier2="Bar model: 346 and 528.",
        watch="Subtracting. Response: “Does the school have more or less now?”"),
    _gd(intro="In this problem we choose the sum with an exchange in the tens.", tools=[C(365, 273)], point="Look at the tens digits only: 6 + 7 = 13.",
        steps="1. Look at the tens in each sum. 2. 1 + 2 = 3, 6 + 7 = 13, 0 + 5 = 5. 3. 13 is 10 or more. 4. Circle 365 + 273.",
        tell="“You do not need to work out the whole sum.”", ell="Frame: “6 + 7 = 13, so I exchange.”", tier2="Point to the tens digit in each number.",
        watch="Looking at the hundreds. Response: “Which digits are the tens?”"),
    _gd(intro="In this problem we check if a sum is true.", tools=[C(509, 416)], point="Work it out, then compare: 509 + 416 is 925.",
        steps="1. Ones: 9 + 6 = 15: write 5, small 1. 2. Tens: 0 + 1 + 1 = 2. 3. Hundreds: 5 + 4 = 9. 4. 925: True.",
        tell="“Work it out first. Then circle.”", ell="Pre-teach “true” and “false” with a thumbs up and down.", tier2="Column grid on the desk.",
        watch="Circling False because of the 0. Response: “0 + 1 + the exchanged 1?”"),
    _gd(intro="In this problem Mo and Amir have stickers.", tools=[C(215, 130), {"k": "barmodel", "mode": "compare", "bars": [{"label": "Mo", "value": 215}, {"label": "Amir", "value": 345}], "diff": 130}],
        point="Two steps: first find Amir's stickers, then add both amounts.",
        steps="1. Amir: 215 + 130 = 345. 2. Altogether: 215 + 345. 3. Ones: 5 + 5 = 10: exchange. 4. 560 stickers.",
        tell="“Use the grid paper. 2 steps: Amir first, then altogether.”",
        ell="Pre-teach “more than”. Frame: “Amir has ___. Altogether they have ___.”", tier2="Draw two bars: Mo, and Amir longer by 130.",
        watch="Writing 345 (stops after step 1). Response: “That is Amir. What about altogether?”", reveals="A multi-step problem. Skip if overloaded."),
    _gd(intro="In this problem a digit is missing.", tools=[C(247, 516)], point="Work from the ones: the exchange from the ones goes into the tens.",
        steps="1. Ones: 7 + 6 = 13: exchange. 2. Tens: 4 + 1 + 1 = 6. 3. Hundreds: ? + 5 = 7. 4. The digit is 2.",
        tell="“Start with the ones, like always.”", ell="Frame: “The missing digit is ___ because ___.”", tier2="Try digits with counters.",
        watch="Writing 7. Response: “The answer has 7 hundreds. What do you add to 5?”", reveals="Reasons backward. Skip if overloaded."),
]): p["guide"] = g

for p, g in zip(L["exit"], [
    _gd(intro="In this problem we add with one exchange.", steps=["Ones: 7 + 8 = 15: exchange.", "Tens: 3 + 1 + 1 = 5.", "Write 655."], tools=[C(437, 218)],
        point="Add with one exchange.", ell="Read the task aloud once.", tier2="Chart on the desk; no adult prompting.",
        watch="645 (forgot the small 1). Note it for tomorrow.", reveals="Exchanges and adds the small 1."),
    _gd(intro="In this problem we find the column with an exchange.", steps=["Check each column.", "Tens: 6 + 7 = 13.", "Circle tens."], tools=[C(465, 273)],
        point="Predict the exchange.", ell="Read the task aloud once.", tier2="No adult prompting.",
        watch="Circling hundreds. Note who for tomorrow.", reveals="Knows when an exchange is needed."),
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
    W("In this box we find the value of the 6 in 682.", ["Say the columns: hundreds, tens, ones.", "The 6 is in the hundreds.", "It is worth 600."],
      "A digit's value depends on its column.", "Frame: “The 6 is in the ___ column. It is worth ___.”", "Put 682 on a place value chart with counters.",
      "Writing 6. Response: “6 what? Which column is it in?”", [PV(682)],
      S(["Build 682 with place value counters.", "Point to the 6 hundreds counters: 600."], ["Write 682 in a Th H T O chart.", "Circle the 6. Read the column name."],
        "“6 in the hundreds is 600.”", [PV(682)])),
], sup={
    "prereq": [
        addcol(55, 37),
        S(["Count out 25 cubes.", "Make towers of 10: 2 towers and 5 left."], ["Draw 25 dots.", "Ring groups of 10: 2 rings, 5 dots left."], "“25 ones is 2 tens and 5 ones.”", [PV(25, ["T", "O"])]),
        S(["Count 10 ten rods.", "Line them up: the same as 1 hundred flat."], ["Draw 10 tens in the tens column.", "Ring them. Draw 1 hundred."], "“10 tens make 1 hundred.”", [PV(100, ["H", "T", "O"])]),
    ],
    "ido": [addcol(151, 352), addcol(125, 346),
            S(["Build 146 and 336 with counters.", "Ones: 6 + 6 = 12. Swap 10 ones for 1 ten. 2 ones stay.", "Only 1 digit goes in each column: 482."],
              ["Draw the column sum.", "Write 2 in the ones. Write a small 1 under the tens.", "Nouf wrote 12 in one column: that gives 4,712."],
              "“Only 1 digit in each column. Exchange the ten.”", [COL("+", 146, 336), PV(482)])],
    "wedo": [addcol(245, 326), addcol(563, 281), addcol(351, 263, "m"),
             S(["Build 256 with counters. Build 1 ten and 4 ones next to it.", "Add hundreds 1 at a time until the total is 470."],
               ["Draw the column sum. Ones: 4 + 6 = 10: write 0, exchange 1 ten.", "Tens: 1 + 5 + 1 = 7. Hundreds: ? + 2 = 4."], "“Work from the ones. Use the total.”", [COL("+", 214, 256)])],
    "youdo": [
        addcol(427, 355), addcol(264, 173), addcol(482, 365), addcol(346, 528, "books"), addcol(365, 273), addcol(509, 416),
        S(["Build Mo: 215. Build Amir: 215 and 130 more: 345.", "Push both piles together: 560."],
          ["Draw 2 bars. Mo: 215. Amir: the same and 130 more.", "Add Amir first, then add both bars."], "“First find Amir. Then add both.”",
          [BAR([215, 345]), COL("+", 215, 130), COL("+", 215, 345)]),
        S(["Build 516 with counters. Build 4 tens and 7 ones next to it.", "Add hundreds 1 at a time until the total is 763."],
          ["Draw the column sum. Ones: 7 + 6 = 13: write 3, exchange 1 ten.", "Tens: 4 + 1 + 1 = 6. Hundreds: ? + 5 = 7."], "“Work from the ones. Use the total.”", [COL("+", 247, 516)]),
    ],
    "exit": [addcol(437, 218), addcol(465, 273)],
})

# Off-grade audit (27 Nov): restored and adapted (Tim: "as long as it does not add to our CCSS gaps"): 3-digit numbers within
# 1,000 (3.NBT.A.2), back on the Grade 3 calendar (qa/OFFGRADE_27nov.md, "Restored and adapted").
hto(L)

# ---------- best tools (G3 best-tools wave, 27 Nov; handoff/team/BESTTOOLS.md) ----------
# Each problem's 2-3 best tools, best first, pre-loaded with its own numbers (rank 1 = the model that shows the
# problem's structure; planned tools show as coming soon, at least one built tool in every row), then the Visual /
# concrete support card's (concrete_tool, visual_tool). Called last, after any no_slash / post-processing.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "array", "rows": 8, "cols": 7, "showTotal": True}, {"k": "countingstick", "step": 7, "ask": [8]}, {"k": "multchart", "col": 7, "hit": [8, 7]}],
        [{"k": "coins", "bills": [1], "coins": [50, 25, 5], "grade": 3}, {"k": "numberline", "from": 0, "to": 180, "step": 10, "labels": "ends", "jumps": [[0, 100, "+100"], [100, 150, "+50"], [150, 175, "+25"], [175, 180, "+5"]], "label": "dh"}, {"k": "doublenumberline", "top": {"from": 0, "to": 2, "step": 1, "label": "QR"}, "bottom": {"from": 0, "to": 200, "step": 100, "label": "dh"}, "pairs": [["QR 1 and 80 dh", "?"]], "answers": [180]}],
        [{"k": "fractionbar", "den": 5, "shaded": 3}, {"k": "fractionstrips", "dens": [1, 5, 8], "shade": {"5": 3, "8": 3}}, {"k": "numberline", "from": 0, "to": 1, "den": 5, "labels": "ends", "marks": [{"at": "3/5", "show": "?"}]}],
        [{"k": "pvchart", "digits": 682}, {"k": "base10", "a": 682, "op": "show", "cols": ["H", "T", "O"]}, {"k": "arrowcards", "n": 682, "split": True}],
    ],
    "prereq": [
        [{"k": "base10", "a": 55, "b": 37, "op": "+", "cols": ["T", "O"]}, {"k": "column", "a": 55, "b": 37, "op": "+"}, {"k": "pvchart", "digits": 92}],
        [{"k": "base10", "a": 25, "op": "show", "cols": ["T", "O"]}, {"k": "pvchart", "cols": ["T", "O"], "digits": 25}, {"k": "arrowcards", "n": 25, "split": True}],
        [{"k": "base10", "a": 100, "op": "show", "cols": ["H", "T", "O"]}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 100}, {"k": "arrowcards", "n": 100, "split": True}],
    ],
    "ido": [
        [{"k": "base10", "a": 151, "b": 352, "op": "+", "cols": ["H", "T", "O"]}, {"k": "column", "a": 151, "b": 352, "op": "+"}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 151}],
        [{"k": "base10", "a": 125, "b": 346, "op": "+", "cols": ["H", "T", "O"]}, {"k": "column", "a": 125, "b": 346, "op": "+"}, {"k": "pvchart", "digits": 471}],
        [{"k": "base10", "a": 146, "b": 336, "op": "+", "cols": ["H", "T", "O"]}, {"k": "column", "a": 146, "b": 336, "op": "+"}, {"k": "pvchart", "digits": 482}],
    ],
    "wedo": [
        [{"k": "base10", "a": 245, "b": 326, "op": "+", "cols": ["H", "T", "O"]}, {"k": "column", "a": 245, "b": 326, "op": "+"}, {"k": "pvchart", "digits": 571}],
        [{"k": "base10", "a": 563, "b": 281, "op": "+", "cols": ["H", "T", "O"]}, {"k": "column", "a": 563, "b": 281, "op": "+"}, {"k": "pvchart", "digits": 844}],
        [{"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [351, 263]}, {"k": "barbuilder", "story": "Ali runs 351 m. Sara runs 263 m. How far do they run altogether?", "target": {"mode": "partwhole", "whole": "?", "parts": [351, 263]}}, {"k": "column", "a": 351, "b": 263, "op": "+"}],
        [{"k": "base10", "a": 214, "b": 256, "op": "+", "cols": ["H", "T", "O"]}, {"k": "column", "a": 214, "b": 256, "op": "+"}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 214}],
    ],
    "youdo": [
        [{"k": "base10", "a": 427, "b": 355, "op": "+", "cols": ["H", "T", "O"]}, {"k": "column", "a": 427, "b": 355, "op": "+"}, {"k": "pvchart", "digits": 782}],
        [{"k": "base10", "a": 264, "b": 173, "op": "+", "cols": ["H", "T", "O"]}, {"k": "column", "a": 264, "b": 173, "op": "+"}, {"k": "pvchart", "digits": 437}],
        [{"k": "base10", "a": 482, "b": 365, "op": "+", "cols": ["H", "T", "O"]}, {"k": "column", "a": 482, "b": 365, "op": "+"}, {"k": "pvchart", "digits": 847}],
        [{"k": "base10", "a": 346, "b": 528, "op": "+", "cols": ["H", "T", "O"]}, {"k": "column", "a": 346, "b": 528, "op": "+"}, {"k": "pvchart", "digits": 874}],
        [{"k": "base10", "a": 365, "b": 273, "op": "+", "cols": ["H", "T", "O"]}, {"k": "column", "a": 365, "b": 273, "op": "+"}, {"k": "pvchart", "digits": 638}],
        [{"k": "base10", "a": 509, "b": 416, "op": "+", "cols": ["H", "T", "O"]}, {"k": "column", "a": 509, "b": 416, "op": "+"}, {"k": "pvchart", "digits": 925}],
        [{"k": "barmodel", "mode": "compare", "bars": [{"label": "Mo", "value": 215}, {"label": "Amir", "value": 345}], "diff": 130}, {"k": "barbuilder", "story": "Mo has 215 stickers. Amir has 130 more stickers than Mo. How many stickers do they have altogether?", "target": {"mode": "compare", "bars": [{"label": "Mo", "value": 215}, {"label": "Amir", "value": 345}], "diff": 130}}, {"k": "column", "a": 215, "b": 130, "op": "+"}],
        [{"k": "base10", "a": 247, "b": 516, "op": "+", "cols": ["H", "T", "O"]}, {"k": "column", "a": 247, "b": 516, "op": "+"}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 247}],
    ],
    "exit": [
        [{"k": "base10", "a": 437, "b": 218, "op": "+", "cols": ["H", "T", "O"]}, {"k": "column", "a": 437, "b": 218, "op": "+"}, {"k": "pvchart", "digits": 655}],
        [{"k": "base10", "a": 465, "b": 273, "op": "+", "cols": ["H", "T", "O"]}, {"k": "column", "a": 465, "b": 273, "op": "+"}, {"k": "pvchart", "digits": 738}],
    ],
})
set_support_tools(L, {
    "warm": [
        ({"k": "array", "rows": 8, "cols": 7, "showTotal": True}, {"k": "array", "rows": 8, "cols": 7, "showTotal": True}),
        ({"k": "coins", "bills": [1], "coins": [50, 25, 5], "grade": 3}, {"k": "numberline", "from": 0, "to": 180, "step": 10, "labels": "ends", "jumps": [[0, 100, "+100"], [100, 150, "+50"], [150, 175, "+25"], [175, 180, "+5"]], "label": "dh"}),
        ({"k": "paperfold", "shape": "strip", "parts": 5, "shade": 3}, {"k": "fractionbar", "den": 5, "shaded": 3}),
        ({"k": "pvchart", "digits": 682}, {"k": "pvchart", "digits": 682}),
    ],
    "prereq": [
        ({"k": "pvchart", "digits": 92}, {"k": "pvchart", "digits": 92}),
        ({"k": "pvchart", "digits": 25, "cols": ["T", "O"]}, {"k": "base10", "a": 25, "op": "show", "cols": ["T", "O"]}),
        ({"k": "base10", "a": 100, "op": "show", "cols": ["H", "T", "O"]}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 100}),
    ],
    "ido": [
        ({"k": "pvchart", "cols": ["H", "T", "O"], "digits": 151}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 151}),
        ({"k": "pvchart", "digits": 471}, {"k": "pvchart", "digits": 471}),
        ({"k": "column", "op": "+", "a": 146, "b": 336, "mode": "steps"}, {"k": "column", "a": 146, "b": 336, "op": "+"}),
    ],
    "wedo": [
        ({"k": "pvchart", "digits": 571}, {"k": "pvchart", "digits": 571}),
        ({"k": "pvchart", "digits": 844}, {"k": "pvchart", "digits": 844}),
        ({"k": "pvchart", "digits": 614}, {"k": "pvchart", "digits": 614}),
        ({"k": "column", "op": "+", "a": 214, "b": 256, "mode": "steps"}, {"k": "column", "a": 214, "b": 256, "op": "+"}),
    ],
    "youdo": [
        ({"k": "pvchart", "digits": 782}, {"k": "pvchart", "digits": 782}),
        ({"k": "pvchart", "digits": 437}, {"k": "pvchart", "digits": 437}),
        ({"k": "pvchart", "digits": 847}, {"k": "pvchart", "digits": 847}),
        ({"k": "pvchart", "digits": 874}, {"k": "pvchart", "digits": 874}),
        ({"k": "pvchart", "digits": 638}, {"k": "pvchart", "digits": 638}),
        ({"k": "pvchart", "digits": 925}, {"k": "pvchart", "digits": 925}),
        ({"k": "barmodel", "mode": "partwhole", "parts": [215, 345], "whole": "?"}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "Mo", "value": 215}, {"label": "Amir", "value": 345}], "diff": 130}),
        ({"k": "column", "op": "+", "a": 247, "b": 516, "mode": "steps"}, {"k": "column", "a": 247, "b": 516, "op": "+"}),
    ],
    "exit": [
        ({"k": "pvchart", "digits": 655}, {"k": "pvchart", "digits": 655}),
        ({"k": "pvchart", "digits": 738}, {"k": "pvchart", "digits": 738}),
    ],
})
