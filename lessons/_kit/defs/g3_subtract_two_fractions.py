"""G3 · Subtract two fractions.
Sources: WRM Y4 Spring Block 3 (Fractions) Step 13 teaching slides, worksheet, TA pre-teach and TA worksheet,
true or false, answers, and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn (defs/_g3_fractions.py):
bars with parts crossed out (take away), two bars compared (difference), part-whole models, a fraction number line
counting back, and stacked-fraction equations with write-in boxes."""
import svg
from lessons import BOX, SBOX, lines, yes_no, choices, _gd
from defs._g3_fractions import cbar, pwf, fnl, eqm, col, row, says, barsm, diffbar, M

E = lambda *items, fs=34: eqm(list(items), fs=fs)
pic = lambda *s: col(*s, gap=14)
MINUS = "−"

L = dict(
    id="G3_Subtract_two_fractions", warm_h=30, check_h=48,
    tools=["numberline", "grid", "counters", "dots"],
    grade="Grade 3",
    title="Subtract two fractions",
    ican="I can subtract fractions with the same denominator.",
    ccss="3.NF.A.1, 4.NF.B.3",
    wrm="WRM Year 4 · Spring Block 3 · Step 13",
    warm_domains=["Fractions", "Subtract", "Times", "Measure"],
    warm=[
        dict(low=dict(q=f'{E((1, 5), "+", (2, 5), "=", (None, 5), fs=26)}', a="3/5", slide="1/5 + 2/5 = ___"),
             high=dict(q=f'{E((5, 8), "+", (2, 8), "=", (None, 8), fs=26)}', a="7/8", slide="5/8 + 2/8 = ___")),
        dict(low=dict(q=f'<p class="big">9 − 3 = {SBOX}</p>', a="6", slide="9 − 3 = ___"),
             high=dict(q=f'<p class="big">75 − 20 = {SBOX}</p>', a="55", slide="75 − 20 = ___")),
        dict(low=dict(q=f'<p class="big">5 × 3 = {SBOX}</p>', a="15", slide="5 × 3 = ___"),
             high=dict(q=f'<p class="big">7 × 4 = {SBOX}</p>', a="28", slide="7 × 4 = ___")),
        dict(low=dict(q=f'<p class="big">1 l = {SBOX} ml</p>', a="1,000", slide="1 litre = ___ ml"),
             high=dict(q=f'Half of 1 litre.<p class="big">{SBOX} ml</p>', a="500", slide="Half of 1 litre = ___ ml")),
    ],
    prereq=[
        dict(q=f'{E((3, 7), "+", (2, 7), "=", (None, 7), fs=28)}', a="5/7", slide="3/7 + 2/7 = ___"),
        dict(q=f'3 parts are crossed out. How many are left? {cbar(4, [4], cross=3, w=220, h=40)} {SBOX}', a="1", slide="4 parts. Cross out 3. How many are left?"),
        dict(q=f'Which number tells how many parts we have? {E((3, 5), fs=28)}{choices(["3", "5"])}', a="3 (the numerator)", slide="In 3/5, which number tells how many parts we have?"),
    ],
    intro=dict(
        vocab=[("numerator", "how many parts (subtract these)"), ("denominator", "the size of the parts (stays the same)"), ("difference", "how much more one is than the other")],
        svg=pic(cbar(8, [7], cross=3), E((7, 8), MINUS, (3, 8), "=", (4, 8))),
        rule="Same denominator: subtract the numerators. Keep the denominator.",
        stem="___ eighths subtract ___ eighths is ___ eighths.",
    ),
    ido=[
        dict(prompt="Take away: 7/8 − 1/8.", svg=pic(cbar(8, [7], cross=1), E((7, 8), MINUS, (1, 8), "=", (None, 8))), work="", a="6/8",
             notes="DO: Shade 7 eighths. Cross out 1. SAY: '7 eighths subtract 1 eighth is 6 eighths.' ASK: 'Did the parts change size?' (No. Still eighths.) Write 6/8."),
        dict(prompt="Find the difference: 7/8 − 3/8.", svg=pic(diffbar(8, 7, 3), E((7, 8), MINUS, (3, 8), "=", (None, 8))), work="", a="4/8",
             notes="SAY: 'Kim compares two bars. The top has 7 eighths, the bottom 3 eighths. The difference is the gap: count it, 4 eighths.' Same answer as taking away."),
        dict(wide=True, prompt="Count back: 7/6 − 5/6. Start at 7/6.", svg=row(fnl(6, 2, start=7, jump=-5, w=460, fs=24, labels="all"), E((7, 6), MINUS, (5, 6), "=", (None, 6)), gap=24),
             work="", a="2/6",
             notes="THINK ALOUD: 'Start at 7 sixths (the blue dot). Count back 5 sixths: 6, 5, 4, 3, 2 sixths.' SAY: 'I count back 5 sixths. 7/6 − 5/6 = 2/6.'"),
    ],
    wedo=[
        dict(prompt="Take away: 4/5 − 2/5.", svg=pic(cbar(5, [4], cross=2), E((4, 5), MINUS, (2, 5), "=", (None, None))), work="", a="2/5",
             notes="Partners: A crosses out 2 parts, B says the stem: '4 fifths subtract 2 fifths is 2 fifths.'"),
        dict(prompt="Find the difference: 9/10 − 3/10.", svg=pic(diffbar(10, 9, 3), E((9, 10), MINUS, (3, 10), "=", (None, None))), work="", a="6/10",
             notes="ASK: 'How many more tenths does the top bar have?' Count the gap together: 6 tenths."),
        dict(prompt="Complete the part-whole model.", svg=pwf((5, 9), [(1, 9), None]), work=f'<p class="frame">5/9 − 1/9 = {BOX}</p>', a="4/9",
             notes="ASK: 'The whole is 5 ninths. One part is 1 ninth. What is the other part?' Link: 'A part-whole is the same as a subtraction.'"),
        dict(prompt="Tiny says 7/10 − 4/10 = 3. Is Tiny correct?", svg=says("Tiny", [(7, 10), MINUS, (4, 10), "=", "3"], w=300, fs=30),
             work=yes_no() + f'<p class="frame">7/10 − 4/10 = {BOX}</p>', a="No. 7/10 − 4/10 = 3/10. 3 tenths, not 3 wholes.",
             notes="ASK: '7 tenths take away 4 tenths: how many tenths are left?' SAY: 'The answer is 3 tenths. The denominator stays.'"),
    ],
    youdo=[
        dict(stars=1, prompt="Take away: 4/5 − 1/5.", svg=pic(cbar(5, [4], cross=1), E((4, 5), MINUS, (1, 5), "=", (None, None))), work="", a="3/5"),
        dict(stars=1, prompt="Take away: 5/7 − 3/7.", svg=pic(cbar(7, [5], cross=3), E((5, 7), MINUS, (3, 7), "=", (None, None))), work="", a="2/7"),
        dict(stars=1, prompt="Shade 7/9. Cross out 4/9.", svg=pic(cbar(9, [], write=True), E((7, 9), MINUS, (4, 9), "=", (None, None))), work="", a="3/9"),
        dict(stars=2, prompt="Find the difference: 9/10 − 4/10.", svg=pic(diffbar(10, 9, 4), E((9, 10), MINUS, (4, 10), "=", (None, None))), work="", a="5/10"),
        dict(stars=2, prompt="Count back: 13/8 − 6/8.", svg=pic(fnl(8, 2, start=13, jump=-6, w=440, fs=24), E((13, 8), MINUS, (6, 8), "=", (None, 8))), work="", a="7/8"),
        dict(stars=2, prompt="Complete the part-whole model.", svg=pwf((11, 9), [(4, 9), None]), work=f'<p class="frame">11/9 − 4/9 = {BOX}</p>', a="7/9"),
        dict(stars=3, prompt="Fill in the missing numerators.", svg=pic(E((10, 11), MINUS, (None, 11), "=", (7, 11), fs=30), E((15, 4), MINUS, (None, 4), "=", "2", fs=30)),
             work="", a="3 (10 − 3 = 7) · 7 (15/4 − 7/4 = 8/4 = 2)"),
        dict(stars=3, prompt="7/12 of the audience are adults. The rest are children. 2/12 of the audience are children with glasses. What fraction are children with no glasses?",
             svg=cbar(12, [7, 2], w=420, h=44), work=f'<p class="frame">Children: {BOX} · No glasses: {BOX}</p>', a="Children 5/12. No glasses: 5/12 − 2/12 = 3/12"),
    ],
    exit=[
        dict(wide=True, prompt="Work out 7/9 − 5/9.", svg=E((7, 9), MINUS, (5, 9), "=", (None, None)), work="", a="2/9"),
        dict(wide=True, prompt="Use the number line. 11/6 − 5/6.", svg=pic(fnl(6, 2, w=400, fs=24), E((11, 6), MINUS, (5, 6), "=", (None, None), fs=30)), work="", a="6/6 = 1"),
    ],
)

# ---------- Guide D (Y4 Spr B3 Step 13), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y4 · Spring · Block 3 · Step 13 · Subtract two fractions"
L["guide_url"] = "https://drive.google.com/file/d/1vb-XX0XQUP5yHYqpVIcJFuba-bO-6MQR/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>To subtract fractions with the same denominator, subtract the numerators and keep the denominator: “If the denominators are the same, to subtract the fractions I subtract the numerators.”</p>
<div class="dnm"><b>Do not miss:</b> the denominator names the part size and never changes (5/8 − 3/8 = 2/8, not 2/0). Show it as take away (cross out), difference (compare) and part-whole.</div>
<h4>Key model</h4><p>Bar model or folded paper strip; number line for counting back.</p>
<h4>Avoid</h4><p>Subtracting from whole or mixed numbers, or different denominators. They come later.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>Students do one side: ★ Try this or ★★ Challenge. 4 minutes. Rotate: fractions, subtract, times, measure.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Add same-denominator fractions: 3/7 + 2/7 = 5/7.</li><li>Take away: cross out 3 of 4 parts, 1 left.</li><li>The numerator tells how many parts.</li></ul>
<div class="dnm"><b>Gate:</b> if students subtract the denominators too (2/0), stop and run the TA pre-teach: cross out parts on a bar and complete the “sixths subtract sixths” stem.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>numerator</b> = how many parts (subtract these)</li><li><b>denominator</b> = the size of the parts (stays the same)</li><li><b>difference</b> = how much more one is than the other</li></ul>
<h4>Teacher words</h4><ul><li>“Are the denominators the same? Why does that matter?”</li><li>“What is the same when we add and when we subtract? What is different?”</li><li>“Show the subtraction on a bar model or number line.”</li><li>“Is your answer greater or smaller than 1?”</li></ul>
<h4>Routine</h4><p>Read, model (fold or cross out), say the structure, solve, justify. Say “seven eighths subtract three eighths”.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Check the denominators are the same.</li><li>Take away: shade, cross out parts, count what is left.</li><li>Difference: compare two bars, count the gap.</li><li>Count back on a number line from an improper fraction.</li></ol>
<h4>Watch for</h4><ul><li><b>Subtracting denominators (2/0):</b> “The parts are still eighths. Keep 8.”</li><li><b>7/10 − 4/10 = 3:</b> “3 tenths are left, not 3 wholes.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A crosses out or points; partner B says “___ fifths subtract ___ fifths is ___ fifths”; swap.</p>
<h4>Watch for</h4><ul><li><b>Seeing only take away:</b> show the cross-out bar and the compare bars side by side.</li><li><b>Dropping the denominator:</b> forced choice “Does the denominator change: yes or no?”</li></ul>
<h4>If stuck</h4><p>Simpler numbers (7/8 − 1/8); cover all but the current calculation.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep fraction strips and coloured pencils on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: subtract numerators, keep the denominator, shown on a bar. Leave the number line and ★★★ reasoning until proper-fraction subtraction is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>7/9 − 5/9 = 2/9. Shows: subtract numerators, keep the denominator.</li><li>11/6 − 5/6 = 6/6 = 1. Shows: counting back from an improper fraction.</li></ul>
<h4>Show call</h4><p>Tiny's 7/10 − 4/10 = 3. “Do you agree? Explain.” (No: 3/10.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (one side) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stem</h4><p>“___ sixths subtract ___ sixths is ___ sixths.”</p><h4>Support</h4><p>Paper strips to fold, fraction strips and a number line.</p>""",
}
L["warm_guide"] = _gd(point="Warm-up is review, not new learning. Students choose one side.", tier2="Shade a strip for the fraction questions.")
for p, g in zip(L["prereq"], [
    _gd(point="Add same-denominator fractions: add the numerators.", say="“What do we add? What stays the same?”", watch="Writing 5/14."),
    _gd(point="Subtraction as take away.", say="“Cross out 3. How many are left?”", tier2="Fold a strip into 4 and cross out parts.", stuck="Gate: if students subtract denominators, run the TA pre-teach first."),
    _gd(point="Numerator = how many parts; denominator = part size.", ell="Point: top = how many, bottom = size of the part.", watch="Choosing 5."),
]): p["guide"] = g
L["learn_guide"] = _gd(point="Subtract the numerators; the denominator stays the same.", ell="Pre-teach: numerator, denominator, difference. Stem: “___ eighths subtract ___ eighths is ___ eighths.”",
                       student="“The denominators are the same, so I subtract the numerators.” Rehearse: choral, partner, on your own.",
                       tier2="Model before procedure: fold a paper strip into eighths and physically cross out parts.")
for p, g in zip(L["ido"], [
    _gd(point="Take away: cross out parts, count what is left.", say="“7 eighths subtract 1 eighth is 6 eighths.”", student="Students echo the stem.", watch="Writing 6/0 or 6."),
    _gd(point="Difference: compare two bars and count the gap.", say="“How many more eighths in the top bar?”", ell="Use “more than” and “difference” with gestures.", watch="Adding instead (10/8)."),
    _gd(point="Count back on a number line.", say="“Start at 7/6. Count back 5 sixths.”", student="“I count back 5 sixths on the number line.”", watch="Counting marks, not jumps."),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="Take away on a bar.", ell="Partners say the stem together.", watch="Crossing out from the wrong end and miscounting."),
    _gd(point="Difference: compare.", say="“How many more tenths?”", tier2="Lay two strips one above the other.", watch="Writing 6/0."),
    _gd(point="Part-whole and subtraction are the same idea.", say="“The whole is 5/9. One part is 1/9.”", watch="Writing 6/9 (adding)."),
    _gd(point="Spot the error: the answer is 3 tenths, not 3.", student="“Tiny is wrong. 7 tenths take away 4 tenths is 3 tenths.”", reveals="Keeps the denominator."),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="Take away within 1.", tier2="Count the parts left out loud."),
    _gd(point="Take away within 1.", watch="Writing 2/0."),
    _gd(point="Shade, then cross out.", tier2="Shade 7 parts first, then cross out 4 of them.", watch="Shading 4 and crossing 7."),
    _gd(point="★★ Difference with two bars.", watch="Counting the whole bottom bar."),
    _gd(point="★★ Count back from an improper fraction.", watch="Starting at 0.", reveals="Uses the number line to subtract."),
    _gd(point="★★ Part-whole with an improper whole.", reveals="11/9 − 4/9 = 7/9."),
    _gd(point="★★★ Missing numerators; 2 = 8/4.", tier2="“How many quarters make 2?”", reveals="Reasons about the numerator. Skip if overloaded."),
    _gd(point="★★★ Two steps: children = 5/12, no glasses = 3/12.", tier2="Use the bar: yellow adults, blue children with glasses, white the rest.", reveals="Uses the bar to plan two steps."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="Subtract numerators, keep the denominator.", reveals="Students who write 2/0 need the cross-out bar again tomorrow."),
    _gd(point="Count back from an improper fraction.", reveals="11/6 − 5/6 = 6/6 = 1."),
]): p["guide"] = g
