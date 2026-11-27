"""G3 · Add two 4-digit numbers - more than one exchange (support block, G3 W08).
Sources: WRM Y4 Autumn Block 2 (Addition and subtraction) Step 4 teaching slides and its Guide D teaching guide
(Curriculum Hub; site Grade 3 resources, block 2 step 4). Pictures are redrawn (defs/_yb24.py): a Th H T O chart with
labeled place value counters (dashed rings round each 10 that is exchanged) and the column method on a Th H T O grid
with the small exchanged 1s under the next columns. Exchanges in more than one column; a 4-digit and a 3-digit number."""
from lessons import _gd, coins_svg, SBOX
from defs._yb24 import colm, pvc, choices, fr, finish, calc, Wm, wq, PVT, COLT

TF = '<p class="frame"><span class="pick">True</span> <span class="pick">False</span></p>'
C = lambda a, b: COLT(a, b, "+")

L = dict(
    id="G3_Add_two_4digit_numbers_more_than_one_exchange", warm_h=30, check_h=48,
    tools=["column", "pvchart", "pv10", "pv100"],
    grade="Grade 3",
    title="Add two 4-digit numbers - more than one exchange",
    ican="I can add two 4-digit numbers with more than one exchange.",
    ccss="3.NBT.A.2, 4.NBT.B.4",
    wrm="WRM Year 4 · Autumn Block 2 · Step 4",
    warm_domains=["Division facts", "Time", "Fractions", "Addition"],
    prereq=[
        dict(q='How many tens make 1 hundred?' + fr("{S} tens"), a="10", slide="How many tens make 1 hundred?"),
        dict(q='16 tens is 1 hundred and' + fr("{S} tens"), a="6", slide="16 tens is 1 hundred and ___ tens"),
        dict(q=f'<p class="big">2,345 + 1,437</p><p class="big">= {SBOX}</p>', a="3,782", slide="2,345 + 1,437 = ___", calc=False),
    ],
    intro=dict(
        vocab=[("column method", "line up the digits and add each column"), ("exchange", "swap 10 of one place for 1 of the next place"),
               ("digit", "one of 0 to 9 in a number")],
        svg=colm("4803", "1458", "+", ans="6261", carry={1: "1", 2: "1"}),
        rule="Start with the ones. Ask in every column: 10 or more? Exchange. The small 1 can make the next column 10 or more too.",
        stem="I have ___ tens, so I do / do not need to make an exchange.",
    ),
    ido=[
        dict(wide=True, prompt="Work out 4,803 + 1,458. Use the counters.", svg=pvc([(4, 8, 0, 3), (1, 4, 5, 8)], ring=[(1, 3)], cw=128, r=11), work=fr("4,803 + 1,458 = {B}"), a="6,261",
             notes="SAY: 'Ones: 3 + 8 = 11. Exchange 10 ones for 1 ten.' Ring and move. 'Tens: 0 + 5 + 1 = 6. Hundreds: 8 + 4 = 12. Exchange 10 hundreds for 1 thousand.' 'Thousands: 4 + 1 + 1 = 6.' 6,261. Two exchanges."),
        dict(prompt="Work out 2,735 + 316.", svg=colm("2735", " 316", "+"), work="", a="3,051 (exchanges in the ones, tens and hundreds)",
             notes="SAY: 'Line up 316 under the hundreds, tens and ones.' Ones: 5 + 6 = 11: exchange. Tens: 3 + 1 + 1 = 5. Hundreds: 7 + 3 = 10: write 0, exchange. Thousands: 2 + 1 = 3. 3,051."),
        dict(prompt="Work out 3,635 + 4,571. Say the stem for each column.", svg=colm("3635", "4571", "+"), work="", a="8,206 (ones 6, tens 10, hundreds 12)",
             notes="Choral each column: 'I have 6 ones, so I do not need to make an exchange.' 'I have 10 tens, so I do.' 'I have 6 + 5 + 1 = 12 hundreds, so I do.' 'Thousands: 3 + 4 + 1 = 8.' 8,206."),
    ],
    wedo=[
        dict(prompt="Work out 5,530 + 489.", svg=colm("5530", " 489", "+"), work="", a="6,019 (exchanges in the tens and hundreds)",
             notes="Partner A says the stem for each column; partner B writes. Ones 9. Tens 3 + 8 = 11: exchange. Hundreds 5 + 4 + 1 = 10: exchange. Thousands 5 + 1 = 6. 6,019."),
        dict(prompt="Work out 2,605 + 3,837.", svg=colm("2605", "3837", "+"), work="", a="6,442 (exchanges in the ones and hundreds)",
             notes="Ones 5 + 7 = 12: exchange. Tens 0 + 3 + 1 = 4. Hundreds 6 + 8 = 14: exchange. Thousands 2 + 3 + 1 = 6. 6,442."),
        dict(prompt="Alex says 4,567 + 2,345 has only one exchange. True or false?", svg=colm("4567", "2345", "+"), work=TF, a="False: 2 exchanges (ones 12, tens 11). 6,912",
             notes="ASK: 'Ones: 7 + 5 = 12: exchange. Tens: 6 + 4 = 10, plus the small 1 is 11: exchange again.' SAY: 'The small 1 made a new exchange.' 6,912."),
        dict(prompt="A farm has 3,768 chickens and 1,456 ducks. How many birds are there altogether?", svg="", work=fr("3,768 + 1,456 = {B} birds"), a="5,224 birds", calc=False,
             notes="ASK: 'Altogether: add.' Ones 14, tens 6 + 5 + 1 = 12, hundreds 7 + 4 + 1 = 12, thousands 3 + 1 + 1 = 5. Three exchanges: 5,224."),
    ],
    youdo=[
        dict(stars=1, prompt="Complete the column addition.", svg=colm("2457", "3365", "+"), work="", a="5,822"),
        dict(stars=1, prompt="Complete the column addition.", svg=colm("4679", "1248", "+"), work="", a="5,927"),
        dict(stars=1, prompt="Work out.", work='<p class="big">3,586 + 2,745 =</p>', a="6,331", calc=True),
        dict(stars=2, prompt="Work out.", work='<p class="big">6,958 + 2,047 =</p>', a="9,005", calc=True),
        dict(stars=2, prompt="Which sum has 3 exchanges? Circle one.", svg="", work=choices(["1,234 + 2,345", "2,678 + 1,456", "3,105 + 2,204", "4,560 + 1,320"]), a="2,678 + 1,456 = 4,134"),
        dict(stars=2, prompt="True or false? Circle one.", work='<p class="big">5,476 + 2,659 = 8,135</p>' + TF, a="True"),
        dict(stars=3, prompt="A library has 2,785 books. It buys 1,346 books in May. It buys 1,268 books in June. How many books does it have now?", svg="", work=True,
             a="2,785 + 1,346 = 4,131. 4,131 + 1,268 = 5,399 books"),
        dict(stars=3, prompt="Find the missing digit.", svg=colm("4?78", "1546", "+", ans="6324"), work="", a="7 (4,778 + 1,546 = 6,324)"),
    ],
    exit=[
        dict(wide=True, prompt="Work out.", work='<p class="big">3,857 + 2,465 =</p>', a="6,322", calc=True),
        dict(wide=True, prompt="How many exchanges are in 2,694 + 3,528? Circle one.", svg="", work=choices(["1", "2", "3"]), a="3 (ones 12, tens 12, hundreds 12). 6,222"),
    ],
)

L["warm4"] = [
    calc("42 ÷ 6 =", "7", "Division facts", "fluency"),
    Wm(wq("How many minutes are in 1 hour?", None, "{B} minutes"), "60", "How many minutes are in 1 hour?", "Time", "last term"),
    Wm("Circle the greater fraction." + choices(["2/9", "2/5"]), "2/5", "Which is greater, 2/9 or 2/5?", "Fractions", "last week"),
    calc("2,151 + 3,426 =", "5,577", "Addition", "last month"),
]
L["student_intro"] = "In this lesson we will add two 4-digit numbers with more than one exchange. We ask in every column: is it 10 or more?"

# ---------- Guide D (Y4 Aut B2 Step 4), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y4 · Autumn · Block 2 · Step 4 · Add two 4-digit numbers - more than one exchange"
L["guide_url"] = "https://drive.google.com/file/d/1Cot0bFvZ8A0l9pJyFHf30icMbbvNG4fp/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>A full column of 10 is exchanged for 1 in the next column, and this can happen more than once in one addition: “I have ___ ones, so I do / do not need to make an exchange.”</p>
<div class="dnm"><b>Do not miss:</b> ask the exchange question in EVERY column. A small 1 can turn 9 into 10 and make a new exchange.</div>
<h4>Key model</h4><p>Place value counters on a Th H T O chart beside the column method, then the column method alone.</p>
<h4>Avoid</h4><p>Starting from the thousands. Writing the small 1 under the wrong column.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: division facts (fluency), time (last term), fractions (last week), addition (last month).</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>10 tens = 1 hundred.</li><li>16 tens = 1 hundred 6 tens.</li><li>Add with one exchange: 2,345 + 1,437 = 3,782.</li></ul>
<div class="dnm"><b>Gate:</b> if “10 of these is 1 of those” is shaky, the exchange will not make sense. Rebuild 10 tens = 1 hundred with counters first.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>column method</b> = line up the digits and add each column</li><li><b>exchange</b> = swap 10 of one place for 1 of the next place</li><li><b>digit</b> = one of 0 to 9 in a number</li></ul>
<h4>Teacher words</h4><ul><li>“Which column do we start with?”</li><li>“Enough for an exchange?” (ask at the ones, tens, hundreds and thousands)</li><li>“Did the small 1 make 10?”</li></ul>
<h4>Routine</h4><p>Line up, start with the ones, ask in every column, exchange, add the small 1, read the answer back.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>4,803 + 1,458 with counters: exchanges in the ones and the hundreds.</li><li>2,735 + 316: a 3-digit number lined up, 3 exchanges.</li><li>3,635 + 4,571: say the stem for each column.</li></ol>
<h4>Watch for</h4><ul><li><b>Missing a later exchange (5 + 4 + 1 = 10):</b> “Add the small 1 first. Is it 10?”</li><li><b>316 lined up from the left:</b> “Ones under ones.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A says the stem for each column, partner B writes; swap.</p>
<h4>Watch for</h4><ul><li><b>Agreeing with Alex:</b> “Add the small 1. Is the tens column 10 or more now?”</li><li><b>Writing 12 in a column:</b> “A column holds one digit.”</li></ul>
<h4>If stuck</h4><p>Go back to the counters on the chart for one column at a time.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Counters and a Th H T O chart on the tables. Plain calculations and the library problem have grid paper.</p>
<h4>Skip if overloaded</h4><p>Protect: columns, an exchange in every column that needs one. Leave the library problem and the missing digit (★★★) until two exchanges are secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>3,857 + 2,465 = 6,322. Shows: 3 exchanges in a row.</li><li>3 exchanges. Shows: asks in every column.</li></ul>
<h4>Show call</h4><p>“Teddy says 5 + 4 never needs an exchange. Is Teddy right?” (No: 5 + 4 + 1 = 10.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: the 4 warm-up boxes and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“I have ___ tens, so I do / do not need to make an exchange.” “The small 1 made 10.”</p><h4>Support</h4><p>Place value counters and a Th H T O chart.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier, 3 and 4 harder.",
    ell="Read each box aloud once. Point to the key word.", tier2="Multiplication chart, a clock, fraction strips, a place value chart.",
    watch="Students who stop at box 1. Response: “Do box 2 next. Then try box 3.”")
L["learn_guide"] = _gd(intro="In this part we learn 3 words: column method, exchange, digit.",
    point="Each place holds only one digit, so every column that reaches 10 or more is exchanged, and an exchanged 1 can fill the next column too.",
    ell="Gesture “exchange”: 10 fingers become 1 finger moved left. Students copy and say it.",
    student="“I have 12 hundreds, so I do need to make an exchange.” Choral, partner, alone.",
    tier2="Counters on a Th H T O chart: make each exchange before writing.")

for p, g in zip(L["prereq"], [
    _gd(intro="In this problem we find how many tens make a hundred.", steps=["Count in tens: 10, 20 ... 100.", "That is 10 tens.", "Write 10."], tools=[{"k": "pvchart", "cols": ["H", "T", "O"], "digits": 100}],
        point="Ten of one place is 1 of the next place.", ell="Frame: “10 tens is 1 hundred.”", tier2="10 ten counters: swap for 1 hundred.",
        watch="Writing 1. Response: “Count the tens to 100.”", stuck="Gate: if not secure, rebuild it with counters before the lesson."),
    _gd(intro="In this problem we exchange 16 tens.", steps=["10 of the tens make 1 hundred.", "6 tens are left.", "Write 6."], tools=[{"k": "pvchart", "cols": ["H", "T", "O"], "digits": 160}],
        point="16 tens and 1 hundred 6 tens are the same amount.", ell="Frame: “16 tens is ___ hundred and ___ tens.”", tier2="16 ten counters: ring 10.",
        watch="Writing 16. Response: “10 tens went into the hundred. How many are left?”"),
    _gd(intro="In this problem we add with one exchange.", steps=["Ones: 5 + 7 = 12: exchange.", "Tens: 4 + 3 + 1 = 8.", "Hundreds 7, thousands 3.", "Write 3,782."], tools=[C(2345, 1437)],
        point="Last lesson: one exchange.", ell="Frame: “I have 12 ones, so I exchange.”", tier2="Counters on the chart.",
        watch="3,772 (forgot the small 1). Response: “Add the exchanged ten.”"),
]): p["guide"] = g

for p, g in zip(L["ido"], [
    _gd(intro="In this problem we add 4,803 and 1,458 with counters.", steps=["Ones: 3 + 8 = 11: exchange 10 ones.", "Tens: 0 + 5 + 1 = 6.", "Hundreds: 8 + 4 = 12: exchange 10 hundreds.", "Thousands: 4 + 1 + 1 = 6. Write 6,261."],
        tools=[C(4803, 1458), PVT(4803)], point="Each exchange keeps the value: 10 ones is 1 ten and 10 hundreds is 1 thousand.", say="“Enough for an exchange?” in every column.",
        student="“I have 12 hundreds, so I do need to make an exchange.”", ell="Point to each column as you say its name.", tier2="Students build both numbers and do both swaps.",
        watch="Only one exchange made. Response: “Ask in every column.”"),
    _gd(intro="In this problem we add a 3-digit number.", steps=["Line up 316 under the H T O.", "Ones 11: exchange. Tens 3 + 1 + 1 = 5.", "Hundreds 7 + 3 = 10: write 0, exchange.", "Thousands 2 + 1 = 3. Write 3,051."], tools=[C(2735, 316)],
        point="A 3-digit number has no thousands, so it lines up from the ones.", say="“Ones under ones.”", student="“10 hundreds is 1 thousand.”",
        ell="Frame: “I put 3 in the hundreds because it is worth 300.”", tier2="Shade the thousands column: nothing to add.",
        watch="Lining up 316 under the Th H T. Response: “Where do the ones go?”"),
    _gd(intro="In this problem we say the stem in every column.", steps=["Ones: 6: no exchange.", "Tens: 3 + 7 = 10: exchange.", "Hundreds: 6 + 5 + 1 = 12: exchange.", "Thousands: 3 + 4 + 1 = 8. Write 8,206."], tools=[C(3635, 4571)],
        point="Saying the stem every time stops a missed exchange.", say="“I have ___, so I do / do not need to make an exchange.”",
        student="“I have 6 ones, so I do not need to make an exchange.”", ell="Choral for each column, then partners.", tier2="Cover all but one column.",
        watch="8,106 (forgot a small 1). Response: “Which columns made 10 or more?”"),
]): p["guide"] = g

for p, g in zip(L["wedo"], [
    _gd(intro="In this problem we add 5,530 and 489.", steps=["Line up 489 under the H T O.", "Ones 9. Tens 3 + 8 = 11: exchange.", "Hundreds 5 + 4 + 1 = 10: exchange.", "Thousands 5 + 1 = 6. Write 6,019."], tools=[C(5530, 489)],
        point="The small 1 can make 10: 5 + 4 + 1 = 10.", student="“I have 10 hundreds, so I do need to make an exchange.”",
        ell="Partners say the stem together.", tier2="Counters for the hundreds.", watch="6,919. Response: “5 + 4 + 1: is it 10?”"),
    _gd(intro="In this problem we add 2,605 and 3,837.", steps=["Ones 12: exchange.", "Tens 0 + 3 + 1 = 4.", "Hundreds 6 + 8 = 14: exchange.", "Thousands 2 + 3 + 1 = 6. Write 6,442."], tools=[C(2605, 3837)],
        point="Exchanges do not have to be next to each other.", student="“I have 14 hundreds, so I exchange.”",
        ell="Frame: “I have ___, so I ___.”", tier2="Counters on the chart.", watch="Writing 14 in the hundreds. Response: “A column holds one digit.”"),
    _gd(intro="In this problem we check Alex's idea.", steps=["Ones: 7 + 5 = 12: exchange.", "Tens: 6 + 4 + 1 = 11: exchange.", "2 exchanges: circle False.", "The answer is 6,912."], tools=[C(4567, 2345)],
        point="Alex forgot the small 1: 6 + 4 is 10 on its own, and the small 1 makes 11.", student="“False. The tens make 11, so there is a second exchange.”",
        ell="Pre-teach “true” and “false” with a thumbs up and down.", tier2="Counters for the ones and tens.", watch="Agreeing with Alex. Response: “Is the tens column 10 or more?”"),
    _gd(intro="In this problem we add chickens and ducks.", steps=["Altogether: add.", "Ones 14, tens 12, hundreds 12.", "Thousands 3 + 1 + 1 = 5.", "Write 5,224 birds."], tools=[C(3768, 1456)],
        point="Altogether means add the parts.", student="“There are 5,224 birds.”",
        ell="Pre-teach chickens, ducks, birds with pictures.", tier2="Bar model: 3,768 and 1,456.", watch="5,114 (missed exchanges). Response: “Say the stem in every column.”"),
]): p["guide"] = g

for p, g in zip(L["youdo"], [
    _gd(intro="In this problem we add 2,457 and 3,365.", tools=[C(2457, 3365)], point="Two exchanges: the ones and the tens.",
        steps="1. Ones: 7 + 5 = 12: exchange. 2. Tens: 5 + 6 + 1 = 12: exchange. 3. Hundreds: 4 + 3 + 1 = 8. 4. Thousands: 5. 5. 5,822.",
        tell="“Ask in every column: 10 or more?”", ell="Frame: “I have ___, so I ___.”", tier2="Counters on the chart.",
        watch="5,722. Response: “Did you add the small 1 in the hundreds?”"),
    _gd(intro="In this problem we add 4,679 and 1,248.", tools=[C(4679, 1248)], point="Two exchanges next to each other.",
        steps="1. Ones: 9 + 8 = 17: exchange. 2. Tens: 7 + 4 + 1 = 12: exchange. 3. Hundreds: 6 + 2 + 1 = 9. 4. Thousands: 5. 5. 5,927.",
        tell="“Write the small 1 under the next column.”", ell="Frame: “I have 17 ones, so I exchange.”", tier2="Counters on the chart.",
        watch="Writing 17 in the ones. Response: “One digit per column.”"),
    _gd(intro="In this problem we add on grid paper.", tools=[C(3586, 2745)], point="Line up on the grid, then exchange in every column that needs it.",
        steps="1. Write 3,586 and 2,745 in columns. 2. Ones 11, tens 13, hundreds 13: exchange each. 3. Thousands: 3 + 2 + 1 = 6. 4. 6,331.",
        tell="“One digit in each square.”", ell="Frame: “I line up the ones.”", tier2="Write Th H T O above the grid columns.",
        watch="Digits not lined up. Response: “Ones under ones.”"),
    _gd(intro="In this problem the answer has zeros.", tools=[C(6958, 2047)], point="Exchanges can leave 0 in a column: write the 0.",
        steps="1. Ones: 8 + 7 = 15: write 5, exchange. 2. Tens: 5 + 4 + 1 = 10: write 0, exchange. 3. Hundreds: 9 + 0 + 1 = 10: write 0, exchange. 4. Thousands: 6 + 2 + 1 = 9. 5. 9,005.",
        tell="“A 0 is a digit. Write it.”", ell="Frame: “I have 10 tens, so I write 0 and exchange.”", tier2="Counters for the tens and hundreds.",
        watch="Writing 95. Response: “What goes in the tens column?”"),
    _gd(intro="In this problem we choose the sum with 3 exchanges.", tools=[C(2678, 1456)], point="Check each column of each sum; count the exchanges.",
        steps="1. Try 2,678 + 1,456. 2. Ones 14, tens 7 + 5 + 1 = 13, hundreds 6 + 4 + 1 = 11. 3. That is 3 exchanges. 4. Circle it.",
        tell="“Check the columns. You can stop when you find 3.”", ell="Frame: “This sum has ___ exchanges.”", tier2="Point to each column with a finger.",
        watch="Circling 1,234 + 2,345. Response: “Which columns make 10 or more?”"),
    _gd(intro="In this problem we check if a sum is true.", tools=[C(5476, 2659)], point="Work it out, then compare.",
        steps="1. Ones: 6 + 9 = 15: exchange. 2. Tens: 7 + 5 + 1 = 13: exchange. 3. Hundreds: 4 + 6 + 1 = 11: exchange. 4. Thousands: 8. 5. 8,135: True.",
        tell="“Work it out first. Then circle.”", ell="Pre-teach “true” and “false” with a thumbs up and down.", tier2="Column grid on the desk.",
        watch="Circling False without working. Response: “Work it out first.”"),
    _gd(intro="In this problem a library buys books in May and June.", tools=[C(2785, 1346), C(4131, 1268)],
        point="Two steps: add May's books, then add June's books to that total.",
        steps="1. 2,785 + 1,346 = 4,131. 2. 4,131 + 1,268. 3. Ones 9, tens 9, hundreds 1 + 2 = 3, thousands 5. 4. 5,399 books.",
        tell="“Use the grid paper. 2 steps: May, then June.”",
        ell="Pre-teach “library” and “buys”. Frame: “After May there are ___. After June there are ___.”", tier2="A bar: 2,785, then add 1,346, then 1,268.",
        watch="Stopping at 4,131. Response: “What happened in June?”", reveals="A multi-step problem. Skip if overloaded."),
    _gd(intro="In this problem a digit is missing.", tools=[C(4778, 1546)], point="Work from the ones to know which exchanges happened.",
        steps="1. Ones: 8 + 6 = 14: exchange. 2. Tens: 7 + 4 + 1 = 12: exchange. 3. Hundreds: ? + 5 + 1 = 13. 4. ? is 7.",
        tell="“Start with the ones.”", ell="Frame: “The missing digit is ___ because ___.”", tier2="Try digits with counters.",
        watch="Writing 8. Response: “Did you add the small 1?”", reveals="Reasons backward with two exchanges. Skip if overloaded."),
]): p["guide"] = g

for p, g in zip(L["exit"], [
    _gd(intro="In this problem we add with 3 exchanges.", steps=["Ones 12, tens 12, hundreds 13.", "Thousands 3 + 2 + 1 = 6.", "Write 6,322."], tools=[C(3857, 2465)],
        point="Several exchanges.", ell="Read the task aloud once.", tier2="Chart on the desk; no adult prompting.",
        watch="Missed small 1s. Note it for tomorrow.", reveals="Exchanges in every column that needs it."),
    _gd(intro="In this problem we count the exchanges.", steps=["Ones 12: 1.", "Tens 9 + 2 + 1 = 12: 2.", "Hundreds 6 + 5 + 1 = 12: 3. Circle 3."], tools=[C(2694, 3528)],
        point="Ask in every column.", ell="Read the task aloud once.", tier2="No adult prompting.",
        watch="Circling 2 (missed 9 + 2 + 1). Note who for tomorrow.", reveals="Sees that a small 1 can make a new exchange."),
]): p["guide"] = g
finish(L)

# ---------- 27 Nov gap fix: warm-up box notes, a support card on every problem (defs/_g3gap.py)
from defs._g3gap import done, S, W, wdiv, wadd, addcol, PV, COL, FB, CLK  # noqa: E402

done(L, warm=[
    wdiv(42, 6),
    W("In this box we name the minutes in 1 hour.", ["The minute hand goes all the way round once.", "Count in 5s on each number: 5, 10 … 60.", "1 hour = 60 minutes."],
      "1 hour is 60 minutes: one full turn of the minute hand.", "Frame: “1 hour is ___ minutes.”", "Count in 5s round a real clock with a finger.",
      "Writing 100 or 12. Response: “Count the minutes round the clock in 5s.”", [CLK("3:00", "4:00")],
      S(["Turn the minute hand of a real clock once round.", "Count in 5s on each number: 60."], ["Draw a clock face. Write 5, 10, 15 … by each number.", "The last one is 60."],
        "“One full turn of the minute hand is 1 hour: 60 minutes.”", [CLK("3:00", "4:00")])),
    W("In this box we compare 2 ninths and 2 fifths.", ["Both have 2 parts.", "Fifths are bigger parts than ninths.", "2 fifths is greater."],
      "Same numerator: fewer equal parts in the whole means bigger parts.", "Frame: “2 fifths is greater than 2 ninths.”", "Fold 2 strips: one in 5 parts, one in 9 parts. Shade 2 of each.",
      "Circling 2 ninths because 9 is bigger. Response: “More parts means smaller parts. Shade both.”", [FB(9, 2), FB(5, 2)],
      S(["Fold one paper strip into 5 parts and one into 9 parts.", "Shade 2 parts of each. Lay them side by side."], ["Draw 2 bars the same length: 9 parts and 5 parts.", "Shade 2 parts of each. Which is longer?"],
        "“Fifths are bigger than ninths, so 2 fifths is more.”", [FB(9, 2), FB(5, 2)])),
    wadd(2151, 3426),
], sup={
    "prereq": [
        S(["Line up 10 ten rods.", "Lay a hundred flat on top: the same size."], ["Draw 10 tens on a place value chart.", "Ring them: 1 hundred."], "“10 tens make 1 hundred.”", [PV(100, ["H", "T", "O"])]),
        S(["Count out 16 ten rods.", "Swap 10 of them for 1 hundred flat.", "1 hundred and 6 tens are left."], ["Draw 16 dots in the tens column.", "Ring 10 dots. Draw 1 dot in the hundreds."],
          "“10 tens make 1 hundred. 6 tens are left.”", [PV(160, ["H", "T", "O"])]),
        addcol(2345, 1437),
    ],
    "ido": [addcol(4803, 1458), addcol(2735, 316), addcol(3635, 4571)],
    "wedo": [addcol(5530, 489), addcol(2605, 3837), addcol(4567, 2345), addcol(3768, 1456, "birds")],
    "youdo": [
        addcol(2457, 3365), addcol(4679, 1248), addcol(3586, 2745), addcol(6958, 2047), addcol(2678, 1456),
        addcol(5476, 2659),
        S(["Build 2,785 books with place value counters. Add 1,346 for May: 4,131.", "Add 1,268 for June. Exchange where a column makes 10 or more.", "Read the total: 5,399 books."],
          ["Draw a bar: 2,785, then 1,346, then 1,268.", "Add the first 2 parts, then the last part."], "“Add May first. Then add June.”",
          [COL("+", 2785, 1346), COL("+", 4131, 1268)]),
        S(["Build 1,546 with counters. Build 4 thousands, 7 tens and 8 ones.", "Add hundreds counters 1 at a time until the total is 6,324."],
          ["Draw the column sum. Fill the ones and tens first.", "Tens: 7 + 4 + 1 = 12, so 1 hundred is exchanged.", "Hundreds: ? + 5 + 1 must end in 3."],
          "“Work from the ones. Remember the exchange.”", [COL("+", 4778, 1546)]),
    ],
    "exit": [addcol(3857, 2465), addcol(2694, 3528)],
})

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 3 CCSS: Adding 4-digit numbers is Grade 4 (4.NBT.B.4)."
