"""G3 · Add two 3-digit numbers - more than one exchange (support block, G3 W08).
Restored and adapted (27 Nov, Tim: "as long as it does not add to our CCSS gaps"): the White Rose step adds 4-digit
numbers (Grade 4, 4.NBT.B.4); every problem now adds 3-digit numbers (and a 2-digit number) within 1,000 (3.NBT.A.2),
exchanges in the ones and the tens, an H T O chart and column method (defs/_g3_3dig.py). Title "4-digit" -> "3-digit"
(slug kept).
Sources: WRM Y4 Autumn Block 2 (Addition and subtraction) Step 4 teaching slides and its Guide D teaching guide
(Curriculum Hub; site Grade 3 resources, block 2 step 4). Pictures are redrawn (defs/_yb24.py): an H T O chart with
labeled place value counters (dashed rings around each 10 that is exchanged) and the column method on an H T O grid
with the small exchanged 1s under the next columns. Exchanges in more than one column; a 3-digit and a 2-digit number."""
from lessons import _gd, coins_svg, SBOX
from defs._yb24 import colm, pvc, choices, fr, finish, calc, Wm, wq, PVT, COLT
from defs._g3_3dig import colm, pvc, PVT, hto  # noqa: F811 (3-digit: H T O)

TF = '<p class="frame"><span class="pick">True</span> <span class="pick">False</span></p>'
C = lambda a, b: COLT(a, b, "+")

L = dict(
    id="G3_Add_two_4digit_numbers_more_than_one_exchange", slug="g3-add-two-4-digit-numbers-more-than-one-exchange", warm_h=30, check_h=48,
    tools=["column", "pvchart", "pv10", "pv100"],
    grade="Grade 3",
    title="Add two 3-digit numbers - more than one exchange",
    ican="I can add two 3-digit numbers with more than one exchange.",
    ccss="3.NBT.A.2",
    wrm="WRM Year 4 · Autumn Block 2 · Step 4",
    warm_domains=["Division facts", "Time", "Fractions", "Addition"],
    prereq=[
        dict(q='How many tens make 1 hundred?' + fr("{S} tens"), a="10", slide="How many tens make 1 hundred?"),
        dict(q='16 tens is 1 hundred and' + fr("{S} tens"), a="6", slide="16 tens is 1 hundred and ___ tens"),
        dict(q=f'<p class="big">345 + 437</p><p class="big">= {SBOX}</p>', a="782", slide="345 + 437 = ___", calc=False),
    ],
    intro=dict(
        vocab=[("column method", "line up the digits and add each column"), ("exchange", "swap 10 of one place for 1 of the next place"),
               ("digit", "one of 0 to 9 in a number")],
        svg=colm("348", "275", "+", ans="623", carry={1: "1", 2: "1"}),
        rule="Start with the ones. Ask in every column: 10 or more? Exchange. The small 1 can make the next column 10 or more too.",
        stem="I have ___ tens, so I do / do not need to make an exchange.",
    ),
    ido=[
        dict(wide=True, prompt="Work out 348 + 275. Use the counters.", svg=pvc([(3, 4, 8), (2, 7, 5)], ring=[(1, 2), (1, 3)], cw=128, r=11), work=fr("348 + 275 = {B}"), a="623",
             notes="SAY: 'Ones: 8 + 5 = 13. Exchange 10 ones for 1 ten.' Ring and move. 'Tens: 4 + 7 + 1 = 12. Exchange 10 tens for 1 hundred.' 'Hundreds: 3 + 2 + 1 = 6.' 623. Two exchanges."),
        dict(prompt="Work out 735 + 86.", svg=colm("735", " 86", "+"), work="", a="821 (exchanges in the ones and tens)",
             notes="SAY: 'Line up 86 under the tens and ones.' Ones: 5 + 6 = 11: exchange. Tens: 3 + 8 + 1 = 12: exchange. Hundreds: 7 + 1 = 8. 821."),
        dict(prompt="Work out 357 + 465. Say the stem for each column.", svg=colm("357", "465", "+"), work="", a="822 (ones 12, tens 12, hundreds 8)",
             notes="Choral each column: 'I have 12 ones, so I do need to make an exchange.' 'I have 5 + 6 + 1 = 12 tens, so I do.' 'I have 3 + 4 + 1 = 8 hundreds, so I do not.' 822."),
    ],
    wedo=[
        dict(prompt="Work out 345 + 57.", svg=colm("345", " 57", "+"), work="", a="402 (exchanges in the ones and tens)",
             notes="Partner A says the stem for each column; partner B writes. Ones 5 + 7 = 12: exchange. Tens 4 + 5 + 1 = 10: exchange. Hundreds 3 + 1 = 4. 402."),
        dict(prompt="Work out 248 + 376.", svg=colm("248", "376", "+"), work="", a="624 (exchanges in the ones and tens)",
             notes="Ones 8 + 6 = 14: exchange. Tens 4 + 7 + 1 = 12: exchange. Hundreds 2 + 3 + 1 = 6. 624."),
        dict(prompt="Ahmed says 567 + 345 has only one exchange. True or false?", svg=colm("567", "345", "+"), work=TF, a="False: 2 exchanges (ones 12, tens 11). 912",
             notes="ASK: 'Ones: 7 + 5 = 12: exchange. Tens: 6 + 4 = 10, plus the small 1 is 11: exchange again.' SAY: 'The small 1 made a new exchange.' 912."),
        dict(prompt="A farm has 368 chickens and 456 ducks. How many birds are there altogether?", svg="", work=fr("368 + 456 = {B} birds"), a="824 birds", calc=False,
             notes="ASK: 'Put together: add.' Ones 14, tens 6 + 5 + 1 = 12, hundreds 3 + 4 + 1 = 8. Two exchanges: 824."),
    ],
    youdo=[
        dict(stars=1, prompt="Complete the column addition.", svg=colm("457", "365", "+"), work="", a="822"),
        dict(stars=1, prompt="Complete the column addition.", svg=colm("679", "248", "+"), work="", a="927"),
        dict(stars=1, prompt="Work out.", work='<p class="big">586 + 245 =</p>', a="831", calc=True),
        dict(stars=2, prompt="Work out.", work='<p class="big">658 + 247 =</p>', a="905", calc=True),
        dict(stars=2, prompt="Which sum has 2 exchanges? Circle one.", svg="", work=choices(["234 + 345", "278 + 456", "105 + 204", "560 + 320"]), a="278 + 456 = 734"),
        dict(stars=2, prompt="True or false? Circle one.", work='<p class="big">476 + 259 = 735</p>' + TF, a="True"),
        dict(stars=3, prompt="A library has 285 books. It buys 346 books in May. It buys 268 books in June. How many books does it have now?", svg="", work=True,
             a="285 + 346 = 631. 631 + 268 = 899 books"),
        dict(stars=3, prompt="Find the missing digit.", svg=colm("?78", "146", "+", ans="324"), work="", a="1 (178 + 146 = 324)"),
    ],
    exit=[
        dict(wide=True, prompt="Work out.", work='<p class="big">268 + 457 =</p>', a="725", calc=True),
        dict(wide=True, prompt="How many exchanges are in 294 + 528? Circle one.", svg="", work=choices(["0", "1", "2"]), a="2 (ones 12, tens 12). 822"),
    ],
)

L["warm4"] = [
    calc("42 ÷ 6 =", "7", "Division facts", "fluency"),
    Wm(wq("How many minutes are in 1 hour?", None, "{B} minutes"), "60", "How many minutes are in 1 hour?", "Time", "last term"),
    Wm("Circle the greater fraction." + choices(["2/9", "2/5"]), "2/5", "Which is greater, 2/9 or 2/5?", "Fractions", "last week"),
    calc("151 + 426 =", "577", "Addition", "last month"),
]
L["student_intro"] = "In this lesson we will add two 3-digit numbers with more than one exchange. We ask in every column: is it 10 or more?"

# ---------- Guide D (Y4 Aut B2 Step 4), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y4 · Autumn · Block 2 · Step 4 · Add two 4-digit numbers - more than one exchange"
L["guide_url"] = "https://drive.google.com/file/d/1Cot0bFvZ8A0l9pJyFHf30icMbbvNG4fp/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>A full column of 10 is exchanged for 1 in the next column, and this can happen more than once in one addition: “I have ___ ones, so I do / do not need to make an exchange.”</p>
<div class="dnm"><b>Do not miss:</b> ask the exchange question in EVERY column. A small 1 can turn 9 into 10 and make a new exchange.</div>
<h4>Key model</h4><p>Place value counters on a Th H T O chart beside the column method, then the column method alone.</p>
<h4>Avoid</h4><p>4-digit numbers (Grade 4) and totals over 1,000. Starting from the hundreds. Writing the small 1 under the wrong column.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: division facts (fluency), time (last term), fractions (last week), addition (last month).</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>10 tens = 1 hundred.</li><li>16 tens = 1 hundred 6 tens.</li><li>Add with one exchange: 345 + 437 = 782.</li></ul>
<div class="dnm"><b>Gate:</b> if “10 of these is 1 of those” is shaky, the exchange will not make sense. Rebuild 10 tens = 1 hundred with counters first.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>column method</b> = line up the digits and add each column</li><li><b>exchange</b> = swap 10 of one place for 1 of the next place</li><li><b>digit</b> = one of 0 to 9 in a number</li></ul>
<h4>Teacher words</h4><ul><li>“Which column do we start with?”</li><li>“Enough for an exchange?” (ask at the ones, tens and hundreds)</li><li>“Did the small 1 make 10?”</li></ul>
<h4>Routine</h4><p>Line up, start with the ones, ask in every column, exchange, add the small 1, read the answer back.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>348 + 275 with counters: exchanges in the ones and the tens.</li><li>735 + 86: a 2-digit number lined up, 2 exchanges.</li><li>357 + 465: say the stem for each column.</li></ol>
<h4>Watch for</h4><ul><li><b>Missing a later exchange (4 + 5 + 1 = 10):</b> “Add the small 1 first. Is it 10?”</li><li><b>86 lined up from the left:</b> “Ones under ones.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A says the stem for each column, partner B writes; swap.</p>
<h4>Watch for</h4><ul><li><b>Agreeing with Ahmed:</b> “Add the small 1. Is the tens column 10 or more now?”</li><li><b>Writing 12 in a column:</b> “A column holds one digit.”</li></ul>
<h4>If stuck</h4><p>Go back to the counters on the chart for one column at a time.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Counters and a Th H T O chart on the tables. Plain calculations and the library problem have grid paper.</p>
<h4>Skip if overloaded</h4><p>Protect: columns, an exchange in every column that needs one. Leave the library problem and the missing digit (★★★) until two exchanges are secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>268 + 457 = 725. Shows: 2 exchanges in a row.</li><li>2 exchanges. Shows: asks in every column.</li></ul>
<h4>Show call</h4><p>“Talal says 5 + 4 never needs an exchange. Is Talal right?” (No: 5 + 4 + 1 = 10.)</p>""",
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
    student="“I have 12 tens, so I do need to make an exchange.” Choral, partner, alone.",
    tier2="Counters on a Th H T O chart: make each exchange before writing.")

for p, g in zip(L["prereq"], [
    _gd(intro="In this problem we find how many tens make a hundred.", steps=["Count in tens: 10, 20 ... 100.", "That is 10 tens.", "Write 10."], tools=[{"k": "pvchart", "cols": ["H", "T", "O"], "digits": 100}],
        point="Ten of one place is 1 of the next place.", ell="Frame: “10 tens is 1 hundred.”", tier2="10 ten counters: swap for 1 hundred.",
        watch="Writing 1. Response: “Count the tens to 100.”", stuck="Gate: if not secure, rebuild it with counters before the lesson."),
    _gd(intro="In this problem we exchange 16 tens.", steps=["10 of the tens make 1 hundred.", "6 tens are left.", "Write 6."], tools=[{"k": "pvchart", "cols": ["H", "T", "O"], "digits": 160}],
        point="16 tens and 1 hundred 6 tens are the same amount.", ell="Frame: “16 tens is ___ hundred and ___ tens.”", tier2="16 ten counters: ring 10.",
        watch="Writing 16. Response: “10 tens went into the hundred. How many are left?”"),
    _gd(intro="In this problem we add with one exchange.", steps=["Ones: 5 + 7 = 12: exchange.", "Tens: 4 + 3 + 1 = 8.", "Hundreds: 3 + 4 = 7.", "Write 782."], tools=[C(345, 437)],
        point="Last lesson: one exchange.", ell="Frame: “I have 12 ones, so I exchange.”", tier2="Counters on the chart.",
        watch="772 (forgot the small 1). Response: “Add the exchanged ten.”"),
]): p["guide"] = g

for p, g in zip(L["ido"], [
    _gd(intro="In this problem we add 348 and 275 with counters.", steps=["Ones: 8 + 5 = 13: exchange 10 ones.", "Tens: 4 + 7 + 1 = 12: exchange 10 tens.", "Hundreds: 3 + 2 + 1 = 6.", "Write 623."],
        tools=[C(348, 275), PVT(348)], point="Each exchange keeps the value: 10 ones is 1 ten and 10 tens is 1 hundred.", say="“Enough for an exchange?” in every column.",
        student="“I have 12 tens, so I do need to make an exchange.”", ell="Point to each column as you say its name.", tier2="Students build both numbers and do both swaps.",
        watch="Only one exchange made. Response: “Ask in every column.”"),
    _gd(intro="In this problem we add a 2-digit number.", steps=["Line up 86 under the T O.", "Ones 11: exchange.", "Tens 3 + 8 + 1 = 12: exchange.", "Hundreds 7 + 1 = 8. Write 821."], tools=[C(735, 86)],
        point="A 2-digit number has no hundreds, so it lines up from the ones.", say="“Ones under ones.”", student="“12 tens is 1 hundred and 2 tens.”",
        ell="Frame: “I put 8 in the tens because it is worth 80.”", tier2="Shade the hundreds column of 86: nothing to add.",
        watch="Lining up 86 under the H T. Response: “Where do the ones go?”"),
    _gd(intro="In this problem we say the stem in every column.", steps=["Ones: 7 + 5 = 12: exchange.", "Tens: 5 + 6 + 1 = 12: exchange.", "Hundreds: 3 + 4 + 1 = 8: no exchange.", "Write 822."], tools=[C(357, 465)],
        point="Saying the stem every time stops a missed exchange.", say="“I have ___, so I do / do not need to make an exchange.”",
        student="“I have 8 hundreds, so I do not need to make an exchange.”", ell="Choral for each column, then partners.", tier2="Cover all but one column.",
        watch="812 (forgot a small 1). Response: “Which columns made 10 or more?”"),
]): p["guide"] = g

for p, g in zip(L["wedo"], [
    _gd(intro="In this problem we add 345 and 57.", steps=["Line up 57 under the T O.", "Ones 5 + 7 = 12: exchange.", "Tens 4 + 5 + 1 = 10: write 0, exchange.", "Hundreds 3 + 1 = 4. Write 402."], tools=[C(345, 57)],
        point="The small 1 can make 10: 4 + 5 + 1 = 10.", student="“I have 10 tens, so I do need to make an exchange.”",
        ell="Partners say the stem together.", tier2="Counters for the tens.", watch="392. Response: “4 + 5 + 1: is it 10?”"),
    _gd(intro="In this problem we add 248 and 376.", steps=["Ones 8 + 6 = 14: exchange.", "Tens 4 + 7 + 1 = 12: exchange.", "Hundreds 2 + 3 + 1 = 6.", "Write 624."], tools=[C(248, 376)],
        point="The small 1 from the ones is added in the tens, then the tens exchange too.", student="“I have 12 tens, so I exchange.”",
        ell="Frame: “I have ___, so I ___.”", tier2="Counters on the chart.", watch="Writing 12 in the tens. Response: “A column holds one digit.”"),
    _gd(intro="In this problem we check Ahmed's idea.", steps=["Ones: 7 + 5 = 12: exchange.", "Tens: 6 + 4 + 1 = 11: exchange.", "2 exchanges: circle False.", "The answer is 912."], tools=[C(567, 345)],
        point="Ahmed forgot the small 1: 6 + 4 is 10 on its own, and the small 1 makes 11.", student="“False. The tens make 11, so there is a second exchange.”",
        ell="Pre-teach “true” and “false” with a thumbs up and down.", tier2="Counters for the ones and tens.", watch="Agreeing with Ahmed. Response: “Is the tens column 10 or more?”"),
    _gd(intro="In this problem we add chickens and ducks.", steps=["Put together: add.", "Ones 14, tens 12.", "Hundreds 3 + 4 + 1 = 8.", "Write 824 birds."], tools=[C(368, 456)],
        point="Put together: add the parts.", student="“There are 824 birds.”",
        ell="Pre-teach chickens, ducks, birds with pictures.", tier2="Bar model: 368 and 456.", watch="714 (missed exchanges). Response: “Say the stem in every column.”"),
]): p["guide"] = g

for p, g in zip(L["youdo"], [
    _gd(intro="In this problem we add 457 and 365.", tools=[C(457, 365)], point="Two exchanges: the ones and the tens.",
        steps="1. Ones: 7 + 5 = 12: exchange. 2. Tens: 5 + 6 + 1 = 12: exchange. 3. Hundreds: 4 + 3 + 1 = 8. 4. 822.",
        tell="“Ask in every column: 10 or more?”", ell="Frame: “I have ___, so I ___.”", tier2="Counters on the chart.",
        watch="722. Response: “Did you add the small 1 in the hundreds?”"),
    _gd(intro="In this problem we add 679 and 248.", tools=[C(679, 248)], point="Two exchanges next to each other.",
        steps="1. Ones: 9 + 8 = 17: exchange. 2. Tens: 7 + 4 + 1 = 12: exchange. 3. Hundreds: 6 + 2 + 1 = 9. 4. 927.",
        tell="“Write the small 1 under the next column.”", ell="Frame: “I have 17 ones, so I exchange.”", tier2="Counters on the chart.",
        watch="Writing 17 in the ones. Response: “One digit per column.”"),
    _gd(intro="In this problem we add on grid paper.", tools=[C(586, 245)], point="Line up on the grid, then exchange in every column that needs it.",
        steps="1. Write 586 and 245 in columns. 2. Ones 11, tens 13: exchange each. 3. Hundreds: 5 + 2 + 1 = 8. 4. 831.",
        tell="“One digit in each square.”", ell="Frame: “I line up the ones.”", tier2="Write Th H T O above the grid columns.",
        watch="Digits not lined up. Response: “Ones under ones.”"),
    _gd(intro="In this problem the answer has zeros.", tools=[C(658, 247)], point="Exchanges can leave 0 in a column: write the 0.",
        steps="1. Ones: 8 + 7 = 15: write 5, exchange. 2. Tens: 5 + 4 + 1 = 10: write 0, exchange. 3. Hundreds: 6 + 2 + 1 = 9. 4. 905.",
        tell="“A 0 is a digit. Write it.”", ell="Frame: “I have 10 tens, so I write 0 and exchange.”", tier2="Counters for the ones and tens.",
        watch="Writing 95. Response: “What goes in the tens column?”"),
    _gd(intro="In this problem we choose the sum with 2 exchanges.", tools=[C(278, 456)], point="Check each column of each sum; count the exchanges.",
        steps="1. Try 278 + 456. 2. Ones 14, tens 7 + 5 + 1 = 13, hundreds 2 + 4 + 1 = 7. 3. That is 2 exchanges. 4. Circle it.",
        tell="“Check the columns. You can stop when you find 2.”", ell="Frame: “This sum has ___ exchanges.”", tier2="Point to each column with a finger.",
        watch="Circling 234 + 345. Response: “Which columns make 10 or more?”"),
    _gd(intro="In this problem we check if a sum is true.", tools=[C(476, 259)], point="Work it out, then compare.",
        steps="1. Ones: 6 + 9 = 15: exchange. 2. Tens: 7 + 5 + 1 = 13: exchange. 3. Hundreds: 4 + 2 + 1 = 7. 4. 735: True.",
        tell="“Work it out first. Then circle.”", ell="Pre-teach “true” and “false” with a thumbs up and down.", tier2="Column grid on the desk.",
        watch="Circling False without working. Response: “Work it out first.”"),
    _gd(intro="In this problem a library buys books in May and June.", tools=[C(285, 346), C(631, 268)],
        point="Two steps: add May's books, then add June's books to that total.",
        steps="1. 285 + 346 = 631. 2. 631 + 268. 3. Ones 9, tens 9, hundreds 6 + 2 = 8. 4. 899 books.",
        tell="“Use the grid paper. 2 steps: May, then June.”",
        ell="Pre-teach “library” and “buys”. Frame: “After May there are ___. After June there are ___.”", tier2="A bar: 285, then add 346, then 268.",
        watch="Stopping at 631. Response: “What happened in June?”", reveals="A multi-step problem. Skip if overloaded."),
    _gd(intro="In this problem a digit is missing.", tools=[C(178, 146)], point="Work from the ones to know which exchanges happened.",
        steps="1. Ones: 8 + 6 = 14: exchange. 2. Tens: 7 + 4 + 1 = 12: exchange. 3. Hundreds: ? + 1 + 1 = 3. 4. ? is 1.",
        tell="“Start with the ones.”", ell="Frame: “The missing digit is ___ because ___.”", tier2="Try digits with counters.",
        watch="Writing 2. Response: “Did you add the small 1?”", reveals="Reasons backward with two exchanges. Skip if overloaded."),
]): p["guide"] = g

for p, g in zip(L["exit"], [
    _gd(intro="In this problem we add with 2 exchanges.", steps=["Ones 8 + 7 = 15, tens 6 + 5 + 1 = 12.", "Hundreds 2 + 4 + 1 = 7.", "Write 725."], tools=[C(268, 457)],
        point="Several exchanges.", ell="Read the task aloud once.", tier2="Chart on the desk; no adult prompting.",
        watch="Missed small 1s. Note it for tomorrow.", reveals="Exchanges in every column that needs it."),
    _gd(intro="In this problem we count the exchanges.", steps=["Ones 12: 1.", "Tens 9 + 2 + 1 = 12: 2.", "Hundreds 2 + 5 + 1 = 8: no. Circle 2."], tools=[C(294, 528)],
        point="Ask in every column.", ell="Read the task aloud once.", tier2="No adult prompting.",
        watch="Circling 1 (missed 9 + 2 + 1). Note who for tomorrow.", reveals="Sees that a small 1 can make a new exchange."),
]): p["guide"] = g
finish(L)

# ---------- 27 Nov gap fix: warm-up box notes, a support card on every problem (defs/_g3gap.py)
from defs._g3gap import done, S, W, wdiv, wadd, addcol, PV, COL, FB, CLK  # noqa: E402

done(L, warm=[
    wdiv(42, 6),
    W("In this box we name the minutes in 1 hour.", ["The minute hand goes all the way around once.", "Count in 5s on each number: 5, 10 … 60.", "1 hour = 60 minutes."],
      "1 hour is 60 minutes: one full turn of the minute hand.", "Frame: “1 hour is ___ minutes.”", "Count in 5s around a real clock with a finger.",
      "Writing 100 or 12. Response: “Count the minutes around the clock in 5s.”", [CLK("3:00", "4:00")],
      S(["Turn the minute hand of a real clock once around.", "Count in 5s on each number: 60."], ["Draw a clock face. Write 5, 10, 15 … by each number.", "The last one is 60."],
        "“One full turn of the minute hand is 1 hour: 60 minutes.”", [CLK("3:00", "4:00")])),
    W("In this box we compare 2 ninths and 2 fifths.", ["Both have 2 parts.", "Fifths are bigger parts than ninths.", "2 fifths is greater."],
      "Same numerator: fewer equal parts in the whole means bigger parts.", "Frame: “2 fifths is greater than 2 ninths.”", "Fold 2 strips: one in 5 parts, one in 9 parts. Shade 2 of each.",
      "Circling 2 ninths because 9 is bigger. Response: “More parts means smaller parts. Shade both.”", [FB(9, 2), FB(5, 2)],
      S(["Fold one paper strip into 5 parts and one into 9 parts.", "Shade 2 parts of each. Lay them side by side."], ["Draw 2 bars the same length: 9 parts and 5 parts.", "Shade 2 parts of each. Which is longer?"],
        "“Fifths are bigger than ninths, so 2 fifths is more.”", [FB(9, 2), FB(5, 2)])),
    wadd(151, 426),
], sup={
    "prereq": [
        S(["Line up 10 ten rods.", "Lay a hundred flat on top: the same size."], ["Draw 10 tens on a place value chart.", "Ring them: 1 hundred."], "“10 tens make 1 hundred.”", [PV(100, ["H", "T", "O"])]),
        S(["Count out 16 ten rods.", "Swap 10 of them for 1 hundred flat.", "1 hundred and 6 tens are left."], ["Draw 16 dots in the tens column.", "Ring 10 dots. Draw 1 dot in the hundreds."],
          "“10 tens make 1 hundred. 6 tens are left.”", [PV(160, ["H", "T", "O"])]),
        addcol(345, 437),
    ],
    "ido": [addcol(348, 275), addcol(735, 86), addcol(357, 465)],
    "wedo": [addcol(345, 57), addcol(248, 376), addcol(567, 345), addcol(368, 456, "birds")],
    "youdo": [
        addcol(457, 365), addcol(679, 248), addcol(586, 245), addcol(658, 247), addcol(278, 456),
        addcol(476, 259),
        S(["Build 285 books with place value counters. Add 346 for May: 631.", "Add 268 for June. Exchange where a column makes 10 or more.", "Read the total: 899 books."],
          ["Draw a bar: 285, then 346, then 268.", "Add the first 2 parts, then the last part."], "“Add May first. Then add June.”",
          [COL("+", 285, 346), COL("+", 631, 268)]),
        S(["Build 146 with counters. Build 7 tens and 8 ones.", "Add hundreds counters 1 at a time until the total is 324."],
          ["Draw the column sum. Fill the ones and tens first.", "Tens: 7 + 4 + 1 = 12, so 1 hundred is exchanged.", "Hundreds: ? + 1 + 1 must make 3."],
          "“Work from the ones. Remember the exchange.”", [COL("+", 178, 146)]),
    ],
    "exit": [addcol(268, 457), addcol(294, 528)],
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
        [{"k": "barmodel", "mode": "group", "total": 42, "groups": 6, "each": 7}, {"k": "array", "rows": 7, "cols": 6, "showTotal": True}, {"k": "multchart", "col": 6, "hit": [7, 6]}],
        [{"k": "clock", "time": "3:00", "to": "4:00"}, {"k": "timeline", "start": "3:00", "end": "4:00", "ticks": 5, "clock": True}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "all", "marks": [{"at": 0, "show": "?", "answer": 0}], "label": "Minutes past the hour"}],
        [{"k": "fractionbar", "den": 9, "shaded": 2}, {"k": "fractionstrips", "dens": [1, 5, 9], "shade": {"9": 2, "5": 2}}, {"k": "numberline", "from": 0, "to": 1, "den": 9, "labels": "ends", "marks": [{"at": "2/9", "show": "?"}]}],
        [{"k": "base10", "a": 151, "b": 426, "op": "+", "cols": ["H", "T", "O"]}, {"k": "column", "op": "+", "a": 151, "b": 426, "mode": "steps"}, {"k": "pvchart", "digits": 577}],
    ],
    "prereq": [
        [{"k": "base10", "a": 100, "op": "show", "cols": ["H", "T", "O"]}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 100}, {"k": "arrowcards", "n": 100, "split": True}],
        [{"k": "base10", "a": 160, "op": "show", "cols": ["H", "T", "O"]}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 160}, {"k": "arrowcards", "n": 160, "split": True}],
        [{"k": "base10", "a": 345, "b": 437, "op": "+", "cols": ["H", "T", "O"]}, {"k": "column", "a": 345, "b": 437, "op": "+"}, {"k": "pvchart", "digits": 782}],
    ],
    "ido": [
        [{"k": "base10", "a": 348, "b": 275, "op": "+", "cols": ["H", "T", "O"]}, {"k": "column", "a": 348, "b": 275, "op": "+"}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 348}],
        [{"k": "base10", "a": 735, "b": 86, "op": "+", "cols": ["H", "T", "O"]}, {"k": "column", "a": 735, "b": 86, "op": "+"}, {"k": "pvchart", "digits": 821}],
        [{"k": "base10", "a": 357, "b": 465, "op": "+", "cols": ["H", "T", "O"]}, {"k": "column", "a": 357, "b": 465, "op": "+"}, {"k": "pvchart", "digits": 822}],
    ],
    "wedo": [
        [{"k": "base10", "a": 345, "b": 57, "op": "+", "cols": ["H", "T", "O"]}, {"k": "column", "a": 345, "b": 57, "op": "+"}, {"k": "pvchart", "digits": 402}],
        [{"k": "base10", "a": 248, "b": 376, "op": "+", "cols": ["H", "T", "O"]}, {"k": "column", "a": 248, "b": 376, "op": "+"}, {"k": "pvchart", "digits": 624}],
        [{"k": "base10", "a": 567, "b": 345, "op": "+", "cols": ["H", "T", "O"]}, {"k": "column", "a": 567, "b": 345, "op": "+"}, {"k": "pvchart", "digits": 912}],
        [{"k": "base10", "a": 368, "b": 456, "op": "+", "cols": ["H", "T", "O"]}, {"k": "column", "a": 368, "b": 456, "op": "+"}, {"k": "pvchart", "digits": 824}],
    ],
    "youdo": [
        [{"k": "base10", "a": 457, "b": 365, "op": "+", "cols": ["H", "T", "O"]}, {"k": "column", "a": 457, "b": 365, "op": "+"}, {"k": "pvchart", "digits": 822}],
        [{"k": "base10", "a": 679, "b": 248, "op": "+", "cols": ["H", "T", "O"]}, {"k": "column", "a": 679, "b": 248, "op": "+"}, {"k": "pvchart", "digits": 927}],
        [{"k": "base10", "a": 586, "b": 245, "op": "+", "cols": ["H", "T", "O"]}, {"k": "column", "a": 586, "b": 245, "op": "+"}, {"k": "pvchart", "digits": 831}],
        [{"k": "base10", "a": 658, "b": 247, "op": "+", "cols": ["H", "T", "O"]}, {"k": "column", "a": 658, "b": 247, "op": "+"}, {"k": "pvchart", "digits": 905}],
        [{"k": "base10", "a": 278, "b": 456, "op": "+", "cols": ["H", "T", "O"]}, {"k": "column", "a": 278, "b": 456, "op": "+"}, {"k": "pvchart", "digits": 734}],
        [{"k": "base10", "a": 476, "b": 259, "op": "+", "cols": ["H", "T", "O"]}, {"k": "column", "a": 476, "b": 259, "op": "+"}, {"k": "pvchart", "digits": 735}],
        [{"k": "base10", "a": 285, "b": 346, "op": "+", "cols": ["H", "T", "O"]}, {"k": "column", "a": 285, "b": 346, "op": "+"}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 285}],
        [{"k": "base10", "a": 178, "b": 146, "op": "+", "cols": ["H", "T", "O"]}, {"k": "column", "a": 178, "b": 146, "op": "+"}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 178}],
    ],
    "exit": [
        [{"k": "base10", "a": 268, "b": 457, "op": "+", "cols": ["H", "T", "O"]}, {"k": "column", "a": 268, "b": 457, "op": "+"}, {"k": "pvchart", "digits": 725}],
        [{"k": "base10", "a": 294, "b": 528, "op": "+", "cols": ["H", "T", "O"]}, {"k": "column", "a": 294, "b": 528, "op": "+"}, {"k": "pvchart", "digits": 822}],
    ],
})
set_support_tools(L, {
    "warm": [
        ({"k": "equalgroups", "groups": 6, "each": 7, "total": 42}, {"k": "equalgroups", "groups": 6, "each": 7, "total": 42}),
        ({"k": "clock", "time": "3:00", "to": "4:00"}, {"k": "clock", "time": "3:00", "to": "4:00"}),
        ({"k": "paperfold", "shape": "strip", "parts": 9, "shade": 2}, {"k": "fractionbar", "den": 9, "shaded": 2}),
        ({"k": "base10", "a": 151, "b": 426, "op": "+", "cols": ["H", "T", "O"]}, {"k": "pvchart", "digits": 577}),
    ],
    "prereq": [
        ({"k": "base10", "a": 100, "op": "show", "cols": ["H", "T", "O"]}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 100}),
        ({"k": "base10", "a": 160, "op": "show", "cols": ["H", "T", "O"]}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 160}),
        ({"k": "pvchart", "digits": 782}, {"k": "pvchart", "digits": 782}),
    ],
    "ido": [
        ({"k": "pvchart", "cols": ["H", "T", "O"], "digits": 348}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 348}),
        ({"k": "pvchart", "digits": 821}, {"k": "pvchart", "digits": 821}),
        ({"k": "pvchart", "digits": 822}, {"k": "pvchart", "digits": 822}),
    ],
    "wedo": [
        ({"k": "pvchart", "digits": 402}, {"k": "pvchart", "digits": 402}),
        ({"k": "pvchart", "digits": 624}, {"k": "pvchart", "digits": 624}),
        ({"k": "pvchart", "digits": 912}, {"k": "pvchart", "digits": 912}),
        ({"k": "pvchart", "digits": 824}, {"k": "pvchart", "digits": 824}),
    ],
    "youdo": [
        ({"k": "pvchart", "digits": 822}, {"k": "pvchart", "digits": 822}),
        ({"k": "pvchart", "digits": 927}, {"k": "pvchart", "digits": 927}),
        ({"k": "pvchart", "digits": 831}, {"k": "pvchart", "digits": 831}),
        ({"k": "pvchart", "digits": 905}, {"k": "pvchart", "digits": 905}),
        ({"k": "pvchart", "digits": 734}, {"k": "pvchart", "digits": 734}),
        ({"k": "pvchart", "digits": 735}, {"k": "pvchart", "digits": 735}),
        ({"k": "pvchart", "cols": ["H", "T", "O"], "digits": 285}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [285, 346], "answer": 631}),
        ({"k": "column", "op": "+", "a": 178, "b": 146, "mode": "steps"}, {"k": "column", "a": 178, "b": 146, "op": "+"}),
    ],
    "exit": [
        ({"k": "pvchart", "digits": 725}, {"k": "pvchart", "digits": 725}),
        ({"k": "pvchart", "digits": 822}, {"k": "pvchart", "digits": 822}),
    ],
})
