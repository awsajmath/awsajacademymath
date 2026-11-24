"""G4 · Compare and order fractions greater than 1.
Sources: WRM Y5 Autumn Block 4 (Fractions A) Step 8 teaching slides, worksheet, TA pre-teach, answers, true or false,
and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn as svg: rows of whole fraction bars of the same
length (so improper fractions line up), < > = circles, fraction and mixed number cards with write-in order rows."""
import svg
from lessons import SBOX, lines, choices, _gd
from defs._g4_fractions_b import xeq, fbars, R, cards2, order_row, bubble, row, col, C1, C2, C3, C4

O = "o"


def cmp(a, b, fs=44):
    return xeq([a, O, b], fs=fs, write=True)


def wbars(a, b, nb=2, unit=190, h=44, fs=32, write=False):
    """Two rows of nb whole bars each: a and b are (n, d), shaded in order, so the lengths line up."""
    return fbars([R(a[1], 0 if write else a[0], fill=C1, nb=nb, lab=a), R(b[1], 0 if write else b[0], fill=C2, nb=nb, lab=b)],
                 unit=unit, h=h, gap=12, fs=fs, bgap=12, write=write)


def order(items, asc=True):
    return col(cards2(items, fs=40, write=False, ch=104), order_row(len(items), sym="<" if asc else ">", asc=asc, fs=44), gap=10)


L = dict(
    id="G4_Compare_and_order_fractions_greater_than_1", warm_h=30, check_h=50,
    tools=["grid", "numberline", "multchart", "counters"],
    grade="Grade 4",
    title="Compare and order fractions greater than 1",
    ican="I can compare and order fractions greater than 1.",
    ccss="4.NF.A.2",
    wrm="WRM Year 5 · Autumn Block 4 · Step 8",
    warm_domains=["Time", "Add", "Measure", "Shapes"],
    warm=[
        dict(low=dict(q=f'Football practice is 1 hour. It starts at 3:30. It ends at<p class="big">{SBOX}</p>', a="4:30", slide="Football practice is 1 hour. It starts at 3:30. It ends at ___"),
             high=dict(q=f'Football practice is 1 hour 15 minutes. It starts at 3:50. It ends at<p class="big">{SBOX}</p>', a="5:05", slide="Football practice is 1 hour 15 minutes. It starts at 3:50. It ends at ___")),
        dict(low=dict(q=f'<p class="big">278 + 564 = {SBOX}</p>', a="842", slide="278 + 564 = ___"),
             high=dict(q=f'<p class="big">5,876 + 2,349 = {SBOX}</p>', a="8,225", slide="5,876 + 2,349 = ___")),
        dict(low=dict(q=f'A square has sides of 8 cm. Perimeter =<p class="big">{SBOX} cm</p>', a="32 cm", slide="A square has sides of 8 cm. Perimeter = ___ cm"),
             high=dict(q=f'A rectangle is 23 m by 17 m. Perimeter =<p class="big">{SBOX} m</p>', a="80 m", slide="A rectangle is 23 m by 17 m. Perimeter = ___ m")),
        dict(low=dict(q=f'How many vertices does a hexagon have?<p class="big">{SBOX}</p>', a="6", slide="How many vertices does a hexagon have? ___"),
             high=dict(q=f'Sides in all: 3 triangles and 2 pentagons.<p class="big">{SBOX}</p>', a="19 (9 + 10)", slide="Sides in all: 3 triangles and 2 pentagons. ___")),
    ],
    prereq=[
        dict(q=f'Complete. {xeq([(7, 5), "=", (None, 10)], fs=26)}', a="14/10", slide="7/5 = ___/10"),
        dict(q=f'Wholes in 9/4?{choices(["2", "4", "9"])}', a="2 (9/4 = 2 1/4)", slide="How many wholes in 9/4?"),
        dict(q=f'{xeq([(9, 7), O, (11, 7)], fs=26)}', a="9/7 < 11/7", slide="Write <, > or =: 9/7 ○ 11/7"),
    ],
    intro=dict(
        vocab=[("improper fraction", "the top is greater than the bottom: more than 1 whole"), ("mixed number", "wholes and a fraction, like 2 3/4"),
               ("compare the wholes", "more wholes = greater")],
        svg=col(wbars((11, 7), (9, 7), unit=210), xeq([(11, 7), ("o", "&gt;"), (9, 7)], fs=40), gap=8),
        rule="Same denominator: the greater numerator is greater. Different denominators: make them the same. Mixed numbers: compare the wholes first.",
        stem="___ is greater than ___ because ___.",
    ),
    ido=[
        dict(wide=True, prompt="Same denominator. Compare 11/7 and 9/7.",
             svg=row(wbars((11, 7), (9, 7), unit=230, h=48), cmp((11, 7), (9, 7), fs=48), gap=40),
             work="", a="11/7 > 9/7",
             notes="DO: 'Each bar is 1 whole cut into sevenths.' Count the shaded sevenths in each row: 11 and 9. SAY: 'Same size parts. 11 sevenths is more than 9 sevenths. When the denominators are the same, the greater the numerator, the greater the fraction.'"),
        dict(prompt="Make the denominators the same. Compare 7/5 and 13/10.",
             svg=col(wbars((7, 5), (13, 10), unit=180, h=40, fs=30), row(xeq([(7, 5), "=", (None, 10)], fs=40), cmp((7, 5), (13, 10), fs=40), gap=40), gap=10),
             a="7/5 = 14/10, so 7/5 > 13/10",
             notes="THINK ALOUD: 'Fifths and tenths. 5 × 2 = 10, so I multiply 7 × 2 = 14. 7/5 = 14/10.' Point to the bars: the blue row is a little longer. '14 tenths is more than 13 tenths.'"),
        dict(prompt="Compare the wholes first. Order 2 1/5, 1 7/8, 4 3/4 (ascending).",
             svg=order([("m", 2, 1, 5), ("m", 1, 7, 8), ("m", 4, 3, 4)]),
             a="1 7/8, 2 1/5, 4 3/4",
             notes="SAY: 'Look at the wholes first: 2, 1 and 4. Different wholes, so I do not need the fractions at all.' 'If the number of wholes is different, the one with more wholes is greater.' Write 1 7/8 < 2 1/5 < 4 3/4."),
    ],
    wedo=[
        dict(prompt="Write &lt;, &gt; or =.", svg=col(wbars((7, 4), (9, 4), nb=3, unit=150, h=42), cmp((7, 4), (9, 4)), gap=10),
             a="7/4 < 9/4",
             notes="ASK: 'Are the denominators the same?' (Yes, quarters.) 'Which numerator is greater?' Partners say the stem."),
        dict(prompt="Make the denominators the same. Write &lt;, &gt; or =.",
             svg=col(wbars((5, 3), (15, 9), unit=180, h=40, fs=30), row(xeq([(5, 3), "=", (None, 9)], fs=40), cmp((5, 3), (15, 9), fs=40), gap=40), gap=10),
             a="5/3 = 15/9, so 5/3 = 15/9",
             notes="ASK: '3 × what = 9?' (× 3.) '5 × 3 = 15.' 'So they are equal!' Show the bars: the shaded lengths match exactly."),
        dict(prompt="Same wholes. Compare the fractions.", svg=col(cmp(("m", 2, 3, 4), ("m", 2, 7, 12), fs=44), xeq([(3, 4), "=", (None, 12)], fs=40), gap=12),
             a="3/4 = 9/12, so 2 3/4 > 2 7/12",
             notes="ASK: 'Are the wholes the same?' (Yes, 2.) 'Then compare the fractional parts.' Partner A converts 3/4 to twelfths, partner B writes the sign."),
        dict(prompt="Annie is comparing. Is Annie right?", svg=col(bubble("Annie", [(12, 8), "=", (12, 5)], fs=40), wbars((12, 8), (12, 5), nb=3, unit=140, h=36, fs=28), gap=8),
             work=f'<p class="choices"><span class="ch">Yes</span><span class="ch">No</span></p>', a="No. Fifths are bigger than eighths, so 12/5 > 12/8.",
             notes="Cold call: 'Annie says 12 = 12 so they are the same. Look at the bars.' 'When the numerators are the same, the greater the denominator, the smaller the fraction.'"),
    ],
    youdo=[
        dict(stars=1, prompt="Use the bars. Write &lt;, &gt; or =.", svg=col(wbars((5, 3), (9, 6), unit=190, h=42), cmp((5, 3), (9, 6)), gap=10),
             a="5/3 = 10/6, so 5/3 > 9/6"),
        dict(stars=1, prompt="Same denominator. Write &lt;, &gt; or =.", svg=col(cmp((7, 4), (11, 4)), cmp((13, 9), (10, 9)), gap=14),
             a="7/4 < 11/4 and 13/9 > 10/9"),
        dict(stars=1, prompt="Filip has 2 5/8 bottles of juice. Scott has 3 1/8 bottles. Who has more juice?",
             svg=cmp(("m", 2, 5, 8), ("m", 3, 1, 8), fs=46), work=f'<p class="frame">{SBOX} has more because {SBOX}</p>',
             a="Scott: 3 wholes is more than 2 wholes."),
        dict(stars=2, prompt="Make the denominators the same. Write &lt;, &gt; or =.", svg=col(cmp((7, 4), (22, 12)), cmp((18, 10), (9, 5)), gap=14),
             a="7/4 = 21/12, so 7/4 < 22/12. 9/5 = 18/10, so 18/10 = 9/5"),
        dict(stars=2, prompt="Write in descending order.", svg=order([(7, 3), (5, 6), (15, 6), ("m", 1, 1, 3)], asc=False),
             a="15/6, 7/3, 1 1/3, 5/6 (in sixths: 15, 14, 8, 5)"),
        dict(stars=2, prompt="Write in ascending order.", svg=order([(9, 4), ("m", 1, 3, 8), (3, 2), ("m", 2, 1, 2)]),
             a="1 3/8, 3/2, 9/4, 2 1/2 (in eighths: 11, 12, 18, 20)"),
        dict(stars=3, prompt="Rosie's ribbon is 7/4 m. Teddy's ribbon is 7/8 m. Rosie says they are the same length. Explain why Rosie is wrong.", svg=bubble("Rosie", [(7, 4), "m", "=", (7, 8), "m"], fs=40),
             work=lines(2), a="Quarters are bigger than eighths. 7/4 = 14/8, so 7/4 m > 7/8 m."),
        dict(stars=3, prompt="Kim says: “The greater the numerator, the greater the fraction.” Show that Kim is wrong.",
             svg=col(cmp((9, 8), (5, 3)), xeq([(9, 8), "=", ("m", None, None, 8), "and", (5, 3), "=", ("m", None, None, 3)], fs=32), gap=10),
             work=lines(1), a="9/8 = 1 1/8 and 5/3 = 1 2/3, so 9/8 < 5/3 even though 9 > 5."),
    ],
    exit=[
        dict(wide=True, prompt="Which is greater: 5/2 or 9/4? Write &lt;, &gt; or =.", svg=row(xeq([(5, 2), "=", (None, 4)], fs=44), cmp((5, 2), (9, 4), fs=48), gap=60),
             work="", a="5/2 = 10/4, so 5/2 > 9/4"),
        dict(wide=True, prompt="Which is greater: 2 3/7 or 2 9/14? Write &lt;, &gt; or =.", svg=col(cmp(("m", 2, 3, 7), ("m", 2, 9, 14), fs=46), xeq([(3, 7), "=", (None, 14)], fs=40), gap=10),
             work="", a="3/7 = 6/14, so 2 3/7 < 2 9/14"),
    ],
)

# ---------- Guide D (Y5 Aut B4 Step 8), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y5 · Autumn · Block 4 · Step 8 · Compare and order fractions greater than 1"
L["guide_url"] = "https://drive.google.com/file/d/19hxEfb2IVZbLAfr_JC-VgWm0d6jtTNt1/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>Fractions greater than 1 are compared by giving them the same denominator or, for mixed numbers, by comparing the wholes first: “When the denominators are the same, the greater the numerator, the greater the fraction.”</p>
<div class="dnm"><b>Do not miss:</b> only compare numerators once the denominators match. A bar shows the true size: 12/8 &lt; 12/5 although 12 = 12.</div>
<h4>Key model</h4><p>Rows of whole bars of the same length, each cut by its own denominator.</p>
<h4>Avoid</h4><p>Adding or subtracting the fractions (next step).</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>Students do one side: ★ Try this or ★★ Challenge. 4 minutes. Rotate: time, add, measure, shapes.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Equivalent fractions by scaling: 7/5 = 14/10.</li><li>Wholes in an improper fraction: 9/4 = 2 1/4.</li><li>Same denominator: 9/7 &lt; 11/7.</li></ul>
<div class="dnm"><b>Gate:</b> if equivalent fractions by scaling are not secure, the lesson stalls. Re-run the get-ready (3/8 = 9/24) and rehearse “× 2 on top and bottom keeps the same value.”</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>improper fraction</b> = more than 1 whole, top greater than bottom</li><li><b>mixed number</b> = wholes and a fraction</li><li><b>compare the wholes</b> = more wholes is greater</li></ul>
<h4>Teacher words</h4><ul><li>“Are the denominators the same? If not, make them the same.”</li><li>“Multiply top and bottom by the same number.”</li><li>“Whose shaded bar is longer? How do you know?”</li><li>“For mixed numbers, compare the wholes first.”</li></ul>
<h4>Routine</h4><p>Read it, model it on bars, say the rule, rescale, justify.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Same denominator on bars: 11/7 &gt; 9/7.</li><li>Rescale: 7/5 = 14/10 &gt; 13/10.</li><li>Mixed numbers: wholes first, no converting needed.</li></ol>
<h4>Watch for</h4><ul><li><b>Compares numerators without matching denominators:</b> “Are the bottoms the same yet?”</li><li><b>Converts every pair, even 4 3/4 and 2 1/5:</b> “Look at the wholes first. Do you need to convert?”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A converts, partner B writes the sign and says the reason.</p>
<h4>Watch for</h4><ul><li><b>Same numerator = equal (Annie):</b> “Same number of parts, but which parts are bigger?”</li><li><b>Equal wholes, then stuck:</b> “If the wholes are equal, compare the fractional parts.”</li></ul>
<h4>If stuck</h4><p>Forced choice: “Are the denominators the same, yes or no?” Then choose the method.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Fraction strips and a times table square on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: same denominator and rescaling to a common denominator. Leave the ordering of mixed sets and ★★★ until the common denominator method is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>5/2 ○ 9/4: 10/4 &gt; 9/4. Shows: rescales to a common denominator.</li><li>2 3/7 ○ 2 9/14: 6/14 &lt; 9/14, so &lt;. Shows: equal wholes, then compares the fractional parts.</li></ul>
<h4>Show call</h4><p>True or false: 30/8 &lt; 3 3/4 &lt; 15/4. “Convert them all.” (False: all are equal to 3 3/4.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (one side) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stem</h4><p>“___ is greater than ___ because ___.”</p><h4>Support</h4><p>Fraction strips, a fraction wall and a times table square.</p>""",
}
L["warm_guide"] = _gd(point="Warm-up is review, not new learning. Students choose one side.",
                      tier2="Read the ★ questions aloud. Have a clock ready for the time row.")
for p, g in zip(L["prereq"], [
    _gd(point="Scale to an equivalent fraction: 7/5 = 14/10.", say="“Multiply top and bottom by the same number.”", ell="Say “times 2, times 2” pointing top and bottom.",
        tier2="Give the × 2 arrows.", watch="Writing 12/10 (adding 5). “We multiply, we never add.”",
        stuck="Gate: if this fails, rehearse the get-ready (3/8 = 9/24) before the lesson."),
    _gd(point="Wholes inside an improper fraction: 4 quarters make 1 whole.", say="“How many wholes of 4 quarters fit in 9 quarters?”",
        ell="Frame: “9/4 is ___ wholes and ___ quarter.”", tier2="Draw 3 bars in quarters and shade 9 parts.",
        watch="Choosing 4 or 9 (reading a digit). “How many FULL bars?”"),
    _gd(point="Same denominator: compare numerators.", say="“Same bottom: which is bigger?”", ell="Frame: “9/7 is less than 11/7.”",
        tier2="Cover the denominators, compare 9 and 11.", watch="Mixing up &lt; and &gt;. “The open side faces the greater fraction.”"),
]): p["guide"] = g
L["learn_guide"] = _gd(point="Compare greater-than-1 fractions with the same denominator, by rescaling, or by comparing wholes first.",
                       ell="Pre-teach 3 words only: improper fraction, mixed number, compare the wholes. Point to the bars as you say each.",
                       student="“___ is greater than ___ because ___.” Rehearse: choral, partner, on your own.",
                       tier2="Model before procedure: same-length bars, one row per fraction, shade and compare the length before any calculation.",
                       watch="Comparing raw numerators with different denominators. “Make the bottoms match first.”")
for p, g in zip(L["ido"], [
    _gd(point="Same denominator: 11/7 &gt; 9/7.", say="“Whose shaded bar is longer? How do you know?”", student="“The denominators are the same, so the greater numerator is greater.”",
        ell="Point to the longer shaded row first, then say the stem.", tier2="Count the sevenths one by one across the bars.",
        watch="Counting each bar's parts from 1 again. “Keep counting into the next bar: 8, 9, 10, 11.”"),
    _gd(point="Rescale one fraction: 7/5 = 14/10, then compare.", say="“Make the denominators the same first.”", student="“I changed 7/5 to 14/10.”",
        ell="Frame: “7/5 is the same as ___ tenths.”", tier2="Give the × 2 arrows; tenths strips.",
        watch="Saying 13/10 is greater because 13 &gt; 7. “Are the parts the same size?”"),
    _gd(point="Mixed numbers: compare the wholes first.", say="“For mixed numbers, compare the wholes first.”", student="“If the number of wholes is different, the one with more wholes is greater.”",
        ell="Underline the whole numbers in each card.", tier2="Cover the fractions; order the wholes only.",
        watch="Converting all three to improper fractions. “Look at the wholes first. Do you need to convert?”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="Same denominator: 7/4 &lt; 9/4.", say="“Are the denominators the same?”", ell="Partners say the stem together.",
        tier2="Count the shaded quarters across the bars.", watch="Writing &gt; because 7/4 looks long. “Count: 7 quarters or 9 quarters?”"),
    _gd(point="Rescale: 5/3 = 15/9, so they are equal.", say="“3 × what = 9?”", ell="Frame: “5/3 is equal to 15/9 because ___.”",
        tier2="Times table square: the 3 column.", watch="Writing &lt; because 15 &gt; 5. “Make the denominators the same first.”"),
    _gd(point="Equal wholes: compare the fractional parts, 9/12 &gt; 7/12.", say="“If the wholes are equal, compare the fractional part.”",
        ell="Point: wholes first (same), then the fractions.", tier2="Cover the 2s with a finger.",
        watch="Saying 2 7/12 is greater because 7 and 12 are big. “Make the fractions twelfths first.”"),
    _gd(point="Same numerator is not equal: 12/5 &gt; 12/8.", say="“Same number of parts, but which parts are bigger?”",
        student="“Annie is wrong. Fifths are bigger than eighths.”", ell="Frame: “Annie is wrong because ___.”",
        tier2="Point to the two shaded lengths first.", watch="Agreeing because 12 = 12. “Look at the bars.”", reveals="Rejects “same numerator = equal”."),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="Use the bars: 5/3 = 10/6 &gt; 9/6.", steps="1. Look at the shaded lengths. 2. Or change 5/3 to sixths: 10/6. 3. Compare 10 and 9. 4. Write the sign.",
        tell="“The longer shaded row is the greater fraction.”", ell="Frame: “___ is greater because ___.”",
        tier2="Lay a ruler at the end of each shaded row.", watch="Writing &lt; because 5 &lt; 9. “Are the parts the same size?”"),
    _gd(point="Same denominator: compare the numerators.", steps="1. Check: same denominator? 2. Compare the top numbers. 3. Write the sign: the open side faces the greater.",
        tell="“Same bottom number? Just look at the top numbers.”", ell="Read each answer aloud.",
        tier2="Cover the denominators.", watch="Mixing up the signs. “Read it: 7/4 is less than 11/4.”"),
    _gd(point="Mixed numbers in a story: wholes first.", steps="1. Find the two amounts. 2. Compare the wholes: 2 and 3. 3. More wholes is greater. 4. Finish the sentence.",
        tell="“Look at the whole numbers first.”", ell="Underline the names and the amounts.",
        tier2="Draw 2 and 3 bottles.", watch="Choosing Filip because 5/8 &gt; 1/8. “Wholes first: 3 is more than 2.”"),
    _gd(point="★★ Rescale one fraction: 7/4 = 21/12, 9/5 = 18/10.", steps="1. Find the multiplier: 4 × 3 = 12. 2. Multiply the top too. 3. Compare. 4. Write the sign.",
        tell="“Look out: some pairs are equal. Then write =.”", ell="Frame: “7/4 is the same as ___ twelfths.”",
        tier2="Times table square; one pair at a time.", watch="Writing &gt; for 18/10 and 9/5 because 18 &gt; 9. “Change 9/5 to tenths.”"),
    _gd(point="★★ Order descending in sixths: 15/6, 7/3, 1 1/3, 5/6.", steps="1. Change all to sixths: 14/6, 5/6, 15/6, 8/6. 2. Order the numerators, greatest first. 3. Write the original cards.",
        tell="“Descending: start with the greatest. Write the cards as they are.”", ell="Point to the caption: greatest → smallest.",
        tier2="Write the sixths under each card first.", watch="Forgetting 1 1/3 = 8/6. “1 whole is 6 sixths, plus 2 sixths.”"),
    _gd(point="★★ Order ascending in eighths: 1 3/8, 3/2, 9/4, 2 1/2.", steps="1. Change all to eighths: 18, 11, 12, 20. 2. Order the numerators, smallest first. 3. Write the original cards.",
        tell="“Ascending: start with the smallest.”", ell="Frame: “The smallest is ___.”",
        tier2="Give 8 as the denominator to use.", watch="Ordering by the first digit. “Change them all to eighths first.”"),
    _gd(point="★★★ Same numerator, different sizes: 7/4 = 14/8 &gt; 7/8.", steps="1. Same numerator? 2. Quarters or eighths: which are bigger? 3. Or change 7/4 to 14/8. 4. Explain.",
        tell="“Same top number does NOT mean the same size.”", ell="Frame: “Rosie is wrong because ___.”",
        tier2="Draw 7 quarters and 7 eighths as bars.", watch="Agreeing with Rosie. “Which parts are bigger?”", reveals="Rejects “same numerator = equal”. Skip if overloaded."),
    _gd(point="★★★ A counter-example: 9/8 &lt; 5/3.", steps="1. Change each to a mixed number: 1 1/8 and 1 2/3. 2. Same wholes, so compare 1/8 and 2/3. 3. Write the sign. 4. Explain.",
        tell="“A bigger top number can still be a smaller fraction.”", ell="Frame: “Kim is wrong because ___.”",
        tier2="Draw both as bars.", watch="Agreeing with Kim because 9 &gt; 5. “Look at the size of the parts.”", reveals="Reasons about part size. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="5/2 = 10/4, so 5/2 &gt; 9/4.", ell="Read the answer aloud with “greater than”.", tier2="Allow quarter strips.",
        watch="Writing &lt; because 9 &gt; 5. “Make the denominators the same first.”", reveals="Rescales to a common denominator."),
    _gd(point="Equal wholes: 3/7 = 6/14 &lt; 9/14, so 2 3/7 &lt; 2 9/14.", ell="Frame: “The wholes are equal, so I compare ___.”", tier2="Cover the 2s.",
        watch="Writing &gt; without converting. “Change 3/7 to fourteenths.”", reveals="Compares fractional parts when the wholes are equal. Students who miss this need the wholes-first pre-teach tomorrow."),
]): p["guide"] = g
