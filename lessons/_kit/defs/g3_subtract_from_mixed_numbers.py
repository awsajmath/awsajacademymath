"""G3 · Subtract from mixed numbers.
Sources: WRM Y4 Spring Block 3 (Fractions) Step 15 teaching slides, worksheet, TA pre-teach and TA worksheet,
true or false, answers, and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn (defs/_g3_fractions.py):
one bar per whole with whole bars or parts crossed out, a number line counting back across a whole, part-whole
models and stacked-fraction equations with write-in boxes."""
import svg
from lessons import BOX, SBOX, lines, yes_no, choices, _gd
from defs._yb04 import gd as _gd, upgrade, W, vis, fr, big  # noqa: E402  (24 Nov design: intro, steps and tools added below)
from defs._g3_fractions import mixbar, pwf, fnl, eqm, col, row, says, M

E = lambda *items, fs=34: eqm(list(items), fs=fs)
mb = lambda *a, **k: mixbar(*a, **{"w": 440, "h": 24, "gap": 8, **k})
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
    prereq=[
        dict(q=f'Split it into a whole and a fraction. {pwf(M(3, 2, 6), [None, None], r=40, fs=22)}', a="3 and 2/6", slide="Split 3 2/6 into a whole and a fraction."),
        dict(q=f'Write as an improper fraction. {E(M(2, 2, 3), "=", (None, 3), fs=28)}', a="8/3", slide="2 2/3 = ___ thirds"),
        dict(q=f'{E((5, 6), MINUS, (4, 6), "=", (None, 6), fs=28)}', a="1/6", slide="5/6 − 4/6 = ___"),
    ],
    intro=dict(
        vocab=[("mixed number", "wholes and a fraction"), ("partition", "split into parts"), ("exchange", "break one whole into parts")],
        svg=pic(mb(6, 3, 2, xw=2), E(M(3, 2, 6), MINUS, "2", "=", M(1, 2, 6))),
        rule="Taking wholes? The fraction stays. Taking a fraction? The whole stays. Not enough parts? Break a whole.",
        stem="There are ___ fully shaded bars and ___ sixths remaining.",
    ),
    ido=[
        dict(prompt="Take away wholes: 3 3/4 − 2.", svg=pic(mb(4, 3, 3, xw=2), E(M(3, 3, 4), MINUS, "2", "=", M(None, None, 4))), work="", a="1 3/4",
             notes="SAY: 'Am I taking wholes or a fraction? Wholes.' Cross out 2 whole bars. 'The fraction does not change: still 3/4.' Write 1 3/4. Students say: 'I subtract the whole number; the fraction stays the same.'"),
        dict(prompt="Take away a fraction: 1 9/10 − 3/10.", svg=pic(mb(10, 1, 9, xp=3), E(M(1, 9, 10), MINUS, (3, 10), "=", M(None, None, 10))), work="", a="1 6/10",
             notes="SAY: 'Now I take a fraction. Cross out 3 tenths. The whole stays: 1.' Write 1 6/10. Watch for 6/10 (dropping the whole)."),
        dict(prompt="Esraa says 1 1/4 − 3/4 is not possible. Break a whole to show it is.", svg=pic(mb(4, 1, 1, xp=3), E(M(1, 1, 4), MINUS, (3, 4), "=", (None, None))), work="", a="2/4",
             notes="THINK ALOUD: 'Only 1 quarter. I need 3. There aren't enough parts, so I break one whole into 4 quarters. Now there are 5 quarters.' Cross out 3: 2/4 left. SAY: 'It IS possible: 2/4.'"),
    ],
    wedo=[
        dict(prompt="Take away a whole: 2 2/5 − 1.", svg=pic(mb(5, 2, 2, xw=1), E(M(2, 2, 5), MINUS, "1", "=", M(None, None, 5))), work="", a="1 2/5",
             notes="ASK: 'Whole or fraction?' (whole). Partners cross out one bar. 'Does the fraction change?' (No.)"),
        dict(prompt="Take away a fraction: 1 5/7 − 3/7.", svg=pic(mb(7, 1, 5, xp=3), E(M(1, 5, 7), MINUS, (3, 7), "=", M(None, None, 7))), work="", a="1 2/7",
             notes="ASK: 'Whole or fraction?' (fraction). Cross out 3 sevenths. 'Does the whole change?' (No.)"),
        dict(prompt="Not enough parts: 2 4/8 − 7/8.", svg=pic(mb(8, 2, 4, xp=7), E(M(2, 4, 8), MINUS, (7, 8), "=", M(None, None, 8))), work="", a="1 5/8",
             notes="ASK: 'Are there enough eighths?' (No, only 4.) 'Break a whole.' Cross out 4, then 3 more from the full bar. Count: 1 whole and 5 eighths."),
        dict(wide=True, prompt="4 2/6 − 5/6 on a number line. Break apart 5/6 into 2/6 and 3/6.",
             svg=row(fnl(6, 2, lo=3, start=8, jump=-5, w=460, fs=24, marks={8: M(4, 2, 6)}), E(M(4, 2, 6), MINUS, (5, 6), "=", M(None, None, 6)), gap=24),
             work=f'<p class="frame">4 2/6 − 2/6 = {BOX} · then − 3/6 = {BOX}</p>', a="4 2/6 − 2/6 = 4, 4 − 3/6 = 3 3/6",
             notes="SAY: 'Jump back 2/6 to reach 4. That is part of 5/6. 3/6 more to go.' Jump back 3/6: 3 3/6. Students say: 'I broken apart 5/6 into 2/6 and 3/6.'"),
    ],
    youdo=[
        dict(stars=1, prompt="Find 4 1/3 − 2.", svg=pic(mb(3, 4, 1, xw=2, h=26), E(M(4, 1, 3), MINUS, "2", "=", M(None, None, None), fs=30)), work="", a="2 1/3"),
        dict(stars=1, prompt="Find 2 5/8 − 2.", svg=pic(mb(8, 2, 5, xw=2), E(M(2, 5, 8), MINUS, "2", "=", (None, None))), work="", a="5/8"),
        dict(stars=1, prompt="Find 2 7/8 − 4/8.", svg=pic(mb(8, 2, 7, xp=4), E(M(2, 7, 8), MINUS, (4, 8), "=", M(None, None, None))), work="", a="2 3/8"),
        dict(stars=2, prompt="Whole or fraction? Find the answers.", svg=pic(E(M(3, 5, 7), MINUS, (2, 7), "=", M(None, None, None), fs=30), E(M(9, 4, 9), MINUS, "5", "=", M(None, None, None), fs=30)),
             work="", a="3 3/7 · 4 4/9"),
        dict(stars=2, prompt="Cross out 6/8. Find 2 3/8 − 6/8.", svg=pic(mb(8, 2, 3, write=True), E(M(2, 3, 8), MINUS, (6, 8), "=", M(None, None, 8))), work="", a="1 5/8"),
        dict(stars=2, prompt="A plank of wood is 4 2/5 m long. Rashid cuts off 4/5 m. How long is the plank now?", svg=mb(5, 4, 2, h=26, write=True),
             work=f'<p class="frame">The plank is {BOX} m long.</p>', a="3 3/5 m"),
        dict(stars=3, prompt="Use Nouf's method: break apart 7/9. Find 2 2/9 − 7/9.", svg=pic(pwf((7, 9), [(2, 9), None], r=40, fs=22), E(M(2, 2, 9), MINUS, (7, 9), "=", M(None, None, 9), fs=30)),
             work="", a="7/9 = 2/9 + 5/9. 2 2/9 − 2/9 = 2, 2 − 5/9 = 1 4/9"),
        dict(stars=3, prompt="Find the missing fraction.", svg=E(M(3, 8, 16), MINUS, (None, None), "=", M(2, 15, 16)), work="", a="9/16"),
    ],
    exit=[
        dict(wide=True, prompt="Find 4 5/6 − 3 and 4 5/6 − 3/6.", svg=pic(E(M(4, 5, 6), MINUS, "3", "=", M(None, None, None), fs=30), E(M(4, 5, 6), MINUS, (3, 6), "=", M(None, None, None), fs=30)),
             work="", a="1 5/6 · 4 2/6"),
        dict(wide=True, prompt="Find 2 3/5 − 4/5. Break apart 4/5 to help.", svg=E(M(2, 3, 5), MINUS, (4, 5), "=", M(None, None, 5)), work="", a="1 4/5"),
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
    "Warm-up": "",  # set by upgrade() below
    "Check": """<h4>Prerequisite check</h4><ul><li>Read a mixed number: 3 2/6 = 3 and 2/6.</li><li>Mixed to improper: 2 2/3 = 8/3.</li><li>Subtract fractions: 5/6 − 4/6 = 1/6.</li></ul>
<div class="dnm"><b>Gate:</b> if a child cannot convert 2 2/3 = 8/3 or read a mixed number, stay here. Run the instructional assistant pre-teach (circle full bars; 13/4 = 3 1/4).</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>mixed number</b> = wholes and a fraction</li><li><b>break apart</b> = split into parts</li><li><b>exchange</b> = break one whole into parts</li></ul>
<h4>Teacher words</h4><ul><li>“Are you subtracting a whole, or a fraction?”</li><li>“If a whole is taken, does the fraction change?” (No.)</li><li>“Are there enough parts? If not, break a whole into parts.”</li><li>“How can you break apart the fraction to count back to the whole?”</li></ul>
<h4>Routine</h4><p>Read it, model it with bars, say the case (whole or fraction?), solve, justify.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Subtract a whole: the fraction stays.</li><li>Subtract a small fraction: the whole stays.</li><li>Fraction too big: exchange one whole, then subtract.</li></ol>
<h4>Watch for</h4><ul><li><b>“1 1/4 − 3/4 is impossible” (Esraa):</b> “Break 1 whole into quarters: now there are 5/4.”</li><li><b>1 9/10 − 3/10 = 6/10:</b> “The whole stays: 1 6/10.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A says “whole” or “fraction”; partner B crosses out; swap.</p>
<h4>Watch for</h4><ul><li><b>2 1/6 − 4/6 = 1:</b> “Take 1/6, then 3/6 more from a broken whole: 1 3/6.”</li><li><b>One big jump on the number line:</b> break apart to the whole first.</li></ul>
<h4>If stuck</h4><p>Teach the three cases separately; simpler denominators first.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep fraction strips (one per whole) on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: subtract a whole (fraction stays), then a fraction (whole stays). Leave across-a-whole and the ★★★ number line methods until the two simple cases are secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>4 5/6 − 3 = 1 5/6 and 4 5/6 − 3/6 = 4 2/6. Shows: whole versus fraction, what stays.</li><li>2 3/5 − 4/5 = 1 4/5. Shows: subtracting across a whole.</li></ul>
<h4>Show call</h4><p>Esraa's slip: “1 2/5 − 4/5 is not possible.” “Do you agree? Prove it with a bar model.” (3/5.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (one side) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“I subtract the whole number; the fraction stays the same.” · “There aren't enough parts, so I break one whole.”</p><h4>Support</h4><p>Fraction strips and a number line.</p>""",
}
L["learn_guide"] = _gd(point="First decide: am I taking a whole or a fraction? Break a whole only if there aren't enough parts.", ell="Pre-teach: mixed number, break apart, exchange. Stem: “There are ___ fully shaded bars and ___ sixths remaining.”",
                       student="“I subtract the whole number; the fraction stays the same.” · “I subtract the fraction; the whole number stays the same.”",
                       tier2="Model before procedure: fraction strips, one per whole; cross out a whole strip or break one into parts.")
for p, g in zip(L["prereq"], [
    _gd(point="A mixed number is wholes and a fraction.", say="“3 2/6: what is the whole? The fraction?”",
        ell="Point and say: “whole”, “fraction”.",
        tier2="Give 3 whole strips and 2 sixth pieces to split into two piles.",
        watch="Writing 3 and 6, or 32 and 6. Response: “The fraction keeps its top and bottom: 2/6.”",
        stuck="Gate: run the instructional assistant pre-teach before the lesson."),
    _gd(point="Mixed to improper: 2 2/3 = 8/3.", say="“How many thirds in 1 whole? In 2 wholes?”",
        ell="Frame: “2 wholes is ___ thirds. 2 more thirds makes ___ thirds.”",
        tier2="Count the thirds in 2 full bars and 2 more.",
        watch="Writing 4/3. Response: “Each whole is 3 thirds. Count them all.”"),
    _gd(point="Subtract same-denominator fractions.", say="“5 sixths take away 4 sixths.”",
        ell="Say it in unit words: “5 sixths minus 4 sixths is 1 sixth.” Students echo.",
        tier2="Shade 5 parts on a sixths strip and cross out 4.",
        watch="Writing 1/0. Response: “The parts are still sixths. Keep the 6.”"),
]): p["guide"] = g
for p, g in zip(L["ido"], [
    _gd(point="Taking wholes: the fraction stays.", say="“Whole or fraction? Wholes.”", student="“I subtract the whole number; the fraction stays the same.”",
        ell="Point to the 2 and say “whole”. Gesture a big cross for crossing out a full bar.",
        tier2="Cross out 2 real whole strips; the quarter pieces stay untouched.",
        watch="Writing 3 1/4 (taking 2 from the numerator). Response: “Is the 2 a whole or 2 quarters?”"),
    _gd(point="Taking a fraction: the whole stays.", say="“The whole stays: 1.”", student="“I subtract the fraction; the whole number stays the same.”",
        ell="Choral: “Whole or fraction? Fraction. The whole stays.”",
        tier2="Cover the whole bar with a card; take 3 tenths from the 9, then uncover the whole.",
        watch="Writing 6/10. Response: “Where did the whole bar go? It is still there.”"),
    _gd(point="Not enough parts: break a whole.", say="“Only 1 quarter. Break 1 whole: 5 quarters.”", student="“There aren't enough parts, so I break one whole.”",
        ell="Pre-teach “exchange” / “break” with a snapping gesture on a strip.",
        tier2="Swap one whole strip for 4 quarter pieces, then count 5 quarters.",
        watch="Saying it is impossible. Response: “Can we break a whole into quarters? How many?”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="Take a whole; the fraction stays.", say="“Whole or fraction?”",
        ell="Partners say the rule together.",
        tier2="Cross out one whole bar with a big X before writing.",
        watch="Writing 1 1/5. Response: “We took a whole, not a fifth. Did the fifths change?”"),
    _gd(point="Take a fraction; the whole stays.", say="“Does the whole change?”",
        ell="Frame: “I subtract the fraction; the whole number stays the same.” Partners rehearse.",
        tier2="Forced choice: “Does the whole change: yes or no?” Then cross out 3 sevenths.",
        watch="Writing 2/7. Response: “The 1 whole is still there. Write it.”"),
    _gd(point="Across a whole: 2 4/8 − 7/8 = 1 5/8.", say="“Enough eighths? No. Break a whole.”",
        ell="Frame: “There are not enough ___, so I break one whole.”",
        tier2="Cut a real strip into eighths.",
        watch="Writing 2 3/8 (taking 4 from 7). Response: “You need to take 7 eighths, not give 3 back.”"),
    _gd(point="Break apart 5/6 into 2/6 and 3/6 to count back across 4.", say="“Jump back to 4 first.”", student="“I broken apart 5/6 into 2/6 and 3/6.”",
        ell="Teach “jump back” with a hand jumping left. Frame: “I broken apart ___ into ___ and ___.”",
        tier2="Draw each sixth as a small jump and count 5 jumps out loud.",
        watch="One big jump that miscounts. Response: “Stop at 4. How many sixths are left to take?”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="Take wholes.",
        steps="1. Ask “Whole or fraction?” Whole. 2. Cross out 2 whole bars. 3. 4 − 2 = 2. 4. Keep the 1/3: 2 1/3.",
        tell="“You are taking whole bars. The fraction does not change.”",
        ell="Frame: “I subtract the whole number; the fraction stays the same.”",
        tier2="Cross out 2 whole bars first.",
        watch="Changing the fraction part (taking 2 thirds). Response: “Is the 2 a whole or 2 thirds? The 1/3 stays.”"),
    _gd(point="Take all the wholes: 5/8 left.",
        steps="1. Whole or fraction? Whole. 2. Cross out both whole bars. 3. 2 − 2 = 0 wholes. 4. Only 5/8 is left.",
        tell="“All the wholes go. You do not need to write a 0 in front.”",
        ell="Frame: “There are no wholes left. There are ___ eighths.”",
        tier2="Cross out the 2 whole strips; count only what is left.",
        watch="Writing 2 3/8 (taking 2 eighths). Response: “The 2 is 2 whole bars. Cross them out. What is left?”"),
    _gd(point="Take a fraction.",
        steps="1. Whole or fraction? Fraction. 2. Cross out 4 eighths. 3. 7 − 4 = 3. 4. Keep the 2 wholes: 2 3/8.",
        tell="“You are only taking eighths. The 2 wholes stay.”",
        ell="Frame: “I subtract the fraction; the whole number stays the same.”",
        tier2="Cover the 2 whole bars with a card while you take the eighths.",
        watch="Writing 3/8 (dropping the wholes). Response: “Are the 2 whole bars still there? Write the 2.”"),
    _gd(point="★★ Decide first: whole or fraction.",
        steps="1. Look at what you take away. 2. A fraction? Take it from the fraction part. 3. A whole number? Take it from the wholes. 4. Write the part that stays.",
        tell="“Before you start each one, circle: whole or fraction?”",
        ell="Partners ask each other “Whole or fraction?” before writing.",
        tier2="Give a card with two boxes, WHOLE and FRACTION, to point to first.",
        watch="Taking 5 from the ninths, or 2 from the wholes. Response: “Circle it first: is it a whole or a fraction?”",
        reveals="Knows what stays: 3 3/7 and 4 4/9."),
    _gd(point="★★ Not enough parts: break a whole.",
        steps="1. Shade 2 3/8. 2. Cross out the 3 eighths. 3. Break a whole: cross out 3 more eighths from a full bar. 4. Count: 1 5/8.",
        tell="“There are only 3 eighths but you need 6. Look out: you will need to break a whole.”",
        ell="Frame: “There are not enough eighths, so I break one whole.”",
        tier2="Cross out 3, then 3 more from a full bar.",
        watch="Writing 2 3/8 (subtracting 3 from 6 instead). Response: “How many eighths must you take away?”",
        reveals="Exchanges a whole."),
    _gd(point="★★ Across a whole in a story: 3 3/5 m.",
        steps="1. Write 4 2/5 − 4/5. 2. Take 2/5 to reach 4. 3. Take 2/5 more: 3 3/5. 4. Write “The plank is 3 3/5 m long.”",
        tell="“Cuts off means take away. Check if there are enough fifths.”",
        ell="Pre-teach “plank”, “cuts off” and “m (meters)” with a picture and a chopping gesture.",
        tier2="Use the bars: cross out 2 fifths, then 2 fifths from a full bar.",
        watch="Writing 4 2/5 − 4/5 = 4 2/5 (impossible). Response: “Break a whole into fifths.”"),
    _gd(point="★★★ Break apart the fraction to reach a whole.",
        steps="1. Break apart 7/9 into 2/9 and 5/9. 2. 2 2/9 − 2/9 = 2. 3. 2 − 5/9 = 1 4/9. 4. Check: 2/9 + 5/9 = 7/9.",
        tell="“First take just enough to land on a whole number. Then take the rest.”",
        ell="Frame: “I broken apart 7/9 into ___ and ___.”",
        tier2="Count back on a ninths number line, stopping at 2.",
        watch="Writing 2 5/9 (only taking 2/9). Response: “You still have 5/9 to take away.”",
        reveals="Uses a part-whole to bridge. Skip if overloaded."),
    _gd(point="★★★ Missing fraction across a whole: 9/16.",
        steps="1. From 2 15/16, how many sixteenths to 3? (1/16). 2. From 3 to 3 8/16? (8/16). 3. Add: 1/16 + 8/16. 4. Missing fraction: 9/16.",
        tell="“The answer is smaller, so you took something away. Count the gap.”",
        ell="Frame: “The difference is ___ sixteenths.”",
        tier2="Count back from 3 8/16 to 2 15/16 in sixteenths.",
        watch="Writing 7/16 (15 − 8). Response: “Did you cross a whole? Count through 3.”",
        reveals="Reasons about the whole boundary."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="Whole versus fraction: what stays.",
        ell="Read both questions aloud once. Point to the 3 and say “whole”, the 3/6 and say “fraction”.",
        tier2="Fraction strips allowed; no adult prompting.",
        watch="Writing 4 2/6 for the first, or 1 5/6 for the second. Note who changes the wrong part.",
        reveals="Students who change the wrong part need the two simple cases again tomorrow."),
    _gd(point="Subtract across a whole.",
        ell="Point to “break apart” on the word wall before students start.",
        tier2="Strips allowed; no prompt to break a whole.",
        watch="Writing 2 1/5 (subtracting 3 from 4). Note who does not break a whole.",
        reveals="2 3/5 − 4/5 = 1 4/5."),
]): p["guide"] = g


# ---------- 24 Nov design (year batch yb04): spaced 4-box warm-up, student line, intro, steps and tools on every note ----------
from lessons import money_svg  # noqa: E402
MX = lambda w, n, d, **k: dict({"k": "mixedfrac", "whole": w, "num": n, "den": d}, **k)
FB = lambda d, sh, bars: {"k": "fractionbar", "den": d, "shaded": sh, "bars": bars}
upgrade(L, warm4=[
    W(big("72 − 35 ="), "37", "72 − 35 = ___", "Add and subtract", "fluency", calc=True),
    W(f'Write the multiplication.{vis(svg.dot_array(4, 5, r=11, gap=30))}{fr(f"4 × 5 = {BOX}")}', "20", "4 rows of 5: 4 × 5 = ___", "Multiply", "last month"),
    W(f'Write the total.{vis(money_svg([1], [50, 10], grade="Grade 3"))}{fr(f"QR {BOX} and {BOX} dh")}', "QR 1 and 60 dh", "A QR 1 note, a 50 dh coin and a 10 dh coin. Total = QR ___ and ___ dh",
      "Money", "last term"),
    W(f'Write the time.{vis(svg.clock(8, 15, r=70))}{fr(f"{BOX} : {BOX}")}', "8:15", "What time is it?", "Time", "last term"),
], student_intro="In this lesson we will subtract a whole number or a fraction from a mixed number.",
   warm_tier2="Read the boxes aloud. Have a 100 square, counters, play QR notes and coins, and a clock.",
   learn=dict(intro="In this lesson we will subtract from mixed numbers."),
   extra={
    "prereq": [
        dict(intro="In this problem we split 3 2/6 into a whole and a fraction.", steps=["The whole number part is 3.", "The fraction part is 2/6.", "Write 3 and 2/6."], tools=[MX(3, 2, 6)]),
        dict(intro="In this problem we write 2 2/3 in thirds.", steps=["1 whole = 3 thirds, so 2 wholes = 6 thirds.", "Add the 2 thirds: 8 thirds.", "Write 8/3."], tools=[MX(2, 2, 3), FB(3, 8, 3)]),
        dict(intro="In this problem we subtract 4/6 from 5/6.", steps=["Same denominator: sixths.", "5 − 4 = 1.", "Write 1/6."], tools=[FB(6, 5, 1)]),
    ],
    "ido": [
        dict(intro="In this problem we take 2 wholes from 3 3/4.", steps=["Am I taking wholes or a fraction? Wholes.", "Cross out 2 whole bars.", "The fraction stays 3/4.", "Write 1 3/4."], tools=[MX(3, 3, 4), FB(4, 15, 4)]),
        dict(intro="In this problem we take 3/10 from 1 9/10.", steps=["Taking a fraction.", "Cross out 3 tenths.", "The whole stays 1.", "Write 1 6/10."], tools=[MX(1, 9, 10), FB(10, 19, 2)]),
        dict(intro="In this problem we check Esraa: 1 1/4 − 3/4.", steps=["Only 1 quarter. We need 3.", "Break 1 whole into 4 quarters: 5 quarters.", "Cross out 3: 2 quarters left.", "Write 2/4."], tools=[MX(1, 1, 4), FB(4, 5, 2)]),
    ],
    "wedo": [
        dict(intro="In this problem we take 1 whole from 2 2/5.", steps=["Taking a whole.", "Cross out 1 bar.", "Write 1 2/5."], tools=[MX(2, 2, 5)]),
        dict(intro="In this problem we take 3/7 from 1 5/7.", steps=["Taking a fraction.", "Cross out 3 sevenths.", "Write 1 2/7."], tools=[MX(1, 5, 7)]),
        dict(intro="In this problem we take 7/8 from 2 4/8. There are not enough eighths.", steps=["Only 4 eighths. We need 7.", "Break 1 whole: 12 eighths and 1 whole.", "Cross out 7 eighths: 5 left.", "Write 1 5/8."], tools=[MX(2, 4, 8), FB(8, 20, 3)]),
        dict(intro="In this problem we subtract 5/6 from 4 2/6 on a number line.", steps=["Jump back 2/6 to reach 4.", "5/6 is 2/6 and 3/6.", "Jump back 3/6 more.", "Land on 3 3/6."], tools=[{"k": "numberline", "from": 3, "to": 5, "den": 6}, MX(4, 2, 6)]),
    ],
    "youdo": [
        dict(intro="In this problem we take 2 wholes from 4 1/3.", tools=[MX(4, 1, 3)]),
        dict(intro="In this problem we take 2 wholes from 2 5/8.", tools=[MX(2, 5, 8)]),
        dict(intro="In this problem we take 4/8 from 2 7/8.", tools=[MX(2, 7, 8)]),
        dict(intro="In this problem we decide: whole or fraction? Then subtract.", tools=[MX(3, 5, 7), MX(9, 4, 9)]),
        dict(intro="In this problem we cross out 6/8 from 2 3/8.", tools=[MX(2, 3, 8), FB(8, 19, 3)]),
        dict(intro="In this problem we find the plank length after Rashid cuts 4/5 m.", tools=[MX(4, 2, 5), {"k": "numberline", "from": 3, "to": 5, "den": 5}]),
        dict(intro="In this problem we use Nouf's method for 2 2/9 − 7/9.", tools=[MX(2, 2, 9), {"k": "numberline", "from": 1, "to": 3, "den": 9}]),
        dict(intro="In this problem we find the missing fraction: 3 8/16 − ? = 2 15/16.", tools=[{"k": "numberline", "from": 2, "to": 4, "den": 16}]),
    ],
    "exit": [
        dict(intro="In this problem we take 3 wholes, then 3/6, from 4 5/6.", steps=["4 5/6 − 3: the fraction stays: 1 5/6.", "4 5/6 − 3/6: the whole stays: 4 2/6."], tools=[MX(4, 5, 6)]),
        dict(intro="In this problem we subtract 4/5 from 2 3/5.", steps=["Only 3 fifths: break apart 4/5 into 3/5 and 1/5.", "2 3/5 − 3/5 = 2.", "2 − 1/5 = 1 4/5."], tools=[MX(2, 3, 5), {"k": "numberline", "from": 1, "to": 3, "den": 5}]),
    ],
})

# R7 (page cap: the last I Do is taught on the slides only)
L["ido"][-1]["sheet"] = False

# ---------- 27 Nov gap fix: warm-up box notes, a support card on every problem (defs/_g3gap.py)
from defs._g3gap import done, S, W, wsub, ARR, MON, CLK, MIX, FB, NL  # noqa: E402

PLU = {3: "thirds", 4: "quarters", 5: "fifths", 6: "sixths", 7: "sevenths", 8: "eighths", 9: "ninths", 10: "tenths", 16: "sixteenths"}


def subw(w, n, d, k):
    """support card: w n/d − k wholes."""
    return S([f"Make {w} {n}/{d} with {w} whole strips cut into {PLU[d]} and {n} more parts.", f"Take away {k} whole strip{'s' if k > 1 else ''}.", f"What is left: {w - k} {n}/{d}." if w - k else f"What is left: {n}/{d}."],
             [f"Draw {w} whole bars and {n}/{d} of a bar.", f"Cross out {k} whole bar{'s' if k > 1 else ''}. The fraction does not change."], "“Take away wholes from the wholes.”",
             [MIX(w, n, d), FB(d, w * d + n, bars=w + 1)])


def subf(w, n, d, k):
    """support card: w n/d − k/d with enough parts."""
    return S([f"Make {w} {n}/{d} with strips.", f"Take away {k} {PLU[d]} from the {n} {PLU[d]}.", f"What is left: {w} {n - k}/{d}."],
             [f"Draw the bars. Cross out {k} of the {n} parts.", "The wholes do not change."], f"“Take {PLU[d]} from {PLU[d]}.”", [MIX(w, n, d), FB(d, w * d + n, bars=w + 1)])


def brk(w, n, d, k):
    """support card: w n/d − k/d where k > n: break a whole."""
    t = w * d + n - k
    return S([f"Make {w} {n}/{d} with strips. There are only {n} {PLU[d]} to take {k} from.", f"Break 1 whole into {d} {PLU[d]}: now {w - 1} whole{'s' if w - 1 != 1 else ''} and {d + n} {PLU[d]}.", f"Take away {k}: {w - 1} {d + n - k}/{d}." if w - 1 else f"Take away {k}: {d + n - k}/{d}."],
             [f"Draw a number line in {PLU[d]}. Start at {w} {n}/{d}.", f"Jump back {n} to {w}, then {k - n} more."], "“Not enough parts? Break a whole.”",
             [MIX(w, n, d), NL(w - 1 if w > 1 else 0, w + 1, den=d, labels="all", marks=[f"{w} {n}/{d}", f"{t // d} {t % d}/{d}" if t // d else f"{t % d}/{d}"])])


done(L, warm=[
    wsub(72, 35),
    W("In this box we multiply 4 rows of 5.", ["Count the rows: 4.", "Each row has 5.", "4 × 5 = 20."],
      "Equal rows show multiplication.", "Frame: “4 rows of 5 is ___.”", "Make 4 rows of 5 counters.",
      "Writing 9 (4 + 5). Response: “4 rows of 5. Count in 5s.”", [ARR(4, 5, showTotal=True)],
      S(["Make 4 rows of 5 counters.", "Count in 5s: 5, 10, 15, 20."], ["Draw a 4 by 5 array.", "Write 5 by each row. Add."], "“4 rows of 5 is 20.”", [ARR(4, 5, showTotal=True)])),
    W("In this box we count a QR 1 note, a 50 dh coin and a 10 dh coin.", ["The note is QR 1.", "Coins: 50, 60 dh.", "QR 1 and 60 dh."],
      "Count the note, then the coins.", "Frame: “QR ___ and ___ dh.”", "Give play money: a QR 1 note, 50 dh and 10 dh.",
      "Writing 61. Response: “Read the number on each coin.”", [MON([1], [50, 10])],
      S(["Lay the note, then the coins.", "Count on: 50, 60 dh."], ["Draw the note and 2 circles: 50 and 10.", "Write QR 1 and 60 dh."], "“Note first, then coins.”", [MON([1], [50, 10])])),
    W("In this box we read the time 8:15.", ["The hour hand is just past 8.", "The minute hand is on 3: 15 minutes.", "8:15, quarter past 8."],
      "Read the hour, then the minutes past.", "Frame: “It is ___ : ___.”", "Set a real clock to 8:15.",
      "Writing 3:08. Response: “The short hand is the hour.”", [CLK("8:15")],
      S(["Set a real clock to 8:15.", "Count the minute hand in 5s: 15."], ["Draw a clock. Shade 1 quarter after 12.", "Write 8:15."], "“Quarter past is 15 minutes.”", [CLK("8:15")])),
], sup={
    "prereq": [
        S(["Make 3 2/6 with 3 whole strips and 2 sixths.", "Put the wholes in one pile and the sixths in another."], ["Draw a part-whole model: 3 and 2/6.", "Wholes in one part, the fraction in the other."], "“A mixed number is wholes and a fraction.”", [MIX(3, 2, 6)]),
        S(["Make 2 2/3 with 3 strips cut into thirds.", "Count all the thirds: 3, 6, then 7, 8."], ["Draw 2 bars of thirds and 2 more thirds.", "Count the parts: 8 thirds."], "“Each whole is 3 thirds.”", [MIX(2, 2, 3, "improper"), FB(3, 8, bars=3)]),
        S(["Fold a strip into 6 parts. Shade 5.", "Cross out 4 shaded parts: 1 sixth left."], ["Draw a bar in 6 parts. Shade 5. Cross out 4.", "1 sixth is left."], "“Take sixths from sixths.”", [FB(6, 5)]),
    ],
    "ido": [subw(3, 3, 4, 2), subf(1, 9, 10, 3), brk(1, 1, 4, 3)],
    "wedo": [
        subw(2, 2, 5, 1), subf(1, 5, 7, 3), brk(2, 4, 8, 7),
        S(["Make a floor line from 3 to 5 in sixths. Stand on 4 2/6.", "Jump back 2 sixths: you land on 4.", "Jump back 3 more sixths: 3 3/6."], ["Draw the line. Draw 2 jumps, then 3 jumps.", "2/6 + 3/6 = 5/6 in all."],
          "“Jump back to the whole number first.”", [NL(3, 5, den=6, labels="all", marks=["4 2/6", "4", "3 3/6"])]),
    ],
    "youdo": [
        subw(4, 1, 3, 2), subw(2, 5, 8, 2), subf(2, 7, 8, 4),
        S(["Make 3 5/7 and take away 2 sevenths: 3 3/7.", "Make 9 4/9 and take away 5 wholes: 4 4/9."], ["Draw the bars for each.", "Is it a whole or a fraction to take away? Cross out the right part."], "“Wholes from wholes. Parts from parts.”", [MIX(3, 5, 7), MIX(9, 4, 9)]),
        brk(2, 3, 8, 6),
        brk(4, 2, 5, 4),
        brk(2, 2, 9, 7),
        S(["Make a floor line from 2 to 4 in sixteenths. Stand on 3 8/16.", "Jump back 8 sixteenths to 3. Jump back 1 more to 2 15/16.", "Count the jumps: 9 sixteenths."], ["Draw the line. Mark 3 8/16 and 2 15/16.", "Count the jumps between them."], "“The missing part is the jumps between.”", [NL(2, 4, den=16, labels="ends", marks=["3 8/16", "2 15/16"])]),
    ],
    "exit": [
        S(["Make 4 5/6. Take away 3 wholes: 1 5/6.", "Make 4 5/6 again. Take away 3 sixths: 4 2/6."], ["Draw the bars twice.", "Cross out 3 wholes, then 3 sixths."], "“Wholes from wholes. Parts from parts.”", [MIX(4, 5, 6), FB(6, 29, bars=5)]),
        brk(2, 3, 5, 4),
    ],
})

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 3 CCSS: Subtracting from mixed numbers is Grade 4 (4.NF.B.3c)."

# Picture fixes G3 (Tim, 4 Dec: clocks): every analog clock prints at least 3.5 cm across (defs/_pic_size.py).
from defs._pic_size import clocks_on_paper as _clocks  # noqa: E402
_clocks(L)
