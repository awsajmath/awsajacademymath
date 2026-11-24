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
    warm_domains=["Place value", "Add", "Times", "Money"],
    warm=[
        dict(low=dict(q=f'<p class="big">508 = 500 + {SBOX}</p>', a="8", slide="508 = 500 + ___"),
             high=dict(q=f'Which is greater?{choices(["6 hundreds", "58 tens"])}', a="6 hundreds (600 > 580)", slide="Which is greater: 6 hundreds or 58 tens?")),
        dict(low=dict(q=f'<p class="big">64 + 29 = {SBOX}</p>', a="93", slide="64 + 29 = ___"),
             high=dict(q=f'<p class="big">538 + 276 = {SBOX}</p>', a="814", slide="538 + 276 = ___")),
        dict(low=dict(q=f'<p class="big">4 × 5 = {SBOX}</p>', a="20", slide="4 × 5 = ___"),
             high=dict(q=f'<p class="big">7 × 7 = {SBOX}</p>', a="49", slide="7 × 7 = ___")),
        dict(low=dict(q=f'4 dimes and 3 nickels.<p class="big">{SBOX} ¢</p>', a="55¢", slide="4 dimes and 3 nickels = ___ cents"),
             high=dict(q=f'You have $1. You spend 65¢. What is left?<p class="big">{SBOX} ¢</p>', a="35¢", slide="You have $1. You spend 65¢. What is left? ___ cents")),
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
        dict(prompt="Whitney says 1 4/9 + 2/9 = 7/9. Is Whitney correct?", svg=says("Whitney", [M(1, 4, 9), "+", (2, 9), "=", (7, 9)], w=300, fs=30),
             work=yes_no() + f'<p class="frame">1 4/9 + 2/9 = {BOX}</p>', a="No. 1 4/9 + 2/9 = 1 6/9. Whitney added the whole to the numerator.",
             notes="ASK: 'What does the 1 mean in 1 4/9?' (1 whole, not 1 ninth). SAY: 'Keep the whole. Add only the fractions: 1 6/9.'"),
    ],
    youdo=[
        dict(stars=1, prompt="Add 1 1/8 + 5/8.", svg=pic(mbar(8, 9, 5), E(M(1, 1, 8), "+", (5, 8), "=", M(None, None, 8))), work="", a="1 6/8"),
        dict(stars=1, prompt="Add 1 2/5 + 2/5.", svg=pic(mbar(5, 7, 2), E(M(1, 2, 5), "+", (2, 5), "=", M(None, None, 5))), work="", a="1 4/5"),
        dict(stars=1, prompt="Add 2 + 3/4.", svg=pic(mbar(4, 8, 3, h=32), E("2", "+", (3, 4), "=", M(None, None, None))), work="", a="2 3/4"),
        dict(stars=2, prompt="Shade the bars. Add 2 4/8 + 3/8.", svg=pic(cbar(8, [], n=3, h=32, w=340, gap=10, write=True), E(M(2, 4, 8), "+", (3, 8), "=", M(None, None, 8), fs=30)),
             work="", a="2 7/8"),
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
    "Warm-up": """<h4>Warm-up</h4><p>Students do one side: ★ Try this or ★★ Challenge. 4 minutes. Rotate: place value, add, times, money.</p>""",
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
<h4>Show call</h4><p>Whitney's 1 2/5 + 1/5 = 4/5. “What mistake has Whitney made?” (Whitney added the whole to the numerator; 1 3/5.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (one side) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“The denominators are the same, so I add the numerators.” · “I can partition ___ into ___ and ___.”</p><h4>Support</h4><p>Fraction strips and a number line.</p>""",
}
L["warm_guide"] = _gd(point="Warm-up is review, not new learning. Students choose one side.", tier2="Read the ★ questions aloud. Have real dimes and nickels for the money row.")
L["learn_guide"] = _gd(point="Keep the whole; add only the fractions; regroup when the fractions make a whole.", ell="Pre-teach 3 words only: mixed number, partition, improper fraction. Say “one and two sixths”.",
                       student="“The denominators are the same, so I add the numerators.” · “I can partition ___ into ___ and ___.”",
                       tier2="Model before procedure: lay fraction strips so students see the whole stay and the fractions combine.")
for p, g in zip(L["prereq"], [
    _gd(point="A mixed number is a whole and a fraction.", say="“Split 3 2/5 into a whole and a fraction.”",
        ell="Point to the 3 and say “whole”, point to 2/5 and say “fraction”. Frame: “3 2/5 is 3 and 2/5.”",
        tier2="Give 3 whole fraction strips and 2 fifth pieces; students push the wholes to one side and the fifths to the other.",
        watch="Writing 3 and 5, or 32 and 5. Response: “The whole is the big number. The fraction keeps its top and bottom.”",
        stuck="Gate: run the TA pre-teach part-whole model before the lesson."),
    _gd(point="Add same-denominator fractions (Step 11).", say="“Which number stays the same?”",
        ell="Pre-teach “numerator” (top) and “denominator” (bottom) with a point. Frame: “2 fifths + 2 fifths = 4 fifths.”",
        tier2="Shade 2 then 2 more on one fifths strip and count the shaded parts.",
        watch="Writing 4/10 (adding the denominators). Response: “The parts are still fifths. Only count how many.”"),
    _gd(point="Improper to mixed: 7/5 = 1 2/5.", say="“5 fifths make 1 whole. 2 fifths more.”",
        ell="Teach the gesture: hands round a circle for “1 whole”. Frame: “7 fifths is 1 whole and 2 fifths.”",
        tier2="Count fifths on a number line past 1, or fill one fifths strip and put the extra 2 on a second strip.",
        watch="Writing 1 7/5 or 2/5. Response: “Take 5 fifths out to make the whole. What is left?”"),
]): p["guide"] = g
for p, g in zip(L["ido"], [
    _gd(point="Fraction + whole: the fraction sits next to the whole.", say="“1 whole and 2 fifths.”",
        ell="Say “1 and 2 fifths”, students echo twice. Stress the word “and”.",
        tier2="Hold up one full strip and 2 fifth pieces; place them side by side, do not stack them.",
        watch="Writing 3/5 (adding 1 to the numerator). Response: “The 1 is a whole bar, not a fifth.”"),
    _gd(point="Fraction + mixed number, no crossing: keep the whole.", say="“Keep the 1. Add the sevenths.”", student="“1 3/7 + 3/7 = 1 6/7.”",
        ell="Point to the whole bar: “keep”; point to the sevenths: “add”. Choral: “Keep the whole. Add the fractions.”",
        tier2="Cover the whole bar with a card so only the sevenths show; add 3 + 3, then uncover the whole.",
        watch="Writing 4/7 or 1 6/14. Response: “Did the whole change? Are the parts still sevenths?”"),
    _gd(point="Crossing a whole: start on the mixed number; partition the fraction.", say="“2 more eighths make 3. Then 3 more.”", student="“I can partition 5/8 into 2/8 and 3/8.”",
        ell="Pre-teach “partition” with a hand chop: split 5 eighths into two jumps. Students repeat the stem.",
        tier2="Keep the number line visible; jump with a finger and say each eighth aloud.",
        watch="Leaving 2 11/8. Response: “11 eighths is more than 1 whole. Make the next whole first.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="Keep the 3 wholes; add the eighths.", say="“How many whole bars? Keep them.”",
        ell="Partners say the stem together: “The denominators are the same, so I add the numerators.”",
        tier2="Cover the 3 full bars; students count only the coloured eighths on the last bar.",
        watch="Adding 3 to the numerator (8/8). Response: “The 3 is 3 whole bars. Keep them.”"),
    _gd(point="Keep the whole; add the fifths.", say="“What stays the same?”",
        ell="Frame: “The ___ stays the same. I add ___ fifths and ___ fifths.” Cold call, then choral.",
        tier2="Forced choice: “Does the whole change: yes or no?” Then count 1 fifth + 3 fifths on the bar.",
        watch="Writing 4/5 (dropping the whole). Response: “Where did the 1 whole go? Write it first.”"),
    _gd(point="Partition 6/7 into 3/7 and 3/7 to reach 2.", say="“How many sevenths to get to 2?”",
        ell="Frame on the board: “I can partition 6/7 into ___ and ___.” Partners rehearse it before writing.",
        tier2="Use the bars: fill the second bar first, then put the leftover sevenths on the next bar.",
        watch="One big jump that miscounts across the whole. Response: “Stop at 2 first. How many jumps are left?”",
        stuck="Use the bars: fill the second bar first."),
    _gd(point="Spot the error: the whole was added to the numerator.", student="“Whitney is wrong. The 1 is a whole. 1 4/9 + 2/9 = 1 6/9.”",
        ell="Pre-teach “correct” and “wrong” with thumbs up and down. Frame: “Whitney is ___ because ___.”",
        tier2="Build 1 4/9 with strips, add 2 ninths, and compare with Whitney's 7/9.",
        watch="Agreeing with Whitney. Response: “What does the 1 mean in 1 4/9? Is it 1 ninth or 1 whole?”",
        reveals="Understands the whole in a mixed number."),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="Bars: keep the whole, add the eighths.",
        steps="1. “Keep the whole”: write 1. 2. Add the numerators: 1 + 5. 3. Keep the denominator 8. 4. Write 1 6/8.",
        tell="“Look at the blue whole bar. It stays. Only add the eighths.”",
        ell="Point to “whole” and “eighths” on the bar. Frame: “1 and ___ eighths.”",
        tier2="Count the yellow parts onto the blue.",
        watch="Writing 6/8 and losing the whole. Response: “Is the full bar still there? Write the 1.”"),
    _gd(point="Bars: keep the whole, add the fifths.",
        steps="1. “Keep the whole”: write 1. 2. Add 2 + 2 = 4. 3. Keep fifths. 4. Write 1 4/5.",
        tell="“Same as before: keep the whole, add the fifths. Check the bottom number stays 5.”",
        ell="Partner whisper: “1 and 4 fifths.” Then write.",
        tier2="Cover the whole bar and count only the fifths that are shaded.",
        watch="Writing 1 4/10. Response: “The parts are still fifths. Keep the 5.”"),
    _gd(point="Whole + fraction.",
        steps="1. Write the whole: 2. 2. Write the fraction next to it: 3/4. 3. Read it: “2 and 3 quarters.”",
        tell="“There is nothing to add to the 2. Just put the fraction next to it.”",
        ell="Say “2 and 3 quarters” together; point to “and” in the answer.",
        tier2="Two full quarter strips and 3 quarter pieces on the table; say it as you place them.",
        watch="Writing 5/4 or 2/4. Response: “The 2 is 2 whole bars. Keep it as a whole.”"),
    _gd(point="★★ Shade 2 4/8, then 3/8 more.",
        steps="1. Shade 2 full bars. 2. Shade 4 eighths on the third bar. 3. Shade 3 more eighths. 4. Count: 2 and 7 eighths.",
        tell="“A whole bar is all 8 parts. Shade 2 whole bars first.”",
        ell="Point to “shade” and do the colouring gesture. Frame: “I shaded ___ bars and ___ eighths.”",
        tier2="Shade 2 full bars first.",
        watch="Shading 4 parts per bar. Response: “2 means 2 whole bars. Colour every part of them.”"),
    _gd(point="★★ Number line across a whole: 2 3/9.",
        steps="1. Put a finger on 1 7/9. 2. Jump 2 ninths to 2. 3. Jump the last 3 ninths. 4. Write 2 3/9.",
        tell="“Start on 1 7/9, not 0. Stop at 2, then keep jumping.”",
        ell="Frame: “I can partition 5/9 into 2/9 and 3/9.” Rehearse with a partner first.",
        tier2="Draw each jump as an arc and count the arcs out loud; stop at 5.",
        watch="Starting at 0. Response: “Put your finger on 1 7/9 first. Jump from there.”", reveals="Starts on the mixed number and regroups."),
    _gd(point="★★ 3/6 + 5/6 = 8/6 = 1 2/6, so 5 2/6.",
        steps="1. “Keep the whole”: 4. 2. Add the fractions: 3/6 + 5/6 = 8/6. 3. 6/6 is 1 whole: 8/6 = 1 2/6. 4. 4 + 1 2/6 = 5 2/6.",
        tell="“Watch out: your fraction may be more than 1 whole. Change it and add the whole on.”",
        ell="Teach “more than 1 whole”: top bigger than bottom. Frame: “8/6 is 1 whole and ___ sixths.”",
        tier2="Two sixths strips: fill the first with 6 sixths, put the extra 2 on the second.",
        watch="Leaving 4 8/6. Response: “Is 8/6 more than 1 whole? Make the whole and add it to the 4.”", reveals="Converts the improper part."),
    _gd(point="★★★ Improve Tiny's answer: 5 13/10 = 6 3/10.", student="“13 tenths is 1 whole and 3 tenths.”",
        steps="1. Look at 13/10. 2. “10 tenths make 1 whole.” 3. 13/10 = 1 3/10. 4. 5 + 1 3/10 = 6 3/10.",
        tell="“Tiny's answer is not wrong, but the fraction is too big. Make a whole out of it.”",
        ell="Pre-teach “improve”: make it better. Frame: “Tiny can write ___ because 13/10 = ___.”",
        tier2="Give 13 tenth pieces; build a full strip of 10 and count what is left.",
        watch="Writing 5 3/10 (dropping the new whole). Response: “Where did the whole from 13/10 go?”",
        reveals="Regrouping. Skip if overloaded."),
    _gd(point="★★★ The equals sign can come first.",
        steps="1. Read it as “What is the same as 2 5/8 + 7/8?” 2. Add the eighths: 12/8. 3. 12/8 = 1 4/8. 4. 2 + 1 4/8 = 3 4/8.",
        tell="“The box is on the left. Do the adding on the right, then write the answer in the box.”",
        ell="Teach “equals” = “is the same as”. Students read the sentence aloud using those words.",
        tier2="Rewrite it the usual way on a whiteboard first: 2 5/8 + 7/8 = box.",
        watch="Thinking the box must be on the right, or writing 2 5/8. Response: “The = sign means is the same as. What is 2 5/8 + 7/8?”", reveals="Reads = as “the same as”."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="Add a fraction to a mixed number, no crossing.",
        ell="Read the problem aloud once. Point to “add”. Students may say the answer to themselves first.",
        tier2="Fraction strips stay on the table; no adult prompting.",
        watch="Writing 9/10 or 2 9/20. Note who drops the whole or adds denominators.",
        reveals="Keeps the whole: 2 9/10."),
    _gd(point="Cross a whole on the number line.",
        ell="Point to “number line” and “start”. Students can say “Start on 1 4/5” in their head before jumping.",
        tier2="The number line is on the sheet; allow a finger to jump. Do not prompt the partition.",
        watch="Writing 1 7/5. Note it; that student needs the regrouping step again.",
        reveals="Students who write 1 7/5 need the regrouping step again tomorrow."),
]): p["guide"] = g
