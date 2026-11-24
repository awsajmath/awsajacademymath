"""G4 · Convert mixed numbers to improper fractions.
Sources: WRM Y5 Autumn Block 4 (Fractions A) Step 5 teaching slides, worksheet, TA pre-teach and TA worksheet,
true or false, answers, and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn as svg:
circles and bars cut into equal parts (each whole exchanged for its parts), stacked fractions and mixed numbers,
and a multiply-then-add frame, large and uncluttered for SPED/ELL."""
import svg
from lessons import SBOX, lines, choices, yes_no, _gd
from defs._g4_fractions import eqm, pies, barsm, says, row, col

M = lambda w, n, d: ("m", w, n, d)
CAKE = "#F6B73C"


def convert(w, n, d, fs=38):
    """w n/d = [ ]/d : the mixed number and an improper fraction to write."""
    return eqm([M(w, n, d), "=", (None, d)], fs=fs)


def calc(w, n, d, fs=32):
    """Multiply the wholes, add the numerator, write the improper fraction."""
    return svg.stack(eqm([f"{w} × {d} =", "box"], fs=fs), eqm(["box", f"+ {n} =", "box"], fs=fs),
                     convert(w, n, d, fs=fs + 4), gap=6).replace("<svg ", '<svg data-write="1" ', 1)


def calc_wide(w, n, d, fs=40):
    """The same three steps side by side, for a full-width problem."""
    return row(eqm([f"{w} × {d} =", "box"], fs=fs), eqm(["box", f"+ {n} =", "box"], fs=fs), convert(w, n, d, fs=fs), gap=40)


L = dict(
    id="G4_Convert_mixed_numbers_to_improper_fractions", warm_h=30, check_h=50,
    tools=["grid", "numberline", "multchart", "counters"],
    grade="Grade 4",
    title="Convert mixed numbers to improper fractions",
    ican="I can change a mixed number into an improper fraction.",
    ccss="4.NF.B.3",
    wrm="WRM Year 5 · Autumn Block 4 · Step 5",
    warm_domains=["Place value", "Time", "Measure", "Add"],
    warm=[
        dict(low=dict(q=f'Round 3,749 to the nearest ten.<p class="big">{SBOX}</p>', a="3,750", slide="Round 3,749 to the nearest ten. ___"),
             high=dict(q=f'Round 45,962 to the nearest hundred.<p class="big">{SBOX}</p>', a="46,000", slide="Round 45,962 to the nearest hundred. ___")),
        dict(low=dict(q=f'Swim class is from 4:25 to 4:58. How many minutes?<p class="big">{SBOX} minutes</p>', a="33", slide="Swim class is from 4:25 to 4:58. How many minutes? ___ minutes"),
             high=dict(q=f'Swim class is from 4:48 to 5:25. How many minutes?<p class="big">{SBOX} minutes</p>', a="37", slide="Swim class is from 4:48 to 5:25. How many minutes? ___ minutes")),
        dict(low=dict(q=f'A pencil is 17 cm. A crayon is 9 cm. How much longer is the pencil?<p class="big">{SBOX} cm</p>', a="8 cm", slide="A pencil is 17 cm. A crayon is 9 cm. How much longer is the pencil? ___ cm"),
             high=dict(q=f'A ribbon is 1 m long. Cut off 35 cm. How much is left?<p class="big">{SBOX} cm</p>', a="65 cm", slide="A ribbon is 1 m long. Cut off 35 cm. How much is left? ___ cm")),
        dict(low=dict(q=f'<p class="big">645 + 289 = {SBOX}</p>', a="934", slide="645 + 289 = ___"),
             high=dict(q=f'<p class="big">3,764 + 4,587 = {SBOX}</p>', a="8,351", slide="3,764 + 4,587 = ___")),
    ],
    prereq=[
        dict(q=f'How many sixths make one whole?{pies(6, 6, r=36)}<p class="frame">{SBOX} sixths</p>', a="6",
             slide="How many sixths make one whole?"),
        dict(q=f'5 wholes. Each whole is 6 parts. How many parts? <p class="big">5 × 6 = {SBOX}</p>', a="30",
             slide="5 wholes of 6 parts: 5 × 6 = ___"),
        dict(q=f'Circle the improper fraction.{choices(["7/2", "3 1/2"])}', a="7/2",
             slide="Which is the improper fraction: 7/2 or 3 1/2?"),
    ],
    intro=dict(
        vocab=[("mixed number", "a whole number and a fraction, like 2 1/5"),
               ("improper fraction", "the numerator is bigger than (or equal to) the denominator, like 11/5"),
               ("exchange", "swap 1 whole for its parts: 1 = 5/5")],
        svg=svg.stack(pies(5, 11, r=50, ring=True, labels=True), eqm([M(2, 1, 5), "=", (5, 5), "+", (5, 5), "+", (1, 5), "=", (11, 5)], fs=34), gap=8),
        rule="Multiply the wholes by the denominator. Then add the numerator. The denominator stays the same.",
        stem="Each whole is worth ___. All the wholes are worth ___. Altogether there are ___.",
    ),
    ido=[
        dict(wide=True, prompt="Sam has 3 cakes. Sam cuts each cake in half. How many halves are there?",
             svg=row(pies(2, 6, r=50, fill=CAKE), eqm(["3 =", (None, 2)], fs=44), gap=34),
             work="", a="6 halves. 3 = 6/2",
             notes="DO: Point to each cake: 'Each cake is 1 whole. Each whole is 2 halves.' Count the halves: 2, 4, 6. SAY: 'Each whole is worth 2 halves. 3 wholes are worth 6 halves.' Write 3 = 6/2. Then ask: 'What about 4 cakes?' (8/2)."),
        dict(prompt="Convert 2 1/3 to an improper fraction.", svg=col(pies(3, 7, r=44), convert(2, 1, 3, fs=40), gap=10),
             a="7/3",
             notes="THINK ALOUD: 'Each whole is worth 3 thirds. 2 wholes are worth 6 thirds.' Count the full circles in thirds: 3, 6. 'Adding the 1 third, there are 7 thirds altogether.' Write 7/3. 'The parts are still thirds.'"),
        dict(prompt="Convert 4 1/6. Multiply, then add.", svg=calc(4, 1, 6),
             a="4 × 6 = 24, 24 + 1 = 25, so 4 1/6 = 25/6",
             notes="SAY: 'Each whole is worth 6 sixths. 4 wholes: 4 × 6 = 24 sixths.' Write it. 'Now add the fraction: 24 + 1 = 25.' Write 25/6. Point to the 1: 'Did I remember to add the numerator? Did the denominator change?'"),
    ],
    wedo=[
        dict(prompt="Convert 3 5/8 to an improper fraction.", svg=col(pies(8, 29, r=34, gap=12), convert(3, 5, 8, fs=38), gap=10),
             a="8/8 + 8/8 + 8/8 + 5/8 = 29/8",
             notes="ASK: 'How many eighths is each whole worth?' (8). Partners count the wholes in eighths: 8, 16, 24. 'Add the 5 eighths.' 24 + 5 = 29. Choral stem: 'Each whole is worth 8 eighths. All the wholes are worth 24 eighths. Altogether there are 29 eighths.'"),
        dict(prompt="Convert 3 1/4 to an improper fraction.", svg=col(barsm(4, 13, w=240, h=36), convert(3, 1, 4, fs=38), gap=10),
             a="13/4",
             notes="ASK: 'How many quarters in each bar?' Partner A counts the full bars in quarters (4, 8, 12), partner B adds the last quarter: 13. Write 13/4. 'Did the denominator change?' (No.)"),
        dict(prompt="Convert 2 4/5. Multiply, then add.", svg=calc(2, 4, 5),
             a="2 × 5 = 10, 10 + 4 = 14, so 2 4/5 = 14/5",
             notes="ASK: 'What do we multiply?' (the wholes by the denominator: 2 × 5 = 10). 'What do we add?' (the numerator, 4). 14/5. Students say each step to a partner."),
        dict(prompt="Convert 10 5/6. Multiply, then add.", svg=calc(10, 5, 6),
             a="10 × 6 = 60, 60 + 5 = 65, so 10 5/6 = 65/6",
             notes="Cold call: '10 wholes, each worth 6 sixths?' (60). 'Add 5.' (65). Students show the numerator on whiteboards, then write 65/6."),
    ],
    youdo=[
        dict(stars=1, prompt="Convert 2 3/4 to an improper fraction.", svg=col(pies(4, 11, r=40), convert(2, 3, 4), gap=10),
             a="11/4"),
        dict(stars=1, prompt="Convert 2 3/8 to an improper fraction.", svg=col(pies(8, 19, r=40), convert(2, 3, 8), gap=10),
             a="19/8"),
        dict(stars=1, prompt="Shade 3 2/5 on the bars. Then convert.", svg=col(barsm(5, 0, n=4, w=240, h=34, write=True), convert(3, 2, 5), gap=10),
             a="Shade 3 full bars and 2 fifths. 3 2/5 = 17/5"),
        dict(stars=2, prompt="Convert 3 1/3. Multiply, then add.", svg=calc(3, 1, 3),
             a="3 × 3 = 9, 9 + 1 = 10, so 3 1/3 = 10/3"),
        dict(stars=2, prompt="Find the pattern. Complete.",
             svg=row(svg.stack(eqm([M(2, 1, 7), "=", (15, 7)], fs=34), eqm([M(2, 2, 7), "=", (16, 7)], fs=34), gap=4),
                     svg.stack(eqm([M(2, 3, 7), "=", (None, 7)], fs=34), eqm([M(2, 4, 7), "=", (None, 7)], fs=34), gap=4), gap=30),
             a="17/7 and 18/7 (1 more seventh each time)"),
        dict(stars=2, prompt="The pizzas are cut into fifths. How many fifths are there?",
             svg=pies(5, 23, r=40, gap=12, fill=CAKE), work=f'<p class="frame">{SBOX} fifths</p>',
             a="23 fifths. 4 3/5 = 23/5"),
        dict(stars=3, prompt="Do you agree with Whitney? Explain.", svg=says("Whitney", [M(5, 3, 8), "=", (40, 8)], w=260, fs=28),
             work=yes_no() + lines(2), a="No. 5 × 8 = 40, then add 3: 43/8. Whitney forgot to add the numerator. 40/8 is exactly 5."),
        dict(stars=3, prompt="Complete.",
             svg=svg.stack(eqm([M(1, 3, 5), "=", (None, 5)], fs=32), eqm([M(4, 3, 5), "=", (None, 5)], fs=32),
                           eqm([M(None, 3, 5), "=", (88, 5)], fs=32), gap=4),
             a="8/5, 23/5, and 17 (17 × 5 = 85, 85 + 3 = 88)"),
    ],
    exit=[
        dict(wide=True, prompt="Convert 2 1/4 to an improper fraction.", svg=row(pies(4, 9, r=42), convert(2, 1, 4, fs=40), gap=30),
             work="", a="9/4"),
        dict(wide=True, prompt="Convert 5 1/6. Multiply, then add. Did the denominator change?", svg=calc(5, 1, 6, fs=36),
             work=yes_no(), a="5 × 6 = 30, 30 + 1 = 31, so 31/6. No, the denominator stays 6."),
    ],
)

# ---------- Guide D (Y5 Aut B4 Step 5), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y5 · Autumn · Block 4 · Step 5 · Convert mixed numbers to improper fractions"
L["guide_url"] = "https://drive.google.com/file/d/1p4TP5oP95fFX04-2tq0VIA5kgtN3epA0/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>Each whole is worth denominator-many parts, so a mixed number becomes an improper fraction by “wholes × denominator, then add the numerator”: “Each whole is worth ___; all the wholes are worth ___; adding the fraction there are ___ altogether.”</p>
<div class="dnm"><b>Do not miss:</b> exchange each whole for its parts, then ADD the extra parts. The denominator does not change.</div>
<h4>Key model</h4><p>Circles or bars, each whole exchanged for its parts, then 5 1/6 = 5 × 6/6 + 1/6 = 31/6.</p>
<h4>Avoid</h4><p>Do not teach “× then +” before the exchanged-wholes picture is understood. Whitney's error: 4 1/7 is not 28/7.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>Students do one side: ★ Try this or ★★ Challenge. 4 minutes. Rotate: place value, time, measure, add.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>One whole = denominator parts: 6 sixths make 1 whole.</li><li>Multiply whole × denominator: 5 × 6 = 30.</li><li>Improper fraction or mixed number: 7/2 is the improper fraction.</li></ul>
<div class="dnm"><b>Gate:</b> if “one whole = denominator parts” is not secure, stay here. Run the TA pre-teach: build 3 3/4 from cubes and count that each whole is 4 quarters. If 5 × 6 fails, skip count the denominator that many times.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>mixed number</b> = a whole number and a fraction</li><li><b>improper fraction</b> = numerator bigger than (or equal to) the denominator</li><li><b>exchange</b> = swap one whole for its equal parts</li></ul>
<h4>Teacher words</h4><ul><li>“How many parts is each whole worth?”</li><li>“How many parts are all the wholes worth?”</li><li>“Now add the fraction. How many parts altogether?”</li><li>“Did you remember to add the numerator? Does the denominator change?”</li></ul>
<h4>Routine</h4><p>Read it, model it (exchange the wholes), say the structure, solve it (× then +), justify it (denominator unchanged). Rehearse the stem: choral, partner, on your own.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>One whole = denominator parts: 3 cakes cut in half, 3 = 6/2.</li><li>On circles, exchange each whole for its parts, then add the extra part: 2 1/3 = 7/3.</li><li>Link the picture to × then +: 4 × 6 = 24, 24 + 1 = 25, so 25/6.</li></ol>
<h4>Watch for</h4><ul><li><b>Puts the whole on top (5 1/6 = 6/6):</b> exchange each whole for 6 sixths first, then add.</li><li><b>Multiplies the numerator by the whole:</b> “Multiply the whole by the denominator.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A multiplies the wholes, partner B adds the numerator. Together say the stem.</p>
<h4>Watch for</h4><ul><li><b>Counts every part one by one:</b> group the wholes: “3 lots of 8.”</li><li><b>Changes the denominator:</b> “The parts are still sixths.” Point to the picture.</li></ul>
<h4>If stuck</h4><p>Forced choice: “Is 5 1/6 more than 5 wholes?” Then explain.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep fraction strips and a times table square on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: exchange wholes, add the part, write the improper fraction. Leave the pizzas and the ★★★ problems until the picture and × + link is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>2 1/4 = 9/4. Shows: exchanges wholes and adds the part.</li><li>5 1/6: 5 × 6 + 1 = 31, so 31/6, denominator unchanged. Shows: × + and keeps the denominator.</li></ul>
<h4>Show call</h4><p>Show Whitney's 4 1/7 = 28/7: “Do you agree? What did Whitney forget?” (Whitney forgot to add 1: 29/7.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (one side) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stem</h4><p>“Each whole is worth ___. All the wholes are worth ___. Adding the fraction, there are ___ altogether.”</p><h4>Support</h4><p>Fraction strips, cubes and a times table square on the tables.</p>""",
}
L["warm_guide"] = _gd(point="Warm-up is review, not new learning. Students choose one side.",
                      tier2="Read the ★ questions aloud. Have a clock and a ruler ready.")
for p, g in zip(L["prereq"], [
    _gd(point="One whole = denominator parts: 6 sixths make 1 whole.", say="“How many sixths make one whole?”",
        ell="Point to “sixths” and “whole”. Frame: “6 sixths make 1 whole.” Chorus, then partners.",
        tier2="Build 1 whole from 6 sixth strips.",
        watch="Writing 1 (one circle). “How many parts are in one whole?”",
        stuck="Gate: if this fails, run the TA pre-teach (build 3 3/4 from cubes) before the main lesson."),
    _gd(point="Multiply the wholes by the denominator.", say="“5 wholes. Each whole is 6 parts. How many parts?”",
        ell="Point to “each”. Frame: “5 wholes of 6 parts is 30 parts.” Chorus it.",
        tier2="Skip count in 6s five times on fingers.",
        watch="Adding (5 + 6 = 11) instead of multiplying. “5 groups of 6. Count in 6s.”",
        stuck="Gate: if 5 × 6 fails, skip count the denominator before the × + problems."),
    _gd(point="Improper fraction vs mixed number.", say="“Which one has no whole number?”",
        ell="Match each card to a picture: 7/2 and 3 1/2 show the same amount. Chorus each word. Frame: “7/2 is the improper fraction. The top is bigger.”",
        tier2="Forced choice: “Is the top number bigger than the bottom number?” Point to each.",
        watch="Circling 3 1/2 because it looks harder. “An improper fraction has no whole number. The top is bigger.”"),
]): p["guide"] = g
L["learn_guide"] = _gd(point="Each whole is worth denominator parts. Multiply the wholes by the denominator, then add the numerator. The denominator stays the same.",
                       ell="Pre-teach 3 words only: mixed number, improper fraction, exchange. Say each word, students repeat, point to the picture.",
                       student="“Each whole is worth ___. All the wholes are worth ___. Adding the fraction, there are ___ altogether.” Rehearse: choral, partner, on your own.",
                       tier2="Model before procedure: exchange each whole for its parts on circles or fraction strips before any × +. Keep the picture visible while students write.")
for p, g in zip(L["ido"], [
    _gd(point="Each whole = denominator parts: 3 = 6/2.", say="“How many halves is each cake worth? How many halves altogether?”", student="“Each whole is worth 2 halves. 3 wholes are worth 6 halves.”",
        ell="Point to each cake and count the halves aloud; students echo. Gesture: a chopping hand for “cut in half”.",
        tier2="Use paper circles: cut 3 in half live and count the pieces.",
        watch="Answering 3 (counting cakes, not halves). “Each cake is now 2 pieces. Count the pieces.”"),
    _gd(point="Exchange the wholes, then add the part: 2 1/3 = 7/3.", say="“How many thirds are the 2 wholes worth? Now add the fraction.”", student="“Adding the fraction, there are 7 thirds altogether.”",
        ell="Teach “exchange” = swap. Frame: “I swap 1 whole for 3 thirds.” Students echo.",
        tier2="Fraction circles: swap each whole circle for 3 third pieces, then count all the pieces.",
        watch="Writing 3/3 or 2/3 (the whole number on top, no exchange). “How many thirds is 1 whole?”"),
    _gd(point="Multiply, then add: 4 × 6 + 1 = 25, so 25/6.", say="“Did you remember to add the numerator? Does the denominator change?”", student="“So 4 1/6 is 25/6 as an improper fraction.”",
        ell="Point to “multiply” then “add” and tap each step box. Students say: “Multiply, then add.”",
        tier2="Keep the picture of 4 whole bars and 1 sixth beside the calculation.", watch="Writing 24/6 (forgot to add the 1). “Did you add the numerator?”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="Repeated addition of wholes: 8/8 + 8/8 + 8/8 + 5/8 = 29/8.", say="“How many eighths is each whole worth?”",
        ell="Partners count in 8s together, then say the stem: “Each whole is worth 8 eighths. All the wholes are worth 24 eighths. Altogether there are 29 eighths.”",
        tier2="Count in 8s on a times table square: 8, 16, 24, then 5 more on fingers.",
        watch="Counting every part one by one. Group the wholes: “3 lots of 8.”"),
    _gd(point="Bars: 3 1/4 = 13/4.", say="“Does the denominator change?”",
        ell="Partner A says “4, 8, 12”, partner B says “and 1 more is 13”. Then together: “13 quarters.”",
        tier2="Cover the last bar, count the full bars in 4s, then uncover and add 1.",
        watch="Writing 13/16 (changing the denominator). “The parts are still quarters.”"),
    _gd(point="× then +: 2 × 5 + 4 = 14, so 14/5.", say="“What do we multiply? What do we add?”",
        ell="Students say each step to a partner: “2 × 5 = 10. 10 + 4 = 14.”",
        tier2="Point to each number with a finger as you say it: wholes, denominator, numerator.",
        watch="Multiplying the numerator by the whole (2 × 4 = 8). “Multiply the wholes by the bottom number.”",
        stuck="Draw 2 bars in fifths and 4 more fifths, then count."),
    _gd(point="Larger numbers: 10 × 6 + 5 = 65, so 65/6.", say="“10 wholes, each worth 6 sixths?”",
        ell="Frame: “10 wholes are worth 60 sixths. Add 5. There are 65 sixths.” Chorus.",
        tier2="Smaller step first: 2 5/6, then 10 5/6.",
        reveals="Uses × + confidently without a picture.", watch="Writing 60/6 (forgot to add the 5). “Did you add the numerator?”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="Count the wholes in quarters, then add: 11/4.",
        steps="1. Each circle is 4 quarters. 2. Count the full circles in 4s: 4, 8. 3. Add the 3 quarters: 11. 4. Write 11/4.",
        tell="“Count the full circles in 4s. Then add the parts left.”",
        ell="Frame: “Each whole is worth 4 quarters. Altogether there are 11 quarters.”",
        tier2="Count in 4s: 4, 8, then 3 more.", watch="Writing 3/4 or 11/8. “Count all the quarters. The bottom stays 4.”"),
    _gd(point="Eighths: 8, 16, then 3 more = 19/8.",
        steps="1. Each circle is 8 eighths. 2. Count the full circles in 8s: 8, 16. 3. Add 3: 19. 4. Write 19/8.",
        tell="“Look out: the bottom number stays 8.”",
        ell="Point to “eighths”. Frame: “2 wholes are worth 16 eighths. Add 3. 19 eighths.”",
        tier2="Count in 8s on the times table square, then 3 more on fingers.",
        watch="Writing 19/16 or 2/8. “The parts are still eighths.”"),
    _gd(point="Shade 3 full bars and 2 fifths, then convert: 17/5.",
        steps="1. Shade 3 whole bars. 2. Shade 2 fifths in the next bar. 3. Count all the shaded fifths: 5, 10, 15, 16, 17. 4. Write 17/5.",
        tell="“Shade 3 whole bars first. Then shade 2 parts.”",
        ell="Pre-teach “shade” = color in. Frame: “I shaded 3 wholes and 2 fifths.”",
        tier2="Count each fifth as you shade.", watch="Shading 3 parts and 2 parts only (5/5). “3 is 3 whole bars.”"),
    _gd(point="★★ × then +: 3 × 3 + 1 = 10, so 10/3.",
        steps="1. Multiply the wholes by the denominator: 3 × 3 = 9. 2. Add the numerator: 9 + 1 = 10. 3. Keep the denominator: 10/3.",
        tell="“Multiply, then add. Do not forget to add the numerator.”",
        ell="Students whisper each step: “Multiply, then add.”",
        tier2="Give the sketch: 3 bars in thirds and 1 more third.",
        watch="Writing 9/3 (forgot to add the 1). “9/3 is exactly 3. Where is the 1/3?”", stuck="Draw 3 bars in thirds and 1 more third."),
    _gd(point="★★ Pattern: 1 more seventh makes the numerator 1 more.", student="“Each time the numerator goes up by 1.”",
        steps="1. Look at the first two: 15/7, then 16/7. 2. What changes? 1 more seventh. 3. So 2 3/7 = 17/7 and 2 4/7 = 18/7.",
        tell="“Look for what changes each time. What stays the same?”",
        ell="Pre-teach “pattern” = it changes the same way each time. Frame: “Each time it goes up by ___.”",
        tier2="Check one with × +: 2 × 7 + 3 = 17. Then use the pattern for the next.",
        watch="Recalculating each one from scratch. Praise it, then ask: “What changes each time?”"),
    _gd(point="★★ Count in fifths: 4 whole pizzas are 20 fifths, plus 3 = 23 fifths.",
        steps="1. Each pizza is 5 fifths. 2. Count the full pizzas in 5s: 5, 10, 15, 20. 3. Add the 3 slices: 23. 4. Write 23 fifths.",
        tell="“Count the full pizzas in 5s. Then add the slices left.”",
        ell="Teach “fifths” = parts when one whole is cut into 5. Frame: “There are 23 fifths.”",
        tier2="Tick each full pizza as you count in 5s on fingers.",
        watch="Counting every slice one by one. “Count each full pizza in 5s.”"),
    _gd(point="★★★ Whitney multiplied but forgot to add the numerator.", student="“I do not agree. 5 × 8 = 40, then add 3. It is 43/8.”",
        steps="1. Multiply: 5 × 8 = 40. 2. Add the numerator: 40 + 3 = 43. 3. Circle No. 4. Write: “Whitney forgot to add the 3.”",
        tell="“Check every step. Did Whitney multiply and add?”",
        ell="Frame: “I do not agree because ___.” Partners say it before writing.",
        tier2="Forced choice: “Is 40/8 exactly 5, or 5 and a bit?” Then show the 3/8.",
        watch="Agreeing because 5 × 8 = 40 is correct. “What about the 3/8?”",
        reveals="Whether students add the numerator. 40/8 is exactly 5. Skip if overloaded."),
    _gd(point="★★★ Forwards and backwards: 8/5, 23/5, then 17 (17 × 5 = 85, + 3 = 88).",
        steps="1. 1 3/5: 1 × 5 + 3 = 8. 2. 4 3/5: 4 × 5 + 3 = 23. 3. For 88/5, work backwards: 88 − 3 = 85. 4. 85 ÷ 5 = 17.",
        tell="“The last one goes backwards. Undo the add, then undo the multiply.”",
        ell="Teach “backwards” with a gesture: point back. Frame: “I take away 3, then divide by 5.”",
        tier2="Do the first two only. Try 17 by checking: 17 × 5 + 3.",
        watch="Writing 88 ÷ 5 straight away (17 r 3). “Take away the 3 first.”",
        stuck="For 88/5: take away the 3 (85), then 85 ÷ 5 = 17.",
        reveals="Reasons about × + both ways. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="2 1/4 = 9/4.", reveals="Exchanges wholes and adds the part.",
        ell="Point to “convert” (change). Students may use the frame: “Each whole is worth ___ quarters.”",
        tier2="Picture is on the page; let them count in 4s. No other help.",
        watch="Writing 3/4 or 9/8. Note it for tomorrow; no help during the exit."),
    _gd(point="5 × 6 + 1 = 31, so 31/6; the denominator does not change.", reveals="Uses × + and keeps the denominator. Students who write 30/6 forgot to add: re-teach with the picture tomorrow.",
        ell="Read the question aloud. Point to “denominator” (the bottom number) and “change”.",
        tier2="Times table square allowed. Read the yes or no question aloud.",
        watch="Writing 30/6 or 31/36. Note it: re-teach with the picture."),
]): p["guide"] = g
