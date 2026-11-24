"""G3 · Understand the numerators of non-unit fractions.
Sources: WRM Y3 Spring Block 3 (Fractions) Step 3 teaching slides, worksheet, answers and its Guide D teaching guide
(Curriculum Hub). Pictures are redrawn: circles, bars and grids cut into equal parts with some parts shaded, blank
shapes to shade, and fraction cards. No comparing, no equivalence (W09)."""
from lessons import SBOX, BOX, choices, lines, _gd
from defs._w07_g3 import gshape, rparts, cparts, xeq, cards2, row, col, lab, says_t, C1, C2
from defs._g4_fractions import pies, barsm

FR = lambda fs=34: xeq([(None, None)], fs=fs, write=True)                     # a fraction to write
BAR = lambda d, k, w=360, h=60, write=False: barsm(d, k, n=1, w=w, h=h, write=write)
PIE = lambda d, k, r=62: pies(d, k, n=1, r=r)
GRID = lambda rows, cols, k, s=46: gshape([[(r, c)] for r in range(rows) for c in range(cols)], s=s, shade=range(k))
SENT = lambda: (f'<p class="frame">The whole is split into {BOX} equal parts.</p>'
                f'<p class="frame">{BOX} of the parts are shaded.</p>')

L = dict(
    id="G3_Understand_the_numerators_of_non_unit_fractions", warm_h=30, check_h=48,
    tools=["grid", "counters", "rod", "dots"],
    grade="Grade 3",
    title="Understand the numerators of non-unit fractions",
    ican="I can say what the numerator and the denominator of a fraction show.",
    ccss="2.G.A.3, 3.NF.A.1",
    wrm="WRM Year 3 · Spring Block 3 · Step 3",
    warm_domains=["Place value", "Add and subtract", "Times", "Data"],
    warm=[
        dict(low=dict(q=f'What is the value of the 3 in 836?<p class="big">{SBOX}</p>', a="30", slide="What is the value of the 3 in 836?"),
             high=dict(q=f'8 hundreds and 14 ones.<p class="big">{SBOX}</p>', a="814", slide="8 hundreds and 14 ones = ___")),
        dict(low=dict(q=f'<p class="big">49 + 36 = {SBOX}</p>', a="85", slide="49 + 36 = ___"),
             high=dict(q=f'<p class="big">703 − 256 = {SBOX}</p>', a="447", slide="703 − 256 = ___")),
        dict(low=dict(q=f'<p class="big">3 × 6 = {SBOX}</p>', a="18", slide="3 × 6 = ___"),
             high=dict(q=f'<p class="big">81 ÷ 9 = {SBOX}</p>', a="9", slide="81 ÷ 9 = ___")),
        dict(low=dict(q=f'How we come to school: bus 8, car 5. How many children in all?<p class="big">{SBOX}</p>', a="13",
                      slide="How we come to school: bus 8, car 5. How many children in all?"),
             high=dict(q=f'How we come to school: bus 12, car 9, walk 15. How many more walk than come by car?<p class="big">{SBOX}</p>', a="6",
                       slide="How we come to school: bus 12, car 9, walk 15. How many more walk than come by car?")),
    ],
    prereq=[
        dict(q=f'What fraction is shaded? {PIE(4, 1, r=46)}{FR(28)}', a="1/4", slide="What fraction is shaded?"),
        dict(q=f'How many equal parts? {BAR(6, 0, w=300, h=46)}<p class="big">{SBOX}</p>', a="6", slide="How many equal parts are in the bar?"),
        dict(q=f'Are the parts equal? {rparts([0.15, 0.5], w=240, h=70)}{choices(["Yes", "No"])}', a="No", slide="Are the parts equal?"),
    ],
    intro=dict(
        vocab=[("denominator", "the bottom number: how many equal parts in the whole"), ("numerator", "the top number: how many parts we count"),
               ("non-unit fraction", "the numerator is more than 1, like 3/5")],
        svg=col(BAR(5, 3, w=400, h=64), xeq([(3, 5)], fs=44), gap=10),
        rule="The denominator tells how many equal parts the whole is split into. The numerator tells how many of those parts we count.",
        stem="The whole is split into ___ equal parts. ___ of the parts are shaded. ___/___ is shaded.",
    ),
    ido=[
        dict(prompt="What fraction is shaded?", svg=PIE(3, 2, r=80), work=SENT() + FR(), a="3 equal parts. 2 are shaded. 2/3 is shaded.",
             notes="DO: Touch and count the parts: 1, 2, 3. SAY: 'The whole is split into 3 equal parts. 3 is the denominator.' Count the shaded parts: 1, 2. '2 of the parts are shaded. 2 is the numerator.' Write 2/3: 'two thirds'."),
        dict(prompt="What fraction is shaded?", svg=BAR(5, 2), work=SENT() + FR(), a="5 equal parts. 2 are shaded. 2/5 is shaded.",
             notes="THINK ALOUD: 'First I count ALL the equal parts: 5. That goes on the bottom.' 'Then I count the shaded parts: 2. That goes on the top.' Write 2/5. SAY: '2/5 is 2 lots of 1/5.'"),
        dict(prompt="Which are non-unit fractions?", svg=cards2([(1, 6), (4, 6), (1, 3), (5, 8)], fs=34, write=False, ch=100),
             work=choices(["1/6", "4/6", "1/3", "5/8"]), a="4/6 and 5/8",
             notes="SAY: 'A unit fraction has 1 on top: 1 part.' ASK for each card: 'Is the numerator 1?' 1/6: yes, unit. 4/6: no, non-unit. DEFINE: 'A non-unit fraction has a numerator more than 1.'"),
    ],
    wedo=[
        dict(prompt="What fraction is shaded?", svg=GRID(2, 2, 3, s=70), work=SENT() + FR(), a="4 equal parts. 3 are shaded. 3/4 is shaded.",
             notes="Partner A counts all the parts (denominator); partner B counts the shaded parts (numerator). Both say: '3 out of 4 equal parts are shaded. 3/4 is shaded.'"),
        dict(prompt="Shade 3/8 of the bar.", svg=BAR(8, 0, w=440, write=True), a="Any 3 of the 8 parts shaded.",
             notes="ASK: 'What does the 8 tell us?' (8 equal parts: the bar already has them.) 'What does the 3 tell us?' (Shade 3 parts.) Partners check: count the shaded parts."),
        dict(prompt="Complete the sentence.", svg=BAR(4, 3, w=360),
             work=f'<p class="frame">3/4 is {BOX} lots of 1/4.</p>', a="3",
             notes="Point to each shaded part: 'This is 1/4. This is 1/4. This is 1/4.' Count: 1 quarter, 2 quarters, 3 quarters. SAY: '3/4 is 3 lots of 1/4. The numerator counts the parts.'"),
        dict(prompt="Circle the non-unit fraction in each pair.", svg="",
             work=choices(["1/3", "2/3"]) + choices(["5/9", "1/9"]) + choices(["1/2", "7/10"]), a="2/3, 5/9, 7/10",
             notes="ASK each time: 'Which numerator is more than 1?' Chorus the answer. Watch for students who pick the larger denominator."),
    ],
    youdo=[
        dict(stars=1, prompt="Complete the sentences.", svg=BAR(4, 3, w=360),
             work=f'<p class="frame">{BOX} out of {BOX} equal parts are shaded.</p><p class="frame">{BOX} is shaded. {BOX} is not shaded.</p>',
             a="3 out of 4. 3/4 is shaded. 1/4 is not shaded."),
        dict(stars=1, prompt="What fraction of each shape is shaded?",
             svg=row(col(PIE(5, 2, r=54), FR(30), gap=6), col(BAR(6, 5, w=200, h=54), FR(30), gap=6), col(GRID(3, 3, 4, s=34), FR(30), gap=6), gap=30),
             a="2/5, 5/6, 4/9"),
        dict(stars=1, prompt="Shade 2/5 of each shape.", svg=row(BAR(5, 0, w=280, h=60, write=True), cparts([0, 0.2, 0.4, 0.6, 0.8], r=62, write=True), gap=40),
             a="Any 2 of the 5 parts shaded in each shape."),
        dict(stars=2, prompt="Circle all the non-unit fractions.", svg=cards2([(1, 7), (4, 7), (1, 2), (3, 10), (1, 9), (6, 9)], fs=32, write=False, ch=96),
             work=choices(["1/7", "4/7", "1/2", "3/10", "1/9", "6/9"]), a="4/7, 3/10 and 6/9"),
        dict(stars=2, prompt="Complete.", svg=col(xeq([(4, 5), "=", "box", "lots of", (1, 5)], fs=32), xeq([(None, None), "=", "3 lots of", (1, 8)], fs=32),
                                                xeq([(2, 7), "=", "2 lots of", (1, None)], fs=32), gap=14),
             a="4/5 = 4 lots of 1/5. 3/8 = 3 lots of 1/8. 2/7 = 2 lots of 1/7."),
        dict(stars=2, prompt="The denominator is 6. Write a unit fraction and a non-unit fraction.", svg="",
             work=f'<p class="frame">Unit fraction: {BOX}</p><p class="frame">Non-unit fraction: {BOX}</p>',
             a="Unit: 1/6. Non-unit: any of 2/6, 3/6, 4/6, 5/6 (or 6/6)."),
        dict(stars=3, prompt="Rosie says 3/5. Whitney says 3/8. Dexter says 5/8. Who is right? What fraction is shaded?", svg=BAR(8, 3, w=440),
             work=choices(["Rosie", "Whitney", "Dexter"]) + f'<p class="frame">Explain one mistake.</p>{lines(1)}',
             a="Whitney: 3/8. Rosie used the unshaded parts as the denominator. Dexter counted the parts not shaded."),
        dict(stars=3, prompt="Write the fraction shaded. What is the same? What is different?", svg=row(col(PIE(6, 3, r=60), FR(30), gap=6), col(PIE(4, 3, r=60), FR(30), gap=6), gap=50),
             work=f'<p class="frame">The same: {BOX}</p><p class="frame">Different: {BOX}</p>',
             a="3/6 and 3/4. Same: 3 parts shaded (numerator 3). Different: the circles have 6 and 4 equal parts (denominators)."),
    ],
    exit=[
        dict(wide=True, prompt="A shape has 5 equal parts. 3 parts are shaded. What fraction is shaded?", svg=BAR(5, 3, w=320, h=56), work="", a="3/5"),
        dict(wide=True, prompt="5/6 is ___ lots of 1/6.", svg="", work="", a="5"),
    ],
)

# ---------- Guide D (WRM Y3 Spring Block 3 Step 3), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y3 · Spring · Block 3 · Step 3 · Understand the numerators of non-unit fractions"
L["guide_url"] = "https://drive.google.com/file/d/1botxyV4G63gFWpusTvpJStqteRiBy-Ce/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>The denominator is the number of equal parts in the whole; the numerator is how many of those parts we count: “___ out of ___ equal parts are shaded.”</p>
<div class="dnm"><b>Do not miss:</b> the denominator counts ALL the equal parts, shaded and not shaded. A non-unit fraction has a numerator more than 1, and it is that many lots of the unit fraction.</div>
<h4>Key model</h4><p>Circles, bars and grids cut into equal parts, some shaded. Count all the parts, then the shaded parts.</p>
<h4>Avoid</h4><p>Comparing fractions or equivalence (W09). Do not call the numerator “the shaded number”: it is the number of parts we count.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>Students do one side: ★ Try this or ★★ Challenge. 4 minutes. Rotate: place value, add and subtract, times, data.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Name a unit fraction: 1/4.</li><li>Count equal parts: 6.</li><li>Equal or not equal: No.</li></ul>
<div class="dnm"><b>Gate:</b> if students cannot name 1/4 or count the parts, review unit fractions with folded paper strips before the lesson.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>denominator</b> = the bottom number: equal parts in the whole</li><li><b>numerator</b> = the top number: parts we count</li><li><b>non-unit fraction</b> = numerator more than 1</li></ul>
<h4>Teacher words</h4><ul><li>“How many equal parts in all? That is the denominator.”</li><li>“How many are shaded? That is the numerator.”</li><li>“3/5 is 3 lots of 1/5.”</li></ul>
<h4>Routine</h4><p>Count all the parts (bottom), count the shaded parts (top), say the stem, write the fraction.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>A circle in 3 with 2 shaded: 2/3.</li><li>A bar in 5 with 2 shaded: 2/5 = 2 lots of 1/5.</li><li>Sort unit and non-unit fractions.</li></ol>
<h4>Watch for</h4><ul><li><b>Writing 2/1 (shaded over unshaded):</b> “The bottom counts ALL the parts.”</li><li><b>Fraction upside down:</b> “All the parts go on the bottom.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A counts all the parts (denominator), partner B counts the shaded parts (numerator); both say the stem.</p>
<h4>Watch for</h4><ul><li><b>Shading 8 parts for 3/8:</b> “The 8 is the parts in the whole. Shade 3.”</li><li><b>Choosing the larger denominator as non-unit:</b> “Look at the TOP number.”</li></ul>
<h4>If stuck</h4><p>Use a paper strip folded into 4; colour one part at a time and count: 1 quarter, 2 quarters, 3 quarters.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Fraction strips on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: count all parts, count shaded parts, write the fraction. Leave the ★★★ problems until the routine is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>5 equal parts, 3 shaded: 3/5. Shows: reads both numbers.</li><li>5/6 is 5 lots of 1/6. Shows: the numerator counts unit parts.</li></ul>
<h4>Show call</h4><p>A bar of 7 equal parts with 2 shaded. Sam writes 2/5. Lina writes 2/7. “Who is right?” (Lina. Sam used only the parts not shaded for the bottom.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (one side) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“The whole is split into ___ equal parts. ___ of the parts are shaded.” “___/___ is ___ lots of 1/___.”</p><h4>Support</h4><p>Fraction strips, paper circles, coloured pencils.</p>""",
}
L["warm_guide"] = _gd(point="Warm-up is review, not new learning. Students choose one side.", tier2="Read the ★ questions aloud. Use base 10 blocks for the place value row.")
L["learn_guide"] = _gd(point="Denominator: all the equal parts. Numerator: the parts we count.",
                       ell="Pre-teach 3 words with gestures: denominator (point down, sweep the whole shape), numerator (point up, tap the shaded parts), non-unit.",
                       student="“The whole is split into ___ equal parts. ___ of the parts are shaded.” Rehearse: choral, partner, alone.",
                       tier2="Fold and colour paper strips; label the top and bottom numbers in two colours.")
for p, g in zip(L["prereq"], [
    _gd(point="Name a unit fraction.", say="“1 of 4 equal parts.”", ell="Frame: “1/___ is shaded.”",
        tier2="Fold a paper circle into 4.", watch="Writing 1/3 (counts the white parts). Response: “Count ALL the parts.”"),
    _gd(point="Count the equal parts in a bar.", say="“Touch each part.”", ell="Frame: “There are ___ equal parts.”",
        tier2="Touch and count with a finger.", watch="Counting the lines (5). Response: “Count the spaces.”"),
    _gd(point="Fractions need equal parts.", say="“Same size?”", ell="Forced choice: “equal or not equal?”",
        tier2="Cut paper strips and compare.", watch="Saying yes (counts 3 parts). Response: “Are they the same size?”",
        stuck="Gate: if equal parts are not secure, revisit them before the lesson."),
]): p["guide"] = g
for p, g in zip(L["ido"], [
    _gd(point="Denominator = all the parts; numerator = shaded parts.", say="“3 equal parts. 2 are shaded.”", student="“2/3 is shaded.”",
        ell="Point to each part as you count; students echo.", tier2="Colour a paper circle in 3.",
        watch="Writing 2/1 (shaded over unshaded). Response: “The bottom counts ALL the parts.”"),
    _gd(point="2/5 is 2 lots of 1/5.", say="“Count all the parts first.”", student="“2 out of 5 equal parts are shaded.”",
        ell="Frame: “___ out of ___ equal parts.”", tier2="Use a 5-part fraction strip.",
        watch="Writing 5/2 (upside down). Response: “All the parts go on the bottom.”"),
    _gd(point="Non-unit fraction: numerator more than 1.", say="“Is the top number 1?”", student="“4/6 is a non-unit fraction.”",
        ell="Forced choice: “unit or non-unit?”", tier2="Underline the numerator in red.",
        watch="Choosing 5/8 only (looks at the denominator). Response: “Look at the TOP number.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="3 of 4 equal squares: 3/4.", say="“All the parts, then the shaded parts.”", student="“3 out of 4 equal parts are shaded.”",
        ell="Partners say the stem together.", tier2="Cover the shaded squares with counters.",
        watch="Writing 3/1. Response: “How many parts in the WHOLE square?”"),
    _gd(point="Shade from a fraction: the numerator says how many.", say="“The bar has 8 parts. Shade 3.”", student="“I shaded 3 of the 8 parts.”",
        ell="Frame: “I shaded ___ parts.”", tier2="Put 3 counters on the bar first.",
        watch="Shading 8 parts. Response: “The 8 is already there. Shade the top number.”"),
    _gd(point="3/4 is 3 lots of 1/4.", say="“1 quarter, 2 quarters, 3 quarters.”", student="“3/4 is 3 lots of 1/4.”",
        ell="Chorus the count in quarters.", tier2="Put one counter on each quarter as you count.",
        watch="Writing 4. Response: “How many SHADED quarters?”"),
    _gd(point="Spot non-unit fractions.", say="“Which top number is more than 1?”", student="“2/3 is non-unit.”",
        ell="Point and say: “unit” or “non-unit”.", tier2="Cover the denominator with a finger.",
        watch="Picking 1/9 over 5/9. Response: “Look at the numerator.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="Read a bar: 3/4 shaded, 1/4 not shaded.",
        steps="1. Count all the parts: 4. 2. Count the shaded: 3. 3. Write 3/4. 4. Count the white: 1/4.",
        tell="“All the parts go on the bottom.”", ell="Frame: “___ out of ___ equal parts.”",
        tier2="Touch and count the parts.", watch="Writing 3/1 for shaded. Response: “Bottom = all parts.”"),
    _gd(point="Name the fraction in three models.",
        steps="1. Count all the parts. 2. Count the shaded parts. 3. Write top and bottom.",
        tell="“Bottom first: count everything.”", ell="Frame: “___/___ is shaded.”",
        tier2="Do the bar first, then the circle, then the grid.", watch="Grid: 4/5 (unshaded as bottom). Response: “Count all 9 squares.”"),
    _gd(point="Shade a fraction in two shapes.",
        steps="1. Count the parts: 5. 2. Shade 2 parts. 3. Count to check.",
        tell="“The top number says how many to shade.”", ell="Frame: “I shaded ___ of ___ parts.”",
        tier2="Put 2 counters on first.", watch="Shading 5. Response: “The 5 is the whole. Shade 2.”"),
    _gd(point="★★ Sort non-unit fractions.",
        steps="1. Look at each numerator. 2. More than 1? Circle it.",
        tell="“Only look at the top.”", ell="Point and say “unit” or “non-unit”.",
        tier2="Cover the bottom numbers.", watch="Circling 1/2 or missing 3/10. Response: “Is the top 1?”"),
    _gd(point="★★ A non-unit fraction is lots of a unit fraction.",
        steps="1. The numerator is the number of lots. 2. The denominator stays the same.",
        tell="“4/5 is 4 lots of 1/5.”", ell="Frame: “___ lots of 1/___.”",
        tier2="Build with fraction strips.", watch="Box 3: writing 2. Response: “2 lots of what size part?”"),
    _gd(point="★★ Make unit and non-unit fractions.",
        steps="1. Bottom is 6. 2. Unit: top is 1. 3. Non-unit: top is more than 1.",
        tell="“Choose the top number.”", ell="Frame: “Unit: 1/6. Non-unit: ___/6.”",
        tier2="Use a 6-part strip; shade 1, then more.", watch="Writing 6/1. Response: “The 6 goes on the bottom.”"),
    _gd(point="★★★ Find the right fraction and explain an error.", student="“Whitney is right. There are 8 equal parts and 3 are shaded.”",
        steps="1. Count all the parts: 8. 2. Count the shaded: 3. 3. Check each child.",
        tell="“Which child counted ALL the parts?”", ell="Frame: “___ is right because ___.”",
        tier2="Label each part S or W.", watch="Choosing Rosie. Response: “Is the whole 5 parts or 8 parts?”",
        reveals="Whether the student knows the denominator counts all the parts. Skip if overloaded."),
    _gd(point="★★★ Same numerator, different denominators.", student="“Both have 3 shaded parts. The parts are different sizes.”",
        steps="1. Write each fraction. 2. Same top: 3. 3. Different bottom: 6 and 4.",
        tell="“Look at the top numbers, then the bottom numbers.”", ell="Frame: “The same: ___. Different: ___.”",
        tier2="Point to the numerators, then the denominators.", watch="Saying they are equal. Response: “Same number of parts shaded. Are the parts the same size?”",
        reveals="Reads the numerator and denominator separately. No comparing today."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="Name a non-unit fraction.", ell="Read the task aloud once.", tier2="Picture on the sheet; no prompting.",
        watch="Writing 3/2 or 5/3. Note it for tomorrow.", reveals="Reads numerator and denominator."),
    _gd(point="Numerator = number of unit parts.", ell="Read the task aloud once.", tier2="No adult prompting.",
        watch="Writing 6. Note it for tomorrow.", reveals="5/6 is 5 lots of 1/6."),
]): p["guide"] = g
