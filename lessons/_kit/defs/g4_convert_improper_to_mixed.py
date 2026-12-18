"""G4 · Convert improper fractions to mixed numbers.
Sources: WRM Y5 Autumn Block 4 (Fractions A) Step 4 teaching slides, worksheet, TA pre-teach and TA worksheet,
true or false, answers, and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn as svg:
circles and bars cut into equal parts with each whole ringed, stacked fractions and mixed numbers,
large and uncluttered for SPED/ELL."""
import svg
from lessons import SBOX, lines, choices, yes_no, _gd
from defs._g4_fractions import eqm, pies, barsm, says, bottles, row, col

M = lambda w, n, d: ("m", w, n, d)
BLANK_M = lambda d: ("m", None, None, d)          # a mixed number to write, denominator given
DIV = lambda a, b: eqm([f"{a} ÷ {b} =", "box", "r", "box"], fs=32)


def convert(n, d, fs=36):
    """n/d = [ ] [ ]/d : the improper fraction and a mixed number to write."""
    return eqm([(n, d), "=", BLANK_M(d)], fs=fs)


def by_dividing(n, d):
    """The division with a remainder, then the mixed number."""
    return svg.stack(DIV(n, d), convert(n, d), gap=8).replace("<svg ", '<svg data-write="1" ', 1)


L = dict(
    id="G4_Convert_improper_fractions_to_mixed_numbers", warm_h=30, check_h=50,
    tools=["grid", "numberline", "multchart", "counters"],
    grade="Grade 4",
    title="Convert improper fractions to mixed numbers",
    ican="I can change an improper fraction into a mixed number.",
    ccss="4.NF.B.3",
    wrm="WRM Year 5 · Autumn Block 4 · Step 4",
    warm_domains=["Place value", "Money", "Shapes", "Add"],
    warm=[
        dict(low=dict(q=f'How many tens are in 450?<p class="big">{SBOX}</p>', a="45", slide="How many tens are in 450? ___"),
             high=dict(q=f'How many hundreds are in 36,200?<p class="big">{SBOX}</p>', a="362", slide="How many hundreds are in 36,200? ___")),
        dict(low=dict(q=f'QR 1.50 + QR 0.25 =<p class="big">QR {SBOX}</p>', a="QR 1.75", slide="QR 1.50 + QR 0.25 = ___"),
             high=dict(q=f'You have QR 0.90. You buy a QR 0.35 pencil and a QR 0.40 eraser. How much is left?<p class="big">QR {SBOX}</p>', a="QR 0.15", slide="You have QR 0.90. You spend QR 0.35 and QR 0.40. How much is left?")),
        dict(low=dict(q=f'Sides in all: 1 square and 1 pentagon.<p class="big">{SBOX}</p>', a="9 (4 + 5)", slide="Sides in all: 1 square and 1 pentagon. ___"),
             high=dict(q=f'Sides in all: 3 triangles and 1 octagon.<p class="big">{SBOX}</p>', a="17 (3 + 3 + 3 + 8)", slide="Sides in all: 3 triangles and 1 octagon. ___")),
        dict(low=dict(q=f'<p class="big">589 + 236 = {SBOX}</p>', a="825", slide="589 + 236 = ___"),
             high=dict(q=f'<p class="big">3,749 + 4,659 = {SBOX}</p>', a="8,408", slide="3,749 + 4,659 = ___")),
    ],
    prereq=[
        dict(q=f'How many quarters make one whole?{pies(4, 4, r=36)}<p class="frame">{SBOX}</p>', a="4",
             slide="How many quarters make one whole?"),
        dict(q=f'Circle the mixed number.{choices(["7/3", "2 1/3"])}', a="2 1/3",
             slide="Which is the mixed number: 7/3 or 2 1/3?"),
        dict(q=f'Divide. Write the remainder. {DIV(17, 5)}', a="3 r 2", slide="17 ÷ 5 = ___ r ___"),
    ],
    intro=dict(
        vocab=[("improper fraction", "the numerator is bigger than (or equal to) the denominator, like 7/3"),
               ("mixed number", "a whole number and a fraction, like 2 1/3"),
               ("remaining", "the parts left over")],
        svg=svg.stack(pies(3, 7, r=50, ring=True, labels=True), eqm([(7, 3), "=", M(2, 1, 3)], fs=40), gap=8),
        rule="Group the parts into wholes. The wholes are the whole number. The parts left over are the fraction. The denominator stays the same.",
        stem="There are ___ parts in one whole, so there are ___ groups of ___ and ___ remaining.",
    ),
    ido=[
        dict(wide=True, prompt="Convert 7/3 to a mixed number. Circle each whole.",
             svg=row(pies(3, 7, r=48), convert(7, 3, fs=42), gap=30),
             work="", a="2 1/3",
             notes="DO: Ring each full circle as you count: 'One whole is 3 thirds. Here is 1 whole, here is 2 wholes.' Point to the last circle: '1 third is left.' SAY the stem: 'There are 3 parts in one whole, so there are 2 groups of 3 and 1 remaining.' Write 2 1/3. 'The parts are still thirds.'"),
        dict(prompt="Convert 23/6 to a mixed number.", svg=col(barsm(6, 23, w=260, h=34), convert(23, 6, fs=38), gap=10),
             a="3 5/6",
             notes="THINK ALOUD: 'One whole is 6 sixths. One full bar, 2, 3 full bars.' Ring each full bar. '5 sixths are left.' So 23/6 = 3 5/6. SAY: 'The whole number is the full bars. The 5 left over is the numerator, not the whole.'"),
        dict(prompt="Convert 32/7 by dividing.", svg=by_dividing(32, 7),
             a="32 ÷ 7 = 4 r 4, so 32/7 = 4 4/7",
             notes="SAY: 'How many groups of 7 fit in 32? Count in 7s: 7, 14, 21, 28. That is 4 groups, and 4 more makes 32.' Write 32 ÷ 7 = 4 r 4. 'The answer is the wholes. The remainder is the parts left. The denominator stays 7.' Write 4 4/7."),
    ],
    wedo=[
        dict(prompt="Convert 9/2 to a mixed number. Circle each whole.", svg=col(pies(2, 9, r=34, gap=12), convert(9, 2, fs=38), gap=10),
             a="4 1/2",
             notes="ASK: 'How many halves make one whole?' (2). Partners ring each whole circle and count: 4 wholes, 1 half left. Choral stem: 'There are 2 parts in one whole, so there are 4 groups of 2 and 1 remaining.'"),
        dict(prompt="Convert 11/4 to a mixed number.", svg=col(barsm(4, 11, w=240, h=36), convert(11, 4, fs=38), gap=10),
             a="2 3/4",
             notes="ASK: 'How many quarters in one whole?' Partner A rings the full bars, partner B counts the quarters left. 11/4 = 2 3/4. Check: 'Did the denominator change?' (No.)"),
        dict(prompt="Convert 22/3 by dividing.", svg=by_dividing(22, 3),
             a="22 ÷ 3 = 7 r 1, so 22/3 = 7 1/3",
             notes="ASK: 'Count in 3s to 22.' 3, 6, ... 21 is 7 groups, 1 left. Write 22 ÷ 3 = 7 r 1, then 7 1/3. 'Which number is the whole? Which is the numerator?'"),
        dict(prompt="Convert 107/10 by dividing.", svg=by_dividing(107, 10),
             a="107 ÷ 10 = 10 r 7, so 107/10 = 10 7/10",
             notes="Cold call: 'How many tens in 107?' (10, with 7 left). 107/10 = 10 7/10. Students show the whole number on fingers first, then write."),
    ],
    youdo=[
        dict(stars=1, prompt="Convert 7/4 to a mixed number.", svg=col(barsm(4, 7, w=240, h=40), convert(7, 4, fs=38), gap=10),
             a="1 3/4"),
        dict(stars=1, prompt="Write the improper fraction. Then convert it.",
             svg=col(barsm(5, 12, w=240, h=36), eqm([(None, 5), "=", M(None, None, None)], fs=38), gap=10),
             a="12/5 = 2 2/5"),
        dict(stars=1, prompt="Shade 8/3 on the bars. Then convert.", svg=col(barsm(3, 0, n=3, w=220, h=38, write=True), convert(8, 3, fs=38), gap=10),
             a="Shade 8 thirds: 2 full bars and 2 thirds. 8/3 = 2 2/3"),
        dict(stars=2, prompt="Convert 10/3. Divide to help you.", svg=by_dividing(10, 3),
             a="10 ÷ 3 = 3 r 1, so 10/3 = 3 1/3"),
        dict(stars=2, prompt="Convert 27/4. Divide to help you.", svg=by_dividing(27, 4),
             a="27 ÷ 4 = 6 r 3, so 27/4 = 6 3/4"),
        dict(stars=2, prompt="Eman has 7 bottles of juice. Each bottle has 1/2 liter. How many liters altogether? Write a mixed number.",
             svg=col(bottles(7), eqm([(7, 2), "=", M(None, None, None), "liters"], fs=48), gap=10),
             a="7/2 = 3 1/2 liters"),
        dict(stars=3, prompt="Dhiyab is wrong. Explain why.", svg=says("Dhiyab", [(43, 4), "=", M(4, 3, 4)]),
             work=lines(2), a="43 ÷ 4 = 10 r 3, so 43/4 = 10 3/4. Dhiyab moved the digits across. 4 3/4 is only 19/4."),
        dict(stars=3, prompt="The same number goes in every box. What is it?",
             svg=eqm([(27, None), "=", M(None, 2, None)], fs=40),
             work=f'<p class="frame">The number is {SBOX}</p>', a="5. 27/5 = 5 2/5 (27 ÷ 5 = 5 r 2)"),
    ],
    exit=[
        dict(wide=True, prompt="Convert 8/5 to a mixed number.", svg=row(barsm(5, 8, w=240, h=40), convert(8, 5, fs=40), gap=30),
             work="", a="1 3/5"),
        dict(wide=True, prompt="Convert 31/8 by dividing. Did the denominator change?", svg=by_dividing(31, 8),
             work=yes_no(), a="31 ÷ 8 = 3 r 7, so 31/8 = 3 7/8. No, the denominator stays 8."),
    ],
)

# ---------- Guide D (Y5 Aut B4 Step 4), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y5 · Autumn · Block 4 · Step 4 · Convert improper fractions to mixed numbers"
L["guide_url"] = "https://drive.google.com/file/d/14xuawcRomIGid1N4EwWBs1ciOzzCeTNG/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>An improper fraction can be grouped into wholes plus a remaining part and written as a mixed number: “There are ___ parts in one whole, so there are ___ groups of ___ and ___ remaining.”</p>
<div class="dnm"><b>Do not miss:</b> count how many whole groups of the denominator fit; what is left is the fraction. The denominator does not change.</div>
<h4>Key model</h4><p>Circles or bars grouped into wholes, then the division: 32 ÷ 7 = 4 r 4, so 32/7 = 4 4/7.</p>
<h4>Avoid</h4><p>Do not teach the ÷ shortcut before the grouped picture is understood. Do not let students move the first digit across (32/3 is not 3 2/3).</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>Students do one side: ★ Try this or ★★ Challenge. 4 minutes. Rotate: place value, money, shapes, add.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>What one whole is: 4 quarters make 1 whole.</li><li>Improper fraction or mixed number: 2 1/3 is the mixed number.</li><li>Divide with a remainder: 17 ÷ 5 = 3 r 2.</li></ul>
<div class="dnm"><b>Gate:</b> if “one whole = denominator parts” is not secure, stay here. Run the instructional assistant pre-teach: 9 halves, circle groups of 2, 4 wholes and 1 half (9/2 = 4 1/2). If remainders are shaky, skip count in the denominator up to the numerator.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>improper fraction</b> = numerator bigger than (or equal to) the denominator</li><li><b>mixed number</b> = a whole number and a fraction</li><li><b>remaining</b> = the parts left over</li></ul>
<h4>Teacher words</h4><ul><li>“How many parts make one whole?”</li><li>“How many whole groups can you circle? How many are left?”</li><li>“What does 32 ÷ 7 tell us? What is the remainder?”</li><li>“Does the denominator change? Why not?”</li></ul>
<h4>Routine</h4><p>Read it, model it (circle the wholes), say the structure, solve it (divide), justify it (denominator unchanged). Rehearse the stem: choral, partner, on your own.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>One whole = denominator parts.</li><li>On circles or bars, ring each whole group: 7/3 = 2 1/3, 23/6 = 3 5/6.</li><li>Count the wholes, then the parts left. Say the stem, write the mixed number.</li><li>Link the picture to ÷: 32 ÷ 7 = 4 r 4, so 4 4/7.</li></ol>
<h4>Watch for</h4><ul><li><b>Counts parts, not wholes (7/3 is “7”):</b> ring each whole first, then count the rings.</li><li><b>Remainder used as the whole (23/6 = 5 3/6):</b> “The wholes are the full groups. The remainder is the numerator.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A rings the wholes, partner B counts what is left. Together say the stem.</p>
<h4>Watch for</h4><ul><li><b>Changes the denominator:</b> “The parts are still thirds.” Point to the picture.</li><li><b>“A fraction is always less than 1”:</b> 3/3 is 1 whole, so 4/3 is more than 1.</li></ul>
<h4>If stuck</h4><p>Forced choice: “Is 7/3 one whole or more than one whole?” Then explain.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep fraction strips and a times table square on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: group into wholes and remainder, write the mixed number, divide to check. Leave the ★★★ problems (Dhiyab, missing values) until the picture and ÷ link is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>8/5 = 1 3/5. Shows: groups wholes and a remainder.</li><li>31/8: 31 ÷ 8 = 3 r 7, so 3 7/8, denominator unchanged. Shows: divides and keeps the denominator.</li></ul>
<h4>Show call</h4><p>Show Dhiyab's 32/3 = 3 2/3: “Is this right? Prove it by dividing.” (32 ÷ 3 = 10 r 2, so 10 2/3.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (one side) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stem</h4><p>“There are ___ parts in one whole, so there are ___ groups of ___ and ___ remaining.”</p><h4>Support</h4><p>Fraction strips, a number line in the unit fraction and a times table square on the tables.</p>""",
}
L["warm_guide"] = _gd(point="Warm-up is review, not new learning. Students choose one side.",
                      tier2="Read the ★ questions aloud. Have play coins for the money row.")
for p, g in zip(L["prereq"], [
    _gd(point="One whole = denominator parts: 4 quarters make 1 whole.", say="“How many quarters make one whole?”",
        ell="Point to “quarters” and “whole”. Frame: “4 quarters make 1 whole.” Chorus it, then partners.",
        tier2="Build 1 whole from 4 quarter strips. Touch and count each quarter: 1, 2, 3, 4.",
        watch="Writing 1 (one circle) instead of 4. “Count the parts in one whole.”",
        stuck="Gate: if this fails, run the instructional assistant pre-teach (9 halves, circle groups of 2) before the main lesson."),
    _gd(point="Improper fraction vs mixed number.", say="“Which one has a whole number?”",
        ell="Match each card to a picture: 7/3 and 2 1/3 show the same amount. Chorus each word. Frame: “2 1/3 is the mixed number. It has a whole number.”",
        tier2="Forced choice with your finger on the whole number: “Is there a whole number here? Yes or no?”",
        watch="Circling 7/3 because it has bigger numbers. “A mixed number has a whole number and a fraction.”"),
    _gd(point="Divide with a remainder.", say="“Count in 5s. How many 5s fit in 17? How many are left?”",
        ell="Pre-teach “remainder” = left over. Frame: “17 ÷ 5 = 3 remainder 2.”",
        tier2="Skip count on fingers: 5, 10, 15, then 2 more. Or make 17 counters into groups of 5.",
        watch="Writing 3 r 17 or 4 r 3 (going past 17). “Stop before you go past 17. What is left?”",
        stuck="Gate: if remainders are shaky, skip count in the denominator to the numerator before the ÷ problems."),
]): p["guide"] = g
L["learn_guide"] = _gd(point="Group the parts into wholes. The wholes are the whole number; the parts left over are the fraction; the denominator stays the same.",
                       ell="Pre-teach 3 words only: improper fraction, mixed number, remaining. Say each word, students repeat, point to the picture.",
                       student="“There are ___ parts in one whole, so there are ___ groups of ___ and ___ remaining.” Rehearse: choral, partner, on your own.",
                       tier2="Model before procedure: ring each whole on circles or fraction strips before any division. Keep the picture visible while students write.")
for p, g in zip(L["ido"], [
    _gd(point="Ring each whole group: 7/3 = 2 1/3.", say="“How many parts make one whole? How many wholes can you circle?”", student="“There are 3 parts in one whole, so there are 2 groups of 3 and 1 remaining.”",
        ell="Point and ring before speaking; students echo the stem. Gesture: draw a ring in the air for “whole”.",
        tier2="Give fraction circles: students put 7 thirds together into wholes alongside you.",
        watch="Counting parts, not wholes (saying “7”). Ring each whole first, then count the rings."),
    _gd(point="Count the full bars, then the parts left: 23/6 = 3 5/6.", say="“How many full bars? How many sixths are left?”", student="“So the mixed number is 3 5/6.”",
        ell="Point to “full” and “left”. Frame: “There are 3 full bars and 5 sixths left.” Chorus.",
        tier2="Cover the last bar with your hand, count the full bars, then uncover and count the sixths.",
        watch="Swapping whole and remainder (5 3/6). The whole is the number of full bars."),
    _gd(point="Convert by dividing: 32 ÷ 7 = 4 r 4, so 4 4/7.", say="“What does 32 ÷ 7 tell us? What is the remainder?”", student="“The denominator stays the same because the parts are the same size.”",
        ell="Label the division with two words: “wholes” under 4, “left over” under r 4. Students point and say each.",
        tier2="Skip count in 7s on a number line to 32.", watch="Changing the denominator to 4. “The parts are still sevenths.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="Group halves into wholes: 9/2 = 4 1/2.", say="“How many halves make one whole?”",
        ell="Partners ring and count together, then say the stem: “There are 2 parts in one whole, so there are 4 groups of 2 and 1 remaining.”",
        tier2="This is the instructional assistant pre-teach picture: use real half circles if needed.",
        watch="Writing 9 1/2 or 4 1/9. “The 4 is the rings. The bottom number is still 2.”"),
    _gd(point="Quarters in bars: 11/4 = 2 3/4.", say="“Does the denominator change?”",
        ell="Point to “quarters”. Partner A says “2 full bars”, partner B says “3 quarters left”.",
        tier2="Partner A rings the full bars with a finger first; partner B counts only the last bar.",
        watch="Writing 2 3/2 or 2 3/8 (changing the denominator). “The parts are still quarters.”"),
    _gd(point="Divide: 22 ÷ 3 = 7 r 1, so 7 1/3.", say="“Which number is the whole? Which is the numerator?”",
        ell="Frame: “22 ÷ 3 = 7 remainder 1, so 22/3 = 7 1/3.” Chorus, then partners.",
        tier2="Count in 3s on a times table square to 21, then 1 more.",
        watch="Writing 1 7/3 (remainder as the whole). “The answer is the wholes. The remainder goes on top.”",
        stuck="Count in 3s on fingers to 21, then 1 more."),
    _gd(point="Larger numbers by dividing: 107/10 = 10 7/10.", say="“How many tens in 107?”",
        ell="Frame: “There are 10 tens in 107 and 7 left.” Students show 10 on fingers, then say it.",
        tier2="Smaller step first: “How many tens in 17? In 47?” then 107.",
        reveals="Uses ÷ confidently without a picture.", watch="Writing 1 07/10 (reading digits, not dividing). “Divide by 10. How many tens?”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="Read the bars: 1 full bar and 3 quarters, 1 3/4.",
        steps="1. Ring the full bar. 2. Count the rings: “1 whole.” 3. Count the quarters left: 3. 4. Write 1 3/4.",
        tell="“Look for the full bars first. They are the whole number.”",
        ell="Frame: “There is 1 whole and 3 quarters left.” Say it to your partner, then write.",
        tier2="Ring the full bar first.", watch="Writing 7/4 again or 3 1/4. “Ring the whole. How many rings?”"),
    _gd(point="Write the improper fraction from the picture, then convert: 12/5 = 2 2/5.",
        steps="1. Count every shaded fifth: 12. 2. Write 12/5. 3. Ring the full bars: 2. 4. Count the fifths left: 2. Write 2 2/5.",
        tell="“Count all the shaded parts for the fraction. Then ring the wholes.”",
        ell="Point to “fraction” and “convert” (change it). Frame: “12 fifths is 2 wholes and 2 fifths.”",
        tier2="Number each shaded part 1 to 12 with a pencil dot so nothing is counted twice.",
        watch="Writing 2/5 for the whole picture (counting only the last bar). “Count the parts in every bar.”"),
    _gd(point="Shade 8 thirds, then ring the wholes: 2 2/3.",
        steps="1. Shade one third at a time and count: 1, 2, 3. 2. Keep going to 8. 3. Ring the full bars. 4. Write wholes, then thirds left.",
        tell="“Shade 8 parts, not 8 bars. Count as you shade.”",
        ell="Pre-teach “shade” = color in. Gesture: color in the air. Frame: “I shaded 8 thirds.”",
        tier2="Count each third as you shade: 1, 2, 3 is one whole.", watch="Shading 8 bars instead of 8 parts. “Each part is one third.”"),
    _gd(point="★★ Divide: 10 ÷ 3 = 3 r 1. The answer is the wholes, the remainder is the numerator.",
        steps="1. Count in 3s to 10: 3, 6, 9. 2. That is 3 groups, 1 left: 3 r 1. 3. Wholes = 3, numerator = 1, denominator stays 3. Write 3 1/3.",
        tell="“The answer is the whole number. The remainder goes on top. The bottom stays the same.”",
        ell="Say the frame: “10 ÷ 3 = 3 remainder 1, so 10/3 = 3 1/3.”",
        tier2="Draw 10 dots and ring groups of 3, then write the division.",
        watch="Writing 1 3/3 (swapping whole and remainder). “Which number is the groups? That is the whole.”", stuck="Skip count in 3s to 10."),
    _gd(point="★★ Divide with bigger numbers: 27 ÷ 4 = 6 r 3, so 6 3/4.",
        steps="1. Count in 4s to 27: 4, 8, ... 24. 2. That is 6 groups, 3 left: 6 r 3. 3. Write 6 3/4.",
        tell="“Stop before you go past 27. Look out: the denominator stays 4.”",
        ell="Frame: “27 ÷ 4 = 6 remainder 3, so 27/4 = 6 3/4.” Rehearse with a partner.",
        tier2="Times table square: find the 4 column, run a finger to 24.",
        watch="Changing the denominator to the remainder (6 4/3). “The parts are still quarters.”"),
    _gd(point="★★ 7 halves in context: 7/2 = 3 1/2 liters.",
        steps="1. Each bottle is 1/2: 7 bottles is 7/2. 2. Ring 2 bottles for each liter. 3. Count the rings: 3. 4. 1 bottle left is 1/2. Write 3 1/2 liters.",
        tell="“Two half bottles make 1 liter. Ring pairs of bottles.”",
        ell="Teach “altogether” = all together, add them all. Point to “liter” and “half”. Frame: “7 halves is 3 and a half liters.”",
        tier2="Give 7 half-circle cards and let students pair them into wholes.",
        watch="Answering 7 liters (counting bottles, not halves). “Is each bottle a whole liter?”"),
    _gd(point="★★★ Dhiyab moved the first digit across instead of dividing.", student="“Dhiyab is wrong. 43 ÷ 4 = 10 r 3, so it is 10 3/4.”",
        steps="1. Divide 43 by 4: 10 r 3. 2. Write 10 3/4. 3. Check Dhiyab: 4 3/4 is only 19 quarters. 4. Write “Dhiyab moved the digits. Dhiyab did not divide.”",
        tell="“Do not just copy the digits. Divide to check.”",
        ell="Frame: “Dhiyab is wrong because ___. The answer is ___.” Partners say it before writing.",
        tier2="Forced choice: “Is 43 quarters about 4 wholes or about 10 wholes?” Then divide with a times table square.",
        watch="Agreeing with Dhiyab because the digits look right. “Divide 43 by 4. What do you get?”",
        reveals="Whether students divide or read digits. Skip if overloaded."),
    _gd(point="★★★ Work backwards: 27 ÷ 5 = 5 r 2, so the number is 5.",
        steps="1. The box is the whole and the denominator. 2. Try a number: 27 ÷ it. 3. Check the answer is the same number and the remainder is 2. 4. 27 ÷ 5 = 5 r 2, so 5.",
        tell="“The same number goes in every box. Try a number and check it.”",
        ell="Frame: “I tried ___. 27 ÷ ___ = ___ r ___. It works / does not work.”",
        tier2="Give two choices: “Is it 4 or 5?” Divide both with a times table square.",
        watch="Putting 25 or 2 in the box. “The same number goes in every box. Does 27 ÷ 25 give 25?”",
        stuck="Try a number: “Is it 4? 27 ÷ 4 = 6 r 3. No.” Then try 5.",
        reveals="Reasons about the link between ÷ and the mixed number. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="8/5 = 1 3/5.", reveals="Groups wholes and a remainder.",
        ell="Point to “convert” (change). Students may use the frame: “There is ___ whole and ___ fifths left.”",
        tier2="Allow ringing the full bar on the picture. No other help: this is the check.",
        watch="Writing 8 3/5 or 1 3/8. Note it for tomorrow; no help during the exit."),
    _gd(point="31 ÷ 8 = 3 r 7, so 3 7/8; the denominator does not change.", reveals="Divides and keeps the denominator. Students who change the denominator need the strip picture again tomorrow.",
        ell="Read the question aloud. Point to “denominator” (the bottom number) and “change”.",
        tier2="Times table square allowed. Read the yes or no question aloud.",
        watch="Writing 3 7/7 or circling Yes. Note it: re-teach with the strip picture."),
]): p["guide"] = g

# ---------- Upgrade (year batch yb05, 24 Nov rules): 4 spaced warm-up boxes, student lines, fitted landscape boxes.
from lessons import BOX
from defs._yb05 import intros, fit_boxes, warm_guide, rect
L["warm4"] = [
    dict(q='<p class="big">8 × 6 =</p>', a="48", slide="8 × 6 = ___", strand="Multiply", when="fluency", calc=True),
    dict(q=f'Find the perimeter of the square.<div class="vis">{rect("9 cm", "9 cm", w=120, h=120)}</div><p class="frame">Perimeter = {BOX} cm</p>', a="36 cm",
         slide="A square has sides of 9 cm. Find the perimeter.", strand="Measure", when="last term", calc=False),
    dict(q=f'Is 51 a prime number?{yes_no()}', a="No: 3 × 17 = 51", slide="Is 51 a prime number?", strand="Prime numbers", when="last month", calc=False),
    dict(q='<p class="big">567 − 289 =</p>', a="278", slide="567 − 289 = ___", strand="Subtract", when="earlier grade", calc=True),
]
L["student_intro"] = "In this lesson we will change improper fractions into mixed numbers. We will group the parts into wholes."
warm_guide(L, ["multiply", "perimeter", "prime numbers", "subtract"])
intros(L,
    learn="In this part we learn 3 words: improper fraction, mixed number and remaining.",
    prereq=["In this problem we count the quarters in one whole.", "In this problem we find the mixed number.",
            "In this problem we divide and write the remainder."],
    ido=["In this problem we circle each whole in 7 thirds.", "In this problem we group 23 sixths into wholes.",
         "In this problem we convert 32 sevenths by dividing."],
    wedo=["In this problem we circle each whole in 9 halves.", "In this problem we group 11 quarters into wholes.",
          "In this problem we convert 22 thirds by dividing.", "In this problem we convert 107 tenths by dividing."],
    youdo=["In this problem we group 7 quarters into wholes.", "In this problem we write the fraction, then convert it.",
           "In this problem we shade 8 thirds, then convert.", "In this problem we divide to convert 10 thirds.",
           "In this problem we divide to convert 27 quarters.", "In this problem we find the liters of juice.",
           "In this problem we explain the mistake.", "In this problem we find the missing number."],
    exit=["In this problem we convert 8 fifths.", "In this problem we convert 31 eighths by dividing."])
fit_boxes(L)


# ---------------------------------------------------------------- 26 Nov: tools, support cards, warm-up guides (QA qw5)
def _S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


MX = lambda n, d: {"k": "mixedfrac", "num": n, "den": d} if n // d <= 6 else {"k": "numberline", "from": 0, "to": -(-n // d), "step": 1, "labels": "all", "marks": [round(n / d, 3)]}
NLF = lambda n, d: {"k": "numberline", "from": 0, "to": -(-n // d), "den": d, "marks": [f"{n}/{d}"]}
EG = lambda n, d: {"k": "equalgroups", "groups": n // d, "each": d, "total": n, "remainder": n % d, "item": "parts"}


def _cv(n, d, divide=False):
    w, r = divmod(n, d)
    name = {2: "halves", 3: "thirds", 4: "quarters", 5: "fifths", 6: "sixths", 7: "sevenths", 8: "eighths", 10: "tenths"}[d]
    mixed = f"{w} {r}/{d}" if r else f"{w}"
    if divide:
        c = [f"Take {n} counters (each is 1 of the {name}).", f"Make groups of {d}: each group is 1 whole.", f"{w} groups and {r} left: {n} ÷ {d} = {w} r {r}."]
        v = [f"Count in {d}s on a number line to {n}: {', '.join(str(d * i) for i in range(1, w + 1))}.", f"{w} jumps and {r} more: {mixed}."]
    else:
        c = [f"Take {n} {name} fraction pieces.", f"Put {d} {name} together to make each whole.", f"Count the wholes ({w}) and the pieces left ({r})."]
        v = [f"Draw bars cut into {d}. Shade {n} parts.", "Ring each full bar. The rings are the wholes, the parts left are the fraction."]
    return _S(c, v, f"“{d} {name} make 1 whole, so {n}/{d} = {mixed}. The parts are still {name}.”", [MX(n, d), EG(n, d) if divide else NLF(n, d)])


def _tools(n, d, divide=False):
    return [MX(n, d), EG(n, d) if divide else NLF(n, d)] + ([{"k": "multchart", "col": d}] if divide and d <= 12 else [])


SUP = {
    "prereq": [
        (_S(["Put 4 quarter pieces together.", "They make 1 whole circle."], ["Draw a circle cut into 4. Count the parts."], "“4 quarters make 1 whole.”", [{"k": "fractioncircles"}, {"k": "fractionbar", "den": 4, "shaded": 4}]),
         [{"k": "fractionbar", "den": 4, "shaded": 4}]),
        (_S(["Build 7 thirds with pieces: 2 wholes and 1 third.", "Lay the cards 7/3 and 2 1/3 next to the pieces."], ["Draw both as bars: the same length."], "“A mixed number has a whole number and a fraction.”", [MX(7, 3)]),
         [MX(7, 3)]),
        (_S(["Take 17 counters.", "Make groups of 5: 3 groups, 2 left."], ["Count in 5s on a number line: 5, 10, 15, then 2 more."], "“17 ÷ 5 = 3 r 2.”", [EG(17, 5)]),
         [EG(17, 5), {"k": "multchart", "col": 5}]),
    ],
    "ido": [(_cv(7, 3), _tools(7, 3)), (_cv(23, 6), _tools(23, 6)), (_cv(32, 7, True), _tools(32, 7, True))],
    "wedo": [(_cv(9, 2), _tools(9, 2)), (_cv(11, 4), _tools(11, 4)), (_cv(22, 3, True), _tools(22, 3, True)),
             (_S(["Take 107 tenths as 10 ten-rods and 7 cubes (each cube is 1 tenth).", "Each rod of 10 tenths is 1 whole.", "10 wholes and 7 tenths."],
                 ["Draw a number line 0 to 11. Count 10 wholes, then 7 tenths."], "“10 tenths make 1 whole, so 107/10 = 10 7/10.”", [{"k": "numberline", "from": 10, "to": 11, "den": 10, "marks": ["107/10"]}]),
              [{"k": "bundles", "tens": 10, "ones": 7}, {"k": "numberline", "from": 10, "to": 11, "den": 10, "marks": ["107/10"]}])],
    "youdo": [(_cv(7, 4), _tools(7, 4)), (_cv(12, 5), _tools(12, 5)), (_cv(8, 3), _tools(8, 3)), (_cv(10, 3, True), _tools(10, 3, True)),
              (_cv(27, 4, True), _tools(27, 4, True)),
              (_S(["Take 7 half cups (or 7 half circles).", "Pair them: 2 halves make 1 liter.", "3 pairs and 1 half: 3 1/2 liters."], ["Draw 7 bottles. Ring them in pairs."], "“2 halves make 1 whole liter.”", [MX(7, 2)]),
               [MX(7, 2), NLF(7, 2)]),
              (_cv(43, 4, True), _tools(43, 4, True)),
              (_S(["Take 27 counters.", "Try groups of 4: 6 groups, 3 left. Not the same number.", "Try groups of 5: 5 groups, 2 left. It works."], ["Count in 5s to 27 on a number line: 5 jumps, 2 more."],
                  "“27 ÷ 5 = 5 r 2, so 27/5 = 5 2/5.”", [EG(27, 5), MX(27, 5)]), [EG(27, 5), {"k": "multchart", "col": 5}])],
    "exit": [(_cv(8, 5), _tools(8, 5)), (_cv(31, 8, True), _tools(31, 8, True))],
}
for sec, lst in SUP.items():
    assert len(lst) == len(L[sec]), (sec, len(lst), len(L[sec]))
    for p, (sup, tools) in zip(L[sec], lst):
        p["guide"] = _gd(tools=tools) + (p.get("guide") or "") + _gd(support=sup)

L["warm4_guides"] = [
    _gd(intro="We find 8 × 6.", steps=["5 × 6 = 30.", "3 × 6 = 18.", "30 + 18 = 48."], point="8 sixes is 5 sixes and 3 more sixes.", ell="Frame: “8 groups of 6 is ___.”",
        tier2="Multiplication chart: read down the 6 column.", watch="Writing 42. Response: “Count in 6s.”", tools=[{"k": "multchart", "col": 6, "hit": [8, 6]}],
        support=_S(["Make 8 rows of 6 counters.", "Count 5 rows: 30. Then 3 rows: 18."], ["Draw an 8 by 6 array split after 5 rows."], "“30 + 18 = 48.”", [{"k": "array", "rows": 8, "cols": 6, "split": 5, "showTotal": True}])),
    _gd(intro="We find the perimeter of a 9 cm square.", steps=["A square has 4 equal sides.", "9 + 9 + 9 + 9.", "36 cm."], point="Perimeter is the distance all the way around: 4 sides of 9 cm.",
        ell="Frame: “The perimeter is ___ cm.”", tier2="Squared paper.", watch="Writing 18 (2 sides) or 81 (area). Response: “Walk all the way around.”", tools=[{"k": "grid", "cols": 9, "rows": 9}],
        support=_S(["Lay 4 strips of 9 cm as a square.", "Add the lengths: 9, 18, 27, 36."], ["Draw the square. Label all 4 sides 9 cm."], "“4 sides of 9 cm is 36 cm.”", [{"k": "grid", "cols": 9, "rows": 9}])),
    _gd(intro="We check if 51 is a prime number.", steps=["Try 2: 51 is odd. No.", "Try 3: 3 × 17 = 51. Yes.", "51 has factors 3 and 17: not prime."],
        point="A prime number has only 2 factors, 1 and itself; 51 also has 3 and 17.", ell="Frame: “51 is not prime because ___ × ___ = 51.”", tier2="Counters: try equal rows.",
        watch="Saying yes because 51 is odd. Response: “Try rows of 3.”", tools=[{"k": "array", "rows": 3, "cols": 17, "showTotal": True}],
        support=_S(["Take 51 counters.", "Try rows of 3: 17 in each row, none left."], ["Draw a 3 by 17 array."], "“51 makes a rectangle that is not 1 row, so it is not prime.”", [{"k": "array", "rows": 3, "cols": 17, "showTotal": True}])),
    _gd(intro="We subtract 289 from 567.", steps=["Ones: exchange 1 ten: 17 − 9 = 8.", "Tens: exchange 1 hundred: 15 − 8 = 7.", "Hundreds: 4 − 2 = 2."],
        point="Exchanging keeps the number the same: 567 is also 4 hundreds, 15 tens, 17 ones.", ell="Frame: “I exchange 1 ___ for 10 ___.”", tier2="Base-10 blocks.",
        watch="Taking 7 from 9. Response: “Top minus bottom. Exchange first.”", tools=[{"k": "column", "op": "-", "a": 567, "b": 289}],
        support=_S(["Build 567 with base-10 blocks.", "Exchange, then take away 289."], ["Draw 567 as hundreds, tens and ones. Cross out 289."], "“567 − 289 = 278.”", [{"k": "column", "op": "-", "a": 567, "b": 289}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g


# ---- best tools (BESTTOOLS.md, Tim 27 Nov): 2-3 ranked tools per problem, pre-loaded; support card concrete/visual tools ----
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "col": 6, "hit": [8, 6]}, {"k": "array", "rows": 8, "cols": 6, "split": 5, "showTotal": True}, {"k": "countingstick", "step": 6}],
        [{"k": "grid", "cols": 9, "rows": 9}, {"k": "array", "rows": 9, "cols": 9, "showTotal": True}, {"k": "areatiles", "cols": 9, "rows": 9}],
        [{"k": "array", "rows": 3, "cols": 17, "showTotal": True}, {"k": "areamodel", "a": 3, "b": 17, "split": "place"}, {"k": "grid", "cols": 17, "rows": 3}],
        [{"k": "column", "op": "-", "a": 567, "b": 289}, {"k": "base10", "a": 567, "b": 289, "op": "-"}, {"k": "pvchart", "digits": "567"}],
    ],
    "prereq": [
        [{"k": "fractionbar", "den": 4, "shaded": 4}, {"k": "numberline", "from": 0, "to": 1, "den": 4, "labels": "ends", "marks": [{"at": "4/4"}]}, {"k": "fractionstrips", "dens": [1, 4], "shade": {"4": 4}}],
        [{"k": "mixedfrac", "num": 7, "den": 3}, {"k": "numberline", "from": 0, "to": 3, "den": 3, "labels": "ends", "marks": [{"at": "7/3"}]}, {"k": "fractionbar", "den": 3, "shaded": 7, "bars": 3}],
        [{"k": "equalgroups", "groups": 3, "each": 5, "total": 17, "remainder": 2, "item": "parts"}, {"k": "barmodel", "mode": "equal", "groups": 3, "each": 5, "total": 17}, {"k": "sharemat", "total": 17, "groups": 3, "mode": "share", "answer": 5}],
    ],
    "ido": [
        [{"k": "mixedfrac", "num": 7, "den": 3}, {"k": "numberline", "from": 0, "to": 3, "den": 3, "marks": ["7/3"]}, {"k": "fractionbar", "den": 3, "shaded": 7, "bars": 3}],
        [{"k": "mixedfrac", "num": 23, "den": 6}, {"k": "numberline", "from": 0, "to": 4, "den": 6, "marks": ["23/6"]}, {"k": "fractionbar", "den": 6, "shaded": 23, "bars": 4}],
        [{"k": "mixedfrac", "num": 32, "den": 7}, {"k": "numberline", "from": 0, "to": 5, "den": 7, "labels": "ends", "marks": [{"at": "32/7"}]}, {"k": "fractionbar", "den": 7, "shaded": 32, "bars": 5}],
    ],
    "wedo": [
        [{"k": "mixedfrac", "num": 9, "den": 2}, {"k": "numberline", "from": 0, "to": 5, "den": 2, "marks": ["9/2"]}, {"k": "fractionbar", "den": 2, "shaded": 9, "bars": 5}],
        [{"k": "mixedfrac", "num": 11, "den": 4}, {"k": "numberline", "from": 0, "to": 3, "den": 4, "marks": ["11/4"]}, {"k": "fractionbar", "den": 4, "shaded": 11, "bars": 3}],
        [{"k": "numberline", "from": 0, "to": 8, "step": 1, "labels": "all", "marks": [7.333]}, {"k": "barmodel", "mode": "equal", "groups": 7, "each": 3, "total": 22}, {"k": "countingstick", "step": 3}],
        [{"k": "bundles", "tens": 10, "ones": 7}, {"k": "numberline", "from": 10, "to": 11, "den": 10, "marks": ["107/10"]}, {"k": "fractionstrips", "dens": [1, 10], "line": "107/10"}],
    ],
    "youdo": [
        [{"k": "mixedfrac", "num": 7, "den": 4}, {"k": "numberline", "from": 0, "to": 2, "den": 4, "marks": ["7/4"]}, {"k": "fractionbar", "den": 4, "shaded": 7, "bars": 2}],
        [{"k": "mixedfrac", "num": 12, "den": 5}, {"k": "numberline", "from": 0, "to": 3, "den": 5, "marks": ["12/5"]}, {"k": "fractionbar", "den": 5, "shaded": 12, "bars": 3}],
        [{"k": "mixedfrac", "num": 8, "den": 3}, {"k": "numberline", "from": 0, "to": 3, "den": 3, "marks": ["8/3"]}, {"k": "fractionbar", "den": 3, "shaded": 8, "bars": 3}],
        [{"k": "mixedfrac", "num": 10, "den": 3}, {"k": "numberline", "from": 0, "to": 4, "den": 3, "labels": "ends", "marks": [{"at": "10/3"}]}, {"k": "fractionbar", "den": 3, "shaded": 10, "bars": 4}],
        [{"k": "mixedfrac", "num": 27, "den": 4}, {"k": "numberline", "from": 0, "to": 7, "den": 4, "labels": "ends", "marks": [{"at": "27/4"}]}, {"k": "fractionbar", "den": 4, "shaded": 27, "bars": 7}],
        [{"k": "mixedfrac", "num": 7, "den": 2}, {"k": "numberline", "from": 0, "to": 4, "den": 2, "marks": ["7/2"]}, {"k": "fractionbar", "den": 2, "shaded": 7, "bars": 4}],
        [{"k": "numberline", "from": 0, "to": 11, "step": 1, "labels": "all", "marks": [10.75]}, {"k": "barmodel", "mode": "equal", "groups": 10, "each": 4, "total": 43}, {"k": "countingstick", "step": 4}],
        [{"k": "equalgroups", "groups": 5, "each": 5, "total": 27, "remainder": 2, "item": "parts"}, {"k": "numberline", "from": 0, "to": 6, "den": 5, "labels": "ends", "marks": [{"at": "27/5"}]}, {"k": "fractionbar", "den": 5, "shaded": 27, "bars": 6}],
    ],
    "exit": [
        [{"k": "mixedfrac", "num": 8, "den": 5}, {"k": "numberline", "from": 0, "to": 2, "den": 5, "marks": ["8/5"]}, {"k": "fractionbar", "den": 5, "shaded": 8, "bars": 2}],
        [{"k": "mixedfrac", "num": 31, "den": 8}, {"k": "numberline", "from": 0, "to": 4, "den": 8, "labels": "ends", "marks": [{"at": "31/8"}]}, {"k": "fractionbar", "den": 8, "shaded": 31, "bars": 4}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "array", "rows": 8, "cols": 6, "split": 5, "showTotal": True}, {"k": "array", "rows": 8, "cols": 6, "split": 5, "showTotal": True}),
        ({"k": "grid", "cols": 9, "rows": 9}, {"k": "grid", "cols": 9, "rows": 9}),
        ({"k": "array", "rows": 3, "cols": 17, "showTotal": True}, {"k": "array", "rows": 3, "cols": 17, "showTotal": True}),
        ([{"k": "base10", "a": 567, "b": 289, "op": "-"}, {"k": "pvchart", "digits": "567"}], {"k": "column", "op": "-", "a": 567, "b": 289}),
    ],
    "prereq": [
        ({"k": "fractioncircles"}, {"k": "fractionbar", "den": 4, "shaded": 4}),
        ({"k": "mixedfrac", "num": 7, "den": 3}, {"k": "fractionbar", "den": 3, "shaded": 7, "bars": 3}),
        ([{"k": "sharemat", "total": 17, "groups": 3, "mode": "share", "answer": 5}, {"k": "equalgroups", "groups": 3, "each": 5, "total": 17, "remainder": 2, "item": "parts"}], {"k": "equalgroups", "groups": 3, "each": 5, "total": 17, "remainder": 2, "item": "parts"}),
    ],
    "ido": [
        ({"k": "mixedfrac", "num": 7, "den": 3}, {"k": "fractionbar", "den": 3, "shaded": 7, "bars": 3}),
        ({"k": "mixedfrac", "num": 23, "den": 6}, {"k": "fractionbar", "den": 6, "shaded": 23, "bars": 4}),
        ([{"k": "sharemat", "total": 32, "groups": 4, "mode": "share", "answer": 7}, {"k": "equalgroups", "groups": 4, "each": 7, "total": 32, "remainder": 4, "item": "parts"}], {"k": "numberline", "from": 0, "to": 5, "den": 7, "labels": "ends", "marks": [{"at": "32/7"}]}),
    ],
    "wedo": [
        ({"k": "mixedfrac", "num": 9, "den": 2}, {"k": "fractionbar", "den": 2, "shaded": 9, "bars": 5}),
        ({"k": "mixedfrac", "num": 11, "den": 4}, {"k": "fractionbar", "den": 4, "shaded": 11, "bars": 3}),
        ([{"k": "sharemat", "total": 22, "groups": 7, "mode": "share", "answer": 3}, {"k": "equalgroups", "groups": 7, "each": 3, "total": 22, "remainder": 1, "item": "parts"}], {"k": "numberline", "from": 0, "to": 8, "step": 1, "labels": "all", "marks": [7.333]}),
        ({"k": "numberline", "from": 10, "to": 11, "den": 10, "marks": ["107/10"]}, {"k": "numberline", "from": 10, "to": 11, "den": 10, "marks": ["107/10"]}),
    ],
    "youdo": [
        ({"k": "mixedfrac", "num": 7, "den": 4}, {"k": "fractionbar", "den": 4, "shaded": 7, "bars": 2}),
        ({"k": "mixedfrac", "num": 12, "den": 5}, {"k": "fractionbar", "den": 5, "shaded": 12, "bars": 3}),
        ({"k": "mixedfrac", "num": 8, "den": 3}, {"k": "fractionbar", "den": 3, "shaded": 8, "bars": 3}),
        ([{"k": "sharemat", "total": 10, "groups": 3, "mode": "share", "answer": 3}, {"k": "equalgroups", "groups": 3, "each": 3, "total": 10, "remainder": 1, "item": "parts"}], {"k": "numberline", "from": 0, "to": 4, "den": 3, "labels": "ends", "marks": [{"at": "10/3"}]}),
        ([{"k": "sharemat", "total": 27, "groups": 6, "mode": "share", "answer": 4}, {"k": "equalgroups", "groups": 6, "each": 4, "total": 27, "remainder": 3, "item": "parts"}], {"k": "numberline", "from": 0, "to": 7, "den": 4, "labels": "ends", "marks": [{"at": "27/4"}]}),
        ({"k": "mixedfrac", "num": 7, "den": 2}, {"k": "numberline", "from": 0, "to": 4, "den": 2, "marks": ["7/2"]}),
        ([{"k": "sharemat", "total": 43, "groups": 10, "mode": "share", "answer": 4}, {"k": "equalgroups", "groups": 10, "each": 4, "total": 43, "remainder": 3, "item": "parts"}], {"k": "numberline", "from": 0, "to": 11, "step": 1, "labels": "all", "marks": [10.75]}),
        ([{"k": "sharemat", "total": 27, "groups": 5, "mode": "share", "answer": 5}, {"k": "equalgroups", "groups": 5, "each": 5, "total": 27, "remainder": 2, "item": "parts"}], {"k": "numberline", "from": 0, "to": 6, "den": 5, "labels": "ends", "marks": [{"at": "27/5"}]}),
    ],
    "exit": [
        ({"k": "mixedfrac", "num": 8, "den": 5}, {"k": "fractionbar", "den": 5, "shaded": 8, "bars": 2}),
        ([{"k": "sharemat", "total": 31, "groups": 3, "mode": "share", "answer": 8}, {"k": "equalgroups", "groups": 3, "each": 8, "total": 31, "remainder": 7, "item": "parts"}], {"k": "numberline", "from": 0, "to": 4, "den": 8, "labels": "ends", "marks": [{"at": "31/8"}]}),
    ],
})
# ---- end best tools ----
