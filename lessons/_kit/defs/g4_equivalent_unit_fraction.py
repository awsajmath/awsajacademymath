"""G4 · Find fractions equivalent to a unit fraction.
Sources: WRM Y5 Autumn Block 4 (Fractions A) Step 1 teaching slides, worksheet, TA pre-teach, answers,
and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn as svg: pairs of bars of the same length
(the lower one split by dashed lines), fraction wall rows, number lines split into smaller steps, × arrows."""
import svg
from lessons import SBOX, lines, choices, yes_no, _gd
from defs.g4_recognise_equivalent_fractions import bar, bars, wall, arrows, cards
from defs._g4_fractions import eqm, says, row, col, split_bars, fline

L = dict(
    id="G4_Equivalent_to_a_unit_fraction", warm_h=30, check_h=50,
    tools=["grid", "numberline", "multchart", "counters"],
    grade="Grade 4",
    title="Find fractions equivalent to a unit fraction",
    ican="I can find fractions that are equivalent to a unit fraction.",
    ccss="4.NF.A.1",
    wrm="WRM Year 5 · Autumn Block 4 · Step 1",
    warm_domains=["Fractions", "Times", "Divide", "Add"],
    warm=[
        dict(low=dict(q=f'What fraction is shaded? {bar(3, 1, w=200, h=40, label="box")}', a="1/3", slide="What fraction is shaded?"),
             high=dict(q=f'What fraction is shaded? {bar(8, 3, w=220, h=40, label="box")}', a="3/8", slide="What fraction is shaded?")),
        dict(low=dict(q=f'<p class="big">4 × 3 = {SBOX}</p>', a="12", slide="4 × 3 = ___"),
             high=dict(q=f'<p class="big">6 × 8 = {SBOX}</p>', a="48", slide="6 × 8 = ___")),
        dict(low=dict(q=f'<p class="big">12 ÷ 3 = {SBOX}</p>', a="4", slide="12 ÷ 3 = ___"),
             high=dict(q=f'<p class="big">56 ÷ 7 = {SBOX}</p>', a="8", slide="56 ÷ 7 = ___")),
        dict(low=dict(q=f'<p class="big">47 + 36 = {SBOX}</p>', a="83", slide="47 + 36 = ___"),
             high=dict(q=f'<p class="big">365 + 478 = {SBOX}</p>', a="843", slide="365 + 478 = ___")),
    ],
    prereq=[
        dict(q=f'A unit fraction has 1 on top. Circle the unit fractions.{choices(["1/4", "3/4", "1/7", "2/5"])}', a="1/4 and 1/7",
             slide="Circle the unit fractions: 1/4, 3/4, 1/7, 2/5"),
        dict(q=f'What fraction is shaded?{bar(6, 1, w=200, h=40, label="box")}', a="1/6", slide="What fraction is shaded?"),
        dict(q=f'Is 1/2 the same amount as 2/4?{bars([(2, 1), (4, 2)])}{choices(["Yes", "No"])}', a="Yes", slide="Is 1/2 the same amount as 2/4?"),
    ],
    intro=dict(
        vocab=[("unit fraction", "1 on top, like 1/2, 1/3, 1/4"), ("equivalent", "the same amount, different numbers"),
               ("numerator / denominator", "the top number / the bottom number")],
        svg=col(wall([(2, 1), (4, 2), (8, 4)], w=440, h=42, whole=False), eqm([(1, 2), "=", (2, 4), "=", (4, 8)], fs=38), gap=8),
        rule="Split every part into the same number of smaller parts. Multiply the numerator and the denominator by the same number.",
        stem="It is the same amount, just more equal parts. ___ is equivalent to ___.",
    ),
    ido=[
        dict(wide=True, prompt="Split each quarter into 2 equal parts. Find a fraction equivalent to 1/4.",
             svg=row(split_bars(4, 1, 2, w=380), eqm([(1, 4), "=", (None, 8)], fs=44), gap=40),
             work="", a="1/4 = 2/8",
             notes="DO: Point to the top bar: '1 quarter is shaded.' Trace the dashed lines: 'I split every quarter into 2. Now there are 8 parts.' Count the shaded parts: 2. SAY: 'It is the same amount, just more equal parts. 1/4 is equivalent to 2/8.'"),
        dict(prompt="Split each third into 2. Find a fraction equivalent to 1/3.", svg=col(fline(3, split=2, w=420), eqm([(1, 3), "=", (None, 6)], fs=40), gap=6),
             a="1/3 = 2/6",
             notes="THINK ALOUD: 'The line is in thirds. The blue dashes split each third into 2, so now it is in sixths.' Count the jumps to 1/3: 1, 2 sixths. 'Same point on the line, so 1/3 = 2/6.'"),
        dict(prompt="Multiply the numerator and the denominator by 3.", svg=arrows((1, 4), (None, 12), ("×", 3), ("×", 3), ask=False),
             a="1/4 = 3/12",
             notes="SAY: 'The denominator 4 became 12. 4 × 3 = 12. Whatever I do to the bottom, I do to the top.' 1 × 3 = 3. Write 3/12. 'We multiply, we never add.'"),
    ],
    wedo=[
        dict(prompt="Use the bars. Find a fraction equivalent to 1/6.", svg=col(split_bars(6, 1, 2, w=360), eqm([(1, 6), "=", (None, 12)], fs=40), gap=8),
             a="1/6 = 2/12",
             notes="ASK: 'How many parts now?' (12). 'How many are shaded?' (2). Choral: 'It is the same amount, just more equal parts.'"),
        dict(prompt="Shade the bottom bar. Find a fraction equivalent to 1/3.", svg=col(split_bars(3, 1, 3, w=360, shade_bottom=False), eqm([(1, 3), "=", (None, None)], fs=40), gap=8),
             a="Shade the first third (3 small parts): 1/3 = 3/9",
             notes="ASK: 'How much of the bottom bar matches the shaded third?' Partners shade 3 small parts and count all 9. 1/3 = 3/9."),
        dict(prompt="Multiply. Complete the equivalent fraction.", svg=arrows((1, 5), (None, 20), ("×", None), ("×", None), ask=False),
             a="× 4 and × 4: 1/5 = 4/20",
             notes="ASK: '5 × what = 20?' (4). 'So the top is × 4 too.' 1 × 4 = 4. Partner A finds the bottom arrow, partner B the top arrow."),
        dict(prompt="The denominator is 5 times the numerator. Complete.", svg=arrows((1, 5), (5, None), ("×", None), ("×", None), ask=False),
             a="× 5: 1/5 = 5/25",
             notes="ASK: '1 × what = 5?' (× 5). 'So 5 × 5 = 25.' Eva's way: 'In 1/5 the bottom is 5 times the top. So in 5/25 the bottom is 5 times 5.'"),
    ],
    youdo=[
        dict(stars=1, prompt="Use the bars. Complete 1/4 = ?/12.", svg=col(split_bars(4, 1, 3, w=360), eqm([(1, 4), "=", (None, 12)], fs=40), gap=8),
             a="1/4 = 3/12"),
        dict(stars=1, prompt="Use the bars. Complete 1/5 = ?/10.", svg=col(split_bars(5, 1, 2, w=360), eqm([(1, 5), "=", (None, 10)], fs=40), gap=8),
             a="1/5 = 2/10"),
        dict(stars=1, prompt="Use the number line. Complete 1/2 = ?/8.", svg=col(fline(2, split=4, w=420), eqm([(1, 2), "=", (None, 8)], fs=40), gap=6),
             a="1/2 = 4/8"),
        dict(stars=2, prompt="Write the missing numbers.", svg=arrows((1, 7), (None, 28), ("×", None), ("×", None), ask=False),
             a="× 4: 1/7 = 4/28"),
        dict(stars=2, prompt="Complete the equivalent fractions.",
             svg=col(eqm([(1, 4), "=", (6, None)], fs=40), eqm([(1, 9), "=", (None, 27)], fs=40), gap=14).replace("<svg ", '<svg data-write="1" ', 1),
             a="1/4 = 6/24 and 1/9 = 3/27"),
        dict(stars=2, prompt="Write three fractions equivalent to 1/3.", svg=eqm([(1, 3), "=", (None, None), "=", (None, None), "=", (None, None)], fs=36),
             a="For example 2/6, 3/9, 4/12"),
        dict(stars=3, prompt="Tiny is wrong. What mistake did Tiny make?", svg=says("Tiny", [(1, 6), "=", (3, 8)], w=240, fs=28),
             work=lines(2), a="Tiny added 2 to the top and the bottom. We must multiply: 1/6 = 3/18 (both × 3)."),
        dict(stars=3, prompt="Circle the fractions equivalent to 1/8.", svg=cards([(2, 16), (3, 10), (5, 40), (4, 12), (10, 80)]),
             a="2/16, 5/40, 10/80"),
    ],
    exit=[
        dict(wide=True, prompt="Complete. Show the × arrows.", svg=arrows((1, 4), (None, 12), ("×", None), ("×", None), ask=False),
             work="", a="× 3: 1/4 = 3/12"),
        dict(wide=True, prompt="Use the bars. Write a fraction equivalent to 1/3.", svg=col(split_bars(3, 1, 2, w=340), eqm([(1, 3), "=", (None, None)], fs=38), gap=8),
             work="", a="1/3 = 2/6 (also 3/9, 4/12 ...)"),
    ],
)

# ---------- Guide D (Y5 Aut B4 Step 1), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y5 · Autumn · Block 4 · Step 1 · Find fractions equivalent to a unit fraction"
L["guide_url"] = "https://drive.google.com/file/d/1VqNd8oGaFJNofrJZfIpl1bTrlu2ResGW/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>Splitting every part of a unit fraction into more equal parts gives an equivalent fraction, and this equals multiplying the numerator and denominator by the same number: “It is the same amount, just more equal parts.”</p>
<div class="dnm"><b>Do not miss:</b> multiply, never add. Tiny's 1/6 = 3/8 adds 2 to both; the real answer is 3/18.</div>
<h4>Key model</h4><p>A fraction strip or bar split again, then a number line, then the × arrows.</p>
<h4>Avoid</h4><p>Do not jump to the × rule before the strip shows the split. Do not use a different multiplier top and bottom.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>Students do one side: ★ Try this or ★★ Challenge. 4 minutes. Rotate: fractions, times, divide, add.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>A unit fraction has 1 as its numerator.</li><li>Read a fraction from a bar: 1/6.</li><li>1/2 and 2/4 are the same amount.</li></ul>
<div class="dnm"><b>Gate:</b> if “equal parts” and “unit fraction” are not secure, stay concrete. Run the TA pre-teach: shade 1/2, fold again, count the parts.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>unit fraction</b> = 1 on top</li><li><b>equivalent</b> = the same amount, different numbers</li><li><b>numerator / denominator</b> = top / bottom number</li></ul>
<h4>Teacher words</h4><ul><li>“Is it still the same amount? How many parts now?”</li><li>“Split each part into ___ more equal parts.”</li><li>“Multiply the numerator and the denominator by the same number.”</li><li>“Do we multiply or add? Show me on the strip.”</li></ul>
<h4>Routine</h4><p>Read it, split the strip, count the parts, say the stem, write it, then check with × arrows.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Split each quarter into 2: 1/4 = 2/8.</li><li>Split the number line: 1/3 = 2/6.</li><li>Link to ×: 1/4 = 3/12, both × 3.</li></ol>
<h4>Watch for</h4><ul><li><b>Counts all the parts as the numerator:</b> “Count only the shaded parts.”</li><li><b>Adds the same number:</b> “Show 1/6 on a strip. Is 3/8 the same amount?”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A finds the bottom arrow, partner B finds the top arrow. Together: “Same number? Equivalent!”</p>
<h4>Watch for</h4><ul><li><b>Different multiplier top and bottom:</b> “Same number top and bottom.”</li><li><b>Miscounts the parts on the strip:</b> count together, label each part.</li></ul>
<h4>If stuck</h4><p>Forced choice: “Multiply or add?” Check on the strip, then explain.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Fraction strips and a times table square on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: strip split and the × same number method. Leave the ★★★ problems until the strips are secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>1/4 = 3/12 with × 3 arrows. Shows: multiplies both parts by the same number.</li><li>A fraction equivalent to 1/3 from the bars: 2/6. Shows: reads equivalence from a model.</li></ul>
<h4>Show call</h4><p>Show Tiny's 1/6 = 3/8: “What mistake did Tiny make?” (Added 2 to both instead of multiplying.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (one side) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stem</h4><p>“It is the same amount, just more equal parts. ___ is equivalent to ___.”</p><h4>Support</h4><p>Fraction strips, a fraction wall and a times table square.</p>""",
}
L["warm_guide"] = _gd(point="Warm-up is review, not new learning. Students choose one side.",
                      tier2="Read the ★ questions aloud. Allow a times table square.")
for p, g in zip(L["prereq"], [
    _gd(point="A unit fraction has 1 as its numerator.", say="“A unit fraction has 1 as its ___.”", ell="Point to the top number of each card and say “one” or “not one”."),
    _gd(point="Read a fraction: shaded parts over all equal parts.", say="“How many equal parts? How many shaded?”", watch="Writing 1/5 (counting unshaded parts).",
        stuck="Gate: if this fails, run the TA pre-teach (shade 1/2, fold again) first."),
    _gd(point="1/2 and 2/4 cover the same length.", say="“Line them up. Same amount?”", tier2="Fold a paper strip in half, then in half again."),
]): p["guide"] = g
L["learn_guide"] = _gd(point="Same amount, more equal parts: 1/2 = 2/4 = 4/8. Splitting each part into n parts is the same as × n top and bottom.",
                       ell="Pre-teach 3 words only: unit fraction, equivalent, numerator / denominator. Say each, students repeat, point to the wall.",
                       student="“It is the same amount, just more equal parts. 1/2 is equivalent to 2/4.” Rehearse: choral, partner, on your own.",
                       tier2="Model before procedure: fold real strips so the same length is split finer, before any arrows. Keep the strips visible.")
for p, g in zip(L["ido"], [
    _gd(point="Split each part into 2: 1/4 = 2/8.", say="“Is it still the same amount? How many parts now?”", student="“1/4 is equivalent to 2/8.”",
        ell="Trace each dashed line with a finger, then count the shaded parts aloud.", watch="Writing 1/8 (counting one small part)."),
    _gd(point="Split the number line: 1/3 = 2/6.", say="“Each third is split into 2. What are the new steps called?”", tier2="Jump along the line with a finger: 1 sixth, 2 sixths."),
    _gd(point="Multiply both by the same number: 1/4 = 3/12.", say="“Multiply the numerator and the denominator by the same number.”", student="“I multiply the top and bottom by 3.”",
        watch="Adding 8 to get 12 and then adding 8 to the 1."),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="Read the split bar: 1/6 = 2/12.", say="“How many parts now? How many shaded?”", ell="Partners count the shaded small parts together."),
    _gd(point="Shade to match: 1/3 = 3/9.", say="“How much of the bottom bar matches the shaded third?”", tier2="Lay a fraction strip on the picture.", watch="Shading only 1 small part."),
    _gd(point="Find the multiplier from the denominators: × 4, so 4/20.", say="“5 × what = 20?”", watch="Different multipliers: 1/5 = 5/20."),
    _gd(point="Use the relationship: the denominator is 5 times the numerator, so 5/25.", say="“1 × what = 5? So 5 × 5 = ?”", reveals="Can use × in either direction.", stuck="Times table square: find the 5 row."),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="Read the split bar: 1/4 = 3/12.", tier2="Count each small shaded part."),
    _gd(point="Read the split bar: 1/5 = 2/10.", watch="Writing 1/10."),
    _gd(point="Read the number line: 1/2 = 4/8.", tier2="Count the blue steps from 0 to 1/2."),
    _gd(point="★★ Find the multiplier: × 4, so 4/28.", watch="Writing 21/28 (adding 21)."),
    _gd(point="★★ Missing numerator or denominator: 6/24, 3/27.", stuck="“1 × what = 6? So 4 × 6 = ?”", watch="Writing 9/27 (using + 8)."),
    _gd(point="★★ Make your own family: × 2, × 3, × 4.", reveals="Can generate equivalents.", tier2="Use the fraction wall rows."),
    _gd(point="★★★ Tiny added 2 to both. Multiply: 1/6 = 3/18.", student="“Tiny added. We must multiply the top and bottom by the same number.”", reveals="Rejects the add error. Skip if overloaded."),
    _gd(point="★★★ Test each card: is the bottom 8 times the top?", watch="Circling 4/12 or 3/10.", reveals="Uses the relationship. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="1/4 = 3/12, both × 3.", reveals="Multiplies both parts by the same number."),
    _gd(point="From the bars: 1/3 = 2/6.", reveals="Reads equivalence from a model. Students who add need the strip pre-teach tomorrow."),
]): p["guide"] = g
