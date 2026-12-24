"""G4 · Decompose a fraction into a sum of fractions (equations and drawings). Custom CCSS lesson #41 · 4.NF.B.3.b.
No White Rose step exists. Sources: the CCSS standard 4.NF.B.3.b (decompose a fraction into a sum of fractions with the
same denominator in more than one way, record each by an equation, justify with a visual fraction model:
3/8 = 1/8 + 1/8 + 1/8; 3/8 = 1/8 + 2/8; 2 1/8 = 1 + 1 + 1/8 = 8/8 + 8/8 + 1/8); the DLM Essential Elements nearest to
it (models of one half and one fourth; whole versus part) for the
SPED access notes; the MW4K sheets the site lists (addition sentences from number line jumps, missing-addend fraction
equations), reworded and redrawn. Pictures: fraction bars colored by part so each color matches its addend in the
equation, and number lines with colored jumps."""
import svg
from lessons import BOX, SBOX, lines, choices, _gd
from defs._cc_b2 import warm_guide
from defs.g4_recognise_equivalent_fractions import bar
from defs._g4_fractions_b import xeq, fbars, R, nline, bubble, row, col, C1, C2, C3, C4, C5

C = [C1, C2, C3, C4, C5]


def cbar(d, segs, nb=None, unit=420, h=56, label=False):
    """One fraction bar (or several wholes) in d parts, shaded part by part in colors: segs = [count, count, ...]."""
    k = sum(segs)
    return fbars([R(d, k, segs=[(n, C[i % 5]) for i, n in enumerate(segs)], nb=nb)], unit=unit, h=h, label=label, bgap=18)


def ceq(whole, parts, d, fs=40, blanks=()):
    """whole = (n, d) or ('m', w, n, d); parts = numerators, each on its color patch; blanks = indexes to leave empty."""
    items = [whole, "="]
    for i, n in enumerate(parts):
        if i:
            items.append("+")
        items.append(("c", None if i in blanks else n, d, C[i % 5]))
    return xeq(items, fs=fs, write=bool(blanks))


def blank_eq(whole, k, fs=38):
    """whole = ___ + ___ (+ ...) with k empty fractions."""
    items = [whole, "="]
    for i in range(k):
        if i:
            items.append("+")
        items.append((None, None))
    return xeq(items, fs=fs, write=True)


L = dict(
    id="G4_Decompose_a_fraction", warm_h=30, check_h=50,
    tools=["numberline", "grid", "counters", "multchart"],
    grade="Grade 4",
    title="Decompose a fraction into a sum of fractions (equations and drawings)",
    ican="I can break a fraction into parts and write it as an addition.",
    ccss="4.NF.B.3.b",
    wrm="Custom CCSS lesson · #41",
    student_intro="In this lesson we will break a fraction into parts and write it as an addition.",
    warm4=[
        dict(q='<p class="big">36 ÷ 4 =</p>', a="9", slide="36 ÷ 4 = ___", strand="Divide", when="fluency", calc=True),
        dict(q=f'Complete.<div class="vis">{xeq([(3, 4), "=", (None, 8)], fs=40)}</div>', a="6/8", slide="3/4 = ___/8", strand="Fractions", when="last week"),
        dict(q='Find the perimeter. A rectangle is 18 cm by 12 cm.<p class="big"><span class="box"></span> cm</p>', a="60 cm",
             slide="A rectangle is 18 cm by 12 cm. Find the perimeter.", strand="Measure", when="last month"),
        dict(q='Find the change. Pay QR 50 for a book that costs QR 37.<p class="big">QR <span class="box"></span></p>', a="QR 13",
             slide="Pay QR 50 for a book that costs QR 37. Find the change.", strand="Money", when="last term"),
    ],
    prereq=[
        dict(q=f'How many eighths are shaded?{bar(8, 3, w=200, h=30)}<p class="big">{SBOX} eighths</p>', a="3 eighths (3/8)", slide="How many eighths are shaded?"),
        dict(q=f'Complete. {xeq(["1", "=", (None, 5)], fs=26)}', a="5/5", slide="1 whole = ___/5"),
        dict(q=f'Complete.<p class="big">5 = 2 + {SBOX}</p>', a="3", slide="5 = 2 + ___"),
    ],
    intro=dict(
        vocab=[("decompose", "break into parts"), ("unit fraction", "1 on top, like 1/8"), ("sum", "the total when you add")],
        svg=col(cbar(8, [1, 2], unit=440, h=54), ceq((3, 8), [1, 2], 8, fs=40), gap=10),
        rule="Break the fraction into parts with the SAME denominator. Add the numerators to check: they make the whole fraction.",
        stem="___ is the same as ___ + ___.",
    ),
    ido=[
        dict(wide=True, prompt="Decompose 3/8 in two ways. Each color is one part.",
             svg=row(col(cbar(8, [1, 1, 1], unit=360, h=50), ceq((3, 8), [1, 1, 1], 8, fs=38), gap=8),
                     col(cbar(8, [1, 2], unit=360, h=50), ceq((3, 8), [1, 2], 8, fs=38), gap=8), gap=50),
             work="", a="3/8 = 1/8 + 1/8 + 1/8 and 3/8 = 1/8 + 2/8",
             notes="DO: Point to the first bar: 'Three eighths, each one a different color. 1 eighth plus 1 eighth plus 1 eighth.' Point to the second bar: 'Same 3 eighths, now 1 eighth and 2 eighths.' SAY: 'The denominator stays 8. The numerators add up to 3: 1 + 1 + 1 = 3 and 1 + 2 = 3.'"),
        dict(prompt="Use the jumps. Write 5/6 as a sum.", svg=col(nline(6, w=540, fs=30, hops=[(2, C1, (2, 6)), (3, C2, (3, 6))]), ceq((5, 6), [2, 3], 6, fs=38), gap=4),
             a="5/6 = 2/6 + 3/6",
             notes="THINK ALOUD: 'The blue jump is 2 sixths. The orange jump is 3 more sixths. Together they land on 5/6.' Write 5/6 = 2/6 + 3/6. 'Check: 2 + 3 = 5. The denominator stays 6.'"),
        dict(prompt="Decompose 2 1/8 into wholes and eighths.",
             svg=col(cbar(8, [8, 8, 1], nb=3, unit=170, h=44), ceq(("m", 2, 1, 8), [8, 8, 1], 8, fs=34), gap=8),
             a="2 1/8 = 1 + 1 + 1/8 = 8/8 + 8/8 + 1/8",
             notes="SAY: '2 1/8 is 2 wholes and 1 eighth. Each whole bar is 8 eighths.' Point to each color: '8/8 is 1 whole, another 8/8 is 1 whole, then 1/8.' Write both: 1 + 1 + 1/8 and 8/8 + 8/8 + 1/8."),
    ],
    wedo=[
        dict(prompt="Color 5/6 in two colors. Write the sum.", svg=col(fbars([R(6, 0)], unit=420, h=56, label=False, write=True), blank_eq((5, 6), 2), gap=10),
             a="For example 5/6 = 2/6 + 3/6 (or 1/6 + 4/6)",
             notes="ASK: 'How many sixths do we color?' (5.) Partners choose a split: 'I colored 2 blue and 3 orange.' Write the sum. 'Did the denominator change?' (No.) Compare different answers: all correct if the numerators make 5."),
        dict(prompt="Look at the colors. Complete the sum.", svg=col(cbar(5, [1, 3]), ceq((4, 5), [1, 3], 5, blanks=(0, 1)), gap=10),
             a="4/5 = 1/5 + 3/5",
             notes="ASK: 'How many blue fifths? How many orange fifths?' Write 1/5 + 3/5. 'Check: 1 + 3 = 4.'"),
        dict(prompt="Use the jumps. Find the missing part.", svg=col(nline(10, w=540, fs=30, labels="ends", hops=[(3, C1, (3, 10)), (2, C2, None), (2, C3, (2, 10))]),
                                                              ceq((7, 10), [3, 2, 2], 10, blanks=(1,)), gap=4),
             a="7/10 = 3/10 + 2/10 + 2/10",
             notes="ASK: 'How long is the orange jump? Count the steps.' (2 tenths.) Partner A counts, partner B checks: 3 + 2 + 2 = 7."),
        dict(prompt="Complete. Use the bars.", svg=col(cbar(4, [4, 1], nb=2, unit=200, h=46), ceq(("m", 1, 1, 4), [4, 1], 4, blanks=(0,)), gap=8),
             a="1 1/4 = 4/4 + 1/4",
             notes="ASK: 'How many quarters make 1 whole?' (4.) 'So 1 = 4/4.' Choral: '1 and 1 quarter is the same as 4 quarters plus 1 quarter.'"),
    ],
    youdo=[
        dict(stars=1, prompt="Look at the colors. Complete the sum.", svg=col(cbar(8, [2, 3]), ceq((5, 8), [2, 3], 8, blanks=(0, 1)), gap=10),
             a="5/8 = 2/8 + 3/8"),
        dict(stars=1, prompt="Look at the colors. Complete the sum.", svg=col(cbar(7, [1, 2, 3]), ceq((6, 7), [1, 2, 3], 7, blanks=(0, 1, 2), fs=36), gap=10),
             a="6/7 = 1/7 + 2/7 + 3/7"),
        dict(stars=1, prompt="Use the jumps. Write 6/10 as a sum.", svg=col(nline(10, w=540, fs=30, labels="ends", hops=[(4, C1, ""), (2, C2, "")]), blank_eq((6, 10), 2), gap=4),
             a="6/10 = 4/10 + 2/10"),
        dict(stars=2, prompt="Write 4/5 as a sum of unit fractions.", svg=col(fbars([R(5, 0)], unit=400, h=52, label=False, write=True), blank_eq((4, 5), 4, fs=34), gap=10),
             a="4/5 = 1/5 + 1/5 + 1/5 + 1/5"),
        dict(stars=2, prompt="Write 5/7 in two different ways. Use the bar to help.",
             svg=col(fbars([R(7, 0)], unit=300, h=56, label=False, write=True), blank_eq((5, 7), 2, fs=40), blank_eq((5, 7), 2, fs=40), gap=8),
             a="For example 5/7 = 1/7 + 4/7 and 5/7 = 2/7 + 3/7"),
        dict(stars=2, prompt="Find the missing numerators.", svg=col(xeq([(7, 9), "=", (2, 9), "+", (None, 9), "+", (3, 9)], fs=38), xeq([(9, 12), "=", (None, 12), "+", (4, 12)], fs=38), gap=16),
             a="2 (2/9) and 5 (5/12)"),
        dict(stars=3, prompt="Decompose 2 3/5. Use the bars.", svg=col(cbar(5, [5, 5, 3], nb=3, unit=170, h=44),
                                                                     xeq([("m", 2, 3, 5), "=", "1", "+", "1", "+", (3, 5)], fs=34),
                                                                     xeq([("m", 2, 3, 5), "=", (None, 5), "+", (None, 5), "+", (3, 5)], fs=34), gap=6),
             a="2 3/5 = 5/5 + 5/5 + 3/5"),
        dict(stars=3, prompt="Hamad is wrong. Explain the mistake. Write it the right way.", svg=bubble("Hamad", [(4, 10), "=", (1, 5), "+", (3, 5)], fs=44),
             work=lines(2) + f'<div class="vis">{blank_eq((4, 10), 2, fs=36)}</div>', a="Hamad split the denominator too. The denominator stays 10: 4/10 = 1/10 + 3/10 (or 2/10 + 2/10). (1/5 + 3/5 = 4/5, too big.)"),
    ],
    exit=[
        dict(wide=True, prompt="Write 4/6 as a sum in two different ways.", svg=col(blank_eq((4, 6), 2, fs=40), blank_eq((4, 6), 3, fs=40), gap=14),
             work="", a="For example 1/6 + 3/6, 2/6 + 2/6, 1/6 + 1/6 + 2/6"),
        dict(wide=True, prompt="Complete the sum.", svg=col(cbar(5, [5, 2], nb=2, unit=200, h=46), xeq([("m", 1, 2, 5), "=", (None, 5), "+", (2, 5)], fs=40), gap=10),
             work="", a="1 2/5 = 5/5 + 2/5"),
    ],
)

# ---------- Awsaj custom guide (Guide D format), 4.NF.B.3.b ----------
L["guide_src"] = "Awsaj custom guide (Guide D format) · 4.NF.B.3.b"
L["guide_url"] = ""
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>A fraction can be broken into smaller fractions with the same denominator in more than one way, and each way is written as an addition: “3/8 is the same as 1/8 + 2/8.”</p>
<div class="dnm"><b>Do not miss:</b> the denominator never changes when we decompose. Only the numerator is split: 3/8 = 1/8 + 2/8, never 1/4 + 2/4.</div>
<h4>Key model</h4><p>A fraction bar colored by part, each color matching one addend. Then a number line with colored jumps.</p>
<h4>Avoid</h4><p>Different denominators in one sum. Adding fractions as a new skill (next lesson): today we split, then check by adding the numerators.</p>
<h4>Standard</h4><p>4.NF.B.3.b. The site lists no Essential Element for this standard. SPED access starts from halves and fourths, and from telling a whole from a part.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes, easy to hard. 4 minutes. Rotate: divide, fractions, measure, money.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Count unit fractions: 3 eighths.</li><li>1 whole = 5/5.</li><li>Number bonds: 5 = 2 + 3 = 1 + 4.</li></ul>
<div class="dnm"><b>Gate:</b> if students cannot count a shaded bar as unit fractions (“1 eighth, 2 eighths, 3 eighths”), stay concrete: fold a paper strip into 8 and count the parts aloud before any equation.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>decompose</b> = break into parts</li><li><b>unit fraction</b> = 1 on top, like 1/8</li><li><b>sum</b> = the total when you add</li></ul>
<h4>Teacher words</h4><ul><li>“How many eighths in each color?”</li><li>“Does the denominator change?”</li><li>“Can you find another way?”</li><li>“Check: do the numerators add up to the whole fraction?”</li></ul>
<h4>Routine</h4><p>Count the parts, color the parts, write each color as a fraction, add the numerators to check.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>3/8 in two ways on colored bars.</li><li>5/6 on a number line with two jumps.</li><li>2 1/8 = 1 + 1 + 1/8 = 8/8 + 8/8 + 1/8.</li></ol>
<h4>Watch for</h4><ul><li><b>Splits the denominator:</b> “The parts are still eighths. The bottom number stays 8.”</li><li><b>Numerators do not add up:</b> “Check: 1 + 2 = 3?”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partners color the same bar in different ways, then compare: “I colored ___ and ___. You colored ___ and ___. Both make ___.”</p>
<h4>Watch for</h4><ul><li><b>Thinks there is only one answer:</b> collect different answers on the board; all are right if the numerators add up.</li><li><b>Forgets that 1 whole = d/d:</b> “How many quarters make 1 whole?”</li></ul>
<h4>If stuck</h4><p>Forced choice: “Is it 2/10 or 3/10? Count the steps.”</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Colored pencils, fraction strips and number lines on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: read a colored bar as a sum, and write one decomposition. Leave mixed numbers and Hamad (★★★) until splitting is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>4/6 two ways. Shows: more than one decomposition, same denominator.</li><li>1 2/5 = 5/5 + 2/5. Shows: a whole is d/d.</li></ul>
<h4>Show call</h4><p>Show 5/12 = 2/6 + 3/6: “What mistake was made?” (The denominator was split too: 6 + 6 = 12. 2/6 + 3/6 = 5/6. It should be 5/12 = 2/12 + 3/12.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: the 4 warm-up boxes and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stem</h4><p>“___ is the same as ___ + ___.”</p><h4>Support</h4><p>Colored pencils, fraction strips and number lines.</p>""",
}
L["warm_guide"] = warm_guide(['divide', 'fractions', 'measure', 'money'], "Give a multiplication chart for box 1 and play money (QR notes) for box 4.")
for p, g in zip(L["prereq"], [
    _gd(intro="We count the shaded eighths.", point="Count unit fractions: 1 eighth, 2 eighths, 3 eighths.", say="“Count the shaded parts with me.”", ell="Say “eighths” together; point to each part.",
        tier2="Fold a paper strip into 8 and shade 3.", watch="Saying 3/5 (counting the unshaded parts as the bottom). “Count ALL the parts for the bottom.”",
        stuck="Gate: if this fails, count parts on paper strips before the lesson."),
    _gd(intro="We write 1 whole as fifths.", point="1 whole = 5/5.", say="“How many fifths make the whole bar?”", ell="Frame: “1 whole is ___ fifths.”",
        tier2="Draw a bar in 5 parts and shade all of them.", watch="Writing 1/5. “1 fifth is one part. The whole is all 5 parts.”"),
    _gd(intro="We split 5 into 2 parts.", point="Number bonds: 5 splits in more than one way.", say="“5 is 2 and what?”", ell="Frame: “5 is ___ and ___.”",
        tier2="Use 5 counters in two colors.", watch="Adding instead: 5 + 2 = 7. “5 is the whole. Break it into 2 parts.”"),
]): p["guide"] = g
L["learn_guide"] = _gd(intro="In this lesson we will break a fraction into parts and write it as an addition.", point="Decompose: split the numerator into parts, keep the denominator. More than one way is right.",
                       ell="Pre-teach 3 words only: decompose, unit fraction, sum. Gesture “decompose” by pulling hands apart.",
                       student="“___ is the same as ___ + ___.” Rehearse: choral, partner, on your own.",
                       tier2="SPED access: start with halves and quarters: 2/4 = 1/4 + 1/4 on a paper strip. Color each part a different color.",
                       watch="Splitting the denominator too. “The parts are still the same size. The bottom number stays.”")
for p, g in zip(L["ido"], [
    _gd(intro="We decompose 3/8 in 2 ways.", point="3/8 in two ways: 1/8 + 1/8 + 1/8 and 1/8 + 2/8.", say="“How many eighths in each color?”", student="“3/8 is the same as 1/8 + 2/8.”",
        ell="Point to each color, then to its fraction in the equation.", tier2="Color real fraction strips the same way.",
        watch="Writing 1/8 + 2/8 = 3/16. “Are the parts still eighths? The bottom stays 8.”"),
    _gd(intro="We use the jumps to write 5/6 as a sum.", point="Jumps on a number line: 5/6 = 2/6 + 3/6.", say="“How many sixths is the blue jump? The orange jump?”", student="“2 sixths and 3 sixths make 5 sixths.”",
        ell="Trace each jump with a finger and count the steps aloud.", tier2="Jump a counter along the line.",
        watch="Counting the tick marks instead of the steps (writing 3/6 for a 2-step jump). “Count the jumps, not the lines.”"),
    _gd(intro="We decompose 2 1/8.", point="Mixed number: 2 1/8 = 1 + 1 + 1/8 = 8/8 + 8/8 + 1/8.", say="“How many eighths make 1 whole?”", student="“1 whole is 8 eighths.”",
        ell="Frame: “2 and 1 eighth is 1 + 1 + 1 eighth.”", tier2="SPED access: “Is this a whole or a part?” Point to each bar first.",
        watch="Writing 2 1/8 = 2/8 + 1/8. “Each whole bar is 8 eighths, not 1 eighth.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="We color 5/6 in 2 colors.", point="Color 5/6 in two colors; many answers are right.", say="“Can you find another way?”", ell="Partners say: “I colored ___ and ___.”",
        tier2="Count 5 parts first, mark them, then choose colors.", watch="Coloring 6 parts. “Color only 5 of the 6 parts.”"),
    _gd(intro="We read the colors as a sum.", point="Read a colored bar as a sum: 1/5 + 3/5.", say="“How many blue fifths? How many orange?”", ell="Point to the color, say the fraction.",
        tier2="Cover one color with a hand, count the other.", watch="Writing 1/5 + 4/5. “Count only the orange parts.”"),
    _gd(intro="We find the missing jump.", point="Missing hop: 7/10 = 3/10 + 2/10 + 2/10.", say="“How long is the orange jump?”", ell="Count the steps aloud together.",
        tier2="Forced choice: “2/10 or 3/10?”", watch="Writing 4/10 (counting to where the jump lands). “How many steps in this jump only?”"),
    _gd(intro="We write 1 1/4 as a sum.", point="1 whole = 4/4: 1 1/4 = 4/4 + 1/4.", say="“How many quarters make 1 whole?”", ell="Choral: “1 is 4 quarters.”",
        tier2="SPED access: fold a strip into quarters.", watch="Writing 1/4 + 1/4. “The whole bar is 4 quarters.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="Look at the colors. Complete the sum.", point="Read the colors: 5/8 = 2/8 + 3/8.", steps="1. Count the blue parts. 2. Count the orange parts. 3. Write each over 8. 4. Check: 2 + 3 = 5.",
        tell="“Each color is one fraction. The bottom number stays 8.”", ell="Say the color and the fraction: “blue, 2 eighths”.",
        tier2="Touch and count each part.", watch="Writing 2/5 + 3/5. “Count all the parts in the bar for the bottom number.”"),
    _gd(intro="Look at the colors. Complete the sum.", point="Three parts: 6/7 = 1/7 + 2/7 + 3/7.", steps="1. Count each color. 2. Write each over 7. 3. Check: 1 + 2 + 3 = 6.",
        tell="“Three colors, three fractions.”", ell="Frame: “6/7 is the same as ___ + ___ + ___.”",
        tier2="Cover two colors, count the third.", watch="Writing 3/7 for the first two colors together. “One color at a time.”"),
    _gd(intro="Use the jumps. Write 6/10 as a sum.", point="Hops: 6/10 = 4/10 + 2/10.", steps="1. Count the steps in the blue jump. 2. Count the steps in the orange jump. 3. Write each over 10.",
        tell="“Count the jumps, not the lines.”", ell="Count aloud: “1 tenth, 2 tenths …”",
        tier2="Move a counter along each jump.", watch="Writing 5/10 for the first jump (counting tick marks). “Start at 0, count the jumps.”"),
    _gd(intro="Write 4/5 as a sum of unit fractions.", point="★★ Unit fractions: 4/5 = 1/5 + 1/5 + 1/5 + 1/5.", steps="1. Color 4 fifths, each a new color. 2. Write 1/5 for each color. 3. Count: 4 parts.",
        tell="“A unit fraction has 1 on top. Use four of them.”", ell="Frame: “4 fifths is 1 fifth + 1 fifth + 1 fifth + 1 fifth.”",
        tier2="Use 4 counters in 4 colors.", watch="Writing 1/5 + 3/5. “Unit fractions: 1 on top every time.”"),
    _gd(intro="Write 5/7 in 2 different ways.", point="★★ Two different ways for 5/7.", steps="1. Color the bar: 2 colors, 5 parts. 2. Write the sum. 3. Split 5 a new way, like 2 and 3. Write it. 4. Check both make 5.",
        tell="“Two different ways. Check: do the top numbers make 5?”", ell="Partners compare: “I did ___ + ___. You did ___ + ___.”",
        tier2="Give the first part (1/7); students find the second.", watch="Writing the same split twice (1/7 + 4/7 and 4/7 + 1/7). “Try a new split, like 2 and 3.”"),
    _gd(intro="Find the missing numerators.", point="★★ Missing numerators: number bonds inside fractions.", steps="1. Look at the whole numerator. 2. Add the numerators you know. 3. Find what is missing. 4. Write it over the same denominator.",
        tell="“The top numbers must add up to the whole. The bottom stays the same.”", ell="Frame: “2 + ___ + 3 = 7.”",
        tier2="Counters: 7 in all, take away 2 and 3.", watch="Writing 9 for 7/9 = 2/9 + ?/9 + 3/9. “The missing number is a numerator, not the denominator.”"),
    _gd(intro="Decompose 2 3/5.", point="★★★ Mixed number: 2 3/5 = 5/5 + 5/5 + 3/5.", steps="1. Each whole bar is 5 fifths. 2. Write 5/5 for each whole. 3. Add the 3/5. 4. Check the colors.",
        tell="“A whole bar is 5 fifths.”", ell="Frame: “1 whole is ___ fifths.”",
        tier2="SPED access: “Is this bar a whole or a part?”", watch="Writing 1/5 + 1/5 + 3/5. “Each whole is all 5 parts.”",
        reveals="Links wholes to fractions. Skip if overloaded."),
    _gd(intro="Find Hamad's mistake.", point="★★★ Hamad split the denominator: 4/10 = 1/10 + 3/10.", steps="1. Check the denominators: are they 10? 2. Add Hamad's sum: 1/5 + 3/5 = 4/5. 3. Is that 4/10? 4. Write it right.",
        tell="“Look out: the bottom number stays the same when you split.”", ell="Frame: “Hamad is wrong because ___.”",
        tier2="Draw 1/5 + 3/5 on a bar and compare with 4/10.", watch="Agreeing with Hamad. “Are fifths the same size as tenths?”",
        reveals="Understands the denominator names the part size. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="Write 4/6 as a sum in 2 ways.", point="4/6 in two ways, same denominator.", ell="Read each sum aloud with “is the same as”.", tier2="Allow a blank bar to color.",
        watch="Changing the denominator: 4/6 = 2/3 + 2/3. “The bottom stays 6.”", reveals="More than one decomposition."),
    _gd(intro="Complete the sum for 1 2/5.", point="1 2/5 = 5/5 + 2/5.", ell="Frame: “1 whole is ___ fifths.”", tier2="Point to the whole bar first.",
        watch="Writing 1/5 + 2/5. “The whole bar is 5 fifths.”", reveals="Knows a whole is d/d. Students who write 1/5 need the whole-and-part pre-teach tomorrow."),
]): p["guide"] = g


FB = lambda d, k, **x: {"k": "fractionbar", "den": d, "shaded": k, **x}
FL = lambda d, marks=(), jumps=(), to=1: {"k": "numberline", "from": 0, "to": to, "den": d, **({"marks": list(marks)} if marks else {}), **({"jumps": [list(j) for j in jumps]} if jumps else {})}
STRIP = "Fraction strips (or a paper strip folded into equal parts)."


def sup(c, v, say, tools):
    return dict(concrete=c, visual=v, say=say, tools=tools)


TOOLS = {
    "prereq": [[FB(8, 3)], [FB(5, 5)], [{"k": "counters", "n": 5, "color": "red"}, {"k": "partwhole", "whole": 5, "parts": [2, "?"]}]],
    "ido": [[FB(8, 3), FL(8, ["1/8", "2/8", "3/8"])], [FL(6, ["5/6"], [[0, 2 / 6, "2/6"], [2 / 6, 5 / 6, "3/6"]])], [FB(8, 17, bars=3), {"k": "mixedfrac", "whole": 2, "num": 1, "den": 8}]],
    "wedo": [[FB(6, 5)], [FB(5, 4)], [FL(10, ["7/10"], [[0, 0.3, "3/10"], [0.3, 0.5, "?"], [0.5, 0.7, "2/10"]])], [FB(4, 5, bars=2), {"k": "mixedfrac", "whole": 1, "num": 1, "den": 4}]],
    "youdo": [[FB(8, 5)], [FB(7, 6)], [FL(10, ["6/10"], [[0, 0.4, "4/10"], [0.4, 0.6, "2/10"]])], [FB(5, 4)], [FB(7, 5)], [FB(9, 7), FB(12, 9)],
              [FB(5, 13, bars=3), {"k": "mixedfrac", "whole": 2, "num": 3, "den": 5}], [FB(10, 4), FB(5, 4)]],
    "exit": [[FB(6, 4)], [FB(5, 7, bars=2), {"k": "mixedfrac", "whole": 1, "num": 2, "den": 5}]],
}
SUP = {
    "prereq": [
        sup([STRIP, "Fold a strip into 8; color 3 parts.", "Count: 1 eighth, 2 eighths, 3 eighths."], ["Draw a bar in 8 parts; shade 3."], "“Each part is 1 eighth.”", [FB(8, 3)]),
        sup(["Lay 5 fifth pieces on a whole strip: they fill it."], ["Draw a bar in 5 parts; shade all 5."], "“All the parts make 1 whole: 5 fifths.”", [FB(5, 5)]),
        sup(["5 counters: move 2 to one side. How many are left?"], ["Part-whole model: 5 at the top, 2 and ? below."], "“5 is 2 and 3.”", [{"k": "partwhole", "whole": 5, "parts": [2, "?"]}]),
    ],
    "ido": [
        sup([STRIP, "Take 3 eighth pieces in 3 colors: 1 + 1 + 1.", "Put 2 of them together: 1 + 2."], ["Color the bar part by part; write one fraction for each color."], "“Same 3 eighths, split a new way.”", [FB(8, 3)]),
        sup(["Floor number line 0 to 1 in sixths: jump 2 steps, then 3 steps."], ["Draw the 2 jumps on a line in sixths."], "“2 sixths and 3 sixths land on 5 sixths.”", [FL(6, ["5/6"], [[0, 2 / 6, "2/6"], [2 / 6, 5 / 6, "3/6"]])]),
        sup([STRIP, "Lay 2 whole strips of 8 eighths and 1 more eighth."], ["Draw 3 bars: 2 full, 1 with 1 part shaded."], "“1 whole is 8 eighths.”", [{"k": "mixedfrac", "whole": 2, "num": 1, "den": 8}]),
    ],
    "wedo": [
        sup([STRIP, "Take 5 sixth pieces in 2 colors.", "Try another split."], ["Color 5 of 6 parts in 2 colors."], "“Many splits are right if the parts make 5.”", [FB(6, 5)]),
        sup([STRIP, "Copy the bar: 1 blue fifth, 3 orange fifths."], ["Write the fraction under each color."], "“1 fifth and 3 fifths make 4 fifths.”", [FB(5, 4)]),
        sup(["Floor line in tenths: jump 3, then jump the missing part, then jump 2: land on 7."], ["Count the steps in each jump."], "“3 + ? + 2 = 7, so the jump is 2 tenths.”", [FL(10, ["7/10"], [[0, 0.3, "3/10"], [0.3, 0.5, "?"], [0.5, 0.7, "2/10"]])]),
        sup([STRIP, "1 whole strip of 4 quarters and 1 more quarter."], ["Draw 2 bars in quarters: 4 shaded and 1 shaded."], "“1 whole is 4 quarters.”", [{"k": "mixedfrac", "whole": 1, "num": 1, "den": 4}]),
    ],
    "youdo": [
        sup([STRIP, "Copy the colors: 2 blue eighths, 3 orange eighths."], ["Write each color as eighths."], "“The parts are eighths, so the bottom stays 8.”", [FB(8, 5)]),
        sup([STRIP, "Copy the 3 colors with sevenths."], ["Write each color as sevenths."], "“1 + 2 + 3 = 6 sevenths.”", [FB(7, 6)]),
        sup(["Floor line in tenths: jump 4, then jump 2."], ["Count the steps in each jump."], "“Count the jumps, not the lines.”", [FL(10, ["6/10"], [[0, 0.4, "4/10"], [0.4, 0.6, "2/10"]])]),
        sup([STRIP, "Take 4 fifth pieces, one at a time."], ["Color 4 parts in 4 colors."], "“Each piece is 1 fifth.”", [FB(5, 4)]),
        sup([STRIP, "Take 5 seventh pieces; split them 1 and 4, then 2 and 3."], ["Draw the bar twice with different colors."], "“Two different splits of 5.”", [FB(7, 5)]),
        sup(["7 counters: take away 2 and 3; how many left?", "9 counters: take away 4."], ["Part-whole model with the numerators."], "“The top numbers must add to the whole.”", [{"k": "partwhole", "whole": 7, "parts": [2, "?", 3]}, {"k": "partwhole", "whole": 9, "parts": ["?", 4]}]),
        sup([STRIP, "2 whole strips of 5 fifths and 3 more fifths."], ["Draw 3 bars in fifths: 5, 5 and 3 shaded."], "“Each whole is 5 fifths.”", [{"k": "mixedfrac", "whole": 2, "num": 3, "den": 5}]),
        sup(["Fraction strips: lay 1 fifth + 3 fifths under 4 tenths.", "They are not the same length."], ["Draw a bar in tenths and a bar in fifths; compare."], "“Fifths are bigger than tenths.”", [FB(10, 4), FB(5, 4)]),
    ],
    "exit": [
        sup([STRIP, "Take 4 sixth pieces; split them 2 ways."], ["Color the bar in 2 or 3 colors."], "“The parts are sixths.”", [FB(6, 4)]),
        sup([STRIP, "1 whole strip of 5 fifths and 2 more fifths."], ["Draw 2 bars in fifths: 5 and 2 shaded."], "“1 whole is 5 fifths.”", [{"k": "mixedfrac", "whole": 1, "num": 2, "den": 5}]),
    ],
}
for sec, lst in SUP.items():
    assert len(lst) == len(L[sec]) == len(TOOLS[sec]), (sec, len(lst))
    for p, sp, t in zip(L[sec], lst, TOOLS[sec]):
        p["guide"] = p["guide"] + _gd(tools=t, support=sp)

L["warm4_guides"] = [
    _gd(intro="In this box we divide 36 by 4.", steps=["Think 4 × ? = 36.", "4 × 9 = 36.", "36 ÷ 4 = 9."], point="Division undoes multiplication.",
        ell="Frame: “36 ÷ 4 = 9.”", tier2="Multiplication chart: the 4 column.", watch="Writing 8. Response: “4 × 8 = 32. Try 9.”", tools=[{"k": "multchart", "col": 4, "hit": [9, 4]}],
        support=sup(["Share 36 counters into 4 groups."], ["Bar model: 36 in 4 equal parts."], "“4 groups of 9 make 36.”", [{"k": "barmodel", "mode": "share", "total": 36, "groups": 4, "each": "?", "answer": 9}])),
    _gd(intro="In this box we find an equal fraction in eighths.", steps=["Quarters cut in half make eighths.", "Each quarter is 2 eighths.", "3 quarters is 6 eighths."], point="Cutting each part in 2 doubles the parts and the shaded parts: same amount.",
        ell="Frame: “3 quarters is 6 eighths.”", tier2="Fraction strips: quarters over eighths.", watch="Writing 3. Response: “Each quarter is 2 eighths.”", tools=[{"k": "fractionlines", "dens": [4, 8], "marks": ["3/4"]}],
        support=sup(["Lay 3 quarter strips; match them with eighth strips."], ["Draw a bar in quarters, shade 3; cut each part in half."], "“Same length, more parts.”", [FB(4, 3), FB(8, 6)])),
    _gd(intro="In this box we find the perimeter of a rectangle.", steps=["Sides: 18, 12, 18, 12.", "18 + 18 = 36; 12 + 12 = 24.", "36 + 24 = 60 cm."], point="Perimeter is all the way around: add all 4 sides.",
        ell="Frame: “The perimeter is 60 cm.”", tier2="Sketch and label all 4 sides.", watch="Writing 30 (2 sides) or 216 (area). Response: “Go all the way around.”", tools=[{"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [18, 12, 18, 12], "answer": 60}],
        support=sup(["Make the rectangle with string; lay the string straight along a meter stick."], ["Sketch the rectangle and write each side."], "“Add every side once.”", [{"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [18, 12, 18, 12], "answer": 60}])),
    _gd(intro="In this box we find the change.", steps=["Count on from QR 37 to QR 40: 3.", "QR 40 to QR 50: 10.", "3 + 10 = QR 13."], point="Change is the difference between what we pay and the price.",
        ell="Frame: “The change is QR 13.”", tier2="Count on with notes.", watch="Writing QR 87 (adding). Response: “We pay more than it costs. Find the difference.”", tools=[{"k": "coins", "bills": [50], "price": "QR 37"}],
        support=sup(["Play money: price QR 37; count on with QR 1 notes to 40, then a QR 10 note to 50."], ["Number line from 37 to 50: jumps of 3 and 10."], "“Count on from the price to what we paid.”", [{"k": "numberline", "from": 35, "to": 50, "jumps": [[37, 40, "+3"], [40, 50, "+10"]]}, {"k": "coins", "bills": [10, 1, 1, 1]}])),
]


# ---- best tools (BESTTOOLS.md, Tim 27 Nov): 2-3 ranked tools per problem, pre-loaded; support card concrete/visual tools ----
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "col": 4, "hit": [9, 4]}, {"k": "array", "rows": 9, "cols": 4, "showTotal": True}, {"k": "countingstick", "step": 4}],
        [{"k": "fractionlines", "dens": [4, 8], "marks": ["3/4"]}, {"k": "fractionstrips", "dens": [1, 4, 8], "line": "3/4"}, {"k": "fractionbar", "den": 4, "shaded": 3}],
        [{"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [18, 12, 18, 12], "answer": 60}, {"k": "barbuilder", "story": "Find the perimeter. A rectangle is 18 cm by 12 cm. cm", "target": {"mode": "partwhole", "whole": "?", "parts": [18, 12, 18, 12], "answer": 60}}],
        [{"k": "coins", "bills": [50], "price": "QR 37"}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [10, 1, 1, 1], "answer": 13}, {"k": "numberline", "from": 35, "to": 50, "jumps": [[37, 40, "+3"], [40, 50, "+10"]]}],
    ],
    "prereq": [
        [{"k": "fractionbar", "den": 8, "shaded": 3}, {"k": "numberline", "from": 0, "to": 1, "den": 8, "labels": "ends", "marks": [{"at": "3/8"}]}, {"k": "fractionstrips", "dens": [1, 8], "shade": {"8": 3}}],
        [{"k": "fractionbar", "den": 5, "shaded": 5}, {"k": "numberline", "from": 0, "to": 1, "den": 5, "labels": "ends", "marks": [{"at": "5/5"}]}, {"k": "fractionstrips", "dens": [1, 5], "shade": {"5": 5}}],
        [{"k": "counters", "n": 5, "color": "red"}, {"k": "partwhole", "whole": 5, "parts": [2, "?"]}, {"k": "barmodel", "mode": "partwhole", "whole": 5, "parts": [2, "?"]}],
    ],
    "ido": [
        [{"k": "fractionbar", "den": 8, "shaded": 3}, {"k": "numberline", "from": 0, "to": 1, "den": 8, "marks": ["1/8", "2/8", "3/8"]}, {"k": "fractionstrips", "dens": [1, 8], "shade": {"8": 3}}],
        [{"k": "numberline", "from": 0, "to": 1, "den": 6, "marks": ["5/6"], "jumps": [[0, 0.3333333333333333, "2/6"], [0.3333333333333333, 0.8333333333333334, "3/6"]]}, {"k": "fractionstrips", "dens": [1, 6], "line": "5/6"}],
        [{"k": "fractionbar", "den": 8, "shaded": 17, "bars": 3}, {"k": "numberline", "from": 0, "to": 3, "den": 8, "labels": "ends", "marks": [{"at": "17/8"}]}, {"k": "fractionstrips", "dens": [1, 8], "shade": {"8": 8}}],
    ],
    "wedo": [
        [{"k": "fractionbar", "den": 6, "shaded": 5}, {"k": "numberline", "from": 0, "to": 1, "den": 6, "labels": "ends", "marks": [{"at": "5/6"}]}, {"k": "fractionstrips", "dens": [1, 6], "shade": {"6": 5}}],
        [{"k": "fractionbar", "den": 5, "shaded": 4}, {"k": "numberline", "from": 0, "to": 1, "den": 5, "labels": "ends", "marks": [{"at": "4/5"}]}, {"k": "fractionstrips", "dens": [1, 5], "shade": {"5": 4}}],
        [{"k": "numberline", "from": 0, "to": 1, "den": 10, "marks": ["7/10"], "jumps": [[0, 0.3, "3/10"], [0.3, 0.5, "?"], [0.5, 0.7, "2/10"]]}, {"k": "fractionstrips", "dens": [1, 10], "line": "7/10"}],
        [{"k": "fractionbar", "den": 4, "shaded": 5, "bars": 2}, {"k": "numberline", "from": 0, "to": 2, "den": 4, "labels": "ends", "marks": [{"at": "5/4"}]}, {"k": "fractionstrips", "dens": [1, 4], "shade": {"4": 4}}],
    ],
    "youdo": [
        [{"k": "fractionbar", "den": 8, "shaded": 5}, {"k": "numberline", "from": 0, "to": 1, "den": 8, "labels": "ends", "marks": [{"at": "5/8"}]}, {"k": "fractionstrips", "dens": [1, 8], "shade": {"8": 5}}],
        [{"k": "fractionbar", "den": 7, "shaded": 6}, {"k": "numberline", "from": 0, "to": 1, "den": 7, "labels": "ends", "marks": [{"at": "6/7"}]}, {"k": "fractionstrips", "dens": [1, 7], "shade": {"7": 6}}],
        [{"k": "numberline", "from": 0, "to": 1, "den": 10, "marks": ["6/10"], "jumps": [[0, 0.4, "4/10"], [0.4, 0.6, "2/10"]]}, {"k": "fractionstrips", "dens": [1, 10], "line": "6/10"}],
        [{"k": "fractionbar", "den": 5, "shaded": 4}, {"k": "numberline", "from": 0, "to": 1, "den": 5, "labels": "ends", "marks": [{"at": "4/5"}]}, {"k": "fractionstrips", "dens": [1, 5], "shade": {"5": 4}}],
        [{"k": "fractionbar", "den": 7, "shaded": 5}, {"k": "numberline", "from": 0, "to": 1, "den": 7, "labels": "ends", "marks": [{"at": "5/7"}]}, {"k": "fractionstrips", "dens": [1, 7], "shade": {"7": 5}}],
        [{"k": "fractionbar", "den": 9, "shaded": 7}, {"k": "numberline", "from": 0, "to": 1, "den": 9, "labels": "ends", "marks": [{"at": "7/9"}]}, {"k": "fractionstrips", "dens": [1, 9, 12], "shade": {"9": 7}}],
        [{"k": "fractionbar", "den": 5, "shaded": 13, "bars": 3}, {"k": "numberline", "from": 0, "to": 3, "den": 5, "labels": "ends", "marks": [{"at": "13/5"}]}, {"k": "fractionstrips", "dens": [1, 5], "shade": {"5": 5}}],
        [{"k": "fractionbar", "den": 10, "shaded": 4}, {"k": "numberline", "from": 0, "to": 1, "den": 10, "labels": "ends", "marks": [{"at": "4/10"}]}, {"k": "fractionstrips", "dens": [1, 5, 10], "shade": {"10": 4}}],
    ],
    "exit": [
        [{"k": "fractionbar", "den": 6, "shaded": 4}, {"k": "numberline", "from": 0, "to": 1, "den": 6, "labels": "ends", "marks": [{"at": "4/6"}]}, {"k": "fractionstrips", "dens": [1, 6], "shade": {"6": 4}}],
        [{"k": "fractionbar", "den": 5, "shaded": 7, "bars": 2}, {"k": "numberline", "from": 0, "to": 2, "den": 5, "labels": "ends", "marks": [{"at": "7/5"}]}, {"k": "fractionstrips", "dens": [1, 5], "shade": {"5": 5}}],
    ],
})
_sst(L, {
    "warm": [
        ([{"k": "sharemat", "total": 36, "groups": 4, "mode": "share", "answer": 9}, {"k": "barmodel", "mode": "share", "total": 36, "groups": 4, "each": "?", "answer": 9}], {"k": "barmodel", "mode": "share", "total": 36, "groups": 4, "each": "?", "answer": 9}),
        ([{"k": "fractionstrips", "dens": [1, 4, 8], "line": "3/4"}, {"k": "fractionbar", "den": 4, "shaded": 3}], {"k": "fractionbar", "den": 4, "shaded": 3}),
        ({"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [18, 12, 18, 12], "answer": 60}, [{"k": "perimeter", "sides": [18, 12, 18, 12], "show": "perimeter"}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [18, 12, 18, 12], "answer": 60}]),
        ({"k": "coins", "bills": [10, 1, 1, 1]}, {"k": "numberline", "from": 35, "to": 50, "jumps": [[37, 40, "+3"], [40, 50, "+10"]]}),
    ],
    "prereq": [
        ([{"k": "paperfold", "shape": "strip", "parts": 8, "shade": 3}, {"k": "fractionbar", "den": 8, "shaded": 3}], {"k": "fractionbar", "den": 8, "shaded": 3}),
        ({"k": "fractionbar", "den": 5, "shaded": 5}, {"k": "fractionbar", "den": 5, "shaded": 5}),
        ({"k": "counters", "n": 5, "color": "red"}, {"k": "partwhole", "whole": 5, "parts": [2, "?"]}),
    ],
    "ido": [
        ([{"k": "paperfold", "shape": "strip", "parts": 8, "shade": 3}, {"k": "fractionbar", "den": 8, "shaded": 3}], {"k": "fractionbar", "den": 8, "shaded": 3}),
        ({"k": "numberline", "from": 0, "to": 1, "den": 6, "marks": ["5/6"], "jumps": [[0, 0.3333333333333333, "2/6"], [0.3333333333333333, 0.8333333333333334, "3/6"]]}, {"k": "numberline", "from": 0, "to": 1, "den": 6, "marks": ["5/6"], "jumps": [[0, 0.3333333333333333, "2/6"], [0.3333333333333333, 0.8333333333333334, "3/6"]]}),
        ({"k": "fractionbar", "den": 8, "shaded": 17, "bars": 3}, {"k": "fractionbar", "den": 8, "shaded": 17, "bars": 3}),
    ],
    "wedo": [
        ([{"k": "paperfold", "shape": "strip", "parts": 6, "shade": 5}, {"k": "fractionbar", "den": 6, "shaded": 5}], {"k": "fractionbar", "den": 6, "shaded": 5}),
        ([{"k": "paperfold", "shape": "strip", "parts": 5, "shade": 4}, {"k": "fractionbar", "den": 5, "shaded": 4}], {"k": "fractionbar", "den": 5, "shaded": 4}),
        ({"k": "numberline", "from": 0, "to": 1, "den": 10, "marks": ["7/10"], "jumps": [[0, 0.3, "3/10"], [0.3, 0.5, "?"], [0.5, 0.7, "2/10"]]}, {"k": "numberline", "from": 0, "to": 1, "den": 10, "marks": ["7/10"], "jumps": [[0, 0.3, "3/10"], [0.3, 0.5, "?"], [0.5, 0.7, "2/10"]]}),
        ({"k": "fractionbar", "den": 4, "shaded": 5, "bars": 2}, {"k": "fractionbar", "den": 4, "shaded": 5, "bars": 2}),
    ],
    "youdo": [
        ([{"k": "paperfold", "shape": "strip", "parts": 8, "shade": 5}, {"k": "fractionbar", "den": 8, "shaded": 5}], {"k": "fractionbar", "den": 8, "shaded": 5}),
        ([{"k": "paperfold", "shape": "strip", "parts": 7, "shade": 6}, {"k": "fractionbar", "den": 7, "shaded": 6}], {"k": "fractionbar", "den": 7, "shaded": 6}),
        ({"k": "numberline", "from": 0, "to": 1, "den": 10, "marks": ["6/10"], "jumps": [[0, 0.4, "4/10"], [0.4, 0.6, "2/10"]]}, {"k": "numberline", "from": 0, "to": 1, "den": 10, "marks": ["6/10"], "jumps": [[0, 0.4, "4/10"], [0.4, 0.6, "2/10"]]}),
        ([{"k": "paperfold", "shape": "strip", "parts": 5, "shade": 4}, {"k": "fractionbar", "den": 5, "shaded": 4}], {"k": "fractionbar", "den": 5, "shaded": 4}),
        ([{"k": "paperfold", "shape": "strip", "parts": 7, "shade": 5}, {"k": "fractionbar", "den": 7, "shaded": 5}], {"k": "fractionbar", "den": 7, "shaded": 5}),
        ({"k": "partwhole", "whole": 7, "parts": [2, "?", 3]}, {"k": "partwhole", "whole": 7, "parts": [2, "?", 3]}),
        ({"k": "fractionbar", "den": 5, "shaded": 13, "bars": 3}, {"k": "fractionbar", "den": 5, "shaded": 13, "bars": 3}),
        ([{"k": "fractionstrips", "dens": [1, 10], "shade": {"10": 4}}, {"k": "fractionbar", "den": 10, "shaded": 4}], {"k": "fractionbar", "den": 10, "shaded": 4}),
    ],
    "exit": [
        ([{"k": "paperfold", "shape": "strip", "parts": 6, "shade": 4}, {"k": "fractionbar", "den": 6, "shaded": 4}], {"k": "fractionbar", "den": 6, "shaded": 4}),
        ({"k": "fractionbar", "den": 5, "shaded": 7, "bars": 2}, {"k": "fractionbar", "den": 5, "shaded": 7, "bars": 2}),
    ],
})
# ---- end best tools ----
