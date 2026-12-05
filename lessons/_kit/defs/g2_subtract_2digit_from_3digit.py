"""G2 · Subtract a 2-digit number from a 3-digit number.
Sources: WRM Y3 Autumn Block 2 Step 18 teaching slides, worksheet, TA pre-teach and its Guide D teaching guide
(Curriculum Hub). Pictures are redrawn for SPED/ELL: only the 3-digit number is made; exchanged pieces stay as
dashed, crossed-out ghosts and the 10 new pieces sit in a dashed ring. The column method lines the 2-digit number up
under the tens and ones (defs/_w07_g2.py). Tiny's mistake shows the 2-digit number in the wrong columns."""
import svg
from lessons import BOX, SBOX, choices, lines
from defs._yb24 import gd as _gd, upgrade, calc as wcalc, Wm, wq, finish, COLT, PVT
from defs._yb24 import choices as mc
from lessons import coins_svg
from defs._w07_g2 import pvc, colm, side, cmp, frame, eqn, pick
from defs._yb24 import colm as _colm4
colm = lambda *a, **k: _colm4(*a, n=3, **k)      # H T O, centered in its cell

L = dict(
    id="G2_Subtract_2digit_from_3digit", warm_h=30, check_h=48,
    tools=["pvchart", "pv100", "pv10", "pv1", "rod"],
    grade="Grade 2",
    title="Subtract a 2-digit number from a 3-digit number",
    ican="I can line up the digits and subtract a 2-digit number from a 3-digit number.",
    ccss="2.NBT.B.7",
    wrm="WRM Year 3 · Autumn Block 2 · Step 18",
    warm_domains=["Money", "Shapes", "Data", "Time"],
    # warm-up: L["warm4"] at the end of the file (yb24 upgrade; the old US-coin warm rows are gone)
    prereq=[
        dict(q=f'<p class="big">12 tens − 4 tens = {SBOX} tens</p>', a="8 tens", slide="12 tens − 4 tens = ___ tens"),
        dict(q=f'Count back in tens.<p class="big">150, 140, 130,</p><p class="big">{SBOX}</p>', a="120", slide="Count back in tens: 150, 140, 130, ___"),
        dict(q=f'<p class="big">372 − 145 = {SBOX}</p>', a="227", slide="372 − 145 = ___", calc=False),
    ],
    intro=dict(
        vocab=[("line up", "ones under ones, tens under tens"), ("exchange", "swap 1 ten for 10 ones"), ("no tens", "a 0 in the tens column")],
        svg=pvc([(1, 9, 11)], ghost={0: (1, 1, 0)}, ring=[(0, 2)]),
        rule="Line up the 2-digit number under the tens and ones. Subtract the ones, then the tens, then the hundreds. Not enough? Exchange.",
        stem="There are no tens, so I exchange 1 hundred for 10 tens, then 1 ten for 10 ones.",
    ),
    ido=[
        dict(prompt="Work out 351 − 26. Line up the digits.", svg=colm("351", "26", "−", exch={1: "4"}, gets={2}),
             work="", a="Ones: 1 − 6, exchange: 11 − 6 = 5 · Tens: 4 − 2 = 2 · Hundreds: 3 · 325",
             notes="SAY: '26 has 2 tens and 6 ones. It goes under the tens and ones.' 'Ones: 1 − 6? Not enough. Exchange 1 ten for 10 ones.' Cross out 5, write 4, small 1 by the ones. '11 − 6 = 5. 4 − 2 = 2. 3 hundreds: nothing to take. 325.' ASK: 'Why do we still write the 3?'"),
        dict(prompt="Work out 201 − 37. There are no tens!", svg=colm("201", "37", "−", exch={0: "1", 1: "9"}, gets={2}),
             work="", a="Exchange 1 hundred for 10 tens, then 1 ten for 10 ones: 1 hundred, 9 tens, 11 ones · 11 − 7 = 4 · 9 − 3 = 6 · 1 · 164",
             notes="SAY: 'Ones: 1 − 7? Not enough. Can I exchange a ten? There are no tens!' 'First exchange 1 hundred for 10 tens. Now 1 hundred, 10 tens.' 'Then exchange 1 ten for 10 ones: 9 tens, 11 ones.' '11 − 7 = 4. 9 − 3 = 6. 1. 164.' ASK: 'Why is the 0 now a 9?'"),
        dict(prompt="Tiny says 526 − 31 = 216. Is Tiny right?", svg=colm("526", "31 ", "−", ans="216"),
             work=frame(pick("Yes", "No")),
             a="No. Tiny put 31 under the hundreds and tens. 526 − 31 = 495",
             notes="SAY: 'Look where Tiny wrote 31. The 3 is in the hundreds!' ASK: 'What is the value of the 3 in 31?' (30). Rewrite with 31 under the tens and ones: 6 − 1 = 5, 2 − 3: exchange, 12 − 3 = 9, 4. 495."),
    ],
    wedo=[
        dict(prompt="Use base 10. Work out 253 − 27.", svg=colm("253", "27", "−"),
             work="", a="3 − 7: exchange, 4 tens 13 ones · 13 − 7 = 6 · 4 − 2 = 2 · 2 · 226",
             notes="Partners: A lines up 27 and checks each column, B moves the base 10. Swap a rod for 10 cubes. 13 − 7 = 6, 4 − 2 = 2, 2 hundreds: 226. Both say the stem."),
        dict(prompt="Layla has 180 stickers. Saad has 72 stickers. Find how many more stickers Layla has.",
             svg=colm("180", "72", "−"),
             work="", a="0 − 2: exchange, 7 tens 10 ones · 10 − 2 = 8 · 7 − 7 = 0 · 1 · 108",
             notes="ASK: 'How many more: add or subtract?' (subtract: find the difference). '0 − 2? Exchange a ten: 7 tens, 10 ones. 10 − 2 = 8. 7 − 7 = 0: write 0. 1 hundred.' 108. Watch for 18 (no 0 tens)."),
        dict(prompt="Work out. There are no tens and no ones.", calc=True,
             work=eqn("400 − 26 = {B}"), a="Exchange 1 hundred for 10 tens, then 1 ten for 10 ones: 3 hundreds, 9 tens, 10 ones · 10 − 6 = 4 · 9 − 2 = 7 · 3 · 374",
             notes="Choral: 'Ones: 0 − 6? No ones. Tens? No tens. Exchange a hundred first.' '3 hundreds, 10 tens. Exchange a ten: 9 tens, 10 ones.' 10 − 6 = 4, 9 − 2 = 7, 3: 374."),
        dict(prompt="True or false? Work it out. Circle one.", svg="",
             work='<p class="big">531 − 42 = 489</p>' + frame(pick("True", "False")), a="True. 1 − 2: exchange, 11 − 2 = 9 · 2 − 4: exchange, 12 − 4 = 8 · 4 · 489 (2 exchanges)",
             notes="ASK: 'Ones: enough?' (no: exchange, 11 − 2 = 9). 'Tens: now 2 tens − 4 tens. Enough?' (no: exchange a hundred, 12 − 4 = 8). '4 hundreds.' 489, so the sentence is true."),
    ],
    youdo=[
        dict(stars=1, prompt="Complete the column subtraction.", svg=colm("426", "82", "−"), work="", a="6 − 2 = 4 · 12 − 8 = 4 · 3 · 344"),
        dict(wide=True, stars=1, prompt="Use the place value chart. Work out 265 − 38.", svg=pvc([(2, 6, 5)], write=True),
             work=eqn("265 − 38 = {B}"), a="5 tens 15 ones · 227"),
        dict(stars=1, prompt="Work out. Use the column method.", work=eqn("538 − 75 = {B}"), a="463", calc=True),
        dict(stars=2, prompt="A rope is 212 cm long. 42 cm is cut off. Find how long the rope is now.",
             work=eqn("212 − 42 = {B} cm"), a="170 cm"),
        dict(stars=2, prompt="A school has 300 chairs. 47 chairs are in the hall. Find how many chairs are not in the hall.",
             work=eqn("300 − 47 = {B} chairs"), a="253 chairs"),
        dict(stars=2, prompt="Circle the answer to 605 − 48.", work=mc(["643", "557", "567", "553"]), a="557 (5 − 8: exchange a ten, 15 − 8 = 7 · 0 − 4: exchange a hundred, 9 − 4 = 5 · 5)"),
        dict(stars=3, prompt="Fatima works out 357 − 29 = 332. Explain the mistake Fatima made.",
             work=lines(1) + eqn("357 − 29 = {B}"), a="Fatima did 9 − 7 in the ones, not an exchange. 357 − 29 = 328"),
        dict(stars=3, prompt="Find the missing digits.", svg=colm("4?5", "7?", "−", ans="376"), work="", a="455 − 79 = 376 (5 and 9)"),
    ],
    exit=[
        dict(wide=True, prompt="Work out 463 − 38. Line up the digits.", work=eqn("463 − 38 = {B}"), a="13 − 8 = 5 · 5 − 3 = 2 · 4 · 425"),
        dict(wide=True, prompt="302 has no tens. Work out 302 − 45.", work=eqn("302 − 45 = {B}"),
             a="Exchange a hundred, then a ten: 2 hundreds, 9 tens, 12 ones · 12 − 5 = 7 · 9 − 4 = 5 · 2 · 257"),
    ],
)

# ---------- Guide D (Y3 Aut B2 Step 18), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y3 · Autumn · Block 2 · Step 18 · Subtract a 2-digit number from a 3-digit number"
L["guide_url"] = "https://drive.google.com/file/d/1m_VV9_WgeBEZbV1_yOPaXfi4mAUUin42/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>Line up the 2-digit number under the tens and ones, then subtract column by column, exchanging when there are not enough: “There are no tens, so I exchange 1 hundred for 10 tens, then 1 ten for 10 ones.”</p>
<div class="dnm"><b>Do not miss:</b> the hundreds digit still goes in the answer. A 0 in the top number means exchange from the next column along.</div>
<h4>Key model</h4><p>Base 10 or place value counters for the 3-digit number only, beside the column method.</p>
<h4>Avoid</h4><p>“Borrow”: say “exchange”. Exchanging 1 hundred straight for 10 ones: go through the tens (1 hundred for 10 tens, then 1 ten for 10 ones). Writing the 2-digit number from the left. Taking the smaller digit from the bigger one.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>Students do one side: ★ Try this or ★★ Challenge. 4 minutes. Rotate: money, shapes, data, time.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>12 tens − 4 tens = 8 tens.</li><li>Count back in tens: 150, 140, 130, 120.</li><li>Column subtraction with an exchange: 372 − 145 = 227.</li></ul>
<div class="dnm"><b>Gate:</b> if a student cannot exchange a ten, reteach the across a 10 lesson with counters first. instructional assistant pre-teach: 351 − 26 with base 10.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>line up</b> = ones under ones, tens under tens</li><li><b>exchange</b> = swap 1 ten for 10 ones</li><li><b>no tens</b> = a 0 in the tens column</li></ul>
<h4>Teacher words</h4><ul><li>“Where does the 2-digit number go? How do you know?”</li><li>“Are there enough ones? Enough tens?”</li><li>“There are no tens. What can you exchange?”</li></ul>
<h4>Routine</h4><p>Line up, make the top number, check the ones, check the tens, exchange where needed, subtract, write the hundreds digit, read the answer back.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>351 − 26: line up, one exchange.</li><li>201 − 37: no tens, so exchange a hundred and then a ten.</li></ol>
<h4>Watch for</h4><ul><li><b>Hundreds digit left out (25 for 351 − 26):</b> “3 hundreds take away nothing is 3 hundreds.”</li><li><b>0 tens: student gets stuck:</b> “No tens? Exchange a hundred first.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>We Do 2: partners find Tiny's mistake (31 written in the wrong columns). A lines up the 2-digit number and says “enough” or “not enough” for each column, B moves the base 10 and writes; swap.</p>
<h4>Watch for</h4><ul><li><b>Agreeing with Tiny's 216:</b> “What is the value of the 3 in 31?”</li><li><b>True or false: circling before working it out:</b> “Work it out first.”</li><li><b>400 − 26 = 426 or 384:</b> “Exchange through the 0: a hundred, then a ten.”</li></ul>
<h4>If stuck</h4><p>Build the top number with base 10 and act out each exchange before writing anything.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep base 10 and a chart on the tables. Plain subtractions have grid paper: write the 2-digit number under the tens and ones.</p>
<h4>Skip if overloaded</h4><p>Protect: line up, exchange, write the hundreds digit. Layla's ★ problem: 108, not 18 (“7 − 7 is 0 tens. Write the 0.”). Leave the ★★★ mistake and missing digits until one exchange is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>463 − 38 = 425. Shows: lines up, one exchange.</li><li>302 − 45 = 257. Shows: exchanges through a 0.</li></ul>
<h4>Show call</h4><p>Show Aisha's 602 − 35 = 633. “What did Aisha do?” (5 − 2 and 3 − 0: smaller from bigger.) “What is the right answer?” (567.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (one side) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“There are no tens, so I exchange 1 hundred for 10 tens, then 1 ten for 10 ones.” “I can’t take ___ from ___, so I exchange.”</p><h4>Support</h4><p>Base 10, place value counters and a place value chart.</p>""",
}
L["warm_guide"] = _gd(point="Warm-up is review, not new learning. Students choose one side.", tier2="Read the ★ questions aloud. Have coins, shapes and a clock on the table.")
L["learn_guide"] = _gd(point="Line up the 2-digit number under the tens and ones. A 0 means exchange from the next column along.",
                       ell="Pre-teach 3 words only: line up, exchange, no tens. Point to a 0 in the tens and say “no tens”.",
                       student="“There are no tens, so I exchange 1 hundred for 10 tens, then 1 ten for 10 ones.” Choral, partner, alone.",
                       tier2="Model before procedure: build 201 with base 10 and act out both exchanges before writing.")
for p, g in zip(L["prereq"], [
    _gd(point="Subtract tens from a teen number of tens.", say="“12 tens. Take away 4 tens.”",
        ell="Frame: “12 tens minus 4 tens is ___ tens.”",
        tier2="12 ten rods; take 4 away.",
        watch="Writing 16 (adding). Response: “Minus means take away.”"),
    _gd(point="Count back in tens past a hundred.", say="“150, 140, 130. What comes next?”",
        ell="Frame: “10 less than 130 is ___.”",
        tier2="Count back with ten rods.",
        watch="Writing 129 (counts back 1). Response: “We count back in tens: take 1 ten.”"),
    _gd(point="Column subtraction with one exchange.", say="“Ones: 2 − 5? Exchange.”",
        ell="Frame: “I can’t take 5 ones from 2 ones, so I exchange.”",
        tier2="Counters for 372.",
        watch="233 (5 − 2). Response: “Bottom from top. Not enough? Exchange.”",
        stuck="Gate: if the exchange is not secure, reteach it with counters before the lesson."),
]): p["guide"] = g
for p, g in zip(L["ido"], [
    _gd(point="Line up 26 under the tens and ones; exchange a ten.", say="“1 − 6? Not enough. Exchange 1 ten for 10 ones.”",
        student="“I can’t take 6 ones from 1 one, so I exchange 1 ten for 10 ones.”",
        ell="Point to each column and say the digit's value. Students echo.",
        tier2="Students build 351 with base 10 and do the swap with you.",
        watch="Writing 25 (no hundreds digit). Response: “3 hundreds take away nothing is 3 hundreds.”"),
    _gd(point="No tens: exchange a hundred, then a ten.", say="“There are no tens. Exchange 1 hundred for 10 tens first.”",
        student="“There are no tens, so I exchange 1 hundred for 10 tens, then 1 ten for 10 ones.”",
        ell="Act out both swaps with base 10. Frame: “First I ___. Then I ___.”",
        tier2="Students build 201 and do both swaps.",
        watch="Writing 236 (smaller from bigger). Response: “1 − 7? Not enough. Exchange.”"),
    _gd(point="Find the mistake: 31 was not lined up.", say="“Look where Tiny wrote 31.”",
        student="“Tiny put the 3 in the hundreds, but it has a value of 30.”",
        ell="Frame: “Tiny put ___ in the ___ column.”",
        tier2="Build 31 with base 10: no hundreds flats.",
        watch="Agreeing with 216. Response: “Is 31 more than 100? Can it take away 3 hundreds?”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="Line up, then exchange with base 10.", say="“3 − 7? Not enough. Swap a rod for 10 cubes.”",
        student="“I can’t take 7 ones from 3 ones, so I exchange 1 ten for 10 ones.”",
        ell="Partners say the stem together, then one alone.",
        tier2="Partner A moves the base 10 while partner B writes.",
        watch="234 (7 − 3). Response: “Bottom from top. Exchange.”"),
    _gd(point="Find the difference: subtract.", say="“How many more: find the difference.”",
        student="“180 − 72 = 108. Layla has 108 more.”",
        ell="Pre-teach “how many more”. Frame: “Layla has ___ more.”",
        tier2="Draw the two bars; point to the gap.",
        watch="18 (0 tens missing). Response: “7 − 7 is 0 tens. Write the 0.”"),
    _gd(point="Exchange through two 0s.", say="“No ones. No tens. Exchange a hundred first.”",
        student="“There are no tens, so I exchange 1 hundred for 10 tens, then 1 ten for 10 ones.”",
        ell="Frame: “First I ___. Then I ___.”",
        tier2="Counters on a chart; act out both swaps.",
        watch="426 (6 − 0 and 2 − 0). Response: “Can you take 6 from 0? Exchange.”"),
    _gd(point="Two exchanges.", say="“Ones: exchange a ten. Tens: exchange a hundred.”",
        student="“I made 2 exchanges, so the tens digit changed twice.”",
        ell="Frame: “First I exchange ___. Then I exchange ___.”",
        tier2="Base 10 on a chart; do each swap before writing.",
        watch="499 (tens not reduced after the first exchange). Response: “How many tens after the first swap?”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="One exchange in the tens.",
        steps="1. Ones: 6 − 2 = 4. 2. Tens: 2 − 8? Exchange a hundred: 12 − 8 = 4. 3. Hundreds: 4 − 1 = 3.",
        tell="“Cross out the 4, write 3 above. Put a small 1 by the tens.”",
        ell="Say the stem before writing.",
        tier2="Base 10 and a chart on the desk.",
        watch="464 (8 − 2 in the tens). Response: “Bottom from top. Exchange.”"),
    _gd(point="Use the chart: exchange a ten.",
        steps="1. Ones: 5 − 8? Exchange: 5 tens 15 ones. 2. 15 − 8 = 7. 3. Tens: 5 − 3 = 2. 4. Hundreds: 2.",
        tell="“Cross out a ten counter. Draw 10 ones.”",
        ell="Frame: “I can’t take 8 ones from 5 ones, so I exchange.”",
        tier2="Real counters on a chart.",
        watch="237 (tens not reduced). Response: “You used a ten. How many tens now?”"),
    _gd(point="Line up and subtract on grid paper.",
        steps="1. Write 538. 2. Write 75 under the 3 and 8. 3. Ones: 8 − 5 = 3. 4. Tens: 3 − 7? Exchange: 13 − 7 = 6. 5. Hundreds: 4.",
        tell="“Line up from the ones.”",
        ell="Frame: “I put 7 in the tens column because it has a value of 70.”",
        tier2="Shade the H column for 75.",
        watch="Writing 75 under the 5 and 3. Response: “What is the value of the 7?”"),
    _gd(point="A length word problem with an exchange.",
        steps="1. Cut off: subtract. 2. Ones: 2 − 2 = 0. 3. Tens: 1 − 4? Exchange: 11 − 4 = 7. 4. Hundreds: 1.",
        tell="“Write cm after the answer.”",
        ell="Pre-teach “rope” and “cut off” with a strip of paper.",
        tier2="Draw a bar: 212 split into 42 and ?.",
        watch="17 (drops the 0 ones). Response: “0 ones is a digit. Write it.”"),
    _gd(point="Exchange through two 0s.",
        steps="1. Ones: 0 − 7? No tens either. 2. Exchange a hundred: 2 hundreds 10 tens. 3. Exchange a ten: 9 tens 10 ones. 4. 10 − 7 = 3. 5. 9 − 4 = 5. 6. 2.",
        tell="“No tens? Exchange a hundred first.”",
        ell="Frame: “There are no tens, so I ___.”",
        tier2="Counters for 300 on a chart.",
        watch="347 (7 − 0 and 4 − 0). Response: “Can you take 7 from 0?”"),
    _gd(point="Two exchanges.",
        steps="1. Ones: 2 − 8? Exchange: 12 − 8 = 4. 2. Tens: 5 − 7? Exchange: 15 − 7 = 8. 3. Hundreds: 3.",
        tell="“Count the exchanges as you go.”",
        ell="Frame: “I made ___ exchanges.”",
        tier2="Base 10 beside the grid.",
        watch="394 (tens not reduced after the first exchange). Response: “How many tens after the first swap?”"),
    _gd(point="Find the mistake: smaller from bigger.",
        steps="1. Ones: 7 − 9? Not enough. 2. Exchange: 4 tens 17 ones. 3. 17 − 9 = 8. 4. 4 − 2 = 2. 5. 3.",
        tell="“Fatima did 9 − 7. Can you take 9 from 7?”",
        ell="Frame: “Fatima did ___. Fatima needed to exchange.”",
        tier2="Counters for 357.",
        watch="Agreeing with 332. Response: “Which digit is on top in the ones?”",
        reveals="Whether the student knows the column order matters. Skip if overloaded."),
    _gd(point="Missing digits: think about the exchanges.",
        steps="1. Ones: 15 − ? = 6, so 9 and a ten was exchanged. 2. Tens: ? − 1 − 7 gives 7, so a hundred was exchanged: 15 − 1 − 7 = 7, the digit is 5. 3. Hundreds: 4 − 1 = 3.",
        tell="“The answer has 6 ones but the top has 5. What does that tell you?”",
        ell="Frame: “The missing digit is ___ because ___.”",
        tier2="Try each digit with counters.",
        watch="Writing 1 in the ones (does 6 − 5). Response: “Top take bottom gives the answer.”",
        reveals="Reasons about two exchanges. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="Line up and subtract with one exchange.",
        ell="Read the task aloud once.",
        tier2="Place value chart on the desk; no adult prompting.",
        watch="435 (8 − 3). Note it for tomorrow.",
        reveals="Lines up and exchanges a ten."),
    _gd(point="Exchange through a 0.",
        ell="Read the task aloud once.",
        tier2="No adult prompting.",
        watch="343 (5 − 2 and 4 − 0). Note who does not exchange through the 0.",
        reveals="Exchanges a hundred, then a ten."),
]): p["guide"] = g


# ---------- Year build yb24 (24 Nov): spaced 4-box warm-up (Qatari money), student line, intro / steps / tools,
# test formats (column, true or false, 4-option choice), the why behind each exchange ----------
C = lambda a, b: COLT(a, b, "-")
P3 = lambda v: PVT(v, ("H", "T", "O"))
WARM4 = [
    wcalc("14 − 6 =", "8", "Subtraction facts", "fluency"),
    Wm(wq("Count the money.", coins_svg([50, 25, 10], grade="Grade 2"), "{B} dirhams"), "85 dirhams",
       "Count the money: 50 dh, 25 dh, 10 dh. ___ dirhams", "Money", "last term"),
    Wm(wq("Write the number.<br>4 hundreds, 0 tens, 7 ones.", None, "{B}"), "407", "4 hundreds, 0 tens, 7 ones = ___", "Place value", "last month"),
    wcalc("45 + 32 =", "77", "Addition", "last week"),
]
upgrade(L, {
    "prereq": [
        dict(intro="In this problem we take 4 tens from 12 tens.", steps=["Show 12 ten rods.", "Take away 4 rods.", "Count the rods left: 8 tens."], tools=[{"k": "bundles", "tens": 12, "ones": 0}],
             point="Tens are counted like ones: 12 tens take away 4 tens is 8 tens, because 12 − 4 = 8."),
        dict(intro="In this problem we count back in tens past 100.", steps=["Say 150, 140, 130.", "Take 1 more ten away.", "Write 120."],
             tools=[{"k": "numberline", "from": 100, "to": 160, "step": 10, "labels": "all", "jumps": [[150, 140, "−10"], [140, 130, "−10"], [130, 120, "−10"]]}]),
        dict(intro="In this problem we subtract with one exchange.", steps=["Ones: 2 − 5? Not enough.", "Exchange 1 ten for 10 ones: 12 − 5 = 7.", "Tens: 6 − 4 = 2. Hundreds: 3 − 1 = 2.", "Write 227."],
             tools=[C(372, 145), P3(372)]),
    ],
    "ido": [
        dict(intro="In this problem we work out 351 − 26.", steps=["Write 26 under the tens and ones.", "Ones: 1 − 6? Exchange 1 ten for 10 ones.", "11 − 6 = 5. Tens: 4 − 2 = 2.", "Hundreds: 3. Write 325."],
             tools=[C(351, 26), P3(351)], point="An exchange does not change the number: 351 is still 3 hundreds, 4 tens and 11 ones, so we can now take 6 ones."),
        dict(intro="In this problem 201 has no tens.", steps=["Ones: 1 − 7? No tens to exchange.", "Exchange 1 hundred for 10 tens.", "Exchange 1 ten for 10 ones: 1 hundred, 9 tens, 11 ones.", "11 − 7 = 4. 9 − 3 = 6. 1. Write 164."],
             tools=[C(201, 37), P3(201)], point="We must go through the tens: 1 hundred is 10 tens, then 1 ten is 10 ones. That is why the 0 becomes a 9."),
        dict(intro="In this problem we check Tiny's answer.", steps=["Look where Tiny wrote 31.", "The 3 is in the hundreds: wrong.", "Write 31 under the tens and ones.", "Work out 526 − 31 = 495."],
             tools=[C(526, 31)]),
    ],
    "wedo": [
        dict(intro="In this problem we use base 10 for 253 − 27.", steps=["Make 253.", "Ones: 3 − 7? Swap a rod for 10 cubes.", "13 − 7 = 6. Tens: 4 − 2 = 2.", "Hundreds: 2. Write 226."],
             tools=[C(253, 27), {"k": "bundles", "tens": 25, "ones": 3}]),
        dict(intro="In this problem Layla and Saad have stickers.", steps=["How many more: find the difference.", "Write 180 − 72.", "0 − 2? Exchange: 10 − 2 = 8.", "7 − 7 = 0. 1 hundred. Write 108."],
             tools=[{"k": "barmodel", "mode": "compare", "bars": [{"label": "Layla", "value": 180}, {"label": "Saad", "value": 72}], "diff": "?"}, C(180, 72)]),
        dict(intro="In this problem 400 has no tens and no ones.", steps=["Ones: 0 − 6? No tens either.", "Exchange 1 hundred for 10 tens.", "Exchange 1 ten for 10 ones: 3 hundreds, 9 tens, 10 ones.", "10 − 6 = 4. 9 − 2 = 7. 3. Write 374."],
             tools=[C(400, 26), P3(400)]),
        dict(intro="In this problem we check if 531 − 42 = 489 is true.", steps=["Ones: 1 − 2? Exchange: 11 − 2 = 9.", "Tens: 2 − 4? Exchange: 12 − 4 = 8.", "Hundreds: 4. The answer is 489.", "Circle True."],
             tools=[C(531, 42)], point="True or false: work it out, then compare with the sentence. Two exchanges: the ones, then the tens.",
             student="“531 − 42 is 489, so it is true.”", ell="Pre-teach “true” (it is right) and “false” (it is wrong) with a thumbs up and down.",
             watch="Circling False because 1 − 2 looks impossible. Response: “Can we exchange? Then work it out.”"),
    ],
    "youdo": [
        dict(intro="In this problem we subtract 82 from 426.", tools=[C(426, 82)]),
        dict(intro="In this problem we use the chart for 265 − 38.", tools=[C(265, 38), P3(265)]),
        dict(intro="In this problem we work out 538 − 75 on grid paper.", tools=[C(538, 75)]),
        dict(intro="In this problem a rope is cut.", tools=[{"k": "barmodel", "mode": "partwhole", "whole": 212, "parts": [42, "?"]}, C(212, 42)]),
        dict(intro="In this problem we find the chairs not in the hall.", tools=[{"k": "barmodel", "mode": "partwhole", "whole": 300, "parts": [47, "?"]}, C(300, 47)]),
        dict(intro="In this problem we choose the answer to 605 − 48.", tools=[C(605, 48)],
             point="Work it out first, then circle. 605 has no tens, so exchange a hundred, then a ten.",
             steps="1. Write 48 under the tens and ones. 2. Ones: 5 − 8? No tens: exchange 1 hundred for 10 tens. 3. Exchange 1 ten: 9 tens, 15 ones. 4. 15 − 8 = 7. 9 − 4 = 5. 5. 5 hundreds: 557. 6. Circle 557.",
             tell="“Work it out first. Then find your answer in the list.”",
             ell="Frame: “605 − 48 = ___, so I circle ___.”", tier2="Place value counters for 605 on a chart.",
             watch="Circling 643 (8 − 5 and 4 − 0). Response: “Bottom from top. 5 − 8: exchange.”"),
        dict(intro="In this problem we find Fatima's mistake.", tools=[C(357, 29)]),
        dict(intro="In this problem we find missing digits.", tools=[C(455, 79)]),
    ],
    "exit": [
        dict(intro="In this problem we work out 463 − 38.", steps=["Line up 38 under the tens and ones.", "Ones: 3 − 8? Exchange: 13 − 8 = 5.", "Tens: 5 − 3 = 2. Hundreds: 4.", "Write 425."]),
        dict(intro="In this problem 302 has no tens.", steps=["Ones: 2 − 5? No tens.", "Exchange 1 hundred, then 1 ten.", "12 − 5 = 7. 9 − 4 = 5. 2.", "Write 257."]),
    ],
}, WARM4, "In this lesson we will subtract a 2-digit number from a 3-digit number. We line up the digits and exchange when there are not enough.",
   "Count back from 14 on a number line; play dirham coins; base 10 for 407; base 10 for 45 + 32.",
   learn=dict(intro="In this part we learn 3 words: line up, exchange, no tens.",
              point="An exchange keeps the value the same: 1 ten is 10 ones. A 0 means there is nothing to exchange there, so we go to the next place first."))
L["wedo"][2], L["wedo"][3] = L["wedo"][3], L["wedo"][2]     # the true or false test item before the long 400 − 26
# page cap (5 + 2 Extra Practice): 2 I Do in one row; Tiny's mistake is done with partners; Layla's difference problem
# becomes the third ★ You Do (the plain 538 − 75 goes: the exit ticket has a plain column subtraction).
_tiny, _layla = L["ido"].pop(2), L["wedo"][1]
_tiny["guide"] = _gd(**dict(_tiny["guide"].kw, intro="In this problem we check Tiny's answer with a partner."))
L["wedo"][1] = _tiny
_layla = dict(_layla, stars=1)
_layla.pop("notes", None)
_layla["guide"] = _gd(**dict(_layla["guide"].kw, steps="1. How many more: find the difference. 2. Write 72 under the tens and ones of 180. 3. Ones: 0 − 2? Exchange: 10 − 2 = 8. 4. Tens: 7 − 7 = 0. Write the 0. 5. Hundreds: 1. Layla has 108 more.",
                       tell="“How many more means find the difference: subtract.”"))
L["youdo"][2] = _layla
finish(L)

# ---------- 26 Nov: Visual / concrete support card on every problem; warm-up wording and tools ----------
from lessons import _gd as _gdl
def _sup(p, concrete, visual, say, tools, ideas=None):
    s = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: s["ideas"] = ideas
    p["guide"] = str(p.get("guide", "")) + _gdl(support=s)
def B10(a, b, x):
    return [f"Build {a} with place value counters on the chart (only {a}).", f"Ones first: take {b % 10} ones. {x}", f"Then take {b // 10} tens. Read what is left."]
def NLB(a, b):
    t = a - (b // 10) * 10
    return {"k": "numberline", "from": (a - b) // 10 * 10 - 10, "to": a // 10 * 10 + 10, "step": 10, "labels": "all", "open": True, "jumps": [[a, t, f"−{(b // 10) * 10}"], [t, a - b, f"−{b % 10}"]]}
def VIS(a, b):
    return ["Draw an open number line.", f"Jump back {(b // 10) * 10} from {a}, then {b % 10} more.", f"You land on {a - b}."]
for p, s in zip(L["prereq"] + L["ido"] + L["wedo"] + L["youdo"] + L["exit"], [
    (["Lay out 12 ten rods.", "Take away 4 rods.", "Count the rods left: 8 tens."], ["Draw 12 sticks. Cross out 4.", "8 sticks: 8 tens."], "“12 − 4 = 8, so 12 tens − 4 tens = 8 tens.”", [{"k": "bundles", "tens": 12, "ones": 0}]),
    (["Lay out 15 ten rods: 150.", "Take one rod away at a time: 140, 130, 120."], ["Number line 100 to 160 in tens.", "Jump back 10 three times."], "“Each jump back is 1 ten less.”", [{"k": "numberline", "from": 100, "to": 160, "step": 10, "labels": "all", "jumps": [[150, 140, "−10"], [140, 130, "−10"], [130, 120, "−10"]]}]),
    (B10(372, 145, "2 − 5: exchange 1 ten for 10 ones, 12 − 5 = 7.") + ["Then take 1 hundred."], ["Column method with H, T, O.", "Exchange in the ones: 12 − 5 = 7, 6 − 4 = 2, 3 − 1 = 2."], "“An exchange keeps the number the same: 1 ten is 10 ones.”", [P3(372), C(372, 145)]),
    (B10(351, 26, "1 − 6: exchange 1 ten for 10 ones, 11 − 6 = 5."), VIS(351, 26), "“We need more ones, so 1 ten becomes 10 ones.”", [P3(351), NLB(351, 26)]),
    (["Build 201: 2 hundreds, 0 tens, 1 one.", "No tens: exchange 1 hundred for 10 tens.", "Exchange 1 ten for 10 ones: 1, 9, 11. Take 37."], VIS(201, 37), "“No tens, so we go to the hundreds first.”", [P3(201), NLB(201, 37)]),
    (B10(253, 27, "3 − 7: swap a rod for 10 cubes, 13 − 7 = 6."), VIS(253, 27), "“4 tens and 13 ones is still 253.”", [P3(253), NLB(253, 27)]),
    (["Build 526 on the chart.", "Take 31: 1 one, 3 tens (not 3 hundreds).", "Read 495."], ["Write 31 under the T and O columns.", "Compare with Tiny's columns."], "“31 is 3 tens and 1 one. It goes under the tens and ones.”", [P3(526), C(526, 31)]),
    (B10(531, 42, "1 − 2: exchange, 11 − 2 = 9.") + ["2 − 4 tens: exchange 1 hundred, 12 − 4 = 8."], VIS(531, 42), "“2 exchanges: 489, so it is true.”", [P3(531), NLB(531, 42)]),
    (["Build 400: 4 hundreds only.", "Exchange 1 hundred for 10 tens, then 1 ten for 10 ones.", "3 hundreds, 9 tens, 10 ones. Take 26: 374."], VIS(400, 26), "“No tens and no ones: start with the hundreds.”", [P3(400), NLB(400, 26)]),
    (B10(426, 82, "6 − 2 = 4.") + ["2 − 8 tens: exchange 1 hundred for 10 tens, 12 − 8 = 4."], VIS(426, 82), "“Not enough tens: exchange a hundred.”", [P3(426), NLB(426, 82)]),
    (B10(265, 38, "5 − 8: exchange 1 ten, 15 − 8 = 7."), VIS(265, 38), "“5 tens and 15 ones is still 265.”", [P3(265), NLB(265, 38)]),
    (["Build 180 on the chart.", "0 − 2: exchange 1 ten, 10 − 2 = 8.", "7 − 7 = 0 tens. 1 hundred: 108."], ["Draw 2 bars: Layla 180, Saad 72.", "Count on from 72 to 180: 108."], "“How many more is the difference: subtract.”", [P3(180), {"k": "barmodel", "mode": "compare", "bars": [{"label": "Layla", "value": 180}, {"label": "Saad", "value": 72}], "diff": "?"}]),
    (["Cut a 212 cm string (or use a 212 bar).", "Cut off 42 cm.", "Measure what is left: 170 cm."], VIS(212, 42), "“Cut off means take away.”", [{"k": "barmodel", "mode": "partwhole", "whole": 212, "parts": [42, "?"]}, NLB(212, 42)]),
    (["Build 300 with 3 hundred counters.", "Exchange 1 hundred for 10 tens, 1 ten for 10 ones.", "Take 47: 253."], VIS(300, 47), "“300 chairs, 47 in the hall: the rest is 253.”", [{"k": "barmodel", "mode": "partwhole", "whole": 300, "parts": [47, "?"]}, P3(300)]),
    (["Build 605: no tens.", "Exchange 1 hundred for 10 tens, then 1 ten for 10 ones.", "Take 48: 557."], VIS(605, 48), "“Work it out first, then circle 557.”", [P3(605), NLB(605, 48)]),
    (B10(357, 29, "7 − 9: exchange 1 ten, 17 − 9 = 8."), ["Write 357 − 29 in columns.", "Fatima did 9 − 7. Bottom from top is wrong.", "Exchange: 328."], "“We always take the bottom number from the top.”", [P3(357), C(357, 29)]),
    (["Build 376 and 79 with counters.", "Add them back together: 455.", "The missing digits are 5 and 9."], ["Check with addition: 376 + 79 = 455.", "Compare each column."], "“Subtract and add are inverses: check by adding.”", [C(455, 79), {"k": "column", "op": "+", "a": 376, "b": 79}]),
    (B10(463, 38, "3 − 8: exchange 1 ten, 13 − 8 = 5."), VIS(463, 38), "“5 tens and 13 ones is still 463.”", [P3(463), C(463, 38), NLB(463, 38)]),
    (["Build 302: no tens.", "Exchange 1 hundred for 10 tens, then 1 ten for 10 ones.", "2 hundreds, 9 tens, 12 ones. Take 45: 257."], VIS(302, 45), "“No tens: go to the hundreds first.”", [P3(302), C(302, 45), NLB(302, 45)]),
]):
    _sup(p, *s)
# the exits had no tools
L["exit"][0]["guide"] = _gdl(tools=[C(463, 38), P3(463)]) + L["exit"][0]["guide"]
L["exit"][1]["guide"] = _gdl(tools=[C(302, 45), P3(302)]) + L["exit"][1]["guide"]

L["warm4_guides"] = [
    _gdl(intro="In this box we find 14 − 6.", steps=["Count back 4 to 10.", "Count back 2 more: 8.", "Write 8."],
         point="Split 6 into 4 and 2: 14 − 4 = 10, then 10 − 2 = 8.", ell="Frame: “14 − 6 = ___.”",
         tier2="Use 14 counters on 2 ten frames.", watch="Writing 20 (adds). Response: “Minus means take away.”",
         tools=[{"k": "numberline", "from": 0, "to": 15, "step": 1, "labels": "all", "jumps": [[14, 10, "−4"], [10, 8, "−2"]]}],
         support=dict(concrete=["Put 14 counters on 2 ten frames.", "Take away 4, then 2 more.", "Count: 8."], visual=["Number line 0 to 15.", "Jump back 4 to 10, then 2 to 8."],
                      say="“14 take away 6 is 8.”", tools=[{"k": "tenframe", "count": 10, "count2": 4}])),
    _gdl(intro="In this box we count the money.", steps=["Start with the biggest coin: 50.", "Count on 25: 75.", "Count on 10: 85 dirhams."],
         point="Start with the biggest coin and count on, so we count less.", ell="Frame: “There are ___ dirhams.”",
         tier2="Touch each coin as you count on.", watch="Writing 3 (counts coins). Response: “Count the dirhams, not the coins.”",
         tools=[{"k": "coins", "coins": [50, 25, 10], "grade": "Grade 2"}],
         support=dict(concrete=["Lay out play coins: 50, 25, 10 dh.", "Count on: 50, 75, 85."], visual=["Number line 0 to 90.", "Jump 50, 25, 10."],
                      say="“85 dirhams.”", tools=[{"k": "coins", "coins": [50, 25, 10], "grade": "Grade 2"}])),
    _gdl(intro="In this box we write 4 hundreds, 0 tens and 7 ones.", steps=["Write 4 in the hundreds.", "No tens: write 0.", "Write 7 in the ones: 407."],
         point="The 0 holds the tens place, so the 4 stays in the hundreds: 407, not 47.", ell="Frame: “4 hundreds, 0 tens, 7 ones is ___.”",
         tier2="Build it with flats and cubes on a chart.", watch="Writing 47. Response: “Where are the hundreds? Hold the tens place with 0.”",
         tools=[P3(407)],
         support=dict(concrete=["Put 4 flats and 7 cubes on the chart.", "The tens column is empty: write 0."], visual=["Draw the chart: 4, 0, 7."],
                      say="“0 holds the tens place.”", tools=[P3(407)])),
    _gdl(intro="In this box we find 45 + 32.", steps=["Add the tens: 40 + 30 = 70.", "Add the ones: 5 + 2 = 7.", "Write 77."],
         point="Tens join tens and ones join ones: 7 tens and 7 ones is 77.", ell="Frame: “45 + 32 = ___.”",
         tier2="Build both with base 10.", watch="Writing 7 + 7 = 14. Response: “7 tens is 70.”",
         tools=[{"k": "bundles", "tens": 7, "ones": 7}, {"k": "numberline", "from": 40, "to": 80, "step": 10, "labels": "all", "open": True, "jumps": [[45, 75, "+30"], [75, 77, "+2"]]}],
         support=dict(concrete=["Build 45 and 32 with rods and cubes.", "Push the rods together: 7. Cubes: 7."], visual=["Open number line from 45.", "Jump +30 to 75, then +2 to 77."],
                      say="“7 tens and 7 ones is 77.”", tools=[{"k": "bundles", "tens": 7, "ones": 7}])),
]

# ---------- best tools (best-tools wave G2; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# Base-ten blocks exchange first, then the column method, then the place value chart.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "numberline", "from": 0, "to": 15, "step": 1, "labels": "all", "jumps": [[14, 10, "−4"], [10, 8, "−2"]]}, {"k": "tenframe", "count": 10, "count2": 4}, {"k": "partwhole", "whole": 14, "parts": [6, "?"], "answer": 8}],
        [{"k": "coins", "coins": [50, 25, 10], "grade": "Grade 2"}, {"k": "numberline", "from": 50, "to": 85, "step": 5, "labels": [50, 75, 85], "jumps": [[50, 75, "+25"], [75, 85, "+10"]]}],
        [{"k": "pvchart", "cols": ["H", "T", "O"], "digits": 407}, {"k": "base10", "a": 407, "op": "show"}, {"k": "arrowcards", "n": 407, "split": True}],
        [{"k": "bundles", "tens": 7, "ones": 7}, {"k": "numberline", "from": 40, "to": 80, "step": 10, "labels": "all", "open": True, "jumps": [[45, 75, "+30"], [75, 77, "+2"]]}, {"k": "base10", "a": 45, "b": 32, "op": "+"}],
    ],
    "prereq": [
        [{"k": "base10", "a": 120, "op": "show"}, {"k": "pvchart", "digits": 120}, {"k": "bundles", "tens": 12, "ones": 0}],
        [{"k": "base10", "a": 150, "b": 30, "op": "-"}, {"k": "pvchart", "digits": 150}, {"k": "numberline", "from": 100, "to": 160, "step": 10, "labels": "all", "jumps": [[150, 140, "−10"], [140, 130, "−10"], [130, 120, "−10"]]}],
        [{"k": "base10", "a": 372, "b": 145, "op": "-"}, {"k": "column", "a": 372, "b": 145, "op": "-"}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 372}],
    ],
    "ido": [
        [{"k": "base10", "a": 351, "b": 26, "op": "-"}, {"k": "column", "a": 351, "b": 26, "op": "-"}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 351}],
        [{"k": "base10", "a": 201, "b": 37, "op": "-"}, {"k": "column", "a": 201, "b": 37, "op": "-"}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 201}],
    ],
    "wedo": [
        [{"k": "base10", "a": 253, "b": 27, "op": "-"}, {"k": "column", "a": 253, "b": 27, "op": "-"}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 253}],
        [{"k": "base10", "a": 526, "b": 31, "op": "-"}, {"k": "column", "a": 526, "b": 31, "op": "-"}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 526}],
        [{"k": "base10", "a": 531, "b": 42, "op": "-"}, {"k": "column", "a": 531, "b": 42, "op": "-"}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 531}],
        [{"k": "base10", "a": 400, "b": 26, "op": "-"}, {"k": "column", "a": 400, "b": 26, "op": "-"}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 400}],
    ],
    "youdo": [
        [{"k": "column", "a": 426, "b": 82, "op": "-"}, {"k": "base10", "a": 426, "b": 82, "op": "-"}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 426}],
        [{"k": "pvchart", "cols": ["H", "T", "O"], "digits": 265}, {"k": "base10", "a": 265, "b": 38, "op": "-"}, {"k": "column", "a": 265, "b": 38, "op": "-"}],
        [{"k": "base10", "a": 180, "b": 72, "op": "-"}, {"k": "column", "a": 180, "b": 72, "op": "-"}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 180}],
        [{"k": "base10", "a": 212, "b": 42, "op": "-"}, {"k": "column", "a": 212, "b": 42, "op": "-"}, {"k": "pvchart", "digits": 212}],
        [{"k": "base10", "a": 300, "b": 47, "op": "-"}, {"k": "column", "a": 300, "b": 47, "op": "-"}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 300}],
        [{"k": "base10", "a": 605, "b": 48, "op": "-"}, {"k": "column", "a": 605, "b": 48, "op": "-"}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 605}],
        [{"k": "base10", "a": 357, "b": 29, "op": "-"}, {"k": "column", "a": 357, "b": 29, "op": "-"}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 357}],
        [{"k": "base10", "a": 455, "b": 79, "op": "-"}, {"k": "column", "a": 455, "b": 79, "op": "-"}, {"k": "pvchart", "digits": 455}],
    ],
    "exit": [
        [{"k": "base10", "a": 463, "b": 38, "op": "-"}, {"k": "column", "a": 463, "b": 38, "op": "-"}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 463}],
        [{"k": "base10", "a": 302, "b": 45, "op": "-"}, {"k": "column", "a": 302, "b": 45, "op": "-"}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 302}],
    ],
})
# the Visual / concrete support card's own tools: (concrete_tool, visual_tool) per problem
set_support_tools(L, {
    "warm": [
        ({"k": "tenframe", "count": 10, "count2": 4}, {"k": "numberline", "from": 0, "to": 15, "step": 1, "labels": "all", "jumps": [[14, 10, "−4"], [10, 8, "−2"]]}),
        ({"k": "coins", "coins": [50, 25, 10], "grade": "Grade 2"}, {"k": "numberline", "from": 50, "to": 85, "step": 5, "labels": [50, 75, 85], "jumps": [[50, 75, "+25"], [75, 85, "+10"]]}),
        ([{"k": "base10", "a": 407, "op": "show"}, {"k": "pvchart", "digits": 407}], {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 407}),
        ([{"k": "base10", "a": 45, "b": 32, "op": "+"}, {"k": "bundles", "tens": 4, "ones": 5}], {"k": "numberline", "from": 40, "to": 80, "step": 10, "labels": "all", "open": True, "jumps": [[45, 75, "+30"], [75, 77, "+2"]]}),
    ],
    "prereq": [
        ([{"k": "base10", "a": 120, "op": "show"}, {"k": "pvchart", "digits": 120}], {"k": "bundles", "tens": 12, "ones": 0}),
        ([{"k": "base10", "a": 150, "b": 30, "op": "-"}, {"k": "pvchart", "digits": 150}], {"k": "numberline", "from": 100, "to": 160, "step": 10, "labels": "all", "jumps": [[150, 140, "−10"], [140, 130, "−10"], [130, 120, "−10"]]}),
        ({"k": "pvchart", "cols": ["H", "T", "O"], "digits": 372}, {"k": "column", "a": 372, "b": 145, "op": "-"}),
    ],
    "ido": [
        ({"k": "pvchart", "cols": ["H", "T", "O"], "digits": 351}, {"k": "numberline", "from": 310, "to": 360, "step": 10, "labels": "all", "open": True, "jumps": [[351, 331, "−20"], [331, 325, "−6"]]}),
        ([{"k": "base10", "a": 201, "b": 37, "op": "-"}, {"k": "pvchart", "digits": 201}], {"k": "numberline", "from": 150, "to": 210, "step": 10, "labels": "all", "open": True, "jumps": [[201, 171, "−30"], [171, 164, "−7"]]}),
    ],
    "wedo": [
        ([{"k": "base10", "a": 253, "b": 27, "op": "-"}, {"k": "pvchart", "digits": 253}], {"k": "numberline", "from": 210, "to": 260, "step": 10, "labels": "all", "open": True, "jumps": [[253, 233, "−20"], [233, 226, "−7"]]}),
        ([{"k": "base10", "a": 526, "b": 31, "op": "-"}, {"k": "pvchart", "digits": 526}], {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 526}),
        ({"k": "pvchart", "cols": ["H", "T", "O"], "digits": 531}, {"k": "numberline", "from": 470, "to": 540, "step": 10, "labels": "all", "open": True, "jumps": [[531, 491, "−40"], [491, 489, "−2"]]}),
        ([{"k": "base10", "a": 400, "b": 26, "op": "-"}, {"k": "pvchart", "digits": 400}], {"k": "numberline", "from": 360, "to": 410, "step": 10, "labels": "all", "open": True, "jumps": [[400, 380, "−20"], [380, 374, "−6"]]}),
    ],
    "youdo": [
        ({"k": "pvchart", "cols": ["H", "T", "O"], "digits": 426}, {"k": "numberline", "from": 330, "to": 430, "step": 10, "labels": "all", "open": True, "jumps": [[426, 346, "−80"], [346, 344, "−2"]]}),
        ({"k": "pvchart", "cols": ["H", "T", "O"], "digits": 265}, {"k": "numberline", "from": 210, "to": 270, "step": 10, "labels": "all", "open": True, "jumps": [[265, 235, "−30"], [235, 227, "−8"]]}),
        ([{"k": "base10", "a": 180, "b": 72, "op": "-"}, {"k": "pvchart", "digits": 180}], {"k": "barmodel", "mode": "compare", "bars": [{"label": "Layla", "value": 180}, {"label": "Saad", "value": 72}], "diff": "?"}),
        ({"k": "barmodel", "mode": "partwhole", "whole": 212, "parts": [42, "?"]}, {"k": "numberline", "from": 160, "to": 220, "step": 10, "labels": "all", "open": True, "jumps": [[212, 172, "−40"], [172, 170, "−2"]]}),
        ([{"k": "base10", "a": 300, "b": 47, "op": "-"}, {"k": "pvchart", "digits": 300}], {"k": "numberline", "from": 250, "to": 300, "step": 10, "labels": [250, 253, 260, 300], "jumps": [[300, 260, "−40"], [260, 253, "−7"]]}),
        ([{"k": "base10", "a": 605, "b": 48, "op": "-"}, {"k": "pvchart", "digits": 605}], {"k": "numberline", "from": 540, "to": 610, "step": 10, "labels": "all", "open": True, "jumps": [[605, 565, "−40"], [565, 557, "−8"]]}),
        ({"k": "pvchart", "cols": ["H", "T", "O"], "digits": 357}, {"k": "column", "a": 357, "b": 29, "op": "-"}),
        ([{"k": "base10", "a": 455, "b": 79, "op": "-"}, {"k": "pvchart", "digits": 455}], {"k": "column", "a": 455, "b": 79, "op": "-"}),
    ],
    "exit": [
        ({"k": "pvchart", "cols": ["H", "T", "O"], "digits": 463}, {"k": "numberline", "from": 410, "to": 470, "step": 10, "labels": "all", "open": True, "jumps": [[463, 433, "−30"], [433, 425, "−8"]]}),
        ([{"k": "base10", "a": 302, "b": 45, "op": "-"}, {"k": "pvchart", "digits": 302}], {"k": "numberline", "from": 240, "to": 310, "step": 10, "labels": "all", "open": True, "jumps": [[302, 262, "−40"], [262, 257, "−5"]]}),
    ],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 14 − 6 on your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8', tool={'k': 'numberline', 'from': 0, 'to': 15, 'step': 1, 'labels': 'all', 'jumps': [[14, 10, '−4'], [10, 8, '−2']]}),
        dict(mode='tap', card='word', prompt='Point to how much money.', choices=['75 dirhams', '85 dirhams', '95 dirhams'], answer='85 dirhams', correct_when='Points to or taps 85 dirhams: 85 dirhams', tool={'k': 'coins', 'coins': [50, 25, 10], 'grade': 'Grade 2'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[406, 407, 408], answer=407, correct_when='Shows 407 (number cards, arrow cards or base ten): 407', tool={'k': 'pvchart', 'cols': ['H', 'T', 'O'], 'digits': 407}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 45 + 32 with your number cards.', choices=[76, 77, 78], answer=77, correct_when='Shows 77 (the number cards): 77', tool={'k': 'bundles', 'tens': 7, 'ones': 7}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 tens (fingers or the 8 card): 8 tens', tool={'k': 'base10', 'a': 120, 'op': 'show'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[110, 120, 130], answer=120, correct_when='Shows 120 (number cards, arrow cards or base ten): 120', tool={'k': 'base10', 'a': 150, 'b': 30, 'op': '-'}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 372 − 145 with your number cards.', choices=[226, 227, 228], answer=227, correct_when='Shows 227 (number cards, arrow cards or base ten): 227', tool={'k': 'base10', 'a': 372, 'b': 145, 'op': '-'}),
    ],
    "ido": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 351 − 26 with your number cards.', choices=[324, 325, 326], answer=325, correct_when='Shows 325 (number cards, arrow cards or base ten): Ones: 1 − 6, exchange: 11 − 6 = 5 · Tens: 4 − 2 = 2 · Hundreds: 3 · 325', tool={'k': 'base10', 'a': 351, 'b': 26, 'op': '-'}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 201 − 37 with your number cards.', choices=[163, 164, 165], answer=164, correct_when='Shows 164 (number cards, arrow cards or base ten): Exchange 1 hundred for 10 tens, then 1 ten for 10 ones: 1 hundred, 9 tens, 11 ones · 11 − ...', tool={'k': 'base10', 'a': 201, 'b': 37, 'op': '-'}),
    ],
    "wedo": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 253 − 27 with your number cards.', choices=[225, 226, 227], answer=226, correct_when='Shows 226 (number cards, arrow cards or base ten): 3 − 7: exchange, 4 tens 13 ones · 13 − 7 = 6 · 4 − 2 = 2 · 2 · 226', tool={'k': 'base10', 'a': 253, 'b': 27, 'op': '-'}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Tiny right?', choices=['yes', 'no'], answer='no', correct_when='Shows no: No. Tiny put 31 under the hundreds and tens. 526 − 31 = 495', tool={'k': 'base10', 'a': 526, 'b': 31, 'op': '-'}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='true', correct_when='Shows true: True. 1 − 2: exchange, 11 − 2 = 9 · 2 − 4: exchange, 12 − 4 = 8 · 4 · 489 (2 exchanges)', tool={'k': 'base10', 'a': 531, 'b': 42, 'op': '-'}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 400 − 26 with your number cards.', choices=[373, 374, 375], answer=374, correct_when='Shows 374 (number cards, arrow cards or base ten): Exchange 1 hundred for 10 tens, then 1 ten for 10 ones: 3 hundreds, 9 tens, 10 ones · 10 ...', tool={'k': 'base10', 'a': 400, 'b': 26, 'op': '-'}),
    ],
    "youdo": [
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[343, 344, 345], answer=344, correct_when='Shows 344 after the steps: 6 − 2 = 4 · 12 − 8 = 4 · 3 · 344', tool={'k': 'base10', 'a': 426, 'b': 82, 'op': '-'}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 265 − 38 with your number cards.', choices=[226, 227, 228], answer=227, correct_when='Shows 227 (number cards, arrow cards or base ten): 5 tens 15 ones · 227', tool={'k': 'pvchart', 'cols': ['H', 'T', 'O'], 'digits': 265}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[107, 108, 109], answer=108, correct_when='Shows 108 after the steps: 0 − 2: exchange, 7 tens 10 ones · 10 − 2 = 8 · 7 − 7 = 0 · 1 · 108', tool={'k': 'base10', 'a': 180, 'b': 72, 'op': '-'}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 212 − 42 with your number cards.', choices=[160, 170, 180], answer=170, correct_when='Shows 170 (number cards, arrow cards or base ten): 170 cm', tool={'k': 'base10', 'a': 212, 'b': 42, 'op': '-'}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 300 − 47 with your number cards.', choices=[252, 253, 254], answer=253, correct_when='Shows 253 (number cards, arrow cards or base ten): 253 chairs', tool={'k': 'base10', 'a': 300, 'b': 47, 'op': '-'}),
        dict(mode='tap', card='number', prompt='Point to the answer.', choices=[556, 557, 558], answer=557, correct_when='Points to or taps 557: 557 (5 − 8: exchange a ten, 15 − 8 = 7 · 0 − 4: exchange a hundred, 9 − 4 = 5 · 5)', tool={'k': 'base10', 'a': 605, 'b': 48, 'op': '-'}),
        dict(mode='say', prompt='Tell me your answer and how you know.', frame='I know because ___.', correct_when='Says it (or points while the adult says it): Fatima did 9 − 7 in the ones, not an exchange. 357 − 29 = 328', tool={'k': 'base10', 'a': 357, 'b': 29, 'op': '-'}),
        dict(mode='say', prompt='Tell me the missing digits.', frame='The missing digits are ___ and ___.', correct_when='Says them (or holds up the digit cards): 455 − 79 = 376 (5 and 9)', tool={'k': 'base10', 'a': 455, 'b': 79, 'op': '-'}),
    ],
    "exit": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 463 − 38 with your number cards.', choices=[424, 425, 426], answer=425, correct_when='Shows 425 (number cards, arrow cards or base ten): 13 − 8 = 5 · 5 − 3 = 2 · 4 · 425', tool={'k': 'base10', 'a': 463, 'b': 38, 'op': '-'}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 302 − 45 with your number cards.', choices=[256, 257, 258], answer=257, correct_when='Shows 257 (number cards, arrow cards or base ten): Exchange a hundred, then a ten: 2 hundreds, 9 tens, 12 ones · 12 − 5 = 7 · 9 − 4 = 5 · 2 ...', tool={'k': 'base10', 'a': 302, 'b': 45, 'op': '-'}),
    ],
})
