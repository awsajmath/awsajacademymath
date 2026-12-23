"""G2 · Add 2-digit and 3-digit numbers.
Sources: WRM Y3 Autumn Block 2 Step 17 teaching slides, worksheet, TA pre-teach and its Guide D teaching guide
(Curriculum Hub). Pictures are redrawn for SPED/ELL: base 10 or place value counters on a chart with the 2-digit
number in the tens and ones only; the column method lines the digits up by place value, carried digits small under
the answer (defs/_w07_g2.py). Dalal's mistake shows a 2-digit number written in the wrong columns."""
import svg
from lessons import BOX, SBOX, choices, lines
from defs._yb18 import gd as _gd
from defs._w07_g2 import pvc, colm, side, enl, cards, frame, eqn, pick

L = dict(
    id="G2_Add_2digit_and_3digit_numbers", warm_h=30, check_h=48,
    tools=["pvchart", "pv100", "pv10", "pv1", "numberline"],
    grade="Grade 2",
    title="Add 2-digit and 3-digit numbers",
    ican="I can line up the digits and add a 2-digit number to a 3-digit number.",
    ccss="2.NBT.B.7",
    wrm="WRM Year 3 · Autumn Block 2 · Step 17",
    prereq=[
        dict(q=f'What is the value of the 5 in 252? {SBOX}', a="50 (5 tens)", slide="What is the value of the 5 in 252?"),
        dict(q=f'<p class="big">45 + 20 = {SBOX}</p>', a="65", slide="45 + 20 = ___"),
        dict(q=f'<p class="big">156 + 263 = {SBOX}</p>', a="419", slide="156 + 263 = ___"),
    ],
    intro=dict(
        vocab=[("line up", "ones under ones, tens under tens"), ("value", "what a digit is worth"), ("exchange", "swap 10 ones for 1 ten")],
        svg=pvc([(2, 5, 2), (0, 2, 3)], kind="b"),
        rule="Line up the digits by place value. The 2-digit number has no hundreds. Add the ones, then the tens, then the hundreds.",
        stem="I put ___ in the ___ column because it has a value of ___.",
    ),
    ido=[
        dict(prompt="Work out 252 + 23. Line up the digits.", svg=side(pvc([(2, 5, 2), (0, 2, 3)], kind="b"), colm("252", "23")),
             work=eqn("252 + 23 = {B}"), a="Ones: 2 + 3 = 5 · Tens: 5 + 2 = 7 · Hundreds: 2 · 275",
             notes="SAY: '23 has 2 tens and 3 ones. No hundreds.' Point: 'The 2 goes under the 5 tens. The 3 goes under the 2 ones.' Add: 5 ones, 7 tens, 2 hundreds. 275. ASK: 'Why is the hundreds space empty under 2?'"),
        dict(prompt="Sara saves QR 105. Ali saves QR 87. How much do they save altogether?", svg=colm("105", "87", carry={1: "1"}),
             work=eqn("QR 105 + QR 87 = QR {B}"), a="Ones: 5 + 7 = 12, write 2, exchange 10 ones for 1 ten · Tens: 0 + 8 + 1 = 9 · Hundreds: 1 · QR 192",
             notes="SAY: 'The ? is the whole: add.' Line up: 8 under the 0 tens, 7 under the 5 ones. '5 + 7 = 12. 12 ones is 1 ten and 2 ones. Write 2, exchange: a small 1 under the tens.' '0 + 8 + 1 = 9.' 1 hundred. QR 192. ASK: 'Where did the small 1 come from?'"),
        dict(prompt="Dalal says 341 + 52 = 861. Is Dalal right?", svg=colm("341", "52 ", ans="861"),
             work=frame(pick("Yes", "No")) + eqn("341 + 52 = {B}"),
             a="No. Dalal put 52 in the hundreds and tens. The 2 is ones, the 5 is tens. 341 + 52 = 393",
             notes="SAY: 'Look where Dalal wrote 52. The 5 is in the hundreds!' ASK: 'What is the value of the 5 in 52?' (50). 'It goes in the tens.' Rewrite: 1 + 2 = 3, 4 + 5 = 9, 3. 393. 'Line up from the ones.'"),
    ],
    wedo=[
        dict(prompt="Use place value counters. Work out 328 + 36.", svg=side(pvc([(3, 2, 8), (0, 3, 6)]), colm("328", "36")),
             work=eqn("328 + 36 = {B}"), a="8 + 6 = 14: exchange 10 ones for 1 ten · 2 + 3 + 1 = 6 · 3 · 364",
             notes="Partners: A lines up the digits, B moves the counters. 14 ones: ring 10 and swap for a ten. 6 tens, 3 hundreds: 364. Both say the stem for the 3 in 36."),
        dict(prompt="Work out 754 + 66. How many exchanges?", svg=colm("754", "66"),
             work=eqn("754 + 66 = {B}"), a="4 + 6 = 10: write 0, exchange · 5 + 6 + 1 = 12: write 2, exchange · 7 + 1 = 8 · 820 (2 exchanges)",
             notes="ASK: 'Ones: 4 + 6?' (10: write 0, exchange). 'Tens: 5 + 6 + 1?' (12: write 2, exchange a hundred). 'Hundreds: 7 + 1 = 8.' 820. Watch: 0 ones must be written."),
        dict(prompt="Work out 234 + 57 on the number line. Add the tens, then the ones.",
             svg=enl([0, 64, 100], jumps=[(0, 64, "+50"), (64, 100, "+7")], lab={0: "234"}, boxes=(64, 100)),  # empty number line, not to scale
             work=eqn("234 + 57 = {B}"), a="234 + 50 = 284 · 284 + 7 = 291",
             notes="SAY: '57 is 50 and 7.' Jump 50: 284. Jump 7: 291. ASK: 'Did we cross a ten?' (yes: 284 to 291 passes 290). Check with the column method: 4 + 7 = 11, exchange."),
        dict(prompt="A shop has 168 dates. It gets 42 more. How many dates does it have now?", svg=colm("168", "42"),
             work=eqn("168 + 42 = {B}"), a="8 + 2 = 10 · 6 + 4 + 1 = 11 · 1 + 1 = 2 · 210 dates",
             notes="Choral: 'Ones: 8 + 2 = 10. Write 0, exchange.' 'Tens: 6 + 4 + 1 = 11. Write 1, exchange.' 'Hundreds: 1 + 1 = 2.' 210. ASK: 'Why are there two small 1s?'"),
    ],
    youdo=[
        dict(stars=1, prompt="Complete the column addition.", svg=colm("572", "45"), work="", a="2 + 5 = 7 · 7 + 4 = 11 · 5 + 1 = 6 · 617"),
        dict(stars=1, prompt="Use the place value chart. Work out 147 + 38.", svg=side(pvc([(1, 4, 7), (0, 3, 8)]), colm("147", "38")),
             work=eqn("147 + 38 = {B}"), a="15 ones: exchange · 185"),
        dict(stars=1, prompt="Work out.", work=eqn("845 + 72 = {B}"), a="917"),
        dict(stars=2, prompt="Work out. How many exchanges?", work=eqn("436 + 85 = {B}"), a="521 (2 exchanges)"),
        dict(stars=2, prompt="A bike costs QR 739. A helmet costs QR 68. How much do they cost altogether?",
             work=eqn("QR 739 + QR 68 = QR {B}"), a="QR 807"),
        dict(stars=2, prompt="Mona has 286 beads. Mona gets 69 more beads. How many beads does Mona have now?",
             work=eqn("286 + 69 = {B} beads"), a="355 beads"),
        dict(stars=3, prompt="Use two of the cards to make a 2-digit number. 241 + your number must need exactly 1 exchange. Find one number that works.",
             svg=cards(["3", "5", "8"], w=64, h=64), work=eqn("241 + {B} = {B}"), a="241 + 83 = 324 or 241 + 85 = 326 (either is correct)"),
        dict(stars=3, prompt="What are the missing digits?", svg=colm("35?", "?9", ans="406"), work="", a="357 + 49 = 406 (7 and 4)"),
    ],
    exit=[
        dict(wide=True, prompt="Work out 156 + 63. Line up the digits.", work=eqn("156 + 63 = {B}"), a="9 ones · 11 tens: exchange · 219"),
        dict(wide=True, prompt="Work out 307 + 84. Which column does the 8 go in?",
             work=frame(pick("hundreds", "tens", "ones")) + eqn("307 + 84 = {B}"), a="tens (value 80) · 391"),
    ],
)

# ---------- Guide D (Y3 Aut B2 Step 17), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y3 · Autumn · Block 2 · Step 17 · Add 2-digit and 3-digit numbers"
L["guide_url"] = "https://drive.google.com/file/d/1FmPDrtVBe6XTAApR6rNBHSTshb4CIGQx/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>Line up the digits by their value, ones under ones, then add as before: “I put ___ in the ___ column because it has a value of ___.”</p>
<div class="dnm"><b>Do not miss:</b> a 2-digit number has no hundreds. Line it up from the ones, not from the left.</div>
<h4>Key model</h4><p>Base 10 or place value counters on a chart beside the column method. The number line is a check.</p>
<h4>Avoid</h4><p>“Carry the 1”: say “exchange 10 ones for 1 ten”. Writing the 2-digit number from the left.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>Students do one side: ★ Try this or ★★ Challenge. 4 minutes. Rotate: fractions, time, length, multiply.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>The value of the 5 in 252 is 50.</li><li>45 + 20 = 65 (add tens).</li><li>Column addition of two 3-digit numbers: 156 + 263 = 419.</li></ul>
<div class="dnm"><b>Gate:</b> if a student cannot say the value of each digit, rebuild 252 with base 10 first. Lining up depends on value. instructional assistant pre-teach: 252 + 23 with base 10.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>line up</b> = ones under ones, tens under tens</li><li><b>value</b> = what a digit is worth</li><li><b>exchange</b> = swap 10 ones for 1 ten</li></ul>
<h4>Teacher words</h4><ul><li>“What is the value of each digit?”</li><li>“Which column does this digit go in? How do you know?”</li><li>“Do you need to make an exchange?”</li></ul>
<h4>Routine</h4><p>Say the value of each digit, line up from the ones, add ones then tens then hundreds, exchange when there are 10 or more, read the answer back.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>252 + 23: no exchange; focus on lining up.</li><li>A money problem with one exchange (105 + 87).</li><li>Dalal's mistake: 52 written in the wrong columns.</li></ol>
<h4>Watch for</h4><ul><li><b>Lining up from the left (341 + 52 = 861):</b> “What is the value of the 5? Which column?”</li><li><b>Exchanged 1 forgotten:</b> “Add the small 1 too.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>A says the value of each digit of the 2-digit number and lines it up, B adds and exchanges; swap.</p>
<h4>Watch for</h4><ul><li><b>Missing 0 in 820 or 210:</b> “10 ones: write 0, exchange the ten.”</li><li><b>On the number line, jumping 5 not 50:</b> “The 5 in 57 is worth 50.”</li></ul>
<h4>If stuck</h4><p>Write the 2-digit number on a strip with the H column shaded gray. Slide it under the 3-digit number so the ones match.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep base 10 and a chart on the tables. Plain additions have grid paper: write the 2-digit number under the tens and ones.</p>
<h4>Skip if overloaded</h4><p>Protect: line up by value, add in order, exchange. Leave the ★★★ digit cards and missing digits until lining up is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>156 + 63 = 219. Shows: lines up, one exchange.</li><li>307 + 84: the 8 goes in the tens; 391. Shows: knows the value of each digit.</li></ul>
<h4>Show call</h4><p>Show Khalid's 476 + 35 = 826 with 35 written under the 4 and 7. “What did Khalid do? What is the right answer?” (35 was not lined up; 511.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (one side) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“I put ___ in the ___ column because it has a value of ___.” “___ ones is 1 ten and ___ ones.”</p><h4>Support</h4><p>Base 10, place value counters, a place value chart and a number line.</p>""",
}
L["warm_guide"] = _gd(point="Warm-up is review, not new learning. Students choose one side.", tier2="Read the ★ questions aloud. Have counters, a clock and a ruler on the table.")
L["learn_guide"] = _gd(point="Line up by value: ones under ones, tens under tens. A 2-digit number has no hundreds.",
                       ell="Pre-teach 3 words only: line up, value, exchange. Gesture: slide a hand down a column for “line up”.",
                       student="“I put ___ in the ___ column because it has a value of ___.” Choral, partner, alone.",
                       tier2="Model before procedure: build both numbers with base 10 in the chart, then write them in the columns.")
for p, g in zip(L["prereq"], [
    _gd(point="Know the value of each digit.", say="“The 5 is in the tens. 5 tens is 50.”",
        ell="Frame: “The 5 has a value of ___.”",
        tier2="Make 252 with base 10 and point to the tens.",
        watch="Writing 5. Response: “5 what? 5 tens. That is 50.”",
        stuck="Gate: if the value of digits is not secure, rebuild numbers with base 10 before the lesson."),
    _gd(point="Add tens to a 2-digit number.", say="“45. Add 2 tens.”",
        ell="Frame: “45 and 2 tens is ___.”",
        tier2="Count on in tens on a hundred square: 45, 55, 65.",
        watch="Writing 47 (added 2 ones). Response: “20 is 2 tens. Count on in tens.”"),
    _gd(point="Column addition with 3-digit numbers.", say="“Ones first. 6 + 3. Then the tens.”",
        ell="Frame: “___ tens and ___ tens is ___ tens.”",
        tier2="Base 10 on a chart.",
        watch="3119 (11 tens written in full). Response: “11 tens is 1 hundred and 1 ten. Exchange.”"),
]): p["guide"] = g
for p, g in zip(L["ido"], [
    _gd(point="Line up a 2-digit number under the tens and ones.", say="“23 has no hundreds. The 2 goes under the tens.”",
        student="“I put 2 in the tens column because it has a value of 20.”",
        ell="Point and say the value of each digit. Students echo.",
        tier2="Students build 252 and 23 with base 10 on a chart.",
        watch="Writing 23 under the 2 and 5. Response: “Start from the ones. Where does the 3 go?”"),
    _gd(point="One exchange: 12 ones.", say="“12 ones is 1 ten and 2 ones.”",
        student="“I exchange 10 ones for 1 ten.”",
        ell="Pre-teach “saves” and “altogether”. Frame: “They save QR ___ altogether.”",
        tier2="Base 10 for 105 and 87; ring 10 ones.",
        watch="QR 1812 (12 written in full). Response: “One digit in each column. Exchange the ten.”"),
    _gd(point="Find the mistake: the digits were not lined up.", say="“Look where Dalal wrote 52.”",
        student="“Dalal put the 5 in the hundreds, but it has a value of 50.”",
        ell="Frame: “Dalal put ___ in the ___ column. It should be in the ___ column.”",
        tier2="Build 52 with base 10; it has no hundreds flat.",
        watch="Agreeing with 861. Response: “Is 52 more than 100? Can it add 5 hundreds?”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="Add with counters and the column method together.", say="“8 + 6 = 14. Ring 10 ones and swap for a ten.”",
        student="“I put 3 in the tens column because it has a value of 30.”",
        ell="Partners say the stem together, then one alone.",
        tier2="Partner A moves the counters while partner B writes.",
        watch="3514 (14 written in full). Response: “14 ones: write 4, exchange 1 ten.”"),
    _gd(point="Two exchanges.", say="“10 ones: write 0, exchange. 12 tens: write 2, exchange.”",
        student="“I made 2 exchanges, so there are two small 1s.”",
        ell="Frame: “___ ones is 1 ten and ___ ones.”",
        tier2="Base 10 on a chart; do each exchange before writing.",
        watch="82 (no 0 ones). Response: “0 ones is a digit. Write it.”"),
    _gd(point="Check on a number line: add the tens, then the ones.", say="“57 is 50 and 7.”",
        student="“234 + 50 = 284. 284 + 7 = 291.”",
        ell="Frame: “First I jump ___. Then I jump ___.”",
        tier2="Count on in tens with fingers: 244, 254, 264, 274, 284.",
        watch="Jumping +5 to 239. Response: “The 5 in 57 has a value of 50.”"),
    _gd(point="A word problem with two exchanges.", say="“Put together: add. Line up 42 under the tens and ones.”",
        student="“168 + 42 = 210. The shop has 210 dates.”",
        ell="Pre-teach “gets more” and “now”.",
        tier2="Base 10 for 168 and 42.",
        watch="200 (forgets the 1 ten left). Response: “11 tens: write 1, exchange 1.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="One exchange in the tens.",
        steps="1. Ones: 2 + 5 = 7. 2. Tens: 7 + 4 = 11: write 1, exchange. 3. Hundreds: 5 + 1 = 6.",
        tell="“Write the small 1 under the hundreds.”",
        ell="Say the value of 4 and 5 before adding.",
        tier2="Base 10 and a chart on the desk.",
        watch="5117 (11 written in full). Response: “One digit per column. Exchange.”"),
    _gd(point="Use the chart: exchange 10 ones.",
        steps="1. Ones: 7 + 8 = 15. 2. Ring 10 ones, swap for a ten. 3. Tens: 4 + 3 + 1 = 8. 4. Hundreds: 1.",
        tell="“Write 5, and a small 1 under the tens.”",
        ell="Frame: “15 ones is 1 ten and ___ ones.”",
        tier2="Real counters on a chart.",
        watch="175 (exchanged ten not added). Response: “Add the small 1 too.”"),
    _gd(point="Column addition on grid paper.",
        steps="1. Write 845. 2. Write 72 under the 4 and 5. 3. Ones: 5 + 2 = 7. 4. Tens: 4 + 7 = 11: write 1, exchange. 5. Hundreds: 8 + 1 = 9.",
        tell="“Line up from the ones.”",
        ell="Frame: “I put 7 in the tens column because it has a value of 70.”",
        tier2="Shade the H column for 72.",
        watch="1565 (72 under the 8 and 4). Response: “What is the value of the 7?”"),
    _gd(point="Two exchanges.",
        steps="1. Ones: 6 + 5 = 11: write 1, exchange. 2. Tens: 3 + 8 + 1 = 12: write 2, exchange. 3. Hundreds: 4 + 1 = 5.",
        tell="“Count your small 1s to say how many exchanges.”",
        ell="Frame: “I made ___ exchanges.”",
        tier2="Base 10 beside the grid.",
        watch="511 (the small 1 from the ones not added). Response: “Add every small 1.”"),
    _gd(point="Money: line up and add.",
        steps="1. The ? is the whole: add. 2. Ones: 9 + 8 = 17: write 7, exchange. 3. Tens: 3 + 6 + 1 = 10: write 0, exchange. 4. Hundreds: 7 + 1 = 8.",
        tell="“Write QR before the answer.”",
        ell="Pre-teach “bike”, “helmet” and “costs”.",
        tier2="Draw a bar: QR 739 and QR 68.",
        watch="QR 87 (no 0 tens). Response: “10 tens: write 0, exchange.”"),
    _gd(point="A word problem with two exchanges.",
        steps="1. Put together: add. 2. Ones: 6 + 9 = 15. 3. Tens: 8 + 6 + 1 = 15. 4. Hundreds: 2 + 1 = 3.",
        tell="“Write beads after the answer.”",
        ell="Pre-teach “beads” with a picture. Frame: “Mona has ___ beads now.”",
        tier2="Base 10 for 286 and 69.",
        watch="345 (exchanged ten not added). Response: “Add the small 1 too.”"),
    _gd(point="Make a number that gives exactly 1 exchange.",
        steps="1. 241 has 1 one. 2. Try 35, 38, 53, 58, 83, 85. 3. Check the ones and the tens. 4. Only 83 and 85 make 12 tens.",
        tell="“Try a number. Check each column. Is there 1 exchange?”",
        ell="Frame: “I made ___. It needs 1 exchange because ___.”",
        tier2="Give the 6 possible numbers on cards to test.",
        watch="Choosing 58 (no exchange). Response: “4 tens + 5 tens: is it 10 or more?”",
        reveals="Reasons about when an exchange happens. Skip if overloaded."),
    _gd(point="Missing digits: think about the exchange.",
        steps="1. Ones: ? + 9 ends in 6, so 7 (16). 2. Tens: 5 + ? + 1 = 10, so 4. 3. Hundreds: 3 + 1 = 4.",
        tell="“What add 9 ends in 6?”",
        ell="Frame: “The missing digit is ___ because ___.”",
        tier2="Count on from 9 on a number line to 16.",
        watch="Writing 5 in the tens (forgets the exchange). Response: “Add the small 1 too.”",
        reveals="Reasons about the exchange. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="Line up and add with one exchange.",
        ell="Read the task aloud once.",
        tier2="Place value chart on the desk; no adult prompting.",
        watch="1119 (11 tens in full). Note it for tomorrow.",
        reveals="Lines up by value and exchanges tens."),
    _gd(point="Place a digit by its value, then add.",
        ell="Read the question aloud once.",
        tier2="No adult prompting.",
        watch="Circling hundreds (lines up from the left). Note who still does this.",
        reveals="Knows the 8 in 84 has a value of 80."),
]): p["guide"] = g

# ---------- yb19 upgrade (24 Nov): 4-box spaced warm-up, student line, intro and tools on every problem ----------
from defs._yb19 import upgrade, E, col, pvx, calc, Wm, wq, big  # noqa: E402

WARM4 = [
    calc("40 + 50 =", "90", "Addition", "fluency"),
    Wm(big("5 × 4 = {B}"), "20", "5 × 4 = ___", "Multiplication", "last week"),
    Wm(wq("Write &lt;, &gt; or =.", None, "476 {B} 467"), ">", "476 ___ 467", "Place value", "last month"),
    Wm(big("Half of 18 = {B}"), "9", "Half of 18 = ___", "Fractions", "last term"),
]
NLJ = lambda a, b, j: {"k": "numberline", "from": a, "to": b, "step": 10, "labels": [a, b], "jumps": j}
upgrade(L, {
    "prereq": [E("In this problem we find what a digit is worth.", pvx(252)), E("In this problem we add tens.", NLJ(40, 70, [[45, 65, "+20"]])),
               E("In this problem we add in columns.", col("+", 156, 263))],
    "ido": [E("In this problem we line up a 2-digit number under a 3-digit number.", col("+", 252, 23), pvx(252)),
            E("In this problem Sara and Ali save money.", col("+", 105, 87)),
            E("In this problem we check Dalal's answer.", col("+", 341, 52))],
    "wedo": [E("In this problem we add with counters.", pvx(328), col("+", 328, 36)), E("In this problem we count the exchanges.", col("+", 754, 66)),
             E("In this problem we add on a number line.", NLJ(230, 300, [[234, 284, "+50"], [284, 291, "+7"]])),
             E("In this problem a shop gets more dates.", col("+", 168, 42))],
    "youdo": [E("In this problem we complete a column addition.", col("+", 572, 45)), E("In this problem we use a chart, then columns.", pvx(147), col("+", 147, 38)),
              E("In this problem we add on grid paper.", col("+", 845, 72)), E("In this problem we count the exchanges.", col("+", 436, 85)),
              E("In this problem we add 2 prices.", col("+", 739, 68)), E("In this problem Mona gets more beads.", col("+", 286, 69)),
              E("In this problem we make a number that needs 1 exchange.", pvx(241)), E("In this problem we find missing digits.", col("+", 357, 49))],
    "exit": [E("In this problem we add in columns.", col("+", 156, 63)), E("In this problem we line up the tens.", col("+", 307, 84))],
}, WARM4, "In this lesson we will add a 2-digit number to a 3-digit number. We line up the ones and the tens, then exchange when we need to.",
   "Use rods for 40 + 50; draw 5 groups of 4; build both numbers with counters; share 18 counters into 2 groups.")
for _sec in ("ido", "wedo"):
    for _p in L[_sec]: _p.setdefault("multistep", False)
L["wedo"].insert(0, L["ido"].pop(2))   # the Dalal check becomes the first We Do (2 modeled I Do keep the sheet in its cap)

# ---------- qw3 (27 Nov): visual / concrete support card on every problem, warm-up guides, tools preloaded ----------
from lessons import _gd as _g0  # noqa: E402


def _S(c, v, s, *t, i=None):
    d = dict(concrete=c, visual=v, say=s, tools=list(t))
    if i: d["ideas"] = i
    return d


def _sup(L, sups):
    for sec, lst in sups.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            kw = getattr(p.get("guide"), "kw", None)
            p["guide"] = _g0(**{**kw, "support": s}) if kw is not None else p.get("guide", "") + _g0(support=s)


def _add(a, b, ex):
    """support card for a column addition a + b with base 10 on a place value chart"""
    return _S([f"Build {a} with base 10 on a place value chart.", f"Build {b} under it: tens and ones only.",
               "Put the ones together, then the tens, then the hundreds." + (" 10 ones? Swap them for 1 ten rod." if ex else "")],
              [f"Draw {a} and {b} as sticks (tens) and dots (ones) in H, T, O columns.", "Ring each group of 10 you can make.",
               "Write one digit in each column."],
              f"“{b} has no hundreds. Its digits go under the tens and ones, because that is their value.”",
              pvx(a), col("+", a, b))


_sup(L, {
    "prereq": [_S(["Build 252 with base 10: 2 flats, 5 rods, 2 cubes.", "Touch the 5 rods. Count them in tens: 10, 20, 30, 40, 50."],
                  ["Draw 252 on a place value chart with dots.", "Ring the tens column. Write 50 under it."],
                  "“The 5 is in the tens column. 5 tens is 50.”", pvx(252)),
               _S(["Build 45 with 4 rods and 5 cubes.", "Add 2 rods. Count the rods in tens: 10, 20 ... 60, then the 5 cubes."],
                  ["Draw a number line from 40 to 70.", "Jump +10, +10 from 45: 55, 65."],
                  "“20 is 2 tens. The ones stay the same.”", {"k": "numberline", "from": 40, "to": 70, "step": 5, "marks": [45, 65], "jumps": [[45, 55, "+10"], [55, 65, "+10"]]}),
               _add(156, 263, True)],
    "ido": [_add(252, 23, False), _add(105, 87, True)],
    "wedo": [_S(["Build 341 and 52 with base 10.", "Put 52 in the tens and ones. Is there a flat in 52? No.", "Add: 3 hundreds, 9 tens, 3 ones."],
                ["Draw 52 as 5 sticks and 2 dots.", "Compare with Dalal's columns: 5 sticks are tens, not hundreds."],
                "“52 has no hundreds. The 5 has a value of 50.”", pvx(341), col("+", 341, 52)),
             _add(328, 36, True), _add(754, 66, True),
             _S(["Make 234 with base 10.", "Add 5 rods one at a time: 244, 254, 264, 274, 284.", "Add 7 cubes: 291."],
                 ["Draw an empty number line. Start at 234.", "Jump +50 to 284, then +7 to 291."],
                 "“57 is 50 and 7. Add the tens, then the ones.”",
                 {"k": "numberline", "from": 230, "to": 300, "step": 10, "marks": [234, 284, 291], "jumps": [[234, 284, "+50"], [284, 291, "+7"]]}),
             _add(168, 42, True)],
    "youdo": [_add(572, 45, True), _add(147, 38, True), _add(845, 72, True), _add(436, 85, True),
              _S(["Use QR 100, QR 10 and QR 1 notes: make QR 739 and QR 68.", "Put the notes together. Swap 10 QR 1 notes for 1 QR 10 note."],
                 ["Draw a bar: QR 739 and QR 68 are the parts.", "The whole is the cost altogether."],
                 "“Put together the 2 parts: add.”", {"k": "barmodel", "mode": "partwhole", "parts": [739, 68], "whole": "?", "answer": 807, "unit": "QR"}, col("+", 739, 68)),
              _add(286, 69, True),
              _S(["Build 241 with base 10.", "Make 83 with 8 rods and 3 cubes. Add them.", "Count the swaps: 12 tens, so 1 swap."],
                 ["Write 241 + 83 in columns.", "Check each column: is it 10 or more?"],
                 "“An exchange happens when a column has 10 or more.”", pvx(241), col("+", 241, 83)),
              _S(["Build 49 with base 10.", "Add cubes to 9 ones until you have 16 ones: 7 more. So the missing ones digit is 7.", "Swap 10 ones for 1 ten. Find the tens: 5 + ? + 1 = 10, so 4."],
                 ["Draw the column sum with boxes.", "Write the small 1 under the tens."],
                 "“Which number add 9 gives 6 in the ones?”", col("+", 357, 49))],
    "exit": [_add(156, 63, True), _add(307, 84, True)],
})

L["warm4_guides"] = [
    _g0(intro="We add tens.", steps=["Say 40 as 4 tens and 50 as 5 tens.", "Add the tens: 4 + 5 = 9 tens.", "9 tens is 90."],
        point="Adding tens is like adding ones: 4 tens + 5 tens = 9 tens, because we count tens like ones.", ell="Frame: “4 tens and 5 tens is ___ tens.”",
        tier2="Give 9 rods to count.", watch="Writing 9. Response: “9 what? 9 tens is 90.”",
        tools=[{"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": "all", "jumps": [[40, 90, "+50"]]}],
        support=_S(["Make 40 with 4 rods and 50 with 5 rods.", "Count all the rods in tens: 10, 20 ... 90."], ["Draw 4 sticks and 5 sticks.", "Count them in tens."],
                   "“4 tens and 5 tens make 9 tens.”", {"k": "bundles", "tens": 9, "ones": 0})),
    _g0(intro="We multiply by 5.", steps=["5 × 4 means 5 groups of 4.", "Count in 4s or count in 5s 4 times.", "Write 20."],
        point="5 × 4 is 5 equal groups of 4; counting the groups gives the total.", ell="Frame: “5 groups of 4 is ___.”",
        tier2="Count 5s on fingers: 5, 10, 15, 20.", watch="Writing 9 (added). Response: “× means groups. How many in each group?”",
        tools=[{"k": "array", "rows": 5, "cols": 4, "showTotal": True}],
        support=_S(["Make 5 groups of 4 cubes.", "Count all the cubes."], ["Draw 5 rows of 4 dots.", "Count in 4s: 4, 8, 12, 16, 20."],
                   "“5 groups. 4 in each group. 20 in all.”", {"k": "equalgroups", "groups": 5, "each": 4, "total": 20})),
    _g0(intro="We compare 2 numbers.", steps=["Look at the hundreds: 4 and 4, the same.", "Look at the tens: 7 and 6.", "7 tens is more, so 476 > 467."],
        point="We compare the biggest place first, because 1 ten is worth more than all the ones.", ell="Frame: “___ is greater than ___.”",
        tier2="Build both numbers with base 10.", watch="Looking at the ones (6 < 7). Response: “Start with the hundreds, then the tens.”",
        tools=[{"k": "compare", "a": 476, "b": 467}],
        support=_S(["Build 476 and 467 with base 10.", "Match the flats, then the rods. Who has more rods?"], ["Draw both on place value charts.", "Ring the tens: 7 and 6."],
                   "“Same hundreds. 7 tens is more than 6 tens.”", {"k": "pvchart", "digits": 476}, {"k": "pvchart", "digits": 467})),
    _g0(intro="We find half of 18.", steps=["Take 18 counters.", "Share them into 2 equal groups.", "Count one group: 9."],
        point="Half means 2 equal parts; each part is half of the whole.", ell="Frame: “Half of 18 is ___.”",
        tier2="Share 18 counters into 2 cups, one at a time.", watch="Unequal groups. Response: “Are the 2 groups the same?”",
        tools=[{"k": "barmodel", "mode": "share", "total": 18, "groups": 2, "each": "?", "answer": 9}],
        support=_S(["Share 18 counters into 2 cups, 1 at a time.", "Count one cup."], ["Draw a bar of 18 split into 2 equal parts.", "Write 9 in each part."],
                   "“2 equal parts. Each part is half.”", {"k": "counters", "n": 18, "rows": 9})),
]

# ---------- best tools (best-tools wave G2; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# Base-ten blocks exchange first, then the column method it explains, then the place value chart.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": "all", "jumps": [[40, 90, "+50"]]}, {"k": "bundles", "tens": 9, "ones": 0}, {"k": "base10", "a": 40, "b": 50, "op": "+"}],
        [{"k": "array", "rows": 5, "cols": 4, "showTotal": True}, {"k": "equalgroups", "groups": 5, "each": 4, "total": 20}, {"k": "grid", "cols": 4, "rows": 5}],
        [{"k": "compare", "a": 476, "b": 467}, {"k": "pvchart", "digits": 476}, {"k": "numberline", "from": 400, "to": 500, "step": 100, "labels": "ends", "marks": [476, 467]}],
        [{"k": "barmodel", "mode": "share", "total": 18, "groups": 2, "each": "?", "answer": 9}, {"k": "counters", "n": 18, "rows": 9}, {"k": "tenframe", "count": 18, "frames": 2}],
    ],
    "prereq": [
        [{"k": "base10", "a": 252, "op": "show"}, {"k": "pvchart", "digits": 252}],
        [{"k": "base10", "a": 45, "b": 20, "op": "+"}, {"k": "pvchart", "digits": 45}, {"k": "numberline", "from": 40, "to": 70, "step": 10, "labels": [40, 70], "jumps": [[45, 65, "+20"]]}],
        [{"k": "base10", "a": 156, "b": 263, "op": "+"}, {"k": "column", "op": "+", "a": 156, "b": 263}, {"k": "pvchart", "digits": 156}],
    ],
    "ido": [
        [{"k": "base10", "a": 252, "b": 23, "op": "+"}, {"k": "column", "op": "+", "a": 252, "b": 23}, {"k": "pvchart", "digits": 252}],
        [{"k": "base10", "a": 105, "b": 87, "op": "+"}, {"k": "column", "op": "+", "a": 105, "b": 87}, {"k": "pvchart", "digits": 105}],
    ],
    "wedo": [
        [{"k": "base10", "a": 341, "b": 52, "op": "+"}, {"k": "column", "op": "+", "a": 341, "b": 52}, {"k": "pvchart", "digits": 341}],
        [{"k": "pvchart", "digits": 328}, {"k": "base10", "a": 328, "b": 36, "op": "+"}, {"k": "column", "op": "+", "a": 328, "b": 36}],
        [{"k": "base10", "a": 754, "b": 66, "op": "+"}, {"k": "column", "op": "+", "a": 754, "b": 66}, {"k": "pvchart", "digits": 754}],
        [{"k": "numberline", "from": 230, "to": 300, "step": 10, "labels": [230, 300], "jumps": [[234, 284, "+50"], [284, 291, "+7"]]}, {"k": "base10", "a": 234, "b": 57, "op": "+"}, {"k": "pvchart", "digits": 234}],
        [{"k": "base10", "a": 168, "b": 42, "op": "+"}, {"k": "column", "op": "+", "a": 168, "b": 42}, {"k": "pvchart", "digits": 168}],
    ],
    "youdo": [
        [{"k": "column", "op": "+", "a": 572, "b": 45}, {"k": "base10", "a": 572, "b": 45, "op": "+"}, {"k": "pvchart", "digits": 572}],
        [{"k": "pvchart", "digits": 147}, {"k": "base10", "a": 147, "b": 38, "op": "+"}, {"k": "column", "op": "+", "a": 147, "b": 38}],
        [{"k": "base10", "a": 845, "b": 72, "op": "+"}, {"k": "column", "op": "+", "a": 845, "b": 72}, {"k": "pvchart", "digits": 845}],
        [{"k": "base10", "a": 436, "b": 85, "op": "+"}, {"k": "column", "op": "+", "a": 436, "b": 85}, {"k": "pvchart", "digits": 436}],
        [{"k": "base10", "a": 739, "b": 68, "op": "+"}, {"k": "column", "op": "+", "a": 739, "b": 68}, {"k": "pvchart", "digits": 739}],
        [{"k": "base10", "a": 286, "b": 69, "op": "+"}, {"k": "column", "op": "+", "a": 286, "b": 69}, {"k": "pvchart", "digits": 286}],
        [{"k": "base10", "a": 241, "op": "show"}, {"k": "column", "op": "+", "a": 241, "b": 83}, {"k": "pvchart", "digits": 241}],
        [{"k": "base10", "a": 357, "b": 49, "op": "+"}, {"k": "column", "op": "+", "a": 357, "b": 49}, {"k": "pvchart", "digits": 357}],
    ],
    "exit": [
        [{"k": "base10", "a": 156, "b": 63, "op": "+"}, {"k": "column", "op": "+", "a": 156, "b": 63}, {"k": "pvchart", "digits": 156}],
        [{"k": "column", "op": "+", "a": 307, "b": 84}, {"k": "base10", "a": 307, "b": 84, "op": "+"}, {"k": "pvchart", "digits": 307}],
    ],
})
# the Visual / concrete support card's own tools: (concrete_tool, visual_tool) per problem
set_support_tools(L, {
    "warm": [
        ([{"k": "base10", "a": 40, "b": 50, "op": "+"}, {"k": "pvchart", "digits": 40}], {"k": "bundles", "tens": 9, "ones": 0}),
        ({"k": "equalgroups", "groups": 5, "each": 4, "total": 20}, {"k": "array", "rows": 5, "cols": 4, "showTotal": True}),
        ([{"k": "base10", "a": 476, "op": "show"}, {"k": "pvchart", "digits": 476}], {"k": "pvchart", "digits": 476}),
        ([{"k": "sharemat", "total": 18, "groups": 2, "mode": "share", "pairs": True}, {"k": "counters", "n": 18, "rows": 9}], {"k": "barmodel", "mode": "share", "total": 18, "groups": 2, "each": "?", "answer": 9}),
    ],
    "prereq": [
        ([{"k": "base10", "a": 252, "op": "show"}, {"k": "pvchart", "digits": 252}], {"k": "pvchart", "digits": 252}),
        ([{"k": "base10", "a": 45, "b": 20, "op": "+"}, {"k": "bundles", "tens": 4, "ones": 5}], {"k": "numberline", "from": 40, "to": 70, "step": 10, "labels": [40, 70], "jumps": [[45, 65, "+20"]]}),
        ([{"k": "base10", "a": 156, "b": 263, "op": "+"}, {"k": "pvchart", "digits": 156}], {"k": "pvchart", "digits": 156}),
    ],
    "ido": [
        ([{"k": "base10", "a": 252, "b": 23, "op": "+"}, {"k": "pvchart", "digits": 252}], {"k": "pvchart", "digits": 252}),
        ([{"k": "base10", "a": 105, "b": 87, "op": "+"}, {"k": "pvchart", "digits": 105}], {"k": "pvchart", "digits": 105}),
    ],
    "wedo": [
        ([{"k": "base10", "a": 341, "b": 52, "op": "+"}, {"k": "pvchart", "digits": 341}], {"k": "pvchart", "digits": 341}),
        ([{"k": "base10", "a": 328, "b": 36, "op": "+"}, {"k": "pvchart", "digits": 328}], {"k": "pvchart", "digits": 328}),
        ([{"k": "base10", "a": 754, "b": 66, "op": "+"}, {"k": "pvchart", "digits": 754}], {"k": "pvchart", "digits": 754}),
        ([{"k": "base10", "a": 234, "b": 57, "op": "+"}, {"k": "pvchart", "digits": 234}], {"k": "numberline", "from": 230, "to": 300, "step": 10, "labels": [230, 300], "jumps": [[234, 284, "+50"], [284, 291, "+7"]]}),
        ([{"k": "base10", "a": 168, "b": 42, "op": "+"}, {"k": "pvchart", "digits": 168}], {"k": "pvchart", "digits": 168}),
    ],
    "youdo": [
        ([{"k": "base10", "a": 572, "b": 45, "op": "+"}, {"k": "pvchart", "digits": 572}], {"k": "pvchart", "digits": 572}),
        ([{"k": "base10", "a": 147, "b": 38, "op": "+"}, {"k": "pvchart", "digits": 147}], {"k": "pvchart", "digits": 147}),
        ([{"k": "base10", "a": 845, "b": 72, "op": "+"}, {"k": "pvchart", "digits": 845}], {"k": "pvchart", "digits": 845}),
        ([{"k": "base10", "a": 436, "b": 85, "op": "+"}, {"k": "pvchart", "digits": 436}], {"k": "pvchart", "digits": 436}),
        ([{"k": "base10", "a": 739, "b": 68, "op": "+"}, {"k": "pvchart", "digits": 739}], {"k": "barmodel", "mode": "partwhole", "parts": [739, 68], "whole": "?", "answer": 807, "unit": "QR"}),
        ([{"k": "base10", "a": 286, "b": 69, "op": "+"}, {"k": "pvchart", "digits": 286}], {"k": "pvchart", "digits": 286}),
        ([{"k": "base10", "a": 241, "op": "show"}, {"k": "pvchart", "digits": 241}], {"k": "pvchart", "digits": 241}),
        ([{"k": "base10", "a": 357, "b": 49, "op": "+"}, {"k": "pvchart", "digits": 357}], {"k": "column", "op": "+", "a": 357, "b": 49}),
    ],
    "exit": [
        ([{"k": "base10", "a": 156, "b": 63, "op": "+"}, {"k": "pvchart", "digits": 156}], {"k": "pvchart", "digits": 156}),
        ([{"k": "base10", "a": 307, "b": 84, "op": "+"}, {"k": "pvchart", "digits": 307}], {"k": "pvchart", "digits": 307}),
    ],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 40 + 50 with your number cards.', choices=[80, 90, 100], answer=90, correct_when='Shows 90 (the number cards): 90', tool={'k': 'numberline', 'from': 0, 'to': 100, 'step': 10, 'labels': 'all', 'jumps': [[40, 90, '+50']]}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 5 × 4 with your number cards.', choices=[10, 20, 30], answer=20, correct_when='Shows 20 (the number cards): 20', tool={'k': 'array', 'rows': 5, 'cols': 4, 'showTotal': True}),
        dict(mode='hold_up', card='word', prompt='Show the sign: greater than, less than or equal to.', choices=['<', '=', '>'], answer='>', correct_when='Shows > (greater than): >', tool={'k': 'compare', 'a': 476, 'b': 467}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[8, 9, 10], answer=9, correct_when='Shows 9 (fingers or the 9 card): 9', tool={'k': 'barmodel', 'mode': 'share', 'total': 18, 'groups': 2, 'each': '?', 'answer': 9}),
    ],
    "prereq": [
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[40, 50, 60], answer=50, correct_when='Shows 50 (the number cards): 50 (5 tens)', tool={'k': 'base10', 'a': 252, 'op': 'show'}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 45 + 20 with your number cards.', choices=[64, 65, 66], answer=65, correct_when='Shows 65 (the number cards): 65', tool={'k': 'base10', 'a': 45, 'b': 20, 'op': '+'}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 156 + 263 with your number cards.', choices=[418, 419, 420], answer=419, correct_when='Shows 419 (number cards, arrow cards or base ten): 419', tool={'k': 'base10', 'a': 156, 'b': 263, 'op': '+'}),
    ],
    "ido": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 252 + 23 with your number cards.', choices=[274, 275, 276], answer=275, correct_when='Shows 275 (number cards, arrow cards or base ten): Ones: 2 + 3 = 5 · Tens: 5 + 2 = 7 · Hundreds: 2 · 275', tool={'k': 'base10', 'a': 252, 'b': 23, 'op': '+'}),
        dict(mode='say', prompt='Tell me your answer.', frame='I exchange 10 ones for ___ ten.', correct_when='Says it (or points while the adult says it): Ones: 5 + 7 = 12, write 2, exchange 10 ones for 1 ten · Tens: 0 + 8 + 1 = 9 · Hundreds: 1 ...', tool={'k': 'base10', 'a': 105, 'b': 87, 'op': '+'}),
    ],
    "wedo": [
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Dalal right?', choices=['yes', 'no'], answer='no', correct_when='Shows no: No. Dalal put 52 in the hundreds and tens. The 2 is ones, the 5 is tens. 341 + 52 = 393', tool={'k': 'base10', 'a': 341, 'b': 52, 'op': '+'}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 328 + 36 with your number cards.', choices=[363, 364, 365], answer=364, correct_when='Shows 364 (number cards, arrow cards or base ten): 8 + 6 = 14: exchange 10 ones for 1 ten · 2 + 3 + 1 = 6 · 3 · 364', tool={'k': 'pvchart', 'digits': 328}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 754 + 66 with your number cards.', choices=[810, 820, 830], answer=820, correct_when='Shows 820 (number cards, arrow cards or base ten): 4 + 6 = 10: write 0, exchange · 5 + 6 + 1 = 12: write 2, exchange · 7 + 1 = 8 · 820 (2 ...', tool={'k': 'base10', 'a': 754, 'b': 66, 'op': '+'}),
        dict(mode='tap', card='number', prompt='Point to the answer.', choices=[290, 291, 292], answer=291, correct_when='Points to or taps 291: 234 + 50 = 284 · 284 + 7 = 291', tool={'k': 'numberline', 'from': 230, 'to': 300, 'step': 10, 'labels': [230, 300], 'jumps': [[234, 284, '+50'], [284, 291, '+7']]}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 168 + 42 with your number cards.', choices=[200, 210, 220], answer=210, correct_when='Shows 210 (number cards, arrow cards or base ten): 8 + 2 = 10 · 6 + 4 + 1 = 11 · 1 + 1 = 2 · 210 dates', tool={'k': 'base10', 'a': 168, 'b': 42, 'op': '+'}),
    ],
    "youdo": [
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[616, 617, 618], answer=617, correct_when='Shows 617 after the steps: 2 + 5 = 7 · 7 + 4 = 11 · 5 + 1 = 6 · 617', tool={'k': 'base10', 'a': 572, 'b': 45, 'op': '+'}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 147 + 38 with your number cards.', choices=[184, 185, 186], answer=185, correct_when='Shows 185 (number cards, arrow cards or base ten): 15 ones: exchange · 185', tool={'k': 'pvchart', 'digits': 147}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 845 + 72 with your number cards.', choices=[916, 917, 918], answer=917, correct_when='Shows 917 (number cards, arrow cards or base ten): 917', tool={'k': 'base10', 'a': 845, 'b': 72, 'op': '+'}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 436 + 85 with your number cards.', choices=[520, 521, 522], answer=521, correct_when='Shows 521 (number cards, arrow cards or base ten): 521 (2 exchanges)', tool={'k': 'base10', 'a': 436, 'b': 85, 'op': '+'}),
        dict(mode='tap', card='word', prompt='Point to how much money.', choices=['QR 806', 'QR 807', 'QR 808'], answer='QR 807', correct_when='Points to or taps QR 807: QR 807', tool={'k': 'base10', 'a': 739, 'b': 68, 'op': '+'}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 286 + 69 with your number cards.', choices=[354, 355, 356], answer=355, correct_when='Shows 355 (number cards, arrow cards or base ten): 355 beads', tool={'k': 'base10', 'a': 286, 'b': 69, 'op': '+'}),
        dict(mode='point', prompt='Point to one number that works.', correct_when='Points to 241 + 83 = 324 or 241 + 85 = 326 (either is correct)', tool={'k': 'base10', 'a': 241, 'op': 'show'}),
        dict(mode='say', prompt='Tell me the missing digits.', frame='The missing digits are ___ and ___.', correct_when='Says them (or holds up the digit cards): 357 + 49 = 406 (7 and 4)', tool={'k': 'base10', 'a': 357, 'b': 49, 'op': '+'}),
    ],
    "exit": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 156 + 63 with your number cards.', choices=[218, 219, 220], answer=219, correct_when='Shows 219 (number cards, arrow cards or base ten): 9 ones · 11 tens: exchange · 219', tool={'k': 'base10', 'a': 156, 'b': 63, 'op': '+'}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 307 + 84 with your number cards.', choices=[390, 391, 392], answer=391, correct_when='Shows 391 (number cards, arrow cards or base ten): tens (value 80) · 391', tool={'k': 'base10', 'a': 307, 'b': 84, 'op': '+'}),
    ],
})
