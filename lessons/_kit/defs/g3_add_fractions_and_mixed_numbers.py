"""G3 · Add fractions and mixed numbers.
Sources: WRM Y4 Spring Block 3 (Fractions) Step 12 teaching slides, worksheet, TA pre-teach and TA worksheet,
true or false, answers, and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn (defs/_g3_fractions.py):
one bar per whole (the mixed number in blue, the added fraction in yellow), a number line that starts on the mixed
number, part-whole models and stacked-fraction equations with write-in boxes."""
import svg
from lessons import BOX, SBOX, lines, yes_no, choices, _gd
from defs._g3_fractions import cbar, pwf, fnl, eqm, col, row, says, M, COLS

E = lambda *items, fs=34: eqm(list(items), fs=fs)
pic = lambda *s: col(*s, gap=14)
MIX = [COLS[1], COLS[0]]                     # mixed number blue, the fraction added yellow


def mbar(d, have, add, h=40, w=340):
    """bars for a mixed number (`have` parts in all) plus `add` parts."""
    return cbar(d, [have, add], cols=MIX, h=h, w=w, gap=10)


L = dict(
    id="G3_Add_fractions_and_mixed_numbers", warm_h=30, check_h=48,
    tools=["numberline", "grid", "counters", "dots"],
    grade="Grade 3",
    title="Add fractions and mixed numbers",
    ican="I can add a fraction to a whole number or a mixed number.",
    ccss="3.NF.A.1, 4.NF.B.3",
    wrm="WRM Year 4 · Spring Block 3 · Step 12",
    warm_domains=["Fractions", "Add", "Times", "Measure"],
    warm=[
        dict(low=dict(q=f'{E((2, 6), "+", (3, 6), "=", (None, 6), fs=26)}', a="5/6", slide="2/6 + 3/6 = ___"),
             high=dict(q=f'{E((4, 10), "+", (5, 10), "=", (None, 10), fs=26)}', a="9/10", slide="4/10 + 5/10 = ___")),
        dict(low=dict(q=f'<p class="big">25 + 10 = {SBOX}</p>', a="35", slide="25 + 10 = ___"),
             high=dict(q=f'<p class="big">345 + 30 = {SBOX}</p>', a="375", slide="345 + 30 = ___")),
        dict(low=dict(q=f'<p class="big">4 × 5 = {SBOX}</p>', a="20", slide="4 × 5 = ___"),
             high=dict(q=f'<p class="big">8 × 3 = {SBOX}</p>', a="24", slide="8 × 3 = ___")),
        dict(low=dict(q=f'<p class="big">1 kg = {SBOX} g</p>', a="1,000", slide="1 kg = ___ g"),
             high=dict(q=f'Half of 1 kg.<p class="big">{SBOX} g</p>', a="500", slide="Half of 1 kg = ___ g")),
    ],
    prereq=[
        dict(q=f'Split it into a whole and a fraction. {pwf(M(3, 2, 5), [None, None], r=40, fs=22)}', a="3 and 2/5", slide="Split 3 2/5 into a whole and a fraction."),
        dict(q=f'{E((2, 5), "+", (2, 5), "=", (None, 5), fs=28)}', a="4/5", slide="2/5 + 2/5 = ___"),
        dict(q=f'Write as a mixed number. {E((7, 5), "=", M(None, None, 5), fs=28)}', a="1 2/5", slide="7/5 = ___ (as a mixed number)"),
    ],
    intro=dict(
        vocab=[("mixed number", "a whole and a fraction"), ("partition", "split into parts"), ("improper fraction", "top bigger than bottom")],
        svg=pic(mbar(6, 8, 3), E(M(1, 2, 6), "+", (3, 6), "=", M(1, 5, 6))),
        rule="Keep the whole. Add only the fractions. If the fractions make a whole, regroup.",
        stem="The denominators are the same, so I add the numerators.",
    ),
    ido=[
        dict(prompt="Add 1 + 2/5.", svg=pic(mbar(5, 5, 2), E("1", "+", (2, 5), "=", M(None, None, None))), work="", a="1 2/5",
             notes="SAY: '1 whole is a full bar. 2 fifths more.' Point: 'The whole stays. The fraction sits next to it: 1 and 2 fifths.' Write 1 2/5."),
        dict(prompt="Add 1 3/7 + 3/7.", svg=pic(mbar(7, 10, 3), E(M(1, 3, 7), "+", (3, 7), "=", M(None, None, 7))), work="", a="1 6/7",
             notes="SAY: 'Keep the 1 whole. Add only the fractions: 3 sevenths + 3 sevenths = 6 sevenths.' Shade 3 more on the second bar. Write 1 6/7. ASK: 'Did the whole change?' (No.)"),
        dict(wide=True, prompt="Add 2 6/8 + 5/8. Start on 2 6/8 and jump forward.",
             svg=row(fnl(8, 2, lo=2, start=6, jump=5, w=460, fs=24, marks={6: M(2, 6, 8)}), E(M(2, 6, 8), "+", (5, 8), "=", M(None, None, 8), fs=34), gap=20),
             work=f'<p class="frame">I can partition 5/8 into 2/8 and 3/8.</p>', a="3 3/8",
             notes="THINK ALOUD: 'Start on 2 6/8. 2 more eighths make 3 whole. I partition 5/8 into 2/8 and 3/8.' Jump to 3, then 3 more eighths: 3 3/8. SAY: 'I can partition 5/8 into 2/8 and 3/8.'"),
    ],
    wedo=[
        dict(prompt="Add 3 3/8 + 2/8.", svg=pic(mbar(8, 27, 2, h=30), E(M(3, 3, 8), "+", (2, 8), "=", M(None, None, 8), fs=30)), work="", a="3 5/8",
             notes="ASK: 'How many whole bars?' (3). 'Keep them. Add the eighths: 3 + 2 = 5.' Partners say: 'The denominators are the same, so I add the numerators.'"),
        dict(prompt="Add 1 1/5 + 3/5.", svg=pic(mbar(5, 6, 3), E(M(1, 1, 5), "+", (3, 5), "=", M(None, None, 5))), work="", a="1 4/5",
             notes="Cold call: 'What stays the same?' (the 1 whole). 'What do we add?' (1/5 + 3/5 = 4/5)."),
        dict(wide=True, prompt="Add 1 4/7 + 6/7. Partition 6/7 to jump to the next whole.",
             svg=row(fnl(7, 2, lo=1, start=4, jump=6, w=460, fs=24, marks={4: M(1, 4, 7)}), E(M(1, 4, 7), "+", (6, 7), "=", M(None, None, 7), fs=34), gap=20),
             work=f'<p class="frame">I can partition 6/7 into {BOX} and {BOX}.</p>', a="Partition 6/7 into 3/7 and 3/7. 1 4/7 + 6/7 = 2 3/7",
             notes="ASK: 'How many sevenths from 1 4/7 to 2?' (3). 'So partition 6/7 into 3/7 and 3/7.' Jump 3 to 2, then 3 more: 2 3/7."),
        dict(prompt="Whitney says 1 2/5 + 1/5 = 4/5. Is Whitney correct?", svg=says("Whitney", [M(1, 2, 5), "+", (1, 5), "=", (4, 5)], w=300, fs=30),
             work=yes_no() + f'<p class="frame">1 2/5 + 1/5 = {BOX}</p>', a="No. 1 2/5 + 1/5 = 1 3/5. Whitney added the whole to the numerator.",
             notes="ASK: 'What does the 1 mean in 1 2/5?' (1 whole, not 1 fifth). SAY: 'Keep the whole. Add only the fractions: 1 3/5.'"),
    ],
    youdo=[
        dict(stars=1, prompt="Add 1 1/8 + 5/8.", svg=pic(mbar(8, 9, 5), E(M(1, 1, 8), "+", (5, 8), "=", M(None, None, 8))), work="", a="1 6/8"),
        dict(stars=1, prompt="Add 1 2/5 + 2/5.", svg=pic(mbar(5, 7, 2), E(M(1, 2, 5), "+", (2, 5), "=", M(None, None, 5))), work="", a="1 4/5"),
        dict(stars=1, prompt="Add 2 + 3/4.", svg=pic(mbar(4, 8, 3, h=32), E("2", "+", (3, 4), "=", M(None, None, None))), work="", a="2 3/4"),
        dict(stars=2, prompt="Shade the bars. Add 2 3/8 + 2/8.", svg=pic(cbar(8, [], n=3, h=32, w=340, gap=10, write=True), E(M(2, 3, 8), "+", (2, 8), "=", M(None, None, 8), fs=30)),
             work="", a="2 5/8"),
        dict(stars=2, prompt="Start on 1 7/9. Jump forward 5/9.", svg=pic(fnl(9, 2, lo=1, start=7, jump=5, w=480, fs=24, marks={7: M(1, 7, 9)}), E(M(1, 7, 9), "+", (5, 9), "=", M(None, None, 9), fs=30)),
             work="", a="2 3/9"),
        dict(stars=2, prompt="Add 4 3/6 + 5/6.", svg=E(M(4, 3, 6), "+", (5, 6), "=", M(None, None, 6)), work=f'<p class="frame">3/6 + 5/6 = {SBOX}/6</p>', a="5 2/6 (3/6 + 5/6 = 8/6 = 1 2/6)"),
        dict(stars=3, prompt="Tiny says 5 7/10 + 6/10 = 5 13/10. How can Tiny's answer be improved?", svg=says("Tiny", [M(5, 7, 10), "+", (6, 10), "=", M(5, 13, 10)], w=360, fs=28),
             work=f'<p class="frame">13/10 = 1 {SBOX}/10, so the answer is {BOX}</p>', a="13/10 = 1 3/10, so 6 3/10"),
        dict(stars=3, prompt="Complete.", svg=E("box", "=", M(2, 5, 8), "+", (7, 8)), work="", a="3 4/8"),
    ],
    exit=[
        dict(wide=True, prompt="Add 2 3/10 + 6/10.", svg=E(M(2, 3, 10), "+", (6, 10), "=", M(None, None, 10)), work="", a="2 9/10"),
        dict(wide=True, prompt="Add 1 4/5 + 3/5. Use the number line.", svg=pic(fnl(5, 2, lo=1, w=400, fs=24), E(M(1, 4, 5), "+", (3, 5), "=", M(None, None, 5), fs=30)), work="", a="2 2/5"),
    ],
)

# ---------- Guide D (Y4 Spr B3 Step 12), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y4 · Spring · Block 3 · Step 12 · Add fractions and mixed numbers"
L["guide_url"] = "https://drive.google.com/file/d/19pln5eqxK4t_64RPTIPhkbEtzzDyA2RL/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>To add a fraction to a whole or mixed number, keep the whole and add only the fractions (same denominator); when the fractions cross a whole, regroup: “If the denominators are the same, to add the fractions I add the numerators.”</p>
<div class="dnm"><b>Do not miss:</b> in 1 3/7 the 1 is a whole, not part of the fraction. Do not leave 1 6/5: regroup to 2 1/5.</div>
<h4>Key model</h4><p>Bar model (one bar per whole) and a number line that starts on the mixed number (best for crossing a whole).</p>
<h4>Avoid</h4><p>Subtracting fractions and different denominators. They come later.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>Students do one side: ★ Try this or ★★ Challenge. 4 minutes. Rotate: fractions, add, times, measure.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Partition a mixed number: 3 2/5 = 3 and 2/5.</li><li>Add same-denominator fractions: 2/5 + 2/5 = 4/5.</li><li>Improper to mixed: 7/5 = 1 2/5.</li></ul>
<div class="dnm"><b>Gate:</b> if students cannot partition a mixed number (3 2/5 → 3 + 2/5), stop and run the WR TA pre-teach first. Every method here depends on it.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>mixed number</b> = a whole and a fraction</li><li><b>partition</b> = split into parts</li><li><b>improper fraction</b> = top bigger than bottom</li></ul>
<h4>Teacher words</h4><ul><li>“Are the denominators the same? Why does that matter?”</li><li>“Keep the whole number. Now add only the fractions.”</li><li>“Start on the mixed number, then jump forward.”</li><li>“Do you have an improper fraction? Write it as a mixed number.”</li></ul>
<h4>Routine</h4><p>Read, model, say the structure, solve, justify. Say “one and three sevenths”, not “one three sevenths”.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Add a fraction to a whole (1 + 2/5).</li><li>Add a fraction to a mixed number without crossing (bar model).</li><li>Cross a whole on a number line: start on the mixed number; partition the fraction to make the next whole.</li></ol>
<h4>Watch for</h4><ul><li><b>Adding the whole to the numerator (1 3/10 + 1/10 = 4/10):</b> “The 1 is a whole, not a tenth.”</li><li><b>Counting forward from 0:</b> “Start on 2 6/8, then jump.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A says “Keep the whole”; partner B adds the fractions; swap.</p>
<h4>Watch for</h4><ul><li><b>Leaving 1 6/5:</b> “6/5 is more than one whole: 6/5 = 1 1/5.”</li><li><b>Adding denominators:</b> “The parts are still fifths.”</li></ul>
<h4>If stuck</h4><p>Forced choice: “Does the whole change: yes or no?” Then simpler numbers.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep fraction strips and a number line on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: fraction + whole, then fraction + mixed number without crossing. Leave the number line crossing and ★★★ reasoning until that is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>2 3/10 + 6/10 = 2 9/10. Shows: adding to a mixed number, no crossing.</li><li>1 4/5 + 3/5 = 2 2/5. Shows: crossing a whole and converting the improper part.</li></ul>
<h4>Show call</h4><p>Whitney's 1 2/5 + 1/5 = 4/5. “What mistake has she made?” (She added the whole to the numerator; 1 3/5.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (one side) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“The denominators are the same, so I add the numerators.” · “I can partition ___ into ___ and ___.”</p><h4>Support</h4><p>Fraction strips and a number line.</p>""",
}
L["warm_guide"] = _gd(point="Warm-up is review, not new learning. Students choose one side.", tier2="Shade a strip for the fraction questions.")
for p, g in zip(L["prereq"], [
    _gd(point="A mixed number is a whole and a fraction.", say="“Split 3 2/5 into a whole and a fraction.”", ell="Point: “whole” (3), “fraction” (2/5).", stuck="Gate: run the TA pre-teach part-whole model before the lesson."),
    _gd(point="Add same-denominator fractions (Step 11).", say="“Which number stays the same?”", watch="Writing 4/10."),
    _gd(point="Improper to mixed: 7/5 = 1 2/5.", say="“5 fifths make 1 whole. 2 fifths more.”", tier2="Count fifths on a number line past 1."),
]): p["guide"] = g
L["learn_guide"] = _gd(point="Keep the whole; add only the fractions; regroup when the fractions make a whole.", ell="Pre-teach 3 words only: mixed number, partition, improper fraction. Say “one and two sixths”.",
                       student="“The denominators are the same, so I add the numerators.” · “I can partition ___ into ___ and ___.”",
                       tier2="Model before procedure: lay fraction strips so students see the whole stay and the fractions combine.")
for p, g in zip(L["ido"], [
    _gd(point="Fraction + whole: the fraction sits next to the whole.", say="“1 whole and 2 fifths.”", watch="Writing 3/5 (adding 1 to the numerator)."),
    _gd(point="Fraction + mixed number, no crossing: keep the whole.", say="“Keep the 1. Add the sevenths.”", student="“1 3/7 + 3/7 = 1 6/7.”", watch="Writing 4/7 or 1 6/14."),
    _gd(point="Crossing a whole: start on the mixed number; partition the fraction.", say="“2 more eighths make 3. Then 3 more.”", student="“I can partition 5/8 into 2/8 and 3/8.”",
        tier2="Keep the number line visible; jump with a finger.", watch="Leaving 2 11/8."),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="Keep the 3 wholes; add the eighths.", ell="Partners say the stem together.", watch="Adding 3 to the numerator."),
    _gd(point="Keep the whole; add the fifths.", say="“What stays the same?”", watch="Writing 4/5 (dropping the whole)."),
    _gd(point="Partition 6/7 into 3/7 and 3/7 to reach 2.", say="“How many sevenths to get to 2?”", watch="One big jump that miscounts across the whole.", stuck="Use the bars: fill the second bar first."),
    _gd(point="Spot the error: the whole was added to the numerator.", student="“Whitney is wrong. The 1 is a whole. 1 2/5 + 1/5 = 1 3/5.”", reveals="Understands the whole in a mixed number."),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="Bars: keep the whole, add the eighths.", tier2="Count the yellow parts onto the blue."),
    _gd(point="Bars: keep the whole, add the fifths."),
    _gd(point="Whole + fraction.", watch="Writing 5/4 or 2/4."),
    _gd(point="★★ Shade 2 3/8, then 2/8 more.", tier2="Shade 2 full bars first.", watch="Shading 3 parts per bar."),
    _gd(point="★★ Number line across a whole: 2 3/9.", watch="Starting at 0.", reveals="Starts on the mixed number and regroups."),
    _gd(point="★★ 3/6 + 5/6 = 8/6 = 1 2/6, so 5 2/6.", watch="Leaving 4 8/6.", reveals="Converts the improper part."),
    _gd(point="★★★ Improve Tiny's answer: 5 13/10 = 6 3/10.", student="“13 tenths is 1 whole and 3 tenths.”", reveals="Regrouping. Skip if overloaded."),
    _gd(point="★★★ The equals sign can come first.", watch="Thinking the box must be on the right.", reveals="Reads = as “the same as”."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="Add a fraction to a mixed number, no crossing.", reveals="Keeps the whole: 2 9/10."),
    _gd(point="Cross a whole on the number line.", reveals="Students who write 1 7/5 need the regrouping step again tomorrow."),
]): p["guide"] = g
