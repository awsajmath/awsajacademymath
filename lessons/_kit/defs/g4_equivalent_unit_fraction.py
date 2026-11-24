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
    warm_domains=["Place value", "Measure", "Shapes", "Subtract"],
    warm=[
        dict(low=dict(q=f'Write &lt;, &gt; or =.<p class="big">3,409 ◯ 3,490</p>', a="3,409 < 3,490", slide="Write <, > or =: 3,409 ○ 3,490"),
             high=dict(q=f'Write &lt;, &gt; or =.<p class="big">207,815 ◯ 270,158</p>', a="207,815 < 270,158", slide="Write <, > or =: 207,815 ○ 270,158")),
        dict(low=dict(q=f'A triangle has sides of 9 cm, 6 cm and 6 cm. Perimeter =<p class="big">{SBOX} cm</p>', a="21 cm", slide="A triangle has sides of 9 cm, 6 cm and 6 cm. Perimeter = ___ cm"),
             high=dict(q=f'A rectangle is 25 m by 12 m. Perimeter =<p class="big">{SBOX} m</p>', a="74 m", slide="A rectangle is 25 m by 12 m. Perimeter = ___ m")),
        dict(low=dict(q=f'I have 5 sides. What am I?{lines(1)}', a="a pentagon", slide="I have 5 sides. What am I?"),
             high=dict(q=f'I have 4 square corners. My sides are not all equal. What am I?{lines(1)}', a="a rectangle", slide="I have 4 square corners. My sides are not all equal. What am I?")),
        dict(low=dict(q=f'<p class="big">732 − 458 = {SBOX}</p>', a="274", slide="732 − 458 = ___"),
             high=dict(q=f'<p class="big">9,000 − 6,725 = {SBOX}</p>', a="2,275", slide="9,000 − 6,725 = ___")),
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
        dict(prompt="Multiply the numerator and the denominator by 3.", svg=arrows((1, 2), (None, 6), ("×", 3), ("×", 3), ask=False),
             a="1/2 = 3/6",
             notes="SAY: 'The denominator 2 became 6. 2 × 3 = 6. Whatever I do to the bottom, I do to the top.' 1 × 3 = 3. Write 3/6. 'We multiply, we never add.'"),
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
        dict(stars=1, prompt="Use the bars. Complete 1/4 = ?/16.", svg=col(split_bars(4, 1, 4, w=360), eqm([(1, 4), "=", (None, 16)], fs=40), gap=8),
             a="1/4 = 4/16"),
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
        dict(stars=3, prompt="Tiny is wrong. What mistake did Tiny make?", svg=says("Tiny", [(1, 5), "=", (3, 7)], w=240, fs=28),
             work=lines(2), a="Tiny added 2 to the top and the bottom. We must multiply: 1/5 = 3/15 (both × 3)."),
        dict(stars=3, prompt="Circle the fractions equivalent to 1/8.", svg=cards([(2, 16), (3, 10), (5, 40), (4, 12), (10, 80)]),
             a="2/16, 5/40, 10/80"),
    ],
    exit=[
        dict(wide=True, prompt="Complete. Show the × arrows.", svg=arrows((1, 4), (None, 12), ("×", None), ("×", None), ask=False),
             work="", a="× 3: 1/4 = 3/12"),
        dict(wide=True, prompt="Use the bars. Write a fraction equivalent to 1/3.", svg=col(split_bars(3, 1, 4, w=340), eqm([(1, 3), "=", (None, None)], fs=38), gap=8),
             work="", a="1/3 = 4/12 (accept any equivalent, such as 2/6 or 3/9)"),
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
    "Warm-up": """<h4>Warm-up</h4><p>Students do one side: ★ Try this or ★★ Challenge. 4 minutes. Rotate: place value, measure, shapes, subtract.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>A unit fraction has 1 as its numerator.</li><li>Read a fraction from a bar: 1/6.</li><li>1/2 and 2/4 are the same amount.</li></ul>
<div class="dnm"><b>Gate:</b> if “equal parts” and “unit fraction” are not secure, stay concrete. Run the TA pre-teach: shade 1/2, fold again, count the parts.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>unit fraction</b> = 1 on top</li><li><b>equivalent</b> = the same amount, different numbers</li><li><b>numerator / denominator</b> = top / bottom number</li></ul>
<h4>Teacher words</h4><ul><li>“Is it still the same amount? How many parts now?”</li><li>“Split each part into ___ more equal parts.”</li><li>“Multiply the numerator and the denominator by the same number.”</li><li>“Do we multiply or add? Show me on the strip.”</li></ul>
<h4>Routine</h4><p>Read it, split the strip, count the parts, say the stem, write it, then check with × arrows.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Split each quarter into 2: 1/4 = 2/8.</li><li>Split the number line: 1/3 = 2/6.</li><li>Link to ×: 1/2 = 3/6, both × 3.</li></ol>
<h4>Watch for</h4><ul><li><b>Counts all the parts as the numerator:</b> “Count only the shaded parts.”</li><li><b>Adds the same number:</b> “Show 1/6 on a strip. Is 3/8 the same amount?”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A finds the bottom arrow, partner B finds the top arrow. Together: “Same number? Equivalent!”</p>
<h4>Watch for</h4><ul><li><b>Different multiplier top and bottom:</b> “Same number top and bottom.”</li><li><b>Miscounts the parts on the strip:</b> count together, label each part.</li></ul>
<h4>If stuck</h4><p>Forced choice: “Multiply or add?” Check on the strip, then explain.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Fraction strips and a times table square on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: strip split and the × same number method. Leave the ★★★ problems until the strips are secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>1/4 = 3/12 with × 3 arrows. Shows: multiplies both parts by the same number.</li><li>A fraction equivalent to 1/3 from the bars: 4/12. Shows: reads equivalence from a model.</li></ul>
<h4>Show call</h4><p>Show Tiny's 1/6 = 3/8: “What mistake did Tiny make?” (Added 2 to both instead of multiplying.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (one side) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stem</h4><p>“It is the same amount, just more equal parts. ___ is equivalent to ___.”</p><h4>Support</h4><p>Fraction strips, a fraction wall and a times table square.</p>""",
}
L["warm_guide"] = _gd(point="Warm-up is review, not new learning. Students choose one side.",
                      tier2="Read the ★ questions aloud. Allow a place value chart.")
for p, g in zip(L["prereq"], [
    _gd(point="A unit fraction has 1 as its numerator.", say="“A unit fraction has 1 as its ___.”",
        ell="Point to the top number of each card and say “one” or “not one”. Frame: “1/4 is a unit fraction. It has 1 on top.”",
        tier2="Cover the bottom numbers so students look only at the top.",
        watch="Circling 3/4 because 4 is the same as in 1/4. “Look at the top. Is it 1?”"),
    _gd(point="Read a fraction: shaded parts over all equal parts.", say="“How many equal parts? How many shaded?”",
        ell="Point to “shaded” (colored). Frame: “1 out of 6 parts is shaded. It is 1/6.”",
        tier2="Touch and count every part once, then the shaded part.",
        watch="Writing 1/5 (counting unshaded parts). “Count all the parts.”",
        stuck="Gate: if this fails, run the TA pre-teach (shade 1/2, fold again) first."),
    _gd(point="1/2 and 2/4 cover the same length.", say="“Line them up. Same amount?”",
        ell="Gesture: two flat hands level for “the same”. Frame: “Yes, 1/2 is the same as 2/4.”",
        tier2="Fold a paper strip in half, then in half again.",
        watch="Saying No because the numbers are different. “Look at the length, not the numbers.”"),
]): p["guide"] = g
L["learn_guide"] = _gd(point="Same amount, more equal parts: 1/2 = 2/4 = 4/8. Splitting each part into n parts is the same as × n top and bottom.",
                       ell="Pre-teach 3 words only: unit fraction, equivalent, numerator / denominator. Say each, students repeat, point to the wall.",
                       student="“It is the same amount, just more equal parts. 1/2 is equivalent to 2/4.” Rehearse: choral, partner, on your own.",
                       tier2="Model before procedure: fold real strips so the same length is split finer, before any arrows. Keep the strips visible.")
for p, g in zip(L["ido"], [
    _gd(point="Split each part into 2: 1/4 = 2/8.", say="“Is it still the same amount? How many parts now?”", student="“1/4 is equivalent to 2/8.”",
        ell="Trace each dashed line with a finger, then count the shaded parts aloud. Students echo the stem.",
        tier2="Two paper strips: shade 1/4, fold each quarter in half, count the small parts.",
        watch="Writing 1/8 (counting one small part). “Count all the small shaded parts.”"),
    _gd(point="Split the number line: 1/3 = 2/6.", say="“Each third is split into 2. What are the new steps called?”",
        ell="Point to “sixths”. Frame: “1 third is 2 sixths.” Chorus.",
        tier2="Jump along the line with a finger: 1 sixth, 2 sixths.",
        watch="Counting the marks from 1, not the jumps from 0. “Start at 0. Count the jumps.”"),
    _gd(point="Multiply both by the same number: 1/2 = 3/6.", say="“Multiply the numerator and the denominator by the same number.”", student="“I multiply the top and bottom by 3.”",
        ell="Point up for numerator, down for denominator. Students say: “Top × 3, bottom × 3.”",
        tier2="Times table square: run a finger down the 3 column to 3 and 6.",
        watch="Adding 4 to get 6 and then adding 4 to the 1. “We multiply, we never add.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="Read the split bar: 1/6 = 2/12.", say="“How many parts now? How many shaded?”",
        ell="Partners count the shaded small parts together, then chorus: “It is the same amount, just more equal parts.”",
        tier2="Point and count every small part once: 12.",
        watch="Writing 2/6 (old denominator). “How many parts in the bar now?”"),
    _gd(point="Shade to match: 1/3 = 3/9.", say="“How much of the bottom bar matches the shaded third?”",
        ell="Teach “match” = the same length. Frame: “I shaded 3 ninths. It matches 1 third.”",
        tier2="Lay a fraction strip on the picture.", watch="Shading only 1 small part. “Shade up to the same line as the top bar.”"),
    _gd(point="Find the multiplier from the denominators: × 4, so 4/20.", say="“5 × what = 20?”",
        ell="Frame: “5 × 4 = 20, so 1 × 4 = 4.” Partner A says the bottom, partner B the top.",
        tier2="Times table square: find 20 in the 5 column.",
        watch="Different multipliers: 1/5 = 5/20. “Same number on both arrows.”"),
    _gd(point="Use the relationship: the denominator is 5 times the numerator, so 5/25.", say="“1 × what = 5? So 5 × 5 = ?”",
        ell="Teach “5 times” = 5 groups of. Frame: “The bottom is 5 times the top.”",
        tier2="Smaller step first: 1/5 = 2/? then 5/?.",
        watch="Writing 10 (adding 5 to 5). “The bottom is 5 times the top. 5 × 5?”",
        reveals="Can use × in either direction.", stuck="Times table square: find the 5 column."),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="Read the split bar: 1/4 = 4/16.",
        steps="1. Each quarter is split into 4. 2. Count all the small parts: 16. 3. Count the shaded small parts: 4. 4. Write 4/16.",
        tell="“Count the small parts under the shaded quarter.”",
        ell="Frame: “1/4 is equivalent to 4/16.” Say it to your partner.",
        tier2="Count each small shaded part.", watch="Writing 1/16. “How many small parts are shaded?”"),
    _gd(point="Read the split bar: 1/5 = 2/10.",
        steps="1. Each fifth is split into 2. 2. Count the shaded small parts: 2. 3. Write 2/10.",
        tell="“The bottom bar has 10 parts. How many match the shaded fifth?”",
        ell="Frame: “1/5 is equivalent to 2/10.”",
        tier2="Tap each shaded small part with a pencil.",
        watch="Writing 1/10. “Count every small shaded part.”"),
    _gd(point="Read the number line: 1/2 = 4/8.",
        steps="1. Each half is split into 4. 2. Start at 0 and count the small steps to 1/2: 4. 3. Write 4/8.",
        tell="“Start at 0. Count the jumps, not the marks.”",
        ell="Frame: “1 half is 4 eighths.”",
        tier2="Count the blue steps from 0 to 1/2.", watch="Counting marks and getting 5/8. “Count the jumps from 0.”"),
    _gd(point="★★ Find the multiplier: × 4, so 4/28.",
        steps="1. Look at the bottoms: 7 × ? = 28. It is 4. 2. Do the same to the top: 1 × 4 = 4. 3. Write × 4 on both arrows.",
        tell="“Use the numbers you know. 7 became 28. What did we times by?”",
        ell="Frame: “7 × 4 = 28, so 1 × 4 = 4.”",
        tier2="Times table square: find 28 in the 7 column.",
        watch="Writing 21/28 (adding 21). “Is it add or times?”"),
    _gd(point="★★ Missing numerator or denominator: 6/24, 3/27.",
        steps="1. 1/4 = 6/?: 1 × 6 = 6, so 4 × 6 = 24. 2. 1/9 = ?/27: 9 × 3 = 27, so 1 × 3 = 3.",
        tell="“Find the multiplier from the pair you know. Use it on the other one.”",
        ell="Frame: “1 × 6 = 6, so 4 × 6 = 24.”",
        tier2="Draw the arrows first and write the multiplier on them.",
        stuck="“1 × what = 6? So 4 × 6 = ?”", watch="Writing 9/27 (using + 8). “9 + 18 = 27. Is that times? 9 × 3 = 27, so 1 × 3.”"),
    _gd(point="★★ Make your own family: × 2, × 3, × 4.",
        steps="1. × 2 top and bottom: 2/6. 2. × 3: 3/9. 3. × 4: 4/12.",
        tell="“Pick a number. Times the top and the bottom by it.”",
        ell="Frame: “I multiplied by ___. 1/3 = ___.”",
        watch="Using different numbers (2/9). “Same number on top and bottom.”",
        reveals="Can generate equivalents.", tier2="Use the fraction wall rows."),
    _gd(point="★★★ Tiny added 2 to both. Multiply: 1/5 = 3/15.", student="“Tiny added. We must multiply the top and bottom by the same number.”",
        steps="1. What did Tiny do? 1 + 2 = 3, 5 + 2 = 7. 2. Say “Tiny added.” 3. Multiply instead: 1 × 3 = 3, 5 × 3 = 15. 4. Write the reason.",
        tell="“Look at how each number changed. Did Tiny add or times?”",
        ell="Frame: “Tiny ___ 2. We must ___.” Partners say it before writing.",
        tier2="Forced choice: “Did Tiny add or multiply?” Then write one sentence.",
        watch="Saying the bottom should be 10 or 15 without a reason. “What did Tiny do to each number?”",
        reveals="Rejects the add error. Skip if overloaded."),
    _gd(point="★★★ Test each card: is the bottom 8 times the top?",
        steps="1. For each card, times the top by 8. 2. Does it make the bottom? 3. Circle 2/16, 5/40, 10/80.",
        tell="“For 1/8 the bottom is 8 times the top. Check each card.”",
        ell="Frame: “2 × 8 = 16, so 2/16 is equivalent.”",
        tier2="Give two cards only (2/16 and 3/10) and use the times table square.",
        watch="Circling 4/12 or 3/10. “Check: 4 × 8 = 32, not 12. Is the bottom 8 times the top?”", reveals="Uses the relationship. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="1/4 = 3/12, both × 3.", reveals="Multiplies both parts by the same number.",
        ell="Read the instruction aloud. Point to “arrows” on the picture.",
        tier2="Times table square allowed. No other help: this is the check.",
        watch="Writing + 8 on the arrows or 9/12. Note it for tomorrow; no help during the exit."),
    _gd(point="From the bars: 1/3 = 4/12.", reveals="Reads equivalence from a model. Students who add need the strip pre-teach tomorrow.",
        ell="Point to “equivalent” on the word wall. Students may use: “1/3 is equivalent to ___.”",
        tier2="Read the instruction aloud. Let them count the small parts with a pencil.",
        watch="Writing 1/12. Note it: re-teach with the strips."),
]): p["guide"] = g

# ---------- Upgrade (year batch yb05, 24 Nov rules): 4 spaced warm-up boxes, student lines, fitted landscape boxes.
from lessons import BOX
from defs._yb05 import intros, fit_boxes, warm_guide
L["warm4"] = [
    dict(q='<p class="big">4 × 6 =</p>', a="24", slide="4 × 6 = ___", strand="Multiply", when="fluency", calc=True),
    dict(q=f'A box holds 6 eggs. How many eggs are in 5 boxes?<p class="frame">{BOX} eggs</p>', a="30",
         slide="A box holds 6 eggs. How many eggs are in 5 boxes?", strand="Multiply", when="last week", calc=False),
    dict(q=f'Circle the bigger fraction.{choices(["1/3", "1/5"])}', a="1/3", slide="Which is bigger: 1/3 or 1/5?",
         strand="Fractions", when="last term", calc=False),
    dict(q=f'Is 29 a prime number?{yes_no()}', a="Yes: its only factors are 1 and 29", slide="Is 29 a prime number?",
         strand="Prime numbers", when="last month", calc=False),
]
L["student_intro"] = "In this lesson we will find fractions equivalent to a unit fraction. We split each part into equal smaller parts."
warm_guide(L, ["multiply", "word problems", "compare fractions", "prime numbers"])
intros(L,
    learn="In this part we learn 3 words: unit fraction, equivalent, numerator and denominator.",
    prereq=["In this problem we find the unit fractions.", "In this problem we name the shaded fraction.",
            "In this problem we compare 1/2 and 2/4."],
    ido=["In this problem we split quarters to find a fraction equal to 1/4.", "In this problem we split thirds to find a fraction equal to 1/3.",
         "In this problem we multiply the top and the bottom by 3."],
    wedo=["In this problem we split sixths to find a fraction equal to 1/6.", "In this problem we shade a bar to find a fraction equal to 1/3.",
          "In this problem we multiply to complete a fraction equal to 1/5.", "In this problem we use the times 5 pattern."],
    youdo=["In this problem we use bars to complete 1/4 = ?/16.", "In this problem we use bars to complete 1/5 = ?/10.",
           "In this problem we use a number line to complete 1/2 = ?/8.", "In this problem we find the missing numbers for 1/7.",
           "In this problem we complete equivalent fractions.", "In this problem we write three fractions equal to 1/3.",
           "In this problem we find Tiny's mistake.", "In this problem we find fractions equal to 1/8."],
    exit=["In this problem we complete a fraction equal to 1/4.", "In this problem we use bars to find a fraction equal to 1/3."])
fit_boxes(L)
