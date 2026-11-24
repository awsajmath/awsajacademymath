"""G4 · Decompose a fraction into a sum of fractions (equations and drawings). Custom CCSS lesson #29 · 4.NF.B.3.b.
No White Rose step exists. Sources: the CCSS standard 4.NF.B.3.b (decompose a fraction into a sum of fractions with the
same denominator in more than one way, record each by an equation, justify with a visual fraction model:
3/8 = 1/8 + 1/8 + 1/8; 3/8 = 1/8 + 2/8; 2 1/8 = 1 + 1 + 1/8 = 8/8 + 8/8 + 1/8); the DLM Essential Elements nearest to
it (models of one half and one fourth; whole versus part) for the
SPED access notes; the MW4K sheets the site lists (addition sentences from number line hops, missing-addend fraction
equations), reworded and redrawn. Pictures: fraction bars coloured by part so each colour matches its addend in the
equation, and number lines with coloured hops."""
import svg
from lessons import BOX, SBOX, lines, choices, _gd
from defs.g4_recognise_equivalent_fractions import bar
from defs._g4_fractions_b import xeq, fbars, R, nline, bubble, row, col, C1, C2, C3, C4, C5

C = [C1, C2, C3, C4, C5]


def cbar(d, segs, nb=None, unit=420, h=56, label=False):
    """One fraction bar (or several wholes) in d parts, shaded part by part in colours: segs = [count, count, ...]."""
    k = sum(segs)
    return fbars([R(d, k, segs=[(n, C[i % 5]) for i, n in enumerate(segs)], nb=nb)], unit=unit, h=h, label=label, bgap=18)


def ceq(whole, parts, d, fs=40, blanks=()):
    """whole = (n, d) or ('m', w, n, d); parts = numerators, each on its colour patch; blanks = indexes to leave empty."""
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
    wrm="Custom CCSS lesson · #29",
    warm_domains=["Place value", "Multiply and divide", "Measure", "Money"],
    warm=[
        dict(low=dict(q=f'6 thousands, 4 hundreds and 9 ones =<p class="big">{SBOX}</p>', a="6,409", slide="6 thousands, 4 hundreds and 9 ones = ___"),
             high=dict(q=f'3 ten thousands, 5 thousands and 2 tens =<p class="big">{SBOX}</p>', a="35,020", slide="3 ten thousands, 5 thousands and 2 tens = ___")),
        dict(low=dict(q=f'<p class="big">96 ÷ 4 = {SBOX}</p>', a="24", slide="96 ÷ 4 = ___"),
             high=dict(q=f'<p class="big">2,436 ÷ 6 = {SBOX}</p>', a="406", slide="2,436 ÷ 6 = ___")),
        dict(low=dict(q=f'A triangle has 3 equal sides of 7 cm. Perimeter =<p class="big">{SBOX} cm</p>', a="21 cm", slide="A triangle has 3 equal sides of 7 cm. Perimeter = ___ cm"),
             high=dict(q=f'A rectangle is 18 cm by 12 cm. Perimeter =<p class="big">{SBOX} cm</p>', a="60 cm", slide="A rectangle is 18 cm by 12 cm. Perimeter = ___ cm")),
        dict(low=dict(q=f'5 dimes + 6 nickels =<p class="big">{SBOX}¢</p>', a="80¢", slide="5 dimes + 6 nickels = ___¢"),
             high=dict(q=f'Pay $1 for a 38¢ pencil. How much change?<p class="big">{SBOX}¢</p>', a="62¢", slide="Pay $1 for a 38¢ pencil. How much change? ___¢")),
    ],
    prereq=[
        dict(q=f'How many eighths are shaded?{bar(8, 3, w=200, h=30)}', a="3 eighths (3/8)", slide="How many eighths are shaded?"),
        dict(q=f'Complete. {xeq(["1", "=", (None, 5)], fs=26)}', a="5/5", slide="1 whole = ___/5"),
        dict(q=f'<p class="big">5 = 2 + {SBOX}</p><p class="big">5 = 1 + {SBOX}</p>', a="3 and 4", slide="5 = 2 + ___ and 5 = 1 + ___"),
    ],
    intro=dict(
        vocab=[("decompose", "break into parts"), ("unit fraction", "1 on top, like 1/8"), ("sum", "the total when you add")],
        svg=col(cbar(8, [1, 2], unit=440, h=54), ceq((3, 8), [1, 2], 8, fs=40), gap=10),
        rule="Break the fraction into parts with the SAME denominator. Add the numerators to check: they make the whole fraction.",
        stem="___ is the same as ___ + ___.",
    ),
    ido=[
        dict(wide=True, prompt="Decompose 3/8 in two ways. Each colour is one part.",
             svg=row(col(cbar(8, [1, 1, 1], unit=360, h=50), ceq((3, 8), [1, 1, 1], 8, fs=38), gap=8),
                     col(cbar(8, [1, 2], unit=360, h=50), ceq((3, 8), [1, 2], 8, fs=38), gap=8), gap=50),
             work="", a="3/8 = 1/8 + 1/8 + 1/8 and 3/8 = 1/8 + 2/8",
             notes="DO: Point to the first bar: 'Three eighths, each one a different colour. 1 eighth plus 1 eighth plus 1 eighth.' Point to the second bar: 'Same 3 eighths, now 1 eighth and 2 eighths.' SAY: 'The denominator stays 8. The numerators add up to 3: 1 + 1 + 1 = 3 and 1 + 2 = 3.'"),
        dict(prompt="Use the hops. Write 5/6 as a sum.", svg=col(nline(6, w=540, fs=30, hops=[(2, C1, (2, 6)), (3, C2, (3, 6))]), ceq((5, 6), [2, 3], 6, fs=38), gap=4),
             a="5/6 = 2/6 + 3/6",
             notes="THINK ALOUD: 'The blue hop is 2 sixths. The orange hop is 3 more sixths. Together they land on 5/6.' Write 5/6 = 2/6 + 3/6. 'Check: 2 + 3 = 5. The denominator stays 6.'"),
        dict(prompt="Decompose 2 1/8 into wholes and eighths.",
             svg=col(cbar(8, [8, 8, 1], nb=3, unit=170, h=44), ceq(("m", 2, 1, 8), [8, 8, 1], 8, fs=34), gap=8),
             a="2 1/8 = 1 + 1 + 1/8 = 8/8 + 8/8 + 1/8",
             notes="SAY: '2 1/8 is 2 wholes and 1 eighth. Each whole bar is 8 eighths.' Point to each colour: '8/8 is 1 whole, another 8/8 is 1 whole, then 1/8.' Write both: 1 + 1 + 1/8 and 8/8 + 8/8 + 1/8."),
    ],
    wedo=[
        dict(prompt="Colour 5/6 in two colours. Write the sum.", svg=col(fbars([R(6, 0)], unit=420, h=56, label=False, write=True), blank_eq((5, 6), 2), gap=10),
             a="For example 5/6 = 2/6 + 3/6 (or 1/6 + 4/6)",
             notes="ASK: 'How many sixths do we colour?' (5.) Partners choose a split: 'I coloured 2 blue and 3 orange.' Write the sum. 'Did the denominator change?' (No.) Compare different answers: all correct if the numerators make 5."),
        dict(prompt="Look at the colours. Complete the sum.", svg=col(cbar(5, [1, 3]), ceq((4, 5), [1, 3], 5, blanks=(0, 1)), gap=10),
             a="4/5 = 1/5 + 3/5",
             notes="ASK: 'How many blue fifths? How many orange fifths?' Write 1/5 + 3/5. 'Check: 1 + 3 = 4.'"),
        dict(prompt="Use the hops. Find the missing part.", svg=col(nline(10, w=540, fs=30, labels="ends", hops=[(3, C1, (3, 10)), (2, C2, None), (2, C3, (2, 10))]),
                                                              ceq((7, 10), [3, 2, 2], 10, blanks=(1,)), gap=4),
             a="7/10 = 3/10 + 2/10 + 2/10",
             notes="ASK: 'How long is the orange hop? Count the steps.' (2 tenths.) Partner A counts, partner B checks: 3 + 2 + 2 = 7."),
        dict(prompt="Complete. Use the bars.", svg=col(cbar(4, [4, 1], nb=2, unit=200, h=46), ceq(("m", 1, 1, 4), [4, 1], 4, blanks=(0,)), gap=8),
             a="1 1/4 = 4/4 + 1/4",
             notes="ASK: 'How many quarters make 1 whole?' (4.) 'So 1 = 4/4.' Choral: '1 and 1 quarter is the same as 4 quarters plus 1 quarter.'"),
    ],
    youdo=[
        dict(stars=1, prompt="Look at the colours. Complete the sum.", svg=col(cbar(8, [2, 3]), ceq((5, 8), [2, 3], 8, blanks=(0, 1)), gap=10),
             a="5/8 = 2/8 + 3/8"),
        dict(stars=1, prompt="Look at the colours. Complete the sum.", svg=col(cbar(6, [1, 1, 2]), ceq((4, 6), [1, 1, 2], 6, blanks=(0, 1, 2), fs=36), gap=10),
             a="4/6 = 1/6 + 1/6 + 2/6"),
        dict(stars=1, prompt="Use the hops. Write 6/10 as a sum.", svg=col(nline(10, w=540, fs=30, labels="ends", hops=[(4, C1, ""), (2, C2, "")]), blank_eq((6, 10), 2), gap=4),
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
        dict(stars=3, prompt="Tiny is wrong. Explain the mistake. Write it the right way.", svg=bubble("Tiny", [(3, 8), "=", (1, 4), "+", (2, 4)], fs=44),
             work=lines(2) + f'<p class="frame">3/8 = {BOX} + {BOX}</p>', a="Tiny split the denominator too. The denominator stays 8: 3/8 = 1/8 + 2/8. (1/4 + 2/4 = 3/4, too big.)"),
    ],
    exit=[
        dict(wide=True, prompt="Write 4/6 as a sum in two different ways.", svg=col(blank_eq((4, 6), 2, fs=40), blank_eq((4, 6), 3, fs=40), gap=14),
             work="", a="For example 1/6 + 3/6, 2/6 + 2/6, 1/6 + 1/6 + 2/6"),
        dict(wide=True, prompt="Complete: 1 2/5 = ?/5 + 2/5.", svg=col(cbar(5, [5, 2], nb=2, unit=200, h=46), xeq([("m", 1, 2, 5), "=", (None, 5), "+", (2, 5)], fs=40), gap=10),
             work="", a="1 2/5 = 5/5 + 2/5"),
    ],
)

# ---------- Awsaj custom guide (Guide D format), 4.NF.B.3.b ----------
L["guide_src"] = "Awsaj custom guide (Guide D format) · 4.NF.B.3.b"
L["guide_url"] = ""
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>A fraction can be broken into smaller fractions with the same denominator in more than one way, and each way is written as an addition: “3/8 is the same as 1/8 + 2/8.”</p>
<div class="dnm"><b>Do not miss:</b> the denominator never changes when we decompose. Only the numerator is split: 3/8 = 1/8 + 2/8, never 1/4 + 2/4.</div>
<h4>Key model</h4><p>A fraction bar coloured by part, each colour matching one addend. Then a number line with coloured hops.</p>
<h4>Avoid</h4><p>Different denominators in one sum. Adding fractions as a new skill (next lesson): today we split, then check by adding the numerators.</p>
<h4>Standard</h4><p>4.NF.B.3.b. The site lists no Essential Element for this standard. SPED access starts from halves and fourths, and from telling a whole from a part.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>Students do one side: ★ Try this or ★★ Challenge. 4 minutes. Rotate: place value, multiply and divide, measure, money.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Count unit fractions: 3 eighths.</li><li>1 whole = 5/5.</li><li>Number bonds: 5 = 2 + 3 = 1 + 4.</li></ul>
<div class="dnm"><b>Gate:</b> if students cannot count a shaded bar as unit fractions (“1 eighth, 2 eighths, 3 eighths”), stay concrete: fold a paper strip into 8 and count the parts aloud before any equation.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>decompose</b> = break into parts</li><li><b>unit fraction</b> = 1 on top, like 1/8</li><li><b>sum</b> = the total when you add</li></ul>
<h4>Teacher words</h4><ul><li>“How many eighths in each colour?”</li><li>“Does the denominator change?”</li><li>“Can you find another way?”</li><li>“Check: do the numerators add up to the whole fraction?”</li></ul>
<h4>Routine</h4><p>Count the parts, colour the parts, write each colour as a fraction, add the numerators to check.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>3/8 in two ways on coloured bars.</li><li>5/6 on a number line with two hops.</li><li>2 1/8 = 1 + 1 + 1/8 = 8/8 + 8/8 + 1/8.</li></ol>
<h4>Watch for</h4><ul><li><b>Splits the denominator:</b> “The parts are still eighths. The bottom number stays 8.”</li><li><b>Numerators do not add up:</b> “Check: 1 + 2 = 3?”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partners colour the same bar in different ways, then compare: “I coloured ___ and ___. You coloured ___ and ___. Both make ___.”</p>
<h4>Watch for</h4><ul><li><b>Thinks there is only one answer:</b> collect different answers on the board; all are right if the numerators add up.</li><li><b>Forgets that 1 whole = d/d:</b> “How many quarters make 1 whole?”</li></ul>
<h4>If stuck</h4><p>Forced choice: “Is it 2/10 or 3/10? Count the steps.”</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Coloured pencils, fraction strips and number lines on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: read a coloured bar as a sum, and write one decomposition. Leave mixed numbers and Tiny (★★★) until splitting is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>4/6 two ways. Shows: more than one decomposition, same denominator.</li><li>1 2/5 = 5/5 + 2/5. Shows: a whole is d/d.</li></ul>
<h4>Show call</h4><p>Show Tiny's 3/8 = 1/4 + 2/4: “What mistake did Tiny make?” (Tiny split the denominator; 1/4 + 2/4 = 3/4.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (one side) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stem</h4><p>“___ is the same as ___ + ___.”</p><h4>Support</h4><p>Coloured pencils, fraction strips and number lines.</p>""",
}
L["warm_guide"] = _gd(point="Warm-up is review, not new learning. Students choose one side.",
                      tier2="Read the ★ questions aloud. Have a place value chart and play coins ready.")
for p, g in zip(L["prereq"], [
    _gd(point="Count unit fractions: 1 eighth, 2 eighths, 3 eighths.", say="“Count the shaded parts with me.”", ell="Say “eighths” together; point to each part.",
        tier2="Fold a paper strip into 8 and shade 3.", watch="Saying 3/5 (counting the unshaded parts as the bottom). “Count ALL the parts for the bottom.”",
        stuck="Gate: if this fails, count parts on paper strips before the lesson."),
    _gd(point="1 whole = 5/5.", say="“How many fifths make the whole bar?”", ell="Frame: “1 whole is ___ fifths.”",
        tier2="Draw a bar in 5 parts and shade all of them.", watch="Writing 1/5. “1 fifth is one part. The whole is all 5 parts.”"),
    _gd(point="Number bonds: 5 splits in more than one way.", say="“5 is 2 and what? 5 is 1 and what?”", ell="Frame: “5 is ___ and ___.”",
        tier2="Use 5 counters in two colours.", watch="Adding instead: 5 + 2 = 7. “5 is the whole. Break it into 2 parts.”"),
]): p["guide"] = g
L["learn_guide"] = _gd(point="Decompose: split the numerator into parts, keep the denominator. More than one way is right.",
                       ell="Pre-teach 3 words only: decompose, unit fraction, sum. Gesture “decompose” by pulling hands apart.",
                       student="“___ is the same as ___ + ___.” Rehearse: choral, partner, on your own.",
                       tier2="SPED access: start with halves and quarters: 2/4 = 1/4 + 1/4 on a paper strip. Colour each part a different colour.",
                       watch="Splitting the denominator too. “The parts are still the same size. The bottom number stays.”")
for p, g in zip(L["ido"], [
    _gd(point="3/8 in two ways: 1/8 + 1/8 + 1/8 and 1/8 + 2/8.", say="“How many eighths in each colour?”", student="“3/8 is the same as 1/8 + 2/8.”",
        ell="Point to each colour, then to its fraction in the equation.", tier2="Colour real fraction strips the same way.",
        watch="Writing 1/8 + 2/8 = 3/16. “Are the parts still eighths? The bottom stays 8.”"),
    _gd(point="Hops on a number line: 5/6 = 2/6 + 3/6.", say="“How many sixths is the blue hop? The orange hop?”", student="“2 sixths and 3 sixths make 5 sixths.”",
        ell="Trace each hop with a finger and count the steps aloud.", tier2="Jump a counter along the line.",
        watch="Counting the tick marks instead of the steps (writing 3/6 for a 2-step hop). “Count the jumps, not the lines.”"),
    _gd(point="Mixed number: 2 1/8 = 1 + 1 + 1/8 = 8/8 + 8/8 + 1/8.", say="“How many eighths make 1 whole?”", student="“1 whole is 8 eighths.”",
        ell="Frame: “2 and 1 eighth is 1 + 1 + 1 eighth.”", tier2="SPED access: “Is this a whole or a part?” Point to each bar first.",
        watch="Writing 2 1/8 = 2/8 + 1/8. “Each whole bar is 8 eighths, not 1 eighth.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="Colour 5/6 in two colours; many answers are right.", say="“Can you find another way?”", ell="Partners say: “I coloured ___ and ___.”",
        tier2="Count 5 parts first, mark them, then choose colours.", watch="Colouring 6 parts. “Colour only 5 of the 6 parts.”"),
    _gd(point="Read a coloured bar as a sum: 1/5 + 3/5.", say="“How many blue fifths? How many orange?”", ell="Point to the colour, say the fraction.",
        tier2="Cover one colour with a hand, count the other.", watch="Writing 1/5 + 4/5. “Count only the orange parts.”"),
    _gd(point="Missing hop: 7/10 = 3/10 + 2/10 + 2/10.", say="“How long is the orange hop?”", ell="Count the steps aloud together.",
        tier2="Forced choice: “2/10 or 3/10?”", watch="Writing 4/10 (counting to where the hop lands). “How many steps in this hop only?”"),
    _gd(point="1 whole = 4/4: 1 1/4 = 4/4 + 1/4.", say="“How many quarters make 1 whole?”", ell="Choral: “1 is 4 quarters.”",
        tier2="SPED access: fold a strip into quarters.", watch="Writing 1/4 + 1/4. “The whole bar is 4 quarters.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="Read the colours: 5/8 = 2/8 + 3/8.", steps="1. Count the blue parts. 2. Count the orange parts. 3. Write each over 8. 4. Check: 2 + 3 = 5.",
        tell="“Each colour is one fraction. The bottom number stays 8.”", ell="Say the colour and the fraction: “blue, 2 eighths”.",
        tier2="Touch and count each part.", watch="Writing 2/5 + 3/5. “Count all the parts in the bar for the bottom number.”"),
    _gd(point="Three parts: 4/6 = 1/6 + 1/6 + 2/6.", steps="1. Count each colour. 2. Write each over 6. 3. Check: 1 + 1 + 2 = 4.",
        tell="“Three colours, three fractions.”", ell="Frame: “4/6 is the same as ___ + ___ + ___.”",
        tier2="Cover two colours, count the third.", watch="Writing 2/6 for the first two colours together. “One colour at a time.”"),
    _gd(point="Hops: 6/10 = 4/10 + 2/10.", steps="1. Count the steps in the blue hop. 2. Count the steps in the orange hop. 3. Write each over 10.",
        tell="“Count the jumps, not the lines.”", ell="Count aloud: “1 tenth, 2 tenths …”",
        tier2="Move a counter along each hop.", watch="Writing 5/10 for the first hop (counting tick marks). “Start at 0, count the jumps.”"),
    _gd(point="★★ Unit fractions: 4/5 = 1/5 + 1/5 + 1/5 + 1/5.", steps="1. Colour 4 fifths, each a new colour. 2. Write 1/5 for each colour. 3. Count: 4 parts.",
        tell="“A unit fraction has 1 on top. Use four of them.”", ell="Frame: “4 fifths is 1 fifth + 1 fifth + 1 fifth + 1 fifth.”",
        tier2="Use 4 counters in 4 colours.", watch="Writing 1/5 + 3/5. “Unit fractions: 1 on top every time.”"),
    _gd(point="★★ Two different ways for 5/7.", steps="1. Colour one bar: 2 colours, 5 parts. 2. Write the sum. 3. Colour the other bar a new way. 4. Check both make 5.",
        tell="“Two different ways. Check: do the top numbers make 5?”", ell="Partners compare: “I did ___ + ___. You did ___ + ___.”",
        tier2="Give the first part (1/7); students find the second.", watch="Writing the same split twice (1/7 + 4/7 and 4/7 + 1/7). “Try a new split, like 2 and 3.”"),
    _gd(point="★★ Missing numerators: number bonds inside fractions.", steps="1. Look at the whole numerator. 2. Add the numerators you know. 3. Find what is missing. 4. Write it over the same denominator.",
        tell="“The top numbers must add up to the whole. The bottom stays the same.”", ell="Frame: “2 + ___ + 3 = 7.”",
        tier2="Counters: 7 in all, take away 2 and 3.", watch="Writing 9 for 7/9 = 2/9 + ?/9 + 3/9. “The missing number is a numerator, not the denominator.”"),
    _gd(point="★★★ Mixed number: 2 3/5 = 5/5 + 5/5 + 3/5.", steps="1. Each whole bar is 5 fifths. 2. Write 5/5 for each whole. 3. Add the 3/5. 4. Check the colours.",
        tell="“A whole bar is 5 fifths.”", ell="Frame: “1 whole is ___ fifths.”",
        tier2="SPED access: “Is this bar a whole or a part?”", watch="Writing 1/5 + 1/5 + 3/5. “Each whole is all 5 parts.”",
        reveals="Links wholes to fractions. Skip if overloaded."),
    _gd(point="★★★ Tiny split the denominator: 3/8 = 1/8 + 2/8.", steps="1. Check the denominators: are they 8? 2. Add Tiny's sum: 1/4 + 2/4 = 3/4. 3. Is that 3/8? 4. Write it right.",
        tell="“Look out: the bottom number stays the same when you split.”", ell="Frame: “Tiny is wrong because ___.”",
        tier2="Draw 1/4 + 2/4 on a bar and compare with 3/8.", watch="Agreeing with Tiny. “Are quarters the same size as eighths?”",
        reveals="Understands the denominator names the part size. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="4/6 in two ways, same denominator.", ell="Read each sum aloud with “is the same as”.", tier2="Allow a blank bar to colour.",
        watch="Changing the denominator: 4/6 = 2/3 + 2/3. “The bottom stays 6.”", reveals="More than one decomposition."),
    _gd(point="1 2/5 = 5/5 + 2/5.", ell="Frame: “1 whole is ___ fifths.”", tier2="Point to the whole bar first.",
        watch="Writing 1/5 + 2/5. “The whole bar is 5 fifths.”", reveals="Knows a whole is d/d. Students who write 1/5 need the whole-and-part pre-teach tomorrow."),
]): p["guide"] = g
