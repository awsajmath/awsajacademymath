"""G3 · Subtract two 4-digit numbers - one exchange (support block, G3 W08).
Sources: WRM Y4 Autumn Block 2 (Addition and subtraction) Step 6 teaching slides and its Guide D teaching guide
(Curriculum Hub; site Grade 3 resources, block 2 step 6). Pictures are redrawn (defs/_yb24.py): a Th H T O chart with
labeled place value counters (the exchanged counter a dashed, crossed-out ghost; the 10 new counters in a dashed ring;
the counters taken away crossed out) and the column method on a Th H T O grid with the crossed digit and the new
digit above. Exactly one exchange, in any column; a 4-digit number minus a 3-digit number too."""
from lessons import _gd, coins_svg, SBOX
from defs._yb24 import colm, pvc, choices, fr, finish, calc, Wm, wq, PVT, COLT

TF = '<p class="frame"><span class="pick">True</span> <span class="pick">False</span></p>'
C = lambda a, b: COLT(a, b, "-")
M = "−"

L = dict(
    id="G3_Subtract_two_4digit_numbers_one_exchange", warm_h=30, check_h=48,
    tools=["column", "pvchart", "pv10", "pv100"],
    grade="Grade 3",
    title="Subtract two 4-digit numbers - one exchange",
    ican="I can subtract two 4-digit numbers with one exchange.",
    ccss="3.NBT.A.2, 4.NBT.B.4",
    wrm="WRM Year 4 · Autumn Block 2 · Step 6",
    warm_domains=["Multiplication facts", "Money", "Fractions", "Addition"],
    prereq=[
        dict(q=f'<p class="big">457 − 128</p><p class="big">= {SBOX}</p>', a="329", slide="457 − 128 = ___", calc=False),
        dict(q='How many ones make 1 ten?' + fr("{S} ones"), a="10", slide="How many ones make 1 ten?"),
        dict(q='How many hundreds make 1 thousand?' + fr("{S} hundreds"), a="10", slide="How many hundreds make 1 thousand?"),
    ],
    intro=dict(
        vocab=[("column method", "line up the digits and subtract each column"), ("exchange", "swap 1 of a place for 10 of the place to its right"),
               ("difference", "the answer when we subtract")],
        svg=colm("4154", "1522", M, ans="2632", exch={0: "3"}, gets={1}),
        rule="Start with the ones. Ask: can I subtract? If not, exchange 1 from the next place to the left for 10. Cross out and write the new digit.",
        stem="I cannot subtract ___ from ___, so I exchange 1 ___ for 10 ___.",
    ),
    ido=[
        dict(wide=True, prompt="Work out 4,154 − 1,522. Use the counters.", svg=pvc([(4, 11, 5, 4)], ghost={0: (1, 0, 0, 0)}, ring=[(0, 1)], cw=128, r=11, labels=[""]),
             work=fr("4,154 − 1,522 = {B}"), a="2,632",
             notes="SAY: 'Ones: 4 − 2 = 2. Tens: 5 − 2 = 3. Hundreds: 1 − 5? I cannot subtract 5 hundreds from 1 hundred, so I exchange 1 thousand for 10 hundreds.' Show the ghost thousand and the 10 new hundreds. '11 − 5 = 6. Thousands: 3 − 1 = 2.' 2,632."),
        dict(prompt="Work out 8,229 − 6,145.", svg=colm("8229", "6145", M), work="", a="2,084 (exchange 1 hundred for 10 tens: 12 − 4 = 8)",
             notes="Choral: 'Ones: 9 − 5 = 4. Tens: 2 − 4? I cannot subtract 4 tens from 2 tens, so I exchange 1 hundred for 10 tens.' Cross out 2, write 1; 12 − 4 = 8. 'Hundreds: 1 − 1 = 0. Thousands: 8 − 6 = 2.' 2,084."),
        dict(prompt="Work out 6,472 − 1,238.", svg=colm("6472", "1238", M), work="", a="5,234 (exchange 1 ten for 10 ones: 12 − 8 = 4)",
             notes="THINK ALOUD: 'Ones: 2 − 8? I cannot. Exchange 1 ten for 10 ones: 12 − 8 = 4. Cross out the 7, write 6. Tens: 6 − 3 = 3. Hundreds 4 − 2 = 2. Thousands 6 − 1 = 5.' 5,234. ASK: 'Did the value change?' (No.)"),
    ],
    wedo=[
        dict(prompt="Does 7,346 − 2,125 need an exchange? Work it out.", svg=colm("7346", "2125", M), work=choices(["yes", "no"]), a="No. 5,221",
             notes="Partners ask in every column: 'Can I subtract?' Ones 6 − 5, tens 4 − 2, hundreds 3 − 1, thousands 7 − 2: yes every time. No exchange. 5,221."),
        dict(prompt="Work out 5,283 − 1,264.", svg=colm("5283", "1264", M), work="", a="4,019 (exchange 1 ten for 10 ones: 13 − 4 = 9)",
             notes="Partner A says 'Can I subtract?' for each column; partner B writes. Ones 3 − 4: exchange, 13 − 4 = 9. Tens 7 − 6 = 1. Hundreds 2 − 2 = 0. Thousands 4. 4,019."),
        dict(prompt="Sam says 1,364 − 630 = 1,734. True or false?", svg=colm("1364", " 630", M), work=TF, a="False. 1,364 − 630 = 734",
             notes="ASK: 'Hundreds: 3 − 6? Exchange the 1 thousand for 10 hundreds: 13 − 6 = 7.' SAY: 'The thousand was exchanged, so there are no thousands left.' 734."),
        dict(prompt="A school has QR 3,450. It spends QR 1,280 on books. How much money is left?", svg="", work=fr("QR 3,450 − QR 1,280 = QR {B}"), a="QR 2,170", calc=False,
             notes="ASK: 'Spends: subtract.' Ones 0 − 0 = 0. Tens 5 − 8: exchange 1 hundred, 15 − 8 = 7. Hundreds 3 − 2 = 1. Thousands 3 − 1 = 2. QR 2,170."),
    ],
    youdo=[
        dict(stars=1, prompt="Complete the column subtraction.", svg=colm("5476", "2158", M), work="", a="3,318"),
        dict(stars=1, prompt="Complete the column subtraction.", svg=colm("7629", "3472", M), work="", a="4,157"),
        dict(stars=1, prompt="Work out.", work='<p class="big">6,835 − 2,416 =</p>', a="4,419", calc=True),
        dict(stars=2, prompt="Work out.", work='<p class="big">4,527 − 362 =</p>', a="4,165", calc=True),
        dict(stars=2, prompt="Filip says 3,467 − 2,148 = 1,321. Circle the right answer.", svg="", work=choices(["1,321", "1,319", "1,329", "5,615"]), a="1,319"),
        dict(stars=2, prompt="True or false? Circle one.", work='<p class="big">8,436 − 5,218 = 3,218</p>' + TF, a="True"),
        dict(stars=3, prompt="A farm has 4,352 eggs. It sells 1,226 eggs on Monday. It sells 1,315 eggs on Tuesday. How many eggs are left?", svg="", work=True,
             a="4,352 − 1,226 = 3,126. 3,126 − 1,315 = 1,811 eggs"),
        dict(stars=3, prompt="Find the missing digit.", svg=colm("5?62", "2318", M, ans="3544"), work="", a="8 (5,862 − 2,318 = 3,544)"),
    ],
    exit=[
        dict(wide=True, prompt="Work out.", work='<p class="big">5,361 − 255 =</p>', a="5,106", calc=True),
        dict(wide=True, prompt="Complete.", svg="", work=fr("1 thousand = {B} hundreds"), a="10"),
    ],
)

L["warm4"] = [
    calc("9 × 6 =", "54", "Multiplication facts", "fluency"),
    Wm(wq("Count the money.", coins_svg([100, 100, 50, 10], grade="Grade 3"), "QR {B} and {B} dh"), "QR 2 and 60 dh",
       "Count the money: QR 1, QR 1, 50 dh, 10 dh. QR ___ and ___ dh", "Money", "last term"),
    Wm("Circle the fraction equal to 1." + choices(["5/6", "6/6", "1/6"]), "6/6", "Which fraction is equal to 1: 5/6, 6/6 or 1/6?", "Fractions", "last week"),
    calc("3,648 + 1,275 =", "4,923", "Addition", "last month"),
]
L["student_intro"] = "In this lesson we will subtract two 4-digit numbers. We start with the ones. If we cannot subtract, we exchange 1 from the next place."

# ---------- Guide D (Y4 Aut B2 Step 6), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y4 · Autumn · Block 2 · Step 6 · Subtract two 4-digit numbers - one exchange"
L["guide_url"] = "https://drive.google.com/file/d/1wa2fBul93hrZNumCdklteuqN8HzeQMw9/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>When a top digit is too small to subtract, exchange 1 from the next place to the left for 10: “I cannot subtract ___ ones from ___ ones, so I exchange 1 ten for 10 ones.”</p>
<div class="dnm"><b>Do not miss:</b> cross out and lower the place you exchanged from. The value stays the same: nothing is lost.</div>
<h4>Key model</h4><p>Place value counters on a Th H T O chart beside the column method.</p>
<h4>Avoid</h4><p>“Borrow”: say “exchange”. Taking the smaller digit from the bigger one. Two or more exchanges (a later step).</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: multiplication facts (fluency), money (last term), fractions (last week), addition (last month).</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>3-digit subtract with one exchange: 457 − 128 = 329.</li><li>10 ones make 1 ten.</li><li>10 hundreds make 1 thousand.</li></ul>
<div class="dnm"><b>Gate:</b> if a student cannot exchange in a 3-digit subtraction, stop. Run 457 − 128 with counters before the 4-digit work.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>column method</b> = line up the digits and subtract each column</li><li><b>exchange</b> = swap 1 of a place for 10 of the place to its right</li><li><b>difference</b> = the answer when we subtract</li></ul>
<h4>Teacher words</h4><ul><li>“Which column do we start in?”</li><li>“Can I subtract these ones? Do I have enough?”</li><li>“1 ten becomes how many ones? Now cross out 1 ten.”</li></ul>
<h4>Routine</h4><p>Line up, start with the ones, ask “Can I subtract?”, exchange if not, cross out and write the new digit, subtract, read the difference.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>4,154 − 1,522 with counters: exchange 1 thousand for 10 hundreds.</li><li>8,229 − 6,145: exchange 1 hundred for 10 tens.</li><li>6,472 − 1,238: exchange 1 ten for 10 ones.</li></ol>
<h4>Watch for</h4><ul><li><b>Smaller from bigger (5 − 1 = 4 in the hundreds):</b> “Is 1 − 5 the same as 5 − 1? Exchange.”</li><li><b>Forgetting to cross out:</b> “You took 1 thousand. How many thousands now?”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A asks “Can I subtract?” for each column, partner B writes; swap.</p>
<h4>Watch for</h4><ul><li><b>Exchanging when not needed:</b> “Do you have enough already? Then no exchange.”</li><li><b>Sam's 1,734:</b> “The thousand was exchanged. Is there 1 thousand left?”</li></ul>
<h4>If stuck</h4><p>Drop to a 3-digit version (457 − 128) with counters, then return.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Counters and a Th H T O chart on the tables. Plain calculations and the eggs problem have grid paper.</p>
<h4>Skip if overloaded</h4><p>Protect: can I subtract, exchange 1, lower the left place. Leave the eggs problem and the missing digit (★★★) until one exchange is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>5,361 − 255 = 5,106. Shows: exchanges in the ones; lines up a 3-digit number.</li><li>1 thousand = 10 hundreds. Shows: the exchange keeps the value.</li></ul>
<h4>Show call</h4><p>Show Filip's 3,467 − 2,148 = 1,321. “Do you agree? Explain.” (Filip did 8 − 7; the right answer is 1,319.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: the 4 warm-up boxes and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“I cannot subtract ___ from ___, so I exchange 1 ___ for 10 ___.” “The value is the same: nothing is lost.”</p><h4>Support</h4><p>Place value counters and a Th H T O chart.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier, 3 and 4 harder.",
    ell="Read each box aloud once. Point to the key word.", tier2="Multiplication chart, play coins, fraction strips, a place value chart.",
    watch="Students who stop at box 1. Response: “Do box 2 next. Then try box 3.”")
L["learn_guide"] = _gd(intro="In this part we learn 3 words: column method, exchange, difference.",
    point="Subtraction cannot swap the digits (7 − 8 is not 8 − 7), so when the top digit is too small we exchange 1 for 10 of equal value.",
    ell="Gesture “exchange”: 1 finger from the left opens into 10 fingers. Students copy and say it.",
    student="“I cannot subtract 8 ones from 2 ones, so I exchange 1 ten for 10 ones.” Choral, partner, alone.",
    tier2="Counters on a Th H T O chart: swap 1 ten counter for 10 ones before writing.")

for p, g in zip(L["prereq"], [
    _gd(intro="In this problem we subtract with one exchange.", steps=["Ones: 7 − 8? Exchange 1 ten.", "17 − 8 = 9.", "Tens: 4 − 2 = 2. Hundreds: 4 − 1 = 3.", "Write 329."], tools=[C(457, 128)],
        point="The same exchange as last year, in a 3-digit number.", ell="Frame: “I cannot subtract 8 from 7, so I exchange.”", tier2="Counters on an H T O chart.",
        watch="331 (8 − 7). Response: “Bottom from top. Exchange.”", stuck="Gate: if this is not secure, practice it with counters first."),
    _gd(intro="In this problem 1 ten becomes ones.", steps=["1 ten is 10 ones.", "Write 10."], tools=[{"k": "pvchart", "cols": ["T", "O"], "digits": 10}],
        point="An exchange keeps the value: 1 ten and 10 ones are the same.", ell="Frame: “1 ten is 10 ones.”", tier2="A ten rod and 10 cubes side by side.",
        watch="Writing 1. Response: “Count the cubes in the rod.”"),
    _gd(intro="In this problem 1 thousand becomes hundreds.", steps=["1 thousand is 10 hundreds.", "Write 10."], tools=[{"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 1000}],
        point="Ten of one place is 1 of the next place, both ways.", ell="Frame: “1 thousand is 10 hundreds.”", tier2="A thousand counter and 10 hundred counters.",
        watch="Writing 100. Response: “How many hundreds, not how many ones.”"),
]): p["guide"] = g

for p, g in zip(L["ido"], [
    _gd(intro="In this problem we subtract 1,522 from 4,154 with counters.", steps=["Ones: 4 − 2 = 2. Tens: 5 − 2 = 3.", "Hundreds: 1 − 5? Exchange 1 thousand for 10 hundreds.", "11 − 5 = 6.", "Thousands: 3 − 1 = 2. Write 2,632."],
        tools=[C(4154, 1522), PVT(4154)], point="1 thousand and 10 hundreds are worth the same, so the exchange gives us enough hundreds without changing 4,154.",
        say="“Can I subtract 5 hundreds from 1 hundred?”", student="“I cannot subtract 5 from 1, so I exchange 1 thousand for 10 hundreds.”",
        ell="Point to each column as you say its name.", tier2="Students build 4,154 and do the swap.",
        watch="Writing 4 in the hundreds (5 − 1). Response: “Is 1 − 5 the same as 5 − 1?”"),
    _gd(intro="In this problem we subtract 6,145 from 8,229.", steps=["Ones: 9 − 5 = 4.", "Tens: 2 − 4? Exchange 1 hundred: 12 − 4 = 8.", "Hundreds: 1 − 1 = 0.", "Thousands: 8 − 6 = 2. Write 2,084."], tools=[C(8229, 6145)],
        point="The exchange comes from the place just to the left: a hundred for 10 tens.", say="“Can I subtract 4 tens from 2 tens?”",
        student="“I exchange 1 hundred for 10 tens.”", ell="Frame: “I cannot subtract ___ from ___, so I ___.”", tier2="Counters for the hundreds and tens.",
        watch="Hundreds 2 − 1 = 1 (did not cross out). Response: “You took 1 hundred. How many hundreds now?”"),
    _gd(intro="In this problem we subtract 1,238 from 6,472.", steps=["Ones: 2 − 8? Exchange 1 ten: 12 − 8 = 4.", "Tens: 6 − 3 = 3.", "Hundreds: 4 − 2 = 2.", "Thousands: 6 − 1 = 5. Write 5,234."], tools=[C(6472, 1238)],
        point="The exchange can be in any column; today there is only one.", say="“Did the value change?”", student="“No. 6,472 is still 6,472.”",
        ell="Frame: “I exchange 1 ten for 10 ones.”", tier2="Counters for the tens and ones.", watch="5,246 (8 − 2). Response: “Bottom from top. Exchange.”"),
]): p["guide"] = g

for p, g in zip(L["wedo"], [
    _gd(intro="In this problem we check if an exchange is needed.", steps=["Ask in every column: can I subtract?", "Yes, yes, yes, yes.", "Circle no. Write 5,221."], tools=[C(7346, 2125)],
        point="Exchange only when the top digit is too small.", student="“I can subtract in every column, so I do not exchange.”",
        ell="Frame: “Can I subtract? Yes.”", tier2="Cover all but one column.", watch="Exchanging anyway. Response: “Do you have enough already?”"),
    _gd(intro="In this problem we subtract 1,264 from 5,283.", steps=["Ones: 3 − 4? Exchange: 13 − 4 = 9.", "Tens: 7 − 6 = 1.", "Hundreds: 2 − 2 = 0.", "Thousands: 4. Write 4,019."], tools=[C(5283, 1264)],
        point="After an exchange the tens digit is 1 less: 8 tens become 7.", student="“I exchange 1 ten for 10 ones.”",
        ell="Partners say the stem together.", tier2="Counters on the chart.", watch="4,029. Response: “You took 1 ten. Cross out the 8.”"),
    _gd(intro="In this problem we check Sam's answer.", steps=["Ones 4, tens 3.", "Hundreds: 3 − 6? Exchange the 1 thousand.", "13 − 6 = 7. No thousands left.", "734: circle False."], tools=[C(1364, 630)],
        point="When the only thousand is exchanged, the thousands digit becomes 0.", student="“False. The thousand was exchanged, so the answer is 734.”",
        ell="Pre-teach “true” and “false” with a thumbs up and down.", tier2="Counters for 1,364: swap the thousand.",
        watch="Agreeing with Sam. Response: “How many thousands are left after the exchange?”"),
    _gd(intro="In this problem a school spends money on books.", steps=["Spends: subtract.", "Tens: 5 − 8? Exchange: 15 − 8 = 7.", "Hundreds: 3 − 2 = 1. Thousands: 2.", "QR 2,170 is left."], tools=[C(3450, 1280), {"k": "barmodel", "mode": "partwhole", "whole": 3450, "parts": [1280, "?"]}],
        point="Left after spending: the whole minus the part spent.", student="“QR 2,170 is left.”",
        ell="Pre-teach “spends” and “left” with play money.", tier2="Bar model: QR 3,450 split into 1,280 and ?.",
        watch="Adding. Response: “Does the school have more or less money now?”"),
]): p["guide"] = g

for p, g in zip(L["youdo"], [
    _gd(intro="In this problem we subtract 2,158 from 5,476.", tools=[C(5476, 2158)], point="One exchange in the ones.",
        steps="1. Ones: 6 − 8? Exchange 1 ten: 16 − 8 = 8. 2. Tens: 6 − 5 = 1. 3. Hundreds: 4 − 1 = 3. 4. Thousands: 3. 5. 3,318.",
        tell="“Ask in every column: can I subtract?”", ell="Frame: “I cannot subtract 8 from 6, so I exchange.”", tier2="Counters on the chart.",
        watch="3,322 (8 − 6). Response: “Bottom from top. Exchange.”"),
    _gd(intro="In this problem we subtract 3,472 from 7,629.", tools=[C(7629, 3472)], point="One exchange in the tens.",
        steps="1. Ones: 9 − 2 = 7. 2. Tens: 2 − 7? Exchange 1 hundred: 12 − 7 = 5. 3. Hundreds: 5 − 4 = 1. 4. Thousands: 4. 5. 4,157.",
        tell="“Cross out and write the new digit.”", ell="Frame: “I exchange 1 hundred for 10 tens.”", tier2="Counters for the hundreds and tens.",
        watch="4,257. Response: “You took 1 hundred. Cross out the 6.”"),
    _gd(intro="In this problem we subtract on grid paper.", tools=[C(6835, 2416)], point="Line up on the grid, one digit in each square.",
        steps="1. Write 6,835 and 2,416 in columns. 2. Ones: 5 − 6? Exchange: 15 − 6 = 9. 3. Tens: 2 − 1 = 1. 4. Hundreds 4, thousands 4. 5. 4,419.",
        tell="“One digit in each square.”", ell="Frame: “I line up the ones.”", tier2="Write Th H T O above the grid columns.",
        watch="Digits not lined up. Response: “Ones under ones.”"),
    _gd(intro="In this problem we subtract a 3-digit number.", tools=[C(4527, 362)], point="362 lines up from the ones: nothing to take from the thousands.",
        steps="1. Line up 362 under the H T O. 2. Ones: 7 − 2 = 5. 3. Tens: 2 − 6? Exchange 1 hundred: 12 − 6 = 6. 4. Hundreds: 4 − 3 = 1. 5. Thousands: 4. 6. 4,165.",
        tell="“Ones under ones. The 3 is 3 hundreds.”", ell="Frame: “I put 3 in the hundreds because it is worth 300.”", tier2="Shade the thousands column.",
        watch="Lining up 362 from the left. Response: “What is the 3 worth?”"),
    _gd(intro="In this problem we find the right answer for Filip.", tools=[C(3467, 2148)], point="Filip did 8 − 7 in the ones; that is smaller from bigger.",
        steps="1. Ones: 7 − 8? Exchange: 17 − 8 = 9. 2. Tens: 5 − 4 = 1. 3. Hundreds: 4 − 1 = 3. 4. Thousands: 1. 5. Circle 1,319.",
        tell="“Work it out first. Then circle.”", ell="Frame: “Filip did ___. Filip needed to exchange.”", tier2="Counters for 3,467.",
        watch="Circling 1,321. Response: “Is 7 − 8 the same as 8 − 7?”"),
    _gd(intro="In this problem we check if a subtraction is true.", tools=[C(8436, 5218)], point="Work it out, then compare.",
        steps="1. Ones: 6 − 8? Exchange: 16 − 8 = 8. 2. Tens: 2 − 1 = 1. 3. Hundreds: 4 − 2 = 2. 4. Thousands: 3. 5. 3,218: True.",
        tell="“Work it out first. Then circle.”", ell="Pre-teach “true” and “false” with a thumbs up and down.", tier2="Column grid on the desk.",
        watch="Circling False because the answer matches a number. Response: “Work it out. Do you get 3,218?”"),
    _gd(intro="In this problem a farm sells eggs on 2 days.", tools=[C(4352, 1226), C(3126, 1315)],
        point="Two steps: take away Monday's eggs, then take away Tuesday's eggs from what is left.",
        steps="1. 4,352 − 1,226 = 3,126 (exchange in the ones). 2. 3,126 − 1,315. 3. Hundreds: 1 − 3? Exchange: 11 − 3 = 8. 4. 1,811 eggs.",
        tell="“Use the grid paper. 2 steps: Monday, then Tuesday.”",
        ell="Pre-teach “sells” and “left”. Frame: “After Monday there are ___. After Tuesday there are ___.”", tier2="A bar: 4,352 with two parts taken away.",
        watch="Stopping at 3,126. Response: “What happened on Tuesday?”", reveals="A multi-step problem. Skip if overloaded."),
    _gd(intro="In this problem a digit is missing.", tools=[C(5862, 2318)], point="Work from the ones; the exchange is in the ones.",
        steps="1. Ones: 2 − 8? Exchange: 12 − 8 = 4. 2. Tens: 5 − 1 = 4. 3. Hundreds: ? − 3 = 5. 4. ? is 8.",
        tell="“Start with the ones.”", ell="Frame: “The missing digit is ___ because ___.”", tier2="Try digits with counters.",
        watch="Writing 2 (5 − 3). Response: “What take away 3 is 5?”", reveals="Reasons backward. Skip if overloaded."),
]): p["guide"] = g

for p, g in zip(L["exit"], [
    _gd(intro="In this problem we subtract a 3-digit number.", steps=["Line up 255 under the H T O.", "Ones: 1 − 5? Exchange: 11 − 5 = 6.", "Write 5,106."], tools=[C(5361, 255)],
        point="One exchange in the ones.", ell="Read the task aloud once.", tier2="Chart on the desk; no adult prompting.",
        watch="5,114 (5 − 1). Note it for tomorrow.", reveals="Exchanges and records it."),
    _gd(intro="In this problem we exchange a thousand.", steps=["1 thousand is 10 hundreds.", "Write 10."], tools=[{"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 1000}],
        point="The exchange keeps the value.", ell="Read the task aloud once.", tier2="No adult prompting.",
        watch="Writing 100 or 1. Note who for tomorrow.", reveals="Knows 1 thousand is 10 hundreds."),
]): p["guide"] = g
finish(L)

# ---------- 27 Nov gap fix: warm-up box notes, a support card on every problem (defs/_g3gap.py)
from defs._g3gap import done, S, W, wmul, wadd, subcol, PV, COL, FB, MON, BAR  # noqa: E402

done(L, warm=[
    wmul(9, 6),
    W("In this box we count QR 1, QR 1, 50 dh and 10 dh.", ["Count the notes: QR 2.", "Count the coins: 50, 60 dh.", "QR 2 and 60 dh."],
      "Count the notes, then the coins.", "Frame: “QR ___ and ___ dh.”", "Give play money: 2 QR 1 notes, 50 dh and 10 dh.",
      "Writing 62. Response: “Read the number on each note and coin.”", [MON([1, 1], [50, 10])],
      S(["Lay the notes, then the coins.", "Notes: QR 2. Coins: 50, 60 dh."], ["Draw the notes and coins.", "Write QR 2 and 60 dh."], "“Notes first, then coins.”", [MON([1, 1], [50, 10])])),
    W("In this box we find the fraction equal to 1.", ["1 whole is all the parts.", "6 sixths is all 6 parts.", "6/6 = 1."],
      "When the numerator and denominator are the same, the fraction is 1 whole.", "Frame: “6 sixths is 1 whole.”", "Fold a strip into 6. Shade all 6.",
      "Circling 1/6. Response: “1 sixth is 1 part. How many parts fill the whole?”", [FB(6, 6)],
      S(["Fold a strip into 6 parts. Shade all 6.", "The whole strip is shaded: 1."], ["Draw 3 bars: 5, 6 and 1 sixths shaded.", "Only 6/6 fills the bar."], "“All the parts make 1 whole.”", [FB(6, 6)])),
    wadd(3648, 1275),
], sup={
    "prereq": [
        subcol(457, 128),
        S(["Count 10 cubes. Snap them into a ten rod.", "10 ones make 1 ten."], ["Draw 10 dots. Ring them: 1 ten.", "Write 10 ones = 1 ten."], "“10 ones make 1 ten.”", [PV(10, ["T", "O"])]),
        S(["Count 10 hundred flats.", "Stack them: the same as 1 thousand cube."], ["Draw 10 hundreds in the chart.", "Ring them: 1 thousand."], "“10 hundreds make 1 thousand.”", [PV(1000, ["Th", "H", "T", "O"])]),
    ],
    "ido": [subcol(4154, 1522), subcol(8229, 6145), subcol(6472, 1238)],
    "wedo": [
        subcol(7346, 2125),
        subcol(5283, 1264),
        S(["Build 1,364. Take away 630: 6 tens from 6 tens, 3 hundreds from 3 hundreds? Not enough: exchange 1 thousand.", "13 hundreds − 6 hundreds = 7 hundreds. 0 thousands left: 734."],
          ["Write the column subtraction. Line up 630 under 364, not under 1,364.", "Sam forgot the exchange: the thousand is gone."], "“Line up the ones. Exchange when you need to.”", [COL("-", 1364, 630), PV(1364)]),
        subcol(3450, 1280, "riyals"),
    ],
    "youdo": [
        subcol(5476, 2158), subcol(7629, 3472), subcol(6835, 2416), subcol(4527, 362),
        subcol(3467, 2148),
        subcol(8436, 5218),
        S(["Build 4,352 eggs with counters. Take away 1,226 for Monday: 3,126.", "Take away 1,315 for Tuesday. Exchange where needed.", "Count what is left: 1,811 eggs."],
          ["Draw a bar of 4,352: Monday, Tuesday and what is left.", "Subtract Monday first, then Tuesday."], "“Take away Monday. Then take away Tuesday.”", [BAR([1226, 1315, "?"], whole=4352), COL("-", 4352, 1226), COL("-", 3126, 1315)]),
        S(["Build 2,318 and 3,544. Push them together: 5,862.", "The hundreds of the top number must be 8."], ["Write the column subtraction. Work from the ones.", "Hundreds: ? − 3 = 5, so ? = 8."], "“Use addition to check subtraction.”", [COL("-", 5862, 2318), COL("+", 3544, 2318)]),
    ],
    "exit": [
        subcol(5361, 255),
        S(["Count 10 hundred flats.", "Stack them: the same as 1 thousand cube."], ["Draw 1 thousand on the chart.", "Exchange it: 10 hundreds."], "“1 thousand is 10 hundreds.”", [PV(1000, ["Th", "H", "T", "O"])]),
    ],
})

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 3 CCSS: Subtracting 4-digit numbers is Grade 4 (4.NBT.B.4)."
