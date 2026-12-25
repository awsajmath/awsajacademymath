"""G4 · Divide a 4-digit number by a 1-digit number.
Sources: WRM Y5 Spring Block 1 (Multiplication and division B) Step 8 teaching slides, worksheet, answers, true or
false and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn: thousands, hundreds, tens and ones
counters in groups of the divisor, the DMSB steps card, short division on squared paper and a bar model."""
from lessons import BOX, SBOX, choices, yes_no, lines, _gd
from defs._g4_problems import S, bar_model
from defs._w09_g3g4 import says_t
from defs.g4_recognise_equivalent_fractions import row
from defs._g4_fractions import col
from defs._w07_g4 import bus, dmsb, pvc
from defs._g5_w09 import colmul

L = dict(
    id="G4_Divide_4digit_by_1digit", warm_h=30, check_h=46,
    tools=["pvchart", "counters", "multchart", "grid"],
    grade="Grade 4",
    title="Divide a 4-digit number by a 1-digit number",
    ican="I can divide a 4-digit number by a 1-digit number using short division.",
    ccss="4.NBT.B.6",
    wrm="WRM Year 5 · Spring Block 1 · Step 8",
    warm_domains=["Shapes", "Measure", "Fractions", "Time"],
    warm=[
        dict(low=dict(q=f'Which shape has 8 sides?{lines(1)}', a="an octagon", slide="Which shape has 8 sides?"),
             high=dict(q=f'A shape has 4 right angles and 4 equal sides. What is it?{lines(1)}', a="a square", slide="A shape has 4 right angles and 4 equal sides. What is it?")),
        dict(low=dict(q=f'A rope is 60 cm long. 24 cm is cut off. How much is left?<p class="big">{SBOX} cm</p>', a="36 cm", slide="A rope is 60 cm long. 24 cm is cut off. How much is left?"),
             high=dict(q=f'A ribbon is 125 cm long. Noor cuts off 48 cm. How much is left?<p class="big">{SBOX} cm</p>', a="77 cm", slide="A ribbon is 125 cm long. Noor cuts off 48 cm. How much is left?")),
        dict(low=dict(q=f'A number line from 0 to 1 has 4 equal parts. What fraction is at the first mark?<p class="big">{SBOX}</p>', a="1/4", slide="A number line from 0 to 1 has 4 equal parts. What fraction is at the first mark?"),
             high=dict(q=f'A number line from 0 to 1 has 6 equal parts. What fraction is halfway?<p class="big">{SBOX}</p>', a="3/6", slide="A number line from 0 to 1 has 6 equal parts. What fraction is halfway?")),
        dict(low=dict(q=f'Write half past 4 in digits.<p class="big">{SBOX}</p>', a="4:30", slide="Write half past 4 in digits."),
             high=dict(q=f'Write 20 minutes to 6 in digits.<p class="big">{SBOX}</p>', a="5:40", slide="Write 20 minutes to 6 in digits.")),
    ],
    prereq=[
        dict(q=f'<p class="big">48 ÷ 4 = 12, so 480 ÷ 4 = {SBOX}</p>', a="120", slide="48 ÷ 4 = 12, so 480 ÷ 4 = ___"),
        dict(q=f'<p class="big">846 ÷ 3 = {SBOX}</p>', a="282", slide="846 ÷ 3 = ___"),
        dict(q=f'<p class="big">1 thousand = {SBOX} hundreds</p>', a="10", slide="1 thousand = ___ hundreds"),
    ],
    intro=dict(
        vocab=[("thousands", "the column on the left in a 4-digit number"),
               ("exchange", "1 thousand left over makes 10 hundreds"),
               ("placeholder", "a 0 in the answer when a place has no groups")],
        svg=col(dmsb(), bus("2468", 2, "1234"), gap=18),
        rule="Start with the thousands. Divide, Multiply, Subtract, Bring down: bring what is left to the next digit and write it small (exchange). Do the same in every place.",
        stem="There are ___ groups of ___ in ___. I exchange ___ for ___.",
    ),
    ido=[
        dict(prompt="6,396 pencils are packed equally into 3 boxes. How many in each box?",
             svg=row(pvc([6, 3, 9, 6], divisor=3), bus("6396", 3), gap=30), a="2 thousands, 1 hundred, 3 tens, 2 ones: 6,396 ÷ 3 = 2,132 pencils",
             notes="SAY: 'How many groups of 3 thousands? Count the rings: 2.' Repeat for each column: 1 hundred, 3 tens, 2 ones. Write each digit in its column: 2,132. No exchanges. CHECK: 2,132 × 3 = 6,396."),
        dict(prompt="8,416 ÷ 4", svg=bus("8416", 4), a="8 ÷ 4 = 2, 4 ÷ 4 = 1, 1 ÷ 4 = 0 r 1, 16 ÷ 4 = 4. 8,416 ÷ 4 = 2,104",
             notes="THINK ALOUD with DMSB: '8 ÷ 4 = 2. 4 ÷ 4 = 1.' ASK: 'How many 4s in 1 ten?' (0.) SAY: 'Write 0, exchange 1 ten for 10 ones: 16.' 16 ÷ 4 = 4. Answer 2,104."),
        dict(prompt="5,372 ÷ 4", svg=bus("5372", 4), a="5 ÷ 4 = 1 r 1, 13 ÷ 4 = 3 r 1, 17 ÷ 4 = 4 r 1, 12 ÷ 4 = 3. 5,372 ÷ 4 = 1,343",
             notes="Exchange in every column. SAY each time: 'D, M, S: 1 left. B: write the small 1 in front of the next digit.' Answer 1,343. CHECK: 1,343 × 4 = 5,372."),
    ],
    wedo=[
        dict(prompt="4,862 ÷ 2", svg=bus("4862", 2), a="2,431",
             notes="Partner A divides the thousands and hundreds, partner B the tens and ones. No exchanges. Say the stem for each column."),
        dict(prompt="6,318 ÷ 3", svg=bus("6318", 3), a="6 ÷ 3 = 2, 3 ÷ 3 = 1, 1 ÷ 3 = 0 r 1, 18 ÷ 3 = 6. 6,318 ÷ 3 = 2,106",
             notes="ASK: 'How many 3s in 1 ten?' (0.) 'What do we write?' (0, then exchange.) 18 ÷ 3 = 6. Answer 2,106."),
        dict(prompt="7,254 ÷ 6", svg=bus("7254", 6), a="7 ÷ 6 = 1 r 1, 12 ÷ 6 = 2, 5 ÷ 6 = 0 r 5, 54 ÷ 6 = 9. 7,254 ÷ 6 = 1,209",
             notes="Say DMSB together. ASK: 'After 12 ÷ 6, is anything left?' (No.) '5 ÷ 6?' (0 r 5.) 54 ÷ 6 = 9. Answer 1,209."),
        dict(prompt="Amal says you cannot work out 3,150 ÷ 7 because 3 is less than 7. Is Amal right?",
             svg=row(says_t("Amal", "3 is less than 7, so I can't do it.", w=420, fs=22), bus("3150", 7), gap=30),
             work=yes_no() + f'<p class="frame">3,150 ÷ 7 = {BOX}</p>', a="No. 3 ÷ 7 = 0 r 3, exchange: 31 ÷ 7 = 4 r 3, 35 ÷ 7 = 5, 0 ÷ 7 = 0. 3,150 ÷ 7 = 450",
             notes="SAY: 'No groups of 7 in 3 thousands. Exchange all 3 thousands for 30 hundreds: 31 hundreds.' 31 ÷ 7 = 4 r 3. 35 ÷ 7 = 5. 0 ÷ 7 = 0. Answer 450: no digit in the thousands."),
    ],
    youdo=[
        dict(stars=1, prompt="Work out 4,628 ÷ 2, one place at a time.",
             work=S("4 thousands ÷ 2 = □ thousands", "6 hundreds ÷ 2 = □ hundreds", "2 tens ÷ 2 = □ ten", "8 ones ÷ 2 = □ ones", "4,628 ÷ 2 = □"), a="2 · 3 · 1 · 4 · 2,314"),
        dict(stars=1, prompt="3,696 ÷ 3", svg=bus("3696", 3), a="1,232"),
        dict(stars=1, prompt="8,048 ÷ 4", svg=bus("8048", 4), a="8 ÷ 4 = 2, 0 ÷ 4 = 0, 4 ÷ 4 = 1, 8 ÷ 4 = 2. 8,048 ÷ 4 = 2,012"),
        dict(stars=2, prompt="9,345 ÷ 5", svg=bus("9345", 5), a="9 ÷ 5 = 1 r 4, 43 ÷ 5 = 8 r 3, 34 ÷ 5 = 6 r 4, 45 ÷ 5 = 9. 9,345 ÷ 5 = 1,869"),
        dict(stars=2, prompt="4,914 ÷ 7", svg=bus("4914", 7), a="4 ÷ 7 = 0 r 4, 49 ÷ 7 = 7, 1 ÷ 7 = 0 r 1, 14 ÷ 7 = 2. 4,914 ÷ 7 = 702"),
        dict(stars=2, prompt="The bar shows 7,365 in 5 equal parts. Find one part.", svg=col(bar_model(["?"] * 5, total="7,365", w=480), bus("7365", 5), gap=14),
             a="7,365 ÷ 5 = 1,473"),
        dict(stars=3, prompt="A farm packs 8,532 dates into boxes of 9. Then 4 trucks take the same number of boxes each. How many boxes go on each truck?",
             svg=row(bus("8532", 9), bus("948", 4, write=True), gap=30), work=f'<p class="frame">{BOX} boxes of dates</p><p class="frame">{BOX} boxes on each truck</p>',
             a="8,532 ÷ 9 = 948 boxes. 948 ÷ 4 = 237 boxes on each truck"),
        dict(stars=3, prompt="Amir thinks of a number. Amir divides it by 6. The answer is 1,045. What was the number?",
             svg=colmul("1045", "6", cell=52), work=f'<p class="big">{BOX} ÷ 6 = 1,045</p>', a="1,045 × 6 = 6,270"),
    ],
    exit=[
        dict(wide=True, work="", prompt="Work out 6,115 ÷ 5. Use short division.", svg=bus("6115", 5), a="6 ÷ 5 = 1 r 1, 11 ÷ 5 = 2 r 1, 11 ÷ 5 = 2 r 1, 15 ÷ 5 = 3. 6,115 ÷ 5 = 1,223"),
        dict(wide=True, work=f'<p class="frame">In the tens place I write {SBOX}</p><p class="frame">9,306 ÷ 3 = {BOX}</p>',
             prompt="Work out 9,306 ÷ 3. What goes in the tens place?", svg=bus("9306", 3),
             a="0 (no 3s in 0 tens). 9 ÷ 3 = 3, 3 ÷ 3 = 1, 0 ÷ 3 = 0, 6 ÷ 3 = 2. 9,306 ÷ 3 = 3,102"),
    ],
)

# ---------- Guide D (Y5 Spr B1 Step 8), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y5 · Spring · Block 1 · Step 8 · Divide a 4-digit number by a 1-digit number"
L["guide_url"] = "https://drive.google.com/file/d/10pGpG4jSeiDuNIGzAZPEcF7iqzZS28PI/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>Short division of a 4-digit number works the same way as a 3-digit number: start with the thousands and use Divide, Multiply, Subtract, Bring down in every place: “There are ___ groups of ___ in ___.”</p>
<div class="dnm"><b>Do not miss:</b> when the thousands digit is smaller than the divisor, exchange all of it. 3,150 ÷ 7 = 450 has no thousands digit.</div>
<h4>Key model</h4><p>Counters in groups of the divisor on a 4-column place value chart, then short division on squared paper with headings Th H T O.</p>
<h4>Avoid</h4><p>Saying “it can't be done” when a digit is smaller than the divisor. Leaving out a 0 in the middle of the answer.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>Students do one side: ★ Try this or ★★ Challenge. 4 minutes. Rotate: shapes, measure, fractions, time.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Scale a fact: 480 ÷ 4 = 120.</li><li>Short division of a 3-digit number: 846 ÷ 3 = 282.</li><li>Exchange: 1 thousand = 10 hundreds.</li></ul>
<div class="dnm"><b>Gate:</b> if 846 ÷ 3 is not secure, repeat 3-digit short division with counters first.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>thousands</b> = the left column in a 4-digit number</li><li><b>exchange</b> = 1 thousand makes 10 hundreds</li><li><b>placeholder</b> = 0 when a place has no groups</li></ul>
<h4>Teacher words</h4><ul><li>“How many groups of 4 in 8 thousands?”</li><li>“What is left? Exchange it.”</li><li>“Check with multiplication.”</li></ul>
<h4>Routine</h4><p>DMSB in each place from the thousands to the ones, then check: answer × divisor.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>6,396 ÷ 3: counters, no exchange.</li><li>8,416 ÷ 4: a 0 in the tens.</li><li>5,372 ÷ 4: an exchange in every place.</li></ol>
<h4>Watch for</h4><ul><li><b>Missing 0:</b> “No 4s in 1 ten: write 0, then exchange.”</li><li><b>Lost remainder:</b> “Write the small digit in front of the next one.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A does the thousands and hundreds, partner B the tens and ones. Both check with multiplication.</p>
<h4>Watch for</h4><ul><li><b>Amal's “can't do it”:</b> “Exchange 3 thousands for 30 hundreds.”</li><li><b>Writes 0 r 5 in the answer:</b> “Only the 0 goes in the answer. The 5 is exchanged.”</li></ul>
<h4>If stuck</h4><p>Counters: exchange one thousand counter for 10 hundreds.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Counters, DMSB cards and multiplication charts on the tables (read the chart down the column).</p>
<h4>Skip if overloaded</h4><p>Protect: 4-digit short division with exchanges. Leave the ★★★ two-step problem until two ★★ problems are correct.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>6,115 ÷ 5 = 1,223. Shows: exchanges in three places.</li><li>9,306 ÷ 3 = 3,102, with 0 in the tens. Shows: writes the placeholder 0.</li></ul>
<h4>Show call</h4><p>“4,215 ÷ 5 = 843. Why is there no thousands digit?” (4 thousands cannot make a group of 5.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (one side) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“There are ___ groups of ___ in ___.” “I exchange ___ for ___.”</p><h4>Support</h4><p>DMSB card, counters, multiplication chart, squared paper.</p>""",
}
L["warm_guide"] = _gd(point="Warm-up is review, not new learning. Students choose one side.",
                      tier2="Read the ★ questions aloud. Have a clock, a ruler and fraction strips ready.")
L["learn_guide"] = _gd(point="Same steps as 3-digit short division, starting with the thousands.",
                       ell="Pre-teach 3 words: thousands, exchange, placeholder. Point to each column heading.",
                       student="“There are 2 groups of 2 in 4 hundreds. I write 2 in the hundreds.” Rehearse: choral, partner, alone.",
                       tier2="DMSB card on every desk. Counters for the first problem.")
for p, g in zip(L["prereq"], [
    _gd(point="Scale a known fact.", say="“48 tens ÷ 4 is 12 tens.”",
        ell="Frame: “480 divided by 4 is ___.”", tier2="Place value chart: 48 tens.",
        watch="Writing 12. Response: “480 is 10 times 48.”"),
    _gd(point="3-digit short division.", say="“8 ÷ 3 = 2 r 2. Exchange.”",
        ell="Frame: “There are ___ threes in ___.”", tier2="DMSB card.",
        watch="Writing 222 (lost the remainder). Response: “Exchange the 2 hundreds.”",
        stuck="Gate: if this is not secure, repeat 3-digit short division with counters."),
    _gd(point="Exchange a thousand.", say="“1 thousand is how many hundreds?”",
        ell="Frame: “1 thousand equals ___ hundreds.”", tier2="Base 10: a thousand cube is 10 flats.",
        watch="Writing 1,000. Response: “How many hundreds?”"),
]): p["guide"] = g
for p, g in zip(L["ido"], [
    _gd(point="Count the groups in each place.", say="“How many groups of 3 thousands?”",
        student="“There are 2 groups of 3 in 6 thousands.”",
        ell="Point to each ring as you count.", tier2="Real counters on a 4-column chart.",
        steps="1. 6 ÷ 3 = 2. 2. 3 ÷ 3 = 1. 3. 9 ÷ 3 = 3. 4. 6 ÷ 3 = 2. 5. Answer 2,132.",
        watch="Writing 2,132 thousands. Response: “Each digit goes in its own column.”"),
    _gd(point="A 0 in the tens.", say="“How many 4s in 1 ten?”",
        student="“There are no 4s in 1, so I write 0 and exchange.”",
        ell="Frame: “There are ___ fours in ___.”", tier2="Counters: 1 ten cannot make 4.",
        steps="1. 8 ÷ 4 = 2. 2. 4 ÷ 4 = 1. 3. 1 ÷ 4 = 0 r 1. 4. 16 ÷ 4 = 4.",
        watch="Writing 214. Response: “Check: 214 × 4.”"),
    _gd(point="Exchange in every place.", say="“D, M, S, B. Again.”",
        student="“I exchange 1 thousand for 10 hundreds.”",
        ell="Gesture moving each remainder to the right.", tier2="Check DMSB on the card for each column.",
        steps="1. 5 ÷ 4 = 1 r 1. 2. 13 ÷ 4 = 3 r 1. 3. 17 ÷ 4 = 4 r 1. 4. 12 ÷ 4 = 3.",
        watch="Using 3 instead of 13. Response: “Read the small digit too.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="No exchange.", say="“Each place in turn.”", student="“4,862 divided by 2 is 2,431.”",
        ell="Partner A says the thousands and hundreds, B the tens and ones.", tier2="Counters.",
        watch="Writing 2,413. Response: “Keep the order of the places.”"),
    _gd(point="0 in the tens.", say="“How many 3s in 1 ten?”", student="“There are no 3s in 1, so I write 0.”",
        ell="Frame: “There are ___ threes in ___.”", tier2="Check: 216 × 3 is far too small.",
        watch="Writing 216. Response: “Check with multiplication.”"),
    _gd(point="0 in the tens, then exchange 5.", say="“5 ÷ 6: 0 groups, 5 left.”", student="“7,254 divided by 6 is 1,209.”",
        ell="Frame: “I exchange ___ tens for ___ ones.”", tier2="Multiplication chart: 6s column.",
        watch="Writing 129. Response: “What goes in the tens?”"),
    _gd(point="Exchange when the first digit is small (Amal).", say="“Can we exchange 3 thousands?”", student="“Amal is wrong. 3,150 divided by 7 is 450.”",
        ell="Frame: “I exchange 3 thousands for 30 hundreds.”", tier2="Counters: swap 3 thousands for 30 hundreds.",
        watch="Writing the answer as 0,450. Response: “The 0 above the 3 only holds the place. The answer is 450.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="Divide each place.",
        steps="1. Thousands. 2. Hundreds. 3. Tens. 4. Ones. 5. Put them together.",
        tell="“One place at a time, from the left.”", ell="Frame: “4 thousands divided by 2 is ___ thousands.”",
        tier2="Counters on a place value chart.", watch="Writing 2,000 in the first box. Response: “How many thousands?”"),
    _gd(point="No exchange.",
        steps="1. 3 ÷ 3. 2. 6 ÷ 3. 3. 9 ÷ 3. 4. 6 ÷ 3.",
        tell="“Divide each digit from the left.”", ell="Frame: “There are ___ threes in ___.”",
        tier2="Counters.", watch="Writing 1,322. Response: “Keep each digit in its column.”"),
    _gd(point="0 in the hundreds.",
        steps="1. 8 ÷ 4 = 2. 2. 0 ÷ 4 = 0. 3. 4 ÷ 4 = 1. 4. 8 ÷ 4 = 2.",
        tell="“0 divided by 4 is 0. Write it.”", ell="Frame: “0 divided by 4 is ___.”",
        tier2="Counters: an empty hundreds column.", watch="Writing 212. Response: “What goes in the hundreds?”"),
    _gd(point="★★ Exchange in three places.",
        steps="1. 9 ÷ 5 = 1 r 4. 2. 43 ÷ 5 = 8 r 3. 3. 34 ÷ 5 = 6 r 4. 4. 45 ÷ 5 = 9.",
        tell="“Write each remainder small.”", ell="Frame: “There are ___ fives in ___.”",
        tier2="Multiplication chart: 5s column.", watch="Using 3 instead of 43. Response: “Read the small digit too.”"),
    _gd(point="★★ Two zeros to think about.",
        steps="1. 4 ÷ 7 = 0 r 4. 2. 49 ÷ 7 = 7. 3. 1 ÷ 7 = 0 r 1. 4. 14 ÷ 7 = 2.",
        tell="“No digit in the thousands. A 0 in the tens.”", ell="Frame: “There are no sevens in ___.”",
        tier2="Check: 702 × 7 = 4,914.", watch="Writing 72. Response: “What goes in the tens?”"),
    _gd(point="★★ Bar model: find one part.",
        steps="1. 5 equal parts: divide by 5. 2. Short division. 3. Check: 1,473 × 5.",
        tell="“Equal parts means divide.”", ell="Frame: “One part is ___.”",
        tier2="Counters for the thousands.", watch="Multiplying by 5. Response: “The whole is 7,365. Find one part.”"),
    _gd(point="★★★ Two-step problem.", student="“948 boxes, then 237 on each truck.”",
        steps="1. 8,532 ÷ 9 = 948 boxes. 2. 948 ÷ 4 = 237 boxes.",
        tell="“What do you find first?”", ell="Key words: boxes of, each truck. Frame: “First I find ___.”",
        tier2="Do step 1, check it, then step 2.", watch="Dividing 8,532 by 4. Response: “First find the boxes.”",
        reveals="Plans a two-step problem."),
    _gd(point="★★★ Use the inverse.", student="“1,045 × 6 = 6,270.”",
        steps="1. Number ÷ 6 = 1,045. 2. So number = 1,045 × 6. 3. Multiply.",
        tell="“Undo the division.”", ell="Frame: “The number is ___ because ___.”",
        tier2="Bar model: 6 parts of 1,045.", watch="Dividing 1,045 by 6. Response: “Undo ÷ with ×.”",
        reveals="Uses the inverse."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="Exchange in three places.", ell="Read the prompt aloud. Frame: “There are ___ fives in ___.”",
        tier2="Allow a multiplication chart.", watch="Writing 1,001 (lost the remainders). Response: “Bring each 1 left over to the next digit.”",
        reveals="Short division with exchanges: 1,223."),
    _gd(point="0 in the tens.", ell="Frame: “There are no threes in 0, so I write ___.”",
        tier2="Allow counters: the tens column is empty.", watch="Writing 312. Response: “Check: 312 × 3. What goes in the tens?”",
        reveals="Writes the placeholder 0: 3,102."),
]): p["guide"] = g

# ---------- Upgrade (year batch yb21, 24 Nov rules): 4 spaced warm-up boxes, student lines, Qatari money,
# fitted landscape boxes, multi-step working grid, CCSS test formats (true or false).
from lessons import coins_svg
from defs._yb21 import intros, fit_boxes, warm_guide, FR, tf
L["warm4"] = [
    dict(q='<p class="big">9 × 6 =</p>', a="54", slide="9 × 6 = ___", strand="Multiply", when="fluency", calc=True),
    dict(q='<p class="big">54 ÷ 6 =</p>', a="9", slide="54 ÷ 6 = ___", strand="Divide", when="last week", calc=True),
    dict(q=f'Round 462 to the nearest 100.{FR(BOX)}', a="500", slide="Round 462 to the nearest 100.",
         strand="Place value", when="last month"),
    dict(q=f'Find the total.<div class="vis">{coins_svg([50, 50, 25, 5], grade="Grade 4")}</div>{FR("QR " + BOX)}', a="QR 1.30",
         slide="Find the total: 0.50, 0.50, 0.25 and 0.05.", strand="Money", when="last term"),
]
L["warm"] = [dict(low=L["warm4"][0], high=L["warm4"][2]), dict(low=L["warm4"][1], high=L["warm4"][3])]
L["student_intro"] = "In this lesson we will divide a 4-digit number with short division. We start with the thousands."
warm_guide(L, ["multiply facts", "division facts", "rounding", "money"],
           extra_tier2="Read each box aloud. Allow a multiplication chart and play coins (QR 0.50, 0.25, 0.05).")
# You Do 3: true or false (test format)
_g = L["youdo"][2]["guide"]
L["youdo"][2] = dict(stars=1, prompt="True or false? 8,048 ÷ 4 = 2,012", work=tf(), a="True: 8 ÷ 4 = 2, 0 ÷ 4 = 0, 4 ÷ 4 = 1, 8 ÷ 4 = 2")
L["youdo"][2]["guide"] = _gd(point="True or false: divide to check. The 0 hundreds gives a 0 in the answer.",
    steps="1. 8 ÷ 4 = 2. 2. 0 ÷ 4 = 0: write 0. 3. 4 ÷ 4 = 1. 4. 8 ÷ 4 = 2. 5. 2,012: circle True.",
    tell="“Work it out first. Then circle True or False.”", ell="Frame: “It is true because 8,048 ÷ 4 = ___.”",
    tier2="Check with multiplication: 2,012 × 4.", watch="Circling False because of the 0. Response: “No 4s in 0 hundreds: 0 is right.”")
# You Do 7: two steps, working grid (Tim, 24 Nov)
L["youdo"][6] = dict(stars=3, multistep=True, work="",
                     prompt="A farm packs 8,532 dates into boxes of 9. 4 trucks take the boxes. Each truck takes the same number. How many boxes go on each truck?",
                     a="8,532 ÷ 9 = 948 boxes. 948 ÷ 4 = 237 boxes on each truck")
L["youdo"][6]["guide"] = _gd(point="★★★ Two steps: dates to boxes (÷ 9), then boxes to trucks (÷ 4).",
    steps="1. Find the boxes: 8,532 ÷ 9 = 948. 2. Share the boxes: 948 ÷ 4 = 237. 3. Answer: 237 boxes on each truck.",
    tell="“Two steps. Find the boxes first.”", ell="Frame: “First I find ___. Then I find ___.”",
    tier2="Cover the second question until the boxes are found. Multiplication chart for 9s.",
    watch="Dividing 8,532 by 4. Response: “What do the trucks take: dates or boxes?”", reveals="Plans a 2-step problem.")
intros(L,
    learn="In this part we learn 3 words: thousands, exchange and placeholder.",
    prereq=["In this problem we use a fact we know.", "In this problem we divide a 3-digit number.",
            "In this problem we exchange 1 thousand for hundreds."],
    ido=["In this problem we share 6,396 pencils into 3 boxes.", "In this problem we write a 0 in the answer.",
         "In this problem we exchange in every place."],
    wedo=["In this problem we divide with no exchange.", "In this problem we write a 0 in the tens.",
          "In this problem we exchange, then write a 0 in the tens.", "In this problem we check what Amal says."],
    youdo=["In this problem we divide one place at a time.", "In this problem we divide 3,696 by 3.",
           "In this problem we decide true or false.", "In this problem we exchange 3 times.",
           "In this problem we start with no groups in the thousands.", "In this problem we find one part of the bar.",
           "In this problem we find the boxes on each truck.", "In this problem we find Amir's number."],
    exit=["In this problem we divide 6,115 by 5.", "In this problem we find the digit in the tens place."])
fit_boxes(L)
L["ido"][0]["multistep"] = False          # one step, modelled with counters and short division (no working grid)
L["prereq"][2]["q"] = f'How many hundreds make 1 thousand?{FR(BOX + " hundreds")}'


COLD = lambda a, b: {"k": "column", "op": "÷", "a": a, "b": b, "layout": "short"}
PV4 = lambda n: {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": n}
CTR = "Place value counters (1,000, 100, 10, 1) on a Th H T O chart."


def sup(c, v, say, tools):
    return dict(concrete=c, visual=v, say=say, tools=tools)


def dsup(n, d, q, say):
    """support for a short division n ÷ d = q: counters shared into d rows, and a bar model."""
    return sup([CTR, f"Make {n:,} with counters.", f"Share each column into {d} equal rows, from the thousands.", "Exchange any left over for 10 of the next column."],
               [f"Bar model: {n:,} split into {d} equal parts; each part is {q:,}."], say,
               [PV4(f"{n:,}"), {"k": "barmodel", "mode": "share", "total": n, "groups": d, "each": "?", "answer": q}, COLD(f"{n:,}", d)])


TS = {
    "prereq": [[{"k": "pvchart", "cols": ["H", "T", "O"], "digits": 480}, {"k": "multchart", "col": 4, "hit": [12, 4]}], [COLD("846", 3)], [PV4("1,000")]],
    "ido": [[PV4("6,396"), COLD("6,396", 3)], [COLD("8,416", 4)], [COLD("5,372", 4)]],
    "wedo": [[COLD("4,862", 2)], [COLD("6,318", 3)], [COLD("7,254", 6)], [COLD("3,150", 7), PV4("3,150")]],
    "youdo": [[PV4("4,628")], [COLD("3,696", 3)], [COLD("8,048", 4)], [COLD("9,345", 5)], [COLD("4,914", 7)],
              [{"k": "barmodel", "mode": "share", "total": 7365, "groups": 5, "each": "?", "answer": 1473}, COLD("7,365", 5)],
              [COLD("8,532", 9), COLD("948", 4)], [{"k": "column", "op": "×", "a": "1,045", "b": 6}, {"k": "barmodel", "mode": "equal", "groups": 6, "each": 1045, "total": "?", "answer": 6270}]],
    "exit": [[COLD("6,115", 5)], [COLD("9,306", 3)]],
}
SUP = {
    "prereq": [
        sup(["48 ten counters shared into 4 rows: 12 tens in each row."], ["Bar model: 480 in 4 equal parts."], "“48 tens ÷ 4 = 12 tens = 120.”", [{"k": "barmodel", "mode": "share", "total": 480, "groups": 4, "each": "?", "answer": 120}]),
        dsup(846, 3, 282, "“Exchange the 2 hundreds left over for 20 tens.”"),
        sup(["Base 10: lay 10 hundred flats on a thousand cube."], ["Draw 10 squares of 100 in a row."], "“10 hundreds make 1 thousand.”", [PV4("1,000")]),
    ],
    "ido": [dsup(6396, 3, 2132, "“How many groups of 3 in each column?”"), dsup(8416, 4, 2104, "“1 ten makes no group of 4: write 0 and exchange.”"),
            dsup(5372, 4, 1343, "“1 left in each place: exchange it.”")],
    "wedo": [dsup(4862, 2, 2431, "“Share each column into 2.”"), dsup(6318, 3, 2106, "“0 groups of 3 in 1 ten: write 0.”"),
             dsup(7254, 6, 1209, "“5 tens cannot make 6: write 0, exchange 5 tens for 50 ones.”"),
             dsup(3150, 7, 450, "“3 thousands make no group of 7, so exchange them for 30 hundreds.”")],
    "youdo": [dsup(4628, 2, 2314, "“Each column shares into 2 with nothing left.”"), dsup(3696, 3, 1232, "“Share each column into 3.”"),
              dsup(8048, 4, 2012, "“0 hundreds shared is 0 hundreds.”"), dsup(9345, 5, 1869, "“Exchange what is left each time.”"),
              dsup(4914, 7, 702, "“No thousands digit; a 0 in the tens.”"), dsup(7365, 5, 1473, "“The whole is 7,365; find one of 5 equal parts.”"),
              sup(["Step 1: 8,532 counters in groups of 9 (counters on a chart).", "Step 2: share the 948 boxes into 4 trucks."], ["Two bar models: 8,532 in parts of 9; then 948 in 4 equal parts."], "“First the boxes, then the trucks.”",
                  [COLD("8,532", 9), {"k": "barmodel", "mode": "share", "total": 948, "groups": 4, "each": "?", "answer": 237}]),
              sup(["Make 1,045 with counters 6 times; combine and exchange."], ["Bar model: 6 equal parts of 1,045, whole ?"], "“Undo ÷ 6 with × 6.”",
                  [{"k": "barmodel", "mode": "equal", "groups": 6, "each": 1045, "total": "?", "answer": 6270}, PV4("6,270")])],
    "exit": [dsup(6115, 5, 1223, "“Exchange in three places.”"), dsup(9306, 3, 3102, "“0 tens shared is 0: write 0.”")],
}
for sec in SUP:
    assert len(SUP[sec]) == len(L[sec]) == len(TS[sec]), sec
    for p, sp, t in zip(L[sec], SUP[sec], TS[sec]):
        p["guide"] = p["guide"] + _gd(tools=t, support=sp)

L["warm4_guides"] = [
    _gd(intro="In this box we multiply 9 × 6.", steps=["10 × 6 = 60.", "Take away 1 six: 54."], point="9 sixes is 1 six less than 10 sixes.", ell="Frame: “9 × 6 = 54.”",
        tier2="Multiplication chart: row 9, column 6.", watch="Writing 56. Response: “60 take away 6.”", tools=[{"k": "multchart", "hit": [9, 6]}],
        support=sup(["9 rows of 6 counters; add a 10th row to see 60."], ["Draw a 9 by 6 array."], "“60 − 6 = 54.”", [{"k": "array", "rows": 9, "cols": 6, "showTotal": True}])),
    _gd(intro="In this box we divide 54 by 6.", steps=["Think 6 × ? = 54.", "6 × 9 = 54.", "54 ÷ 6 = 9."], point="Division undoes multiplication.", ell="Frame: “54 ÷ 6 = 9.”",
        tier2="Multiplication chart: the 6 column.", watch="Writing 8. Response: “6 × 8 = 48. Try 9.”", tools=[{"k": "multchart", "col": 6, "hit": [9, 6]}],
        support=sup(["Share 54 counters into 6 groups."], ["Bar model: 54 in 6 equal parts."], "“6 groups of 9 make 54.”", [{"k": "barmodel", "mode": "share", "total": 54, "groups": 6, "each": "?", "answer": 9}])),
    _gd(intro="In this box we round 462 to the nearest 100.", steps=["462 is between 400 and 500.", "Halfway is 450.", "462 is past 450: 500."], point="We round to the nearer hundred.",
        ell="Frame: “462 rounds to 500.”", tier2="Number line 400 to 500.", watch="Writing 400 or 460. Response: “Which hundred is nearer?”", tools=[{"k": "numberline", "from": 400, "to": 500, "step": 10, "marks": [450, 462]}],
        support=sup(["Base 10: 4 flats, 6 rods, 2 cubes. Is it nearer 4 flats or 5 flats?"], ["Number line 400 to 500; mark 450 and 462."], "“462 is closer to 500.”", [{"k": "numberline", "from": 400, "to": 500, "step": 10, "marks": [450, 462]}])),
    _gd(intro="In this box we find the total of 4 coins.", steps=["QR 0.50 + QR 0.50 = QR 1.", "QR 0.25 + QR 0.05 = QR 0.30.", "Total QR 1.30."], point="Make 1 riyal first, then add the rest.",
        ell="Frame: “The total is QR 1.30.”", tier2="Play coins.", watch="Writing QR 130. Response: “100 dirhams is QR 1.”", tools=[{"k": "coins", "coins": [0.5, 0.5, 0.25, 0.05]}],
        support=sup(["Play coins: put the two QR 0.50 coins together to make QR 1.", "Add QR 0.25 and QR 0.05."], ["Bar model: 0.50, 0.50, 0.25, 0.05 make the whole."], "“Two halves make 1 riyal.”", [{"k": "coins", "coins": [0.5, 0.5, 0.25, 0.05], "total": True}])),
]


# ---- best tools (BESTTOOLS.md, Tim 27 Nov): 2-3 ranked tools per problem, pre-loaded; support card concrete/visual tools ----
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "hit": [9, 6]}, {"k": "array", "rows": 9, "cols": 6, "showTotal": True}, {"k": "column", "op": "x", "a": "9", "b": "6"}],
        [{"k": "multchart", "col": 6, "hit": [9, 6]}, {"k": "array", "rows": 9, "cols": 6, "showTotal": True}, {"k": "countingstick", "step": 6}],
        [{"k": "numberline", "from": 400, "to": 500, "step": 10, "marks": [450, 462]}, {"k": "pvchart", "digits": 450}],
        [{"k": "coins", "coins": [0.5, 0.5, 0.25, 0.05]}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": ["QR 0.50", "QR 0.50", "QR 0.25", "QR 0.05"]}, {"k": "numberline", "from": 0, "to": 2, "step": 0.1, "decimals": 2}],
    ],
    "prereq": [
        [{"k": "pvchart", "cols": ["H", "T", "O"], "digits": 480}, {"k": "areamodel", "mode": "divide", "area": 48, "b": 4, "a": "?", "answer": 12}, {"k": "column", "op": "÷", "a": "48", "b": "4", "layout": "short"}],
        [{"k": "column", "op": "÷", "a": "846", "b": 3, "layout": "short"}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": "846"}, {"k": "areamodel", "mode": "divide", "area": 846, "b": 3, "a": "?", "answer": 282}],
        [{"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": "1,000"}, {"k": "arrowcards", "n": 1000, "split": True}, {"k": "numberline", "from": 1000, "to": 2000, "step": 100, "labels": "ends", "marks": [1000]}],
    ],
    "ido": [
        [{"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": "6,396"}, {"k": "areamodel", "mode": "divide", "area": 6396, "b": 3, "a": "?", "answer": 2132}, {"k": "column", "op": "÷", "a": "6,396", "b": 3, "layout": "short"}],
        [{"k": "column", "op": "÷", "a": "8,416", "b": 4, "layout": "short"}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": "8,416"}, {"k": "areamodel", "mode": "divide", "area": 8416, "b": 4, "a": "?", "answer": 2104}],
        [{"k": "column", "op": "÷", "a": "5,372", "b": 4, "layout": "short"}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": "5,372"}, {"k": "areamodel", "mode": "divide", "area": 5372, "b": 4, "a": "?", "answer": 1343}],
    ],
    "wedo": [
        [{"k": "column", "op": "÷", "a": "4,862", "b": 2, "layout": "short"}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": "4,862"}, {"k": "areamodel", "mode": "divide", "area": 4862, "b": 2, "a": "?", "answer": 2431}],
        [{"k": "column", "op": "÷", "a": "6,318", "b": 3, "layout": "short"}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": "6,318"}, {"k": "areamodel", "mode": "divide", "area": 6318, "b": 3, "a": "?", "answer": 2106}],
        [{"k": "column", "op": "÷", "a": "7,254", "b": 6, "layout": "short"}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": "7,254"}, {"k": "areamodel", "mode": "divide", "area": 7254, "b": 6, "a": "?", "answer": 1209}],
        [{"k": "column", "op": "÷", "a": "3,150", "b": 7, "layout": "short"}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": "3,150"}, {"k": "areamodel", "mode": "divide", "area": 3150, "b": 7, "a": "?", "answer": 450}],
    ],
    "youdo": [
        [{"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": "4,628"}, {"k": "areamodel", "mode": "divide", "area": 4628, "b": 2, "a": "?", "answer": 2314}, {"k": "column", "op": "÷", "a": "4,628", "b": 2, "layout": "short"}],
        [{"k": "column", "op": "÷", "a": "3,696", "b": 3, "layout": "short"}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": "3,696"}, {"k": "areamodel", "mode": "divide", "area": 3696, "b": 3, "a": "?", "answer": 1232}],
        [{"k": "column", "op": "÷", "a": "8,048", "b": 4, "layout": "short"}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": "8,048"}, {"k": "areamodel", "mode": "divide", "area": 8048, "b": 4, "a": "?", "answer": 2012}],
        [{"k": "column", "op": "÷", "a": "9,345", "b": 5, "layout": "short"}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": "9,345"}, {"k": "areamodel", "mode": "divide", "area": 9345, "b": 5, "a": "?", "answer": 1869}],
        [{"k": "column", "op": "÷", "a": "4,914", "b": 7, "layout": "short"}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": "4,914"}, {"k": "areamodel", "mode": "divide", "area": 4914, "b": 7, "a": "?", "answer": 702}],
        [{"k": "barmodel", "mode": "share", "total": 7365, "groups": 5, "each": "?", "answer": 1473}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": "7,365"}, {"k": "areamodel", "mode": "divide", "area": 7365, "b": 5, "a": "?", "answer": 1473}],
        [{"k": "column", "op": "÷", "a": "8,532", "b": 9, "layout": "short"}, {"k": "pvchart", "digits": "8,532"}, {"k": "areamodel", "mode": "divide", "area": 8532, "b": 9, "a": "?", "answer": 948}],
        [{"k": "column", "op": "×", "a": "1,045", "b": 6}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": "6,270"}, {"k": "areamodel", "a": 1045, "b": 6, "split": "place"}],
    ],
    "exit": [
        [{"k": "column", "op": "÷", "a": "6,115", "b": 5, "layout": "short"}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": "6,115"}, {"k": "areamodel", "mode": "divide", "area": 6115, "b": 5, "a": "?", "answer": 1223}],
        [{"k": "column", "op": "÷", "a": "9,306", "b": 3, "layout": "short"}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": "9,306"}, {"k": "areamodel", "mode": "divide", "area": 9306, "b": 3, "a": "?", "answer": 3102}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "array", "rows": 9, "cols": 6, "showTotal": True}, {"k": "array", "rows": 9, "cols": 6, "showTotal": True}),
        ([{"k": "sharemat", "total": 54, "groups": 6, "mode": "share", "answer": 9}, {"k": "barmodel", "mode": "share", "total": 54, "groups": 6, "each": "?", "answer": 9}], {"k": "barmodel", "mode": "share", "total": 54, "groups": 6, "each": "?", "answer": 9}),
        ({"k": "pvchart", "digits": 450}, {"k": "numberline", "from": 400, "to": 500, "step": 10, "marks": [450, 462]}),
        ({"k": "coins", "coins": [0.5, 0.5, 0.25, 0.05], "total": True}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": ["QR 0.50", "QR 0.50", "QR 0.25", "QR 0.05"]}),
    ],
    "prereq": [
        ([{"k": "sharemat", "total": 48, "groups": 4, "mode": "share", "answer": 12}, {"k": "barmodel", "mode": "share", "total": 480, "groups": 4, "each": "?", "answer": 120}], {"k": "barmodel", "mode": "share", "total": 480, "groups": 4, "each": "?", "answer": 120}),
        ({"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": "846"}, {"k": "barmodel", "mode": "share", "total": 846, "groups": 3, "each": "?", "answer": 282}),
        ({"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": "1,000"}, {"k": "numberline", "from": 1000, "to": 2000, "step": 100, "labels": "ends", "marks": [1000]}),
    ],
    "ido": [
        ({"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": "6,396"}, {"k": "barmodel", "mode": "share", "total": 6396, "groups": 3, "each": "?", "answer": 2132}),
        ({"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": "8,416"}, {"k": "barmodel", "mode": "share", "total": 8416, "groups": 4, "each": "?", "answer": 2104}),
        ({"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": "5,372"}, {"k": "barmodel", "mode": "share", "total": 5372, "groups": 4, "each": "?", "answer": 1343}),
    ],
    "wedo": [
        ({"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": "4,862"}, {"k": "barmodel", "mode": "share", "total": 4862, "groups": 2, "each": "?", "answer": 2431}),
        ({"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": "6,318"}, {"k": "barmodel", "mode": "share", "total": 6318, "groups": 3, "each": "?", "answer": 2106}),
        ({"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": "7,254"}, {"k": "barmodel", "mode": "share", "total": 7254, "groups": 6, "each": "?", "answer": 1209}),
        ({"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": "3,150"}, {"k": "barmodel", "mode": "share", "total": 3150, "groups": 7, "each": "?", "answer": 450}),
    ],
    "youdo": [
        ({"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": "4,628"}, {"k": "barmodel", "mode": "share", "total": 4628, "groups": 2, "each": "?", "answer": 2314}),
        ({"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": "3,696"}, {"k": "barmodel", "mode": "share", "total": 3696, "groups": 3, "each": "?", "answer": 1232}),
        ({"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": "8,048"}, {"k": "barmodel", "mode": "share", "total": 8048, "groups": 4, "each": "?", "answer": 2012}),
        ({"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": "9,345"}, {"k": "barmodel", "mode": "share", "total": 9345, "groups": 5, "each": "?", "answer": 1869}),
        ({"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": "4,914"}, {"k": "barmodel", "mode": "share", "total": 4914, "groups": 7, "each": "?", "answer": 702}),
        ({"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": "7,365"}, {"k": "barmodel", "mode": "share", "total": 7365, "groups": 5, "each": "?", "answer": 1473}),
        ({"k": "barmodel", "mode": "share", "total": 948, "groups": 4, "each": "?", "answer": 237}, {"k": "barmodel", "mode": "share", "total": 948, "groups": 4, "each": "?", "answer": 237}),
        ({"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": "6,270"}, {"k": "barmodel", "mode": "equal", "groups": 6, "each": 1045, "total": "?", "answer": 6270}),
    ],
    "exit": [
        ({"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": "6,115"}, {"k": "barmodel", "mode": "share", "total": 6115, "groups": 5, "each": "?", "answer": 1223}),
        ({"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": "9,306"}, {"k": "barmodel", "mode": "share", "total": 9306, "groups": 3, "each": "?", "answer": 3102}),
    ],
})
# ---- end best tools ----
