"""G4 · Find fractions equivalent to a non-unit fraction.
Sources: WRM Y5 Autumn Block 4 (Fractions A) Step 2 teaching slides, worksheet, TA pre-teach, answers,
and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn as svg: pairs of bars of the same length
(the lower one split by dashed lines), fraction wall rows, number lines split into smaller steps, × / ÷ arrows."""
import svg
from lessons import SBOX, lines, choices, yes_no, _gd
from defs.g4_recognise_equivalent_fractions import bar, wall, arrows, cards
from defs._g4_fractions import eqm, says, row, col, split_bars, fline

L = dict(
    id="G4_Equivalent_to_a_non_unit_fraction", warm_h=30, check_h=50,
    tools=["grid", "numberline", "multchart", "counters"],
    grade="Grade 4",
    title="Find fractions equivalent to a non-unit fraction",
    ican="I can find fractions that are equivalent to a non-unit fraction.",
    ccss="4.NF.A.1",
    wrm="WRM Year 5 · Autumn Block 4 · Step 2",
    warm_domains=["Place value", "Time", "Money", "Add"],
    warm=[
        dict(low=dict(q=f'<p class="frame">4,630 = 4,000 + {SBOX} + 30</p>', a="600", slide="4,630 = 4,000 + ___ + 30"),
             high=dict(q=f'<p class="frame">507,040 = 500,000 + {SBOX} + 40</p>', a="7,000", slide="507,040 = 500,000 + ___ + 40")),
        dict(low=dict(q=f'Science starts at 9:15 and ends at 9:55. How many minutes?<p class="big">{SBOX} minutes</p>', a="40", slide="Science starts at 9:15 and ends at 9:55. How many minutes? ___ minutes"),
             high=dict(q=f'Science lasts 45 minutes. It ends at 10:10. It started at<p class="big">{SBOX}</p>', a="9:25", slide="Science lasts 45 minutes. It ends at 10:10. It started at ___")),
        dict(low=dict(q=f'<p class="frame">248 dirhams = QR {SBOX}</p>', a="QR 2.48", slide="248 dirhams = QR ___"),
             high=dict(q=f'<p class="big">QR 3.05 = {SBOX} dirhams</p>', a="305", slide="QR 3.05 = ___ dirhams")),
        dict(low=dict(q=f'<p class="big">456 + 378 = {SBOX}</p>', a="834", slide="456 + 378 = ___"),
             high=dict(q=f'<p class="big">4,567 + 3,688 = {SBOX}</p>', a="8,255", slide="4,567 + 3,688 = ___")),
    ],
    prereq=[
        dict(q=f'A non-unit fraction has more than 1 on top. Circle them.{choices(["3/5", "1/8", "5/6", "1/3"])}', a="3/5 and 5/6",
             slide="Circle the non-unit fractions: 3/5, 1/8, 5/6, 1/3"),
        dict(q=f'Complete. {eqm([(1, 2), "=", (None, 4)], fs=30)}', a="2", slide="1/2 = ___/4"),
        dict(q=f'<p class="frame">3 × 3 = {SBOX}</p><p class="frame">25 ÷ 5 = {SBOX}</p>', a="9 and 5", slide="3 × 3 = ___   25 ÷ 5 = ___"),
    ],
    intro=dict(
        vocab=[("non-unit fraction", "more than 1 on top, like 3/4"), ("equivalent", "the same amount, different numbers"),
               ("numerator / denominator", "the top number / the bottom number")],
        svg=col(wall([(5, 3), (10, 6)], w=440, h=44, whole=False), eqm([(3, 5), "=", (6, 10)], fs=40), gap=8),
        rule="Whatever you do to the numerator, do to the denominator. Multiply (or divide) both by the same number.",
        stem="The numerator × ___, so the denominator × ___. They are equivalent.",
    ),
    ido=[
        dict(wide=True, prompt="Split each quarter into 2 equal parts. Find a fraction equivalent to 2/4.",
             svg=row(split_bars(4, 2, 2, w=380), eqm([(2, 4), "=", (None, 8)], fs=44), gap=40),
             work="", a="2/4 = 4/8",
             notes="DO: Point to the 2 shaded quarters. Trace the dashed lines: 'Every quarter is split into 2. Now there are 8 parts.' Count the shaded small parts: 4. SAY: 'Same amount, more equal parts. 2/4 is equivalent to 4/8. Both × 2.'"),
        dict(prompt="Use the number line. Find a fraction equivalent to 2/3.", svg=col(fline(3, split=2, w=420), eqm([(2, 3), "=", (None, 6)], fs=40), gap=6),
             a="2/3 = 4/6",
             notes="THINK ALOUD: 'The blue dashes split each third into 2: sixths.' Count the sixths to 2/3: 1, 2, 3, 4. '2/3 = 4/6. The numerator × 2, so the denominator × 2.'"),
        dict(prompt="Multiply the numerator and the denominator by 3.", svg=arrows((3, 5), (None, None), ("×", 3), ("×", 3), ask=False),
             a="3/5 = 9/15",
             notes="SAY: 'Whatever we do to the top, we do to the bottom.' 3 × 3 = 9, 5 × 3 = 15. Write 9/15. 'The numerator × 3, so the denominator × 3. They are equivalent.'"),
    ],
    wedo=[
        dict(prompt="Use the bars. Find a fraction equivalent to 2/5.", svg=col(split_bars(5, 2, 2, w=360), eqm([(2, 5), "=", (None, 10)], fs=40), gap=8),
             a="2/5 = 4/10",
             notes="ASK: 'How many parts now?' (10). 'How many shaded?' (4). Choral: 'The numerator × 2, so the denominator × 2.'"),
        dict(prompt="Shade the bottom bar. Find a fraction equivalent to 3/4.", svg=col(split_bars(4, 3, 3, w=360, shade_bottom=False), eqm([(3, 4), "=", (None, None)], fs=40), gap=8),
             a="Shade 9 small parts: 3/4 = 9/12",
             notes="ASK: 'How much of the bottom bar matches the shaded part?' Partners shade 9 small parts and count all 12. 3/4 = 9/12."),
        dict(prompt="Divide the numerator and the denominator by 3.", svg=arrows((18, 21), (None, None), ("÷", 3), ("÷", 3), ask=False),
             a="18/21 = 6/7",
             notes="ASK: '18 ÷ 3? 21 ÷ 3?' (6 and 7). 'We can divide too, if we divide both by the same number.' 18/21 = 6/7."),
        dict(prompt="Complete the equivalent fractions.",
             svg=col(eqm([(3, 7), "=", (6, None)], fs=40), eqm([(5, 8), "=", (None, 48)], fs=40), gap=14).replace("<svg ", '<svg data-write="1" ', 1),
             a="3/7 = 6/14 and 5/8 = 30/48",
             notes="Cold call: '3 × what = 6?' (× 2, so 7 × 2 = 14). '8 × what = 48?' (× 6, so 5 × 6 = 30). Students write the arrows first."),
    ],
    youdo=[
        dict(stars=1, prompt="Use the bars. Complete 2/3 = ?/9.", svg=col(split_bars(3, 2, 3, w=360), eqm([(2, 3), "=", (None, 9)], fs=40), gap=8),
             a="2/3 = 6/9"),
        dict(stars=1, prompt="Use the bars. Complete 4/5 = ?/10.", svg=col(split_bars(5, 4, 2, w=360), eqm([(4, 5), "=", (None, 10)], fs=40), gap=8),
             a="4/5 = 8/10"),
        dict(stars=1, prompt="Use the number line. Complete 2/5 = ?/15.", svg=col(fline(5, split=3, w=440), eqm([(2, 5), "=", (None, 15)], fs=40), gap=6),
             a="2/5 = 6/15"),
        dict(stars=2, prompt="Write the missing numbers.", svg=arrows((4, 7), (None, 21), ("×", None), ("×", None), ask=False),
             a="× 3: 4/7 = 12/21"),
        dict(stars=2, prompt="Complete the equivalent fractions.",
             svg=col(eqm([(4, 5), "=", (12, None)], fs=40), eqm([(7, 9), "=", (21, None)], fs=40), gap=14).replace("<svg ", '<svg data-write="1" ', 1),
             a="4/5 = 12/15 and 7/9 = 21/27"),
        dict(stars=2, prompt="Write three fractions equivalent to 4/7.", svg=eqm([(4, 7), "=", (None, None), "=", (None, None), "=", (None, None)], fs=36),
             a="For example 8/14, 12/21, 16/28"),
        dict(stars=3, prompt="Circle the fractions equivalent to 6/9.", svg=cards([(12, 18), (8, 11), (2, 3), (9, 12)]),
             a="12/18 and 2/3"),
        dict(stars=3, prompt="Is 2/7 = 10/30 correct? Check both arrows.", svg=arrows((2, 7), (10, 30), ("×", 5), ("×", None)),
             a="No. 7 × 5 = 35, not 30. 2/7 = 10/35."),
    ],
    exit=[
        dict(wide=True, prompt="Complete the equivalent fractions.",
             svg=col(eqm([(3, 4), "=", (None, 8)], fs=40), eqm([(4, 9), "=", (20, None)], fs=40), gap=14).replace("<svg ", '<svg data-write="1" ', 1),
             work="", a="3/4 = 6/8 and 4/9 = 20/45"),
        dict(wide=True, prompt="Tiny says 8/12 = 10/14 because “I added 2 to the numerator and the denominator.” Is Tiny right? Explain.",
             svg=says("Tiny", [(8, 12), "=", (10, 14)], w=240, fs=28),
             work=yes_no() + lines(1), a="No. You must multiply or divide, not add. 8/12 = 2/3 but 10/14 = 5/7."),
    ],
)

# ---------- Guide D (Y5 Aut B4 Step 2), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y5 · Autumn · Block 4 · Step 2 · Find fractions equivalent to a non-unit fraction"
L["guide_url"] = "https://drive.google.com/file/d/1vAi_WqygMZZqcKZL6X44PWFJAzi9qD63/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>A non-unit fraction has equivalent fractions found by multiplying (or dividing) the numerator AND the denominator by the same number: “I multiply the numerator by ___, so I multiply the denominator by ___; they are equivalent.”</p>
<div class="dnm"><b>Do not miss:</b> same amount, more (or fewer) equal parts. Never add: 8/12 → 10/14 is not equivalent (8/12 = 2/3, 10/14 = 5/7).</div>
<h4>Key model</h4><p>Two aligned bars or a fraction wall: same shading, split finer. Then the × / ÷ arrows.</p>
<h4>Avoid</h4><p>Simplest form as the goal: that is the next step. Find equivalents, both directions.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>Students do one side: ★ Try this or ★★ Challenge. 4 minutes. Rotate: place value, time, money, add.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Unit vs non-unit: 3/5 and 5/6 are non-unit.</li><li>Equivalent to a unit fraction: 1/2 = 2/4.</li><li>Times table × and ÷ facts.</li></ul>
<div class="dnm"><b>Gate:</b> if 1/2 = ?/4 fails, return to yesterday's strips (fold a strip in half, then again). Give a times table grid for the facts.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>non-unit fraction</b> = more than 1 on top</li><li><b>equivalent</b> = the same amount, different numbers</li><li><b>numerator / denominator</b> = top / bottom number</li></ul>
<h4>Teacher words</h4><ul><li>“Same amount, but split into more equal parts. What do you notice?”</li><li>“What have we multiplied the numerator by? So the denominator?”</li><li>“Whatever we do to the top, we do to the bottom.”</li><li>“Are these equivalent? Prove it.”</li></ul>
<h4>Routine</h4><p>Read it, align the strips, say the structure (“× 2 top and bottom”), solve it, justify it.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Split the bars: 2/4 = 4/8.</li><li>Split the number line: 2/3 = 4/6.</li><li>× arrows: 3/5 = 9/15.</li></ol>
<h4>Watch for</h4><ul><li><b>Changes only one part (2/5 = 4/5):</b> “Whatever you do to the top, do to the bottom.”</li><li><b>Adds the same number:</b> “Show it on the bar. Same amount?”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A finds the top arrow, partner B the bottom arrow. Together: “Same number? Equivalent.”</p>
<h4>Watch for</h4><ul><li><b>Only knows × :</b> divide both by the same number: 18/21 = 6/7.</li><li><b>Different multipliers:</b> 4/6 = 16/22 (× 4 then not × 4): “6 × 4 = 24, not 22.”</li></ul>
<h4>If stuck</h4><p>Forced choice: “× 2 or × 3?” using the strips, then explain.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Fraction strips, a fraction wall and a times table square on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: align strips, × / ÷ same number top and bottom. Leave the ★★★ problems until the method is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>3/4 = 6/8 and 4/9 = 20/45. Shows: applies × same to top and bottom.</li><li>Tiny's 8/12 = 10/14 is wrong: adding does not keep the value. Shows: spots the add error and justifies.</li></ul>
<h4>Show call</h4><p>Show 4/6 = 16/22 with × 4 arrows: “Is this correct? How do you know?” (6 × 4 = 24, not 22.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (one side) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stem</h4><p>“The numerator × ___, so the denominator × ___. They are equivalent.”</p><h4>Support</h4><p>Fraction strips, a fraction wall and a times table square.</p>""",
}
L["warm_guide"] = _gd(point="Warm-up is review, not new learning. Students choose one side.",
                      tier2="Read the ★ questions aloud. Allow a place value chart and place value counters.")
for p, g in zip(L["prereq"], [
    _gd(point="Non-unit = more than 1 on top.", say="“Is 3/5 unit or non-unit? Why?”",
        ell="Sort cards into two piles: unit, non-unit. Frame: “3/5 is non-unit because the top is more than 1.”",
        tier2="Cover the bottom numbers with a strip so students look only at the top: “Is it 1 or more than 1?”",
        watch="Circling 1/8 because 8 is big. “Look at the top number only.”"),
    _gd(point="Equivalent to a unit fraction: 1/2 = 2/4.", say="“Show me on a bar.”",
        ell="Point to “equivalent” = the same amount. Frame: “1/2 is the same as 2/4.”",
        tier2="Fold a paper strip in half, then in half again, and count the quarters in one half.",
        watch="Writing 1 (keeping the top) or 3. “How many quarters fit in one half?”",
        stuck="Gate: if this fails, fold a strip in half, then again, before the lesson."),
    _gd(point="× and ÷ facts for the arrows.",
        ell="Read both aloud: “3 times 3”, “25 divided by 5”. Students echo before writing.",
        tier2="Give a times table grid.", watch="Mixing up 3 × 3 and 3 + 3. “Times means groups of. 3 groups of 3.”"),
]): p["guide"] = g
L["learn_guide"] = _gd(point="Same amount, more equal parts: 2/4 = 4/8. Multiply (or divide) the numerator and the denominator by the same number.",
                       ell="Pre-teach 3 words only: non-unit fraction, equivalent, numerator / denominator. Say each, students repeat, point to the wall.",
                       student="“The numerator × 2, so the denominator × 2. They are equivalent.” Rehearse: choral, partner, on your own.",
                       tier2="Model before procedure: lay two strips so the same shaded length lines up, one split finer, before any arrows.")
for p, g in zip(L["ido"], [
    _gd(point="Split the bars: 2/4 = 4/8.", say="“Same amount, but split into more equal parts. What do you notice?”", student="“2/4 is equivalent to 4/8.”",
        ell="Point to the same shaded length on both bars, then say why. Gesture: two flat hands level for “the same”.",
        tier2="Two real paper strips: shade 2/4, fold each quarter in half, count the small parts.",
        watch="Writing 2/8 (keeping the old numerator). “Count the small shaded parts.”"),
    _gd(point="Split the number line: 2/3 = 4/6.", say="“Each third is now 2 sixths. How many sixths to 2/3?”",
        ell="Point to “split” and draw the dash. Frame: “2 thirds is 4 sixths.” Chorus.",
        tier2="Jump along the line with a finger.", watch="Counting the marks, not the jumps (saying 5/6). “Count the jumps from 0.”"),
    _gd(point="× both by 3: 3/5 = 9/15.", say="“Whatever we do to the top, we do to the bottom.”", student="“The numerator × 3, so the denominator × 3.”",
        ell="Point to “numerator” (top) and “denominator” (bottom) with up and down gestures. Students echo the stem.",
        tier2="Times table square: run a finger down the 3 column to 9 and 15.",
        watch="Writing 9/5 (changing one part). “What we do to the top, we do to the bottom.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="Read the split bars: 2/5 = 4/10.", say="“How many parts now? How many shaded?”",
        ell="Partners count the shaded small parts together, then chorus: “The numerator × 2, so the denominator × 2.”",
        tier2="Point and count every small part of the bottom bar once: 10.",
        watch="Writing 4/5 (old denominator). “How many parts in the whole bar now?”"),
    _gd(point="Shade to match: 3/4 = 9/12.", say="“How much of the bottom bar matches?”",
        ell="Teach “match” = the same length. Frame: “I shaded 9 twelfths. It matches 3 quarters.”",
        tier2="Lay a fraction strip on the picture.", watch="Shading 3 small parts only. “Shade up to the same line as the top bar.”"),
    _gd(point="Divide both by the same number: 18/21 = 6/7.", say="“What can we divide 18 and 21 by?”", student="“I can divide the top and bottom by the same number.”",
        ell="Read “divide” with a chopping gesture. Partners say: “18 ÷ 3 = 6. 21 ÷ 3 = 7.”",
        tier2="Count in 3s on the times table square to 18 and to 21.",
        watch="Dividing only the top (6/21). “Divide both by 3.”"),
    _gd(point="Find the multiplier first, then the missing number: 6/14, 30/48.", say="“3 × what = 6? So 7 × ?”",
        ell="Frame: “3 × 2 = 6, so 7 × 2 = 14.” Students say it to a partner.",
        tier2="Do the first one together; write the × 2 arrow for them on the second.",
        watch="Adding 3 (3/7 = 6/10). “What did we multiply by? Do the same to the bottom.”",
        stuck="Write the arrows before the number."),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="Read the split bars: 2/3 = 6/9.",
        steps="1. Count all the small parts in the bottom bar: 9. 2. Count the shaded small parts: 6. 3. Write 6/9.",
        tell="“Each third is split into 3. Count the small parts.”",
        ell="Frame: “2/3 is equivalent to 6/9.” Say it to your partner.",
        tier2="Count each small shaded part.", watch="Writing 2/9 or 3/9. “Count every small shaded part.”"),
    _gd(point="Read the split bars: 4/5 = 8/10.",
        steps="1. Each fifth is split into 2. 2. Count the shaded small parts: 8. 3. Write 8/10.",
        tell="“The bottom bar has 10 parts. Count the shaded ones.”",
        ell="Frame: “4/5 is equivalent to 8/10.”",
        tier2="Tap and count each shaded small part with a pencil.",
        watch="Writing 4/10. “Did the shaded amount change? Count the small parts.”"),
    _gd(point="Read the number line: 2/5 = 6/15.",
        steps="1. Each fifth is split into 3. 2. Start at 0 and count the small steps to 2/5: 6. 3. Write 6/15.",
        tell="“Count the jumps from 0, not the marks.”",
        ell="Point to “number line”. Frame: “2 fifths is 6 fifteenths.”",
        tier2="Count the blue steps from 0 to 2/5.", watch="Counting marks and starting at 1 (writing 7/15). “Start at 0. Count the jumps.”"),
    _gd(point="★★ Find the multiplier: × 3, so 12/21.",
        steps="1. Look at the bottoms: 7 × ? = 21. It is 3. 2. Do the same to the top: 4 × 3 = 12. 3. Write × 3 on both arrows.",
        tell="“Find the number you know on both: the bottom. What did 7 become?”",
        ell="Frame: “7 × 3 = 21, so 4 × 3 = 12.”",
        tier2="Times table square: run a finger down the 7 column to 21.",
        watch="Writing 18/21 (adding 14). “Is it add or times? 7 × what = 21?”"),
    _gd(point="★★ Missing denominator: 12/15, 21/27.",
        steps="1. Look at the tops: 4 × ? = 12. It is 3. 2. Do the same to the bottom: 5 × 3 = 15. 3. Repeat for 7/9: × 3, so 27.",
        tell="“Look at the tops first. Find the multiplier, then use it on the bottom.”",
        ell="Frame: “4 × 3 = 12, so 5 × 3 = 15.”",
        tier2="Draw the × arrows first, then fill in.",
        watch="Writing 12/13 (adding 8 to the bottom, 5 + 8). “What did we times the top by?”", stuck="“4 × what = 12? So 5 × 3 = ?”"),
    _gd(point="★★ Make your own family: × 2, × 3, × 4.",
        steps="1. × 2 top and bottom: 8/14. 2. × 3: 12/21. 3. × 4: 16/28.",
        tell="“Pick a number. Times the top and the bottom by it.”",
        ell="Frame: “I multiplied by ___. 4/7 = ___.”",
        tier2="Start with × 2 only; use the times table square for the rest.",
        watch="Using a different number on top and bottom (8/21). “Same number on top and bottom.”",
        reveals="Can generate equivalents."),
    _gd(point="★★★ Test each card against 6/9 (= 2/3).",
        steps="1. Simplify 6/9: ÷ 3 is 2/3. 2. For each card, find the × or ÷ on top. 3. Check the bottom uses the same number. 4. Circle 12/18 and 2/3.",
        tell="“Check both the top and the bottom. Look out for cards that just add.”",
        ell="Frame: “12/18 is equivalent because both × 2.” “8/11 is not because ___.”",
        tier2="Give two cards only (12/18 and 8/11) and check each with arrows.",
        watch="Circling 8/11 or 9/12 (both + 2 or + 3). “Did they multiply or add?”", reveals="Uses × and ÷. Skip if overloaded."),
    _gd(point="★★★ Check both arrows: × 5 on top, but 7 × 5 = 35.", student="“It is not correct. 7 × 5 = 35, not 30.”",
        steps="1. Top: 2 × 5 = 10. 2. Bottom: 7 × 5 = 35. 3. 35 is not 30, so No. 4. Write 2/7 = 10/35.",
        tell="“Do the bottom arrow yourself. Does it make 30?”",
        ell="Frame: “It is not correct because 7 × 5 = ___.”",
        tier2="Forced choice: “Is 7 × 5 equal to 30 or 35?” Use the times table square.",
        watch="Saying yes because the top is right. “Check the bottom too.”", reveals="Checks both parts. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="3/4 = 6/8, 4/9 = 20/45.", reveals="Applies × same to top and bottom.",
        ell="Read the instruction aloud. Point to “equivalent” on the word wall.",
        tier2="Times table square allowed. No other help: this is the check.",
        watch="Writing 3/8 or 20/9. Note it for tomorrow; no help during the exit."),
    _gd(point="Tiny added 2 to both: not equivalent.", reveals="Spots the add error and justifies. Students who agree with Tiny need the strips again tomorrow.",
        ell="Read Tiny's words aloud. Students may use: “Tiny is wrong because ___.”",
        tier2="Read the question aloud. Accept a short reason: “You must times, not add.”",
        watch="Circling Yes because both changed by 2. Note it: re-teach with the strips."),
]): p["guide"] = g

# ---------- Upgrade (year batch yb05, 24 Nov rules): 4 spaced warm-up boxes, student lines, fitted landscape boxes.
from lessons import BOX
from defs._yb05 import intros, fit_boxes, warm_guide
L["warm4"] = [
    dict(q='<p class="big">3 × 8 =</p>', a="24", slide="3 × 8 = ___", strand="Multiply", when="fluency", calc=True),
    dict(q=f'27 children. 4 children fit in a car. How many cars are needed?<p class="frame">{BOX} cars</p>', a="7 (27 ÷ 4 = 6 r 3, round up)",
         slide="27 children. 4 children fit in a car. How many cars are needed?", strand="Divide", when="last week", calc=False),
    dict(q=f'Write &lt;, &gt; or =.<p class="big">4,503 ◯ 4,530</p>', a="4,503 < 4,530", slide="Write <, > or =: 4,503 ○ 4,530",
         strand="Place value", when="last term", calc=False),
    dict(q=f'Circle a common multiple of 3 and 4.{choices([8, 12, 16])}', a="12", slide="Circle a common multiple of 3 and 4: 8, 12, 16.",
         strand="Multiples", when="last month", calc=False),
]
L["student_intro"] = "In this lesson we will find fractions equivalent to a non-unit fraction. We multiply or divide the top and the bottom by the same number."
warm_guide(L, ["multiply", "divide with a remainder", "compare numbers", "common multiples"])
intros(L,
    learn="In this part we learn 3 words: non-unit fraction, equivalent, numerator and denominator.",
    prereq=["In this problem we find the non-unit fractions.", "In this problem we find a fraction equal to 1/2.",
            "In this problem we multiply and divide."],
    ido=["In this problem we split quarters to find a fraction equal to 2/4.", "In this problem we use a number line to find a fraction equal to 2/3.",
         "In this problem we multiply the top and the bottom by 3."],
    wedo=["In this problem we split fifths to find a fraction equal to 2/5.", "In this problem we shade a bar to find a fraction equal to 3/4.",
          "In this problem we divide the top and the bottom by 3.", "In this problem we complete equivalent fractions."],
    youdo=["In this problem we use bars to complete 2/3 = ?/9.", "In this problem we use bars to complete 4/5 = ?/10.",
           "In this problem we use a number line to complete 2/5 = ?/15.", "In this problem we find the missing numbers for 4/7.",
           "In this problem we complete equivalent fractions.", "In this problem we write three fractions equal to 4/7.",
           "In this problem we find fractions equal to 6/9.", "In this problem we check both arrows."],
    exit=["In this problem we complete equivalent fractions.", "In this problem we check what Tiny says."])
fit_boxes(L)
