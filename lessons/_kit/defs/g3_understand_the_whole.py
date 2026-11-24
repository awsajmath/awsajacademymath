"""G3 · Understand the whole.
Sources: WRM Y4 Spring Block 3 (Fractions) Step 1 teaching slides, worksheet, answers and its Guide D teaching guide
(Curriculum Hub). Pictures are redrawn: bars, circles and grids cut into equal parts, shapes with equal and unequal
parts, a bar under a paint spill. Grade 3 focus: the number of equal parts in 1 whole, the unit fraction, and the
parts that make 1 whole (3/7 and 4/7 make 1). No improper fractions beyond n/n = 1, no comparing (W09)."""
from lessons import SBOX, BOX, choices, lines, _gd
from defs._w07_g3 import gshape, rparts, cparts, hexparts, triparts, paint_bar, xeq, row, col, lab, C1
from defs._g4_fractions import pies, barsm

FR = lambda fs=34: xeq([(None, None)], fs=fs, write=True)
BAR = lambda d, k, w=380, h=60, write=False: barsm(d, k, n=1, w=w, h=h, write=write)
GRID = lambda rows, cols, k=0, s=46: gshape([[(r, c)] for r in range(rows) for c in range(cols)], s=s, shade=range(k))
WH = lambda: (f'<p class="frame">There are {BOX} equal parts in 1 whole.</p>'
              + xeq(["Each part is", (None, None)], fs=26, write=True))
SN = lambda: xeq(["Shaded:", (None, None), "   Not shaded:", (None, None)], fs=26, write=True)

L = dict(
    id="G3_Understand_the_whole", warm_h=30, check_h=48,
    tools=["grid", "counters", "rod", "dots"],
    grade="Grade 3",
    title="Understand the whole",
    ican="I can say how many equal parts make 1 whole and find the parts needed to make 1 whole.",
    ccss="3.NF.A.1",
    wrm="WRM Year 4 · Spring Block 3 · Step 1",
    warm_domains=["Money", "Add and subtract", "Times", "Time"],
    warm=[
        dict(low=dict(q=f'5 dimes and 4 pennies.<p class="big">{SBOX} ¢</p>', a="54¢", slide="5 dimes and 4 pennies = ___ cents"),
             high=dict(q=f'Which is more money: 3 quarters or 8 dimes?{choices(["3 quarters", "8 dimes"])}', a="8 dimes (80¢ is more than 75¢)",
                       slide="Which is more money: 3 quarters or 8 dimes?")),
        dict(low=dict(q=f'<p class="big">27 + 44 = {SBOX}</p>', a="71", slide="27 + 44 = ___"),
             high=dict(q=f'<p class="big">415 + 286 = {SBOX}</p>', a="701", slide="415 + 286 = ___")),
        dict(low=dict(q=f'<p class="big">28 ÷ 7 = {SBOX}</p>', a="4", slide="28 ÷ 7 = ___"),
             high=dict(q=f'A box holds 8 eggs. How many eggs are in 7 boxes?<p class="big">{SBOX}</p>', a="56", slide="A box holds 8 eggs. How many eggs are in 7 boxes?")),
        dict(low=dict(q=f'The hour hand is just past 4. The minute hand points to 3. It is<p class="big">4:{SBOX}</p>', a="15",
                      slide="The hour hand is just past 4. The minute hand points to 3. It is 4:___"),
             high=dict(q=f'The hour hand is just before 9. The minute hand points to 11. It is<p class="big">8:{SBOX}</p>', a="55",
                       slide="The hour hand is just before 9. The minute hand points to 11. It is 8:___")),
    ],
    prereq=[
        dict(q=f'What fraction is shaded? {BAR(5, 2, w=280, h=46)}{FR(28)}', a="2/5", slide="What fraction is shaded?"),
        dict(q=f'Which is a unit fraction? {choices(["1/6", "4/6"])}', a="1/6", slide="Which is a unit fraction: 1/6 or 4/6?"),
        dict(q=f'Are the parts equal? {cparts([0, 0.3, 0.55], r=50)}{choices(["Yes", "No"])}', a="No", slide="Are the parts of the circle equal?"),
    ],
    intro=dict(
        vocab=[("whole", "all of the shape: every part together"), ("equal parts", "parts that are the same size"),
               ("unit fraction", "1 equal part of the whole, like 1/6")],
        svg=col(BAR(6, 6, w=420, h=60), xeq([(6, 6), "=", "1 whole"], fs=40), gap=10),
        rule="The denominator tells how many equal parts make 1 whole. When all the parts are there, we have 1 whole: 6/6 = 1.",
        stem="There are ___ equal parts in 1 whole. Each part is 1/___.",
    ),
    ido=[
        dict(prompt="How many equal parts make the whole? What is each part?", svg=BAR(4, 0, w=380), work=WH(), a="4 equal parts. Each part is 1/4.",
             notes="DO: Run a finger along the whole bar: 'This is 1 whole.' Touch and count the parts: 1, 2, 3, 4. SAY: 'There are 4 equal parts in 1 whole. Each part is 1/4.' 'So 4/4 is 1 whole.'"),
        dict(prompt="How many equal parts make the whole? What is each part?", svg=cparts([k / 8 for k in range(8)], r=80), work=WH(), a="8 equal parts. Each part is 1/8.",
             notes="THINK ALOUD: 'I put a dot in each part so I do not count twice.' Count: 8. SAY: 'There are 8 equal parts in 1 whole. Each part is 1/8. 8/8 is 1 whole.'"),
        dict(prompt="What fraction is shaded? What fraction is not shaded?", svg=BAR(5, 3),
             work=SN(),
             a="3/5 shaded, 2/5 not shaded. 3/5 and 2/5 make 1 whole.",
             notes="SAY: '5 equal parts in the whole.' Count the shaded: 3/5. Count the white: 2/5. 'Together they are all 5 parts: 3/5 and 2/5 make 1 whole.' Write 3/5 + 2/5 = 1."),
    ],
    wedo=[
        dict(prompt="Which shapes are split into equal parts?",
             svg=row(lab(GRID(2, 3, s=40), "A"), lab(cparts([0, 0.4, 0.7], r=52), "B"), lab(hexparts(r=58, n=3), "C"), lab(rparts([0.15, 0.5, 0.7], w=140, h=80), "D"), gap=22),
             work=choices(["A", "B", "C", "D"]), a="A and C",
             notes="Partners look at one shape at a time: 'Are the parts the same size?' A: 6 equal squares. C: 3 equal rhombuses. B and D: parts of different sizes. Only A and C show equal parts of a whole."),
        dict(prompt="Shade more parts to make 1 whole.", svg=BAR(7, 3, w=420, write=True),
             work=xeq([(3, 7), "+", (None, 7), "=", "1"], fs=32, write=True), a="Shade 4 more parts. 3/7 + 4/7 = 1",
             notes="ASK: 'How many parts make the whole?' (7.) 'How many are shaded?' (3.) 'How many more to make 7?' (4.) SAY: '3/7 and 4/7 make 1 whole.'"),
        dict(prompt="All the parts are shaded. Complete.", svg=BAR(10, 10, w=440),
             work=xeq([(None, None), "=", "box", "whole"], fs=32, write=True), a="10/10 = 1 whole",
             notes="Partner A counts the parts: 10. Partner B counts the shaded parts: 10. SAY: '10 out of 10 equal parts. 10/10 is 1 whole.'"),
        dict(prompt="Tiny says, “This shape shows quarters because it has 4 parts.” Is Tiny right?", svg=rparts([0.1, 0.4, 0.6], w=360, h=100),
             work=choices(["Yes", "No"]) + f'<p class="frame">The parts are not {BOX}.</p>', a="No. The parts are not equal, so they are not quarters.",
             notes="ASK: 'How many parts?' (4.) 'Are they equal?' (No.) SAY: 'Quarters are 4 EQUAL parts of 1 whole.' Thumbs up or down, then the reason."),
    ],
    youdo=[
        dict(stars=1, prompt="How many equal parts make the whole? What is each part?", svg=BAR(6, 0, w=380), work=WH(), a="6 equal parts. Each part is 1/6."),
        dict(stars=1, prompt="How many equal parts make the whole? What is each part?", svg=GRID(3, 3, s=46), work=WH(), a="9 equal parts. Each part is 1/9."),
        dict(stars=1, prompt="Which shapes are split into equal parts?",
             svg=row(lab(cparts([0, 1 / 3, 2 / 3], r=52), "A"), lab(rparts([0.18, 0.4], w=140, h=80), "B"), lab(GRID(2, 2, s=48), "C"), lab(triparts(0.35, w=120, h=100), "D"), gap=22),
             work=choices(["A", "B", "C", "D"]), a="A and C"),
        dict(stars=2, prompt="What fraction is shaded? What fraction is not shaded?", svg=BAR(9, 4, w=450),
             work=SN(),
             a="4/9 shaded, 5/9 not shaded."),
        dict(stars=2, prompt="Shade more parts to make 1 whole.", svg=BAR(8, 5, w=440, write=True),
             work=xeq([(5, 8), "+", (None, None), "=", "1"], fs=32, write=True), a="Shade 3 more. 5/8 + 3/8 = 1"),
        dict(stars=2, prompt="Complete to make 1 whole.",
             svg=col(xeq([(2, 7), "+", (None, None), "=", "1"], fs=32), xeq([(None, None), "+", (4, 10), "=", "1"], fs=32),
                     xeq(["1", "=", (7, 12), "+", (None, None)], fs=32), gap=12),
             a="5/7, 6/10, 5/12"),
        dict(stars=3, prompt="The bar has 6 equal parts. Paint covers some parts. What fraction of the bar could be shaded?", svg=paint_bar(6, {0}, {1, 2, 3}),
             work=f'<p class="frame">It could be {BOX}, {BOX}, {BOX} or {BOX}.</p>', a="1/6, 2/6, 3/6 or 4/6"),
        dict(stars=3, prompt="Eva says, “4/4 is less than 1 whole.” Do you agree?", svg=BAR(4, 4, w=320),
             work=choices(["Agree", "Disagree"]) + f'<p class="frame">I know because</p>{lines(1)}', a="Disagree. 4/4 is all 4 parts: 1 whole."),
    ],
    exit=[
        dict(wide=True, prompt="A whole is split into 5 equal parts. What fraction is each part?", svg="", work="", a="1/5"),
        dict(wide=True, prompt="A bar has 10 equal parts. 6 parts are shaded. What fraction is shaded? How many more parts make 1 whole?", svg=BAR(10, 6, w=400, h=50),
             work="", a="6/10. 4 more parts (4/10)."),
    ],
)

# ---------- Guide D (WRM Y4 Spring Block 3 Step 1), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y4 · Spring · Block 3 · Step 1 · Understand the whole"
L["guide_url"] = "https://drive.google.com/file/d/12ToGfo08ejzv2lbjKWFd4OOZUpoDqepn/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>The denominator tells how many equal parts make 1 whole, and the parts of a whole add up to 1: “There are ___ equal parts in 1 whole. Each part is 1/___.”</p>
<div class="dnm"><b>Do not miss:</b> parts must be equal to name a fraction. When all the parts are there, it is 1 whole: 6/6 = 1. The shaded and unshaded parts together make the whole.</div>
<h4>Key model</h4><p>Bars, circles and grids cut into equal parts. Count the parts in the whole, then the shaded parts.</p>
<h4>Avoid</h4><p>Improper fractions greater than 1 and comparing fractions (W09). Do not accept “4 parts, so quarters” without checking the parts are equal.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>Students do one side: ★ Try this or ★★ Challenge. 4 minutes. Rotate: money, add and subtract, times, time.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Name a fraction: 2/5.</li><li>Unit fraction: 1/6.</li><li>Equal parts: No.</li></ul>
<div class="dnm"><b>Gate:</b> if students cannot read 2/5, review numerator and denominator with a fraction strip before the lesson.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>whole</b> = all of the shape, every part</li><li><b>equal parts</b> = the same size</li><li><b>unit fraction</b> = 1 equal part, like 1/6</li></ul>
<h4>Teacher words</h4><ul><li>“How many equal parts make 1 whole?”</li><li>“All the parts: that is 1 whole.”</li><li>“How many more parts make the whole?”</li></ul>
<h4>Routine</h4><p>Check the parts are equal, count the parts in the whole, name each part, then find what makes 1 whole.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>A bar in 4: each part 1/4.</li><li>A circle in 8: each part 1/8.</li><li>3/5 shaded and 2/5 not: together 1 whole.</li></ol>
<h4>Watch for</h4><ul><li><b>Counting lines, not parts:</b> “Count the spaces.”</li><li><b>Writing 3/2 (shaded over white):</b> “The bottom is ALL the parts in the whole.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A counts the parts in the whole, partner B counts the shaded parts; both say how many more make 1 whole.</p>
<h4>Watch for</h4><ul><li><b>Shading 7 more for 3/7:</b> “The whole is 7 parts. 3 are done. How many more?”</li><li><b>Calling unequal parts quarters:</b> “Quarters are 4 EQUAL parts.”</li></ul>
<h4>If stuck</h4><p>Use a paper strip folded into equal parts. Colour, then count the white parts left.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Fraction strips on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: count the parts in 1 whole, name the unit fraction, find what makes 1. Leave the ★★★ problems until that is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>5 equal parts: each is 1/5. Shows: the unit fraction of a whole.</li><li>6/10 shaded, 4 more parts make 1. Shows: parts that make the whole.</li></ul>
<h4>Show call</h4><p>Kim shades 11 parts of a bar of 12 equal parts. Ben says, “Kim needs 1/11 more to make 1 whole.” “Is Ben right?” (No. 1/12 more: 11/12 and 1/12 make 1.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (one side) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“There are ___ equal parts in 1 whole. Each part is 1/___.” “___ and ___ make 1 whole.”</p><h4>Support</h4><p>Fraction strips, paper circles, coloured pencils.</p>""",
}
L["warm_guide"] = _gd(point="Warm-up is review, not new learning. Students choose one side.", tier2="Read the ★ questions aloud. Have real coins and a clock face with hands.")
L["learn_guide"] = _gd(point="The denominator is the number of equal parts in 1 whole. All the parts make 1.",
                       ell="Pre-teach 3 words with gestures: whole (circle both arms), equal parts (two hands the same height), unit fraction (hold up 1 finger).",
                       student="“There are ___ equal parts in 1 whole. Each part is 1/___.” Rehearse: choral, partner, alone.",
                       tier2="Fold a paper strip into 6; label each part 1/6, then count 1/6, 2/6 ... 6/6 = 1 whole.")
for p, g in zip(L["prereq"], [
    _gd(point="Read a fraction.", say="“All the parts on the bottom.”", ell="Frame: “___/___ is shaded.”",
        tier2="Touch and count the parts.", watch="Writing 2/3. Response: “Count ALL the parts.”"),
    _gd(point="Unit fraction: numerator 1.", say="“Which top number is 1?”", ell="Forced choice: “1/6 or 4/6?”",
        tier2="Cover the bottom number.", watch="Choosing 4/6. Response: “A unit fraction is 1 part.”"),
    _gd(point="Fractions need equal parts.", say="“Same size?”", ell="Forced choice: “equal or not equal?”",
        tier2="Trace a part and lay it on another.", watch="Saying yes (3 parts). Response: “Are they the same size?”",
        stuck="Gate: if equal parts are not secure, fold paper shapes first."),
]): p["guide"] = g
for p, g in zip(L["ido"], [
    _gd(point="4 equal parts in 1 whole: each is 1/4.", say="“This is 1 whole. Count the parts.”", student="“There are 4 equal parts in 1 whole. Each part is 1/4.”",
        ell="Point to each part; students echo.", tier2="Fold a paper strip into 4.",
        watch="Saying 5 (counts the lines). Response: “Count the spaces.”"),
    _gd(point="8 equal parts: each is 1/8.", say="“Dot each part as I count.”", student="“Each part is 1/8.”",
        ell="Frame: “Each part is 1/___.”", tier2="Put a counter in each part.",
        watch="Counting a part twice. Response: “Dot each part once.”"),
    _gd(point="Shaded and unshaded parts make 1 whole.", say="“3/5 and 2/5 make 1 whole.”", student="“3/5 is shaded. 2/5 is not shaded.”",
        ell="Frame: “___ is shaded. ___ is not shaded.”", tier2="Colour 3 parts of a 5-part strip.",
        watch="Writing 3/2. Response: “The bottom is all the parts.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="Equal parts first.", say="“Same size? Look at each shape.”", student="“A and C have equal parts.”",
        ell="Forced choice for each: “equal or not equal?”", tier2="Use pattern blocks for C: 3 rhombuses cover a hexagon.",
        watch="Choosing D (4 parts look tidy). Response: “Are the parts the same size?”"),
    _gd(point="Find the parts that make 1 whole.", say="“7 parts in the whole. 3 are shaded.”", student="“3/7 and 4/7 make 1 whole.”",
        ell="Frame: “___ and ___ make 1 whole.”", tier2="Count on from 3 to 7 on fingers.",
        watch="Shading 7 more. Response: “How many are left white?”"),
    _gd(point="All the parts: 10/10 = 1.", say="“10 out of 10 equal parts.”", student="“10/10 is 1 whole.”",
        ell="Chorus: “10/10 is 1 whole.”", tier2="Count the parts with a finger.",
        watch="Writing 10 wholes. Response: “Is it one bar or ten bars?”"),
    _gd(point="4 parts is not quarters unless they are equal.", say="“4 parts. Same size?”", student="“No. The parts are not equal.”",
        ell="Thumbs up or down, then the stem.", tier2="Trace one part and compare.",
        watch="Agreeing with Tiny. Response: “Quarters are 4 EQUAL parts.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="6 equal parts in 1 whole: each is 1/6.",
        steps="1. Count the parts: 6. 2. Each part is 1/6.",
        tell="“Count the spaces, not the lines.”", ell="Frame: “There are ___ equal parts.”",
        tier2="Touch and count.", watch="Writing 7 (lines). Response: “Count the spaces.”"),
    _gd(point="9 equal squares: each is 1/9.",
        steps="1. Count the squares: 3 rows of 3 = 9. 2. Each square is 1/9.",
        tell="“3 rows of 3.”", ell="Frame: “Each part is 1/___.”",
        tier2="Put a counter on each square.", watch="Writing 1/3 (counts a row). Response: “Count ALL the squares.”"),
    _gd(point="Only equal parts name a fraction.",
        steps="1. One shape at a time. 2. Same size? 3. Circle the letter if yes.",
        tell="“Equal parts: the same size.”", ell="Forced choice: “equal or not equal?”",
        tier2="Trace a part and lay it on another.", watch="Choosing D. Response: “Is the line in the middle?”"),
    _gd(point="★★ Shaded and not shaded parts of 1 whole.",
        steps="1. Count all the parts: 9. 2. Shaded: 4/9. 3. Not shaded: 5/9.",
        tell="“Both fractions have the same bottom.”", ell="Frame: “___ is shaded. ___ is not shaded.”",
        tier2="Count the white parts with a finger.", watch="Writing 5/4. Response: “The bottom is all 9 parts.”"),
    _gd(point="★★ Shade to make 1 whole.",
        steps="1. 8 parts in the whole. 2. 5 shaded. 3. Shade 3 more. 4. 5/8 + 3/8 = 1.",
        tell="“How many parts are still white?”", ell="Frame: “I shade ___ more parts.”",
        tier2="Count on from 5 to 8.", watch="Writing 3/5. Response: “The parts are eighths.”"),
    _gd(point="★★ Missing part of 1 whole.",
        steps="1. The denominator stays the same. 2. How many more parts make the denominator?",
        tell="“2 and what make 7?”", ell="Frame: “___ and ___ make 1 whole.”",
        tier2="Draw a bar for each one.", watch="Writing 5/5 for the first. Response: “Same size parts: sevenths.”"),
    _gd(point="★★★ Reason about hidden parts.", student="“It could be 1/6, 2/6, 3/6 or 4/6.”",
        steps="1. 1 part shows shaded. 2. 3 parts are hidden. 3. 0, 1, 2 or 3 of them could be shaded.",
        tell="“What if none of the hidden parts are shaded? What if all of them are?”", ell="Frame: “It could be ___.”",
        tier2="Cover a 6-part strip with paper and lift it to try each case.",
        watch="Giving one answer. Response: “Could it be another fraction?”", reveals="Reasons about all the parts of the whole. Skip if overloaded."),
    _gd(point="★★★ n/n is 1 whole.", student="“I disagree. 4/4 is all 4 parts, so it is 1 whole.”",
        steps="1. Count the parts: 4. 2. Count the shaded: 4. 3. All the parts: 1 whole.",
        tell="“Are any parts missing?”", ell="Frame: “I disagree because ___.”",
        tier2="Colour all 4 parts of a strip.", watch="Agreeing (4/4 is a fraction, so less than 1). Response: “Is any of the bar white?”",
        reveals="Knows that all the equal parts make 1 whole."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="Unit fraction of a whole.", ell="Read the task aloud once.", tier2="No adult prompting.",
        watch="Writing 5 or 5/1. Note it for tomorrow.", reveals="Knows the denominator is the parts in 1 whole."),
    _gd(point="Parts that make 1 whole.", ell="Read the task aloud once.", tier2="Bar on the sheet; no prompting.",
        watch="Writing 6/4 or 10 more. Note it for tomorrow.", reveals="6/10 and 4/10 make 1 whole."),
]): p["guide"] = g
