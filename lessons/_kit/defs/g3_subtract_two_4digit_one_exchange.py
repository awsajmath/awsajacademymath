"""G3 · Subtract two 3-digit numbers - one exchange (support block, G3 W08).
Restored and adapted (27 Nov, Tim: "as long as it does not add to our CCSS gaps"): the White Rose step subtracts 4-digit
numbers (Grade 4, 4.NBT.B.4); every problem now subtracts 3-digit numbers (and a 2-digit number) within 1,000
(3.NBT.A.2), one exchange in the tens or the ones, an H T O chart and column method (defs/_g3_3dig.py). Title
"4-digit" -> "3-digit" (slug kept).
Sources: WRM Y4 Autumn Block 2 (Addition and subtraction) Step 6 teaching slides and its Guide D teaching guide
(Curriculum Hub; site Grade 3 resources, block 2 step 6). Pictures are redrawn (defs/_yb24.py): an H T O chart with
labeled place value counters (the exchanged counter a dashed, crossed-out ghost; the 10 new counters in a dashed ring;
the counters taken away crossed out) and the column method on an H T O grid with the crossed digit and the new
digit above. Exactly one exchange, in any column; a 3-digit number minus a 2-digit number too."""
from lessons import _gd, coins_svg, SBOX
from defs._yb24 import colm, pvc, choices, fr, finish, calc, Wm, wq, PVT, COLT
from defs._g3_3dig import colm, pvc, PVT, hto  # noqa: F811 (3-digit: H T O)

TF = '<p class="frame"><span class="pick">True</span> <span class="pick">False</span></p>'
C = lambda a, b: COLT(a, b, "-")
M = "−"

L = dict(
    id="G3_Subtract_two_4digit_numbers_one_exchange", slug="g3-subtract-two-4-digit-numbers-one-exchange", warm_h=30, check_h=48,
    tools=["column", "pvchart", "pv10", "pv100"],
    grade="Grade 3",
    title="Subtract two 3-digit numbers - one exchange",
    ican="I can subtract two 3-digit numbers with one exchange.",
    ccss="3.NBT.A.2",
    wrm="WRM Year 4 · Autumn Block 2 · Step 6",
    warm_domains=["Multiplication facts", "Money", "Fractions", "Addition"],
    prereq=[
        dict(q=f'<p class="big">57 − 28</p><p class="big">= {SBOX}</p>', a="29", slide="57 − 28 = ___", calc=False),
        dict(q='How many ones make 1 ten?' + fr("{S} ones"), a="10", slide="How many ones make 1 ten?"),
        dict(q='How many tens make 1 hundred?' + fr("{S} tens"), a="10", slide="How many tens make 1 hundred?"),
    ],
    intro=dict(
        vocab=[("column method", "line up the digits and subtract each column"), ("exchange", "swap 1 of a place for 10 of the place to its right"),
               ("difference", "the answer when we subtract")],
        svg=colm("454", "182", M, ans="272", exch={1: "3"}, gets={2}),
        rule="Start with the ones. Ask: can I subtract? If not, exchange 1 from the next place to the left for 10. Cross out and write the new digit.",
        stem="I cannot subtract ___ from ___, so I exchange 1 ___ for 10 ___.",
    ),
    ido=[
        dict(wide=True, prompt="Work out 454 − 182. Use the counters.", svg=pvc([(0, 3, 15, 4)], ghost={0: (1, 0, 0)}, ring=[(0, 2)], cw=128, r=11, labels=[""]),
             work=fr("454 − 182 = {B}"), a="272",
             notes="SAY: 'Ones: 4 − 2 = 2. Tens: 5 − 8? I cannot subtract 8 tens from 5 tens, so I exchange 1 hundred for 10 tens.' Show the ghost hundred and the 10 new tens. '15 − 8 = 7. Hundreds: 3 − 1 = 2.' 272."),
        dict(prompt="Work out 829 − 145.", svg=colm("829", "145", M), work="", a="684 (exchange 1 hundred for 10 tens: 12 − 4 = 8)",
             notes="Choral: 'Ones: 9 − 5 = 4. Tens: 2 − 4? I cannot subtract 4 tens from 2 tens, so I exchange 1 hundred for 10 tens.' Cross out 8, write 7; 12 − 4 = 8. 'Hundreds: 7 − 1 = 6.' 684."),
        dict(prompt="Work out 472 − 238.", svg=colm("472", "238", M), work="", a="234 (exchange 1 ten for 10 ones: 12 − 8 = 4)",
             notes="THINK ALOUD: 'Ones: 2 − 8? I cannot. Exchange 1 ten for 10 ones: 12 − 8 = 4. Cross out the 7, write 6. Tens: 6 − 3 = 3. Hundreds 4 − 2 = 2.' 234. ASK: 'Did the value change?' (No.)"),
    ],
    wedo=[
        dict(prompt="Does 346 − 125 need an exchange? Work it out.", svg=colm("346", "125", M), work=choices(["yes", "no"]), a="No. 221",
             notes="Partners ask in every column: 'Can I subtract?' Ones 6 − 5, tens 4 − 2, hundreds 3 − 1: yes every time. No exchange. 221."),
        dict(prompt="Work out 583 − 264.", svg=colm("583", "264", M), work="", a="319 (exchange 1 ten for 10 ones: 13 − 4 = 9)",
             notes="Partner A says 'Can I subtract?' for each column; partner B writes. Ones 3 − 4: exchange, 13 − 4 = 9. Tens 7 − 6 = 1. Hundreds 5 − 2 = 3. 319."),
        dict(prompt="Saad says 364 − 82 = 382. True or false?", svg=colm("364", "  82", M), work=TF, a="False. 364 − 82 = 282",
             notes="ASK: 'Tens: 6 − 8? Exchange 1 hundred for 10 tens: 16 − 8 = 8.' SAY: 'A hundred was exchanged, so there are only 2 hundreds left.' 282."),
        dict(prompt="A school has QR 450. It spends QR 280 on books. How much money is left?", svg="", work=fr("QR 450 − QR 280 = QR {B}"), a="QR 170", calc=False,
             notes="ASK: 'Take away: the money spent goes.' Ones 0 − 0 = 0. Tens 5 − 8: exchange 1 hundred, 15 − 8 = 7. Hundreds 3 − 2 = 1. QR 170."),
    ],
    youdo=[
        dict(stars=1, prompt="Complete the column subtraction.", svg=colm("476", "158", M), work="", a="318"),
        dict(stars=1, prompt="Complete the column subtraction.", svg=colm("629", "472", M), work="", a="157"),
        dict(stars=1, prompt="Work out.", work='<p class="big">835 − 416 =</p>', a="419", calc=True),
        dict(stars=2, prompt="Work out.", work='<p class="big">527 − 62 =</p>', a="465", calc=True),
        dict(stars=2, prompt="Faisal says 467 − 148 = 321. Circle the right answer.", svg="", work=choices(["321", "319", "329", "615"]), a="319"),
        dict(stars=2, prompt="True or false? Circle one.", work='<p class="big">436 − 218 = 218</p>' + TF, a="True"),
        dict(stars=3, prompt="A farm has 852 eggs. It sells 226 eggs on Monday. It sells 315 eggs on Tuesday. How many eggs are left?", svg="", work=True,
             a="852 − 226 = 626. 626 − 315 = 311 eggs"),
        dict(stars=3, prompt="Find the missing digit.", svg=colm("?62", "318", M, ans="544"), work="", a="8 (862 − 318 = 544)"),
    ],
    exit=[
        dict(wide=True, prompt="Work out.", work='<p class="big">361 − 255 =</p>', a="106", calc=True),
        dict(wide=True, prompt="Complete.", svg="", work=fr("1 hundred = {B} tens"), a="10"),
    ],
)

L["warm4"] = [
    calc("9 × 6 =", "54", "Multiplication facts", "fluency"),
    Wm(wq("Count the money.", coins_svg([100, 100, 50, 10], grade="Grade 3"), "QR {B} and {B} dh"), "QR 2 and 60 dh",
       "Count the money: QR 1, QR 1, 50 dh, 10 dh. QR ___ and ___ dh", "Money", "last term"),
    Wm("Circle the fraction equal to 1." + choices(["5/6", "6/6", "1/6"]), "6/6", "Which fraction is equal to 1: 5/6, 6/6 or 1/6?", "Fractions", "last week"),
    calc("648 + 275 =", "923", "Addition", "last month"),
]
L["student_intro"] = "In this lesson we will subtract two 3-digit numbers. We start with the ones. If we cannot subtract, we exchange 1 from the next place."

# ---------- Guide D (Y4 Aut B2 Step 6), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y4 · Autumn · Block 2 · Step 6 · Subtract two 4-digit numbers - one exchange"
L["guide_url"] = "https://drive.google.com/file/d/1wa2fBul93hrZNumCdklteuqN8HzeQMw9/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>When a top digit is too small to subtract, exchange 1 from the next place to the left for 10: “I cannot subtract ___ ones from ___ ones, so I exchange 1 ten for 10 ones.”</p>
<div class="dnm"><b>Do not miss:</b> cross out and lower the place you exchanged from. The value stays the same: nothing is lost.</div>
<h4>Key model</h4><p>Place value counters on an H T O chart beside the column method.</p>
<h4>Avoid</h4><p>4-digit numbers (Grade 4). “Borrow”: say “exchange”. Taking the smaller digit from the bigger one. Two or more exchanges (a later step).</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: multiplication facts (fluency), money (last term), fractions (last week), addition (last month).</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>2-digit subtract with one exchange: 57 − 28 = 29.</li><li>10 ones make 1 ten.</li><li>10 tens make 1 hundred.</li></ul>
<div class="dnm"><b>Gate:</b> if a student cannot exchange in a 2-digit subtraction, stop. Run 57 − 28 with counters before the 3-digit work.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>column method</b> = line up the digits and subtract each column</li><li><b>exchange</b> = swap 1 of a place for 10 of the place to its right</li><li><b>difference</b> = the answer when we subtract</li></ul>
<h4>Teacher words</h4><ul><li>“Which column do we start in?”</li><li>“Can I subtract these ones? Do I have enough?”</li><li>“1 ten becomes how many ones? Now cross out 1 ten.”</li></ul>
<h4>Routine</h4><p>Line up, start with the ones, ask “Can I subtract?”, exchange if not, cross out and write the new digit, subtract, read the difference.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>454 − 182 with counters: exchange 1 hundred for 10 tens.</li><li>829 − 145: exchange 1 hundred for 10 tens.</li><li>472 − 238: exchange 1 ten for 10 ones.</li></ol>
<h4>Watch for</h4><ul><li><b>Smaller from bigger (8 − 5 = 3 in the tens):</b> “Is 5 − 8 the same as 8 − 5? Exchange.”</li><li><b>Forgetting to cross out:</b> “You took 1 hundred. How many hundreds now?”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A asks “Can I subtract?” for each column, partner B writes; swap.</p>
<h4>Watch for</h4><ul><li><b>Exchanging when not needed:</b> “Do you have enough already? Then no exchange.”</li><li><b>Saad's 382:</b> “A hundred was exchanged. How many hundreds are left?”</li></ul>
<h4>If stuck</h4><p>Drop to a 2-digit version (57 − 28) with counters, then return.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Counters and a Th H T O chart on the tables. Plain calculations and the eggs problem have grid paper.</p>
<h4>Skip if overloaded</h4><p>Protect: can I subtract, exchange 1, lower the left place. Leave the eggs problem and the missing digit (★★★) until one exchange is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>361 − 255 = 106. Shows: exchanges in the ones.</li><li>1 hundred = 10 tens. Shows: the exchange keeps the value.</li></ul>
<h4>Show call</h4><p>Show Faisal's 467 − 148 = 321. “Do you agree? Explain.” (Faisal did 8 − 7; the right answer is 319.)</p>""",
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
    _gd(intro="In this problem we subtract with one exchange.", steps=["Ones: 7 − 8? Exchange 1 ten.", "17 − 8 = 9.", "Tens: 4 − 2 = 2.", "Write 29."], tools=[C(57, 28)],
        point="The same exchange as last year, in a 2-digit number.", ell="Frame: “I cannot subtract 8 from 7, so I exchange.”", tier2="Counters on a T O chart.",
        watch="31 (8 − 7). Response: “Bottom from top. Exchange.”", stuck="Gate: if this is not secure, practice it with counters first."),
    _gd(intro="In this problem 1 ten becomes ones.", steps=["1 ten is 10 ones.", "Write 10."], tools=[{"k": "pvchart", "cols": ["T", "O"], "digits": 10}],
        point="An exchange keeps the value: 1 ten and 10 ones are the same.", ell="Frame: “1 ten is 10 ones.”", tier2="A ten rod and 10 cubes side by side.",
        watch="Writing 1. Response: “Count the cubes in the rod.”"),
    _gd(intro="In this problem 1 hundred becomes tens.", steps=["1 hundred is 10 tens.", "Write 10."], tools=[{"k": "pvchart", "cols": ["H", "T", "O"], "digits": 100}],
        point="Ten of one place is 1 of the next place, both ways.", ell="Frame: “1 hundred is 10 tens.”", tier2="A hundred flat and 10 ten rods.",
        watch="Writing 100. Response: “How many tens, not how many ones.”"),
]): p["guide"] = g

for p, g in zip(L["ido"], [
    _gd(intro="In this problem we subtract 182 from 454 with counters.", steps=["Ones: 4 − 2 = 2.", "Tens: 5 − 8? Exchange 1 hundred for 10 tens.", "15 − 8 = 7.", "Hundreds: 3 − 1 = 2. Write 272."],
        tools=[C(454, 182), PVT(454)], point="1 hundred and 10 tens are worth the same, so the exchange gives us enough tens without changing 454.",
        say="“Can I subtract 8 tens from 5 tens?”", student="“I cannot subtract 8 from 5, so I exchange 1 hundred for 10 tens.”",
        ell="Point to each column as you say its name.", tier2="Students build 454 and do the swap.",
        watch="Writing 3 in the tens (8 − 5). Response: “Is 5 − 8 the same as 8 − 5?”"),
    _gd(intro="In this problem we subtract 145 from 829.", steps=["Ones: 9 − 5 = 4.", "Tens: 2 − 4? Exchange 1 hundred: 12 − 4 = 8.", "Hundreds: 7 − 1 = 6.", "Write 684."], tools=[C(829, 145)],
        point="The exchange comes from the place just to the left: a hundred for 10 tens.", say="“Can I subtract 4 tens from 2 tens?”",
        student="“I exchange 1 hundred for 10 tens.”", ell="Frame: “I cannot subtract ___ from ___, so I ___.”", tier2="Counters for the hundreds and tens.",
        watch="Hundreds 8 − 1 = 7 (did not cross out). Response: “You took 1 hundred. How many hundreds now?”"),
    _gd(intro="In this problem we subtract 238 from 472.", steps=["Ones: 2 − 8? Exchange 1 ten: 12 − 8 = 4.", "Tens: 6 − 3 = 3.", "Hundreds: 4 − 2 = 2.", "Write 234."], tools=[C(472, 238)],
        point="The exchange can be in any column; today there is only one.", say="“Did the value change?”", student="“No. 472 is still 472.”",
        ell="Frame: “I exchange 1 ten for 10 ones.”", tier2="Counters for the tens and ones.", watch="246 (8 − 2). Response: “Bottom from top. Exchange.”"),
]): p["guide"] = g

for p, g in zip(L["wedo"], [
    _gd(intro="In this problem we check if an exchange is needed.", steps=["Ask in every column: can I subtract?", "Yes, yes, yes.", "Circle no. Write 221."], tools=[C(346, 125)],
        point="Exchange only when the top digit is too small.", student="“I can subtract in every column, so I do not exchange.”",
        ell="Frame: “Can I subtract? Yes.”", tier2="Cover all but one column.", watch="Exchanging anyway. Response: “Do you have enough already?”"),
    _gd(intro="In this problem we subtract 264 from 583.", steps=["Ones: 3 − 4? Exchange: 13 − 4 = 9.", "Tens: 7 − 6 = 1.", "Hundreds: 5 − 2 = 3.", "Write 319."], tools=[C(583, 264)],
        point="After an exchange the tens digit is 1 less: 8 tens become 7.", student="“I exchange 1 ten for 10 ones.”",
        ell="Partners say the stem together.", tier2="Counters on the chart.", watch="329. Response: “You took 1 ten. Cross out the 8.”"),
    _gd(intro="In this problem we check Saad's answer.", steps=["Ones: 4 − 2 = 2.", "Tens: 6 − 8? Exchange 1 hundred.", "16 − 8 = 8. Hundreds: 2 left.", "282: circle False."], tools=[C(364, 82)],
        point="When a hundred is exchanged, the hundreds digit is 1 less.", student="“False. A hundred was exchanged, so the answer is 282.”",
        ell="Pre-teach “true” and “false” with a thumbs up and down.", tier2="Counters for 364: swap a hundred.",
        watch="Agreeing with Saad. Response: “How many hundreds are left after the exchange?”"),
    _gd(intro="In this problem a school spends money on books.", steps=["Take away: the money spent goes.", "Tens: 5 − 8? Exchange: 15 − 8 = 7.", "Hundreds: 3 − 2 = 1.", "QR 170 is left."], tools=[C(450, 280), {"k": "barmodel", "mode": "partwhole", "whole": 450, "parts": [280, "?"]}],
        point="Left after spending: the whole minus the part spent.", student="“QR 170 is left.”",
        ell="Pre-teach “spends” and “left” with play money.", tier2="Bar model: QR 450 split into 280 and ?.",
        watch="Adding. Response: “Does the school have more or less money now?”"),
]): p["guide"] = g

for p, g in zip(L["youdo"], [
    _gd(intro="In this problem we subtract 158 from 476.", tools=[C(476, 158)], point="One exchange in the ones.",
        steps="1. Ones: 6 − 8? Exchange 1 ten: 16 − 8 = 8. 2. Tens: 6 − 5 = 1. 3. Hundreds: 4 − 1 = 3. 4. 318.",
        tell="“Ask in every column: can I subtract?”", ell="Frame: “I cannot subtract 8 from 6, so I exchange.”", tier2="Counters on the chart.",
        watch="322 (8 − 6). Response: “Bottom from top. Exchange.”"),
    _gd(intro="In this problem we subtract 472 from 629.", tools=[C(629, 472)], point="One exchange in the tens.",
        steps="1. Ones: 9 − 2 = 7. 2. Tens: 2 − 7? Exchange 1 hundred: 12 − 7 = 5. 3. Hundreds: 5 − 4 = 1. 4. 157.",
        tell="“Cross out and write the new digit.”", ell="Frame: “I exchange 1 hundred for 10 tens.”", tier2="Counters for the hundreds and tens.",
        watch="257. Response: “You took 1 hundred. Cross out the 6.”"),
    _gd(intro="In this problem we subtract on grid paper.", tools=[C(835, 416)], point="Line up on the grid, one digit in each square.",
        steps="1. Write 835 and 416 in columns. 2. Ones: 5 − 6? Exchange: 15 − 6 = 9. 3. Tens: 2 − 1 = 1. 4. Hundreds: 8 − 4 = 4. 5. 419.",
        tell="“One digit in each square.”", ell="Frame: “I line up the ones.”", tier2="Write Th H T O above the grid columns.",
        watch="Digits not lined up. Response: “Ones under ones.”"),
    _gd(intro="In this problem we subtract a 2-digit number.", tools=[C(527, 62)], point="62 lines up from the ones: nothing to take from the hundreds.",
        steps="1. Line up 62 under the T O. 2. Ones: 7 − 2 = 5. 3. Tens: 2 − 6? Exchange 1 hundred: 12 − 6 = 6. 4. Hundreds: 5 − 1 = 4. 5. 465.",
        tell="“Ones under ones. The 6 is 6 tens.”", ell="Frame: “I put 6 in the tens because it is worth 60.”", tier2="Shade the hundreds column of 62.",
        watch="Lining up 62 from the left. Response: “What is the 6 worth?”"),
    _gd(intro="In this problem we find the right answer for Faisal.", tools=[C(467, 148)], point="Faisal did 8 − 7 in the ones; that is smaller from bigger.",
        steps="1. Ones: 7 − 8? Exchange: 17 − 8 = 9. 2. Tens: 5 − 4 = 1. 3. Hundreds: 4 − 1 = 3. 4. Circle 319.",
        tell="“Work it out first. Then circle.”", ell="Frame: “Faisal did ___. Faisal needed to exchange.”", tier2="Counters for 467.",
        watch="Circling 321. Response: “Is 7 − 8 the same as 8 − 7?”"),
    _gd(intro="In this problem we check if a subtraction is true.", tools=[C(436, 218)], point="Work it out, then compare.",
        steps="1. Ones: 6 − 8? Exchange: 16 − 8 = 8. 2. Tens: 2 − 1 = 1. 3. Hundreds: 4 − 2 = 2. 4. 218: True.",
        tell="“Work it out first. Then circle.”", ell="Pre-teach “true” and “false” with a thumbs up and down.", tier2="Column grid on the desk.",
        watch="Circling False because the answer matches a number. Response: “Work it out. Do you get 218?”"),
    _gd(intro="In this problem a farm sells eggs on 2 days.", tools=[C(852, 226), C(626, 315)],
        point="Two steps: take away Monday's eggs, then take away Tuesday's eggs from what is left.",
        steps="1. 852 − 226 = 626 (exchange in the ones). 2. 626 − 315. 3. Ones 6 − 5 = 1, tens 2 − 1 = 1, hundreds 6 − 3 = 3. 4. 311 eggs.",
        tell="“Use the grid paper. 2 steps: Monday, then Tuesday.”",
        ell="Pre-teach “sells” and “left”. Frame: “After Monday there are ___. After Tuesday there are ___.”", tier2="A bar: 852 with two parts taken away.",
        watch="Stopping at 626. Response: “What happened on Tuesday?”", reveals="A multi-step problem. Skip if overloaded."),
    _gd(intro="In this problem a digit is missing.", tools=[C(862, 318)], point="Work from the ones; the exchange is in the ones.",
        steps="1. Ones: 2 − 8? Exchange: 12 − 8 = 4. 2. Tens: 5 − 1 = 4. 3. Hundreds: ? − 3 = 5. 4. ? is 8.",
        tell="“Start with the ones.”", ell="Frame: “The missing digit is ___ because ___.”", tier2="Try digits with counters.",
        watch="Writing 2 (5 − 3). Response: “What take away 3 is 5?”", reveals="Reasons backward. Skip if overloaded."),
]): p["guide"] = g

for p, g in zip(L["exit"], [
    _gd(intro="In this problem we subtract a 3-digit number.", steps=["Line up 255 under 361.", "Ones: 1 − 5? Exchange: 11 − 5 = 6.", "Tens: 5 − 5 = 0. Hundreds: 3 − 2 = 1.", "Write 106."], tools=[C(361, 255)],
        point="One exchange in the ones.", ell="Read the task aloud once.", tier2="Chart on the desk; no adult prompting.",
        watch="114 (5 − 1). Note it for tomorrow.", reveals="Exchanges and records it."),
    _gd(intro="In this problem we exchange a hundred.", steps=["1 hundred is 10 tens.", "Write 10."], tools=[{"k": "pvchart", "cols": ["H", "T", "O"], "digits": 100}],
        point="The exchange keeps the value.", ell="Read the task aloud once.", tier2="No adult prompting.",
        watch="Writing 100 or 1. Note who for tomorrow.", reveals="Knows 1 hundred is 10 tens."),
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
    wadd(648, 275),
], sup={
    "prereq": [
        subcol(57, 28),
        S(["Count 10 cubes. Snap them into a ten rod.", "10 ones make 1 ten."], ["Draw 10 dots. Ring them: 1 ten.", "Write 10 ones = 1 ten."], "“10 ones make 1 ten.”", [PV(10, ["T", "O"])]),
        S(["Count 10 ten rods.", "Line them up: the same as 1 hundred flat."], ["Draw 10 tens in the chart.", "Ring them: 1 hundred."], "“10 tens make 1 hundred.”", [PV(100, ["H", "T", "O"])]),
    ],
    "ido": [subcol(454, 182), subcol(829, 145), subcol(472, 238)],
    "wedo": [
        subcol(346, 125),
        subcol(583, 264),
        S(["Build 364. Take away 82: 2 ones from 4 ones, 8 tens from 6 tens? Not enough: exchange 1 hundred.", "16 tens − 8 tens = 8 tens. 2 hundreds left: 282."],
          ["Write the column subtraction. Line up 82 under the tens and ones.", "Saad forgot the exchange: one hundred is gone."], "“Line up the ones. Exchange when you need to.”", [COL("-", 364, 82), PV(364)]),
        subcol(450, 280, "riyals"),
    ],
    "youdo": [
        subcol(476, 158), subcol(629, 472), subcol(835, 416), subcol(527, 62),
        subcol(467, 148),
        subcol(436, 218),
        S(["Build 852 eggs with counters. Take away 226 for Monday: 626.", "Take away 315 for Tuesday.", "Count what is left: 311 eggs."],
          ["Draw a bar of 852: Monday, Tuesday and what is left.", "Subtract Monday first, then Tuesday."], "“Take away Monday. Then take away Tuesday.”", [BAR([226, 315, "?"], whole=852), COL("-", 852, 226), COL("-", 626, 315)]),
        S(["Build 318 and 544. Push them together: 862.", "The hundreds of the top number must be 8."], ["Write the column subtraction. Work from the ones.", "Hundreds: ? − 3 = 5, so ? = 8."], "“Use addition to check subtraction.”", [COL("-", 862, 318), COL("+", 544, 318)]),
    ],
    "exit": [
        subcol(361, 255),
        S(["Count 10 ten rods.", "Line them up: the same as 1 hundred flat."], ["Draw 1 hundred on the chart.", "Exchange it: 10 tens."], "“1 hundred is 10 tens.”", [PV(100, ["H", "T", "O"])]),
    ],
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
        [{"k": "array", "rows": 9, "cols": 6, "showTotal": True}, {"k": "countingstick", "step": 6, "ask": [9]}, {"k": "multchart", "col": 6, "hit": [9, 6]}],
        [{"k": "coins", "bills": [1, 1], "coins": [50, 10], "grade": 3}, {"k": "numberline", "from": 0, "to": 260, "step": 10, "labels": "ends", "jumps": [[0, 100, "+100"], [100, 200, "+100"], [200, 250, "+50"], [250, 260, "+10"]], "label": "dh"}, {"k": "doublenumberline", "top": {"from": 0, "to": 3, "step": 1, "label": "QR"}, "bottom": {"from": 0, "to": 300, "step": 100, "label": "dh"}, "pairs": [["QR 2 and 60 dh", "?"]], "answers": [260]}],
        [{"k": "fractionbar", "den": 6, "shaded": 6}, {"k": "fractionstrips", "dens": [1, 6], "shade": {"6": 6}}, {"k": "numberline", "from": 0, "to": 1, "den": 6, "labels": "ends", "marks": [{"at": "6/6", "show": "?"}]}],
        [{"k": "base10", "a": 648, "b": 275, "op": "+", "cols": ["H", "T", "O"]}, {"k": "column", "op": "+", "a": 648, "b": 275, "mode": "steps"}, {"k": "pvchart", "digits": 923}],
    ],
    "prereq": [
        [{"k": "base10", "a": 57, "b": 28, "op": "-", "cols": ["T", "O"]}, {"k": "column", "a": 57, "b": 28, "op": "-"}, {"k": "pvchart", "digits": 57}],
        [{"k": "base10", "a": 10, "op": "show", "cols": ["T", "O"]}, {"k": "pvchart", "cols": ["T", "O"], "digits": 10}, {"k": "arrowcards", "n": 10, "split": True}],
        [{"k": "base10", "a": 100, "op": "show", "cols": ["H", "T", "O"]}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 100}, {"k": "arrowcards", "n": 100, "split": True}],
    ],
    "ido": [
        [{"k": "base10", "a": 454, "b": 182, "op": "-", "cols": ["H", "T", "O"]}, {"k": "column", "a": 454, "b": 182, "op": "-"}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 454}],
        [{"k": "base10", "a": 829, "b": 145, "op": "-", "cols": ["H", "T", "O"]}, {"k": "column", "a": 829, "b": 145, "op": "-"}, {"k": "pvchart", "digits": 829}],
        [{"k": "base10", "a": 472, "b": 238, "op": "-", "cols": ["H", "T", "O"]}, {"k": "column", "a": 472, "b": 238, "op": "-"}, {"k": "pvchart", "digits": 472}],
    ],
    "wedo": [
        [{"k": "base10", "a": 346, "b": 125, "op": "-", "cols": ["H", "T", "O"]}, {"k": "column", "a": 346, "b": 125, "op": "-"}, {"k": "pvchart", "digits": 346}],
        [{"k": "base10", "a": 583, "b": 264, "op": "-", "cols": ["H", "T", "O"]}, {"k": "column", "a": 583, "b": 264, "op": "-"}, {"k": "pvchart", "digits": 583}],
        [{"k": "base10", "a": 364, "b": 82, "op": "-", "cols": ["H", "T", "O"]}, {"k": "column", "a": 364, "b": 82, "op": "-"}, {"k": "pvchart", "digits": 364}],
        [{"k": "base10", "a": 450, "b": 280, "op": "-", "cols": ["H", "T", "O"]}, {"k": "column", "a": 450, "b": 280, "op": "-"}, {"k": "pvchart", "digits": 450}],
    ],
    "youdo": [
        [{"k": "base10", "a": 476, "b": 158, "op": "-", "cols": ["H", "T", "O"]}, {"k": "column", "a": 476, "b": 158, "op": "-"}, {"k": "pvchart", "digits": 476}],
        [{"k": "base10", "a": 629, "b": 472, "op": "-", "cols": ["H", "T", "O"]}, {"k": "column", "a": 629, "b": 472, "op": "-"}, {"k": "pvchart", "digits": 629}],
        [{"k": "base10", "a": 835, "b": 416, "op": "-", "cols": ["H", "T", "O"]}, {"k": "column", "a": 835, "b": 416, "op": "-"}, {"k": "pvchart", "digits": 835}],
        [{"k": "base10", "a": 527, "b": 62, "op": "-", "cols": ["H", "T", "O"]}, {"k": "column", "a": 527, "b": 62, "op": "-"}, {"k": "pvchart", "digits": 527}],
        [{"k": "base10", "a": 467, "b": 148, "op": "-", "cols": ["H", "T", "O"]}, {"k": "column", "a": 467, "b": 148, "op": "-"}, {"k": "pvchart", "digits": 467}],
        [{"k": "base10", "a": 436, "b": 218, "op": "-", "cols": ["H", "T", "O"]}, {"k": "column", "a": 436, "b": 218, "op": "-"}, {"k": "pvchart", "digits": 436}],
        [{"k": "barmodel", "mode": "partwhole", "parts": [226, 315, "?"], "whole": 852}, {"k": "barbuilder", "story": "A farm has 852 eggs. It sells 226 eggs on Monday. It sells 315 eggs on Tuesday. How many eggs are left?", "target": {"mode": "partwhole", "parts": [226, 315, "?"], "whole": 852}}, {"k": "column", "a": 852, "b": 226, "op": "-"}],
        [{"k": "base10", "a": 862, "b": 318, "op": "-", "cols": ["H", "T", "O"]}, {"k": "column", "a": 862, "b": 318, "op": "-"}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 862}],
    ],
    "exit": [
        [{"k": "base10", "a": 361, "b": 255, "op": "-", "cols": ["H", "T", "O"]}, {"k": "column", "a": 361, "b": 255, "op": "-"}, {"k": "pvchart", "digits": 361}],
        [{"k": "base10", "a": 100, "op": "show", "cols": ["H", "T", "O"]}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 100}, {"k": "arrowcards", "n": 100, "split": True}],
    ],
})
set_support_tools(L, {
    "warm": [
        ({"k": "array", "rows": 9, "cols": 6, "showTotal": True}, {"k": "array", "rows": 9, "cols": 6, "showTotal": True}),
        ({"k": "coins", "bills": [1, 1], "coins": [50, 10], "grade": 3}, {"k": "numberline", "from": 0, "to": 260, "step": 10, "labels": "ends", "jumps": [[0, 100, "+100"], [100, 200, "+100"], [200, 250, "+50"], [250, 260, "+10"]], "label": "dh"}),
        ({"k": "paperfold", "shape": "strip", "parts": 6, "shade": 6}, {"k": "fractionbar", "den": 6, "shaded": 6}),
        ({"k": "base10", "a": 648, "b": 275, "op": "+", "cols": ["H", "T", "O"]}, {"k": "pvchart", "digits": 923}),
    ],
    "prereq": [
        ({"k": "pvchart", "digits": 57}, {"k": "pvchart", "digits": 57}),
        ({"k": "base10", "a": 10, "op": "show", "cols": ["T", "O"]}, {"k": "pvchart", "cols": ["T", "O"], "digits": 10}),
        ({"k": "base10", "a": 100, "op": "show", "cols": ["H", "T", "O"]}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 100}),
    ],
    "ido": [
        ({"k": "pvchart", "cols": ["H", "T", "O"], "digits": 454}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 454}),
        ({"k": "pvchart", "digits": 829}, {"k": "pvchart", "digits": 829}),
        ({"k": "pvchart", "digits": 472}, {"k": "pvchart", "digits": 472}),
    ],
    "wedo": [
        ({"k": "pvchart", "digits": 346}, {"k": "pvchart", "digits": 346}),
        ({"k": "pvchart", "digits": 583}, {"k": "pvchart", "digits": 583}),
        ({"k": "column", "op": "-", "a": 364, "b": 82, "mode": "steps"}, {"k": "column", "a": 364, "b": 82, "op": "-"}),
        ({"k": "pvchart", "digits": 450}, {"k": "pvchart", "digits": 450}),
    ],
    "youdo": [
        ({"k": "pvchart", "digits": 476}, {"k": "pvchart", "digits": 476}),
        ({"k": "pvchart", "digits": 629}, {"k": "pvchart", "digits": 629}),
        ({"k": "pvchart", "digits": 835}, {"k": "pvchart", "digits": 835}),
        ({"k": "pvchart", "digits": 527}, {"k": "pvchart", "digits": 527}),
        ({"k": "pvchart", "digits": 467}, {"k": "pvchart", "digits": 467}),
        ({"k": "pvchart", "digits": 436}, {"k": "pvchart", "digits": 436}),
        ({"k": "barmodel", "mode": "partwhole", "parts": [226, 315, "?"], "whole": 852}, {"k": "barmodel", "mode": "partwhole", "parts": [226, 315, "?"], "whole": 852}),
        ({"k": "column", "op": "-", "a": 862, "b": 318, "mode": "steps"}, {"k": "column", "a": 862, "b": 318, "op": "-"}),
    ],
    "exit": [
        ({"k": "pvchart", "digits": 361}, {"k": "pvchart", "digits": 361}),
        ({"k": "base10", "a": 100, "op": "show", "cols": ["H", "T", "O"]}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 100}),
    ],
})
