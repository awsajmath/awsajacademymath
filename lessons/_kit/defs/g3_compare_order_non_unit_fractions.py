"""G3 · Compare and order non-unit fractions.
Sources: WRM Y3 Spring Block 3 (Fractions A) Step 5 teaching slides, worksheet, TA pre-teach, answers, true or false
and its Guide D teaching guide (Curriculum Hub; the files sit under the site's Grade 2 resources). Pictures are
redrawn: two bars of the same length stacked and split into equal parts, < > circles, and fraction cards with
write-in order rows."""
from lessons import SBOX, BOX, choices, _gd
from defs._w09_g3g4 import cmp, xeq, cards2, order_row, row, col, R, C1, C2, C3
from defs._g4_fractions_b import fbars
from defs._g4_fractions import barsm

BARS = lambda fr, unit=360, h=48, write=False: fbars([R(d, 0 if write else n, lab=(n, d), fill=[C1, C2, C3][i]) for i, (n, d) in enumerate(fr)],
                                                     unit=unit, h=h, gap=12, fs=30, write=write)
PAIR = lambda a, b, unit=360, write=False: col(BARS([a, b], unit=unit, write=write), cmp(a, b, fs=40), gap=8)
ORD = lambda fr, asc=True: col(cards2(fr, fs=36, write=False, ch=100), order_row(len(fr), sym="<" if asc else ">", asc=asc, fs=34), gap=10)

L = dict(
    id="G3_Compare_and_order_non_unit_fractions", warm_h=30, check_h=48,
    tools=["grid", "numberline", "counters", "dots"],
    grade="Grade 3",
    title="Compare and order non-unit fractions",
    ican="I can compare and order fractions with the same denominator or the same numerator.",
    ccss="3.NF.A.1, 3.NF.A.3.D",
    wrm="WRM Year 3 · Spring Block 3 · Step 5",
    warm_domains=["Place value", "Add and subtract", "Times", "Money"],
    warm=[
        dict(low=dict(q=f'What is the <b>4</b> worth in 247?{choices([4, 40, 400])}', a="40", slide="What is the 4 worth in 247?  4, 40 or 400?"),
             high=dict(q=f'5 hundreds, 0 tens, 9 ones.<p class="big">{SBOX}</p>', a="509", slide="5 hundreds, 0 tens, 9 ones = ___")),
        dict(low=dict(q=f'<p class="big">45 + 30 = {SBOX}</p>', a="75", slide="45 + 30 = ___"),
             high=dict(q=f'<p class="big">83 − 47 = {SBOX}</p>', a="36", slide="83 − 47 = ___")),
        dict(low=dict(q=f'<p class="big">5 × 4 = {SBOX}</p>', a="20", slide="5 × 4 = ___"),
             high=dict(q=f'<p class="big">8 × 4 = {SBOX}</p>', a="32", slide="8 × 4 = ___")),
        dict(low=dict(q=f'5 nickels.<p class="big">{SBOX} ¢</p>', a="25¢", slide="5 nickels = ___ cents"),
             high=dict(q=f'2 quarters and 3 nickels.<p class="big">{SBOX} ¢</p>', a="65¢", slide="2 quarters and 3 nickels = ___ cents")),
    ],
    prereq=[
        dict(q=f'What fraction is shaded? {barsm(7, 2, w=210, h=34)}<p class="frame">{SBOX} out of {SBOX}</p>', a="2/7", slide="What fraction is shaded?"),
        dict(q=f'What fraction is NOT shaded? {barsm(7, 2, w=210, h=34)}<p class="frame">{SBOX} out of {SBOX}</p>', a="5/7", slide="What fraction is not shaded?"),
        dict(q=f'Which is the numerator? {xeq([(3, 8)], fs=30)}{choices(["3", "8"])}', a="3 (the top number)", slide="In 3/8, which number is the numerator?"),
    ],
    intro=dict(
        vocab=[("numerator", "the top: how many parts we have"), ("denominator", "the bottom: how many equal parts"), ("compare", "decide which is greater")],
        svg=PAIR((5, 7), (2, 7), unit=340),
        rule="Same denominator: the greater the numerator, the greater the fraction. Same numerator: the greater the denominator, the smaller the fraction.",
        stem="___ is greater than ___ because ___.",
    ),
    ido=[
        dict(prompt="Compare 5/7 and 2/7.", svg=PAIR((5, 7), (2, 7)), a="5/7 > 2/7",
             notes="SAY: 'Same size bars. Both in sevenths: same size parts.' Count the shaded parts: 5 and 2. 'When the denominators are the same, the greater the numerator, the greater the fraction.'"),
        dict(prompt="Compare 5/8 and 5/7.", svg=PAIR((5, 8), (5, 7)), a="5/8 < 5/7",
             notes="THINK ALOUD: 'Same numerator: 5 parts each. But eighths are smaller than sevenths.' Point to the bars: the 5/7 bar is longer. 'When the numerators are the same, the greater the denominator, the smaller the fraction.'"),
        dict(prompt="Order from smallest to greatest.", svg=ORD([(3, 9), (8, 9), (1, 9), (5, 9)]), a="1/9, 3/9, 5/9, 8/9",
             notes="SAY: 'All ninths: same size parts. So I just order the numerators: 1, 3, 5, 8.' Write 1/9 < 3/9 < 5/9 < 8/9."),
    ],
    wedo=[
        dict(prompt="Write &lt; or &gt;.", svg=PAIR((3, 10), (7, 10)), a="3/10 < 7/10",
             notes="Partner A counts the shaded parts in each bar; partner B writes the sign. Both say: '3/10 is less than 7/10 because 3 parts is less than 7 parts.'"),
        dict(prompt="Shade the bars. Write &lt; or &gt;.", svg=PAIR((4, 5), (4, 6), unit=340, write=True), a="4/5 > 4/6",
             notes="ASK: 'Same numerator. Which parts are bigger, fifths or sixths?' (Fifths.) Shade 4 of each. 'The 4/5 bar is longer.'"),
        dict(prompt="Order from smallest to greatest.", svg=ORD([(2, 9), (2, 3), (2, 7), (2, 5)]), a="2/9, 2/7, 2/5, 2/3",
             notes="ASK: 'Same numerator: 2 parts each. Which parts are smallest?' (Ninths.) 'The greater the denominator, the smaller the fraction.' Smallest first: 2/9."),
        dict(prompt="Dexter says, “5/8 is greater than 5/6 because 8 is greater than 6.” Do you agree?", svg=BARS([(5, 8), (5, 6)], unit=340),
             work=choices(["Agree", "Disagree"]) + f'<p class="frame">I disagree because {BOX}</p>', a="Disagree. Eighths are smaller parts, so 5/8 < 5/6.",
             notes="Fold two equal strips: one into 8, one into 6. SAY: 'More parts, so each part is smaller.' The 5/6 bar is longer."),
    ],
    youdo=[
        dict(stars=1, prompt="Use the bars. Write &lt; or &gt;.", svg=PAIR((5, 8), (3, 8)), a="5/8 > 3/8"),
        dict(stars=1, prompt="Use the bars. Write &lt; or &gt;.", svg=PAIR((2, 6), (5, 6)), a="2/6 < 5/6"),
        dict(stars=1, prompt="Same denominator. Write &lt; or &gt;.", svg=col(cmp((3, 6), (4, 6), fs=46), cmp((2, 7), (6, 7), fs=46), gap=16), a="3/6 < 4/6 and 2/7 < 6/7"),
        dict(stars=2, prompt="Shade the bars. Write &lt; or &gt;.", svg=PAIR((3, 4), (3, 5), unit=340, write=True), a="3/4 > 3/5"),
        dict(stars=2, prompt="Same numerator. Write &lt; or &gt;.", svg=col(cmp((4, 6), (4, 10), fs=46), cmp((4, 13), (4, 9), fs=46), gap=16), a="4/6 > 4/10 and 4/13 < 4/9"),
        dict(stars=2, prompt="Order from smallest to greatest.", svg=ORD([(7, 9), (2, 9), (4, 9), (1, 9)]), a="1/9, 2/9, 4/9, 7/9"),
        dict(stars=3, prompt="Order from smallest to greatest.", svg=ORD([(3, 8), (3, 4), (3, 10), (3, 5)]), a="3/10, 3/8, 3/5, 3/4"),
        dict(stars=3, prompt="Use a digit card: 1, 2, 4, 5 or 9. What could the missing numerator be?", svg=xeq([(2, 9), "&lt;", (None, 9), "&lt;", "1"], fs=44),
             work=f'<p class="frame">It could be {BOX}</p>', a="4 or 5 (3/9 to 8/9 work; 9/9 = 1 is not less than 1)"),
    ],
    exit=[
        dict(wide=True, work="", prompt="Write &lt; or &gt;.", svg=cmp((5, 6), (2, 6), fs=44), a="5/6 > 2/6"),
        dict(wide=True, work=f'<p class="frame">{BOX} is greater because {BOX}</p>', prompt="Which is greater, 4/5 or 4/7?", svg=cards2([(4, 5), (4, 7)], fs=44, write=True, ch=118),
             a="4/5: fifths are bigger parts than sevenths"),
    ],
)

# ---------- Guide D (Y3 Spr B3 Step 5), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y3 · Spring · Block 3 · Step 5 · Compare and order non-unit fractions"
L["guide_url"] = "https://drive.google.com/file/d/1WgqmSLH1l5V36be4TCmgGJce3KDFsDV4/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>Compare non-unit fractions with same-size bars: “When the denominators are the same, the greater the numerator, the greater the fraction.”</p>
<div class="dnm"><b>Do not miss:</b> same denominator: compare numerators. Same numerator: the greater denominator is the SMALLER fraction.</div>
<h4>Key model</h4><p>Two bars of the same length, stacked, split into equal parts; shade and line up.</p>
<h4>Avoid</h4><p>Comparing bars of different sizes. Equivalent fractions.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>Students do one side: ★ Try this or ★★ Challenge. 4 minutes. Rotate: place value, add and subtract, times, money.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Name a shaded fraction: 2/7.</li><li>Name the unshaded part: 5/7.</li><li>Numerator and denominator.</li></ul>
<div class="dnm"><b>Gate:</b> if students cannot name 2/7 from a bar, stay here. Run the TA pre-teach: count equal parts, then shaded parts.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>numerator</b> = top, how many parts we have</li><li><b>denominator</b> = bottom, how many equal parts</li><li><b>compare</b> = decide which is greater</li></ul>
<h4>Teacher words</h4><ul><li>“Are the bars the same size?”</li><li>“Same denominator: which has more parts?”</li><li>“Same numerator: which parts are bigger?”</li></ul>
<h4>Routine</h4><p>Check the bars, shade, line up, write the sign, say the rule.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Same denominator: 5/7 &gt; 2/7.</li><li>Same numerator: 5/8 &lt; 5/7.</li><li>Order a set with the same denominator.</li></ol>
<h4>Watch for</h4><ul><li><b>Bigger denominator = bigger fraction:</b> fold two equal strips: “More parts, each part smaller.”</li><li><b>&lt; and &gt; confused:</b> “The open mouth faces the bigger one.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A shades or counts; partner B writes the sign; both say the rule.</p>
<h4>Watch for</h4><ul><li><b>Dexter (8 &gt; 6 so 5/8 &gt; 5/6):</b> “Which parts are bigger?”</li><li><b>Shades parts of different sizes:</b> “Use the lines on the bar.”</li></ul>
<h4>If stuck</h4><p>Fold paper strips of the same length.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Fraction strips on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: same denominator compare and order. Leave the ★★★ same-numerator ordering and digit cards until same-denominator is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>5/6 &gt; 2/6. Shows: same denominator, compare numerators.</li><li>4/5 &gt; 4/7. Shows: same numerator, greater denominator is smaller.</li></ul>
<h4>Show call</h4><p>“True or false: 3/8 &gt; 3/5?” (False.) Fold two strips to check.</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (one side) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“When the denominators are the same, the greater the numerator, the greater the fraction.” “When the numerators are the same, the greater the denominator, the smaller the fraction.”</p><h4>Support</h4><p>Fraction strips of the same length.</p>""",
}
L["warm_guide"] = _gd(point="Warm-up is review, not new learning. Students choose one side.", tier2="Read the ★ questions aloud. Have real nickels and quarters.")
L["learn_guide"] = _gd(point="Same denominator: compare numerators. Same numerator: bigger denominator, smaller parts.",
                       ell="Pre-teach 3 words: numerator, denominator, compare. Point top and bottom.",
                       student="“___ is greater than ___ because ___.” Rehearse: choral, partner, alone.",
                       tier2="Two paper strips of the same length; fold and shade before writing.")
for p, g in zip(L["prereq"], [
    _gd(point="Name a shaded fraction.", say="“How many equal parts? How many shaded?”",
        ell="Frame: “___ out of ___ are shaded.”", tier2="Touch and count each part.",
        watch="Writing 2/5 (shaded over unshaded). Response: “The bottom is ALL the parts: 7.”",
        stuck="Gate: if this is not secure, run the TA pre-teach first."),
    _gd(point="Name the part not shaded.", say="“Count the white parts.”",
        ell="Pre-teach “not shaded” = white.", tier2="Cover the shaded parts.",
        watch="Writing 2/7 again. Response: “Count the white parts only.”"),
    _gd(point="The numerator is the top number.", say="“Top is how many we have.”",
        ell="Point top: numerator. Point bottom: denominator. Chorus.", tier2="Forced choice: top or bottom?",
        watch="Choosing 8. Response: “The numerator is on top.”"),
]): p["guide"] = g
for p, g in zip(L["ido"], [
    _gd(point="Same denominator: the greater numerator wins.", say="“Same size parts. Who has more?”",
        student="“5/7 is greater than 2/7 because 5 parts is more than 2 parts.”",
        ell="Frame: “___ is greater than ___ because ___.”", tier2="Count the shaded parts on each bar.",
        steps="1. Same bars? Yes. 2. Same denominator. 3. Compare numerators: 5 and 2. 4. Write &gt;.",
        watch="Writing &lt;. Response: “The open mouth faces the bigger one.”"),
    _gd(point="Same numerator: bigger denominator, smaller parts.", say="“Which parts are bigger, eighths or sevenths?”",
        student="“5/8 is less than 5/7 because eighths are smaller.”",
        ell="Gesture small and big parts with hands.", tier2="Fold strips into 8 and 7.",
        steps="1. Same numerator: 5. 2. Which parts are bigger? Sevenths. 3. Write &lt;.",
        watch="Saying 5/8 is bigger because 8 &gt; 7. Response: “More parts, each part smaller.”"),
    _gd(point="Order fractions with the same denominator.", say="“All ninths. Order the tops.”",
        student="“1/9 is the smallest.”",
        ell="Pre-teach “smallest, greatest”.", tier2="Give cards to move.",
        steps="1. Same denominator? Yes. 2. Order the numerators: 1, 3, 5, 8. 3. Write in order.",
        watch="Starting with 8/9. Response: “Read the caption: smallest first.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="Same denominator on bars.", say="“Count the shaded parts.”", student="“3/10 is less than 7/10.”",
        ell="Partner A counts, partner B writes. Swap.", tier2="Tick each shaded part.",
        watch="Writing &gt;. Response: “Which bar is longer?”"),
    _gd(point="Shade to see: same numerator.", say="“Which parts are bigger?”", student="“4/5 is greater than 4/6.”",
        ell="Frame: “Fifths are bigger than sixths.”", tier2="Shade 4 parts on each, counting aloud.",
        watch="Shading 4 parts in the wrong bar. Response: “Use the label beside each bar.”"),
    _gd(point="Order fractions with the same numerator.", say="“Smallest parts first.”", student="“2/9 is the smallest because ninths are the smallest parts.”",
        ell="Frame: “___ is the smallest because ___.”", tier2="Fold strips into 3, 5, 7, 9.",
        watch="Ordering 2/3, 2/5, 2/7, 2/9. Response: “Greater denominator, smaller fraction.”"),
    _gd(point="Bigger denominator is not a bigger fraction (Dexter).", say="“Which bar is longer?”", student="“I disagree. Eighths are smaller parts.”",
        ell="Thumbs up or down. Frame: “I disagree because ___.”", tier2="Fold equal strips into 8 and 6.",
        watch="Agreeing with Dexter. Response: “More parts, each part smaller.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="Same denominator on bars.",
        steps="1. Count shaded in each bar. 2. More shaded is greater. 3. Write the sign.",
        tell="“Look at which bar is shaded further.”", ell="Frame: “5/8 is greater than 3/8.”",
        tier2="Lay a ruler at the end of the shading.", watch="Writing &lt;. Response: “Which bar is longer?”"),
    _gd(point="Same denominator on bars.",
        steps="1. Count shaded. 2. Compare. 3. Write the sign.",
        tell="“The open mouth faces the bigger fraction.”", ell="Frame: “2/6 is less than 5/6.”",
        tier2="Point and count each shaded part.", watch="Writing &gt;. Response: “Read it: is 2 parts more than 5?”"),
    _gd(point="Same denominator without bars.",
        steps="1. Check the bottoms match. 2. Compare the tops. 3. Write the sign.",
        tell="“Same bottom? Just look at the tops.”", ell="Frame: “When the denominators are the same, ___.”",
        tier2="Draw a quick bar if unsure.", watch="Comparing the bottoms. Response: “The bottoms are the same. Look at the tops.”"),
    _gd(point="★★ Shade to compare: same numerator.",
        steps="1. Shade 3 parts in each bar. 2. Which bar is longer? 3. Write the sign.",
        tell="“Quarters are bigger than fifths.”", ell="Frame: “3/4 is greater than 3/5.”",
        tier2="Count aloud while shading.", watch="Writing &lt; because 5 &gt; 4. Response: “Look at your bars.”"),
    _gd(point="★★ Same numerator without bars.",
        steps="1. Same top? Yes. 2. Smaller bottom = bigger parts. 3. Write the sign.",
        tell="“Same top: the SMALLER bottom wins.”", ell="Frame: “When the numerators are the same, ___.”",
        tier2="Fold strips to check one pair.", watch="Writing 4/13 &gt; 4/9. Response: “Thirteenths are tiny parts.”"),
    _gd(point="★★ Order with the same denominator.",
        steps="1. Same bottom: ninths. 2. Order the tops: 1, 2, 4, 7. 3. Write.",
        tell="“Smallest first. Read the caption.”", ell="Frame: “The smallest is ___.”",
        tier2="Give cards to move.", watch="Ordering by size of card. Response: “Look at the tops.”"),
    _gd(point="★★★ Order with the same numerator.", student="“3/10 is the smallest because tenths are the smallest parts.”",
        steps="1. Same top: 3. 2. Biggest bottom = smallest. 3. Write: 3/10, 3/8, 3/5, 3/4.",
        tell="“Same top: biggest bottom goes first.”", ell="Frame: “___ is the smallest because ___.”",
        tier2="Fold strips into 4, 5, 8, 10.", watch="3/4, 3/5, 3/8, 3/10. Response: “Greater denominator, smaller fraction.”",
        reveals="Applies the same-numerator rule to order."),
    _gd(point="★★★ Find numerators that fit.", student="“4/9 works because 2/9 &lt; 4/9 &lt; 9/9.”",
        steps="1. Bigger than 2/9: top more than 2. 2. Less than 1 (9/9): top less than 9. 3. Check each card.",
        tell="“1 whole is 9/9. Can you use 9?”", ell="Frame: “It could be ___ because ___.”",
        tier2="Use a ninths strip.", watch="Choosing 9. Response: “9/9 = 1. Is 1 less than 1?”",
        reveals="Knows n/n = 1 as an upper limit."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="Same denominator: compare numerators.", ell="Read the prompt aloud. Frame: “5/6 is ___ 2/6.”",
        tier2="Allow a strip.", watch="Writing &lt;. Response: “Which has more parts?”",
        reveals="Compares numerators: 5/6 &gt; 2/6."),
    _gd(point="Same numerator: greater denominator is smaller.", ell="Frame: “___ is greater because ___.”",
        tier2="Allow folding strips.", watch="Choosing 4/7. Response: “Sevenths are smaller parts.”",
        reveals="Reasons about part size: 4/5."),
]): p["guide"] = g
