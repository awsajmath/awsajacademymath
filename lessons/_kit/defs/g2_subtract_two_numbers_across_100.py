"""G2 · Subtract two numbers (across a 100).
Sources: WRM Y3 Autumn Block 2 Step 16 teaching slides, worksheet, TA pre-teach and its Guide D teaching guide
(Curriculum Hub). Pictures are redrawn for SPED/ELL: only the first number is made; the hundred that is exchanged
stays as a dashed, crossed-out counter and its 10 tens sit in a dashed ring. The column method shows the crossed-out
hundreds digit, the new digit above it and the small 1 by the tens (defs/_w07_g2.py)."""
import svg
from lessons import BOX, SBOX, choices, lines
from defs._yb18 import gd as _gd
from defs._w07_g2 import pvc, colm, side, cmp, sorter, frame, eqn, pick

L = dict(
    id="G2_Subtract_two_numbers_across_a_100", warm_h=30, check_h=48,
    tools=["pvchart", "pv100", "pv10", "pv1", "flat"],
    grade="Grade 2",
    title="Subtract two numbers (across a 100)",
    ican="I can subtract 3-digit numbers and exchange 1 hundred for 10 tens.",
    ccss="2.NBT.B.7",
    wrm="WRM Year 3 · Autumn Block 2 · Step 16",
    prereq=[
        dict(q=f'<p class="big">13 tens − 5 tens = {SBOX} tens</p>', a="8 tens", slide="13 tens − 5 tens = ___ tens"),
        dict(q=f'Complete.<div class="vis">{svg.part_whole(537, [400, None, 7], r=28)}</div>', a="130", slide="537 = 400 + ___ + 7"),
        dict(q=f'<p class="big">451 − 325 = {SBOX}</p>', a="126", slide="451 − 325 = ___"),
    ],
    intro=dict(
        vocab=[("exchange", "swap 1 hundred for 10 tens"), ("not enough tens", "too few tens to take away"), ("check each column", "ones, then tens, then hundreds")],
        svg=pvc([(4, 13, 7)], ghost={0: (1, 0, 0)}, ring=[(0, 1)]),
        rule="Work column by column: ones, tens, hundreds. Not enough tens? Exchange 1 hundred for 10 tens.",
        stem="I can’t take ___ tens from ___ tens, so I exchange 1 hundred for 10 tens.",
    ),
    ido=[
        dict(prompt="Find 326 − 134. Make only 326.", svg=side(pvc([(2, 12, 6)], ghost={0: (1, 0, 0)}, ring=[(0, 1)]), colm("326", "134", "−", exch={0: "2"}, gets={1})),
             work=eqn("326 − 134 = {B}"),
             a="Ones: 6 − 4 = 2 · Tens: 2 − 3, exchange: 12 − 3 = 9 · Hundreds: 2 − 1 = 1 · 192",
             notes="SAY: 'Ones first. 6 − 4 = 2.' 'Tens: 2 tens − 3 tens? Not enough.' DO: swap 1 hundred counter for 10 tens. 'Now 2 hundreds and 12 tens. Still 326.' Cross out 3, write 2 above, small 1 by the tens. '12 − 3 = 9. 2 − 1 = 1. 192.' ASK: 'Which column needed the exchange?'"),
        dict(prompt="Circle 1 exchange or 2 exchanges for each.", svg=side(colm("537", "252", "−"), colm("531", "252", "−"), gap=60),
             work=frame("537 − 252: " + pick("1 exchange", "2 exchanges")) + frame("531 − 252: " + pick("1 exchange", "2 exchanges")),
             a="537 − 252 = 285 (1 exchange, in the tens) · 531 − 252 = 279 (2 exchanges: a ten, then a hundred)",
             notes="SAY: '537 − 252. Ones: 7 − 2 = 5. Tens: 3 − 5, exchange a hundred: 13 − 5 = 8. Hundreds: 4 − 2 = 2. 285.' Then: '531 − 252. Ones: 1 − 2, exchange a ten. 11 − 2 = 9. Tens: now 2 − 5, exchange a hundred. 12 − 5 = 7. 4 − 2 = 2. 279.' ASK: 'Why did the second one need two?'"),
        dict(prompt="Tamim says 627 − 354 = 373. Is Tamim right? Circle Yes or No.", svg=colm("627", "354", "−", ans="373"),
             work=frame(pick("Yes", "No")) + eqn("627 − 354 = {B}"),
             a="No. Tamim exchanged a hundred but did not cross out the 6. 627 − 354 = 273",
             notes="SAY: 'Ones: 7 − 4 = 3. Tens: 2 − 5, exchange: 12 − 5 = 7. Hundreds: Tamim did 6 − 3 = 3. But 1 hundred was exchanged.' Fix: 5 − 3 = 2. 273. ASK: 'What must you do to the hundreds digit after an exchange?'"),
    ],
    wedo=[
        dict(prompt="Use place value counters. Find 444 − 262.", svg=side(pvc([(4, 4, 4)], write=True), colm("444", "262", "−")),
             work=eqn("444 − 262 = {B}"), a="4 − 2 = 2 · 4 − 6: exchange, 14 − 6 = 8 · 3 − 2 = 1 · 182",
             notes="Partners: A says 'enough' or 'not enough' for each column, B moves the counters. Exchange 1 hundred for 10 tens: 3 hundreds 14 tens. 14 − 6 = 8, 3 − 2 = 1: 182. Both say the stem."),
        dict(prompt="Sort the calculations by the exchanges they need.",
             svg=sorter(["563 − 213", "480 − 112", "628 − 377", "752 − 168"], heads=("No exchange", "Exchange a 10", "Exchange a 100", "Both"), tw=520, lw=200),
             work="", a="No exchange: 563 − 213 · Exchange a 10: 480 − 112 · Exchange a 100: 628 − 377 · Both: 752 − 168",
             notes="SAY: 'Check the ones, then the tens.' 480 − 112: 0 − 2, ten. 628 − 377: 2 − 7 in the tens, hundred. 752 − 168: 2 − 8 and then 4 − 6: both. ASK: 'After the ones exchange in 752 − 168, how many tens are left?' (4)."),
        dict(prompt="Find 834 − 157. Count the exchanges.", svg=colm("834", "157", "−"),
             work=eqn("834 − 157 = {B}"), a="4 − 7: exchange, 14 − 7 = 7 · 2 − 5: exchange, 12 − 5 = 7 · 7 − 1 = 6 · 677 (2 exchanges)",
             notes="SAY: 'Ones: 4 − 7, not enough. Exchange a ten: 2 tens, 14 ones. 14 − 7 = 7.' 'Tens: 2 − 5, not enough. Exchange a hundred: 7 hundreds, 12 tens. 12 − 5 = 7.' '7 − 1 = 6. 677.' Watch the tens digit: it changes twice (3 → 2 → 12)."),
        dict(prompt="Hamad has 528 stickers. Hamad has 163 more than Ali. Find how many stickers Ali has.",
             svg=side(cmp("Ali", "?", "Hamad", 528, diff=163, wa=365, wb=528, W=300, lw=86), colm("528", "163", "−")),
             work=eqn("528 − 163 = {B}"), a="Ali has 365 stickers",
             notes="ASK: 'Who has more?' (Hamad). 'Ali has 163 fewer, so subtract.' 8 − 3 = 5. 2 − 6: exchange a hundred, 12 − 6 = 6. 4 − 1 = 3. 365."),
    ],
    youdo=[
        dict(stars=1, prompt="Complete the column subtraction.", svg=colm("514", "241", "−"), work="", a="4 − 1 = 3 · 11 − 4 = 7 · 4 − 2 = 2 · 273"),
        dict(stars=1, prompt="Use the place value chart. Find 745 − 372.", svg=side(pvc([(7, 4, 5)], write=True), colm("745", "372", "−")),
             work=eqn("745 − 372 = {B}"), a="6 hundreds 14 tens · 373"),
        dict(stars=1, prompt="Find the difference.", work=eqn("836 − 396 = {B}"), a="440"),
        dict(stars=2, prompt="A library has 723 books. 157 books are taken out. Find how many books are left.",
             work=eqn("723 − 157 = {B} books"), a="566 books (2 exchanges)"),
        dict(wide=True, stars=2, prompt="Sort the calculations by the exchanges they need.",
             svg=sorter(["452 − 124", "672 − 301", "835 − 261", "532 − 247"], heads=("No exchange", "Exchange a 10", "Exchange a 100", "Both"), tw=520, lw=200),
             work="", a="No exchange: 672 − 301 · Exchange a 10: 452 − 124 · Exchange a 100: 835 − 261 · Both: 532 − 247"),
        dict(stars=2, prompt="Dana says 315 − 221 is more than 100. Is Dana right? Circle Yes or No.",
             work=frame(pick("Yes", "No")) + eqn("315 − 221 = {B}"), a="No. 315 − 221 = 94 (0 hundreds)"),
        dict(stars=3, prompt="Find the missing digits.", svg=colm("5?6", "?83", "−", ans="263"), work="",
             a="546 − 283 = 263 (4 and 2)"),
        dict(stars=3, prompt="A shop has 852 dates. It sells 167 in the morning and 245 in the afternoon. Find how many dates are left.",
             work=eqn("Morning: 852 − 167 = {B}") + eqn("Afternoon: {B} − 245 = {B}"), a="852 − 167 = 685 · 685 − 245 = 440 dates left"),
    ],
    exit=[
        dict(wide=True, prompt="Find 418 − 153. Show the exchange.", work=eqn("418 − 153 = {B}"), a="8 − 3 = 5 · 11 − 5 = 6 · 3 − 1 = 2 · 265"),
        dict(wide=True, prompt="Circle how many exchanges 621 − 245 needs. Then find the answer.",
             work=choices(["0", "1", "2"]) + eqn("621 − 245 = {B}"), a="2 exchanges · 376"),
    ],
)

# ---------- Guide D (Y3 Aut B2 Step 16), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y3 · Autumn · Block 2 · Step 16 · Subtract two numbers (across a 100)"
L["guide_url"] = "https://drive.google.com/file/d/1wdd7aoCJMe_fWDXEJMg_uVMV3WV0k9QS/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>When there are not enough tens, exchange 1 hundred for 10 tens: “I can’t take ___ tens from ___ tens, so I exchange 1 hundred for 10 tens.”</p>
<div class="dnm"><b>Do not miss:</b> check every column in order. One calculation can need an exchange in the ones, in the tens, or both.</div>
<h4>Key model</h4><p>Place value counters or base 10 beside the column method. Make only the top number.</p>
<h4>Avoid</h4><p>“Borrow”: say “exchange”. Forgetting to cross out the hundreds digit. Starting from the hundreds.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>Students do one side: ★ Try this or ★★ Challenge. 4 minutes. Rotate: money, shapes, capacity, multiply.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>13 tens − 5 tens = 8 tens.</li><li>Regroup: 537 = 400 + 130 + 7.</li><li>Yesterday's skill: 451 − 325 = 126 (exchange a ten).</li></ul>
<div class="dnm"><b>Gate:</b> if a student cannot exchange a ten, reteach yesterday's lesson first. An exchange across a 100 is the same move one column to the left. instructional assistant pre-teach: 326 − 134 with base 10.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>exchange</b> = swap 1 hundred for 10 tens</li><li><b>not enough tens</b> = too few tens to take away</li><li><b>check each column</b> = ones, then tens, then hundreds</li></ul>
<h4>Teacher words</h4><ul><li>“Can you subtract ___ tens from ___ tens?”</li><li>“Which column needs an exchange?”</li><li>“What is the new hundreds digit?”</li></ul>
<h4>Routine</h4><p>Make the top number, check the ones, check the tens, exchange where needed, subtract, read the answer back.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>One exchange in the tens with counters and column together (326 − 134).</li><li>Twins: 537 − 252 needs one exchange, 531 − 252 needs two.</li><li>Tamim's mistake: the hundreds digit was not changed.</li></ol>
<h4>Watch for</h4><ul><li><b>2 − 3 done as 3 − 2:</b> “Bottom from top. Not enough? Exchange.”</li><li><b>Hundreds digit not crossed out:</b> “You gave a hundred away. How many are left?”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>A checks each column out loud (“enough” or “not enough”), B makes the exchange and writes it; swap.</p>
<h4>Watch for</h4><ul><li><b>Tens digit changed twice and lost:</b> “After the first exchange there are 2 tens. Now exchange again: 12 tens.”</li><li><b>Exchanging in a column that has enough:</b> “Only exchange when you need to.”</li></ul>
<h4>If stuck</h4><p>Cover the ones column. Work only tens and hundreds first: 13 tens − 5 tens.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep counters and a chart on the tables. Plain subtractions have grid paper: use the top row for exchanges.</p>
<h4>Skip if overloaded</h4><p>Protect: check each column, exchange a hundred for 10 tens, change the hundreds digit. Leave the ★★★ missing digits and two-step problem until a single exchange is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>418 − 153 = 265. Shows: one exchange across a 100.</li><li>621 − 245: 2 exchanges, 376. Shows: checks each column in order.</li></ul>
<h4>Show call</h4><p>Show 537 − 252 and 531 − 252. “Why does one need two exchanges?” (531 has too few ones and then too few tens.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (one side) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“I can’t take ___ tens from ___ tens, so I exchange 1 hundred for 10 tens.” “Now I have ___ hundreds and ___ tens.”</p><h4>Support</h4><p>Place value counters, base 10 and a place value chart.</p>""",
}
L["warm_guide"] = _gd(point="Warm-up is review, not new learning. Students choose one side.", tier2="Read the ★ questions aloud. Have coins and a few 3D shapes on the table.")
L["learn_guide"] = _gd(point="Not enough tens? Exchange 1 hundred for 10 tens. The number is the same.",
                       ell="Pre-teach 3 words only: exchange, not enough tens, check each column. Act it out: give 1 hundred counter, get 10 tens back.",
                       student="“I can’t take ___ tens from ___ tens, so I exchange 1 hundred for 10 tens.” Choral, partner, alone.",
                       tier2="Model before procedure: make only the top number with counters and do the exchange before writing.")
for p, g in zip(L["prereq"], [
    _gd(point="Subtract tens from a teen number of tens.", say="“13 tens. Take away 5 tens.”",
        ell="Frame: “13 tens minus 5 tens is ___ tens.”",
        tier2="13 ten rods; take 5 away and count.",
        watch="Writing 80. Response: “The answer is in tens. 8 tens.”"),
    _gd(point="Regroup: 1 hundred can be 10 tens.", say="“400 and 7. What is left of 537?”",
        ell="Frame: “537 is 400, ___ and 7.”",
        tier2="Make 537 with counters; swap 1 hundred for 10 tens.",
        watch="Writing 30. Response: “400 + 30 + 7 is 437. Count again to 537.”",
        stuck="Gate: if regrouping is not secure, rebuild it with counters before the lesson."),
    _gd(point="Yesterday's skill: exchange a ten.", say="“Ones first. 1 − 5? Exchange.”",
        ell="Frame: “I can’t take 5 ones from 1 one, so I exchange.”",
        tier2="Make 451 with counters.",
        watch="134 (5 − 1). Response: “Bottom from top. Not enough? Exchange.”"),
]): p["guide"] = g
for p, g in zip(L["ido"], [
    _gd(point="2 tens − 3 tens: not enough. Exchange 1 hundred for 10 tens.", say="“Can I take 3 tens from 2 tens? No. I exchange.”",
        student="“I can’t take 3 tens from 2 tens, so I exchange 1 hundred for 10 tens.”",
        ell="Act out the swap with real counters. Students echo “exchange”.",
        tier2="Students make 326 with counters and do the swap with you.",
        watch="212 (3 − 2 in the tens). Response: “Bottom from top. Not enough tens? Exchange a hundred.”"),
    _gd(point="Check every column: one exchange or two.", say="“7 − 2: enough. 1 − 2: not enough.”",
        student="“There are not enough ones and not enough tens, so I make 2 exchanges.”",
        ell="Point to each column in turn. Frame: “There are enough / not enough ___.”",
        tier2="Cover all but one column at a time.",
        watch="289 for 531 − 252 (forgets the tens went down). Response: “You exchanged a ten. How many tens are left?”"),
    _gd(point="Find the mistake: change the hundreds digit.", say="“Tamim exchanged a hundred. Did Tamim cross it out?”",
        student="“There are 5 hundreds after the exchange, so the answer is 273.”",
        ell="Frame: “Tamim forgot to ___.”",
        tier2="Make 627 with counters and do the exchange.",
        watch="Agreeing with 373. Response: “Count the hundred counters after the exchange.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="Exchange a hundred with counters, record in the column.", say="“4 tens − 6 tens? Not enough. Swap 1 hundred.”",
        student="“Now I have 3 hundreds and 14 tens.”",
        ell="Partners say the stem together, then one alone.",
        tier2="Partner A moves the counters while partner B writes.",
        watch="Writing 3 above the hundreds but taking 2 from 4. Response: “Use the new digit: 3 − 2.”"),
    _gd(point="Decide which exchanges are needed.", say="“Check the ones. Then check the tens.”",
        student="“752 − 168 needs both because 2 − 8 and then 4 − 6.”",
        ell="Frame: “It needs ___ because ___.”",
        tier2="Give a card that covers one column at a time.",
        watch="Putting 752 − 168 under Exchange a 10 only. Response: “After that exchange, are there enough tens?”"),
    _gd(point="Two exchanges in one calculation.", say="“Ones: exchange a ten. Tens: exchange a hundred.”",
        student="“I made 2 exchanges, so the tens digit changed twice.”",
        ell="Frame: “First I exchange ___. Then I exchange ___.”",
        tier2="Base 10 on a chart; do each swap before writing.",
        watch="687 (tens not reduced after the first exchange). Response: “How many tens after the first swap?”"),
    _gd(point="A comparison bar model: “more than” can mean subtract.", say="“Hamad has more. Ali has 163 fewer.”",
        student="“528 − 163 = 365. Ali has 365 stickers.”",
        ell="Pre-teach “more than” and “fewer” with two towers of cubes.",
        tier2="Draw the two bars; point to the gap.",
        watch="Adding 528 + 163. Response: “Who has fewer? Find Ali's bar.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="One exchange in the tens: 1 − 4.",
        steps="1. Ones: 4 − 1 = 3. 2. Tens: 1 − 4? Exchange a hundred. 3. 11 − 4 = 7. 4. Hundreds: 4 − 2 = 2.",
        tell="“Cross out the 5, write 4 above. Put a small 1 by the tens.”",
        ell="Say the stem before writing.",
        tier2="Counters and a chart on the desk.",
        watch="Writing 333 (4 − 1 in the tens). Response: “Bottom from top. Exchange.”"),
    _gd(point="Use the chart: make 745, exchange, take away 372.",
        steps="1. Ones: 5 − 2 = 3. 2. Tens: 4 − 7? Exchange. 3. 6 hundreds 14 tens. 4. 14 − 7 = 7. 5. 6 − 3 = 3.",
        tell="“Cross out a hundred counter. Draw 10 tens.”",
        ell="Frame: “I can’t take 7 tens from 4 tens, so I exchange.”",
        tier2="Real counters on a chart.",
        watch="473 (hundreds not reduced). Response: “You used a hundred. How many hundreds now?”"),
    _gd(point="Column subtraction on grid paper.",
        steps="1. Write 836 above 396. 2. Ones: 6 − 6 = 0. 3. Tens: 3 − 9? Exchange: 13 − 9 = 4. 4. Hundreds: 7 − 3 = 4.",
        tell="“Use the top row of the grid for the exchange.”",
        ell="Frame: “13 tens minus 9 tens is ___ tens.”",
        tier2="Counters beside the grid.",
        watch="Writing 46 (drops the 0 ones). Response: “0 ones is a digit. Write it.”"),
    _gd(point="A word problem with two exchanges.",
        steps="1. Take away: subtract. 2. Ones: 3 − 7? Exchange: 13 − 7 = 6. 3. Tens: 1 − 5? Exchange: 11 − 5 = 6. 4. Hundreds: 6 − 1 = 5.",
        tell="“Check every column. Write books after the answer.”",
        ell="Pre-teach “taken out” for library books and “left”.",
        tier2="Base 10 for 723.",
        watch="576 (tens not reduced after the ones exchange). Response: “After the first exchange, how many tens?”"),
    _gd(point="Decide which exchanges are needed.",
        steps="1. Check the ones. 2. Check the tens (after any exchange). 3. Write each calculation in its row.",
        tell="“Look at each column in order.”",
        ell="Frame: “It needs ___ because ___.”",
        tier2="A card to cover the other columns.",
        watch="Putting 532 − 247 under Exchange a 10. Response: “After that, 2 tens − 4 tens?”"),
    _gd(point="Reason about the size of the answer.",
        steps="1. Ones: 5 − 1 = 4. 2. Tens: 1 − 2? Exchange: 11 − 2 = 9. 3. Hundreds: 2 − 2 = 0. 4. 94 is less than 100.",
        tell="“Work it out, then compare with 100.”",
        ell="Frame: “Dana is right / not right because ___.”",
        tier2="Counters for 315.",
        watch="Writing 114 (2 − 1 in the tens). Response: “Bottom from top. Exchange.”",
        reveals="Whether the student checks an answer against a size."),
    _gd(point="Missing digits: think about the exchange.",
        steps="1. Ones: 6 − 3 = 3. 2. Tens: ? − 8 gives 6, so 14 − 8, the digit is 4 and a hundred was exchanged. 3. Hundreds: 4 − ? = 2, so 2.",
        tell="“The tens answer is 6. What take away 8 gives 6?”",
        ell="Frame: “The missing digit is ___ because ___.”",
        tier2="Try each digit with counters.",
        watch="Writing 3 in the hundreds (forgets the exchange). Response: “1 hundred went to the tens.”",
        reveals="Reasons about the exchange. Skip if overloaded."),
    _gd(point="Two steps: subtract, then subtract again.",
        steps="1. Morning: 852 − 167 = 685. 2. Afternoon: 685 − 245 = 440.",
        tell="“Use the answer from the morning in the afternoon.”",
        ell="Pre-teach “morning”, “afternoon” and “left”.",
        tier2="Draw a bar: 852 split into 167, 245 and ?.",
        watch="Stopping at 685. Response: “That is after the morning. What about the afternoon?”",
        reveals="Plans two steps. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="One exchange across a 100.",
        ell="Read the task aloud once.",
        tier2="Place value chart on the desk; no adult prompting.",
        watch="Writing 345 (5 − 1 in the tens). Note it for tomorrow.",
        reveals="Exchanges 1 hundred and changes the hundreds digit."),
    _gd(point="Count the exchanges, then subtract.",
        ell="Read the question aloud once.",
        tier2="No adult prompting.",
        watch="Circling 1 (stops after the ones). Note who does not check the tens.",
        reveals="Checks each column in order."),
]): p["guide"] = g

# ---------- yb19 upgrade (24 Nov): 4-box spaced warm-up, student line, intro and tools on every problem ----------
from defs._yb19 import upgrade, E, col, pvx, calc, Wm, wq, big  # noqa: E402

WARM4 = [
    calc("90 − 40 =", "50", "Subtraction", "fluency"),
    Wm(big("10 × 6 = {B}"), "60", "10 × 6 = ___", "Multiplication", "last week"),
    Wm(big("50 dh − 20 dh = {B} dh"), "30 dh", "50 dh − 20 dh = ___ dh", "Money", "last month"),
    Wm(big("A cube has {B} faces."), "6", "A cube has ___ faces.", "Shape", "last term"),
]
L["youdo"][7]["multistep"] = True
upgrade(L, {
    "prereq": [E("In this problem we subtract tens.", {"k": "bundles", "tens": 13, "ones": 0}), E("In this problem we break apart 537.", pvx(537)),
               E("In this problem we subtract with an exchange in the tens.", col("-", 451, 325))],
    "ido": [E("In this problem we exchange 1 hundred for 10 tens.", pvx(326), col("-", 326, 134)), E("In this problem we count the exchanges.", col("-", 537, 252), col("-", 531, 252)),
            E("In this problem we check Tamim's answer.", col("-", 627, 354))],
    "wedo": [E("In this problem we subtract with counters.", pvx(444), col("-", 444, 262)), E("In this problem we sort by the exchanges.", col("-", 752, 168), col("-", 480, 112)),
             E("In this problem we make 2 exchanges.", col("-", 834, 157)), E("In this problem we find Ali's stickers.", col("-", 528, 163))],
    "youdo": [E("In this problem we complete a column subtraction.", col("-", 514, 241)), E("In this problem we use a chart, then columns.", pvx(745), col("-", 745, 372)),
              E("In this problem we subtract on grid paper.", col("-", 836, 396)), E("In this problem books are taken out.", col("-", 723, 157)),
              E("In this problem we sort by the exchanges.", col("-", 532, 247), col("-", 835, 261)), E("In this problem we check Dana's idea.", col("-", 315, 221)),
              E("In this problem we find missing digits.", col("-", 546, 283)), E("In this problem we subtract 2 times.", col("-", 852, 167), col("-", 685, 245))],
    "exit": [E("In this problem we show the exchange.", col("-", 418, 153)), E("In this problem we count the exchanges.", col("-", 621, 245))],
}, WARM4, "In this lesson we will subtract two 3-digit numbers. When we cannot take away the tens, we exchange 1 hundred for 10 tens.",
   "Count back in 10s for 90 − 40; use 6 rods; take away 10 dh coins; turn a cube and count the faces.")
for _sec in ("ido", "wedo"):
    for _p in L[_sec]: _p.setdefault("multistep", False)

# ---------- 26 Nov: visual / concrete support card on every problem; warm-up guides (def-only) ----------
from lessons import _gd as _G26  # noqa: E402


def _S(c, v, s, t):
    return _G26(support=dict(concrete=c, visual=v, say=s, tools=t))


def _add_support(L, cards):
    for k, lst in cards.items():
        assert len(lst) == len(L[k]), (L["id"], k, len(lst), len(L[k]))
        for p, c in zip(L[k], lst):
            p["guide"] = p.get("guide", "") + c


def SUB(a, b):
    """counters for a only; exchange where a column has too few; then the column method."""
    A, B = str(a), str(b).rjust(3, "0")
    steps = [f"Make {a} with place value counters (only {a}).", "Ones, then tens: not enough? Exchange 1 from the next column for 10.",
             f"Take away {b}. Count what is left: {a - b}."]
    return _S(steps, [f"Draw {a} as counters in a place value chart.", "Cross out what you take away. Show each exchange with a ring of 10.", f"Write it in columns: {a} − {b} = {a - b}."],
              "“Not enough tens? Exchange 1 hundred for 10 tens. The number is the same.”", [pvx(a), col("-", a, b)])


SORT = lambda pairs: _S(["Make the first number with counters.", "Check the ones: enough? Check the tens: enough?", "Put the card in its row."],
                        ["Cover all but the ones column. Then all but the tens.", "Write a check mark (enough) or an E (exchange) above each column."],
                        "“Check the ones, then the tens.”", [col("-", a, b) for a, b in pairs])
_add_support(L, {
    "prereq": [
        _S(["Lay out 13 ten rods.", "Take away 5 rods.", "Count: 8 tens."], ["Draw 13 lines. Cross out 5.", "8 lines left: 8 tens."], "“13 tens take away 5 tens is 8 tens.”", [{"k": "bundles", "tens": 13, "ones": 0}]),
        _S(["Make 537 with counters.", "Swap 1 hundred for 10 tens: 4 hundreds, 13 tens, 7 ones."], ["Draw a part-whole model: 400, 130, 7.", "Check: 400 + 130 + 7 = 537."],
           "“1 hundred can be 10 tens.”", [pvx(537)]),
        SUB(451, 325),
    ],
    "ido": [SUB(326, 134),
            _S(["Make 537. Take 252: 1 exchange (tens).", "Make 531. Take 252: ones exchange, then tens exchange."], ["Write both in columns.", "Mark each exchange with a small 1."],
               "“Check every column. 531 needs 2 exchanges.”", [col("-", 537, 252), col("-", 531, 252)]), SUB(627, 354)],
    "wedo": [SUB(444, 262), SORT([(563, 213), (480, 112), (628, 377), (752, 168)]), SUB(834, 157),
             _S(["Build 2 cube towers: Hamad 528 (5 flats, 2 rods, 8 cubes) and Ali shorter.", "Ali has 163 fewer: take 163 from 528."],
                ["Draw 2 bars: Hamad 528, Ali shorter by 163.", "528 − 163 = 365."], "“Hamad has more. Ali has 163 fewer: subtract.”",
                [{"k": "barmodel", "mode": "compare", "bars": [{"label": "Hamad", "value": 528}, {"label": "Ali", "value": "?"}], "diff": 163, "answer": 365}, col("-", 528, 163)])],
    "youdo": [SUB(514, 241), SUB(745, 372), SUB(836, 396), SUB(723, 157), SORT([(452, 124), (672, 301), (835, 261), (532, 247)]), SUB(315, 221),
              _S(["Make 546 with counters.", "Try each digit: which take away 283 gives 263?"], ["Write the column. Ones: 6 − 3 = 3.", "Tens: ? − 8 = 6 needs an exchange: 14 − 8, so the digit is 4.", "Hundreds: 4 − ? = 2: 2."],
                 "“The tens answer is 6. What take away 8 gives 6?”", [col("-", 546, 283)]),
              _S(["Make 852 with counters.", "Take away 167: 685.", "Take away 245: 440."], ["Draw a bar of 852: 167, 245 and ?.", "Subtract one part, then the other."], "“Use the morning answer in the afternoon.”",
                 [col("-", 852, 167), col("-", 685, 245), {"k": "barmodel", "mode": "partwhole", "whole": 852, "parts": [167, 245, "?"], "answer": 440}])],
    "exit": [SUB(418, 153), SUB(621, 245)],
})

L["warm4_guides"] = [
    _G26(intro="In this box we subtract 40 from 90.", steps=["90 is 9 tens.", "Take away 4 tens.", "5 tens: 50."], point="We subtract tens like ones: 9 − 4 = 5, so 9 tens − 4 tens = 5 tens.",
         ell="Frame: “90 take away 40 is 50.”", tier2="9 ten rods.", watch="Writing 5. Response: “5 tens is 50.”", tools=[{"k": "bundles", "tens": 9, "ones": 0}],
         support=dict(concrete=["Lay out 9 rods.", "Take 4 away.", "Count in 10s: 50."], visual=["Draw a number line in 10s.", "Jump back 4 tens from 90."], say="“9 tens take away 4 tens.”",
                      tools=[{"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": "all", "jumps": [[90, 50, "−40"]]}])),
    _G26(intro="In this box we multiply 10 by 6.", steps=["Count in 10s 6 times.", "10, 20 ... 60.", "Write 60."], point="10 × 6 is 6 groups of 10: 6 tens is 60.",
         ell="Frame: “6 tens is 60.”", tier2="6 ten rods.", watch="Writing 16. Response: “6 groups of 10.”", tools=[{"k": "equalgroups", "groups": 6, "each": 10}],
         support=dict(concrete=["Lay out 6 rods.", "Count in 10s: 60."], visual=["Draw 6 jumps of 10.", "Read the end: 60."], say="“6 groups of 10 is 60.”",
                      tools=[{"k": "numberline", "from": 0, "to": 60, "step": 10, "labels": "all", "jumps": [[10 * i, 10 * i + 10, "10"] for i in range(6)]}])),
    _G26(intro="In this box we take away dirhams.", steps=["Start with 50 dh.", "Take away 20 dh.", "30 dh is left."], point="Taking away 2 tens from 5 tens leaves 3 tens: 30 dh.",
         ell="Frame: “50 dh take away 20 dh is 30 dh.”", tier2="Five 10 dh coins.", watch="Writing 70 dh (added). Response: “Minus: take away.”", tools=[{"k": "coins", "coins": [10, 10, 10, 10, 10]}],
         support=dict(concrete=["Lay out five 10 dh coins.", "Take away two.", "Count: 30 dh."], visual=["Draw a bar of 50: 20 and ?.", "The rest: 30."], say="“Take away 20 dh.”",
                      tools=[{"k": "barmodel", "mode": "partwhole", "whole": 50, "parts": [20, "?"], "unit": "dh", "answer": 30}])),
    _G26(intro="In this box we count the faces of a cube.", steps=["Count the faces you see: 3.", "Turn it: 3 hidden.", "6 faces."], point="A cube has 6 faces; we count the hidden ones too.",
         ell="Frame: “A cube has 6 faces.”", tier2="A real cube with stickers.", watch="Writing 3. Response: “Turn it around.”", tools=[{"k": "shapes3d", "shape": "cube", "show": ["faces"]}],
         support=dict(concrete=["Put a sticker on each face of a real cube.", "Count the stickers: 6."], visual=["Draw the cube; name the hidden faces: back, bottom, side."], say="“Count the hidden faces too.”",
                      tools=[{"k": "shapes3d", "shape": "cube", "show": ["faces", "faces2d"]}])),
]

# QA qw3 (27 Nov): with I Do on the sheet, the 5-page cap pushed We Do 3 to 5 to Extra Practice and the 2-page Extra cap
# then dropped them from the sheet AND the slides. The I Do (3 modeled problems, Tamim's check back as I Do 3) is modeled on
# the slides ("Watch"), so it stays on the slides only.
L["sheet_skip"] = ["ido"]

# ---------- best tools (best-tools wave G2; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# Base-ten blocks exchange (break a hundred) first, then the column method, then the place value chart.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "bundles", "tens": 9, "ones": 0}, {"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": "all", "jumps": [[90, 50, "−40"]]}, {"k": "base10", "a": 90, "b": 40, "op": "-"}],
        [{"k": "equalgroups", "groups": 6, "each": 10}, {"k": "numberline", "from": 0, "to": 60, "step": 10, "labels": "all", "jumps": [[0, 10, "10"], [10, 20, "10"], [20, 30, "10"], [30, 40, "10"], [40, 50, "10"], [50, 60, "10"]]}, {"k": "array", "rows": 6, "cols": 10}],
        [{"k": "coins", "coins": [10, 10, 10, 10, 10]}, {"k": "barmodel", "mode": "partwhole", "whole": 50, "parts": [20, "?"], "unit": "dh", "answer": 30}, {"k": "numberline", "from": 10, "to": 50, "step": 5, "labels": [10, 20, 30, 40, 50], "jumps": [[10, 20, "+10"], [20, 30, "+10"], [30, 40, "+10"], [40, 50, "+10"]]}],
        [{"k": "shapes3d", "shape": "cube", "show": ["faces"]}, {"k": "nets", "shape": "cube"}, {"k": "shapes2d", "shapes": ["square"], "show": ["sides"]}],
    ],
    "prereq": [
        [{"k": "base10", "a": 130, "op": "show"}, {"k": "pvchart", "digits": 130}, {"k": "bundles", "tens": 13, "ones": 0}],
        [{"k": "base10", "a": 537, "op": "show"}, {"k": "pvchart", "digits": 537}],
        [{"k": "base10", "a": 451, "b": 325, "op": "-"}, {"k": "column", "op": "-", "a": 451, "b": 325}, {"k": "pvchart", "digits": 451}],
    ],
    "ido": [
        [{"k": "base10", "a": 326, "b": 134, "op": "-"}, {"k": "column", "op": "-", "a": 326, "b": 134}, {"k": "pvchart", "digits": 326}],
        [{"k": "base10", "a": 537, "b": 252, "op": "-"}, {"k": "column", "op": "-", "a": 537, "b": 252}, {"k": "pvchart", "digits": 537}],
        [{"k": "base10", "a": 627, "b": 354, "op": "-"}, {"k": "column", "op": "-", "a": 627, "b": 354}, {"k": "pvchart", "digits": 627}],
    ],
    "wedo": [
        [{"k": "pvchart", "digits": 444}, {"k": "base10", "a": 444, "b": 262, "op": "-"}, {"k": "column", "op": "-", "a": 444, "b": 262}],
        [{"k": "base10", "a": 752, "b": 168, "op": "-"}, {"k": "column", "op": "-", "a": 752, "b": 168}, {"k": "pvchart", "digits": 752}],
        [{"k": "base10", "a": 834, "b": 157, "op": "-"}, {"k": "column", "op": "-", "a": 834, "b": 157}, {"k": "pvchart", "digits": 834}],
        [{"k": "base10", "a": 528, "b": 163, "op": "-"}, {"k": "column", "op": "-", "a": 528, "b": 163}, {"k": "pvchart", "digits": 528}],
    ],
    "youdo": [
        [{"k": "column", "op": "-", "a": 514, "b": 241}, {"k": "base10", "a": 514, "b": 241, "op": "-"}, {"k": "pvchart", "digits": 514}],
        [{"k": "pvchart", "digits": 745}, {"k": "base10", "a": 745, "b": 372, "op": "-"}, {"k": "column", "op": "-", "a": 745, "b": 372}],
        [{"k": "base10", "a": 836, "b": 396, "op": "-"}, {"k": "column", "op": "-", "a": 836, "b": 396}, {"k": "pvchart", "digits": 836}],
        [{"k": "base10", "a": 723, "b": 157, "op": "-"}, {"k": "column", "op": "-", "a": 723, "b": 157}, {"k": "pvchart", "digits": 723}],
        [{"k": "base10", "a": 532, "b": 247, "op": "-"}, {"k": "column", "op": "-", "a": 532, "b": 247}, {"k": "pvchart", "digits": 532}],
        [{"k": "base10", "a": 315, "b": 221, "op": "-"}, {"k": "column", "op": "-", "a": 315, "b": 221}, {"k": "pvchart", "digits": 315}],
        [{"k": "base10", "a": 546, "b": 283, "op": "-"}, {"k": "column", "op": "-", "a": 546, "b": 283}, {"k": "pvchart", "digits": 546}],
        [{"k": "base10", "a": 852, "b": 167, "op": "-"}, {"k": "column", "op": "-", "a": 852, "b": 167}, {"k": "pvchart", "digits": 852}],
    ],
    "exit": [
        [{"k": "base10", "a": 418, "b": 153, "op": "-"}, {"k": "column", "op": "-", "a": 418, "b": 153}, {"k": "pvchart", "digits": 418}],
        [{"k": "base10", "a": 621, "b": 245, "op": "-"}, {"k": "column", "op": "-", "a": 621, "b": 245}, {"k": "pvchart", "digits": 621}],
    ],
})
# the Visual / concrete support card's own tools: (concrete_tool, visual_tool) per problem
set_support_tools(L, {
    "warm": [
        ([{"k": "base10", "a": 90, "b": 40, "op": "-"}, {"k": "bundles", "tens": 9, "ones": 0}], {"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": "all", "jumps": [[90, 50, "−40"]]}),
        ({"k": "equalgroups", "groups": 6, "each": 10}, {"k": "numberline", "from": 0, "to": 60, "step": 10, "labels": "all", "jumps": [[0, 10, "10"], [10, 20, "10"], [20, 30, "10"], [30, 40, "10"], [40, 50, "10"], [50, 60, "10"]]}),
        ({"k": "coins", "coins": [10, 10, 10, 10, 10]}, {"k": "barmodel", "mode": "partwhole", "whole": 50, "parts": [20, "?"], "unit": "dh", "answer": 30}),
        ({"k": "shapes3d", "shape": "cube", "show": ["faces", "faces2d"]}, {"k": "shapes2d", "shapes": ["square"], "show": ["sides"]}),
    ],
    "prereq": [
        ([{"k": "base10", "a": 130, "op": "show"}, {"k": "pvchart", "digits": 130}], {"k": "bundles", "tens": 13, "ones": 0}),
        ([{"k": "base10", "a": 537, "op": "show"}, {"k": "pvchart", "digits": 537}], {"k": "pvchart", "digits": 537}),
        ({"k": "pvchart", "digits": 451}, {"k": "column", "op": "-", "a": 451, "b": 325}),
    ],
    "ido": [
        ({"k": "pvchart", "digits": 326}, {"k": "column", "op": "-", "a": 326, "b": 134}),
        ([{"k": "base10", "a": 537, "b": 252, "op": "-"}, {"k": "pvchart", "digits": 537}], {"k": "pvchart", "digits": 537}),
        ({"k": "pvchart", "digits": 627}, {"k": "column", "op": "-", "a": 627, "b": 354}),
    ],
    "wedo": [
        ({"k": "pvchart", "digits": 444}, {"k": "column", "op": "-", "a": 444, "b": 262}),
        ({"k": "column", "op": "-", "a": 563, "b": 213}, {"k": "pvchart", "digits": 752}),
        ({"k": "pvchart", "digits": 834}, {"k": "column", "op": "-", "a": 834, "b": 157}),
        ([{"k": "base10", "a": 528, "b": 163, "op": "-"}, {"k": "pvchart", "digits": 528}], {"k": "barmodel", "mode": "compare", "bars": [{"label": "Hamad", "value": 528}, {"label": "Ali", "value": "?"}], "diff": 163, "answer": 365}),
    ],
    "youdo": [
        ({"k": "pvchart", "digits": 514}, {"k": "column", "op": "-", "a": 514, "b": 241}),
        ({"k": "pvchart", "digits": 745}, {"k": "column", "op": "-", "a": 745, "b": 372}),
        ({"k": "pvchart", "digits": 836}, {"k": "column", "op": "-", "a": 836, "b": 396}),
        ({"k": "pvchart", "digits": 723}, {"k": "column", "op": "-", "a": 723, "b": 157}),
        ({"k": "column", "op": "-", "a": 452, "b": 124}, {"k": "pvchart", "digits": 532}),
        ({"k": "pvchart", "digits": 315}, {"k": "column", "op": "-", "a": 315, "b": 221}),
        ({"k": "column", "op": "-", "a": 546, "b": 283}, {"k": "pvchart", "digits": 546}),
        ({"k": "column", "op": "-", "a": 852, "b": 167}, {"k": "barmodel", "mode": "partwhole", "whole": 852, "parts": [167, 245, "?"], "answer": 440}),
    ],
    "exit": [
        ({"k": "pvchart", "digits": 418}, {"k": "column", "op": "-", "a": 418, "b": 153}),
        ({"k": "pvchart", "digits": 621}, {"k": "column", "op": "-", "a": 621, "b": 245}),
    ],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 90 − 40 with your number cards.', choices=[40, 50, 60], answer=50, correct_when='Shows 50 (the number cards): 50', tool={'k': 'bundles', 'tens': 9, 'ones': 0}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 10 × 6 with your number cards.', choices=[50, 60, 70], answer=60, correct_when='Shows 60 (the number cards): 60', tool={'k': 'equalgroups', 'groups': 6, 'each': 10}),
        dict(mode='tap', card='word', prompt='Point to the right amount.', choices=['20 dh', '30 dh', '40 dh'], answer='30 dh', correct_when='Points to or taps 30 dh: 30 dh', tool={'k': 'coins', 'coins': [10, 10, 10, 10, 10]}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'shapes3d', 'shape': 'cube', 'show': ['faces']}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 tens (fingers or the 8 card): 8 tens', tool={'k': 'base10', 'a': 130, 'op': 'show'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[120, 130, 140], answer=130, correct_when='Shows 130 (number cards, arrow cards or base ten): 130', tool={'k': 'base10', 'a': 537, 'op': 'show'}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 451 − 325 with your number cards.', choices=[125, 126, 127], answer=126, correct_when='Shows 126 (number cards, arrow cards or base ten): 126', tool={'k': 'base10', 'a': 451, 'b': 325, 'op': '-'}),
    ],
    "ido": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 326 − 134 with your number cards.', choices=[191, 192, 193], answer=192, correct_when='Shows 192 (number cards, arrow cards or base ten): Ones: 6 − 4 = 2 · Tens: 2 − 3, exchange: 12 − 3 = 9 · Hundreds: 2 − 1 = 1 · 192', tool={'k': 'base10', 'a': 326, 'b': 134, 'op': '-'}),
        dict(mode='tap', card='number', prompt='Point to the answer.', choices=[278, 279, 280], answer=279, correct_when='Points to or taps 279: 537 − 252 = 285 (1 exchange, in the tens) · 531 − 252 = 279 (2 exchanges: a ten, then a ...', tool={'k': 'base10', 'a': 537, 'b': 252, 'op': '-'}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Tamim right?', choices=['yes', 'no'], answer='no', correct_when='Shows no: No. Tamim exchanged a hundred but did not cross out the 6. 627 − 354 = 273', tool={'k': 'base10', 'a': 627, 'b': 354, 'op': '-'}),
    ],
    "wedo": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 444 − 262 with your number cards.', choices=[181, 182, 183], answer=182, correct_when='Shows 182 (number cards, arrow cards or base ten): 4 − 2 = 2 · 4 − 6: exchange, 14 − 6 = 8 · 3 − 2 = 1 · 182', tool={'k': 'pvchart', 'digits': 444}),
        dict(mode='say', prompt='Tell me your answer.', frame='752 − 168 needs both because 2 − 8 and then 4 − ___.', correct_when='Says it (or points while the adult says it): No exchange: 563 − 213 · Exchange a 10: 480 − 112 · Exchange a 100: 628 − 377 · Both: 752 ...', tool={'k': 'base10', 'a': 752, 'b': 168, 'op': '-'}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 834 − 157 with your number cards.', choices=[676, 677, 678], answer=677, correct_when='Shows 677 (number cards, arrow cards or base ten): 4 − 7: exchange, 14 − 7 = 7 · 2 − 5: exchange, 12 − 5 = 7 · 7 − 1 = 6 · 677 (2 exchanges)', tool={'k': 'base10', 'a': 834, 'b': 157, 'op': '-'}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 528 − 163 with your number cards.', choices=[364, 365, 366], answer=365, correct_when='Shows 365 (number cards, arrow cards or base ten): Ali has 365 stickers', tool={'k': 'base10', 'a': 528, 'b': 163, 'op': '-'}),
    ],
    "youdo": [
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[272, 273, 274], answer=273, correct_when='Shows 273 after the steps: 4 − 1 = 3 · 11 − 4 = 7 · 4 − 2 = 2 · 273', tool={'k': 'base10', 'a': 514, 'b': 241, 'op': '-'}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 745 − 372 with your number cards.', choices=[372, 373, 374], answer=373, correct_when='Shows 373 (number cards, arrow cards or base ten): 6 hundreds 14 tens · 373', tool={'k': 'pvchart', 'digits': 745}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 836 − 396 with your number cards.', choices=[430, 440, 450], answer=440, correct_when='Shows 440 (number cards, arrow cards or base ten): 440', tool={'k': 'base10', 'a': 836, 'b': 396, 'op': '-'}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 723 − 157 with your number cards.', choices=[565, 566, 567], answer=566, correct_when='Shows 566 (number cards, arrow cards or base ten): 566 books (2 exchanges)', tool={'k': 'base10', 'a': 723, 'b': 157, 'op': '-'}),
        dict(mode='say', prompt='Tell me your answer.', frame='No exchange: 672 − ___.', correct_when='Says it (or points while the adult says it): No exchange: 672 − 301 · Exchange a 10: 452 − 124 · Exchange a 100: 835 − 261 · Both: 532 ...', tool={'k': 'base10', 'a': 532, 'b': 247, 'op': '-'}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Dana right?', choices=['yes', 'no'], answer='no', correct_when='Shows no: No. 315 − 221 = 94 (0 hundreds)', tool={'k': 'base10', 'a': 315, 'b': 221, 'op': '-'}),
        dict(mode='say', prompt='Tell me the missing digits.', frame='The missing digits are ___ and ___.', correct_when='Says them (or holds up the digit cards): 546 − 283 = 263 (4 and 2)', tool={'k': 'base10', 'a': 546, 'b': 283, 'op': '-'}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 852 − 167 with your number cards.', choices=[684, 685, 686], answer=685, correct_when='Shows 685 (number cards, arrow cards or base ten): 852 − 167 = 685 · 685 − 245 = 440 dates left', tool={'k': 'base10', 'a': 852, 'b': 167, 'op': '-'}),
    ],
    "exit": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 418 − 153 with your number cards.', choices=[264, 265, 266], answer=265, correct_when='Shows 265 (number cards, arrow cards or base ten): 8 − 3 = 5 · 11 − 5 = 6 · 3 − 1 = 2 · 265', tool={'k': 'base10', 'a': 418, 'b': 153, 'op': '-'}),
        dict(mode='tap', card='number', prompt='Point to the answer.', choices=[375, 376, 377], answer=376, correct_when='Points to or taps 376: 2 exchanges · 376', tool={'k': 'base10', 'a': 621, 'b': 245, 'op': '-'}),
    ],
})

# g2-sheet-pictures (5 Dec): the sort table prints large on paper (defs/_pic_size.py).
from defs._pic_size import focus_on_paper as _focus  # noqa: E402
_focus(L, 50, 165, which=[('wedo', 1)], wide=True)
