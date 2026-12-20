"""G2 · Add two numbers (across a 100).
Sources: WRM Y3 Autumn Block 2 Step 14 teaching slides, worksheet, TA pre-teach and its Guide D teaching guide
(Curriculum Hub). Pictures are redrawn for SPED/ELL: base 10 and place value counters in a Hundreds / Tens / Ones
chart beside the written column method; the 10 tens that become 1 hundred sit in a dashed ring, and the carried
digit is written small under the answer (defs/_w07_g2.py). Plain calculations get grid paper on the sheet."""
from lessons import BOX, SBOX, yes_no, choices, lines
from defs._yb18 import gd as _gd
from defs._w07_g2 import pvc, colm, side, speech, sorter, frame, eqn, eq, pick

L = dict(
    id="G2_Add_two_numbers_across_a_100", warm_h=30, check_h=46,
    tools=["pvchart", "pv100", "pv10", "pv1", "flat"],
    grade="Grade 2",
    title="Add two numbers (across a 100)",
    ican="I can add two 3-digit numbers and exchange 10 tens for 1 hundred.",
    ccss="2.NBT.B.7",
    wrm="WRM Year 3 · Autumn Block 2 · Step 14",
    prereq=[
        dict(q=f'<p class="big">7 tens + 6 tens = {SBOX} tens</p>', a="13 tens", slide="7 tens + 6 tens = ___ tens"),
        dict(q=f'Exchange 10 tens for 1 hundred.<p class="frame">13 tens = {SBOX} hundred + {SBOX} tens</p>', a="1 hundred 3 tens", slide="13 tens = ___ hundred + ___ tens"),
        dict(q=f'<p class="big">156 + 128 = {SBOX}</p>', a="284", slide="156 + 128 = ___"),
    ],
    intro=dict(
        vocab=[("exchange", "swap 10 tens for 1 hundred"), ("hundred", "10 tens"), ("column", "the ones, tens or hundreds place")],
        svg=pvc([(2, 4, 3), (1, 7, 2), (3, 11, 5)], kind="b", ring=[(2, 1)]),
        rule="Add the ones, then the tens, then the hundreds. 10 tens or more? Exchange 10 tens for 1 hundred.",
        stem="___ tens + ___ tens = ___ tens. 10 tens = 1 hundred, so I exchange.",
    ),
    ido=[
        dict(prompt="Use base 10. Work out 243 + 172.", svg=side(pvc([(2, 4, 3), (1, 7, 2), (3, 11, 5)], kind="b", ring=[(2, 1)]), colm("243", "172")),
             work=eqn("243 + 172 = {B}"),
             a="Ones 3 + 2 = 5 · Tens 4 + 7 = 11 tens = 1 hundred 1 ten · Hundreds 2 + 1 + 1 = 4 · 243 + 172 = 415",
             notes="DO: Point to the ones. SAY: '3 ones + 2 ones = 5 ones.' Then the tens: '4 tens + 7 tens = 11 tens. That is 10 or more, so I exchange.' Ring 10 rods, swap them for 1 flat. '11 tens = 1 hundred and 1 ten.' Write 1 in the tens, the small 1 under the hundreds. '2 + 1 + 1 = 4 hundreds. 415.' ASK: 'Where did the new hundred come from?'"),
        dict(prompt="Omar scores 371 points. Mariam scores 263 points. How many points altogether?", svg=side(pvc([(3, 7, 1), (2, 6, 3)]), colm("371", "263")),
             work=eqn("371 + 263 = {B}"),
             a="Ones 4 · Tens 13 tens = 1 hundred 3 tens · Hundreds 3 + 2 + 1 = 6 · 634 points",
             notes="THINK ALOUD: 'Ones first: 1 + 3 = 4.' 'Tens: 7 tens + 6 tens = 13 tens. Exchange 10 tens for 1 hundred.' Move 10 counters out, put one 100 counter in the hundreds. Write 3 in the tens, a small 1 under the hundreds. 'Hundreds: 3 + 2 + 1 = 6. 634 points.' Stress: add the new hundred."),
        dict(prompt="Majid says 257 + 161 = 318. Is Majid correct?", svg=side(speech("Majid", "257 + 161 = 318", 210), colm("257", "161")),
             work=yes_no() + eqn("257 + 161 = {B}"),
             a="No. 5 tens + 6 tens = 11 tens: exchange. 2 + 1 + 1 = 4 hundreds. 257 + 161 = 418",
             notes="ASK: 'How many tens? 5 + 6 = 11 tens.' SAY: 'Majid wrote 1 ten but forgot the hundred from the exchange.' Show 11 ten counters, swap 10 for a hundred. '2 + 1 + 1 = 4 hundreds. 418, not 318.'"),
    ],
    wedo=[
        dict(prompt="Use place value counters. Work out 254 + 162.", svg=side(pvc([(2, 5, 4), (1, 6, 2)]), colm("254", "162")),
             work=eqn("254 + 162 = {B}"), a="11 tens · 254 + 162 = 416",
             notes="Partners: A makes the numbers with counters, B writes the columns. ASK: 'Ones: 10 or more?' (no, 6). 'Tens: 5 + 6 = 11 tens. Exchange?' (yes). Both say the stem, then add the hundreds with the new one."),
        dict(prompt="Where is the exchange? Write each addition in the table.", svg=sorter(["365 + 172", "438 + 245", "281 + 446", "527 + 216"]), work="",
             a="Across a 10: 438 + 245, 527 + 216 · Across a 100: 365 + 172, 281 + 446",
             notes="SAY: 'Do not work them out. Look at each column.' Ones make 10 or more: across a 10. Tens make 10 or more: across a 100. Thumbs up for the ones, hands on head for the tens. Cold call: 'How do you know?'"),
        dict(prompt="Work out 637 + 295. How many exchanges?", svg=colm("637", "295"),
             work=frame("How many exchanges?") + choices(["1", "2"]) + eqn("637 + 295 = {B}"),
             a="2 exchanges: 12 ones, 13 tens · 637 + 295 = 932",
             notes="SAY: 'Ones: 7 + 5 = 12. Exchange: 1 ten, 2 ones.' 'Tens: 3 + 9 + 1 = 13 tens. Exchange again: 1 hundred, 3 tens.' 'Hundreds: 6 + 2 + 1 = 9.' ASK: 'What is each small 1 worth?' (1 ten, then 1 hundred)."),
        dict(prompt="What are the missing digits?", svg=colm("3?6", "28?", ans="627"),
             work=eq("Ones: 6 + {S} = 7") + eq("Tens: {S} + 8 = 12 tens"),
             a="Ones: 6 + 1 = 7 · Tens: 4 + 8 = 12 · 346 + 281 = 627",
             notes="ASK: 'The answer has 2 tens. 8 tens + what makes 12 tens?' (4). SAY: 'The tens made 12, so there was an exchange: 3 + 2 + 1 = 6 hundreds.' Check the hundreds together."),
    ],
    youdo=[
        dict(stars=1, prompt="Complete the column addition.", svg=colm("281", "436"), work="", a="717"),
        dict(stars=1, prompt="Use the place value chart. Work out 187 + 471.", svg=side(pvc([(1, 8, 7), (4, 7, 1)]), colm("187", "471")),
             work=eqn("187 + 471 = {B}"), a="15 tens: exchange · 658"),
        dict(stars=1, prompt="Work out.", work=eqn("392 + 144 = {B}"), a="536"),
        dict(stars=2, prompt="Omar has 248 stickers. Mariam has 390. How many altogether?",
             work=eqn("248 + 390 = {B}"), a="638 stickers"),
        dict(stars=2, prompt="Amal says: 345 + 258 only has an exchange in the ones. Is Amal correct?",
             work=yes_no() + eqn("345 + 258 = {B}"), a="No. 13 ones and 10 tens: 2 exchanges. 603"),
        dict(stars=2, prompt="Where is the exchange? Write each addition in the table.", svg=sorter(["134 + 209", "482 + 283", "375 + 215", "794 + 114"]), work="",
             a="Across a 10: 134 + 209, 375 + 215 · Across a 100: 482 + 283, 794 + 114"),
        dict(stars=3, prompt="What are the missing digits?", svg=colm("46?", "2?3", ans="?19"), work="",
             a="466 + 253 = 719 (6, 5, 7)"),
        dict(stars=3, prompt="Noora scores 277 points in turn 1. In turn 2, Noora scores 114 more than that. How many points does Noora score in total?",
             work=eqn("Turn 2: 277 + 114 = {B}") + eqn("Total: 277 + {B} = {B}"), a="Second turn 391 · 277 + 391 = 668 points"),
    ],
    exit=[
        dict(wide=True, prompt="Work out 284 + 135.", work=eqn("284 + 135 = {B}"), a="11 tens: exchange · 419"),
        dict(wide=True, prompt="True or false? 245 + 356 has no exchange in the tens.",
             work=frame(pick("True", "False")) + eqn("245 + 356 = {B}"),
             a="False. 11 ones: exchange. 4 + 5 + 1 = 10 tens: exchange. 601"),
    ],
)

# ---------- Guide D (Y3 Aut B2 Step 14), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y3 · Autumn · Block 2 · Step 14 · Add two numbers (across a 100)"
L["guide_url"] = "https://drive.google.com/file/d/1rJW4vK1V66j4jjVJRvF6o4hgyDiqa-aq/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>When the tens make 10 or more, exchange 10 tens for 1 hundred and add it with the hundreds: “___ tens + ___ tens = ___ tens. 10 tens = 1 hundred, so I exchange.”</p>
<div class="dnm"><b>Do not miss:</b> add from the ones to the left, and check every column for an exchange. The small 1 under the hundreds is worth 1 hundred: add it.</div>
<h4>Key model</h4><p>Base 10 or place value counters in a Hundreds / Tens / Ones chart, beside the written column method.</p>
<h4>Avoid</h4><p>“Carry the 1”: say “exchange 10 tens for 1 hundred”. Adding the hundreds first. Forgetting an exchange in the ones while you focus on the tens.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>Students do one side: ★ Try this or ★★ Challenge. 4 minutes. Rotate: time, money, shapes, multiply.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Add tens: 7 tens + 6 tens = 13 tens.</li><li>13 tens = 1 hundred 3 tens.</li><li>Column addition with an exchange in the ones: 156 + 128 = 284.</li></ul>
<div class="dnm"><b>Gate:</b> if a student cannot do 156 + 128 (10 ones for 1 ten), stay there first. Run the instructional assistant pre-teach: make 217 + 124 on a place value chart with base 10.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>exchange</b> = swap 10 tens for 1 hundred</li><li><b>hundred</b> = 10 tens</li><li><b>column</b> = the ones, tens or hundreds place</li></ul>
<h4>Teacher words</h4><ul><li>“Which column do we add first? Why the ones?”</li><li>“Do you have 10 or more tens? Then exchange.”</li><li>“Where does the new hundred go? Did you add it?”</li></ul>
<h4>Routine</h4><p>Read it, build it, add a column, exchange, write the small 1, say it. Rehearse the stem: choral, partner, on your own.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Make both numbers in the chart.</li><li>Add the ones: 10 or more? (Not today in 243 + 172.)</li><li>Add the tens: 11 tens. Ring 10 rods, swap for 1 flat.</li><li>Write 1 ten; write a small 1 under the hundreds.</li><li>Add the hundreds with the new one.</li><li>Then counters (371 + 263) and Majid's mistake.</li></ol>
<h4>Watch for</h4><ul><li><b>Forgets the new hundred:</b> “You made a new hundred. Add it.”</li><li><b>Writes the 1 in the wrong column:</b> “10 tens make 1 hundred. The 1 goes under the hundreds.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A moves the counters and says “10 or more?”, partner B writes the column; swap.</p>
<h4>Watch for</h4><ul><li><b>Two small 1s (637 + 295):</b> name each one: “this 1 is 1 ten, this 1 is 1 hundred.”</li><li><b>Checks only the ones:</b> “Ask at every column.”</li></ul>
<h4>If stuck</h4><p>Use tens only (70 + 60) to see 13 tens become 1 hundred 3 tens, then go back.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep counters and a place value chart on the tables. Plain additions have grid paper: one digit in each square.</p>
<h4>Skip if overloaded</h4><p>Protect: one addition with a tens exchange, built then written. Leave the ★★★ missing digits and the two-step problem until the exchange is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>284 + 135 = 419. Shows: 11 tens exchanged, the new hundred added.</li><li>245 + 356: false. Shows: an exchange from the ones can make the tens reach 10.</li></ul>
<h4>Show call</h4><p>Show 371 + 263 with counters. “Where did the exchange happen? What did we exchange?” (10 tens for 1 hundred; 634.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (one side) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“___ tens + ___ tens = ___ tens.” “10 tens = 1 hundred, so I exchange.” “I add the new hundred too.”</p><h4>Support</h4><p>Base 10, place value counters and a place value chart on the tables.</p>""",
}
L["warm_guide"] = _gd(point="Warm-up is review, not new learning. Students choose one side.", tier2="Read the ★ questions aloud. Have a clock, coins and shape cards on the table.")
L["learn_guide"] = _gd(point="10 tens make 1 hundred. When the tens make 10 or more, exchange.",
                       ell="Pre-teach 3 words only: exchange, hundred, column. Act out “exchange”: give 10 rods, get 1 flat back.",
                       student="“___ tens + ___ tens = ___ tens. 10 tens = 1 hundred, so I exchange.” Choral, partner, alone.",
                       tier2="Model before procedure: swap 10 rods for a flat in the chart before writing digits. Keep the chart visible.")
for p, g in zip(L["prereq"], [
    _gd(point="Add tens like ones: 7 + 6 = 13, so 13 tens.", say="“7 tens and 6 tens. How many tens?”",
        ell="Frame: “7 tens + 6 tens = ___ tens.”",
        tier2="Count 7 rods, then 6 more rods.",
        watch="Writing 130 or 76. Response: “Count the rods. How many tens?”"),
    _gd(point="10 tens make 1 hundred.", say="“13 tens. Take 10 tens: that is 1 hundred. What is left?”",
        ell="Frame: “13 tens is ___ hundred and ___ tens.”",
        tier2="Line up 10 rods on a flat; 3 rods are left over.",
        watch="Writing 13 hundreds or 1 ten 3 hundreds. Response: “10 tens is 1 hundred. 3 tens are left.”"),
    _gd(point="Column addition with 10 ones for 1 ten.", say="“Ones first: 6 + 8 = 14. Exchange?”",
        ell="Frame: “14 ones = 1 ten and ___ ones.”",
        tier2="Build 156 and 128 with base 10 in a chart.",
        watch="Writing 274 (new ten not added). Response: “You made a new ten. Add it.”",
        stuck="Gate: if this is not secure, run the instructional assistant pre-teach (217 + 124 on a chart) before the lesson."),
]): p["guide"] = g
for p, g in zip(L["ido"], [
    _gd(point="11 tens: exchange 10 tens for 1 hundred.", say="“4 tens + 7 tens = 11 tens. 10 or more, so I exchange.”",
        student="“11 tens = 1 hundred and 1 ten. 243 + 172 = 415.”",
        ell="Act out the swap: 10 rods out, 1 flat in. Students echo “exchange”.",
        tier2="Students build it with real base 10 beside the picture.",
        watch="Writing 3115 (11 in the tens). Response: “Only one digit in a column. 11 tens is 1 hundred 1 ten.”"),
    _gd(point="Counters show the same exchange: 13 tens.", say="“7 tens + 6 tens = 13 tens. Exchange 10 tens for a 100 counter.”",
        student="“I put the new hundred in the hundreds column.”",
        ell="Point to the 10 counters, then the hundreds column, then speak.",
        tier2="Move 10 counters out and put one 100 counter in.",
        watch="Forgetting the new hundred (534). Response: “3 + 2 + 1. Add the new hundred.”"),
    _gd(point="Find Majid's mistake: the exchange was not added.", say="“How many tens? Did Majid add the new hundred?”",
        student="“Majid is wrong. 11 tens is 1 hundred 1 ten, so the answer is 418.”",
        ell="Frame: “Majid is not correct because ___.”",
        tier2="Build 257 + 161 with counters and count the tens.",
        watch="Agreeing with Majid. Response: “Count the tens: 5 + 6. Is that 10 or more?”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="Counters and columns together: 11 tens.", say="“Ones: 10 or more? Tens: 10 or more?”",
        student="“5 tens + 6 tens = 11 tens. I exchange 10 tens for 1 hundred.”",
        ell="Partners say the stem together, then one alone.",
        tier2="Partner A moves the counters while partner B writes.",
        watch="Writing 3116. Response: “11 tens. Exchange first, then write 1 ten.”"),
    _gd(point="Spot the exchange without working it out.", say="“Look at the ones. Then look at the tens.”",
        student="“The tens make 13, so it is across a 100.”",
        ell="Gesture: tap the ones column, then the tens column. Frame: “The ___ make 10 or more.”",
        tier2="Cover the hundreds with a card; look at one column at a time.",
        watch="Looking at the hundreds. Response: “Only the ones and tens decide here.”"),
    _gd(point="Two exchanges in one addition.", say="“Ones: 12. Exchange. Tens: 3 + 9 + 1 = 13. Exchange again.”",
        student="“This 1 is 1 ten. This 1 is 1 hundred.”",
        ell="Frame: “The first exchange is in the ___. The second is in the ___.”",
        tier2="Use counters and make each exchange in turn.",
        watch="Forgetting the ten from the ones (922). Response: “3 + 9 + 1. Add the new ten.”"),
    _gd(point="Work back from the answer to find missing digits.", say="“8 tens and what make 12 tens?”",
        student="“4 tens + 8 tens = 12 tens. The missing digit is 4.”",
        ell="Frame: “___ + 8 = 12, so the digit is ___.”",
        tier2="Give a number bond card for 12: 8 and ?",
        watch="Writing 2 (8 + 2 = 10). Response: “The answer shows 2 tens. That means 12 tens.”",
        stuck="Do the ones first: 6 + ? = 7."),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="Column addition with one tens exchange.",
        steps="1. Ones: 1 + 6 = 7. 2. Tens: 8 + 3 = 11. 3. Write 1 ten, a small 1 under the hundreds. 4. Hundreds: 2 + 4 + 1 = 7.",
        tell="“Write one digit in each box. The small 1 goes under the hundreds.”",
        ell="Say each column before writing: “ones, tens, hundreds”.",
        tier2="Counters and a chart on the desk.",
        watch="Writing 11 in the tens box (6117). Response: “11 tens: exchange.”"),
    _gd(point="Use the chart, then the columns.",
        steps="1. Ones: 7 + 1 = 8. 2. Tens: 8 + 7 = 15 tens. 3. Exchange: 1 hundred 5 tens. 4. Hundreds: 1 + 4 + 1 = 6.",
        tell="“Count the 10 counters in both rows. 10 or more? Exchange.”",
        ell="Frame: “8 tens + 7 tens = ___ tens.”",
        tier2="Make it with real counters on a chart.",
        watch="558 (new hundred not added). Response: “1 + 4 + 1.”"),
    _gd(point="Column addition on grid paper.",
        steps="1. Write 392 and 144 in columns. 2. Ones: 6. 3. Tens: 9 + 4 = 13. Exchange. 4. Hundreds: 3 + 1 + 1 = 5.",
        tell="“Write one digit in each square. Line up the ones.”",
        ell="Frame: “___ tens + ___ tens = ___ tens.”",
        tier2="Counters on a chart beside the grid.",
        watch="Writing 4136. Response: “13 tens: 1 hundred and 3 tens.”"),
    _gd(point="A Put together word problem: add.",
        steps="1. The ? is the whole: add. 2. Write 248 + 390 in columns. 3. Ones: 8. 4. Tens: 4 + 9 = 13: exchange. 5. Hundreds: 2 + 3 + 1 = 6.",
        tell="“The ? is the whole: add. Then check every column for an exchange.”",
        ell="Pre-teach “altogether” with a sweeping gesture. Frame: “They have ___ stickers altogether.”",
        tier2="Draw a bar: 248 and 390 are the parts.",
        watch="Writing 538. Response: “You exchanged. Add the new hundred.”"),
    _gd(point="Check every column: two exchanges.",
        steps="1. Ones: 5 + 8 = 13. Exchange. 2. Tens: 4 + 5 + 1 = 10. Exchange. 3. Hundreds: 3 + 2 + 1 = 6.",
        tell="“The tens are 4 + 5 + 1. Look again at the tens.”",
        ell="Frame: “Amal is not correct because the tens make ___.”",
        tier2="Make it with counters, one column at a time.",
        watch="Agreeing with Amal (forgets the new ten). Response: “4 + 5 + 1. Is that 10?”",
        reveals="Whether the student checks the tens after the ones exchange."),
    _gd(point="Sort by where the exchange is.",
        steps="1. Look at the ones: 10 or more? Across a 10. 2. Look at the tens: 10 or more? Across a 100.",
        tell="“You do not need the answer. Look at the ones, then the tens.”",
        ell="Frame: “The ___ make 10 or more.”",
        tier2="Cover the hundreds with a card.",
        watch="Putting 794 + 114 across a 10. Response: “Ones: 4 + 4 = 8. Tens: 9 + 1 = 10.”"),
    _gd(point="Missing digits: think about each column.",
        steps="1. Ones: ? + 3 = 9, so 6. 2. Tens: 6 + ? = 11 (the answer shows 1 ten), so 5. 3. Hundreds: 4 + 2 + 1 = 7.",
        tell="“The answer has 1 ten. The tens made 11, so there was an exchange.”",
        ell="Frame: “6 + ___ = 11, so the digit is ___.”",
        tier2="Give counters to test each digit.",
        watch="Writing 6 for the hundreds (new hundred not added). Response: “The tens made 11. Add the new hundred.”",
        reveals="Reasons about the exchange, not just the procedure. Skip if overloaded."),
    _gd(point="Two steps: find the second score, then the total.",
        steps="1. Second turn: 277 + 114 = 391. 2. Total: 277 + 391. 3. Tens: 7 + 9 = 16: exchange. 4. Total 668.",
        tell="“114 more than 277 is the turn 2 score. Then add both scores.”",
        ell="Pre-teach “more than”. Frame: “Noora's turn 2 score is ___. The total is ___.”",
        tier2="Draw two bars: 277, then 277 and 114.",
        watch="Stopping at 391. Response: “That is turn 2. What is the total?”",
        reveals="Plans two steps. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="Add with a tens exchange.",
        ell="Read the task aloud once.",
        tier2="Place value chart on the desk; no adult prompting.",
        watch="Writing 319 (new hundred not added). Note it for tomorrow.",
        reveals="Exchanges 13 tens and adds the new hundred."),
    _gd(point="Reason about an exchange that comes from the ones.",
        ell="Read the statement aloud. Students circle True or False.",
        tier2="No adult prompting.",
        watch="Circling True (4 + 5 = 9 only). Note who forgets the new ten.",
        reveals="Checks the tens after the ones exchange."),
]): p["guide"] = g

# ---------- yb19 upgrade (24 Nov): 4-box spaced warm-up, student line, intro and tools on every problem ----------
from defs._yb19 import upgrade, E, col, pvx, calc, Wm, wq, big  # noqa: E402
from lessons import coins_svg  # noqa: E402

WARM4 = [
    calc("90 + 40 =", "130", "Addition", "fluency"),
    Wm(big("5 × 6 = {B}"), "30", "5 × 6 = ___", "Multiplication", "last week"),
    Wm(big("A triangle has {B} vertices."), "3", "A triangle has ___ vertices.", "Shape", "last month"),
    Wm(wq("How much money?", coins_svg([25, 10, 5]), "{B} dh"), "40 dh", "How much money? 25 dh, 10 dh, 5 dh", "Money", "last term"),
]
L["youdo"][7]["multistep"] = True
L["youdo"][3]["multistep"] = False   # one step: the column frame is enough
upgrade(L, {
    "prereq": [E("In this problem we add tens.", {"k": "bundles", "tens": 13, "ones": 0}), E("In this problem we exchange 10 tens for 1 hundred.", pvx(130)),
               E("In this problem we add with an exchange in the ones.", col("+", 156, 128))],
    "ido": [E("In this problem we add with base 10.", pvx(243), col("+", 243, 172)), E("In this problem Omar and Mariam score points.", col("+", 371, 263)),
            E("In this problem we check Majid's answer.", col("+", 257, 161))],
    "wedo": [E("In this problem we add with counters.", pvx(254), col("+", 254, 162)), E("In this problem we find where the exchange is.", pvx(365)),
             E("In this problem we count 2 exchanges.", col("+", 637, 295)), E("In this problem we find missing digits.", col("+", 346, 281))],
    "youdo": [E("In this problem we complete a column addition.", col("+", 281, 436)), E("In this problem we use a chart, then columns.", pvx(187), col("+", 187, 471)),
              E("In this problem we add on grid paper.", col("+", 392, 144)), E("In this problem we add 2 sets of stickers.", col("+", 248, 390)),
              E("In this problem we check Amal's idea.", col("+", 345, 258)), E("In this problem we sort by the exchange.", pvx(482)),
              E("In this problem we find missing digits.", col("+", 466, 253)), E("In this problem we add 2 scores in 2 steps.", col("+", 277, 114), col("+", 277, 391))],
    "exit": [E("In this problem we add across a hundred.", col("+", 284, 135)), E("In this problem we decide true or false.", col("+", 245, 356))],
}, WARM4, "In this lesson we will add two 3-digit numbers. When the tens make 10 or more, we exchange 10 tens for 1 hundred.",
   "Use rods for 90 + 40; draw 5 groups of 6; point to each corner of a paper triangle; count coins from the biggest.")
for _sec in ("ido", "wedo"):
    for _p in L[_sec]: _p.setdefault("multistep", False)
L["wedo"].append(L["ido"].pop(2))   # the Majid check becomes the last We Do (2 modeled I Do keep the sheet in its cap)


# ---- 27 Nov (player QA gaps): Visual / concrete support card on every problem; wording and tools for each warm-up box
from defs._g2gap import S, close_gaps, PV, BUN, COL, NLJ, EQG, ARR, SHAPE, BAR_PW  # noqa: E402

close_gaps(L, {
    "prereq": [
        S(["Put out 7 rods, then 6 more rods.", "Count the rods: 13."], ["Draw 7 sticks and 6 sticks. Count all."], "“7 tens and 6 tens is 13 tens.”", [BUN(130)]),
        S(["Put 13 rods on a place value chart.", "Swap 10 rods for 1 flat. 3 rods are left."], ["Draw 13 tens. Ring 10 of them: 1 hundred."],
          "“10 tens make 1 hundred.”", [PV(130)]),
        S(["Build 156 and 128 with base 10.", "14 ones: swap 10 ones for 1 ten: 284."], ["Draw the H T O chart. Ring 10 ones."], "“Ones first.”", [COL("+", 156, 128), PV(156)]),
    ],
    "ido": [
        S(["Build 243 and 172 with base 10.", "11 rods: swap 10 rods for 1 flat.", "4 flats, 1 rod, 5 cubes: 415."], ["Draw the chart. Ring 10 tens. Draw an arrow to H."],
          "“11 tens is 1 hundred and 1 ten.”", [PV(243), COL("+", 243, 172)]),
        S(["Build 371 and 263 with counters.", "13 tens: swap 10 tens for 1 hundred: 634."], ["Draw a bar model: 371 and 263, ? on top.", "Then the column."],
          "“The ? is the whole: add.”", [COL("+", 371, 263), BAR_PW("?", [371, 263], "points")]),
    ],
    "wedo": [
        S(["Build 254 and 162 with counters.", "11 tens: swap 10 for 1 hundred: 416."], ["Draw the chart. Ring 10 tens."], "“10 tens make 1 hundred.”", [PV(254), COL("+", 254, 162)]),
        S(["For each sum, add only the ones, then only the tens.", "10 or more ones: across a 10. 10 or more tens: across a 100."], ["Write the ones sum and the tens sum under each addition."],
          "“Which column makes 10 or more?”", [COL("+", 438, 245), COL("+", 365, 172)]),
        S(["Build 637 and 295 with counters.", "12 ones: swap. 13 tens: swap again.", "2 swaps: 932."], ["Draw the column. Write each small 1 in a different color."],
          "“Count the exchanges.”", [COL("+", 637, 295), PV(637)]),
        S(["Build 346 with counters.", "Add counters until you have 627. Count what you added in each column."], ["Fill one column at a time, ones first."],
          "“What makes 7 ones? What makes 12 tens?”", [COL("+", 346, 281), PV(346)]),
        S(["Build 257 and 161. 11 tens: swap for 1 flat.", "4 hundreds, not 3: 418."], ["Draw Majid's column. Write the small 1 under the hundreds."],
          "“Where did the new hundred go?”", [COL("+", 257, 161), PV(257)]),
    ],
    "youdo": [
        S(["Build 281 and 436. 11 tens: swap for 1 hundred: 717."], ["Draw the chart. Ring 10 tens."], "“Write 1 ten, exchange 1 hundred.”", [COL("+", 281, 436), PV(281)]),
        S(["Build 187 and 471 on the chart. 15 tens: swap 10 for 1 hundred: 658."], ["Draw the counters. Ring 10 tens."], "“15 tens is 1 hundred and 5 tens.”", [PV(187), COL("+", 187, 471)]),
        S(["Build 392 and 144. 13 tens: exchange: 536."], ["Draw the chart. Ring 10 tens."], "“Tens make 10 or more: exchange.”", [COL("+", 392, 144), PV(392)]),
        S(["Build 248 and 390. 13 tens: exchange: 638."], ["Draw a bar: 248 and 390, ? on top."], "“The ? is the whole: add.”", [COL("+", 248, 390), BAR_PW("?", [248, 390], "stickers")]),
        S(["Build 345 and 258. 13 ones: swap. Now 10 tens: swap again.", "2 exchanges: 603."], ["Draw the column. Ring both small 1s."], "“Check every column.”", [COL("+", 345, 258), PV(345)]),
        S(["Add only the ones of each sum, then only the tens.", "Which one makes 10 or more?"], ["Write the ones sum and the tens sum under each."],
          "“Ones 10 or more: across a 10. Tens 10 or more: across a 100.”", [COL("+", 134, 209), COL("+", 482, 283)]),
        S(["Build 466 with counters.", "Add counters until you have 719. Count what you added in each column."], ["Fill one column at a time, ones first."],
          "“Did the tens make 10 or more?”", [COL("+", 466, 253), PV(466)]),
        S(["Turn 2: build 277 and 114 more: 391.", "Total: build 277 and 391: 668."], ["Draw a bar for turn 1 and a longer bar for turn 2.", "Add both bars."],
          "“First find turn 2. Then add both turns.”", [COL("+", 277, 114), COL("+", 277, 391)]),
    ],
    "exit": [
        S(["Build 284 and 135. 11 tens: exchange: 419."], ["Draw the chart. Ring 10 tens."], "“Ones, tens, then hundreds.”", [COL("+", 284, 135), PV(284)]),
        S(["Build 245 and 356. 11 ones: swap. 10 tens: swap: 601."], ["Write the ones sum and the tens sum."], "“Check the tens with the exchanged ten.”", [COL("+", 245, 356), PV(245)]),
    ],
}, [
    dict(intro="In this box we add 90 + 40.", steps=["9 tens and 4 tens is 13 tens.", "13 tens is 130."],
         point="Add the tens like ones: 9 + 4 = 13, so 90 + 40 = 130.", ell="Frame: “9 tens and 4 tens is ___ tens.”", tier2="Use 13 rods.",
         watch="Writing 13 or 1,030. Response: “13 tens. Write 130.”", tools=[BUN(130)],
         support=S(["Put out 9 rods and 4 rods.", "Count in 10s: 130."], ["Draw 9 sticks and 4 sticks. Count in 10s."], "“13 tens is 130.”", [BUN(130)])),
    dict(intro="In this box we find 5 × 6.", steps=["5 groups of 6, or 6 groups of 5.", "Count in 5s: 5, 10, 15, 20, 25, 30."],
         point="5 × 6 is the same as 6 fives: 30.", ell="Frame: “5 × 6 = ___.”", tier2="Count in 5s on fingers: 6 fingers.",
         watch="Writing 11 (adds). Response: “Groups of 5. Count in 5s.”", tools=[ARR(5, 6)],
         support=S(["Make 6 towers of 5 cubes.", "Count in 5s: 30."], ["Draw a 5 by 6 array. Count in 5s."], "“6 fives is 30.”", [ARR(5, 6), EQG(6, 5)])),
    dict(intro="In this box we count the vertices of a triangle.", steps=["A vertex is a corner.", "Touch each corner: 1, 2, 3.", "Write 3."],
         point="A triangle has 3 sides and 3 vertices.", ell="Frame: “A triangle has ___ vertices.”", tier2="Make a triangle with 3 straws.",
         watch="Writing 4. Response: “Touch each corner once.”", tools=[SHAPE("triangle", ("vertices",))],
         support=S(["Make a triangle with 3 straws.", "Touch each corner: 3."], ["Draw a triangle. Dot each corner."], "“3 corners: 3 vertices.”", [SHAPE("triangle", ("vertices",))])),
    dict(intro="In this box we count the money.", steps=["Start with 25.", "Count on 10: 35.", "Count on 5: 40."],
         point="Start with the biggest coin, then count on.", ell="Frame: “There are ___ dirhams.”", tier2="Touch each coin as you count.",
         watch="Writing 3 (counts coins). Response: “What is each coin worth?”", tools=[{"k": "coins", "coins": [25, 10, 5]}],
         support=S(["Use play coins: 25, 10, 5.", "Count on: 25, 35, 40."], ["Draw the coins. Write the total under each one."], "“Count the value.”", [{"k": "coins", "coins": [25, 10, 5]}])),
])

# ---------- best tools (best-tools wave G2; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# Base-ten blocks exchange first, then the column method it explains, then the place value chart.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "bundles", "tens": 13, "ones": 0}, {"k": "base10", "a": 90, "b": 40, "op": "+"}, {"k": "pvchart", "digits": 130}],
        [{"k": "array", "rows": 5, "cols": 6, "showTotal": True}, {"k": "equalgroups", "groups": 6, "each": 5, "total": 30}, {"k": "grid", "cols": 6, "rows": 5}],
        [{"k": "shapes2d", "shape": "triangle", "show": ["vertices"]}, {"k": "geoboard", "size": 5, "shapes": [[[0, 0], [4, 0], [2, 3]]], "show": ["sides"]}, {"k": "dots"}],
        [{"k": "coins", "coins": [25, 10, 5]}, {"k": "numberline", "from": 25, "to": 40, "step": 5, "labels": [25, 35, 40], "jumps": [[25, 35, "+10"], [35, 40, "+5"]]}],
    ],
    "prereq": [
        [{"k": "base10", "a": 130, "op": "show"}, {"k": "pvchart", "digits": 130}, {"k": "bundles", "tens": 13, "ones": 0}],
        [{"k": "base10", "a": 130, "op": "show"}, {"k": "pvchart", "digits": 130}],
        [{"k": "base10", "a": 156, "b": 128, "op": "+"}, {"k": "column", "op": "+", "a": 156, "b": 128}, {"k": "pvchart", "digits": 156}],
    ],
    "ido": [
        [{"k": "base10", "a": 243, "b": 172, "op": "+"}, {"k": "column", "op": "+", "a": 243, "b": 172}, {"k": "pvchart", "digits": 243}],
        [{"k": "base10", "a": 371, "b": 263, "op": "+"}, {"k": "column", "op": "+", "a": 371, "b": 263}, {"k": "pvchart", "digits": 371}],
    ],
    "wedo": [
        [{"k": "pvchart", "digits": 254}, {"k": "base10", "a": 254, "b": 162, "op": "+"}, {"k": "column", "op": "+", "a": 254, "b": 162}],
        [{"k": "base10", "a": 365, "op": "show"}, {"k": "column", "op": "+", "a": 438, "b": 245, "mode": "steps"}, {"k": "pvchart", "digits": 365}],
        [{"k": "base10", "a": 637, "b": 295, "op": "+"}, {"k": "column", "op": "+", "a": 637, "b": 295}, {"k": "pvchart", "digits": 637}],
        [{"k": "base10", "a": 346, "b": 281, "op": "+"}, {"k": "column", "op": "+", "a": 346, "b": 281}, {"k": "pvchart", "digits": 346}],
        [{"k": "base10", "a": 257, "b": 161, "op": "+"}, {"k": "column", "op": "+", "a": 257, "b": 161}, {"k": "pvchart", "digits": 257}],
    ],
    "youdo": [
        [{"k": "column", "op": "+", "a": 281, "b": 436}, {"k": "base10", "a": 281, "b": 436, "op": "+"}, {"k": "pvchart", "digits": 281}],
        [{"k": "pvchart", "digits": 187}, {"k": "base10", "a": 187, "b": 471, "op": "+"}, {"k": "column", "op": "+", "a": 187, "b": 471}],
        [{"k": "base10", "a": 392, "b": 144, "op": "+"}, {"k": "column", "op": "+", "a": 392, "b": 144}, {"k": "pvchart", "digits": 392}],
        [{"k": "base10", "a": 248, "b": 390, "op": "+"}, {"k": "column", "op": "+", "a": 248, "b": 390}, {"k": "pvchart", "digits": 248}],
        [{"k": "base10", "a": 345, "b": 258, "op": "+"}, {"k": "column", "op": "+", "a": 345, "b": 258}, {"k": "pvchart", "digits": 345}],
        [{"k": "base10", "a": 482, "op": "show"}, {"k": "column", "op": "+", "a": 134, "b": 209, "mode": "steps"}, {"k": "pvchart", "digits": 482}],
        [{"k": "base10", "a": 466, "b": 253, "op": "+"}, {"k": "column", "op": "+", "a": 466, "b": 253}, {"k": "pvchart", "digits": 466}],
        [{"k": "base10", "a": 277, "b": 114, "op": "+"}, {"k": "column", "op": "+", "a": 277, "b": 114}, {"k": "pvchart", "digits": 277}],
    ],
    "exit": [
        [{"k": "base10", "a": 284, "b": 135, "op": "+"}, {"k": "column", "op": "+", "a": 284, "b": 135}, {"k": "pvchart", "digits": 284}],
        [{"k": "base10", "a": 245, "b": 356, "op": "+"}, {"k": "column", "op": "+", "a": 245, "b": 356}, {"k": "pvchart", "digits": 245}],
    ],
})
# the Visual / concrete support card's own tools: (concrete_tool, visual_tool) per problem
set_support_tools(L, {
    "warm": [
        ([{"k": "base10", "a": 90, "b": 40, "op": "+"}, {"k": "pvchart", "digits": 90}], {"k": "bundles", "tens": 13, "ones": 0}),
        ({"k": "equalgroups", "groups": 6, "each": 5, "total": 30}, {"k": "array", "rows": 5, "cols": 6, "showTotal": True}),
        ({"k": "shapes2d", "shape": "triangle", "show": ["vertices"]}, {"k": "dots"}),
        ({"k": "coins", "coins": [25, 10, 5]}, {"k": "numberline", "from": 25, "to": 40, "step": 5, "labels": [25, 35, 40], "jumps": [[25, 35, "+10"], [35, 40, "+5"]]}),
    ],
    "prereq": [
        ([{"k": "base10", "a": 130, "op": "show"}, {"k": "pvchart", "digits": 130}], {"k": "bundles", "tens": 13, "ones": 0}),
        ([{"k": "base10", "a": 130, "op": "show"}, {"k": "pvchart", "digits": 130}], {"k": "pvchart", "digits": 130}),
        ([{"k": "base10", "a": 156, "b": 128, "op": "+"}, {"k": "pvchart", "digits": 156}], {"k": "pvchart", "digits": 156}),
    ],
    "ido": [
        ([{"k": "base10", "a": 243, "b": 172, "op": "+"}, {"k": "pvchart", "digits": 243}], {"k": "pvchart", "digits": 243}),
        ([{"k": "base10", "a": 371, "b": 263, "op": "+"}, {"k": "pvchart", "digits": 371}], {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [371, 263], "unit": "points"}),
    ],
    "wedo": [
        ([{"k": "base10", "a": 254, "b": 162, "op": "+"}, {"k": "pvchart", "digits": 254}], {"k": "pvchart", "digits": 254}),
        ({"k": "pvchart", "digits": 365}, {"k": "column", "op": "+", "a": 438, "b": 245, "mode": "steps"}),
        ([{"k": "base10", "a": 637, "b": 295, "op": "+"}, {"k": "pvchart", "digits": 637}], {"k": "column", "op": "+", "a": 637, "b": 295}),
        ([{"k": "base10", "a": 346, "b": 281, "op": "+"}, {"k": "pvchart", "digits": 346}], {"k": "column", "op": "+", "a": 346, "b": 281}),
        ([{"k": "base10", "a": 257, "b": 161, "op": "+"}, {"k": "pvchart", "digits": 257}], {"k": "column", "op": "+", "a": 257, "b": 161}),
    ],
    "youdo": [
        ([{"k": "base10", "a": 281, "b": 436, "op": "+"}, {"k": "pvchart", "digits": 281}], {"k": "pvchart", "digits": 281}),
        ([{"k": "base10", "a": 187, "b": 471, "op": "+"}, {"k": "pvchart", "digits": 187}], {"k": "pvchart", "digits": 187}),
        ([{"k": "base10", "a": 392, "b": 144, "op": "+"}, {"k": "pvchart", "digits": 392}], {"k": "pvchart", "digits": 392}),
        ([{"k": "base10", "a": 248, "b": 390, "op": "+"}, {"k": "pvchart", "digits": 248}], {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [248, 390], "unit": "stickers"}),
        ([{"k": "base10", "a": 345, "b": 258, "op": "+"}, {"k": "pvchart", "digits": 345}], {"k": "column", "op": "+", "a": 345, "b": 258}),
        ({"k": "pvchart", "digits": 482}, {"k": "column", "op": "+", "a": 134, "b": 209, "mode": "steps"}),
        ([{"k": "base10", "a": 466, "b": 253, "op": "+"}, {"k": "pvchart", "digits": 466}], {"k": "column", "op": "+", "a": 466, "b": 253}),
        ([{"k": "base10", "a": 277, "b": 114, "op": "+"}, {"k": "pvchart", "digits": 277}], {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [277, 114], "answer": 391}),
    ],
    "exit": [
        ([{"k": "base10", "a": 284, "b": 135, "op": "+"}, {"k": "pvchart", "digits": 284}], {"k": "pvchart", "digits": 284}),
        ([{"k": "base10", "a": 245, "b": 356, "op": "+"}, {"k": "pvchart", "digits": 245}], {"k": "column", "op": "+", "a": 245, "b": 356, "mode": "steps"}),
    ],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 90 + 40 with your number cards.', choices=[120, 130, 140], answer=130, correct_when='Shows 130 (number cards, arrow cards or base ten): 130', tool={'k': 'bundles', 'tens': 13, 'ones': 0}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 5 × 6 with your number cards.', choices=[20, 30, 40], answer=30, correct_when='Shows 30 (the number cards): 30', tool={'k': 'array', 'rows': 5, 'cols': 6, 'showTotal': True}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3', tool={'k': 'shapes2d', 'shape': 'triangle', 'show': ['vertices']}),
        dict(mode='tap', card='word', prompt='Point to how much money.', choices=['30 dh', '40 dh', '50 dh'], answer='40 dh', correct_when='Points to or taps 40 dh: 40 dh', tool={'k': 'coins', 'coins': [25, 10, 5]}),
    ],
    "prereq": [
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[12, 13, 14], answer=13, correct_when='Shows 13 tens (the number cards): 13 tens', tool={'k': 'base10', 'a': 130, 'op': 'show'}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ hundred ... tens.', 'choices': [0, 1, 2], 'answer': 1, 'card': 'fingers'}, {'prompt': '1 hundred ___ tens.', 'choices': [2, 3, 4], 'answer': 3, 'card': 'fingers'}], correct_when='Says 1 hundred 3 tens (or holds up the number cards): 1 hundred 3 tens', tool={'k': 'base10', 'a': 130, 'op': 'show'}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 156 + 128 with your number cards.', choices=[283, 284, 285], answer=284, correct_when='Shows 284 (number cards, arrow cards or base ten): 284', tool={'k': 'base10', 'a': 156, 'b': 128, 'op': '+'}),
    ],
    "ido": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 243 + 172 with your number cards.', choices=[414, 415, 416], answer=415, correct_when='Shows 415 (number cards, arrow cards or base ten): Ones 3 + 2 = 5 · Tens 4 + 7 = 11 tens = 1 hundred 1 ten · Hundreds 2 + 1 + 1 = 4 · 243 + ...', tool={'k': 'base10', 'a': 243, 'b': 172, 'op': '+'}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 371 + 263 with your number cards.', choices=[633, 634, 635], answer=634, correct_when='Shows 634 (number cards, arrow cards or base ten): Ones 4 · Tens 13 tens = 1 hundred 3 tens · Hundreds 3 + 2 + 1 = 6 · 634 points', tool={'k': 'base10', 'a': 371, 'b': 263, 'op': '+'}),
    ],
    "wedo": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 254 + 162 with your number cards.', choices=[415, 416, 417], answer=416, correct_when='Shows 416 (number cards, arrow cards or base ten): 11 tens · 254 + 162 = 416', tool={'k': 'pvchart', 'digits': 254}),
        dict(mode='say', prompt='Tell me your answer.', frame='The tens make 13, so it is across a ___.', correct_when='Says it (or points while the adult says it): Across a 10: 438 + 245, 527 + 216 · Across a 100: 365 + 172, 281 + 446', tool={'k': 'base10', 'a': 365, 'op': 'show'}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 637 + 295 with your number cards.', choices=[931, 932, 933], answer=932, correct_when='Shows 932 (number cards, arrow cards or base ten): 2 exchanges: 12 ones, 13 tens · 637 + 295 = 932', tool={'k': 'base10', 'a': 637, 'b': 295, 'op': '+'}),
        dict(mode='say', prompt='Tell me the missing digits.', frame='The missing digits are ___ and ___.', correct_when='Says them (or holds up the digit cards): Ones: 6 + 1 = 7 · Tens: 4 + 8 = 12 · 346 + 281 = 627', tool={'k': 'base10', 'a': 346, 'b': 281, 'op': '+'}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Majid correct?', choices=['yes', 'no'], answer='no', correct_when='Shows no: No. 5 tens + 6 tens = 11 tens: exchange. 2 + 1 + 1 = 4 hundreds. 257 + 161 = 418', tool={'k': 'base10', 'a': 257, 'b': 161, 'op': '+'}),
    ],
    "youdo": [
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[716, 717, 718], answer=717, correct_when='Shows 717 (number cards, arrow cards or base ten): 717', tool={'k': 'base10', 'a': 281, 'b': 436, 'op': '+'}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 187 + 471 with your number cards.', choices=[657, 658, 659], answer=658, correct_when='Shows 658 (number cards, arrow cards or base ten): 15 tens: exchange · 658', tool={'k': 'pvchart', 'digits': 187}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 392 + 144 with your number cards.', choices=[535, 536, 537], answer=536, correct_when='Shows 536 (number cards, arrow cards or base ten): 536', tool={'k': 'base10', 'a': 392, 'b': 144, 'op': '+'}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 248 + 390 with your number cards.', choices=[637, 638, 639], answer=638, correct_when='Shows 638 (number cards, arrow cards or base ten): 638 stickers', tool={'k': 'base10', 'a': 248, 'b': 390, 'op': '+'}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Amal correct?', choices=['yes', 'no'], answer='no', correct_when='Shows no: No. 13 ones and 10 tens: 2 exchanges. 603', tool={'k': 'base10', 'a': 345, 'b': 258, 'op': '+'}),
        dict(mode='say', prompt='Tell me your answer.', frame='Across a 10: 134 + 209, 375 + ___.', correct_when='Says it (or points while the adult says it): Across a 10: 134 + 209, 375 + 215 · Across a 100: 482 + 283, 794 + 114', tool={'k': 'base10', 'a': 482, 'op': 'show'}),
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': 'The missing digits are ___ and ... and ....', 'choices': [465, 466, 467], 'answer': 466, 'card': 'number'}, {'prompt': 'The missing digits are 466 and ___ and ....', 'choices': [252, 253, 254], 'answer': 253, 'card': 'number'}, {'prompt': 'The missing digits are 466 and 253 and ___.', 'choices': [718, 719, 720], 'answer': 719, 'card': 'number'}], correct_when='Says them (or holds up the digit cards): 466 + 253 = 719 (6, 5, 7)', tool={'k': 'base10', 'a': 466, 'b': 253, 'op': '+'}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 277 + 114 with your number cards.', choices=[390, 391, 392], answer=391, correct_when='Shows 391 (number cards, arrow cards or base ten): Second turn 391 · 277 + 391 = 668 points', tool={'k': 'base10', 'a': 277, 'b': 114, 'op': '+'}),
    ],
    "exit": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 284 + 135 with your number cards.', choices=[418, 419, 420], answer=419, correct_when='Shows 419 (number cards, arrow cards or base ten): 11 tens: exchange · 419', tool={'k': 'base10', 'a': 284, 'b': 135, 'op': '+'}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='false', correct_when='Shows false: False. 11 ones: exchange. 4 + 5 + 1 = 10 tens: exchange. 601', tool={'k': 'base10', 'a': 245, 'b': 356, 'op': '+'}),
    ],
})
