"""G4 · Add and subtract fractions with the same denominator.
Sources: WRM Y5 Autumn Block 4 (Fractions A) Step 9 teaching slides, worksheet, TA pre-teach, answers, true or false,
and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn as svg: whole fraction bars shaded in one color
per addend (to add), shaded parts crossed out in red (to subtract), and equation rows with write-in boxes."""
import svg
from lessons import SBOX, lines, choices, _gd
from defs._cc_b2 import warm_guide
from defs.g4_recognise_equivalent_fractions import bar
from defs._g4_fractions_b import xeq, fbars, R, cards2, bubble, row, col, C1, C2, C3, C4

O = "o"
M = ("m", None, None, None)


def addbar(d, parts, nb=None, unit=200, h=48, write=False):
    """Whole bars in d parts, shaded part by part: one color per addend."""
    cols = [C1, C2, C3]
    return fbars([R(d, sum(parts), segs=[(n, cols[i]) for i, n in enumerate(parts)], nb=nb)], unit=unit, h=h, label=False, bgap=16, write=write)


def subbar(d, k, cross, nb=None, unit=200, h=48, write=False):
    """Whole bars in d parts, k shaded, the last `cross` of them crossed out."""
    return fbars([R(d, k, fill=C1, cross=cross, nb=nb)], unit=unit, h=h, label=False, bgap=16, write=write)


def c(n, d, i):
    return ("c", n, d, [C1, C2, C3][i])


L = dict(
    id="G4_Add_subtract_fractions_same_denominator", warm_h=30, check_h=50,
    tools=["grid", "numberline", "counters", "multchart"],
    grade="Grade 4",
    title="Add and subtract fractions with the same denominator",
    ican="I can add and subtract fractions with the same denominator.",
    ccss="4.NF.B.3",
    wrm="WRM Year 5 · Autumn Block 4 · Step 9",
    student_intro="In this lesson we will add and subtract fractions with the same denominator.",
    warm4=[
        dict(q='<p class="big">23 × 4 =</p>', a="92", slide="23 × 4 = ___", strand="Multiply", when="fluency", calc=True),
        dict(q=f'Write &lt;, &gt; or =.<div class="vis">{xeq([(7, 4), "o", (9, 4)], fs=40, write=True)}</div>', a="&lt; (7/4 &lt; 9/4)", slide="Write <, > or =: 7/4 ○ 9/4",
             strand="Fractions", when="last week"),
        dict(q='A game starts at 3:35. It ends at 4:20. Find how many minutes.<p class="big"><span class="box"></span> minutes</p>', a="45 minutes",
             slide="A game starts at 3:35 and ends at 4:20. How many minutes?", strand="Time", when="last month"),
        dict(q='Water costs QR 1.35. Buy 2. Pay with QR 5. Find the change.<p class="big">QR <span class="box"></span></p>', a="QR 2.30",
             slide="Water costs QR 1.35. Buy 2. Pay with QR 5. Find the change.", strand="Money", when="last term"),
    ],
    prereq=[
        dict(q=f'How many fifths are shaded?{bar(5, 3, w=200, h=30)}', a="3 fifths (3/5)", slide="How many fifths are shaded?"),
        dict(q=f'Write 6/5 as a mixed number.{xeq([(6, 5), "=", ("m", None, None, 5)], fs=26)}', a="1 1/5", slide="Write 6/5 as a mixed number."),
        dict(q=f'Complete.{xeq(["1", "=", (None, 7)], fs=26)}', a="7/7", slide="1 whole = ___/7"),
    ],
    intro=dict(
        vocab=[("numerator", "the top number: how many parts"), ("denominator", "the bottom number: the size of the part. It stays the same."),
               ("mixed number", "wholes and a fraction, like 1 1/5")],
        svg=col(addbar(5, [2, 4], unit=220), xeq([c(2, 5, 0), "+", c(4, 5, 1), "=", (6, 5), "=", ("m", 1, 1, 5)], fs=38), gap=10),
        rule="When the denominators are the same, add or subtract the numerators. The denominator stays the same.",
        stem="When the denominators are the same, I just add (subtract) the numerators.",
    ),
    ido=[
        dict(wide=True, prompt="Ali eats 2/5 of a bar. Sara eats 4/5 of a bar. Find how much they eat in all.",
             svg=row(fbars([R(5, 2, fill=C1, lab=(2, 5)), R(5, 4, fill=C2, lab=(4, 5))], unit=220, h=46, gap=12, fs=32),
                     col(addbar(5, [2, 4], unit=180, h=46), xeq([c(2, 5, 0), "+", c(4, 5, 1), "=", (None, 5), "=", M], fs=36), gap=10), gap=50),
             work="", a="2/5 + 4/5 = 6/5 = 1 1/5",
             notes="DO: Shade 2 fifths blue, then 4 more fifths orange. 'The first bar is full: 5 fifths is 1 whole. 1 more fifth is in the next bar.' SAY: 'When the denominators are the same, I just add the numerators: 2 + 4 = 6. The denominator stays 5.' 6/5 = 1 1/5."),
        dict(prompt="Add three fractions. Write the answer as a mixed number.",
             svg=col(addbar(8, [3, 3, 7], unit=220, h=46), xeq([c(3, 8, 0), "+", c(3, 8, 1), "+", c(7, 8, 2), "=", (None, 8), "=", M], fs=38), gap=10),
             a="3/8 + 3/8 + 7/8 = 13/8 = 1 5/8",
             notes="THINK ALOUD: 'Same denominator, so I add the numerators: 3 + 3 + 7 = 13. Bottom stays 8.' 'Is 13/8 more than 1? 8 eighths make a whole, 5 eighths left: 1 5/8.'"),
        dict(prompt="Subtract. Cross out the parts you take away.",
             svg=col(subbar(8, 11, 2, unit=220, h=46), xeq([(11, 8), "−", (2, 8), "=", (None, 8), "=", M], fs=36), gap=10),
             a="11/8 − 2/8 = 9/8 = 1 1/8",
             notes="SAY: '11 eighths shaded. Take away 2 eighths: I cross them out.' Count what is left: 9 eighths. 'When I subtract with the same denominator, I just subtract the numerators. 11 − 2 = 9.' 9/8 = 1 1/8."),
    ],
    wedo=[
        dict(prompt="Add. Write the answer as a mixed number.", svg=col(addbar(7, [4, 5], unit=220, h=46), xeq([c(4, 7, 0), "+", c(5, 7, 1), "=", (None, 7), "=", M], fs=36), gap=10),
             a="4/7 + 5/7 = 9/7 = 1 2/7",
             notes="ASK: 'Does the bottom number change?' (No.) '4 + 5?' (9.) 'How many sevenths make 1 whole?' (7.) Partners write 1 2/7."),
        dict(prompt="Subtract. Cross out 1 quarter.", svg=col(subbar(4, 7, 1, unit=200, h=46), xeq([(7, 4), "−", (1, 4), "=", (None, 4), "=", M], fs=36), gap=10),
             a="7/4 − 1/4 = 6/4 = 1 2/4",
             notes="ASK: 'How many quarters are left?' Partner A crosses out, partner B counts. '7 − 1 = 6. 6/4 = 1 2/4.'"),
        dict(prompt="Subtract from 1 whole.", svg=col(subbar(5, 5, 3, unit=320, h=52), xeq(["1", "−", (3, 5), "=", (None, None)], fs=40), gap=10),
             a="1 − 3/5 = 2/5",
             notes="ASK: '1 whole is how many fifths?' (5/5.) 'So 5/5 − 3/5 = 2/5.' Choral: '1 is 5 fifths.'"),
        dict(wide=True, prompt="Tiny adds 2 fractions. Is Tiny right?", svg=col(bubble("Tiny", [(3, 4), "+", (3, 4), "=", (6, 8)], fs=38), addbar(4, [3, 3], unit=220, h=44), gap=8),
             work=f'<p class="choices"><span class="ch">Yes</span><span class="ch">No</span></p>', a="No. 3/4 + 3/4 = 6/4 = 1 2/4. The denominator stays 4. 6/8 is less than 1 whole.",
             notes="Cold call: 'Prove it on the bars.' 'The parts are still quarters. The size of the part did not change, so the bottom stays 4.' 6/8 is less than 1 whole bar, but more than 1 whole bar is shaded."),
    ],
    youdo=[
        dict(stars=1, prompt="Use the bars. Add.", svg=col(addbar(5, [3, 4], unit=220, h=46), xeq([c(3, 5, 0), "+", c(4, 5, 1), "=", (None, 5), "=", M], fs=36), gap=10),
             a="3/5 + 4/5 = 7/5 = 1 2/5"),
        dict(stars=1, prompt="Cross out 3 fifths. Subtract.", svg=col(subbar(5, 9, 0, unit=220, h=46, write=True), xeq([(9, 5), "−", (3, 5), "=", (None, 5), "=", M], fs=36), gap=10),
             a="9/5 − 3/5 = 6/5 = 1 1/5"),
        dict(stars=1, prompt="Add or subtract the numerators.", svg=col(xeq([(4, 7), "+", (2, 7), "=", (None, None)], fs=40), xeq([(8, 7), "−", (3, 7), "=", (None, None)], fs=40), gap=16),
             a="6/7 and 5/7"),
        dict(stars=2, prompt="Find the answers. Write answers greater than 1 as mixed numbers.",
             svg=col(xeq([(5, 6), "+", (4, 6), "=", (None, 6), "=", M], fs=36), xeq([(17, 9), "−", (8, 9), "=", (None, 9), "=", "box"], fs=36), gap=16),
             a="9/6 = 1 3/6 and 9/9 = 1"),
        dict(stars=2, prompt="Find the missing numerators.", svg=col(xeq([(3, 8), "+", (None, 8), "=", (13, 8)], fs=40), xeq([(13, 8), "−", (None, 8), "=", (7, 8)], fs=40), gap=16),
             a="10 (3/8 + 10/8 = 13/8) and 6 (13/8 − 6/8 = 7/8)"),
        dict(stars=2, prompt="Find the answers. Write them as mixed numbers.",
             svg=col(xeq([(7, 9), "+", (2, 9), "+", (8, 9), "=", (None, 9)], fs=38), xeq(["=", M], fs=38), xeq([(21, 5), "−", (2, 5), "−", (3, 5), "=", (None, 5)], fs=38), xeq(["=", M], fs=38), gap=4),
             a="17/9 = 1 8/9 and 16/5 = 3 1/5"),
        dict(stars=3, prompt="Mona has 2 3/8 liters of juice. Mona pours out 9/8 liters. Find how much juice is left.",
             svg=col(xeq([("m", 2, 3, 8), "=", (None, 8)], fs=36), xeq([(None, 8), "−", (9, 8), "=", (None, 8), "=", M, "liters"], fs=34), gap=14),
             a="2 3/8 = 19/8. 19/8 − 9/8 = 10/8 = 1 2/8 liters"),
        dict(stars=3, prompt="Use the cards. Find two pairs with a total of 2.",
             svg=col(cards2([(9, 8), (13, 8), (7, 8), (3, 8)], fs=38, write=False, ch=100), xeq([(None, 8), "+", (None, 8), "=", "2"], fs=36), xeq([(None, 8), "+", (None, 8), "=", "2"], fs=36), gap=8),
             a="9/8 + 7/8 = 16/8 = 2 and 13/8 + 3/8 = 16/8 = 2"),
    ],
    exit=[
        dict(wide=True, prompt="Find 7/9 + 8/9. Write the answer as a mixed number.", svg=xeq([(7, 9), "+", (8, 9), "=", (None, 9), "=", M], fs=44),
             work="", a="15/9 = 1 6/9"),
        dict(wide=True, prompt="Find 3 − 5/7. Use the bars.", svg=col(subbar(7, 21, 5, nb=3, unit=150, h=42), xeq(["3", "−", (5, 7), "=", M], fs=42), gap=10),
             work="", a="3 − 5/7 = 2 2/7"),
    ],
)

# ---------- Guide D (Y5 Aut B4 Step 9), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y5 · Autumn · Block 4 · Step 9 · Add and subtract fractions with the same denominator"
L["guide_url"] = "https://drive.google.com/file/d/1wx6mz4GI0s0YwsdlhhVMiLyqHsQxxZ7G/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>To add or subtract fractions with the same denominator, add or subtract only the numerators; the denominator stays the same, and answers greater than 1 are written as mixed numbers: “When the denominators are the same, I just add / subtract the numerators.”</p>
<div class="dnm"><b>Do not miss:</b> never add the denominators. 2/7 + 4/7 = 6/7, not 6/14. 3/4 + 3/4 is 6/4 = 1 1/2, not 6/8.</div>
<h4>Key model</h4><p>Bars cut into that denominator: shade to add (one color per fraction), cross out to subtract.</p>
<h4>Avoid</h4><p>Different denominators (later steps).</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes, easy to hard. 4 minutes. Rotate: multiply, fractions, time, money.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>A fraction as counted parts: 3 fifths.</li><li>Improper to mixed: 6/5 = 1 1/5.</li><li>1 whole = 7/7.</li></ul>
<div class="dnm"><b>Gate:</b> if students cannot show a fraction as counted equal parts on a bar, run the TA pre-teach: draw 6/10 on a bar, then 6/10 + 2/10: “2 more equal parts need to be shaded in.”</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>numerator</b> = how many parts</li><li><b>denominator</b> = the size of the part, it stays</li><li><b>mixed number</b> = wholes and a fraction</li></ul>
<h4>Teacher words</h4><ul><li>“The denominators are the same. What do we do to the numerators?”</li><li>“Does the bottom number change? Why not?”</li><li>“Show me on the bar: shade more, or cross out.”</li><li>“Your answer is more than 1. Write it as a mixed number.”</li></ul>
<h4>Routine</h4><p>Read it, model it on a bar, say the rule, combine the numerators, convert if more than 1.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Add two fractions on bars: 2/5 + 4/5 = 1 1/5.</li><li>Add three fractions: 13/8 = 1 5/8.</li><li>Subtract by crossing out: 11/8 − 2/8 = 1 1/8.</li></ol>
<h4>Watch for</h4><ul><li><b>Adds the denominators:</b> “The size of the part did not change. Bottom stays.”</li><li><b>Leaves an improper answer:</b> “How many wholes? What is left over?”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A shades or crosses out, partner B writes the calculation and says the rule.</p>
<h4>Watch for</h4><ul><li><b>Stuck on 1 − 3/5:</b> “1 is 5/5. Now subtract.”</li><li><b>Adds when it says subtract:</b> finger on the sign first: “Add or subtract?”</li></ul>
<h4>If stuck</h4><p>Forced choice: “Does the bottom number change, yes or no?” (No.) Then combine the tops.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Fraction strips and bars on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: add or subtract two fractions on a bar, then convert to a mixed number. Leave three-fraction strings and ★★★ until the two-fraction method is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>7/9 + 8/9 = 15/9 = 1 6/9. Shows: adds numerators and converts.</li><li>3 − 5/7 = 2 2/7. Shows: partitions one whole to subtract.</li></ul>
<h4>Show call</h4><p>True or false: 2/7 + 4/7 = 6/14. “Prove it on a bar.” (False: 6/7.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: the 4 warm-up boxes and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stem</h4><p>“When the denominators are the same, I just add (subtract) the numerators.”</p><h4>Support</h4><p>Fraction strips and bar models.</p>""",
}
L["warm_guide"] = warm_guide(['multiply', 'fractions', 'time', 'money'], "Give a multiplication chart for box 1, a clock for box 3 and play money for box 4.")
for p, g in zip(L["prereq"], [
    _gd(intro="We count the shaded fifths.", point="A fraction as counted equal parts: 3 fifths.", say="“How many fifths are shaded?”", ell="Count aloud: “1 fifth, 2 fifths, 3 fifths.”",
        tier2="Touch each shaded part.", watch="Writing 3/2 (shaded over unshaded). “The bottom counts ALL the parts.”",
        stuck="Gate: if this fails, run the TA pre-teach (6/10 on a bar) first."),
    _gd(intro="We write 6/5 as a mixed number.", point="Improper to mixed: 6/5 = 5/5 + 1/5 = 1 1/5.", say="“How many fifths make 1 whole?”", ell="Frame: “6/5 is ___ whole and ___ fifth.”",
        tier2="Draw two bars in fifths and shade 6 parts.", watch="Writing 1 6/5. “Take the whole out first: 6 − 5 = 1 left.”"),
    _gd(intro="We write 1 whole as sevenths.", point="1 whole = 7/7.", say="“1 = how many sevenths?”", ell="Choral: “1 whole is 7 sevenths.”",
        tier2="Shade a whole bar in sevenths.", watch="Writing 1/7. “1 seventh is one part. 1 whole is all 7 parts.”"),
]): p["guide"] = g
L["learn_guide"] = _gd(intro="In this lesson we will add and subtract fractions with the same denominator.", point="Same denominator: add or subtract the numerators; the denominator (the part size) stays.",
                       ell="Pre-teach 3 words only: numerator, denominator, mixed number. Point to the numerators being added and to the unchanged denominator.",
                       student="“When the denominators are the same, I just add (subtract) the numerators.” Rehearse: choral, partner, on your own.",
                       tier2="Model before procedure: one bar per whole, shade to add, cross out to subtract, before writing the calculation.",
                       watch="Adding the denominators (6/14). “The size of the part did not change.”")
for p, g in zip(L["ido"], [
    _gd(intro="We add 2/5 and 4/5.", point="Add on bars: 2/5 + 4/5 = 6/5 = 1 1/5.", say="“The denominators are the same. What do we do to the numerators?”",
        student="“When the denominators are the same, I just add the numerators.”", ell="Point to each color, then to its fraction.",
        tier2="Shade real fifths strips: 2 blue, 4 orange.", watch="Writing 6/10. “Are the parts still fifths? Bottom stays 5.”"),
    _gd(intro="We add 3 fractions.", point="Three fractions: 13/8 = 1 5/8.", say="“Does the bottom number change? Why not?”", student="“8/8 makes one whole, so 13/8 = 1 and 5/8.”",
        ell="Frame: “13 eighths is ___ whole and ___ eighths.”", tier2="Add two fractions first, then the third.",
        watch="Writing 13/24. “Add the tops only.”"),
    _gd(intro="We subtract eighths.", point="Subtract by crossing out: 11/8 − 2/8 = 9/8.", say="“Show me on the bar: cross out.”", student="“When I subtract, I just subtract the numerators.”",
        ell="Say “take away” while crossing out.", tier2="Cross out one part at a time and count what is left.",
        watch="Writing 9/0 or changing the denominator. “Cross out shaded parts only. The bottom stays.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="We add sevenths.", point="Add: 4/7 + 5/7 = 9/7 = 1 2/7.", say="“Does the bottom number change?”", ell="Partners say the rule together.",
        tier2="Count the sevenths across both bars.", watch="Writing 9/14. “Sevenths plus sevenths are still sevenths.”"),
    _gd(intro="We subtract quarters.", point="Subtract: 7/4 − 1/4 = 6/4 = 1 2/4.", say="“How many quarters are left?”", ell="Partner A crosses out, partner B says “6 quarters”.",
        tier2="Cross out on real quarter strips.", watch="Adding: 8/4. “Finger on the sign: add or subtract?”"),
    _gd(intro="We subtract from 1 whole.", point="Whole minus a fraction: 1 = 5/5, so 1 − 3/5 = 2/5.", say="“1 whole is how many fifths?”", ell="Choral: “1 is 5 fifths.”",
        tier2="Shade a whole bar, then cross out 3.", watch="Writing 1 − 3/5 = 3/5 or 2. “Write 1 as 5/5 first.”"),
    _gd(intro="We check what Tiny says.", point="Reject adding denominators: 3/4 + 3/4 = 6/4 = 1 2/4.", say="“True or false? Prove it on the bars.”", student="“False. The denominator stays 4.”",
        ell="Frame: “Tiny is wrong because ___.”", tier2="Count the shaded quarters on the bars.",
        watch="Saying true because 4 + 4 = 8. “Are the parts eighths? Count them.”", reveals="Whether students see the denominator as the part size."),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="Use the bars. Add.", point="Add on bars: 3/5 + 4/5 = 7/5 = 1 2/5.", steps="1. Count the blue and the orange fifths. 2. Add the numerators: 3 + 4. 3. Keep the 5. 4. 5 fifths = 1 whole, so write the mixed number.",
        tell="“Add the top numbers. The bottom number stays the same.”", ell="Say: “3 fifths plus 4 fifths is 7 fifths.”",
        tier2="Count the parts across both bars.", watch="Writing 7/10. “Fifths plus fifths are still fifths.”"),
    _gd(intro="Cross out 3 fifths. Subtract.", point="Subtract by crossing out: 9/5 − 3/5 = 6/5 = 1 1/5.", steps="1. Cross out 3 shaded fifths. 2. Count what is left: 6. 3. Write 6/5. 4. Change to a mixed number.",
        tell="“Cross out from the end. Count what is left.”", ell="Say “take away” as you cross out.",
        tier2="Cross out one part at a time.", watch="Crossing out unshaded parts. “Only cross out shaded parts.”"),
    _gd(intro="Add or subtract.", point="Add or subtract the numerators within 1.", steps="1. Look at the sign. 2. Add or subtract the top numbers. 3. Write the same bottom number.",
        tell="“Look at the sign first: + or −?”", ell="Read each answer: “6 sevenths.”",
        tier2="Draw a quick bar in sevenths.", watch="Adding in the subtraction (8 + 3). “Finger on the sign.”"),
    _gd(intro="Write the answers as mixed numbers.", point="★★ Convert answers: 9/6 = 1 3/6 and 9/9 = 1.", steps="1. Add or subtract the numerators. 2. Is the top bigger than the bottom? 3. Take out the wholes. 4. Write what is left.",
        tell="“Look out: 9/9 is exactly 1 whole.”", ell="Frame: “___ is ___ whole and ___ left.”",
        tier2="Part-whole model: 9/6 = 6/6 + 3/6.", watch="Writing 1 9/9. “9 ninths is 1 whole with nothing left.”"),
    _gd(intro="Find the missing numerators.", point="★★ Missing numerators: 10 and 6.", steps="1. Read the whole: 13/8. 2. Ask: 3 + ? = 13. 3. Ask: 13 − ? = 7. 4. Write over 8.",
        tell="“The bottom number stays 8. Find the missing top number.”", ell="Frame: “3 and ___ make 13.”",
        tier2="Count on with a number line.", watch="Writing 16 for the first (adding 3 + 13). “What do we ADD to 3 to make 13?”"),
    _gd(intro="Add or subtract 3 fractions.", point="★★ Three fractions: 17/9 = 1 8/9 and 16/5 = 3 1/5.", steps="1. Work left to right. 2. Add or subtract the numerators. 3. Keep the denominator. 4. Change to a mixed number.",
        tell="“Look at every sign. Some are + and some are −.”", ell="Read the calculation aloud before you start.",
        tier2="Cover all but the first two fractions.", watch="Adding all of 21, 2 and 3. “The signs are minus.”"),
    _gd(intro="Find how much juice is left.", point="★★★ Change the mixed number first: 19/8 − 9/8 = 10/8 = 1 2/8.", steps="1. Change 2 3/8 to eighths: 19/8. 2. Subtract 9/8. 3. Change 10/8 to a mixed number. 4. Write liters.",
        tell="“Change the mixed number into eighths first.”", ell="Underline “has” and “pours out” (take away).",
        tier2="Draw 3 bars in eighths and shade 19.", watch="Writing 2 3/8 = 23/8. “2 wholes is 16 eighths, plus 3.”", reveals="Uses improper fractions to subtract. Skip if overloaded."),
    _gd(intro="Find 2 pairs with a total of 2.", point="★★★ Pairs that make 2: 2 = 16/8.", steps="1. 2 wholes = 16 eighths. 2. Find two cards whose numerators make 16. 3. Write each pair.",
        tell="“2 wholes is 16 eighths. Look for tops that make 16.”", ell="Frame: “___ and ___ make 16.”",
        tier2="Give the first card (9/8).", watch="Making 2 with 1/8 + 1/8. “2 means 2 WHOLES, not 2 eighths.”", reveals="Links 2 to 16/8. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="Add 7/9 and 8/9.", point="7/9 + 8/9 = 15/9 = 1 6/9.", ell="Read the answer aloud as a mixed number.", tier2="Allow a bar in ninths.",
        watch="Writing 15/18. “The bottom stays 9.”", reveals="Adds numerators and converts to a mixed number."),
    _gd(intro="Find 3 − 5/7.", point="3 − 5/7 = 2 2/7: split one whole into sevenths.", ell="Frame: “1 whole is 7 sevenths.”", tier2="Point to the crossed-out parts in the last bar.",
        watch="Writing 3 − 5/7 = 2/7 or 2 5/7. “2 whole bars are left, and 2 sevenths.”", reveals="Partitions one whole. Students who miss this need the whole-minus-fraction pre-teach tomorrow."),
]): p["guide"] = g
