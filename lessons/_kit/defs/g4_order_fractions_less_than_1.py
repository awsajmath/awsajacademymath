"""G4 · Order fractions less than 1.
Sources: WRM Y5 Autumn Block 4 (Fractions A) Step 7 teaching slides, worksheet, TA pre-teach, answers, true or false,
and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn as svg: 0 to 1 number lines, aligned fraction
bars of the same length, fraction cards and write-in order rows with a 'smallest → greatest' caption."""
import svg
from lessons import BOX, SBOX, choices, _gd
from defs._cc_b2 import warm_guide
from defs.g4_recognise_equivalent_fractions import bar
from defs._g4_fractions_b import xeq, fbars, R, nline, cards2, order_row, bubble, row, col, C1, C2, C3, C4

O = "o"


def bars3(fr, write=False, unit=330, h=44, fs=32):
    """Aligned bars for several fractions (n, d), one color each."""
    cols = [C1, C2, C3, C4]
    return fbars([R(d, 0 if write else n, fill=cols[i % 4], lab=(n, d)) for i, (n, d) in enumerate(fr)], unit=unit, h=h, gap=10, fs=fs, write=write)


def order(fr, asc=True, n=None, cards=True):
    """Fraction cards to order, then the write-in order row."""
    n = n or len(fr)
    parts = [cards2(fr, fs=40, write=False, ch=104)] if cards else []
    return col(*parts, order_row(n, sym="<" if asc else ">", asc=asc, fs=44), gap=10)


def frame(n, sym="&lt;"):
    """A writing frame of n big boxes with sym between (for fractions written by hand)."""
    return '<p class="frame">' + f' {sym} '.join([BOX] * n) + '</p>'


L = dict(
    id="G4_Order_fractions_less_than_1", warm_h=30, check_h=50,
    tools=["numberline", "grid", "multchart", "counters"],
    grade="Grade 4",
    title="Order fractions less than 1",
    ican="I can put fractions in order from smallest to greatest.",
    ccss="4.NF.A.2",
    wrm="WRM Year 5 · Autumn Block 4 · Step 7",
    student_intro="In this lesson we will put fractions in order from smallest to greatest.",
    warm4=[
        dict(q='<p class="big">6 × 9 =</p>', a="54", slide="6 × 9 = ___", strand="Multiply", when="fluency", calc=True),
        dict(q=f'Complete.<div class="vis">{xeq([(1, 4), "=", (None, 12)], fs=40)}</div>', a="3/12", slide="1/4 = ___/12", strand="Fractions", when="last week"),
        dict(q='Find the change. Pay QR 20 for a pen that costs QR 13.<p class="big">QR <span class="box"></span></p>', a="QR 7",
             slide="Pay QR 20 for a pen that costs QR 13. Find the change.", strand="Money", when="last month"),
        dict(q='<p class="big">904 − 518 =</p>', a="386", slide="904 − 518 = ___", strand="Subtract", when="last term", calc=True),
    ],
    prereq=[
        dict(q=f'Circle the greater fraction.{choices(["3/12", "9/12"])}', a="9/12", slide="Circle the greater fraction: 3/12 or 9/12."),
        dict(q=f'Complete. {xeq([(1, 5), "=", (None, 20)], fs=26)}', a="4/20", slide="1/5 = ___/20"),
        dict(q=f'Circle. Ascending order starts with the …{choices(["smallest", "greatest"])}', a="smallest", slide="Circle. Ascending order starts with the smallest or the greatest?"),
    ],
    intro=dict(
        vocab=[("order", "put in a line by size"), ("ascending", "smallest → greatest"), ("descending", "greatest → smallest")],
        svg=col(nline(9, w=520, fs=26, labels={1, 3, 5, 8}, marks=[1, 3, 5, 8]),
                xeq([(1, 9), "<", (3, 9), "<", (5, 9), "<", (8, 9)], fs=36), gap=6),
        rule="Make the fractions easy to compare: the same denominator (or the same numerator). Then put them in order.",
        stem="In ascending order: ___, ___, ___. The smallest is ___.",
    ),
    ido=[
        dict(wide=True, prompt="Order 5/9, 1/9, 8/9, 3/9. Start with the smallest.",
             svg=row(nline(9, w=480, fs=30, labels="ends"), order_row(4, fs=44), gap=50),
             work="", a="1/9, 3/9, 5/9, 8/9",
             notes="DO: Say 'Ascending: smallest first.' Mark each ninth on the line: 1, 3, 5, 8 jumps from 0. SAY: 'Same denominator, so the fractions are in the order of the numerators.' Read the line from left to right and write 1/9 < 3/9 < 5/9 < 8/9."),
        dict(prompt="Order 5/9, 5/7, 5/12. Start with the greatest.", svg=col(bars3([(5, 7), (5, 9), (5, 12)]), order_row(3, sym=">", asc=False, fs=40), gap=8), work="",
             a="5/7, 5/9, 5/12",
             notes="THINK ALOUD: 'Same numerator: 5 parts each. Which parts are biggest? Sevenths.' Trace the shaded lengths. 'The smaller the denominator, the greater the fraction.' Write 5/7 > 5/9 > 5/12."),
        dict(prompt="Make the denominators the same. Order 3/10, 1/5, 3/4. Start with the smallest.",
             svg=col(row(xeq([(3, 10), "=", (None, 20)], fs=32), xeq([(1, 5), "=", (None, 20)], fs=32), xeq([(3, 4), "=", (None, 20)], fs=32), gap=20),
                     order_row(3, fs=38), gap=14),
             a="6/20, 4/20, 15/20, so 1/5, 3/10, 3/4",
             notes="SAY: 'Tenths, fifths, quarters: all different sizes. 20 is in the 10, 5 and 4 times tables.' Convert each: × 2, × 4, × 5. 'Now order 4, 6, 15 twentieths. Then write the ORIGINAL fractions.'"),
    ],
    wedo=[
        dict(prompt="Mark 2/8, 7/8 and 5/8 on the line. Write them in ascending order.", svg=col(nline(8, w=520, fs=32), order_row(3, fs=44), gap=6),
             a="2/8, 5/8, 7/8",
             notes="ASK: 'Ascending or descending?' (Ascending: smallest first.) Partners point to 2/8, 5/8, 7/8 on the line. 'Same denominator, so order the numerators.'"),
        dict(prompt="Order 3/5, 3/10, 3/8. Start with the greatest.", svg=order([(3, 5), (3, 10), (3, 8)], asc=False),
             a="3/5, 3/8, 3/10",
             notes="ASK: 'What is the same?' (The numerators.) 'Which has the biggest parts?' (Fifths.) Choral: 'Same numerator, the greater denominator is smaller.'"),
        dict(prompt="Use the bars. Order 7/12, 5/6, 3/4. Start with the greatest.",
             svg=col(bars3([(7, 12), (5, 6), (3, 4)]), row(xeq([(5, 6), "=", (None, 12)], fs=36), xeq([(3, 4), "=", (None, 12)], fs=36), gap=40),
                     order_row(3, sym=">", asc=False, fs=36), gap=8),
             work="",
             a="5/6 = 10/12, 3/4 = 9/12, so 5/6, 3/4, 7/12",
             notes="ASK: '6 × what = 12? 4 × what = 12?' Partner A converts 5/6, partner B converts 3/4. 'Now 10, 9, 7 twelfths, greatest first.' Check with the bars."),
        dict(prompt="Omar orders the fractions, greatest first. Find Omar's mistake.",
             svg=col(bubble("Omar", [(1, 10), ">", (2, 5), ">", (1, 2)], fs=38), order_row(3, sym=">", asc=False, fs=34), gap=8),
             a="Omar ordered by the denominators. 1/2 = 5/10, 2/5 = 4/10, so 1/2 > 2/5 > 1/10.",
             notes="Cold call: 'Is 1/10 really the greatest?' 'Omar looked at the big 10. Make them all tenths: 1/10, 4/10, 5/10.' Write the right order together."),
    ],
    youdo=[
        dict(stars=1, prompt="Circle 3/8, 7/8 and 5/8 on the line. Write them in ascending order.", svg=col(nline(8, w=520, fs=32), order_row(3, fs=44), gap=6),
             a="3/8, 5/8, 7/8"),
        dict(stars=1, prompt="Shade the bars. Write the fractions in order, smallest first.", svg=col(bars3([(2, 5), (2, 3), (2, 7)], write=True), order_row(3, fs=40), gap=8), work="",
             a="2/7, 2/5, 2/3"),
        dict(stars=1, prompt="Write the fractions in ascending order.", svg=order([(4, 9), (1, 9), (7, 9), (2, 9)]),
             a="1/9, 2/9, 4/9, 7/9"),
        dict(stars=2, prompt="Write the fractions in descending order.", svg=order([(4, 7), (4, 5), (4, 9), (4, 11)], asc=False),
             a="4/5, 4/7, 4/9, 4/11"),
        dict(stars=2, prompt="Make the denominators 12. Then write the fractions in ascending order.",
             svg=col(row(xeq([(2, 3), "=", (None, 12)], fs=32), xeq([(5, 6), "=", (None, 12)], fs=32), xeq([(1, 4), "=", (None, 12)], fs=32), xeq([(7, 12)], fs=32), gap=16),
                     order([(2, 3), (5, 6), (7, 12), (1, 4)], cards=False), gap=12),
             a="2/3 = 8/12, 5/6 = 10/12, 1/4 = 3/12, so 1/4, 7/12, 2/3, 5/6"),
        dict(stars=2, prompt="Make the denominators 16. Then write the fractions in descending order.",
             svg=col(row(xeq([(3, 4), "=", (None, 16)], fs=32), xeq([(5, 8), "=", (None, 16)], fs=32), xeq([(1, 2), "=", (None, 16)], fs=32), xeq([(13, 16)], fs=32), gap=16),
                     order([(3, 4), (5, 8), (1, 2), (13, 16)], asc=False, cards=False), gap=12),
             a="3/4 = 12/16, 5/8 = 10/16, 1/2 = 8/16, so 13/16, 3/4, 5/8, 1/2"),
        dict(stars=3, prompt="Find the missing numerator. Write all 4 answers.",
             svg=col(xeq([(3, 5), "<", (None, 15), "<", (9, 10)], fs=40), xeq([(None, 15), (None, 15), (None, 15), (None, 15)], fs=36, gap=30), gap=12),
             a="10/15, 11/15, 12/15, 13/15 (3/5 = 9/15. In thirtieths: 9/10 = 27/30, 13/15 = 26/30, 14/15 = 28/30.)"),
        dict(stars=3, prompt="Find the missing denominator. Find more than one answer.",
             svg=col(xeq([(4, 10), "<", (4, None), "<", (4, 5)], fs=40), xeq([(4, None), (4, None), (4, None)], fs=36, gap=30), gap=12),
             a="6, 7, 8 or 9 (4/9, 4/8, 4/7, 4/6)"),
    ],
    exit=[
        dict(wide=True, prompt="Write 4/5, 1/2, 2/5, 7/10 in ascending order.", svg=order([(4, 5), (1, 2), (2, 5), (7, 10)]),
             work="", a="2/5, 1/2, 7/10, 4/5"),
        dict(wide=True, prompt="Write 1/4, 2/6, 10/12, 5/24 in descending order.", svg=order([(1, 4), (2, 6), (10, 12), (5, 24)], asc=False),
             work="", a="10/12, 2/6, 1/4, 5/24"),
    ],
)

# ---------- Guide D (Y5 Aut B4 Step 7), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y5 · Autumn · Block 4 · Step 7 · Order fractions less than 1"
L["guide_url"] = "https://drive.google.com/file/d/1KwK869yzJGllIcEwpdtnv7cKzYoHgpSB/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>To order three or more fractions below 1, make them comparable (common denominator or common numerator), then read them along a number line: “When fractions have the same denominator, the fractions are in the order of the numerators.”</p>
<div class="dnm"><b>Do not miss:</b> convert first, then order. Omar orders by the raw denominators (1/10 &gt; 2/5 &gt; 1/2), which is exactly backward.</div>
<h4>Key model</h4><p>A 0 to 1 number line and aligned bars to place each fraction.</p>
<h4>Avoid</h4><p>Ordering before converting. Fractions greater than 1 (next step).</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes, easy to hard. 4 minutes. Rotate: multiply facts, fractions, money, subtract.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Compare two fractions: 9/12 &gt; 3/12.</li><li>Equivalent fractions: 1/5 = 4/20.</li><li>Ascending = smallest first.</li></ul>
<div class="dnm"><b>Gate:</b> ordering unit fractions and same-denominator fractions must be secure. Run the instructional assistant pre-teach: 3/8, 1/8, 5/8, 7/8, 2/8 ascending, then 1/5, 1/7, 1/8, 1/4, 1/3 descending with bars.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>order</b> = put in a line by size</li><li><b>ascending</b> = smallest to greatest</li><li><b>descending</b> = greatest to smallest</li></ul>
<h4>Teacher words</h4><ul><li>“Are we ordering ascending or descending?”</li><li>“What is the same about these fractions?”</li><li>“How can we make all the denominators the same?”</li><li>“Where does each fraction sit on the number line?”</li></ul>
<h4>Routine</h4><p>Read it, convert it, place it on the line, say the order, justify it.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>State the direction.</li><li>Same denominator on a number line: 1/9, 3/9, 5/9, 8/9.</li><li>Same numerator: 5/7 &gt; 5/9 &gt; 5/12.</li><li>Unlike: convert to twentieths, order, then write the originals.</li></ol>
<h4>Watch for</h4><ul><li><b>Mixes up ascending and descending:</b> “Ascending = smallest first. Point on the number line.”</li><li><b>Forgets to rewrite the originals:</b> order the twentieths, then swap back.</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A converts, partner B places on the line and says the order.</p>
<h4>Watch for</h4><ul><li><b>Orders by raw denominators (Omar):</b> “Convert them first, then order. Is 1/10 really the greatest?”</li><li><b>Picks a method before looking at the whole set:</b> “Read all of them first. Same numerators? Same denominators?”</li></ul>
<h4>If stuck</h4><p>Convert on cards students can slide into order.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Number lines, fraction walls and a times table square on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: same-denominator sets and converting to a common denominator, both directions. Leave the missing-value puzzles (★★★) until conversion is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>Ascending: 2/5, 1/2, 7/10, 4/5. Shows: converts to a common denominator, then orders.</li><li>Descending: 10/12, 2/6, 1/4, 5/24. Shows: orders unlike fractions in the right direction.</li></ul>
<h4>Show call</h4><p>Show Omar's 9/100 &gt; 12/50 &gt; 3/20 &gt; 7/10: “What mistake did Omar make?” (Omar ordered by the denominators. In hundredths: 9, 24, 15, 70, so the right order is 7/10, 12/50, 3/20, 9/100.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: the 4 warm-up boxes and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stem</h4><p>“In ascending order: ___, ___, ___. The smallest is ___.”</p><h4>Support</h4><p>Number lines, a fraction wall and a times table square.</p>""",
}
L["warm_guide"] = warm_guide(['multiply facts', 'fractions', 'money', 'subtract'], "Give a multiplication chart for box 1 and play money for box 3.")
for p, g in zip(L["prereq"], [
    _gd(intro="We compare 2 fractions with the same denominator.", point="Same denominator: compare the numerators.", say="“Same size parts. Which has more?”", ell="Frame: “9/12 is greater than 3/12.”",
        tier2="Draw two twelfths bars.", watch="Choosing 3/12. “Count the parts: 9 is more than 3.”",
        stuck="Gate: if this fails, run the instructional assistant pre-teach (same-denominator ordering) first."),
    _gd(intro="We make an equivalent fraction.", point="Equivalent fractions by multiplying: 1/5 = 4/20.", say="“5 × what = 20? So 1 × 4 = ?”", ell="Say “times 4, times 4” while pointing top and bottom.",
        tier2="Times table square: find 20 in the 5 column.", watch="Writing 16/20 (adding 15). “Multiply, never add.”"),
    _gd(intro="We check the word ascending.", point="Ascending = smallest first.", say="“Ascending: like climbing stairs, start low.”", ell="Gesture: hand climbing up for ascending, down for descending.",
        tier2="Arrow card on the desk: smallest → greatest.", watch="Mixing the two words. “Ascending: going up, smallest first.”"),
]): p["guide"] = g
L["learn_guide"] = _gd(intro="In this lesson we will put fractions in order from smallest to greatest.", point="Make fractions comparable, then order them. Same denominator: order the numerators.",
                       ell="Pre-teach 3 words only: order, ascending, descending. Say each, students repeat with the hand gesture.",
                       student="“In ascending order: ___, ___, ___. The smallest is ___.” Rehearse: choral, partner, on your own.",
                       tier2="Model before procedure: place fractions on a 0 to 1 number line first. Give an arrow strip labeled “smallest → greatest”.",
                       watch="Ordering by the denominators. “Are the parts the same size? Convert first.”")
for p, g in zip(L["ido"], [
    _gd(intro="We order fractions with the same denominator on a number line.", point="Same denominator: order the numerators on a number line.", say="“Are we ordering ascending or descending?”",
        student="“Same denominator, so I order the numerators.”", ell="Point to each fraction on the line as you say it; students echo.",
        tier2="Jump along the line with a finger from 0.", watch="Starting with the greatest. “Ascending: smallest first.”"),
    _gd(intro="We order fractions with the same numerator.", point="Same numerator: the greater denominator is the smaller fraction.", say="“Same numerator. Which has the biggest parts?”",
        student="“Same numerator, so the bigger denominator is smaller.”", ell="Gesture: big parts (hands wide), small parts (hands close).",
        tier2="Lay sevenths, ninths and twelfths strips side by side.", watch="Ordering 5/12, 5/9, 5/7 as greatest first. “Look at the shaded lengths.”"),
    _gd(intro="We make the denominators the same, then order.", point="Unlike fractions: convert to a common denominator, order, then write the originals.", say="“How can we make all the denominators the same?”",
        student="“I converted them all to twentieths.”", ell="Frame: “___ is the same as ___ twentieths.”",
        tier2="Give the multipliers (× 2, × 4, × 5); times table square.", watch="Writing 4/20, 6/20, 15/20 as the answer. “Swap back to the original fractions.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="We mark fractions on a line and order them.", point="Same denominator on a number line: 2/8, 5/8, 7/8.", say="“Where does each fraction sit on the line?”", ell="Partners point and say: “2 eighths, 5 eighths, 7 eighths.”",
        tier2="Count the jumps from 0 for each fraction.", watch="Marking 2/8 at the second tick mark from 1. “Count from 0.”"),
    _gd(intro="We order fractions with the same numerator, greatest first.", point="Same numerator, descending: 3/5, 3/8, 3/10.", say="“What is the same?”", ell="Choral: “Same numerator, the greater denominator is smaller.”",
        tier2="Quick bars: fifths, eighths, tenths.", watch="Ordering by the denominators 10, 8, 5. “Tenths are the smallest parts.”"),
    _gd(intro="We use the bars to make twelfths, then order.", point="Convert to twelfths using the bars, then order: 5/6, 3/4, 7/12.", say="“6 × what = 12? 4 × what = 12?”",
        ell="Partner A converts 5/6, partner B converts 3/4, both say the order.", tier2="Count the twelfths under each shaded bar.",
        watch="Converting 3/4 to 3/12. “Multiply the top too.”", stuck="Line up the bars: the longest shaded bar is the greatest."),
    _gd(intro="We check Omar's order.", point="Reject ordering by denominators: 1/2 &gt; 2/5 &gt; 1/10.", say="“Is 1/10 really the greatest?”",
        student="“Omar ordered by the denominators. I made them all tenths.”", ell="Frame: “Omar is wrong because ___.”",
        tier2="Convert to tenths on cards and slide them into order.", watch="Agreeing with Omar. “Convert them first, then order.”",
        reveals="Whether students check the size, not the digits."),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="Circle the fractions on the line. Write them in order.", point="Same denominator on a number line: 3/8, 5/8, 7/8.", steps="1. Count jumps from 0 to find each fraction. 2. Circle it. 3. Read the line left to right. 4. Write smallest first.",
        tell="“Count the jumps from 0. Left is smaller, right is greater.”", ell="Say each fraction as you circle it.",
        tier2="Finger on 0, jump one eighth at a time.", watch="Counting from 1 backward. “Always start at 0.”"),
    _gd(intro="Shade the bars. Write the fractions in order.", point="Shade, then order same numerators: 2/7, 2/5, 2/3.", steps="1. Shade 2 parts in each bar. 2. Find the shortest shaded part. 3. Write it first. 4. Then the next, then the longest.",
        tell="“Same top number? The bar with the smallest parts is the smallest.”", ell="Frame: “2/7 is the smallest because ___.”",
        tier2="Shade, then put a finger at the end of each shaded part.", watch="Writing 2/3, 2/5, 2/7. “Smallest first: which shaded part is shortest?”"),
    _gd(intro="Write the fractions in ascending order.", point="Same denominator, ascending: order the numerators.", steps="1. Check: same denominator? 2. Order the top numbers: 1, 2, 4, 7. 3. Write each fraction.",
        tell="“Same bottom number? Just order the top numbers.”", ell="Read the order aloud: “1 ninth, 2 ninths …”",
        tier2="Cut out cards and slide them into order.", watch="Copying the cards in the given order. “Find the smallest first.”"),
    _gd(intro="Write the fractions in descending order.", point="★★ Same numerator, descending: 4/5, 4/7, 4/9, 4/11.", steps="1. Check: same numerator? 2. Smallest denominator = biggest parts. 3. Write the greatest first.",
        tell="“Look out: the bigger bottom number makes the fraction smaller.”", ell="Choral the rule before writing.",
        tier2="Quick bars for 4/5 and 4/11 to check.", watch="Writing 4/11 first. “11ths are tiny parts.”"),
    _gd(intro="Make twelfths. Then write the fractions in order.", point="★★ Convert to twelfths, then order ascending.", steps="1. Find the multiplier for each: × 4, × 2, × 3. 2. Write the twelfths. 3. Order the numerators. 4. Write the original fractions.",
        tell="“Do the same to the top and bottom. Write the first fractions in your answer.”", ell="Frame: “___ is the same as ___ twelfths.”",
        tier2="Times table square; convert one fraction at a time.", watch="Leaving 7/12 out of the order. “Count: 4 fractions, 4 boxes.”"),
    _gd(intro="Make sixteenths. Then write the fractions in order.", point="★★ Convert to sixteenths, then order descending.", steps="1. Convert 3/4, 5/8, 1/2 to sixteenths. 2. Compare 12, 10, 8 and 13. 3. Write greatest first.",
        tell="“Descending: start with the greatest.”", ell="Point to the arrow caption: “greatest → smallest”.",
        tier2="Give the multipliers × 4, × 2, × 8.", watch="Starting with the smallest. “Read the caption: greatest first.”"),
    _gd(intro="Find the missing numerators.", point="★★★ Missing numerator between 3/5 and 9/10: make fifteenths.", steps="1. 3/5 = 9/15, so start above 9. 2. Check the top in thirtieths: 9/10 = 27/30. 3. 13/15 = 26/30 is less, but 14/15 = 28/30 is too big. 4. Write 10, 11, 12 and 13.",
        tell="“Change 3/5 to fifteenths first. Then look for numbers just above.”", ell="Frame: “It could be ___ because ___.”",
        tier2="Use a fifteenths number line.", watch="Including 9/15 (it equals 3/5). “It must be greater, not equal.”", reveals="Reasoning with equivalence. Skip if overloaded."),
    _gd(intro="Find the missing denominators.", point="★★★ Missing denominator, same numerator 4: between 4/10 and 4/5.", steps="1. Same numerator: the denominator must be between 5 and 10. 2. Try 6, 7, 8, 9. 3. Write them.",
        tell="“Same top number: a smaller bottom number means a bigger fraction.”", ell="Frame: “4/___ works because ___ is between 5 and 10.”",
        tier2="Forced choice: “Is 4/7 between 4/10 and 4/5? Yes or no?”", watch="Writing 4/11 or 4/4. “Check the size: is it between?”", reveals="Same numerator reasoning. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="Write the fractions in ascending order.", point="Ascending: 4/10, 5/10, 7/10, 8/10, so 2/5, 1/2, 7/10, 4/5.", ell="Read the answer aloud with “is less than”.", tier2="Allow a tenths number line.",
        watch="Ordering by the denominators. “Make them all tenths.”", reveals="Converts to a common denominator, then orders."),
    _gd(intro="Write the fractions in descending order.", point="Descending: 20/24, 8/24, 6/24, 5/24, so 10/12, 2/6, 1/4, 5/24.", ell="Point to the caption: greatest first.", tier2="Give 24 as the common denominator.",
        watch="Writing the order ascending. “Descending: greatest first.”", reveals="Orders unlike fractions in the right direction. Students who mix up the direction need tomorrow's pre-teach."),
]): p["guide"] = g

# ---- 27 Nov QA (qw5 b05): visual / concrete support cards, warm-up notes and pre-loaded tools



def S(concrete, visual, say, tools, ideas=None, ptools=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas:
        d["ideas"] = ideas
    return (d, ptools)


def _sup(L, d):
    """append the support card to each (plain html) note; ptools adds a tools row on top of a note that had none."""
    for sec, lst in d.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, (s, pt) in zip(L[sec], lst):
            g = p["guide"]
            if pt is not None:
                g = _gd(tools=pt) + g
            p["guide"] = g + _gd(support=s)

FL = lambda dens, marks, **k: {"k": "fractionlines", "dens": dens, "marks": marks, **k}
FB = lambda den, sh: {"k": "fractionbar", "den": den, "shaded": sh}
NLf = lambda den, marks: {"k": "numberline", "from": 0, "to": 1, "den": den, "marks": marks}
_sup(L, {
    "prereq": [
        S(["Fold 2 strips into 12 equal parts.", "Color 3 parts on one, 9 on the other.", "Which strip has more colored?"],
          ["Draw 2 twelfths bars. Shade 3 and 9."], "“Same size parts. 9 parts are more than 3 parts.”", [FB(12, 3), FB(12, 9)], ptools=[FB(12, 3), FB(12, 9)]),
        S(["Take a fifths strip. Cut each fifth into 4 equal parts.", "Count the small parts in 1 fifth: 4."],
          ["Draw a fifths bar and a twentieths bar, the same length.", "1 fifth lines up with 4 twentieths."], "“Each fifth is 4 twentieths.”",
          [FL([5, 20], ["1/5", "4/20"])], ptools=[FL([5, 20], ["1/5"])]),
        S(["Put 3 number cards on the table: 1, 5, 9.", "Line them up starting with the smallest."], ["Draw stairs going up: small step first."],
          "“Ascending goes up, like stairs: smallest first.”", [{"k": "numcards", "from": 1, "to": 9, "order": "shuffle"}],
          ptools=[NLf(9, ["1/9", "5/9", "8/9"])]),
    ],
    "ido": [
        S(["Use a ninths strip.", "Put a counter on 1, 3, 5 and 8 ninths.", "Read the counters from left to right."],
          ["Draw a 0 to 1 line in ninths. Mark the 4 fractions."], "“Same size parts, so more parts is greater.”",
          [NLf(9, ["1/9", "3/9", "5/9", "8/9"])], ptools=[NLf(9, ["1/9", "3/9", "5/9", "8/9"])]),
        S(["Take sevenths, ninths and twelfths strips the same length.", "Color 5 parts on each.", "Line up the left ends. Which colored part is longest?"],
          ["Draw the 3 bars one under the other. Shade 5 parts of each."], "“Sevenths are bigger parts, so 5 sevenths is the most.”",
          [FB(7, 5), FB(9, 5), FB(12, 5)], ptools=[FL([7, 9, 12], ["5/7", "5/9", "5/12"])]),
        S(["Take tenths, fifths and quarters strips.", "Cut each into twentieths: 2, 4 and 5 small parts each.", "Count the twentieths in each fraction: 6, 4, 15."],
          ["Draw a 0 to 1 line in twentieths. Mark 4, 6 and 15 twentieths."], "“Same size parts, then we can order them.”",
          [FL([4, 5, 10, 20], ["3/10", "1/5", "3/4"])], ptools=[FL([5, 10, 4], ["3/10", "1/5", "3/4"])]),
    ],
    "wedo": [
        S(["Put counters on 2, 5 and 7 eighths of an eighths strip.", "Read them left to right."], ["Mark the 3 points on the line. Left is smaller."],
          "“Same denominator: order the numerators.”", [NLf(8, ["2/8", "5/8", "7/8"])], ptools=[NLf(8, ["2/8", "5/8", "7/8"])]),
        S(["Take fifths, eighths and tenths strips.", "Color 3 parts on each.", "Line them up. Which is longest?"],
          ["Draw the 3 bars. Shade 3 parts of each."], "“Same numerator: the biggest parts make the greatest fraction.”",
          [FB(5, 3), FB(8, 3), FB(10, 3)], ptools=[FL([5, 8, 10], ["3/5", "3/8", "3/10"])]),
        S(["Use twelfths strips.", "Cover 5 sixths with twelfths: 10. Cover 3 quarters: 9.", "Compare 10, 9 and 7 twelfths."],
          ["Shade the bars. Line up the ends of the shading."], "“The longest shaded bar is the greatest.”",
          [FL([12, 6, 4], ["7/12", "5/6", "3/4"])], ptools=[FL([12, 6, 4], ["7/12", "5/6", "3/4"])]),
        S(["Take tenths, fifths and halves strips.", "Color 1 tenth, 2 fifths and 1 half.", "Line them up. Is 1 tenth the longest?"],
          ["Draw a 0 to 1 line in tenths. Mark 1, 4 and 5 tenths."], "“Omar looked at the 10. Make them all tenths and look at the size.”",
          [FL([10, 5, 2], ["1/10", "2/5", "1/2"])], ptools=[FL([10, 5, 2], ["1/10", "2/5", "1/2"])]),
    ],
    "youdo": [
        S(["Put counters on 3, 5 and 7 eighths of an eighths strip.", "Read them left to right."], ["Circle the 3 points on the line."],
          "“Left is smaller.”", [NLf(8, ["3/8", "5/8", "7/8"])], ptools=[NLf(8, ["3/8", "5/8", "7/8"])]),
        S(["Take fifths, thirds and sevenths strips.", "Color 2 parts on each.", "Line them up from the shortest."],
          ["Shade 2 parts of each bar. Compare the shaded lengths."], "“Sevenths are the smallest parts, so 2 sevenths is smallest.”",
          [FB(5, 2), FB(3, 2), FB(7, 2)], ptools=[FL([7, 5, 3], ["2/7", "2/5", "2/3"])]),
        S(["Write 1, 2, 4 and 7 ninths on cards.", "Slide the cards into order by the numerator."], ["Mark the 4 points on a ninths line."],
          "“Same denominator: order the numerators.”", [NLf(9, ["1/9", "2/9", "4/9", "7/9"])], ptools=[NLf(9, ["1/9", "2/9", "4/9", "7/9"])]),
        S(["Take fifths, sevenths, ninths and elevenths strips.", "Color 4 parts on each.", "Line them up from the longest."],
          ["Draw the 4 bars. Shade 4 parts. Greatest first."], "“Bigger parts make a greater fraction.”",
          [FL([5, 7, 9, 11], ["4/5", "4/7", "4/9", "4/11"])], ptools=[FL([5, 7, 9, 11], ["4/5", "4/7", "4/9", "4/11"])]),
        S(["Use twelfths strips under thirds, sixths and quarters strips.", "Count the twelfths: 8, 10, 3 and 7."],
          ["Mark 3, 7, 8, 10 twelfths on a 0 to 1 line."], "“All twelfths, so order 3, 7, 8, 10.”",
          [FL([12, 3, 6, 4], ["1/4", "7/12", "2/3", "5/6"])], ptools=[FL([12, 3, 6, 4], ["1/4", "7/12", "2/3", "5/6"])]),
        S(["Use sixteenths strips under quarters, eighths and halves.", "Count the sixteenths: 12, 10, 8 and 13."],
          ["Mark the 4 fractions on a sixteenths line. Greatest first."], "“All sixteenths, so order 13, 12, 10, 8.”",
          [FL([16, 4, 8, 2], ["13/16", "3/4", "5/8", "1/2"])], ptools=[FL([16, 4, 8, 2], ["13/16", "3/4", "5/8", "1/2"])]),
        S(["Use a fifteenths strip. 3 fifths covers 9 fifteenths.", "Put counters on 10, 11, 12, 13 fifteenths.", "Check each is less than 9 tenths."],
          ["Fraction lines for fifths, tenths and fifteenths. Mark 3 fifths and 9 tenths."], "“The answers sit between the two marks.”",
          [FL([5, 10, 15], ["3/5", "9/10"])], ptools=[FL([5, 10, 15], ["3/5", "9/10"])]),
        S(["Take strips cut into 5, 6, 7, 8, 9 and 10 parts.", "Color 4 parts on each.", "Which lie between 4 tenths and 4 fifths?"],
          ["Draw the bars for 4 sixths to 4 ninths. Compare with 4 tenths and 4 fifths."], "“Same numerator: denominators between 5 and 10 fit.”",
          [FL([5, 6, 7, 8, 9], ["4/5"]), FB(10, 4)], ptools=[FL([5, 7, 10], ["4/5", "4/7", "4/10"])]),
    ],
    "exit": [
        S(["Use tenths strips under fifths and halves.", "Count tenths: 8, 5, 4, 7."], ["Mark 4, 5, 7, 8 tenths on a line."],
          "“All tenths, then order.”", [FL([10, 5, 2], ["4/5", "1/2", "2/5", "7/10"])], ptools=[FL([10, 5, 2], ["4/5", "1/2", "2/5", "7/10"])]),
        S(["Use twenty-fourths: 1 quarter = 6, 2 sixths = 8, 10 twelfths = 20.", "Order 20, 8, 6, 5 twenty-fourths."],
          ["Draw the bars for quarters, sixths and twelfths, the same length."], "“Greatest first: 20 twenty-fourths.”",
          [FL([4, 6, 12], ["1/4", "2/6", "10/12"])], ptools=[FL([4, 6, 12], ["1/4", "2/6", "10/12"])]),
    ],
})

L["warm4_guides"] = [
    _gd(intro="In this box we multiply 6 × 9.", steps=["Think 6 × 10 = 60.", "Take away 1 group of 6.", "Write 54."],
        point="6 × 9 is 6 groups of 9, which is 6 less than 6 groups of 10.", ell="Frame: “6 times 9 is ___.”",
        tier2="Use the multiplication chart: row 6, column 9.", watch="Writing 56 or 45. Response: “Count in 9s 6 times.”",
        tools=[{"k": "multchart", "hit": [6, 9]}],
        support=dict(concrete=["Make 6 rows of 9 counters.", "Count in 9s."], visual=["Draw a 6 by 10 array. Cross out 1 column: 60 − 6 = 54."],
                     say="“6 groups of 9 make 54.”", tools=[{"k": "array", "rows": 6, "cols": 9, "showTotal": True}])),
    _gd(intro="In this box we make an equivalent fraction.", steps=["4 × 3 = 12.", "So 1 × 3 = 3.", "Write 3 twelfths."],
        point="Each quarter splits into 3 twelfths, so 1 quarter is 3 twelfths.", ell="Frame: “1 quarter is ___ twelfths.”",
        tier2="Lay a quarters strip over a twelfths strip.", watch="Writing 9 (adding 8). Response: “Multiply the top and the bottom by 3.”",
        tools=[FL([4, 12], ["1/4"])],
        support=dict(concrete=["Lay a quarters strip over a twelfths strip.", "Count the twelfths under 1 quarter."],
                     visual=["Draw a bar in 4 parts. Split each part into 3."], say="“1 quarter is the same as 3 twelfths.”", tools=[FL([4, 12], ["1/4", "3/12"])])),
    _gd(intro="In this box we find the change.", steps=["Count on from QR 13 to QR 20.", "13 + 7 = 20.", "Write QR 7."],
        point="Change is the difference between what we pay and the price: 20 − 13 = 7.", ell="Frame: “The change is QR ___.”",
        tier2="Count on with play money from QR 13.", watch="Writing QR 33 (added). Response: “Do we get more or less back?”",
        tools=[{"k": "coins", "bills": [10, 10], "price": "QR 13"}],
        support=dict(concrete=["Pay with two QR 10 notes.", "Count on from QR 13 with QR 1 notes to QR 20."],
                     visual=["Number line 13 to 20. Jump 7."], say="“From 13 to 20 is 7.”",
                     tools=[{"k": "numberline", "from": 10, "to": 20, "marks": [13, 20], "jumps": [[13, 20, "+ 7"]]}])),
    _gd(intro="In this box we subtract 904 − 518.", steps=["Ones: 4 − 8: exchange 1 ten. The tens are 0, so exchange 1 hundred first.", "14 − 8 = 6. 9 − 1 = 8 tens. 8 − 5 = 3 hundreds.", "Write 386."],
        point="We exchange so each column has enough; 904 stays the same value.", ell="Frame: “904 − 518 = ___.”",
        tier2="Build 904 with base 10 blocks and exchange.", watch="Writing 414 (took the small digit from the big one). Response: “Can we take 8 from 4? Exchange.”",
        tools=[{"k": "column", "op": "-", "a": 904, "b": 518}],
        support=dict(concrete=["Build 904 with base 10 blocks.", "Exchange 1 hundred for 10 tens, then 1 ten for 10 ones.", "Take away 518."],
                     visual=["Number line: 518 + 2 = 520, + 384 = 904. 2 + 384 = 386."], say="“We exchange so each column has enough.”",
                     tools=[{"k": "column", "op": "-", "a": 904, "b": 518}])),
]


# ---- best tools (BESTTOOLS.md, Tim 27 Nov): 2-3 ranked tools per problem, pre-loaded; support card concrete/visual tools ----
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "hit": [6, 9]}, {"k": "array", "rows": 6, "cols": 9, "showTotal": True}, {"k": "column", "op": "x", "a": "6", "b": "9"}],
        [{"k": "fractionlines", "dens": [4, 12], "marks": ["1/4"]}, {"k": "fractionstrips", "dens": [1, 4, 12], "line": "1/4"}],
        [{"k": "coins", "bills": [10, 10], "price": "QR 13"}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [10, 10], "answer": 20}, {"k": "numberline", "from": 10, "to": 20, "marks": [13, 20], "jumps": [[13, 20, "+ 7"]]}],
        [{"k": "column", "op": "-", "a": 904, "b": 518}, {"k": "base10", "a": 904, "b": 518, "op": "-"}, {"k": "pvchart", "digits": "904"}],
    ],
    "prereq": [
        [{"k": "fractionbar", "den": 12, "shaded": 3}, {"k": "fractionstrips", "dens": [1, 12], "shade": {"12": 3}}, {"k": "numberline", "from": 0, "to": 1, "den": 12, "labels": "ends", "marks": [{"at": "3/12"}]}],
        [{"k": "fractionlines", "dens": [5, 20], "marks": ["1/5"]}, {"k": "fractionstrips", "dens": [1, 5, 20], "line": "1/5"}],
        [{"k": "numberline", "from": 0, "to": 1, "den": 9, "marks": ["1/9", "5/9", "8/9"]}, {"k": "fractionstrips", "dens": [1, 9], "line": "1/9"}, {"k": "numcards", "from": 1, "to": 9, "order": "shuffle"}],
    ],
    "ido": [
        [{"k": "numberline", "from": 0, "to": 1, "den": 9, "marks": ["1/9", "3/9", "5/9", "8/9"]}, {"k": "fractionstrips", "dens": [1, 9], "line": "1/9"}],
        [{"k": "fractionlines", "dens": [7, 9, 12], "marks": ["5/7", "5/9", "5/12"]}, {"k": "fractionstrips", "dens": [1, 7, 9, 12], "line": "5/7"}, {"k": "fractionbar", "den": 7, "shaded": 5}],
        [{"k": "fractionlines", "dens": [5, 10, 4], "marks": ["3/10", "1/5", "3/4"]}, {"k": "fractionstrips", "dens": [1, 4, 5, 10, 20], "line": "3/10"}],
    ],
    "wedo": [
        [{"k": "numberline", "from": 0, "to": 1, "den": 8, "marks": ["2/8", "5/8", "7/8"]}, {"k": "fractionstrips", "dens": [1, 8], "line": "2/8"}],
        [{"k": "fractionlines", "dens": [5, 8, 10], "marks": ["3/5", "3/8", "3/10"]}, {"k": "fractionstrips", "dens": [1, 5, 8, 10], "line": "3/5"}, {"k": "fractionbar", "den": 5, "shaded": 3}],
        [{"k": "fractionlines", "dens": [12, 6, 4], "marks": ["7/12", "5/6", "3/4"]}, {"k": "fractionstrips", "dens": [1, 4, 6, 12], "line": "7/12"}],
        [{"k": "fractionlines", "dens": [10, 5, 2], "marks": ["1/10", "2/5", "1/2"]}, {"k": "fractionstrips", "dens": [1, 2, 5, 10], "line": "1/10"}],
    ],
    "youdo": [
        [{"k": "numberline", "from": 0, "to": 1, "den": 8, "marks": ["3/8", "5/8", "7/8"]}, {"k": "fractionstrips", "dens": [1, 8], "line": "3/8"}],
        [{"k": "fractionlines", "dens": [7, 5, 3], "marks": ["2/7", "2/5", "2/3"]}, {"k": "fractionstrips", "dens": [1, 3, 5, 7], "line": "2/7"}, {"k": "fractionbar", "den": 5, "shaded": 2}],
        [{"k": "numberline", "from": 0, "to": 1, "den": 9, "marks": ["1/9", "2/9", "4/9", "7/9"]}, {"k": "fractionstrips", "dens": [1, 9], "line": "1/9"}],
        [{"k": "fractionlines", "dens": [5, 7, 9, 11], "marks": ["4/5", "4/7", "4/9", "4/11"]}, {"k": "fractionstrips", "dens": [1, 5, 7, 9, 11], "line": "4/5"}],
        [{"k": "fractionlines", "dens": [12, 3, 6, 4], "marks": ["1/4", "7/12", "2/3", "5/6"]}, {"k": "fractionstrips", "dens": [1, 3, 4, 6, 12], "line": "1/4"}],
        [{"k": "fractionlines", "dens": [16, 4, 8, 2], "marks": ["13/16", "3/4", "5/8", "1/2"]}, {"k": "fractionstrips", "dens": [1, 2, 4, 8, 16], "line": "13/16"}],
        [{"k": "fractionlines", "dens": [5, 10, 15], "marks": ["3/5", "9/10"]}, {"k": "fractionstrips", "dens": [1, 5, 10, 15], "line": "3/5"}],
        [{"k": "fractionlines", "dens": [5, 7, 10], "marks": ["4/5", "4/7", "4/10"]}, {"k": "fractionstrips", "dens": [1, 5, 6, 7, 8], "line": "4/5"}, {"k": "fractionbar", "den": 10, "shaded": 4}],
    ],
    "exit": [
        [{"k": "fractionlines", "dens": [10, 5, 2], "marks": ["4/5", "1/2", "2/5", "7/10"]}, {"k": "fractionstrips", "dens": [1, 2, 5, 10], "line": "4/5"}],
        [{"k": "fractionlines", "dens": [4, 6, 12], "marks": ["1/4", "2/6", "10/12"]}, {"k": "fractionstrips", "dens": [1, 4, 6, 12], "line": "1/4"}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "array", "rows": 6, "cols": 9, "showTotal": True}, {"k": "array", "rows": 6, "cols": 9, "showTotal": True}),
        ({"k": "fractionlines", "dens": [4, 12], "marks": ["1/4", "3/12"]}, {"k": "fractionlines", "dens": [4, 12], "marks": ["1/4", "3/12"]}),
        ({"k": "coins", "bills": [10, 10], "price": "QR 13"}, {"k": "numberline", "from": 10, "to": 20, "marks": [13, 20], "jumps": [[13, 20, "+ 7"]]}),
        ([{"k": "base10", "a": 904, "b": 518, "op": "-"}, {"k": "pvchart", "digits": "904"}], {"k": "numberline", "from": 386, "to": 904, "open": True, "jumps": [[904, 386, "−518"]]}),
    ],
    "prereq": [
        ([{"k": "paperfold", "shape": "strip", "parts": 12, "shade": 3}, {"k": "fractionbar", "den": 12, "shaded": 3}], {"k": "fractionbar", "den": 12, "shaded": 3}),
        ({"k": "fractionlines", "dens": [5, 20], "marks": ["1/5", "4/20"]}, {"k": "fractionlines", "dens": [5, 20], "marks": ["1/5", "4/20"]}),
        ({"k": "numcards", "from": 1, "to": 9, "order": "shuffle"}, {"k": "numberline", "from": 0, "to": 1, "den": 9, "marks": ["1/9", "5/9", "8/9"]}),
    ],
    "ido": [
        ({"k": "numberline", "from": 0, "to": 1, "den": 9, "marks": ["1/9", "3/9", "5/9", "8/9"]}, {"k": "numberline", "from": 0, "to": 1, "den": 9, "marks": ["1/9", "3/9", "5/9", "8/9"]}),
        ([{"k": "fractionstrips", "dens": [1, 7, 9, 12], "line": "5/7"}, {"k": "fractionbar", "den": 7, "shaded": 5}], {"k": "fractionbar", "den": 7, "shaded": 5}),
        ([{"k": "fractionstrips", "dens": [1, 4, 5, 10], "line": "3/10"}, {"k": "fractionlines", "dens": [5, 10, 4], "marks": ["3/10", "1/5", "3/4"]}], {"k": "fractionlines", "dens": [4, 5, 10, 20], "marks": ["3/10", "1/5", "3/4"]}),
    ],
    "wedo": [
        ({"k": "numberline", "from": 0, "to": 1, "den": 8, "marks": ["2/8", "5/8", "7/8"]}, {"k": "numberline", "from": 0, "to": 1, "den": 8, "marks": ["2/8", "5/8", "7/8"]}),
        ([{"k": "fractionstrips", "dens": [1, 5, 8, 10], "line": "3/5"}, {"k": "fractionbar", "den": 5, "shaded": 3}], {"k": "fractionbar", "den": 5, "shaded": 3}),
        ([{"k": "fractionstrips", "dens": [1, 4, 6, 12], "line": "7/12"}, {"k": "fractionlines", "dens": [12, 6, 4], "marks": ["7/12", "5/6", "3/4"]}], {"k": "fractionlines", "dens": [12, 6, 4], "marks": ["7/12", "5/6", "3/4"]}),
        ([{"k": "fractionstrips", "dens": [1, 2, 5, 10], "line": "1/10"}, {"k": "fractionlines", "dens": [10, 5, 2], "marks": ["1/10", "2/5", "1/2"]}], {"k": "fractionlines", "dens": [10, 5, 2], "marks": ["1/10", "2/5", "1/2"]}),
    ],
    "youdo": [
        ({"k": "numberline", "from": 0, "to": 1, "den": 8, "marks": ["3/8", "5/8", "7/8"]}, {"k": "numberline", "from": 0, "to": 1, "den": 8, "marks": ["3/8", "5/8", "7/8"]}),
        ([{"k": "fractionstrips", "dens": [1, 3, 5, 7], "line": "2/7"}, {"k": "fractionbar", "den": 5, "shaded": 2}], {"k": "fractionbar", "den": 5, "shaded": 2}),
        ({"k": "numberline", "from": 0, "to": 1, "den": 9, "marks": ["1/9", "2/9", "4/9", "7/9"]}, {"k": "numberline", "from": 0, "to": 1, "den": 9, "marks": ["1/9", "2/9", "4/9", "7/9"]}),
        ([{"k": "fractionstrips", "dens": [1, 5, 7, 9, 11], "line": "4/5"}, {"k": "fractionlines", "dens": [5, 7, 9, 11], "marks": ["4/5", "4/7", "4/9", "4/11"]}], {"k": "fractionlines", "dens": [5, 7, 9, 11], "marks": ["4/5", "4/7", "4/9", "4/11"]}),
        ([{"k": "fractionstrips", "dens": [1, 3, 4, 6, 12], "line": "1/4"}, {"k": "fractionlines", "dens": [12, 3, 6, 4], "marks": ["1/4", "7/12", "2/3", "5/6"]}], {"k": "fractionlines", "dens": [12, 3, 6, 4], "marks": ["1/4", "7/12", "2/3", "5/6"]}),
        ([{"k": "fractionstrips", "dens": [1, 2, 4, 8, 16], "line": "13/16"}, {"k": "fractionlines", "dens": [16, 4, 8, 2], "marks": ["13/16", "3/4", "5/8", "1/2"]}], {"k": "fractionlines", "dens": [16, 4, 8, 2], "marks": ["13/16", "3/4", "5/8", "1/2"]}),
        ({"k": "fractionlines", "dens": [5, 10, 15], "marks": ["3/5", "9/10"]}, [{"k": "fractionstrips", "dens": [1, 5, 10, 15], "line": "3/5"}, {"k": "fractionlines", "dens": [5, 10, 15], "marks": ["3/5", "9/10"]}]),
        ([{"k": "fractionstrips", "dens": [1, 5, 7, 10], "line": "4/5"}, {"k": "fractionbar", "den": 10, "shaded": 4}], {"k": "fractionbar", "den": 10, "shaded": 4}),
    ],
    "exit": [
        ([{"k": "fractionstrips", "dens": [1, 2, 5, 10], "line": "4/5"}, {"k": "fractionlines", "dens": [10, 5, 2], "marks": ["4/5", "1/2", "2/5", "7/10"]}], {"k": "fractionlines", "dens": [10, 5, 2], "marks": ["4/5", "1/2", "2/5", "7/10"]}),
        ({"k": "fractionlines", "dens": [4, 6, 12], "marks": ["1/4", "2/6", "10/12"]}, {"k": "fractionlines", "dens": [4, 6, 12], "marks": ["1/4", "2/6", "10/12"]}),
    ],
})
# ---- end best tools ----
