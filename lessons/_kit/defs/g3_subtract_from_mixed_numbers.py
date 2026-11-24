"""G3 · Subtract from mixed numbers.
Sources: WRM Y4 Spring Block 3 (Fractions) Step 15 teaching slides, worksheet, TA pre-teach and TA worksheet,
true or false, answers, and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn (defs/_g3_fractions.py):
one bar per whole with whole bars or parts crossed out, a number line counting back across a whole, part-whole
models and stacked-fraction equations with write-in boxes."""
import svg
from lessons import BOX, SBOX, lines, yes_no, choices, _gd
from defs._g3_fractions import mixbar, pwf, fnl, eqm, col, row, says, M

E = lambda *items, fs=34: eqm(list(items), fs=fs)
pic = lambda *s: col(*s, gap=14)
MINUS = "−"

L = dict(
    id="G3_Subtract_from_mixed_numbers", warm_h=30, check_h=48,
    tools=["numberline", "grid", "counters", "dots"],
    grade="Grade 3",
    title="Subtract from mixed numbers",
    ican="I can subtract a whole number or a fraction from a mixed number.",
    ccss="3.NF.A.1, 4.NF.B.3",
    wrm="WRM Year 4 · Spring Block 3 · Step 15",
    warm_domains=["Fractions", "Subtract", "Times", "Measure"],
    warm=[
        dict(low=dict(q=f'{E("1", MINUS, (1, 4), "=", (None, None), fs=26)}', a="3/4", slide="1 − 1/4 = ___"),
             high=dict(q=f'{E("2", MINUS, (3, 5), "=", M(None, None, 5), fs=26)}', a="1 2/5", slide="2 − 3/5 = ___")),
        dict(low=dict(q=f'<p class="big">15 − 5 = {SBOX}</p>', a="10", slide="15 − 5 = ___"),
             high=dict(q=f'<p class="big">64 − 30 = {SBOX}</p>', a="34", slide="64 − 30 = ___")),
        dict(low=dict(q=f'<p class="big">10 × 4 = {SBOX}</p>', a="40", slide="10 × 4 = ___"),
             high=dict(q=f'<p class="big">6 × 6 = {SBOX}</p>', a="36", slide="6 × 6 = ___")),
        dict(low=dict(q=f'<p class="big">1 m = {SBOX} cm</p>', a="100", slide="1 m = ___ cm"),
             high=dict(q=f'<p class="big">1 km = {SBOX} m</p>', a="1,000", slide="1 km = ___ m")),
    ],
    prereq=[
        dict(q=f'Split it into a whole and a fraction. {pwf(M(3, 2, 6), [None, None], r=40, fs=22)}', a="3 and 2/6", slide="Split 3 2/6 into a whole and a fraction."),
        dict(q=f'Write as an improper fraction. {E(M(2, 2, 3), "=", (None, 3), fs=28)}', a="8/3", slide="2 2/3 = ___ thirds"),
        dict(q=f'{E((5, 6), MINUS, (4, 6), "=", (None, 6), fs=28)}', a="1/6", slide="5/6 − 4/6 = ___"),
    ],
    intro=dict(
        vocab=[("mixed number", "wholes and a fraction"), ("partition", "split into parts"), ("exchange", "break one whole into parts")],
        svg=pic(mixbar(6, 3, 2, xw=2), E(M(3, 2, 6), MINUS, "2", "=", M(1, 2, 6))),
        rule="Taking wholes? The fraction stays. Taking a fraction? The whole stays. Not enough parts? Break a whole.",
        stem="There are ___ fully shaded bars and ___ sixths remaining.",
    ),
    ido=[
        dict(prompt="Take away wholes: 3 3/4 − 2.", svg=pic(mixbar(4, 3, 3, xw=2), E(M(3, 3, 4), MINUS, "2", "=", M(None, None, 4))), work="", a="1 3/4",
             notes="SAY: 'Am I taking wholes or a fraction? Wholes.' Cross out 2 whole bars. 'The fraction does not change: still 3/4.' Write 1 3/4. Students say: 'I subtract the whole number; the fraction stays the same.'"),
        dict(prompt="Take away a fraction: 1 9/10 − 3/10.", svg=pic(mixbar(10, 1, 9, xp=3), E(M(1, 9, 10), MINUS, (3, 10), "=", M(None, None, 10))), work="", a="1 6/10",
             notes="SAY: 'Now I take a fraction. Cross out 3 tenths. The whole stays: 1.' Write 1 6/10. Watch for 6/10 (dropping the whole)."),
        dict(prompt="Tiny says 1 2/5 − 4/5 is not possible. Break a whole to show it is.", svg=pic(mixbar(5, 1, 2, xp=4), E(M(1, 2, 5), MINUS, (4, 5), "=", (None, None))), work="", a="3/5",
             notes="THINK ALOUD: 'Only 2 fifths. I need 4. There aren't enough parts, so I break one whole into 5 fifths. Now there are 7 fifths.' Cross out 4: 3/5 left. SAY: 'It IS possible: 3/5.'"),
    ],
    wedo=[
        dict(prompt="Take away a whole: 2 2/5 − 1.", svg=pic(mixbar(5, 2, 2, xw=1), E(M(2, 2, 5), MINUS, "1", "=", M(None, None, 5))), work="", a="1 2/5",
             notes="ASK: 'Whole or fraction?' (whole). Partners cross out one bar. 'Does the fraction change?' (No.)"),
        dict(prompt="Take away a fraction: 1 5/7 − 3/7.", svg=pic(mixbar(7, 1, 5, xp=3), E(M(1, 5, 7), MINUS, (3, 7), "=", M(None, None, 7))), work="", a="1 2/7",
             notes="ASK: 'Whole or fraction?' (fraction). Cross out 3 sevenths. 'Does the whole change?' (No.)"),
        dict(prompt="Not enough parts: 2 4/8 − 7/8.", svg=pic(mixbar(8, 2, 4, xp=7), E(M(2, 4, 8), MINUS, (7, 8), "=", M(None, None, 8))), work="", a="1 5/8",
             notes="ASK: 'Are there enough eighths?' (No, only 4.) 'Break a whole.' Cross out 4, then 3 more from the full bar. Count: 1 whole and 5 eighths."),
        dict(wide=True, prompt="4 2/6 − 5/6 on a number line. Partition 5/6 into 2/6 and 3/6.",
             svg=row(fnl(6, 2, lo=3, start=8, jump=-5, w=460, fs=24, marks={8: M(4, 2, 6)}), E(M(4, 2, 6), MINUS, (5, 6), "=", M(None, None, 6)), gap=24),
             work=f'<p class="frame">4 2/6 − 2/6 = {BOX} · then − 3/6 = {BOX}</p>', a="4 2/6 − 2/6 = 4, 4 − 3/6 = 3 3/6",
             notes="SAY: 'Jump back 2/6 to reach 4. That is part of 5/6. 3/6 more to go.' Jump back 3/6: 3 3/6. Students say: 'I partitioned 5/6 into 2/6 and 3/6.'"),
    ],
    youdo=[
        dict(stars=1, prompt="Work out 4 5/6 − 2.", svg=pic(mixbar(6, 4, 5, xw=2, h=26), E(M(4, 5, 6), MINUS, "2", "=", M(None, None, None), fs=30)), work="", a="2 5/6"),
        dict(stars=1, prompt="Work out 2 5/8 − 2.", svg=pic(mixbar(8, 2, 5, xw=2), E(M(2, 5, 8), MINUS, "2", "=", (None, None))), work="", a="5/8"),
        dict(stars=1, prompt="Work out 2 7/8 − 4/8.", svg=pic(mixbar(8, 2, 7, xp=4), E(M(2, 7, 8), MINUS, (4, 8), "=", M(None, None, None))), work="", a="2 3/8"),
        dict(stars=2, prompt="Whole or fraction? Work them out.", svg=pic(E(M(4, 5, 6), MINUS, (3, 6), "=", M(None, None, None), fs=30), E(M(9, 4, 9), MINUS, "5", "=", M(None, None, None), fs=30)),
             work="", a="4 2/6 · 4 4/9"),
        dict(stars=2, prompt="Cross out 6/8. Work out 2 3/8 − 6/8.", svg=pic(mixbar(8, 2, 3, write=True), E(M(2, 3, 8), MINUS, (6, 8), "=", M(None, None, 8))), work="", a="1 5/8"),
        dict(stars=2, prompt="A plank of wood is 4 2/5 m long. Ron cuts off 4/5 m. How long is the plank now?", svg=mixbar(5, 4, 2, h=26),
             work=f'<p class="frame">The plank is {BOX} m long.</p>', a="3 3/5 m"),
        dict(stars=3, prompt="Use Nijah's method: partition 7/9. Work out 2 2/9 − 7/9.", svg=pic(pwf((7, 9), [(2, 9), None], r=40, fs=22), E(M(2, 2, 9), MINUS, (7, 9), "=", M(None, None, 9), fs=30)),
             work="", a="7/9 = 2/9 + 5/9. 2 2/9 − 2/9 = 2, 2 − 5/9 = 1 4/9"),
        dict(stars=3, prompt="Find the missing fraction.", svg=E(M(3, 8, 16), MINUS, (None, None), "=", M(2, 15, 16)), work="", a="9/16"),
    ],
    exit=[
        dict(wide=True, prompt="Work out 4 5/6 − 3 and 4 5/6 − 3/6.", svg=pic(E(M(4, 5, 6), MINUS, "3", "=", M(None, None, None), fs=30), E(M(4, 5, 6), MINUS, (3, 6), "=", M(None, None, None), fs=30)),
             work="", a="1 5/6 · 4 2/6"),
        dict(wide=True, prompt="Work out 2 3/5 − 4/5. Partition 4/5 to help.", svg=E(M(2, 3, 5), MINUS, (4, 5), "=", M(None, None, 5)), work="", a="1 4/5"),
    ],
)

# ---------- Guide D (Y4 Spr B3 Step 15), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y4 · Spring · Block 3 · Step 15 · Subtract from mixed numbers"
L["guide_url"] = "https://drive.google.com/file/d/1_leaOlmn8xCzyu8zxrq-rFnwm0IJIkvd/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>When you subtract a whole from a mixed number the fraction stays the same; when you subtract a small fraction the whole stays the same; when the fraction is too big you exchange one whole and subtract across it: “I subtract the wholes / the parts; if there aren't enough parts, I break a whole.”</p>
<div class="dnm"><b>Do not miss:</b> 1 2/5 − 4/5 is NOT impossible: break 1 whole into fifths (7/5), answer 3/5. Do not change the wrong part.</div>
<h4>Key model</h4><p>Bar model (one bar per whole); number line with a part-whole model to bridge a whole.</p>
<h4>Avoid</h4><p>Changing the fraction when a whole is taken, or the whole when a fraction is taken.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>Students do one side: ★ Try this or ★★ Challenge. 4 minutes. Rotate: fractions, subtract, times, measure.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Read a mixed number: 3 2/6 = 3 and 2/6.</li><li>Mixed to improper: 2 2/3 = 8/3.</li><li>Subtract fractions: 5/6 − 4/6 = 1/6.</li></ul>
<div class="dnm"><b>Gate:</b> if a child cannot convert 2 2/3 = 8/3 or read a mixed number, stay here. Run the TA pre-teach (circle full bars; 13/4 = 3 1/4).</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>mixed number</b> = wholes and a fraction</li><li><b>partition</b> = split into parts</li><li><b>exchange</b> = break one whole into parts</li></ul>
<h4>Teacher words</h4><ul><li>“Are you subtracting a whole, or a fraction?”</li><li>“If a whole is taken, does the fraction change?” (No.)</li><li>“Are there enough parts? If not, break a whole into parts.”</li><li>“How can you partition the fraction to count back to the whole?”</li></ul>
<h4>Routine</h4><p>Read it, model it with bars, say the case (whole or fraction?), solve, justify.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Subtract a whole: the fraction stays.</li><li>Subtract a small fraction: the whole stays.</li><li>Fraction too big: exchange one whole, then subtract.</li></ol>
<h4>Watch for</h4><ul><li><b>“1 2/5 − 4/5 is impossible” (Tiny):</b> “Break 1 whole into fifths: now there are 7/5.”</li><li><b>1 9/10 − 3/10 = 6/10:</b> “The whole stays: 1 6/10.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A says “whole” or “fraction”; partner B crosses out; swap.</p>
<h4>Watch for</h4><ul><li><b>2 1/6 − 4/6 = 1:</b> “Take 1/6, then 3/6 more from a broken whole: 1 3/6.”</li><li><b>One big jump on the number line:</b> partition to the whole first.</li></ul>
<h4>If stuck</h4><p>Teach the three cases separately; simpler denominators first.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep fraction strips (one per whole) on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: subtract a whole (fraction stays), then a fraction (whole stays). Leave across-a-whole and the ★★★ number line methods until the two simple cases are secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>4 5/6 − 3 = 1 5/6 and 4 5/6 − 3/6 = 4 2/6. Shows: whole versus fraction, what stays.</li><li>2 3/5 − 4/5 = 1 4/5. Shows: subtracting across a whole.</li></ul>
<h4>Show call</h4><p>Tiny's slip: “1 2/5 − 4/5 is not possible.” “Do you agree? Prove it with a bar model.” (3/5.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (one side) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“I subtract the whole number; the fraction stays the same.” · “There aren't enough parts, so I break one whole.”</p><h4>Support</h4><p>Fraction strips and a number line.</p>""",
}
L["warm_guide"] = _gd(point="Warm-up is review, not new learning. Students choose one side.", tier2="Draw a bar for the fraction questions.")
for p, g in zip(L["prereq"], [
    _gd(point="A mixed number is wholes and a fraction.", say="“3 2/6: what is the whole? The fraction?”", ell="Point and say: “whole”, “fraction”.", stuck="Gate: run the TA pre-teach before the lesson."),
    _gd(point="Mixed to improper: 2 2/3 = 8/3.", tier2="Count the thirds in 2 full bars and 2 more.", watch="Writing 4/3."),
    _gd(point="Subtract same-denominator fractions.", watch="Writing 1/0."),
]): p["guide"] = g
L["learn_guide"] = _gd(point="First decide: am I taking a whole or a fraction? Break a whole only if there aren't enough parts.", ell="Pre-teach: mixed number, partition, exchange. Stem: “There are ___ fully shaded bars and ___ sixths remaining.”",
                       student="“I subtract the whole number; the fraction stays the same.” · “I subtract the fraction; the whole number stays the same.”",
                       tier2="Model before procedure: fraction strips, one per whole; cross out a whole strip or break one into parts.")
for p, g in zip(L["ido"], [
    _gd(point="Taking wholes: the fraction stays.", say="“Whole or fraction? Wholes.”", student="“I subtract the whole number; the fraction stays the same.”", watch="Writing 3 1/4 (taking 2 from the numerator)."),
    _gd(point="Taking a fraction: the whole stays.", say="“The whole stays: 1.”", student="“I subtract the fraction; the whole number stays the same.”", watch="Writing 6/10."),
    _gd(point="Not enough parts: break a whole.", say="“Only 2 fifths. Break 1 whole: 7 fifths.”", student="“There aren't enough parts, so I break one whole.”", watch="Saying it is impossible."),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="Take a whole; the fraction stays.", ell="Partners say the rule together.", watch="Writing 1 1/5."),
    _gd(point="Take a fraction; the whole stays.", watch="Writing 2/7."),
    _gd(point="Across a whole: 2 4/8 − 7/8 = 1 5/8.", say="“Enough eighths? No. Break a whole.”", tier2="Cut a real strip into eighths.", watch="Writing 2 3/8 (taking 4 from 7)."),
    _gd(point="Partition 5/6 into 2/6 and 3/6 to count back across 4.", say="“Jump back to 4 first.”", student="“I partitioned 5/6 into 2/6 and 3/6.”", watch="One big jump that miscounts."),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="Take wholes.", tier2="Cross out 2 whole bars first."),
    _gd(point="Take all the wholes: 5/8 left.", watch="Writing 0 5/8 or 2 3/8."),
    _gd(point="Take a fraction.", watch="Writing 3/8 (dropping the wholes)."),
    _gd(point="★★ Decide first: whole or fraction.", reveals="Knows what stays: 4 2/6 and 4 4/9."),
    _gd(point="★★ Not enough parts: break a whole.", tier2="Cross out 3, then 3 more from a full bar.", reveals="Exchanges a whole."),
    _gd(point="★★ Across a whole in a story: 3 3/5 m.", watch="Writing 4 2/5 − 4/5 = 4 2/5 (impossible)."),
    _gd(point="★★★ Partition the fraction to reach a whole.", reveals="Uses a part-whole to bridge. Skip if overloaded."),
    _gd(point="★★★ Missing fraction across a whole: 9/16.", tier2="Count back from 3 8/16 to 2 15/16 in sixteenths.", reveals="Reasons about the whole boundary."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="Whole versus fraction: what stays.", reveals="Students who change the wrong part need the two simple cases again tomorrow."),
    _gd(point="Subtract across a whole.", reveals="2 3/5 − 4/5 = 1 4/5."),
]): p["guide"] = g
