"""G4 · Multi-step word problems: divide and interpret the remainder (custom CCSS lesson #40, 4.OA.A.3).
No White Rose step exists. Problems are written for SPED/ELL, some adapted from MW4K division word problems
(stamps per page, teams of workers), all redrawn: dots in equal groups with the remainder in orange, bar models,
and the four remainder decision cards (round up, drop it, it is the answer, share it)."""
import svg
from lessons import SBOX, lines, choices, yes_no, _gd
from defs._g4_fractions import eqm, says, col, row
from defs._g4_problems import S, DEC, bar_model, groups, decisions, decisions2, one_card, BLUE, LORANGE





ANS = lambda unit: f'<p class="frame" style="line-height:10mm">Answer: {SBOX} {unit}</p>'

L = dict(
    id="G4_Divide_and_interpret_the_remainder", warm_h=30, check_h=50,
    tools=["counters", "multchart", "grid", "numberline"],
    grade="Grade 4",
    title="Multi-step word problems: divide and interpret the remainder",
    ican="I can divide and decide what the remainder means in a word problem.",
    ccss="4.OA.A.3",
    wrm="Custom CCSS lesson · #40",
    warm_domains=["Place value", "Measure", "Money", "Subtract"],
    warm=[
        dict(low=dict(q=f'<p class="frame">100 less than 3,025 = {SBOX}</p>', a="2,925", slide="100 less than 3,025 = ___"),
             high=dict(q=f'<p class="frame">100,000 less than 1,000,000 = {SBOX}</p>', a="900,000", slide="100,000 less than 1,000,000 = ___")),
        dict(low=dict(q=f'A rectangle is 8 cm by 6 cm. Perimeter =<p class="big">{SBOX} cm</p>', a="28 cm", slide="A rectangle is 8 cm by 6 cm. Perimeter = ___ cm"),
             high=dict(q=f'A field is 45 m by 30 m. Perimeter =<p class="big">{SBOX} m</p>', a="150 m", slide="A field is 45 m by 30 m. Perimeter = ___ m")),
        dict(low=dict(q=f'QR 5 + QR 10 =<p class="big">QR {SBOX}</p>', a="QR 15", slide="QR 5 + QR 10 = ___"),
             high=dict(q=f'Is QR 1.10 more than QR 1?{yes_no()}', a="Yes: QR 1.10 is 10 dirhams more", slide="Is QR 1.10 more than QR 1?")),
        dict(low=dict(q=f'<p class="big">800 − 345 = {SBOX}</p>', a="455", slide="800 − 345 = ___"),
             high=dict(q=f'<p class="big">7,200 − 3,456 = {SBOX}</p>', a="3,744", slide="7,200 − 3,456 = ___")),
    ],
    prereq=[
        dict(q=f'Look at the groups.{groups(14, 4, r=9)}<p class="frame">14 ÷ 4 =</p><p class="frame">{SBOX}</p>', a="3 r 2",
             slide="14 ÷ 4 = ___"),
        dict(q=f'<p class="frame">29 ÷ 6 = {SBOX}</p>', a="4 r 5", slide="29 ÷ 6 = ___"),
        dict(q=f'1 pizza is shared by 4 people. What does each get?<p class="frame">{SBOX}</p>', a="1/4",
             slide="1 pizza shared equally by 4 people. Each person gets ___"),
    ],
    intro=dict(
        vocab=[("remainder", "the amount left over"), ("interpret", "decide what it means"),
               ("needed", "everyone must fit: add 1 more")],
        svg=col(groups(26, 4, r=11), decisions(pick="up", write=False), gap=14),
        rule="Divide. Then read the question again. Choose what the remainder means: round up, drop it, the answer, or share it.",
        stem="The remainder is ___, so the answer is ___ because ___.",
    ),
    ido=[
        dict(wide=True, prompt="26 children go to the zoo. Each car takes 4 children. How many cars are needed?",
             svg=row(groups(26, 4, r=11), one_card("up"), gap=40),
             work=S("26 ÷ 4 = □") + ANS("cars"), a="26 ÷ 4 = 6 r 2. Round up: 7 cars.",
             notes="DO: Ring the groups of 4: 6 full cars. Point to the 2 orange children: 'Can they stay at home? No. They need a car too.' SAY: 'The remainder is 2, so the answer is 7 cars, because everyone must go.' Point to the Round up card: 'Needed means add 1 more.'"),
        dict(prompt="Muffins are packed in boxes of 6. There are 32 muffins. How many full boxes are there?",
             svg=col(groups(32, 6, r=9), one_card("drop"), gap=10),
             work=S("32 ÷ 6 = □") + ANS("full boxes"), a="32 ÷ 6 = 5 r 2. Drop it: 5 full boxes.",
             notes="THINK ALOUD: '32 ÷ 6 = 5 r 2. The question says FULL boxes. The 2 muffins do not fill a box.' Cross out the remainder: 'Drop it. 5 full boxes.' Underline the word full."),
        dict(prompt="30 stickers are shared equally by 4 friends. How many stickers are left over?",
             svg=col(groups(30, 4, r=9, max_row=4), one_card("ans"), gap=10),
             work=S("30 ÷ 4 = □") + ANS("stickers left"), a="30 ÷ 4 = 7 r 2. The remainder is the answer: 2 stickers.",
             notes="SAY: 'Each friend gets 7, and 2 are left.' Underline 'left over': 'The question asks for the remainder. It is the answer: 2.' Contrast: 'If it asked how many each, the answer would be 7.'"),
    ],
    wedo=[
        dict(prompt="5 pizzas are shared equally by 2 people. How much pizza does each person get?",
             svg=row(svg._svg(280, 110, ''.join(
                 f'<circle cx="{50 + i*50}" cy="55" r="22" fill="#F6B73C" stroke="#222" stroke-width="2.5"/>'
                 + (f'<line x1="{50 + i*50}" y1="33" x2="{50 + i*50}" y2="77" stroke="#222" stroke-width="2.5"/>' if i == 4 else '')
                 for i in range(5))), one_card("share"), gap=24),
             work=S("5 ÷ 2 = □") + f'<p class="frame">Each gets {SBOX} pizzas</p>', a="5 ÷ 2 = 2 r 1. Share the last pizza: 2 1/2 pizzas each.",
             notes="ASK: 'Can we cut a pizza?' Yes. 'Each person gets 2 whole pizzas. The last pizza is cut in half.' Partners say: 'The remainder is 1, so we share it. Each gets 2 and a half.'"),
        dict(wide=True, prompt="A bus holds 40 people. 130 people go on a trip. How many buses are needed?",
             svg=bar_model(["40", "40", "40", "10"], "130", None, fills=[BLUE, BLUE, BLUE, LORANGE]),
             work=S("130 ÷ 40 = □") + f'{DEC}' + ANS("buses"), a="130 ÷ 40 = 3 r 10. Round up: 4 buses.",
             notes="ASK: 'Who sits in the orange part?' 10 people. 'Can they stay behind?' Partners choose a card, then say the stem. 4 buses."),
        dict(prompt="Saad has 3 packs of 15 cards. Saad puts 6 cards on each page. How many pages can Saad fill?",
             svg=bar_model(["15", "15", "15"], "c = ?", "3 packs"),
             work=S("3 × 15 = c,  c = □", "c ÷ 6 = □") + DEC + ANS("full pages"), a="c = 45. 45 ÷ 6 = 7 r 3. Drop it: 7 full pages.",
             notes="SAY: 'Two steps. First the cards: 3 × 15 = c. c is the unknown.' c = 45. 'Then the pages: 45 ÷ 6 = 7 r 3.' ASK: 'Fill means full pages. Drop it or round up?' Drop it: 7."),
        dict(prompt="4 classes of 23 children have lunch. A table seats 6. How many tables are needed?",
             svg=bar_model(["23", "23", "23", "23"], "n = ?", "4 classes"),
             work=S("4 × 23 = n,  n = □", "n ÷ 6 = □") + DEC + ANS("tables"), a="n = 92. 92 ÷ 6 = 15 r 2. Round up: 16 tables.",
             notes="Cold call: step 1 (4 × 23 = 92), step 2 (92 ÷ 6 = 15 r 2). 'Is it reasonable? 90 ÷ 6 = 15, so about 15 or 16.' Needed: round up, 16 tables."),
    ],
    youdo=[
        dict(stars=1, prompt="22 eggs. A box holds 6. How many full boxes?",
             svg=groups(22, 6, r=9), work=S("22 ÷ 6 = □") + DEC + ANS("full boxes"), a="22 ÷ 6 = 3 r 4. Drop it: 3 full boxes."),
        dict(stars=1, prompt="17 children. A tent sleeps 3. How many tents are needed?",
             svg=groups(17, 3, r=9), work=S("17 ÷ 3 = □") + DEC + ANS("tents"), a="17 ÷ 3 = 5 r 2. Round up: 6 tents."),
        dict(stars=1, prompt="4 children share 25 pencils. How many are left over?",
             svg=groups(25, 4, r=9), work=S("25 ÷ 4 = □") + DEC + ANS("left over"), a="25 ÷ 4 = 6 r 1. The remainder is the answer: 1 pencil."),
        dict(stars=2, prompt="2 children share 7 cakes. How much cake each?",
             svg=svg._svg(370, 70, ''.join(
                 f'<circle cx="{34 + i*50}" cy="35" r="22" fill="#F6B73C" stroke="#222" stroke-width="2.5"/>' for i in range(7))),
             work=S("7 ÷ 2 = □") + DEC + f'<p class="frame">Each gets {SBOX} cakes</p>', a="7 ÷ 2 = 3 r 1. Share it: 3 1/2 cakes each."),
        dict(stars=2, prompt="A boat takes 8. 60 people ride. How many trips are needed?",
             svg=bar_model(["8", "8", "8", "…", "8", "?"], "60", None, fills=[BLUE] * 5 + [LORANGE]),
             work=S("60 ÷ 8 = □") + DEC + ANS("trips"), a="60 ÷ 8 = 7 r 4. Round up: 8 trips."),
        dict(stars=2, prompt="5 packs of 10 beads. 8 beads per bracelet. How many bracelets?",
             svg=bar_model(["10", "10", "10", "10", "10"], "b = ?", "5 packs"),
             work=S("5 × 10 = b,  b = □", "b ÷ 8 = □") + ANS("bracelets"), a="b = 50. 50 ÷ 8 = 6 r 2. Drop it: 6 bracelets."),
        dict(stars=3, prompt="38 people, 5 per van. Asma: “7 r 3, so 7 vans.” Right?",
             work=yes_no() + lines(2), a="No. 7 vans carry 35 people, so 3 people are left. Round up: 8 vans."),
        dict(stars=3, prompt="3 classes of 25. A bus holds 30. Buses needed? Empty seats?",
             work=S("3 × 25 = n,  n = □", "n ÷ 30 = □", "Buses: □", "Empty seats: □"), a="75 ÷ 30 = 2 r 15. Round up: 3 buses. 90 − 75 = 15 empty seats."),
    ],
    exit=[
        dict(wide=True, prompt="51 people come to a party. A table seats 6. How many tables are needed?",
             work=S("51 ÷ 6 = □") + ANS("tables"), a="51 ÷ 6 = 8 r 3. Round up: 9 tables."),
        dict(wide=True, prompt="There are 4 packs of 12 cookies. 5 cookies go on each plate. How many full plates?",
             work=S("4 × 12 = n,  n = □", "n ÷ 5 = □") + ANS("full plates"), a="48 ÷ 5 = 9 r 3. Drop it: 9 full plates."),
    ],
)

# ---------- Awsaj custom guide (Guide D format), 4.OA.A.3 ----------
L["guide_src"] = "Awsaj custom guide (Guide D format) · 4.OA.A.3"
L["guide_url"] = ""
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>Divide, then read the question again to decide what the remainder means: round up, drop it, the answer, or share it. “The remainder is ___, so the answer is ___ because ___.”</p>
<div class="dnm"><b>Do not miss:</b> the same division can give different answers. 26 ÷ 4 = 6 r 2: 7 cars are needed, but only 6 cars are full, and 2 children are left over.</div>
<h4>Key model</h4><p>Dots in equal groups (remainder in orange), then the four decision cards. Bar models for bigger numbers and for step 1 of 2-step problems (a letter stands for the unknown).</p>
<h4>Avoid</h4><p>Do not accept “6 r 2” as an answer to a story. Do not teach key words alone: read the whole question.</p>
<h4>EE access (M.EE.4.OA.3)</h4><p>Solve one-step real-world problems with manipulatives. Tier 2: act out with counters, one-step problems only, numbers within 50.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>Students do one side: ★ Try this or ★★ Challenge. 4 minutes. Rotate: place value, measure, money, subtract.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Read a remainder from groups: 14 ÷ 4 = 3 r 2.</li><li>Divide with a remainder: 29 ÷ 6 = 4 r 5.</li><li>A share as a fraction: 1 pizza by 4 = 1/4 each.</li></ul>
<div class="dnm"><b>Gate:</b> if students cannot find a remainder, stay concrete: counters into cups of 4, count the cups, count what is left. Only then add stories.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>remainder</b> = the amount left over</li><li><b>interpret</b> = decide what it means</li><li><b>needed</b> = everyone or everything must fit</li></ul>
<h4>The four decisions</h4><ul><li><b>Round up:</b> everyone must fit (cars, tents, tables, buses needed).</li><li><b>Drop it:</b> only full groups count (full boxes, full pages).</li><li><b>The answer:</b> the question asks how many are left.</li><li><b>Share it:</b> the thing can be cut (pizza, cake): write a fraction.</li></ul>
<h4>Routine</h4><p>Read it, act it or draw it, divide, read the question again, pick a card, answer in a sentence.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Cars: 26 ÷ 4 = 6 r 2, round up to 7.</li><li>Full boxes: 32 ÷ 6 = 5 r 2, drop it: 5.</li><li>Left over: 30 ÷ 4 = 7 r 2, the answer is 2.</li></ol>
<h4>Watch for</h4><ul><li><b>Writes 6 r 2 cars:</b> “Can 2 children ride in r 2 of a car?”</li><li><b>Always rounds up:</b> “Does the question say full?”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A divides, partner B reads the question again and picks a card. Together say the stem.</p>
<h4>Watch for</h4><ul><li><b>Shares things that cannot be cut:</b> “Can we cut a person?” Only share pizza, cake, ribbon.</li><li><b>Skips step 1 in a 2-step problem:</b> “What is c? Find it first.”</li><li><b>Unreasonable answer:</b> estimate: 90 ÷ 6 = 15, so 16 tables is sensible.</li></ul>
<h4>If stuck</h4><p>Forced choice: “Round up or drop it?” Then act it out with counters.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Counters and cups on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: divide, pick a card, answer in a sentence. Leave the 2-step and ★★★ problems until single-step choosing is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>51 people, 6 per table: 8 r 3, round up to 9 tables. Shows: rounds up when everyone must fit.</li><li>4 packs of 12 cookies, 5 per plate: 48 ÷ 5 = 9 r 3, 9 full plates. Shows: 2 steps, and drops the remainder for full groups.</li></ul>
<h4>Show call</h4><p>Show a sample answer: “52 people, 8 in each boat: 52 ÷ 8 = 6 r 4, so 6 boats.” Ask: “Where do the last 4 people go?” (7 boats.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (one side) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stem</h4><p>“The remainder is ___, so the answer is ___ because ___.”</p><h4>Support</h4><p>Counters and cups, a times table square, the four decision cards on the table.</p>""",
}
L["warm_guide"] = _gd(point="Warm-up is review, not new learning. Students choose one side.",
                      tier2="Read the ★ questions aloud. Have a place value chart ready.")
for p, g in zip(L["prereq"], [
    _gd(point="Read a remainder from equal groups.", say="“How many full groups? How many left?”",
        ell="Point to “groups” and “left”. Frame: “There are 3 groups of 4 and 2 left.”",
        tier2="Counters into cups of 4.",
        watch="Writing 4 r 2 (the group size as the answer). “How many rings did you count?”",
        stuck="Gate: if this fails, stay concrete with counters and cups before any story."),
    _gd(point="Divide with a remainder.", say="“How many 6s in 29? What is left?”",
        ell="Read it aloud: “29 divided by 6 is 4 remainder 5.” Students echo.",
        tier2="Skip count in 6s on fingers: 6, 12, 18, 24, then 5 more.", watch="A remainder bigger than 6. “Could you make another group of 6?”"),
    _gd(point="A shared whole is a fraction.", say="“1 pizza, 4 people. What does each get?”",
        ell="Teach “share equally” with a paper circle folded in 4. Frame: “Each person gets 1 quarter.”",
        tier2="Cut a paper circle into 4 and hand one piece to each of 4 students.",
        watch="Writing 4 or 1/1. “Each person gets 1 of the 4 equal pieces.”"),
]): p["guide"] = g
L["learn_guide"] = _gd(point="Divide, then read the question again. The remainder can mean: round up, drop it, the answer, or share it.",
                       ell="Pre-teach 3 words only: remainder, interpret, needed. Act each card with counters; students say the card name.",
                       student="“The remainder is ___, so the answer is ___ because ___.” Rehearse: choral, partner, on your own.",
                       tier2="EE M.EE.4.OA.3: act out one-step stories with counters and cups first, numbers within 50. Keep the four cards on the desk.")
for p, g in zip(L["ido"], [
    _gd(point="Round up: everyone must fit. 26 ÷ 4 = 6 r 2, so 7 cars.", say="“Can the 2 children stay at home?”", student="“The remainder is 2, so the answer is 7 cars because everyone must go.”",
        ell="Underline “needed” and point to the Round up card. Gesture: thumb up for “add 1 more”.",
        tier2="Act it out: 26 counters, cups of 4.", watch="Answering 6 r 2 cars, or 6 cars. “Can 2 children stay at home?”"),
    _gd(point="Drop it: only full groups. 32 ÷ 6 = 5 r 2, so 5 full boxes.", say="“Does the question say full?”",
        ell="Underline FULL; gesture a full box. Frame: “The remainder is 2, so the answer is 5 because the box is not full.”",
        tier2="Show 2 muffins in a box of 6 spaces: “Is this box full?”",
        watch="Rounding up to 6 boxes. “Is the 6th box full?”"),
    _gd(point="The remainder is the answer: 2 left over.", say="“What does the question ask for: each, or left over?”", student="“The remainder is 2, so the answer is 2 stickers.”",
        ell="Underline “left over” and point to the orange dots. Students say: “Left over means the remainder.”",
        tier2="Forced choice: “Does it ask how many each, or how many left?”",
        watch="Answering 7. “Read the question again. Each, or left over?”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="Share it: a pizza can be cut. 5 ÷ 2 = 2 1/2 each.", say="“Can we cut the last pizza?”",
        ell="Fold a paper circle in half. Partners say: “The remainder is 1, so we share it. Each gets 2 and a half.”",
        tier2="5 paper circles: deal them to 2 students, then cut the last one in half.",
        watch="Answering 2 r 1 pizzas. “Can we cut the last pizza? Then share it.”"),
    _gd(point="Round up with bigger numbers: 130 ÷ 40 = 3 r 10, so 4 buses.", say="“Who sits in the orange part?”",
        ell="Point to “bus holds” = fits. Partners choose a card, then say the stem.",
        tier2="Count in 40s: 40, 80, 120.", watch="Answering 3 buses. “Can 10 people stay behind?”"),
    _gd(point="2 steps with a letter: 3 × 15 = c, then c ÷ 6. Drop it: 7 pages.", say="“What is c? Find it first.”", student="“First I found c, then I divided.”",
        ell="Teach “fill” = make full. Point to “first” and “then” on the board.",
        tier2="Cover step 2 with a card until c = 45 is written.",
        watch="Dividing 15 ÷ 6 (skipping step 1). “How many cards altogether first?”"),
    _gd(point="2 steps, round up, check it is reasonable: 16 tables.", say="“Is 16 sensible? 90 ÷ 6 = 15.”",
        ell="Teach “reasonable” = makes sense. Frame: “16 is reasonable because 90 ÷ 6 = 15.”",
        tier2="Use counters for tens: 9 tens and 2 ones, or a times table square for 6s.",
        watch="Answering 15 tables. “2 children have no seat. Round up.”",
        reveals="Assesses reasonableness with an estimate.", stuck="Forced choice: “15 or 16 tables?”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="Full boxes: drop it. 3 boxes.",
        steps="1. Divide: 22 ÷ 6 = 3 r 4. 2. Read the question again: “full boxes”. 3. Drop it card. 4. Answer: 3 full boxes.",
        tell="“Look for the word full. A box with 4 eggs is not full.”",
        ell="Underline “full”. Frame: “The remainder is 4, so the answer is 3 because ___.”",
        tier2="Count the full rings.", watch="Answering 4 boxes (rounding up). “Is the 4th box full?”"),
    _gd(point="Tents needed: round up. 6 tents.",
        steps="1. Divide: 17 ÷ 3 = 5 r 2. 2. Read again: “needed”. 3. Round up card. 4. Answer: 6 tents.",
        tell="“Needed means everyone must fit. Look out for children with no tent.”",
        ell="Point to “needed”. Frame: “The remainder is 2, so the answer is 6 because everyone needs a tent.”",
        tier2="Use 17 counters and cups of 3.",
        watch="Answering 5 tents (2 children without a tent). “Where do the 2 children sleep?”"),
    _gd(point="Left over: the remainder is the answer. 1 pencil.",
        steps="1. Divide: 25 ÷ 4 = 6 r 1. 2. Read again: “left over”. 3. The remainder is the answer. 4. Answer: 1 pencil.",
        tell="“Read the question again. It asks what is left, not how many each.”",
        ell="Underline “left over”. Frame: “The remainder is 1, so the answer is 1.”",
        tier2="Forced choice: “Each, or left over?” before they divide.",
        watch="Answering 6. “Is 6 each or left over?”"),
    _gd(point="★★ Share it: 3 1/2 cakes each.",
        steps="1. Divide: 7 ÷ 2 = 3 r 1. 2. Can we cut a cake? Yes. 3. Share it card: cut the 1 into halves. 4. Answer: 3 1/2 cakes each.",
        tell="“Cakes can be cut. Share the last one.”",
        ell="“Half” = 1 of 2 equal parts. Frame: “Each gets 3 and a half cakes.”",
        tier2="Draw a line through the last cake to cut it in half.",
        watch="Writing 3 r 1 cakes. “Can we cut the last cake?”"),
    _gd(point="★★ Trips needed: round up. 8 trips.",
        steps="1. Divide: 60 ÷ 8 = 7 r 4. 2. Read again: “needed”. 3. Round up. 4. Answer: 8 trips.",
        tell="“Everyone must ride. Look at the orange part of the bar.”",
        ell="Teach “trip” = one ride on the boat. Frame: “The remainder is 4, so the answer is 8 trips.”",
        tier2="Times table square: find 56 in the 8 column, then 4 more.",
        watch="Answering 7 trips (4 people never ride). “Do the 4 people get a ride?”"),
    _gd(point="★★ 2 steps: b = 50, then 50 ÷ 8: drop it, 6 bracelets.",
        steps="1. Find b: 5 × 10 = 50. 2. Divide: 50 ÷ 8 = 6 r 2. 3. Can 2 beads make a bracelet? No: drop it. 4. Answer: 6 bracelets.",
        tell="“Find the beads first. Then divide. A bracelet needs 8 beads.”",
        ell="Point to “first” and “then”. Frame: “First I found b. Then I divided.”",
        tier2="Cover step 2 until b = 50 is written. Times table square for 8s.",
        watch="Rounding up to 7 (a bracelet needs 8 beads). “Can you make a bracelet with 2 beads?”"),
    _gd(point="★★★ Asma forgot the 3 people left over: 8 vans.", student="“Asma is wrong. 3 people are left, so we need 8 vans.”",
        steps="1. Check: 38 ÷ 5 = 7 r 3. 2. 7 vans carry 35 people. 3. 3 people are left. 4. Circle No and write: “Round up to 8 vans.”",
        tell="“Asma's division is right. Is the answer right? Who is left?”",
        ell="Frame: “Asma is wrong because ___.” Partners say it before writing.",
        tier2="Draw 7 vans with 5 dots each, then the 3 left over.",
        watch="Agreeing because 7 r 3 is correct. “Where do the 3 people go?”",
        reveals="Interprets the remainder in context. Skip if overloaded."),
    _gd(point="★★★ 2 steps, round up, then find the empty seats: 3 buses, 15 seats.",
        steps="1. All the children: 3 × 25 = 75. 2. Divide: 75 ÷ 30 = 2 r 15. 3. Round up: 3 buses. 4. Seats: 3 × 30 = 90, 90 − 75 = 15 empty.",
        tell="“Two questions. Answer buses first, then use it for the empty seats.”",
        ell="Teach “empty seats” = seats with no one. Frame: “There are ___ buses and ___ empty seats.”",
        tier2="Do the buses question only; use a bar of 3 buses of 30.",
        watch="Saying 15 empty seats in 2 buses, or 3 buses and 0 seats. “How many seats in 3 buses?”",
        stuck="Draw 3 buses of 30.", reveals="Uses the answer again. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="51 ÷ 6 = 8 r 3: round up, 9 tables.", reveals="Rounds up when everyone must fit.",
        ell="Read the question aloud. Point to “needed”.",
        tier2="Counters and a times table square allowed. No other help: this is the check.",
        watch="Answering 8 or 8 r 3 tables. Note it for tomorrow; no help during the exit."),
    _gd(point="4 × 12 = 48, 48 ÷ 5 = 9 r 3: drop it, 9 full plates.", reveals="Plans 2 steps and drops the remainder for full groups. Students who write 10 need the cards again tomorrow.",
        ell="Read the question aloud. Point to “full”.",
        tier2="Read aloud and allow the times table square. Accept the steps written on the frame.",
        watch="Writing 10 plates or 12 ÷ 5 (skipping step 1). Note it: re-teach with the cards."),
]): p["guide"] = g

# ---------- Upgrade (year batch yb05, 24 Nov rules): 4 spaced warm-up boxes, student lines, fitted landscape boxes.
from lessons import BOX
from defs._yb05 import intros, fit_boxes, warm_guide
L["warm4"] = [
    dict(q='<p class="big">56 ÷ 7 =</p>', a="8", slide="56 ÷ 7 = ___", strand="Divide", when="fluency", calc=True),
    dict(q=f'Is 7 a factor of 42?{yes_no()}', a="Yes: 7 × 6 = 42", slide="Is 7 a factor of 42?", strand="Factors", when="last month", calc=False),
    dict(q=f'Write the number.<p>3 thousands, 4 hundreds,<br>0 tens, 5 ones</p><p class="frame">{BOX}</p>', a="3,405",
         slide="Write the number: 3 thousands, 4 hundreds, 0 tens, 5 ones.", strand="Place value", when="last term", calc=False),
    dict(q='<p class="big">47 + 38 = 50 + □</p>', a="35", slide="47 + 38 = 50 + ___", strand="Missing numbers", when="last week", calc=True),
]
L["student_intro"] = "In this lesson we will divide in word problems. We will decide what the remainder means."
warm_guide(L, ["divide", "factors", "place value", "missing numbers"])
intros(L,
    learn="In this part we learn 3 words: remainder, interpret and needed.",
    prereq=["In this problem we find a remainder from groups.", "In this problem we divide with a remainder.",
            "In this problem we share 1 pizza equally."],
    ido=["In this problem we find how many cars are needed.", "In this problem we find how many full boxes.",
         "In this problem we find how many stickers are left over."],
    wedo=["In this problem we share pizzas equally.", "In this problem we find how many buses are needed.",
          "In this problem we find how many pages Saad can fill.", "In this problem we find how many tables are needed."],
    youdo=["In this problem we find how many full boxes.", "In this problem we find how many tents are needed.",
           "In this problem we find how many pencils are left over.", "In this problem we share cakes equally.",
           "In this problem we find how many trips are needed.", "In this problem we find how many bracelets.",
           "In this problem we check what Asma says.", "In this problem we find buses and empty seats."],
    exit=["In this problem we find how many tables are needed.", "In this problem we find how many full plates."])
fit_boxes(L, minw=34)
from defs._yb05 import DEC2
for _k in ("wedo", "youdo"):
    for _p in L[_k]:
        _p["work"] = _p["work"].replace(DEC, DEC2)


# ---- 26 Nov additions (qw7): tools pre-loaded with each problem's numbers, support card on every problem, warm-up guides
def EG(total, each, item):
    return {"k": "equalgroups", "groups": total // each, "each": each, "total": total, "remainder": total % each, "item": item}


def DV(a, b):
    return {"k": "column", "op": "÷", "a": a, "b": b, "layout": "short"}


def GB(total, each, unit):
    return {"k": "barmodel", "mode": "group", "total": total, "each": each, "groups": "?", "unit": unit, "answer": f"{total // each} r {total % each}"}


def _sup(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _rem(total, each, item, cup, decide, say):
    """support card: act it out with counters in cups, then draw the groups and decide about the remainder."""
    q, r = divmod(total, each)
    return _sup([f"Count out {total} counters for the {item}.", f"Put {each} in each {cup} until you cannot fill another: {q} {cup}s, {r} left.", decide],
                [f"Draw {q} rings of {each} dots and {r} orange dots left.", f"Write {total} ÷ {each} = {q} r {r}.", "Read the question again. Pick a card."],
                say, [EG(total, each, item)])


TOOLS = {
    "prereq": [[EG(14, 4, "dots")], [EG(29, 6, "counters"), {"k": "multchart", "col": 6}], [{"k": "fractionbar", "den": 4, "shaded": 1}]],
    "ido": [[EG(26, 4, "children"), GB(26, 4, "children")], [EG(32, 6, "muffins")], [EG(30, 4, "stickers")]],
    "wedo": [[{"k": "mixedfrac", "whole": 2, "num": 1, "den": 2, "shape": "circle"}, EG(5, 2, "pizzas")], [GB(130, 40, "people"), DV(130, 40)],
             [{"k": "barmodel", "mode": "equal", "groups": 3, "each": 15, "total": "?", "unit": "cards", "answer": 45}, EG(45, 6, "cards")],
             [{"k": "barmodel", "mode": "equal", "groups": 4, "each": 23, "total": "?", "unit": "children", "answer": 92}, DV(92, 6)]],
    "youdo": [[EG(22, 6, "eggs")], [EG(17, 3, "children")], [EG(25, 4, "pencils")], [{"k": "mixedfrac", "whole": 3, "num": 1, "den": 2, "shape": "circle"}, EG(7, 2, "cakes")],
              [GB(60, 8, "people"), {"k": "multchart", "col": 8}], [{"k": "barmodel", "mode": "equal", "groups": 5, "each": 10, "total": "?", "unit": "beads", "answer": 50}, EG(50, 8, "beads")],
              [EG(38, 5, "people")], [{"k": "barmodel", "mode": "equal", "groups": 3, "each": 25, "total": "?", "unit": "children", "answer": 75}, GB(75, 30, "children")]],
    "exit": [[EG(51, 6, "people"), DV(51, 6)], [{"k": "barmodel", "mode": "equal", "groups": 4, "each": 12, "total": "?", "unit": "cookies", "answer": 48}, EG(48, 5, "cookies")]],
}
SUP = {
    "prereq": [
        _rem(14, 4, "dots", "cup", "Count the full cups: 3. Count the counters left: 2.", "“3 groups of 4 and 2 left: 3 r 2.”"),
        _rem(29, 6, "problem", "cup", "5 left is fewer than 6, so no more groups.", "“The remainder is always less than the group size.”"),
        _sup(["Fold a paper circle into 4 equal parts. Cut them.", "Give 1 part to each of 4 people."], ["Draw a circle cut into 4 equal parts. Shade 1."],
             "“1 whole shared by 4: each gets 1 quarter.”", TOOLS["prereq"][2]),
    ],
    "ido": [
        _rem(26, 4, "children", "car", "2 children have no car. Get 1 more car: 7 cars.", "“Everyone must go, so we round up.”"),
        _rem(32, 6, "muffins", "box", "The 2 muffins do not fill a box. Count only full boxes: 5.", "“Full boxes only, so we drop the remainder.”"),
        _rem(30, 4, "stickers", "friend's pile", "Each friend has 7. Count the stickers left: 2.", "“The question asks what is left. The remainder is the answer.”"),
    ],
    "wedo": [
        _sup(["Give 5 paper circles to 2 students, one at a time: 2 each, 1 left.", "Cut the last circle in half. Each gets 2 and a half."],
             ["Draw 5 pizzas. Ring 2 for each person.", "Draw a line through the last pizza: 1 half each."], "“A pizza can be cut, so we share the remainder.”", TOOLS["wedo"][0]),
        _sup(["Use 13 tens rods for 130 people.", "Make buses of 4 rods (40): 3 buses, 1 rod (10 people) left.", "10 people need 1 more bus: 4."],
             ["Bar: 40, 40, 40 and 10 in orange.", "Count the parts: 4 buses."], "“Everyone must go on the trip, so we round up.”", TOOLS["wedo"][1]),
        _sup(["Make 3 piles of 15 counters: 45 cards.", "Put 6 on each page: 7 pages, 3 left.", "3 cards do not fill a page: 7."],
             ["Bar: 15, 15, 15 = 45.", "Then 45 in groups of 6: 7 groups, 3 left."], "“First find all the cards. Then divide. Full pages only.”", TOOLS["wedo"][2]),
        _sup(["Use base 10: 4 groups of 23 = 9 tens, 2 ones = 92.", "Put 6 children at each table: 15 tables, 2 left.", "2 children need a table: 16."],
             ["Bar: 23, 23, 23, 23 = 92.", "92 ÷ 6: 90 ÷ 6 = 15, and 2 more children."], "“Everyone needs a seat, so we round up. 16 is close to 15: reasonable.”", TOOLS["wedo"][3]),
    ],
    "youdo": [
        _rem(22, 6, "eggs", "box", "4 eggs do not fill a box. Full boxes: 3.", "“Full boxes only: drop the remainder.”"),
        _rem(17, 3, "children", "tent", "2 children have no tent. Get 1 more: 6 tents.", "“Everyone needs a tent: round up.”"),
        _rem(25, 4, "pencils", "child's pile", "Each child has 6. Count the pencils left: 1.", "“Left over: the remainder is the answer.”"),
        _sup(["Give 7 paper circles to 2 students: 3 each, 1 left.", "Cut the last one in half: 3 and a half each."], ["Draw 7 cakes. Ring 3 for each child.", "Cut the last cake in half."],
             "“Cake can be cut: share the remainder.”", TOOLS["youdo"][3]),
        _sup(["Put 8 counters in each boat (cup) until 60 are used: 7 boats, 4 left.", "4 people still need a ride: 1 more trip. 8."], ["Bar of 60 in 8s: 7 parts and 4 in orange."],
             "“Everyone must ride: round up.”", TOOLS["youdo"][4]),
        _sup(["Make 5 packs of 10 beads (5 tens rods): 50.", "Make bracelets of 8: 6 bracelets, 2 beads left.", "2 beads cannot make a bracelet."],
             ["Bar: 10, 10, 10, 10, 10 = 50.", "50 ÷ 8 = 6 r 2."], "“A bracelet needs 8 beads. Drop the 2.”", TOOLS["youdo"][5]),
        _rem(38, 5, "people", "van", "3 people have no van. Asma forgot them: 8 vans.", "“Is everyone in a van? Then round up.”"),
        _sup(["Use base 10: 3 groups of 25 = 75 children.", "Fill buses of 30: 2 full, 15 left: 3 buses.", "3 buses have 90 seats: 90 − 75 = 15 empty."],
             ["Bar: 25, 25, 25 = 75.", "Bar of 3 buses: 30, 30, 15 used and 15 empty."], "“Round up for the buses. Then count the seats with no one.”", TOOLS["youdo"][7]),
    ],
    "exit": [
        _rem(51, 6, "people", "table", "3 people have no table. Get 1 more: 9 tables.", "“Everyone needs a seat: round up.”"),
        _sup(["Make 4 packs of 12 counters: 48.", "Put 5 on each plate: 9 plates, 3 left.", "3 do not fill a plate: 9 full plates."], ["Bar: 12, 12, 12, 12 = 48.", "48 ÷ 5 = 9 r 3."],
             "“Full plates only: drop the remainder.”", TOOLS["exit"][1]),
    ],
}
for _sec in TOOLS:
    for _p, _t, _s in zip(L[_sec], TOOLS[_sec], SUP[_sec]):
        _p["guide"] = _gd(tools=_t) + _p["guide"] + _gd(support=_s)

L["warm4_guides"] = [
    _gd(intro="In this box we divide 56 ÷ 7.", steps=["Think: 7 times what is 56?", "7 × 8 = 56.", "Write 8."],
        point="Dividing is the inverse of multiplying: 7 × 8 = 56, so 56 ÷ 7 = 8.", ell="Frame: “56 ÷ 7 = 8 because 7 × 8 = 56.”",
        tier2="Multiplication chart: column 7, go down to 56.", watch="Writing 9 or 7. Response: “7 times what is 56?”",
        tools=[{"k": "multchart", "col": 7, "hit": [8, 7]}, {"k": "equalgroups", "groups": 7, "each": 8, "total": 56}],
        support=_sup(["Share 56 counters into 7 cups, one at a time.", "Count one cup: 8."], ["Draw 7 rows of 8 dots (an array). Count one row: 8."],
                     "“56 shared into 7 equal groups: 8 in each.”", [{"k": "array", "rows": 7, "cols": 8, "showTotal": True}])),
    _gd(intro="In this box we check if 7 is a factor of 42.", steps=["Count in 7s: 7, 14, 21, 28, 35, 42.", "42 is in the 7 times table: 7 × 6.", "Circle Yes."],
        point="7 is a factor of 42 because 7 × 6 = 42: 42 makes equal groups of 7 with none left.", ell="Frame: “7 is a factor of 42 because 7 × 6 = 42.”",
        tier2="Multiplication chart: column 7.", watch="Circling No. Response: “Count in 7s. Do you land on 42?”",
        tools=[{"k": "multchart", "col": 7, "hit": [6, 7]}, {"k": "array", "rows": 6, "cols": 7, "showTotal": True}],
        support=_sup(["Make 42 counters into rows of 7.", "6 full rows, none left: 7 is a factor."], ["Number line 0 to 42: jumps of 7 land on 42."],
                     "“No remainder, so 7 is a factor.”", [{"k": "numberline", "from": 0, "to": 42, "step": 7, "labels": "all", "jumps": [[0, 7, "+7"], [7, 14, "+7"], [14, 21, "+7"], [21, 28, "+7"], [28, 35, "+7"], [35, 42, "+7"]]}])),
    _gd(intro="In this box we write 3 thousands, 4 hundreds, 0 tens, 5 ones.", steps=["Write a digit for each place.", "3, 4, 0, 5.", "Write 3,405."],
        point="Each digit goes in its place. 0 tens needs a 0 to hold the place.", ell="Frame: “The number is 3,405.”",
        tier2="Write the digits in a place value chart.", watch="Writing 345. Response: “How many tens? Write 0.”",
        tools=[{"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": "3405"}],
        support=_sup(["Put 3 thousands, 4 hundreds and 5 ones counters on a chart.", "Write a digit under each column: 0 for the tens."], ["Draw the chart Th H T O. Write 3, 4, 0, 5."],
                     "“0 tens: the 0 holds the place.”", [{"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": "3405"}])),
    _gd(intro="In this box we find the missing number: 47 + 38 = 50 + ?", steps=["47 + 3 = 50, so take 3 from 38.", "38 − 3 = 35.", "Write 35."],
        point="Both sides are equal. 47 + 38 = 85 and 50 + 35 = 85.", ell="Frame: “47 + 38 = 50 + 35.”",
        tier2="Work out 47 + 38 = 85 first, then 85 − 50.", watch="Writing 85 (the total). Response: “The = means both sides are the same.”",
        tools=[{"k": "barmodel", "mode": "partwhole", "whole": 85, "parts": [50, "?"], "answer": 35}],
        support=_sup(["Build 47 and 38 with base 10.", "Move 3 ones from 38 to 47: now 50 and 35."], ["Number line: 47 + 3 = 50, then + 35 = 85."],
                     "“Move 3 across: the total stays the same.”", [{"k": "numberline", "from": 40, "to": 90, "open": True, "jumps": [[47, 50, "+3"], [50, 85, "+35"]]}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g


# ---- best tools (BESTTOOLS.md, Tim 27 Nov): 2-3 ranked tools per problem, pre-loaded; support card concrete/visual tools ----
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "col": 7, "hit": [8, 7]}, {"k": "array", "rows": 7, "cols": 8, "showTotal": True}, {"k": "equalgroups", "groups": 7, "each": 8, "total": 56}],
        [{"k": "multchart", "col": 7, "hit": [6, 7]}, {"k": "array", "rows": 6, "cols": 7, "showTotal": True}, {"k": "countingstick", "step": 7, "from": 0}],
        [{"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": "3405"}, {"k": "arrowcards", "n": 3405, "split": True}, {"k": "numberline", "from": 3000, "to": 4000, "step": 100, "labels": "ends", "marks": [3405]}],
        [{"k": "barmodel", "mode": "partwhole", "whole": 85, "parts": [50, "?"], "answer": 35}, {"k": "barbuilder", "story": "47 + 38 = 50 + □", "target": {"mode": "partwhole", "whole": 85, "parts": [50, "?"], "answer": 35}}, {"k": "column", "op": "+", "a": "47", "b": "38"}],
    ],
    "prereq": [
        [{"k": "equalgroups", "groups": 3, "each": 4, "total": 14, "remainder": 2, "item": "dots"}, {"k": "pvchart", "digits": "14"}, {"k": "areamodel", "mode": "divide", "area": 14, "b": 4, "a": "?", "answer": 3}],
        [{"k": "equalgroups", "groups": 4, "each": 6, "total": 29, "remainder": 5, "item": "counters"}, {"k": "pvchart", "digits": "29"}, {"k": "areamodel", "mode": "divide", "area": 29, "b": 6, "a": "?", "answer": 4}],
        [{"k": "fractionbar", "den": 4, "shaded": 1}, {"k": "numberline", "from": 0, "to": 1, "den": 4, "labels": "ends", "marks": [{"at": "1/4"}]}, {"k": "fractionstrips", "dens": [1, 4], "shade": {"4": 1}}],
    ],
    "ido": [
        [{"k": "equalgroups", "groups": 6, "each": 4, "total": 26, "remainder": 2, "item": "children"}, {"k": "barmodel", "mode": "group", "total": 26, "each": 4, "groups": "?", "unit": "children", "answer": "6 r 2"}, {"k": "sharemat", "total": 26, "groups": 6, "mode": "share", "answer": 4}],
        [{"k": "equalgroups", "groups": 5, "each": 6, "total": 32, "remainder": 2, "item": "muffins"}, {"k": "barmodel", "mode": "equal", "groups": 5, "each": 6, "total": 32}, {"k": "sharemat", "total": 32, "groups": 5, "mode": "share", "answer": 6}],
        [{"k": "equalgroups", "groups": 7, "each": 4, "total": 30, "remainder": 2, "item": "stickers"}, {"k": "barmodel", "mode": "equal", "groups": 7, "each": 4, "total": 30}, {"k": "sharemat", "total": 30, "groups": 7, "mode": "share", "answer": 4}],
    ],
    "wedo": [
        [{"k": "mixedfrac", "whole": 2, "num": 1, "den": 2, "shape": "circle"}, {"k": "equalgroups", "groups": 2, "each": 2, "total": 5, "remainder": 1, "item": "pizzas"}, {"k": "barmodel", "mode": "equal", "groups": 2, "each": 2, "total": 5}],
        [{"k": "barmodel", "mode": "group", "total": 130, "each": 40, "groups": "?", "unit": "people", "answer": "3 r 10"}, {"k": "pvchart", "digits": "130"}, {"k": "areamodel", "mode": "divide", "area": 130, "b": 40, "a": "?", "answer": 3}],
        [{"k": "barmodel", "mode": "equal", "groups": 3, "each": 15, "total": "?", "unit": "cards", "answer": 45}, {"k": "equalgroups", "groups": 7, "each": 6, "total": 45, "remainder": 3, "item": "cards"}, {"k": "sharemat", "total": 45, "groups": 7, "mode": "share", "answer": 6}],
        [{"k": "barmodel", "mode": "equal", "groups": 4, "each": 23, "total": "?", "unit": "children", "answer": 92}, {"k": "pvchart", "digits": "92"}, {"k": "areamodel", "mode": "divide", "area": 92, "b": 6, "a": "?", "answer": 15}],
    ],
    "youdo": [
        [{"k": "equalgroups", "groups": 3, "each": 6, "total": 22, "remainder": 4, "item": "eggs"}, {"k": "barmodel", "mode": "equal", "groups": 3, "each": 6, "total": 22}, {"k": "sharemat", "total": 22, "groups": 3, "mode": "share", "answer": 6}],
        [{"k": "equalgroups", "groups": 5, "each": 3, "total": 17, "remainder": 2, "item": "children"}, {"k": "barmodel", "mode": "equal", "groups": 5, "each": 3, "total": 17}, {"k": "sharemat", "total": 17, "groups": 5, "mode": "share", "answer": 3}],
        [{"k": "equalgroups", "groups": 6, "each": 4, "total": 25, "remainder": 1, "item": "pencils"}, {"k": "barmodel", "mode": "equal", "groups": 6, "each": 4, "total": 25}, {"k": "sharemat", "total": 25, "groups": 6, "mode": "share", "answer": 4}],
        [{"k": "mixedfrac", "whole": 3, "num": 1, "den": 2, "shape": "circle"}, {"k": "equalgroups", "groups": 3, "each": 2, "total": 7, "remainder": 1, "item": "cakes"}, {"k": "barmodel", "mode": "equal", "groups": 3, "each": 2, "total": 7}],
        [{"k": "barmodel", "mode": "group", "total": 60, "each": 8, "groups": "?", "unit": "people", "answer": "7 r 4"}, {"k": "barbuilder", "story": "A boat takes 8. 60 people ride. How many trips are needed?", "target": {"mode": "group", "total": 60, "each": 8, "groups": "?", "unit": "people", "answer": "7 r 4"}}, {"k": "multchart", "col": 8}],
        [{"k": "barmodel", "mode": "equal", "groups": 5, "each": 10, "total": "?", "unit": "beads", "answer": 50}, {"k": "equalgroups", "groups": 6, "each": 8, "total": 50, "remainder": 2, "item": "beads"}, {"k": "sharemat", "total": 50, "groups": 6, "mode": "share", "answer": 8}],
        [{"k": "equalgroups", "groups": 7, "each": 5, "total": 38, "remainder": 3, "item": "people"}, {"k": "barmodel", "mode": "equal", "groups": 7, "each": 5, "total": 38}, {"k": "sharemat", "total": 38, "groups": 7, "mode": "share", "answer": 5}],
        [{"k": "barmodel", "mode": "equal", "groups": 3, "each": 25, "total": "?", "unit": "children", "answer": 75}, {"k": "barbuilder", "story": "3 classes of 25. A bus holds 30. Buses needed? Empty seats?", "target": {"mode": "equal", "groups": 3, "each": 25, "total": "?", "unit": "children", "answer": 75}}],
    ],
    "exit": [
        [{"k": "equalgroups", "groups": 8, "each": 6, "total": 51, "remainder": 3, "item": "people"}, {"k": "pvchart", "digits": "51"}, {"k": "areamodel", "mode": "divide", "area": 51, "b": 6, "a": "?", "answer": 8}],
        [{"k": "barmodel", "mode": "equal", "groups": 4, "each": 12, "total": "?", "unit": "cookies", "answer": 48}, {"k": "equalgroups", "groups": 9, "each": 5, "total": 48, "remainder": 3, "item": "cookies"}, {"k": "sharemat", "total": 48, "groups": 9, "mode": "share", "answer": 5}],
    ],
})
_sst(L, {
    "warm": [
        ([{"k": "sharemat", "total": 56, "groups": 7, "mode": "share", "answer": 8}, {"k": "equalgroups", "groups": 7, "each": 8, "total": 56}], {"k": "array", "rows": 7, "cols": 8, "showTotal": True}),
        ({"k": "array", "rows": 6, "cols": 7, "showTotal": True}, {"k": "numberline", "from": 0, "to": 42, "step": 7, "labels": "all", "jumps": [[0, 7, "+7"], [7, 14, "+7"], [14, 21, "+7"], [21, 28, "+7"], [28, 35, "+7"], [35, 42, "+7"]]}),
        ({"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": "3405"}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": "3405"}),
        ([{"k": "base10", "a": 47, "b": 38, "op": "+"}, {"k": "pvchart", "digits": "47"}], {"k": "numberline", "from": 40, "to": 90, "open": True, "jumps": [[47, 50, "+3"], [50, 85, "+35"]]}),
    ],
    "prereq": [
        ({"k": "pvchart", "digits": "14"}, {"k": "equalgroups", "groups": 3, "each": 4, "total": 14, "remainder": 2, "item": "dots"}),
        ([{"k": "sharemat", "total": 29, "groups": 6, "mode": "share", "answer": 4}, {"k": "equalgroups", "groups": 4, "each": 6, "total": 29, "remainder": 5, "item": "counters"}], {"k": "equalgroups", "groups": 4, "each": 6, "total": 29, "remainder": 5, "item": "problem"}),
        ([{"k": "paperfold", "shape": "strip", "parts": 4, "shade": 1}, {"k": "fractionbar", "den": 4, "shaded": 1}], {"k": "fractionbar", "den": 4, "shaded": 1}),
    ],
    "ido": [
        ({"k": "equalgroups", "groups": 6, "each": 4, "total": 26, "remainder": 2, "item": "children"}, {"k": "barmodel", "mode": "group", "total": 26, "each": 4, "groups": "?", "unit": "children", "answer": "6 r 2"}),
        ({"k": "equalgroups", "groups": 5, "each": 6, "total": 32, "remainder": 2, "item": "muffins"}, {"k": "barmodel", "mode": "equal", "groups": 5, "each": 6, "total": 32}),
        ({"k": "equalgroups", "groups": 7, "each": 4, "total": 30, "remainder": 2, "item": "stickers"}, {"k": "barmodel", "mode": "equal", "groups": 7, "each": 4, "total": 30}),
    ],
    "wedo": [
        ({"k": "mixedfrac", "whole": 2, "num": 1, "den": 2, "shape": "circle"}, {"k": "numberline", "from": 0, "to": 3, "den": 2, "labels": "ends", "marks": [{"at": "5/2"}]}),
        ({"k": "pvchart", "digits": "130"}, {"k": "barmodel", "mode": "group", "total": 130, "each": 40, "groups": "?", "unit": "people", "answer": "3 r 10"}),
        ({"k": "equalgroups", "groups": 7, "each": 6, "total": 45, "remainder": 3, "item": "cards"}, {"k": "barmodel", "mode": "equal", "groups": 3, "each": 15, "total": "?", "unit": "cards", "answer": 45}),
        ({"k": "pvchart", "digits": "92"}, {"k": "barmodel", "mode": "equal", "groups": 4, "each": 23, "total": "?", "unit": "children", "answer": 92}),
    ],
    "youdo": [
        ({"k": "equalgroups", "groups": 3, "each": 6, "total": 22, "remainder": 4, "item": "eggs"}, {"k": "barmodel", "mode": "equal", "groups": 3, "each": 6, "total": 22}),
        ({"k": "equalgroups", "groups": 5, "each": 3, "total": 17, "remainder": 2, "item": "children"}, {"k": "barmodel", "mode": "equal", "groups": 5, "each": 3, "total": 17}),
        ({"k": "equalgroups", "groups": 6, "each": 4, "total": 25, "remainder": 1, "item": "pencils"}, {"k": "barmodel", "mode": "equal", "groups": 6, "each": 4, "total": 25}),
        ({"k": "mixedfrac", "whole": 3, "num": 1, "den": 2, "shape": "circle"}, {"k": "equalgroups", "groups": 3, "each": 2, "total": 7, "remainder": 1, "item": "cakes"}),
        ({"k": "barmodel", "mode": "group", "total": 60, "each": 8, "groups": "?", "unit": "people", "answer": "7 r 4"}, {"k": "barmodel", "mode": "group", "total": 60, "each": 8, "groups": "?", "unit": "people", "answer": "7 r 4"}),
        ({"k": "barmodel", "mode": "equal", "groups": 5, "each": 10, "total": "?", "unit": "beads", "answer": 50}, {"k": "barmodel", "mode": "equal", "groups": 5, "each": 10, "total": "?", "unit": "beads", "answer": 50}),
        ({"k": "equalgroups", "groups": 7, "each": 5, "total": 38, "remainder": 3, "item": "people"}, {"k": "barmodel", "mode": "equal", "groups": 7, "each": 5, "total": 38}),
        ({"k": "barmodel", "mode": "equal", "groups": 3, "each": 25, "total": "?", "unit": "children", "answer": 75}, {"k": "barmodel", "mode": "equal", "groups": 3, "each": 25, "total": "?", "unit": "children", "answer": 75}),
    ],
    "exit": [
        ({"k": "pvchart", "digits": "51"}, {"k": "equalgroups", "groups": 8, "each": 6, "total": 51, "remainder": 3, "item": "people"}),
        ([{"k": "sharemat", "total": 48, "groups": 9, "mode": "share", "answer": 5}, {"k": "equalgroups", "groups": 9, "each": 5, "total": 48, "remainder": 3, "item": "cookies"}], {"k": "barmodel", "mode": "equal", "groups": 4, "each": 12, "total": "?", "unit": "cookies", "answer": 48}),
    ],
})
# ---- end best tools ----
