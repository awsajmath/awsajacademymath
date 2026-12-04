"""G4 · Convert mixed numbers to improper fractions.
Sources: WRM Y5 Autumn Block 4 (Fractions A) Step 5 teaching slides, worksheet, TA pre-teach and TA worksheet,
true or false, answers, and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn as svg:
circles and bars cut into equal parts (each whole exchanged for its parts), stacked fractions and mixed numbers,
and a multiply-then-add frame, large and uncluttered for SPED/ELL."""
import svg
from lessons import BOX, SBOX, lines, choices, yes_no, _gd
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
    tools=["mixedfrac", "fractionbar", "numberline", "multchart"],
    grade="Grade 4",
    title="Convert mixed numbers to improper fractions",
    ican="I can change a mixed number into an improper fraction.",
    ccss="4.NF.B.3",
    wrm="WRM Year 5 · Autumn Block 4 · Step 5",
    prereq=[
        dict(q=f'How many sixths make one whole?{pies(6, 6, r=36)}<p class="frame">{SBOX} sixths</p>', a="6",
             slide="How many sixths make one whole?"),
        dict(q=f'5 wholes. Each whole is 6 parts. Find how many parts.<p class="frame">5 × 6 = {BOX}</p>', a="30", multistep=False,
             slide="5 wholes of 6 parts: 5 × 6 = ___"),
        dict(q=f'Circle the improper fraction.{choices(["7/2", "3 1/2"])}', a="7/2",
             slide="Which is the improper fraction: 7/2 or 3 1/2?"),
    ],
    intro=dict(
        vocab=[("mixed number", "a whole number and a fraction, like 2 1/5"),
               ("improper fraction", "the numerator is the same as or greater than the denominator, like 11/5"),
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
        dict(stars=1, prompt="Convert 2 3/4 to an improper fraction.", svg=col(pies(4, 11, r=44), convert(2, 3, 4, fs=44), gap=10),
             a="11/4"),
        dict(stars=1, prompt="Convert 2 3/8 to an improper fraction.", svg=col(pies(8, 19, r=44), convert(2, 3, 8, fs=44), gap=10),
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
        dict(wide=True, prompt="Convert 5 1/6. Multiply, then add.", svg=calc(5, 1, 6, fs=36),
             work="", a="5 × 6 = 30, 30 + 1 = 31, so 31/6. The denominator stays 6."),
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
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: multiply, divide, patterns, place value.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>One whole = denominator parts: 6 sixths make 1 whole.</li><li>Multiply whole × denominator: 5 × 6 = 30.</li><li>Improper fraction or mixed number: 7/2 is the improper fraction.</li></ul>
<div class="dnm"><b>Gate:</b> if “one whole = denominator parts” is not secure, stay here. Run the instructional assistant pre-teach: build 3 3/4 from cubes and count that each whole is 4 quarters. If 5 × 6 fails, skip count the denominator that many times.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>mixed number</b> = a whole number and a fraction</li><li><b>improper fraction</b> = numerator the same as or greater than the denominator</li><li><b>exchange</b> = swap one whole for its equal parts</li></ul>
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
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stem</h4><p>“Each whole is worth ___. All the wholes are worth ___. Adding the fraction, there are ___ altogether.”</p><h4>Support</h4><p>Fraction strips, cubes and a times table square on the tables.</p>""",
}
L["warm_guide"] = _gd(intro='In this warm-up we practice 4 skills from before.', steps=['Read each box aloud.', 'Students do box 1 and box 2.', 'Then box 3 and box 4.', 'Check the answers together.'], point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
                      tier2="Read the boxes aloud. Have a multiplication chart and counters.")
for p, g in zip(L["prereq"], [
    _gd(intro='In this problem we count the sixths in 1 whole.', steps=['Count the equal parts in the circle.', 'There are 6.', '6 sixths make 1 whole.'], tools=[{'k': 'fractionbar', 'den': 6, 'shaded': 6}], point="One whole = denominator parts: 6 sixths make 1 whole.", say="“How many sixths make one whole?”", ell="Point to “sixths” and “whole”. Frame: “6 sixths make 1 whole.” Chorus, then partners.", tier2="Build 1 whole from 6 sixth strips.", watch="Writing 1 (one circle). “How many parts are in one whole?”", stuck="Gate: if this fails, run the instructional assistant pre-teach (build 3 3/4 from cubes) before the main lesson."),
    _gd(intro='In this problem we find the parts in 5 wholes.', steps=['Each whole is 6 parts.', '5 wholes: 5 × 6.', '5 × 6 = 30.'], tools=[{'k': 'multchart', 'col': 6}, {'k': 'fractionbar', 'den': 6, 'shaded': 30}], point="Multiply the wholes by the denominator.", say="“5 wholes. Each whole is 6 parts. How many parts?”", ell="Point to “each”. Frame: “5 wholes of 6 parts is 30 parts.” Chorus it.", tier2="Skip count in 6s five times on fingers.", watch="Adding (5 + 6 = 11) instead of multiplying. “5 groups of 6. Count in 6s.”", stuck="Gate: if 5 × 6 fails, skip count the denominator before the × + problems."),
    _gd(intro='In this problem we find the improper fraction.', steps=['Check each one.', '7/2: the numerator is greater than the denominator.', 'Circle 7/2.'], tools=[{'k': 'mixedfrac', 'whole': 3, 'num': 1, 'den': 2}], point="Improper fraction vs mixed number.", say="“Which one has no whole number?”", ell="Match each card to a picture: 7/2 and 3 1/2 show the same amount. Chorus each word. Frame: “7/2 is the improper fraction. The top is bigger.”", tier2="Forced choice: “Is the numerator the same as or greater than the denominator?” Point to each.", watch="Circling 3 1/2 because it looks harder. “An improper fraction has no whole number. The top is bigger.”"),
]): p["guide"] = g
L["learn_guide"] = _gd(intro='In this lesson we will change a mixed number into an improper fraction.', point="Each whole is worth denominator parts. Multiply the wholes by the denominator, then add the numerator. The denominator stays the same.", ell="Pre-teach 3 words only: mixed number, improper fraction, exchange. Say each word, students repeat, point to the picture.", student="“Each whole is worth ___. All the wholes are worth ___. Adding the fraction, there are ___ altogether.” Rehearse: choral, partner, on your own.", tier2="Model before procedure: exchange each whole for its parts on circles or fraction strips before any × +. Keep the picture visible while students write.")
for p, g in zip(L["ido"], [
    _gd(intro='In this problem Sam cuts 3 cakes into halves.', steps=['Each cake is 2 halves.', 'Count the halves: 2, 4, 6.', '3 = 6/2.'], tools=[{'k': 'mixedfrac', 'num': 6, 'den': 2, 'shape': 'circle'}], point="Each whole = denominator parts: 3 = 6/2.", say="“How many halves is each cake worth? How many halves altogether?”", student="“Each whole is worth 2 halves. 3 wholes are worth 6 halves.”",
        ell="Point to each cake and count the halves aloud; students echo. Gesture: a chopping hand for “cut in half”.",
        tier2="Use paper circles: cut 3 in half live and count the pieces.",
        watch="Answering 3 (counting cakes, not halves). “Each cake is now 2 pieces. Count the pieces.”"),
    _gd(intro='In this problem we convert 2 1/3.', steps=['Each whole is 3 thirds.', '2 wholes are 6 thirds.', 'Add 1 third: 7 thirds.', 'Write 7/3.'], tools=[{'k': 'mixedfrac', 'whole': 2, 'num': 1, 'den': 3}], point="Exchange the wholes, then add the part: 2 1/3 = 7/3.", say="“How many thirds are the 2 wholes worth? Now add the fraction.”", student="“Adding the fraction, there are 7 thirds altogether.”",
        ell="Teach “exchange” = swap. Frame: “I swap 1 whole for 3 thirds.” Students echo.",
        tier2="Fraction circles: swap each whole circle for 3 third pieces, then count all the pieces.",
        watch="Writing 3/3 or 2/3 (the whole number on top, no exchange). “How many thirds is 1 whole?”"),
    _gd(intro='In this problem we convert 4 1/6. We multiply, then add.', steps=['4 × 6 = 24 sixths.', 'Add the numerator: 24 + 1 = 25.', 'The denominator stays 6.', 'Write 25/6.'], tools=[{'k': 'mixedfrac', 'whole': 4, 'num': 1, 'den': 6}, {'k': 'multchart', 'col': 6}], point="Multiply, then add: 4 × 6 + 1 = 25, so 25/6.", say="“Did you remember to add the numerator? Does the denominator change?”", student="“So 4 1/6 is 25/6 as an improper fraction.”",
        ell="Point to “multiply” then “add” and tap each step box. Students say: “Multiply, then add.”",
        tier2="Keep the picture of 4 whole bars and 1 sixth beside the calculation.", watch="Writing 24/6 (forgot to add the 1). “Did you add the numerator?”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro='In this problem we convert 3 5/8.', steps=['Each whole is 8 eighths.', '3 wholes: 8, 16, 24.', 'Add 5: 29.', 'Write 29/8.'], tools=[{'k': 'mixedfrac', 'whole': 3, 'num': 5, 'den': 8}], point="Repeated addition of wholes: 8/8 + 8/8 + 8/8 + 5/8 = 29/8.", say="“How many eighths is each whole worth?”",
        ell="Partners count in 8s together, then say the stem: “Each whole is worth 8 eighths. All the wholes are worth 24 eighths. Altogether there are 29 eighths.”",
        tier2="Count in 8s on a times table square: 8, 16, 24, then 5 more on fingers.",
        watch="Counting every part one by one. Group the wholes: “3 lots of 8.”"),
    _gd(intro='In this problem we convert 3 1/4 with bars.', steps=['Count the full bars in quarters: 4, 8, 12.', 'Add 1 quarter: 13.', 'Write 13/4.'], tools=[{'k': 'mixedfrac', 'whole': 3, 'num': 1, 'den': 4}, {'k': 'fractionbar', 'den': 4, 'shaded': 13}], point="Bars: 3 1/4 = 13/4.", say="“Does the denominator change?”",
        ell="Partner A says “4, 8, 12”, partner B says “and 1 more is 13”. Then together: “13 quarters.”",
        tier2="Cover the last bar, count the full bars in 4s, then uncover and add 1.",
        watch="Writing 13/16 (changing the denominator). “The parts are still quarters.”"),
    _gd(intro='In this problem we convert 2 4/5.', steps=['2 × 5 = 10.', '10 + 4 = 14.', 'Write 14/5.'], tools=[{'k': 'mixedfrac', 'whole': 2, 'num': 4, 'den': 5}], point="× then +: 2 × 5 + 4 = 14, so 14/5.", say="“What do we multiply? What do we add?”",
        ell="Students say each step to a partner: “2 × 5 = 10. 10 + 4 = 14.”",
        tier2="Point to each number with a finger as you say it: wholes, denominator, numerator.",
        watch="Multiplying the numerator by the whole (2 × 4 = 8). “Multiply the wholes by the bottom number.”",
        stuck="Draw 2 bars in fifths and 4 more fifths, then count."),
    _gd(intro='In this problem we convert 10 5/6.', steps=['10 × 6 = 60.', '60 + 5 = 65.', 'Write 65/6.'], tools=[{'k': 'barmodel', 'mode': 'equal', 'groups': 10, 'each': 6, 'total': '?', 'unit': 'sixths', 'answer': 60}, {'k': 'multchart', 'col': 6}], point="Larger numbers: 10 × 6 + 5 = 65, so 65/6.", say="“10 wholes, each worth 6 sixths?”",
        ell="Frame: “10 wholes are worth 60 sixths. Add 5. There are 65 sixths.” Chorus.",
        tier2="Smaller step first: 2 5/6, then 10 5/6.",
        reveals="Uses × + confidently without a picture.", watch="Writing 60/6 (forgot to add the 5). “Did you add the numerator?”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro='In this problem we convert 2 3/4.', tools=[{'k': 'mixedfrac', 'whole': 2, 'num': 3, 'den': 4}], point="Count the wholes in quarters, then add: 11/4.",
        steps="1. Each circle is 4 quarters. 2. Count the full circles in 4s: 4, 8. 3. Add the 3 quarters: 11. 4. Write 11/4.",
        tell="“Count the full circles in 4s. Then add the parts left.”",
        ell="Frame: “Each whole is worth 4 quarters. Altogether there are 11 quarters.”",
        tier2="Count in 4s: 4, 8, then 3 more.", watch="Writing 3/4 or 11/8. “Count all the quarters. The bottom stays 4.”"),
    _gd(intro='In this problem we convert 2 3/8.', tools=[{'k': 'mixedfrac', 'whole': 2, 'num': 3, 'den': 8}], point="Eighths: 8, 16, then 3 more = 19/8.",
        steps="1. Each circle is 8 eighths. 2. Count the full circles in 8s: 8, 16. 3. Add 3: 19. 4. Write 19/8.",
        tell="“Look out: the bottom number stays 8.”",
        ell="Point to “eighths”. Frame: “2 wholes are worth 16 eighths. Add 3. 19 eighths.”",
        tier2="Count in 8s on the times table square, then 3 more on fingers.",
        watch="Writing 19/16 or 2/8. “The parts are still eighths.”"),
    _gd(intro='In this problem we shade 3 2/5. Then we convert.', tools=[{'k': 'mixedfrac', 'whole': 3, 'num': 2, 'den': 5}, {'k': 'fractionbar', 'den': 5, 'shaded': 17}], point="Shade 3 full bars and 2 fifths, then convert: 17/5.",
        steps="1. Shade 3 whole bars. 2. Shade 2 fifths in the next bar. 3. Count all the shaded fifths: 5, 10, 15, 16, 17. 4. Write 17/5.",
        tell="“Shade 3 whole bars first. Then shade 2 parts.”",
        ell="Pre-teach “shade” = color in. Frame: “I shaded 3 wholes and 2 fifths.”",
        tier2="Count each fifth as you shade.", watch="Shading 3 parts and 2 parts only (5/5). “3 is 3 whole bars.”"),
    _gd(intro='In this problem we convert 3 1/3.', tools=[{'k': 'mixedfrac', 'whole': 3, 'num': 1, 'den': 3}], point="★★ × then +: 3 × 3 + 1 = 10, so 10/3.",
        steps="1. Multiply the wholes by the denominator: 3 × 3 = 9. 2. Add the numerator: 9 + 1 = 10. 3. Keep the denominator: 10/3.",
        tell="“Multiply, then add. Do not forget to add the numerator.”",
        ell="Students whisper each step: “Multiply, then add.”",
        tier2="Give the sketch: 3 bars in thirds and 1 more third.",
        watch="Writing 9/3 (forgot to add the 1). “9/3 is exactly 3. Where is the 1/3?”", stuck="Draw 3 bars in thirds and 1 more third."),
    _gd(intro='In this problem we find the pattern in sevenths.', tools=[{'k': 'mixedfrac', 'whole': 2, 'num': 3, 'den': 7}, {'k': 'mixedfrac', 'whole': 2, 'num': 4, 'den': 7}], point="★★ Pattern: 1 more seventh makes the numerator 1 more.", student="“Each time the numerator goes up by 1.”",
        steps="1. Look at the first two: 15/7, then 16/7. 2. What changes? 1 more seventh. 3. So 2 3/7 = 17/7 and 2 4/7 = 18/7.",
        tell="“Look for what changes each time. What stays the same?”",
        ell="Pre-teach “pattern” = it changes the same way each time. Frame: “Each time it goes up by ___.”",
        tier2="Check one with × +: 2 × 7 + 3 = 17. Then use the pattern for the next.",
        watch="Recalculating each one from scratch. Praise it, then ask: “What changes each time?”"),
    _gd(intro='In this problem we count the fifths in the pizzas.', tools=[{'k': 'mixedfrac', 'whole': 4, 'num': 3, 'den': 5, 'shape': 'circle'}], point="★★ Count in fifths: 4 whole pizzas are 20 fifths, plus 3 = 23 fifths.",
        steps="1. Each pizza is 5 fifths. 2. Count the full pizzas in 5s: 5, 10, 15, 20. 3. Add the 3 slices: 23. 4. Write 23 fifths.",
        tell="“Count the full pizzas in 5s. Then add the slices left.”",
        ell="Teach “fifths” = parts when one whole is cut into 5. Frame: “There are 23 fifths.”",
        tier2="Tick each full pizza as you count in 5s on fingers.",
        watch="Counting every slice one by one. “Count each full pizza in 5s.”"),
    _gd(intro='In this problem we check Whitney. Whitney says 5 3/8 = 40/8.', tools=[{'k': 'mixedfrac', 'whole': 5, 'num': 3, 'den': 8}], point="★★★ Whitney multiplied but forgot to add the numerator.", student="“I do not agree. 5 × 8 = 40, then add 3. It is 43/8.”",
        steps="1. Multiply: 5 × 8 = 40. 2. Add the numerator: 40 + 3 = 43. 3. Circle No. 4. Write: “Whitney forgot to add the 3.”",
        tell="“Check every step. Did Whitney multiply and add?”",
        ell="Frame: “I do not agree because ___.” Partners say it before writing.",
        tier2="Forced choice: “Is 40/8 exactly 5, or 5 and a bit?” Then show the 3/8.",
        watch="Agreeing because 5 × 8 = 40 is correct. “What about the 3/8?”",
        reveals="Whether students add the numerator. 40/8 is exactly 5. Skip if overloaded."),
    _gd(intro='In this problem we convert both ways.', tools=[{'k': 'mixedfrac', 'whole': 1, 'num': 3, 'den': 5}, {'k': 'mixedfrac', 'whole': 4, 'num': 3, 'den': 5}, {'k': 'barmodel', 'mode': 'group', 'total': 85, 'each': 5, 'groups': '?', 'unit': 'fifths', 'answer': 17}], point="★★★ Forwards and backwards: 8/5, 23/5, then 17 (17 × 5 = 85, + 3 = 88).",
        steps="1. 1 3/5: 1 × 5 + 3 = 8. 2. 4 3/5: 4 × 5 + 3 = 23. 3. For 88/5, work backwards: 88 − 3 = 85. 4. 85 ÷ 5 = 17.",
        tell="“The last one goes backwards. Undo the add, then undo the multiply.”",
        ell="Teach “backwards” with a gesture: point back. Frame: “I take away 3, then divide by 5.”",
        tier2="Do the first two only. Try 17 by checking: 17 × 5 + 3.",
        watch="Writing 88 ÷ 5 straight away (17 r 3). “Take away the 3 first.”",
        stuck="For 88/5: take away the 3 (85), then 85 ÷ 5 = 17.",
        reveals="Reasons about × + both ways. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro='In this problem we convert 2 1/4.', steps=['Each whole is 4 quarters.', '2 wholes: 8 quarters.', 'Add 1: 9 quarters.', 'Write 9/4.'], tools=[{'k': 'mixedfrac', 'whole': 2, 'num': 1, 'den': 4}], point="2 1/4 = 9/4.", reveals="Exchanges wholes and adds the part.",
        ell="Point to “convert” (change). Students may use the frame: “Each whole is worth ___ quarters.”",
        tier2="Picture is on the page; let them count in 4s. No other help.",
        watch="Writing 3/4 or 9/8. Note it for tomorrow; no help during the exit."),
    _gd(intro='In this problem we convert 5 1/6.', steps=['5 × 6 = 30.', '30 + 1 = 31.', 'The denominator stays 6: 31/6.'], tools=[{'k': 'mixedfrac', 'whole': 5, 'num': 1, 'den': 6}], point="5 × 6 + 1 = 31, so 31/6; the denominator does not change.", reveals="Uses × + and keeps the denominator. Students who write 30/6 forgot to add: re-teach with the picture tomorrow.",
        ell="Read the question aloud. Point to “denominator” (the bottom number) and “change”.",
        tier2="Times table square allowed. Read the yes or no question aloud.",
        watch="Writing 30/6 or 31/36. Note it: re-teach with the picture."),
]): p["guide"] = g

# ---------- Spaced warm-up: 4 large boxes, boxes 1-2 easier, 3-4 harder (Tim, 24 Nov).
L["warm4"] = [
    dict(q='<p class="big">9 × 8 =</p>', a="72", slide="9 × 8 = ___", strand="Multiply", when="fluency", calc=True),
    dict(q=f'Continue the pattern: 7, 11, 15.<p class="frame">{BOX}, {BOX}</p>', a="19, 23", slide="7, 11, 15, ___, ___", strand="Patterns", when="last month"),
    dict(q=f'25 students. 4 students sit at each table. How many tables are needed?<p class="frame">{BOX} tables</p>', a="7 tables",
         slide="25 students. 4 at each table. How many tables are needed?", strand="Divide", when="last week"),
    dict(q=f'Write 300,000 + 40,000 + 5,000 + 20 as one number.<p class="frame">{BOX}</p>', a="345,020",
         slide="300,000 + 40,000 + 5,000 + 20 = ___", strand="Place value", when="last term"),
]
L["student_intro"] = "In this lesson we will change a mixed number into an improper fraction."

# ---- 26 Nov additions (qw7): visual / concrete support card on every problem, warm-up guides, tools pre-loaded
L["warm4"][2] = dict(q=f'24 students. 4 students sit at each table. How many tables are needed?<p class="frame">{BOX} tables</p>', a="6 tables",
                     slide="24 students. 4 at each table. How many tables are needed?", strand="Divide", when="last week")
L["guide"]["Warm-up"] = L["guide"]["Warm-up"].replace("Rotate: multiply, divide, patterns, place value.", "Rotate: multiply, patterns, divide, place value.")
L["wedo"][2]["guide"] = L["wedo"][2]["guide"].replace("Multiply the wholes by the bottom number.", "Multiply the wholes by the denominator.")
L["prereq"][2]["guide"] = L["prereq"][2]["guide"].replace("The top is bigger.", "The numerator is greater.")

MF = lambda w, n, d, **k: {"k": "mixedfrac", "whole": w, "num": n, "den": d, **k}
FB = lambda d, s: {"k": "fractionbar", "den": d, "shaded": s}


def _sup(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _add_support(L, sup):
    for sec, lst in sup.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            p["guide"] = (p.get("guide") or "") + _gd(support=s)


def _mix(w, n, d, name):
    """Support card for converting w n/d: exchange each whole for d parts, then add n."""
    tot = w * d + n
    return _sup([f"Take {w} whole fraction strips and cut each one into {d} {name} (or use {d}-part strips).",
                 f"Lay out the {w} wholes and {n} more {name}.", f"Count all the {name}: {', '.join(str(d * i) for i in range(1, w + 1))}, then {n} more: {tot}.",
                 f"Write {tot}/{d}."],
                [f"Draw {w} bars, each cut into {d} equal parts. Draw 1 more bar with {n} parts shaded.",
                 f"Write {d} under each whole bar. {w} × {d} = {w * d}.", f"Add the {n}: {w * d} + {n} = {tot}. The parts are still {name}."],
                f"“Each whole is worth {d} {name}. {w} wholes are worth {w * d} {name}. Altogether there are {tot} {name}.”",
                [MF(w, n, d), FB(d, tot)])


_add_support(L, {
    "prereq": [
        _sup(["Give 6 sixth pieces from fraction circles.", "Put them together to make 1 whole circle.", "Count the pieces: 6."],
             ["Draw a circle cut into 6 equal parts.", "Number the parts 1 to 6.", "6 sixths fill 1 whole."],
             "“The denominator tells how many parts make 1 whole. 6 sixths make 1 whole.”", [FB(6, 6)]),
        _sup(["Make 5 groups of 6 cubes. Each group is 1 whole.", "Count the cubes in 6s: 6, 12, 18, 24, 30."],
             ["Draw 5 bars, each cut into 6 parts.", "Write 6 under each bar. Skip count: 30."],
             "“5 wholes, 6 parts in each whole: 5 groups of 6 is 30.”", [{"k": "array", "rows": 5, "cols": 6, "showTotal": True}, {"k": "multchart", "hit": [5, 6]}]),
        _sup(["Build 7 halves with half pieces.", "Join 2 halves to make each whole: 3 wholes and 1 half.", "7/2 and 3 1/2 are the same amount; 7/2 has no whole number."],
             ["Draw 4 circles cut in half. Shade 7 halves.", "Label it 7/2. Under it write 3 1/2."],
             "“An improper fraction has a numerator the same as or greater than the denominator: 7 is greater than 2.”", [{"k": "mixedfrac", "num": 7, "den": 2}]),
    ],
    "ido": [
        _sup(["Cut 3 paper circles in half.", "Count the halves: 2, 4, 6.", "3 wholes = 6 halves."],
             ["Draw 3 circles. Draw a line down each one.", "Number the halves 1 to 6.", "Write 3 = 6/2."],
             "“Each cake is 2 halves. 3 cakes are 6 halves.”", [{"k": "mixedfrac", "num": 6, "den": 2, "shape": "circle"}, FB(2, 6)]),
        _mix(2, 1, 3, "thirds"),
        _mix(4, 1, 6, "sixths"),
    ],
    "wedo": [
        _mix(3, 5, 8, "eighths"),
        _mix(3, 1, 4, "quarters"),
        _mix(2, 4, 5, "fifths"),
        _sup(["Make 1 whole from 6 sixth pieces: 6 sixths.", "10 wholes: count in 6s to 60 (or 10 × 6 = 60).", "Add 5 more sixths: 65."],
             ["Draw a bar of 10 equal boxes, each box 1 whole. Write 6 in each box.", "10 × 6 = 60. Draw 5 sixths after it.", "60 + 5 = 65: 65/6."],
             "“Each whole is worth 6 sixths. 10 wholes are worth 60 sixths. Add 5: 65 sixths.”",
             [MF(2, 5, 6), {"k": "barmodel", "mode": "equal", "groups": 10, "each": 6, "total": "?", "unit": "sixths", "answer": 60}]),
    ],
    "youdo": [
        _mix(2, 3, 4, "quarters"),
        _mix(2, 3, 8, "eighths"),
        _mix(3, 2, 5, "fifths"),
        _mix(3, 1, 3, "thirds"),
        _sup(["Build 2 1/7 with seventh strips: 2 wholes (14 sevenths) and 1 more: 15.", "Add 1 more seventh: 2 2/7 = 16/7.", "Add 1 more each time: 17/7, then 18/7."],
             ["Draw 2 bars in sevenths and 1 more seventh. Write 15.", "Shade 1 more seventh each row: 16, 17, 18."],
             "“1 more seventh in the mixed number is 1 more seventh in the improper fraction.”", [MF(2, 3, 7), MF(2, 4, 7), FB(7, 17)]),
        _sup(["Put out 4 whole paper pizzas cut into fifths and 3 fifth slices.", "Count the slices in 5s: 5, 10, 15, 20. Then 21, 22, 23."],
             ["Draw 4 circles in fifths and 3 more fifths.", "Write 5 in each full circle. 4 × 5 = 20, + 3 = 23."],
             "“Each pizza is 5 fifths. 4 pizzas are 20 fifths. Add 3: 23 fifths.”", [MF(4, 3, 5, shape="circle"), FB(5, 23)]),
        _sup(["Build 5 wholes with eighth strips: 40 eighths.", "Now add the 3 eighths: 43 eighths.", "40/8 is only the 5 wholes."],
             ["Draw 5 bars in eighths and 1 bar with 3 eighths shaded.", "Count: 40, then 41, 42, 43."],
             "“Whitney counted the wholes. Did Whitney count the 3 eighths?”", [MF(5, 3, 8), FB(8, 43)]),
        _sup(["Build 1 3/5 with fifth strips: 5 + 3 = 8 fifths. Build 4 3/5: 20 + 3 = 23 fifths.", "For 88/5: take away the 3 fifths: 85 fifths.", "Group 85 fifths in 5s: 17 wholes."],
             ["Draw 1 bar and 3 fifths: 8/5.", "Bar model: 88 = ? groups of 5 and 3 more. 88 − 3 = 85. 85 ÷ 5 = 17."],
             "“To go back, take away the extra parts first. Then find how many wholes.”",
             [MF(1, 3, 5), MF(4, 3, 5), {"k": "barmodel", "mode": "group", "total": 85, "each": 5, "groups": "?", "answer": 17}]),
    ],
    "exit": [
        _mix(2, 1, 4, "quarters"),
        _mix(5, 1, 6, "sixths"),
    ],
})

L["warm4_guides"] = [
    _gd(intro="In this box we multiply 9 × 8.", steps=["Find 10 × 8 = 80.", "Take away 1 group of 8.", "80 − 8 = 72."],
        point="9 × 8 is 9 groups of 8. 10 groups of 8 is 80, and 1 group less is 72.", ell="Frame: “9 groups of 8 is 72.”",
        tier2="Multiplication chart: column 8, down to row 9.", watch="Writing 63 or 81. Response: “9 groups of 8. Use 10 groups, then take 1 away.”",
        tools=[{"k": "multchart", "col": 8, "hit": [9, 8]}],
        support=_sup(["Make 9 rows of 8 counters (or 10 rows, then take 1 row away).", "Count: 80 − 8 = 72."], ["Draw a 9 by 8 array.", "Split it: 5 rows (40) and 4 rows (32). 40 + 32 = 72."],
                     "“9 eights is 1 eight less than 10 eights.”", [{"k": "array", "rows": 9, "cols": 8, "split": 5, "showTotal": True}])),
    _gd(intro="In this box we continue the pattern 7, 11, 15.", steps=["Find the step: 11 − 7 = 4.", "15 + 4 = 19.", "19 + 4 = 23."],
        point="The numbers go up by the same step each time, so we add 4 again.", ell="Frame: “The pattern goes up by 4.”",
        tier2="Count on 4 on a number line from 15.", watch="Writing 16, 17 (adding 1). Response: “What is the step from 7 to 11?”",
        tools=[{"k": "numberline", "from": 5, "to": 25, "step": 1, "labels": "all", "marks": [7, 11, 15], "jumps": [[7, 11, "+4"], [11, 15, "+4"], [15, 19, "+4"], [19, 23, "+4"]]}],
        support=_sup(["Build 7, 11, 15 as cube towers.", "Each tower is 4 more. Add 4 cubes: 19. Add 4 more: 23."], ["Number line 5 to 25. Jump +4 from 7 to 11 to 15.", "Keep jumping: 19, 23."],
                     "“Find the step. Then keep adding it.”", [{"k": "numberline", "from": 5, "to": 25, "step": 1, "labels": "all", "marks": [7, 11, 15], "jumps": [[15, 19, "+4"], [19, 23, "+4"]]}])),
    _gd(intro="In this box 24 students sit 4 at each table.", steps=["Make groups of 4.", "24 ÷ 4 = 6.", "Write 6 tables."],
        point="Dividing finds how many groups of 4 are in 24: 6 groups, so 6 tables.", ell="Frame: “24 students in groups of 4 is 6 tables.”",
        tier2="Count in 4s on fingers to 24.", watch="Writing 20 or 28 (adding or subtracting 4). Response: “How many groups of 4?”",
        tools=[{"k": "equalgroups", "groups": 6, "each": 4, "total": 24, "item": "students"}],
        support=_sup(["Take 24 counters. Put 4 on each paper table.", "Count the tables: 6."], ["Draw tables with 4 dots each until you have 24 dots.", "Count the tables: 6."],
                     "“How many groups of 4 make 24?”", [{"k": "barmodel", "mode": "group", "total": 24, "each": 4, "groups": "?", "unit": "students", "answer": 6}])),
    _gd(intro="In this box we write 300,000 + 40,000 + 5,000 + 20 as one number.", steps=["Write 3 hundred thousands, 4 ten thousands, 5 thousands.", "0 hundreds, 2 tens, 0 ones.", "Write 345,020."],
        point="Each part goes in its own column. An empty column needs a 0 to hold the place.", ell="Frame: “The number is 345,020.”",
        tier2="Write each part in a place value chart first.", watch="Writing 34,520 (no 0 for the hundreds). Response: “How many hundreds? Write 0.”",
        tools=[{"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": "345,020"}],
        support=_sup(["Put place value counters on a chart: 3 in HTh, 4 in TTh, 5 in Th, 2 in T.", "Write a digit under each column; 0 where there are no counters."],
                     ["Draw the chart HTh TTh Th H T O.", "Write 3, 4, 5, 0, 2, 0."], "“0 hundreds: the 0 holds the place.”",
                     [{"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": "345,020"}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g


# ---- best tools (BESTTOOLS.md, Tim 27 Nov): 2-3 ranked tools per problem, pre-loaded; support card concrete/visual tools ----
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "col": 8, "hit": [9, 8]}, {"k": "array", "rows": 9, "cols": 8, "split": 5, "showTotal": True}, {"k": "countingstick", "step": 8}],
        [{"k": "numberline", "from": 5, "to": 25, "step": 1, "labels": "all", "marks": [7, 11, 15], "jumps": [[7, 11, "+4"], [11, 15, "+4"], [15, 19, "+4"], [19, 23, "+4"]]}, {"k": "hundred", "end": 100, "shade": [7, 11, 15, 19, 23], "window": [1, 30]}, {"k": "ruletable", "rule": "+ 4", "inputs": [7, 11, 15, 19], "outputs": [11, 15, 19, 23]}],
        [{"k": "equalgroups", "groups": 6, "each": 4, "total": 24, "item": "students"}, {"k": "barmodel", "mode": "group", "total": 24, "each": 4, "groups": "?", "unit": "students", "answer": 6}, {"k": "sharemat", "total": 24, "groups": 6, "mode": "share", "answer": 4}],
        [{"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": "345,020"}, {"k": "arrowcards", "n": 345020, "split": True}, {"k": "numberline", "from": 300000, "to": 400000, "step": 10000, "labels": "ends", "marks": [345020]}],
    ],
    "prereq": [
        [{"k": "fractionbar", "den": 6, "shaded": 6}, {"k": "numberline", "from": 0, "to": 1, "den": 6, "labels": "ends", "marks": [{"at": "6/6"}]}, {"k": "fractionstrips", "dens": [1, 6], "shade": {"6": 6}}],
        [{"k": "numberline", "from": 0, "to": 5, "den": 6, "labels": "ends", "marks": [{"at": "30/6"}]}, {"k": "fractionbar", "den": 6, "shaded": 30}, {"k": "multchart", "col": 6}],
        [{"k": "mixedfrac", "whole": 3, "num": 1, "den": 2}, {"k": "numberline", "from": 0, "to": 4, "den": 2, "labels": "ends", "marks": [{"at": "7/2"}]}, {"k": "fractionbar", "den": 2, "shaded": 7, "bars": 4}],
    ],
    "ido": [
        [{"k": "mixedfrac", "num": 6, "den": 2, "shape": "circle"}, {"k": "numberline", "from": 0, "to": 3, "den": 2, "labels": "ends", "marks": [{"at": "6/2"}]}, {"k": "fractionbar", "den": 2, "shaded": 6}],
        [{"k": "mixedfrac", "whole": 2, "num": 1, "den": 3}, {"k": "numberline", "from": 0, "to": 3, "den": 3, "labels": "ends", "marks": [{"at": "7/3"}]}, {"k": "fractionbar", "den": 3, "shaded": 7}],
        [{"k": "mixedfrac", "whole": 4, "num": 1, "den": 6}, {"k": "numberline", "from": 0, "to": 5, "den": 6, "labels": "ends", "marks": [{"at": "25/6"}]}, {"k": "fractionbar", "den": 6, "shaded": 25}],
    ],
    "wedo": [
        [{"k": "mixedfrac", "whole": 3, "num": 5, "den": 8}, {"k": "numberline", "from": 0, "to": 4, "den": 8, "labels": "ends", "marks": [{"at": "29/8"}]}, {"k": "fractionbar", "den": 8, "shaded": 29}],
        [{"k": "mixedfrac", "whole": 3, "num": 1, "den": 4}, {"k": "numberline", "from": 0, "to": 4, "den": 4, "labels": "ends", "marks": [{"at": "13/4"}]}, {"k": "fractionbar", "den": 4, "shaded": 13}],
        [{"k": "mixedfrac", "whole": 2, "num": 4, "den": 5}, {"k": "numberline", "from": 0, "to": 3, "den": 5, "labels": "ends", "marks": [{"at": "14/5"}]}, {"k": "fractionbar", "den": 5, "shaded": 14}],
        [{"k": "barmodel", "mode": "equal", "groups": 10, "each": 6, "total": "?", "unit": "sixths", "answer": 60}, {"k": "numberline", "from": 0, "to": 3, "den": 6, "labels": "ends", "marks": [{"at": "17/6"}]}, {"k": "fractionbar", "den": 6, "shaded": 17, "bars": 3}],
    ],
    "youdo": [
        [{"k": "mixedfrac", "whole": 2, "num": 3, "den": 4}, {"k": "numberline", "from": 0, "to": 3, "den": 4, "labels": "ends", "marks": [{"at": "11/4"}]}, {"k": "fractionbar", "den": 4, "shaded": 11}],
        [{"k": "mixedfrac", "whole": 2, "num": 3, "den": 8}, {"k": "numberline", "from": 0, "to": 3, "den": 8, "labels": "ends", "marks": [{"at": "19/8"}]}, {"k": "fractionbar", "den": 8, "shaded": 19}],
        [{"k": "mixedfrac", "whole": 3, "num": 2, "den": 5}, {"k": "numberline", "from": 0, "to": 4, "den": 5, "labels": "ends", "marks": [{"at": "17/5"}]}, {"k": "fractionbar", "den": 5, "shaded": 17}],
        [{"k": "mixedfrac", "whole": 3, "num": 1, "den": 3}, {"k": "numberline", "from": 0, "to": 4, "den": 3, "labels": "ends", "marks": [{"at": "10/3"}]}, {"k": "fractionbar", "den": 3, "shaded": 10}],
        [{"k": "mixedfrac", "whole": 2, "num": 3, "den": 7}, {"k": "numberline", "from": 0, "to": 3, "den": 7, "labels": "ends", "marks": [{"at": "17/7"}]}, {"k": "fractionbar", "den": 7, "shaded": 17}],
        [{"k": "mixedfrac", "whole": 4, "num": 3, "den": 5, "shape": "circle"}, {"k": "numberline", "from": 0, "to": 5, "den": 5, "labels": "ends", "marks": [{"at": "23/5"}]}, {"k": "fractionbar", "den": 5, "shaded": 23}],
        [{"k": "mixedfrac", "whole": 5, "num": 3, "den": 8}, {"k": "numberline", "from": 0, "to": 6, "den": 8, "labels": "ends", "marks": [{"at": "43/8"}]}, {"k": "fractionbar", "den": 8, "shaded": 43}],
        [{"k": "mixedfrac", "whole": 1, "num": 3, "den": 5}, {"k": "numberline", "from": 0, "to": 2, "den": 5, "labels": "ends", "marks": [{"at": "8/5"}]}, {"k": "fractionbar", "den": 5, "shaded": 8, "bars": 2}],
    ],
    "exit": [
        [{"k": "mixedfrac", "whole": 2, "num": 1, "den": 4}, {"k": "numberline", "from": 0, "to": 3, "den": 4, "labels": "ends", "marks": [{"at": "9/4"}]}, {"k": "fractionbar", "den": 4, "shaded": 9}],
        [{"k": "mixedfrac", "whole": 5, "num": 1, "den": 6}, {"k": "numberline", "from": 0, "to": 6, "den": 6, "labels": "ends", "marks": [{"at": "31/6"}]}, {"k": "fractionbar", "den": 6, "shaded": 31}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "array", "rows": 9, "cols": 8, "split": 5, "showTotal": True}, {"k": "array", "rows": 9, "cols": 8, "split": 5, "showTotal": True}),
        ({"k": "numberline", "from": 5, "to": 25, "step": 1, "labels": "all", "marks": [7, 11, 15], "jumps": [[15, 19, "+4"], [19, 23, "+4"]]}, {"k": "numberline", "from": 5, "to": 25, "step": 1, "labels": "all", "marks": [7, 11, 15], "jumps": [[15, 19, "+4"], [19, 23, "+4"]]}),
        ({"k": "equalgroups", "groups": 6, "each": 4, "total": 24, "item": "students"}, {"k": "array", "rows": 6, "cols": 4, "showTotal": True}),
        ({"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": "345,020"}, {"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": "345,020"}),
    ],
    "prereq": [
        ({"k": "fractionbar", "den": 6, "shaded": 6}, [{"k": "fractionstrips", "dens": [1, 6], "shade": {"6": 6}}, {"k": "fractionbar", "den": 6, "shaded": 6}]),
        ({"k": "array", "rows": 5, "cols": 6, "showTotal": True}, {"k": "fractionbar", "den": 6, "shaded": 30}),
        ({"k": "mixedfrac", "num": 7, "den": 2}, {"k": "mixedfrac", "whole": 3, "num": 1, "den": 2}),
    ],
    "ido": [
        ({"k": "mixedfrac", "num": 6, "den": 2, "shape": "circle"}, {"k": "numberline", "from": 0, "to": 3, "den": 2, "labels": "ends", "marks": [{"at": "6/2"}]}),
        ([{"k": "fractionstrips", "dens": [1, 3], "shade": {"3": 3}}, {"k": "fractionbar", "den": 3, "shaded": 7}], {"k": "fractionbar", "den": 3, "shaded": 7}),
        ([{"k": "fractionstrips", "dens": [1, 6], "shade": {"6": 6}}, {"k": "fractionbar", "den": 6, "shaded": 25}], {"k": "fractionbar", "den": 6, "shaded": 25}),
    ],
    "wedo": [
        ([{"k": "fractionstrips", "dens": [1, 8], "shade": {"8": 8}}, {"k": "fractionbar", "den": 8, "shaded": 29}], {"k": "fractionbar", "den": 8, "shaded": 29}),
        ([{"k": "fractionstrips", "dens": [1, 4], "shade": {"4": 4}}, {"k": "fractionbar", "den": 4, "shaded": 13}], {"k": "fractionbar", "den": 4, "shaded": 13}),
        ([{"k": "fractionstrips", "dens": [1, 5], "shade": {"5": 5}}, {"k": "fractionbar", "den": 5, "shaded": 14}], {"k": "fractionbar", "den": 5, "shaded": 14}),
        ({"k": "mixedfrac", "whole": 2, "num": 5, "den": 6}, {"k": "fractionbar", "den": 6, "shaded": 17, "bars": 3}),
    ],
    "youdo": [
        ([{"k": "fractionstrips", "dens": [1, 4], "shade": {"4": 4}}, {"k": "fractionbar", "den": 4, "shaded": 11}], {"k": "fractionbar", "den": 4, "shaded": 11}),
        ([{"k": "fractionstrips", "dens": [1, 8], "shade": {"8": 8}}, {"k": "fractionbar", "den": 8, "shaded": 19}], {"k": "fractionbar", "den": 8, "shaded": 19}),
        ([{"k": "fractionstrips", "dens": [1, 5], "shade": {"5": 5}}, {"k": "fractionbar", "den": 5, "shaded": 17}], {"k": "fractionbar", "den": 5, "shaded": 17}),
        ([{"k": "fractionstrips", "dens": [1, 3], "shade": {"3": 3}}, {"k": "fractionbar", "den": 3, "shaded": 10}], {"k": "fractionbar", "den": 3, "shaded": 10}),
        ([{"k": "fractionstrips", "dens": [1, 7], "shade": {"7": 7}}, {"k": "fractionbar", "den": 7, "shaded": 17}], {"k": "fractionbar", "den": 7, "shaded": 17}),
        ({"k": "mixedfrac", "whole": 4, "num": 3, "den": 5, "shape": "circle"}, {"k": "fractionbar", "den": 5, "shaded": 23}),
        ([{"k": "fractionstrips", "dens": [1, 8], "shade": {"8": 8}}, {"k": "fractionbar", "den": 8, "shaded": 43}], {"k": "fractionbar", "den": 8, "shaded": 43}),
        ([{"k": "fractionstrips", "dens": [1, 5], "shade": {"5": 5}}, {"k": "fractionbar", "den": 5, "shaded": 8, "bars": 2}], {"k": "fractionbar", "den": 5, "shaded": 8, "bars": 2}),
    ],
    "exit": [
        ([{"k": "fractionstrips", "dens": [1, 4], "shade": {"4": 4}}, {"k": "fractionbar", "den": 4, "shaded": 9}], {"k": "fractionbar", "den": 4, "shaded": 9}),
        ([{"k": "fractionstrips", "dens": [1, 6], "shade": {"6": 6}}, {"k": "fractionbar", "den": 6, "shaded": 31}], {"k": "fractionbar", "den": 6, "shaded": 31}),
    ],
})
# ---- end best tools ----
