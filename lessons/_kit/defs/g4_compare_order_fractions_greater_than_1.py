"""G4 · Compare and order fractions greater than 1.
Sources: WRM Y5 Autumn Block 4 (Fractions A) Step 8 teaching slides, worksheet, TA pre-teach, answers, true or false,
and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn as svg: rows of whole fraction bars of the same
length (so improper fractions line up), < > = circles, fraction and mixed number cards with write-in order rows."""
import svg
from lessons import SBOX, lines, choices, _gd
from defs._cc_b2 import warm_guide
from defs._g4_fractions_b import xeq, fbars, R, cards2, order_row, bubble, row, col, C1, C2, C3, C4

O = "o"


def cmp(a, b, fs=44):
    return xeq([a, O, b], fs=fs, write=True)


def wbars(a, b, nb=2, unit=190, h=44, fs=32, write=False):
    """Two rows of nb whole bars each: a and b are (n, d), shaded in order, so the lengths line up."""
    return fbars([R(a[1], 0 if write else a[0], fill=C1, nb=nb, lab=a), R(b[1], 0 if write else b[0], fill=C2, nb=nb, lab=b)],
                 unit=unit, h=h, gap=12, fs=fs, bgap=12, write=write)


def order(items, asc=True):
    """cards, then write-in boxes; a box for the whole in front of each stacked fraction when a card is a mixed number."""
    if not any(isinstance(i, tuple) and i and i[0] == "m" for i in items):
        return col(cards2(items, fs=40, write=False, ch=104), order_row(len(items), sym="<" if asc else ">", asc=asc, fs=44), gap=10)
    from defs._g4_fractions_b import caption
    sym, row_ = ("<" if asc else ">"), []
    for i in range(len(items)):
        row_.append(("m", None, None, None))
        if i < len(items) - 1: row_.append(sym)
    t = "smallest  →  greatest" if asc else "greatest  →  smallest"
    return col(cards2(items, fs=28, write=False, ch=70), col(caption(t, fs=20), xeq(row_, fs=24, write=True, gap=6), gap=2), gap=4)


L = dict(
    id="G4_Compare_and_order_fractions_greater_than_1", warm_h=30, check_h=50,
    tools=["grid", "numberline", "multchart", "counters"],
    grade="Grade 4",
    title="Compare and order fractions greater than 1",
    ican="I can compare and order fractions greater than 1.",
    ccss="4.NF.A.2",
    wrm="WRM Year 5 · Autumn Block 4 · Step 8",
    student_intro="In this lesson we will compare and order fractions greater than 1.",
    warm4=[
        dict(q='<p class="big">7 × 7 =</p>', a="49", slide="7 × 7 = ___", strand="Multiply", when="fluency", calc=True),
        dict(q='<p class="big">1 m = <span class="box"></span> cm</p>', a="100", slide="1 m = ___ cm", strand="Length", when="last term"),
        dict(q='Find how many minutes from 2:15 to 2:50.<p class="big"><span class="box"></span> minutes</p>', a="35", slide="How many minutes from 2:15 to 2:50?",
             strand="Time", when="earlier grade"),
        dict(q='<p class="big">576 + 249 =</p>', a="825", slide="576 + 249 = ___", strand="Add", when="earlier grade", calc=True),
    ],
    prereq=[
        dict(q=f'Complete. {xeq([(7, 5), "=", (None, 10)], fs=26)}', a="14/10", slide="7/5 = ___/10"),
        dict(q=f'Wholes in 9/4?{choices(["2", "4", "9"])}', a="2 (9/4 = 2 1/4)", slide="How many wholes in 9/4?"),
        dict(q=f'Write &lt;, &gt; or =.{xeq([(9, 7), O, (11, 7)], fs=26)}', a="9/7 < 11/7", slide="Write <, > or =: 9/7 ○ 11/7"),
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
        dict(prompt="Compare the wholes first. Order 2 1/5, 1 7/8, 4 3/4. Start with the smallest.",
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
        dict(wide=True, prompt="Sara compares 2 fractions. Is Sara right?", svg=col(bubble("Sara", [(12, 8), "=", (12, 5)], fs=40), wbars((12, 8), (12, 5), nb=3, unit=140, h=36, fs=28), gap=8),
             work=f'<p class="choices"><span class="ch">Yes</span><span class="ch">No</span></p>', a="No. Fifths are bigger than eighths, so 12/5 > 12/8.",
             notes="Cold call: 'Sara says 12 = 12 so they are the same. Look at the bars.' 'When the numerators are the same, the greater the denominator, the smaller the fraction.'"),
    ],
    youdo=[
        dict(stars=1, prompt="Use the bars. Write &lt;, &gt; or =.", svg=col(wbars((5, 3), (9, 6), unit=190, h=42), cmp((5, 3), (9, 6)), gap=10),
             a="5/3 = 10/6, so 5/3 > 9/6"),
        dict(stars=1, prompt="Same denominator. Write &lt;, &gt; or =.", svg=col(cmp((7, 4), (11, 4)), cmp((13, 9), (10, 9)), gap=14),
             a="7/4 < 11/4 and 13/9 > 10/9"),
        dict(stars=1, prompt="Ali has 2 5/8 bottles of juice. Omar has 3 1/8 bottles. Who has more juice?",
             svg=cmp(("m", 2, 5, 8), ("m", 3, 1, 8), fs=46), work=f'<p class="frame">{SBOX} has more because {SBOX}</p>',
             a="Omar: 3 wholes is more than 2 wholes."),
        dict(stars=2, prompt="Make the denominators the same. Write &lt;, &gt; or =.", svg=col(cmp((7, 4), (22, 12)), cmp((18, 10), (9, 5)), gap=14),
             a="7/4 = 21/12, so 7/4 < 22/12. 9/5 = 18/10, so 18/10 = 9/5"),
        dict(stars=2, prompt="Write in descending order.", svg=order([(7, 3), (5, 6), (15, 6), ("m", 1, 1, 3)], asc=False),
             a="15/6, 7/3, 1 1/3, 5/6 (in sixths: 15, 14, 8, 5)"),
        dict(stars=2, prompt="Write in ascending order.", svg=order([(9, 4), ("m", 1, 3, 8), (3, 2), ("m", 2, 1, 2)]),
             a="1 3/8, 3/2, 9/4, 2 1/2 (in eighths: 11, 12, 18, 20)"),
        dict(stars=3, prompt="Mona's ribbon is 7/4 m. Ali's ribbon is 7/8 m. Mona says they are the same length. Explain why Mona is wrong.", svg=bubble("Mona", [(7, 4), "m", "=", (7, 8), "m"], fs=40),
             work=lines(2), a="Quarters are bigger than eighths. 7/4 = 14/8, so 7/4 m > 7/8 m."),
        dict(stars=3, prompt="Omar says: “The greater the numerator, the greater the fraction.” Show that Omar is wrong.",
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
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes, easy to hard. 4 minutes. Rotate: multiply facts, length, time, add.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Equivalent fractions by scaling: 7/5 = 14/10.</li><li>Wholes in an improper fraction: 9/4 = 2 1/4.</li><li>Same denominator: 9/7 &lt; 11/7.</li></ul>
<div class="dnm"><b>Gate:</b> if equivalent fractions by scaling are not secure, the lesson stalls. Re-run the get-ready (3/8 = 9/24) and rehearse “× 2 on top and bottom keeps the same value.”</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>improper fraction</b> = more than 1 whole, top greater than bottom</li><li><b>mixed number</b> = wholes and a fraction</li><li><b>compare the wholes</b> = more wholes is greater</li></ul>
<h4>Teacher words</h4><ul><li>“Are the denominators the same? If not, make them the same.”</li><li>“Multiply top and bottom by the same number.”</li><li>“Whose shaded bar is longer? How do you know?”</li><li>“For mixed numbers, compare the wholes first.”</li></ul>
<h4>Routine</h4><p>Read it, model it on bars, say the rule, rescale, justify.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Same denominator on bars: 11/7 &gt; 9/7.</li><li>Rescale: 7/5 = 14/10 &gt; 13/10.</li><li>Mixed numbers: wholes first, no converting needed.</li></ol>
<h4>Watch for</h4><ul><li><b>Compares numerators without matching denominators:</b> “Are the bottoms the same yet?”</li><li><b>Converts every pair, even 4 3/4 and 2 1/5:</b> “Look at the wholes first. Do you need to convert?”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A converts, partner B writes the sign and says the reason.</p>
<h4>Watch for</h4><ul><li><b>Same numerator = equal (Sara):</b> “Same number of parts, but which parts are bigger?”</li><li><b>Equal wholes, then stuck:</b> “If the wholes are equal, compare the fractional parts.”</li></ul>
<h4>If stuck</h4><p>Forced choice: “Are the denominators the same, yes or no?” Then choose the method.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Fraction strips and a times table square on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: same denominator and rescaling to a common denominator. Leave the ordering of mixed sets and ★★★ until the common denominator method is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>5/2 ○ 9/4: 10/4 &gt; 9/4. Shows: rescales to a common denominator.</li><li>2 3/7 ○ 2 9/14: 6/14 &lt; 9/14, so &lt;. Shows: equal wholes, then compares the fractional parts.</li></ul>
<h4>Show call</h4><p>True or false: 30/8 &lt; 3 3/4 &lt; 15/4. “Convert them all.” (False: all are equal to 3 3/4.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: the 4 warm-up boxes and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stem</h4><p>“___ is greater than ___ because ___.”</p><h4>Support</h4><p>Fraction strips, a fraction wall and a times table square.</p>""",
}
L["warm_guide"] = warm_guide(['multiply facts', 'length', 'time', 'add'], "Give a multiplication chart for box 1, a meter stick for box 2 and a clock for box 3.")
for p, g in zip(L["prereq"], [
    _gd(intro="We make an equivalent fraction.", point="Scale to an equivalent fraction: 7/5 = 14/10.", say="“Multiply top and bottom by the same number.”", ell="Say “times 2, times 2” pointing top and bottom.",
        tier2="Give the × 2 arrows.", watch="Writing 12/10 (adding 5). “We multiply, we never add.”",
        stuck="Gate: if this fails, rehearse the get-ready (3/8 = 9/24) before the lesson."),
    _gd(intro="We find the wholes in 9/4.", point="Wholes inside an improper fraction: 4 quarters make 1 whole.", say="“How many wholes of 4 quarters fit in 9 quarters?”",
        ell="Frame: “9/4 is ___ wholes and ___ quarter.”", tier2="Draw 3 bars in quarters and shade 9 parts.",
        watch="Choosing 4 or 9 (reading a digit). “How many FULL bars?”"),
    _gd(intro="We compare 2 fractions with the same denominator.", point="Same denominator: compare numerators.", say="“Same bottom: which is bigger?”", ell="Frame: “9/7 is less than 11/7.”",
        tier2="Cover the denominators, compare 9 and 11.", watch="Mixing up &lt; and &gt;. “The open side faces the greater fraction.”"),
]): p["guide"] = g
L["learn_guide"] = _gd(intro="In this lesson we will compare and order fractions greater than 1.", point="Compare greater-than-1 fractions with the same denominator, by rescaling, or by comparing wholes first.",
                       ell="Pre-teach 3 words only: improper fraction, mixed number, compare the wholes. Point to the bars as you say each.",
                       student="“___ is greater than ___ because ___.” Rehearse: choral, partner, on your own.",
                       tier2="Model before procedure: same-length bars, one row per fraction, shade and compare the length before any calculation.",
                       watch="Comparing raw numerators with different denominators. “Make the bottoms match first.”")
for p, g in zip(L["ido"], [
    _gd(intro="We compare 11/7 and 9/7.", point="Same denominator: 11/7 &gt; 9/7.", say="“Whose shaded bar is longer? How do you know?”", student="“The denominators are the same, so the greater numerator is greater.”",
        ell="Point to the longer shaded row first, then say the stem.", tier2="Count the sevenths one by one across the bars.",
        watch="Counting each bar's parts from 1 again. “Keep counting into the next bar: 8, 9, 10, 11.”"),
    _gd(intro="We make the denominators the same, then compare.", point="Rescale one fraction: 7/5 = 14/10, then compare.", say="“Make the denominators the same first.”", student="“I changed 7/5 to 14/10.”",
        ell="Frame: “7/5 is the same as ___ tenths.”", tier2="Give the × 2 arrows; tenths strips.",
        watch="Saying 13/10 is greater because 13 &gt; 7. “Are the parts the same size?”"),
    _gd(intro="We compare the wholes first, then order.", point="Mixed numbers: compare the wholes first.", say="“For mixed numbers, compare the wholes first.”", student="“If the number of wholes is different, the one with more wholes is greater.”",
        ell="Underline the whole numbers in each card.", tier2="Cover the fractions; order the wholes only.",
        watch="Converting all three to improper fractions. “Look at the wholes first. Do you need to convert?”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="We compare 7/4 and 9/4.", point="Same denominator: 7/4 &lt; 9/4.", say="“Are the denominators the same?”", ell="Partners say the stem together.",
        tier2="Count the shaded quarters across the bars.", watch="Writing &gt; because 7/4 looks long. “Count: 7 quarters or 9 quarters?”"),
    _gd(intro="We make ninths, then compare.", point="Rescale: 5/3 = 15/9, so they are equal.", say="“3 × what = 9?”", ell="Frame: “5/3 is equal to 15/9 because ___.”",
        tier2="Times table square: the 3 column.", watch="Writing &lt; because 15 &gt; 5. “Make the denominators the same first.”"),
    _gd(intro="We compare 2 mixed numbers with the same wholes.", point="Equal wholes: compare the fractional parts, 9/12 &gt; 7/12.", say="“If the wholes are equal, compare the fractional part.”",
        ell="Point: wholes first (same), then the fractions.", tier2="Cover the 2s with a finger.",
        watch="Saying 2 7/12 is greater because 7 and 12 are big. “Make the fractions twelfths first.”"),
    _gd(intro="We check what Sara says.", point="Same numerator is not equal: 12/5 &gt; 12/8.", say="“Same number of parts, but which parts are bigger?”",
        student="“Sara is wrong. Fifths are bigger than eighths.”", ell="Frame: “Sara is wrong because ___.”",
        tier2="Point to the two shaded lengths first.", watch="Agreeing because 12 = 12. “Look at the bars.”", reveals="Rejects “same numerator = equal”."),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="Use the bars. Write the sign.", point="Use the bars: 5/3 = 10/6 &gt; 9/6.", steps="1. Look at the shaded lengths. 2. Or change 5/3 to sixths: 10/6. 3. Compare 10 and 9. 4. Write the sign.",
        tell="“The longer shaded row is the greater fraction.”", ell="Frame: “___ is greater because ___.”",
        tier2="Lay a ruler at the end of each shaded row.", watch="Writing &lt; because 5 &lt; 9. “Are the parts the same size?”"),
    _gd(intro="Write the signs.", point="Same denominator: compare the numerators.", steps="1. Check: same denominator? 2. Compare the top numbers. 3. Write the sign: the open side faces the greater.",
        tell="“Same bottom number? Just look at the top numbers.”", ell="Read each answer aloud.",
        tier2="Cover the denominators.", watch="Mixing up the signs. “Read it: 7/4 is less than 11/4.”"),
    _gd(intro="Find who has more juice.", point="Mixed numbers in a story: wholes first.", steps="1. Find the two amounts. 2. Compare the wholes: 2 and 3. 3. More wholes is greater. 4. Finish the sentence.",
        tell="“Look at the whole numbers first.”", ell="Underline the names and the amounts.",
        tier2="Draw 2 and 3 bottles.", watch="Choosing Ali because 5/8 &gt; 1/8. “Wholes first: 3 is more than 2.”"),
    _gd(intro="Make the denominators the same. Write the signs.", point="★★ Rescale one fraction: 7/4 = 21/12, 9/5 = 18/10.", steps="1. Find the multiplier: 4 × 3 = 12. 2. Multiply the top too. 3. Compare. 4. Write the sign.",
        tell="“Look out: some pairs are equal. Then write =.”", ell="Frame: “7/4 is the same as ___ twelfths.”",
        tier2="Times table square; one pair at a time.", watch="Writing &gt; for 18/10 and 9/5 because 18 &gt; 9. “Change 9/5 to tenths.”"),
    _gd(intro="Write the fractions in descending order.", point="★★ Order descending in sixths: 15/6, 7/3, 1 1/3, 5/6.", steps="1. Change all to sixths: 14/6, 5/6, 15/6, 8/6. 2. Order the numerators, greatest first. 3. Write the original cards.",
        tell="“Descending: start with the greatest. Write the cards as they are.”", ell="Point to the caption: greatest → smallest.",
        tier2="Write the sixths under each card first.", watch="Forgetting 1 1/3 = 8/6. “1 whole is 6 sixths, plus 2 sixths.”"),
    _gd(intro="Write the fractions in ascending order.", point="★★ Order ascending in eighths: 1 3/8, 3/2, 9/4, 2 1/2.", steps="1. Change all to eighths: 18, 11, 12, 20. 2. Order the numerators, smallest first. 3. Write the original cards.",
        tell="“Ascending: start with the smallest.”", ell="Frame: “The smallest is ___.”",
        tier2="Give 8 as the denominator to use.", watch="Ordering by the first digit. “Change them all to eighths first.”"),
    _gd(intro="Explain why Mona is wrong.", point="★★★ Same numerator, different sizes: 7/4 = 14/8 &gt; 7/8.", steps="1. Same numerator? 2. Quarters or eighths: which are bigger? 3. Or change 7/4 to 14/8. 4. Explain.",
        tell="“Same top number does NOT mean the same size.”", ell="Frame: “Mona is wrong because ___.”",
        tier2="Draw 7 quarters and 7 eighths as bars.", watch="Agreeing with Mona. “Which parts are bigger?”", reveals="Rejects “same numerator = equal”. Skip if overloaded."),
    _gd(intro="Show that Omar is wrong.", point="★★★ A counter-example: 9/8 &lt; 5/3.", steps="1. Change each to a mixed number: 1 1/8 and 1 2/3. 2. Same wholes, so compare 1/8 and 2/3. 3. Write the sign. 4. Explain.",
        tell="“A bigger top number can still be a smaller fraction.”", ell="Frame: “Omar is wrong because ___.”",
        tier2="Draw both as bars.", watch="Agreeing with Omar because 9 &gt; 5. “Look at the size of the parts.”", reveals="Reasons about part size. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="Compare 5/2 and 9/4.", point="5/2 = 10/4, so 5/2 &gt; 9/4.", ell="Read the answer aloud with “greater than”.", tier2="Allow quarter strips.",
        watch="Writing &lt; because 9 &gt; 5. “Make the denominators the same first.”", reveals="Rescales to a common denominator."),
    _gd(intro="Compare 2 3/7 and 2 9/14.", point="Equal wholes: 3/7 = 6/14 &lt; 9/14, so 2 3/7 &lt; 2 9/14.", ell="Frame: “The wholes are equal, so I compare ___.”", tier2="Cover the 2s.",
        watch="Writing &gt; without converting. “Change 3/7 to fourteenths.”", reveals="Compares fractional parts when the wholes are equal. Students who miss this need the wholes-first pre-teach tomorrow."),
]): p["guide"] = g


# ---------------------------------------------------------------- 26 Nov: tools, support cards, warm-up guides (QA qw5)
def _S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


FL = lambda dens, marks, to=3: {"k": "fractionlines", "dens": dens, "marks": marks, "to": to}
MX = lambda num, den: {"k": "mixedfrac", "num": num, "den": den}
FB = lambda d, n: {"k": "fractionbar", "den": d, "shaded": n, "bars": -(-n // d)}


def _c(a, b, why, to=3):
    """support + tools for comparing a and b, each "n/d" or "w n/d" text, with fraction-line marks."""
    dens = sorted({int(x.split("/")[1]) for x in (a, b)})
    return (_S(["Take whole fraction strips, all the same length.", f"Lay out {a} on one row and {b} on the row below (use as many wholes as you need).",
                "Line up the left ends. The longer row is the greater fraction."],
               ["Draw rows of whole bars, the same length, one row under the other.", f"Shade {a} and {b}.", "Compare the shaded lengths."],
               f"“{why}”", [FL([d for d in dens if d <= 12], [m for m in (a, b) if int(m.split("/")[1]) <= 12], to)]),
            [FL([d for d in dens if d <= 12], [m for m in (a, b) if int(m.split("/")[1]) <= 12], to)])


def _o(cards, den, desc=False):
    return (_S(["Write each card. Change each to " + {6: "sixths", 8: "eighths"}[den] + " with fraction strips.", "Line the strips up by length.",
                "Read the cards " + ("longest first." if desc else "shortest first.")],
               ["Draw a 0 to 3 number line in " + {6: "sixths", 8: "eighths"}[den] + ".", "Mark each card on it.", "Read " + ("right to left." if desc else "left to right.")],
               "“The same size parts let us compare.”", [FL([den], cards, 3)]),
            [FL([den], cards, 3)])


T = {
    "prereq": [
        (_S(["Take a fifths strip and a tenths strip (2 wholes each).", "Lay out 7 fifths.", "Count the tenths under it: 14."], ["Draw 2 bars in fifths, shade 7.", "Split each fifth in 2: count 14 tenths."],
            "“Each fifth is 2 tenths, so 7 fifths is 14 tenths.”", [FL([5, 10], ["7/5"], 2)]), [FL([5, 10], ["7/5"], 2), {"k": "multchart", "col": 2}]),
        (_S(["Take 9 quarter pieces.", "Fill whole circles: 4 quarters each.", "2 full wholes and 1 quarter left."], ["Draw 3 bars in quarters. Shade 9 parts."], "“4 quarters make 1 whole.”", [MX(9, 4)]), [MX(9, 4)]),
        _c("9/7", "11/7", "Same size parts: 9 sevenths is less than 11 sevenths.", 2),
    ],
    "ido": [
        _c("11/7", "9/7", "Same size parts: 11 sevenths is more than 9 sevenths.", 2),
        _c("7/5", "13/10", "Each fifth is 2 tenths, so 7/5 = 14/10, more than 13/10.", 2),
        (_S(["Make 2 1/5, 1 7/8 and 4 3/4 with whole circles and parts.", "Count the whole circles: 2, 1, 4.", "Order by the wholes."], ["Draw a 0 to 5 number line. Mark each about where it goes."],
            "“More wholes is greater. Here the wholes decide.”", [{"k": "numberline", "from": 0, "to": 5, "den": 8, "marks": [1.875, 2.2, 4.75]}]), [MX(11, 5), MX(15, 8), MX(19, 4)]),
    ],
    "wedo": [
        _c("7/4", "9/4", "Same size parts: 7 quarters is less than 9 quarters."),
        _c("5/3", "15/9", "Each third is 3 ninths, so 5/3 = 15/9: the rows are the same length.", 2),
        _c("2 3/4", "2 7/12", "The wholes are the same, so compare 3/4 = 9/12 with 7/12."),
        (_S(["Lay out 12 eighths and 12 fifths with strips.", "Line up the left ends.", "The fifths row is much longer."], ["Draw both rows of whole bars. Shade 12 parts of each."],
            "“12 parts each, but fifths are bigger than eighths, so 12/5 is greater.”", [FL([5, 8], ["12/5", "12/8"])]), [FL([5, 8], ["12/5", "12/8"])]),
    ],
    "youdo": [
        _c("5/3", "9/6", "Each third is 2 sixths, so 5/3 = 10/6, more than 9/6.", 2),
        _c("7/4", "11/4", "Same size parts: compare the numerators. Then 13/9 and 10/9 the same way."),
        (_S(["Show 2 5/8 and 3 1/8 with whole circles and eighths.", "Count the wholes: 2 and 3."], ["Draw bottles: 2 full and part, 3 full and part."], "“3 wholes is more than 2 wholes: Omar.”",
            [MX(21, 8), MX(25, 8)]), [MX(21, 8), MX(25, 8)]),
        _c("7/4", "22/12", "Each quarter is 3 twelfths, so 7/4 = 21/12, less than 22/12. Then 9/5 = 18/10."),
        _o(["7/3", "5/6", "15/6", "1 1/3"], 6, desc=True),
        _o(["9/4", "1 3/8", "3/2", "2 1/2"], 8),
        _c("7/4", "7/8", "7 parts each, but quarters are bigger than eighths: 7/4 = 14/8.", 2),
        _c("9/8", "5/3", "9/8 is 1 1/8 and 5/3 is 1 2/3: a bigger numerator can be a smaller fraction.", 2),
    ],
    "exit": [
        _c("5/2", "9/4", "Each half is 2 quarters, so 5/2 = 10/4, more than 9/4."),
        _c("2 3/7", "2 9/14", "The wholes are the same, so compare 3/7 = 6/14 with 9/14."),
    ],
}
for sec, lst in T.items():
    assert len(lst) == len(L[sec]), (sec, len(lst), len(L[sec]))
    for p, (sup, tools) in zip(L[sec], lst):
        p["guide"] = _gd(tools=tools) + (p.get("guide") or "") + _gd(support=sup)

L["warm4_guides"] = [
    _gd(intro="We find 7 × 7.", steps=["7 × 5 = 35.", "7 × 2 = 14.", "35 + 14 = 49."], point="7 sevens is 5 sevens and 2 more sevens.", ell="Frame: “7 groups of 7 is ___.”",
        tier2="Multiplication chart: read down the 7 column.", watch="Writing 47. Response: “Split 7 into 5 and 2.”", tools=[{"k": "multchart", "col": 7, "hit": [7, 7]}],
        support=_S(["Make 7 rows of 7 counters.", "Count 5 rows: 35. Then 2 rows: 14."], ["Draw a 7 by 7 array split after 5 rows."], "“35 + 14 = 49.”", [{"k": "array", "rows": 7, "cols": 7, "split": 5, "showTotal": True}])),
    _gd(intro="We remember how many centimeters are in 1 meter.", steps=["1 m = 100 cm.", "Write 100."], point="A meter stick has 100 centimeter marks.", ell="Frame: “1 m is ___ cm.”",
        tier2="Meter stick.", watch="Writing 10 or 1,000. Response: “Count the 10s on the meter stick: 10, 20 … 100.”", tools=[{"k": "convert", "pair": "m-cm", "rows": [1, 2]}],
        support=_S(["Lay 10 rulers of 10 cm along a meter stick.", "Count in 10s: 100."], ["Draw a bar of 1 m cut into 10 parts of 10 cm."], "“10 tens make 100.”", [{"k": "ruler", "unit": "cm", "length": 30}])),
    _gd(intro="We find the time from 2:15 to 2:50.", steps=["From 2:15 to 2:45 is 30 minutes.", "From 2:45 to 2:50 is 5 minutes.", "30 + 5 = 35."], point="Elapsed time is the jumps from the start to the end on a time line.",
        ell="Frame: “It is ___ minutes.”", tier2="Clock.", watch="Writing 50 − 15 = 45 by mistake. Response: “Count on from 2:15 on the clock.”", tools=[{"k": "clock", "time": "2:15", "to": "2:50"}],
        support=_S(["Set a clock to 2:15.", "Move the minute hand to 2:50, counting in 5s."], ["Draw a time line 2:15 to 2:50. Jump 30, then 5."], "“30 and 5 make 35 minutes.”",
                   [{"k": "clock", "time": "2:15", "to": "2:50"}, {"k": "timeline"}])),
    _gd(intro="We add 576 and 249.", steps=["Ones: 6 + 9 = 15. Write 5, exchange 1 ten.", "Tens: 7 + 4 + 1 = 12. Write 2, exchange 1 hundred.", "Hundreds: 5 + 2 + 1 = 8."],
        point="10 ones make 1 ten and 10 tens make 1 hundred, so we exchange.", ell="Frame: “I exchange 10 ___ for 1 ___.”", tier2="Base-10 blocks.",
        watch="Writing 7,115 (no exchange). Response: “15 ones is 1 ten and 5 ones.”", tools=[{"k": "column", "op": "+", "a": 576, "b": 249}],
        support=_S(["Build 576 and 249 with base-10 blocks.", "Join the ones, exchange 10 ones for 1 ten.", "Join the tens, exchange 10 tens for 1 hundred."], ["Draw the blocks; ring each 10 to exchange."],
                   "“576 + 249 = 825.”", [{"k": "column", "op": "+", "a": 576, "b": 249}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g


# ---- best tools (BESTTOOLS.md, Tim 27 Nov): 2-3 ranked tools per problem, pre-loaded; support card concrete/visual tools ----
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "col": 7, "hit": [7, 7]}, {"k": "array", "rows": 7, "cols": 7, "split": 5, "showTotal": True}, {"k": "countingstick", "step": 7}],
        [{"k": "convert", "pair": "m-cm", "rows": [1, 2]}, {"k": "doublenumberline", "top": {"from": 0, "to": 2, "step": 1, "label": "m"}, "bottom": {"from": 0, "to": 200, "step": 100, "label": "cm"}}, {"k": "ratiotable", "rows": ["m", "cm"], "pairs": [[1, 100], [2, 200]]}],
        [{"k": "clock", "time": "2:15", "to": "2:50"}, {"k": "timeline"}],
        [{"k": "column", "op": "+", "a": 576, "b": 249}, {"k": "base10", "a": 576, "b": 249, "op": "+"}, {"k": "pvchart", "digits": "576"}],
    ],
    "prereq": [
        [{"k": "fractionlines", "dens": [5, 10], "marks": ["7/5"], "to": 2}, {"k": "fractionstrips", "dens": [1, 5, 10], "line": "7/5"}, {"k": "multchart", "col": 2}],
        [{"k": "mixedfrac", "num": 9, "den": 4}, {"k": "fractionstrips", "dens": [1, 4], "shade": {"4": 4}}, {"k": "fractionbar", "den": 4, "shaded": 9, "bars": 3}],
        [{"k": "fractionlines", "dens": [7], "marks": ["9/7", "11/7"], "to": 2}, {"k": "fractionstrips", "dens": [1, 7], "line": "9/7"}],
    ],
    "ido": [
        [{"k": "fractionlines", "dens": [7], "marks": ["11/7", "9/7"], "to": 2}, {"k": "fractionstrips", "dens": [1, 7], "line": "11/7"}],
        [{"k": "fractionlines", "dens": [5, 10], "marks": ["7/5", "13/10"], "to": 2}, {"k": "fractionstrips", "dens": [1, 5, 10], "line": "7/5"}],
        [{"k": "mixedfrac", "num": 11, "den": 5}, {"k": "fractionstrips", "dens": [1, 4, 5, 8], "shade": {"5": 5}}, {"k": "fractionbar", "den": 5, "shaded": 11, "bars": 3}],
    ],
    "wedo": [
        [{"k": "fractionlines", "dens": [4], "marks": ["7/4", "9/4"], "to": 3}, {"k": "fractionstrips", "dens": [1, 4], "line": "7/4"}],
        [{"k": "fractionlines", "dens": [3, 9], "marks": ["5/3", "15/9"], "to": 2}, {"k": "fractionstrips", "dens": [1, 3, 9], "line": "5/3"}],
        [{"k": "fractionlines", "dens": [4, 12], "marks": ["2 3/4", "2 7/12"], "to": 3}, {"k": "fractionstrips", "dens": [1, 4, 12], "line": "2 3/4"}],
        [{"k": "fractionlines", "dens": [5, 8], "marks": ["12/5", "12/8"], "to": 3}, {"k": "fractionstrips", "dens": [1, 5, 8], "line": "12/5"}],
    ],
    "youdo": [
        [{"k": "fractionlines", "dens": [3, 6], "marks": ["5/3", "9/6"], "to": 2}, {"k": "fractionstrips", "dens": [1, 3, 6], "line": "5/3"}],
        [{"k": "fractionlines", "dens": [4], "marks": ["7/4", "11/4"], "to": 3}, {"k": "fractionstrips", "dens": [1, 4], "line": "7/4"}],
        [{"k": "mixedfrac", "num": 21, "den": 8}, {"k": "fractionstrips", "dens": [1, 8], "shade": {"8": 8}}, {"k": "fractionbar", "den": 8, "shaded": 21, "bars": 3}],
        [{"k": "fractionlines", "dens": [4, 12], "marks": ["7/4", "22/12"], "to": 3}, {"k": "fractionstrips", "dens": [1, 4, 12], "line": "7/4"}],
        [{"k": "fractionlines", "dens": [6], "marks": ["7/3", "5/6", "15/6", "1 1/3"], "to": 3}, {"k": "fractionstrips", "dens": [1, 6], "line": "7/3"}],
        [{"k": "fractionlines", "dens": [8], "marks": ["9/4", "1 3/8", "3/2", "2 1/2"], "to": 3}, {"k": "fractionstrips", "dens": [1, 8], "line": "9/4"}],
        [{"k": "fractionlines", "dens": [4, 8], "marks": ["7/4", "7/8"], "to": 2}, {"k": "fractionstrips", "dens": [1, 4, 8], "line": "7/4"}],
        [{"k": "fractionlines", "dens": [3, 8], "marks": ["9/8", "5/3"], "to": 2}, {"k": "fractionstrips", "dens": [1, 3, 8], "line": "9/8"}],
    ],
    "exit": [
        [{"k": "fractionlines", "dens": [2, 4], "marks": ["5/2", "9/4"], "to": 3}, {"k": "fractionstrips", "dens": [1, 2, 4], "line": "5/2"}],
        [{"k": "fractionlines", "dens": [7], "marks": ["2 3/7"], "to": 3}, {"k": "fractionstrips", "dens": [1, 7], "line": "2 3/7"}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "array", "rows": 7, "cols": 7, "split": 5, "showTotal": True}, {"k": "array", "rows": 7, "cols": 7, "split": 5, "showTotal": True}),
        ({"k": "ruler", "unit": "cm", "length": 30}, {"k": "convert", "pair": "m-cm", "rows": [1, 2]}),
        ({"k": "clock", "time": "2:15", "to": "2:50"}, [{"k": "timeline"}, {"k": "clock", "time": "2:15", "to": "2:50"}]),
        ([{"k": "base10", "a": 576, "b": 249, "op": "+"}, {"k": "pvchart", "digits": "576"}], {"k": "column", "op": "+", "a": 576, "b": 249}),
    ],
    "prereq": [
        ({"k": "fractionlines", "dens": [5, 10], "marks": ["7/5"], "to": 2}, {"k": "fractionlines", "dens": [5, 10], "marks": ["7/5"], "to": 2}),
        ({"k": "mixedfrac", "num": 9, "den": 4}, {"k": "fractionbar", "den": 4, "shaded": 9, "bars": 3}),
        ([{"k": "fractionstrips", "dens": [1, 7], "line": "9/7"}, {"k": "fractionlines", "dens": [7], "marks": ["9/7", "11/7"], "to": 2}], {"k": "fractionlines", "dens": [7], "marks": ["9/7", "11/7"], "to": 2}),
    ],
    "ido": [
        ([{"k": "fractionstrips", "dens": [1, 7], "line": "11/7"}, {"k": "fractionlines", "dens": [7], "marks": ["11/7", "9/7"], "to": 2}], {"k": "fractionlines", "dens": [7], "marks": ["11/7", "9/7"], "to": 2}),
        ([{"k": "fractionstrips", "dens": [1, 5, 10], "line": "7/5"}, {"k": "fractionlines", "dens": [5, 10], "marks": ["7/5", "13/10"], "to": 2}], {"k": "fractionlines", "dens": [5, 10], "marks": ["7/5", "13/10"], "to": 2}),
        ({"k": "numberline", "from": 0, "to": 5, "den": 8, "marks": [1.875, 2.2, 4.75]}, {"k": "numberline", "from": 0, "to": 5, "den": 8, "marks": [1.875, 2.2, 4.75]}),
    ],
    "wedo": [
        ([{"k": "fractionstrips", "dens": [1, 4], "line": "7/4"}, {"k": "fractionlines", "dens": [4], "marks": ["7/4", "9/4"], "to": 3}], {"k": "fractionlines", "dens": [4], "marks": ["7/4", "9/4"], "to": 3}),
        ([{"k": "fractionstrips", "dens": [1, 3, 9], "line": "5/3"}, {"k": "fractionlines", "dens": [3, 9], "marks": ["5/3", "15/9"], "to": 2}], {"k": "fractionlines", "dens": [3, 9], "marks": ["5/3", "15/9"], "to": 2}),
        ([{"k": "fractionstrips", "dens": [1, 4, 12], "line": "2 3/4"}, {"k": "fractionlines", "dens": [4, 12], "marks": ["2 3/4", "2 7/12"], "to": 3}], {"k": "fractionlines", "dens": [4, 12], "marks": ["2 3/4", "2 7/12"], "to": 3}),
        ([{"k": "fractionstrips", "dens": [1, 5, 8], "line": "12/5"}, {"k": "fractionlines", "dens": [5, 8], "marks": ["12/5", "12/8"], "to": 3}], {"k": "fractionlines", "dens": [5, 8], "marks": ["12/5", "12/8"], "to": 3}),
    ],
    "youdo": [
        ([{"k": "fractionstrips", "dens": [1, 3, 6], "line": "5/3"}, {"k": "fractionlines", "dens": [3, 6], "marks": ["5/3", "9/6"], "to": 2}], {"k": "fractionlines", "dens": [3, 6], "marks": ["5/3", "9/6"], "to": 2}),
        ([{"k": "fractionstrips", "dens": [1, 4], "line": "7/4"}, {"k": "fractionlines", "dens": [4], "marks": ["7/4", "11/4"], "to": 3}], {"k": "fractionlines", "dens": [4], "marks": ["7/4", "11/4"], "to": 3}),
        ({"k": "mixedfrac", "num": 21, "den": 8}, {"k": "mixedfrac", "num": 25, "den": 8}),
        ([{"k": "fractionstrips", "dens": [1, 4, 12], "line": "7/4"}, {"k": "fractionlines", "dens": [4, 12], "marks": ["7/4", "22/12"], "to": 3}], {"k": "fractionlines", "dens": [4, 12], "marks": ["7/4", "22/12"], "to": 3}),
        ([{"k": "fractionstrips", "dens": [1, 6], "line": "7/3"}, {"k": "fractionlines", "dens": [6], "marks": ["7/3", "5/6", "15/6", "1 1/3"], "to": 3}], {"k": "fractionlines", "dens": [6], "marks": ["7/3", "5/6", "15/6", "1 1/3"], "to": 3}),
        ([{"k": "fractionstrips", "dens": [1, 8], "line": "9/4"}, {"k": "fractionlines", "dens": [8], "marks": ["9/4", "1 3/8", "3/2", "2 1/2"], "to": 3}], {"k": "fractionlines", "dens": [8], "marks": ["9/4", "1 3/8", "3/2", "2 1/2"], "to": 3}),
        ([{"k": "fractionstrips", "dens": [1, 4, 8], "line": "7/4"}, {"k": "fractionlines", "dens": [4, 8], "marks": ["7/4", "7/8"], "to": 2}], {"k": "fractionlines", "dens": [4, 8], "marks": ["7/4", "7/8"], "to": 2}),
        ([{"k": "fractionstrips", "dens": [1, 3, 8], "line": "9/8"}, {"k": "fractionlines", "dens": [3, 8], "marks": ["9/8", "5/3"], "to": 2}], {"k": "fractionlines", "dens": [3, 8], "marks": ["9/8", "5/3"], "to": 2}),
    ],
    "exit": [
        ([{"k": "fractionstrips", "dens": [1, 2, 4], "line": "5/2"}, {"k": "fractionlines", "dens": [2, 4], "marks": ["5/2", "9/4"], "to": 3}], {"k": "fractionlines", "dens": [2, 4], "marks": ["5/2", "9/4"], "to": 3}),
        ([{"k": "fractionstrips", "dens": [1, 7], "line": "2 3/7"}, {"k": "fractionlines", "dens": [7], "marks": ["2 3/7"], "to": 3}], {"k": "fractionlines", "dens": [7], "marks": ["2 3/7"], "to": 3}),
    ],
})
# ---- end best tools ----
