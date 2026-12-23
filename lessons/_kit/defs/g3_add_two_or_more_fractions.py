"""G3 · Add two or more fractions.
Sources: WRM Y4 Spring Block 3 (Fractions) Step 11 teaching slides, worksheet, TA pre-teach and TA worksheet,
true or false, answers, and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn (defs/_g3_fractions.py):
one bar per sum with each addend in its own color, fraction part-whole models, a fraction number line and
stacked-fraction equations with write-in boxes, large and uncluttered for SPED/ELL."""
import svg
from lessons import BOX, SBOX, lines, yes_no, choices, _gd
from lessons import notes_svg
from defs._cc_b2 import finish
from defs._g3_fractions import cbar, pwf, fnl, eqm, col, row, barsm, says, M

E = lambda *items, fs=34: eqm(list(items), fs=fs)
pic = lambda *s: col(*s, gap=14)
RECT = svg._svg(260, 150, '<rect x="20" y="20" width="220" height="110" fill="#cfe3f5" stroke="#222" stroke-width="3"/>')

L = dict(
    id="G3_Add_two_or_more_fractions", warm_h=30, check_h=48,
    tools=["numberline", "grid", "counters", "dots"],
    grade="Grade 3",
    title="Add two or more fractions",
    ican="I can add fractions with the same denominator.",
    ccss="3.NF.A.1, 4.NF.B.3",
    wrm="WRM Year 4 · Spring Block 3 · Step 11",
    student_intro="In this lesson we will add 2 or 3 fractions with the same denominator.",
    warm4=[
        dict(q='<p class="big">8 × 4 =</p>', a="32", slide="8 × 4 = ___", strand="Multiply", when="fluency", calc=True),
        dict(q=f'Write the amount in dirhams.<div class="vis">{notes_svg([1, 1], w=150, h=78)}</div><p class="frame">QR 2 = {BOX} dirhams</p>', a="200 dirhams",
             slide="QR 2 = ___ dirhams", strand="Money", when="last term", calc=False),
        dict(q='<p class="big">475 + 238 =</p>', a="713", slide="475 + 238 = ___", strand="Add and subtract", when="last month", calc=True),
        dict(q=f'Count the right angles.<div class="vis">{RECT}</div><p class="frame">{BOX} right angles</p>', a="4",
             slide="How many right angles does a rectangle have?", strand="Shapes", when="last term", calc=False),
    ],
    prereq=[
        dict(q=f'Count in fifths.<div class="vis">{E((1, 5), ",", (2, 5), ",", (None, 5), ",", (None, 5), fs=40)}</div>', a="3/5, 4/5", slide="Count in fifths: 1/5, 2/5, ___, ___"),
        dict(q=f'Count the parts.<div class="vis">{barsm(7, 2, w=280, h=44)}</div><p class="frame">{SBOX} equal parts</p><p class="frame">{SBOX} shaded</p>', a="7 equal parts, 2 shaded (2/7)", slide="How many equal parts? How many are shaded?"),
        dict(q=f'Is this more than 1 whole?<div class="vis">{E((6, 5), fs=44)}</div>{choices(["Yes", "No"])}', a="Yes (5/5 = 1, then 1/5 more)", slide="Is 6/5 more than 1 whole?"),
    ],
    intro=dict(
        vocab=[("numerator", "how many parts (add these)"), ("denominator", "parts in one whole (stays the same)"), ("mixed number", "wholes and a fraction")],
        svg=pic(cbar(7, [2, 4]), E((2, 7), "+", (4, 7), "=", (6, 7))),
        rule="Same denominator: add the numerators. Keep the denominator.",
        stem="When the denominators are the same, I add the numerators.",
    ),
    ido=[
        dict(prompt="Add 2/7 + 4/7. Shade both on one bar.", svg=pic(cbar(7, [2, 4]), E((2, 7), "+", (4, 7), "=", (None, 7))), work="", a="6/7",
             notes="SAY: '2 sevenths plus 4 sevenths.' Shade 2 parts yellow, then 4 more parts blue ON THE SAME BAR. Count: 6 sevenths. SAY: 'The parts are still sevenths. I add the numerators: 2 + 4 = 6. The denominator stays 7.'"),
        dict(prompt="Add three fractions: 4/8 + 1/8 + 2/8.", svg=pic(cbar(8, [4, 1, 2]), E((4, 8), "+", (1, 8), "+", (2, 8), "=", (None, None))), work="", a="7/8",
             notes="SAY: 'Three fractions, all eighths. Add all the numerators: 4 + 1 + 2 = 7. 7 eighths.' Point to the three colors on one bar. ASK: 'Did the denominator change?' (No.)"),
        dict(wide=True, prompt="Add 3/5 + 3/5 + 2/5. Is the answer more than 1?", svg=pic(cbar(5, [3, 3, 2], w=380, h=50), E((3, 5), "+", (3, 5), "+", (2, 5), "=", (None, 5), "=", M(None, None, None))),
             work="", a="8/5 = 1 3/5. Yes, it is more than 1.",
             notes="THINK ALOUD: '3 + 3 + 2 = 8. 8 fifths.' The first bar fills: 'That is 5 fifths, 1 whole.' 3 fifths spill onto the next bar. SAY: '8/5 is the same as 1 and 3/5.' Write both."),
    ],
    wedo=[
        dict(prompt="Complete the part-whole model.", svg=pwf((6, 9), [(2, 9), None]), work=f'<p class="frame">2/9 + {BOX} = 6/9</p>', a="4/9",
             notes="ASK: 'The whole is 6 ninths. One part is 2 ninths. What is the other part?' Partners count on from 2 to 6: 4 ninths."),
        dict(prompt="Add 2/5 + 4/5.", svg=pic(cbar(5, [2, 4]), E((2, 5), "+", (4, 5), "=", (None, 5), "=", M(None, None, None))), work="", a="6/5 = 1 1/5",
             notes="ASK: 'How many fifths make 1 whole?' (5). Shade 2, then 4 more: the bar fills and 1 fifth goes on the next bar. Partners say: '6/5 is the same as 1 and 1/5.'"),
        dict(wide=True, prompt="Start at 4/9. Count on 8 ninths.", svg=pic(fnl(9, 2, start=4, jump=8, write_end=True, w=600), E((4, 9), "+", (8, 9), "=", (None, 9), fs=36)),
             work="", a="12/9 (= 1 3/9)",
             notes="Put a finger on 4/9 (the blue dot). Count each jump aloud: '5 ninths, 6 ninths … 12 ninths.' ASK: 'Where is 1 whole?' (9/9). '12/9 is 1 and 3/9.'"),
        dict(prompt="Tariq says 4/10 + 5/10 = 9/20. Is Tariq correct?", svg=says("Tariq", [(4, 10), "+", (5, 10), "=", (9, 20)], w=300),
             work=yes_no() + f'<p class="frame">4/10 + 5/10 = {BOX}</p>', a="No. 4/10 + 5/10 = 9/10. Tariq added the denominators.",
             notes="ASK: 'What size are the parts?' (tenths). 'Do they change when we add?' (No.) SAY: 'Tariq added the denominators. The parts are still tenths: 9/10.'"),
    ],
    youdo=[
        dict(stars=1, prompt="Add 1/5 + 2/5.", svg=pic(cbar(5, [1, 2]), E((1, 5), "+", (2, 5), "=", (None, None))), work="", a="3/5"),
        dict(stars=1, prompt="Add 3/8 + 3/8.", svg=pic(cbar(8, [3, 3]), E((3, 8), "+", (3, 8), "=", (None, None))), work="", a="6/8"),
        dict(stars=1, prompt="Complete the part-whole model.", svg=pwf(None, [(2, 7), (2, 7)]), work="", a="4/7"),
        dict(stars=2, prompt="Add 4/11 + 4/11 + 6/11.", svg=pic(cbar(11, [4, 4, 6], w=396, h=40), E((4, 11), "+", (4, 11), "+", (6, 11), "=", (None, 11), "=", M(None, None, None), fs=28)),
             work="", a="14/11 = 1 3/11"),
        dict(stars=2, prompt="What could the missing numerators be? Find two ways.", svg=pic(E((None, 4), "+", (None, 4), "=", (9, 4)), E((None, 4), "+", (None, 4), "=", (9, 4))),
             work="", a="Any two numbers that add to 9: e.g. 4/4 + 5/4, 2/4 + 7/4, 1/4 + 8/4"),
        dict(stars=2, prompt="Omar says 3/4 + 3/4 = 6/8. Is Omar correct?", svg=says("Omar", [(3, 4), "+", (3, 4), "=", (6, 8)], w=300),
             work=yes_no() + f'<p class="frame">3/4 + 3/4 = {BOX}</p>', a="No. 3/4 + 3/4 = 6/4 (= 1 2/4). Omar added the denominators."),
        dict(stars=3, prompt="Mariam walks 5/8 km. Yusuf walks 7/8 km. Noor walks 3/8 km. How far do they walk altogether?",
             svg=E((5, 8), "+", (7, 8), "+", (3, 8), "=", (None, 8), "=", M(None, None, None), fs=30), work=f'<p class="frame">They walk {BOX} km.</p>',
             a="15/8 km = 1 7/8 km"),
        dict(stars=3, prompt="Complete.", svg=E((5, 7), "+", (None, 7), "+", (5, 7), "=", "2"), work="", a="4/7 (5 + 4 + 5 = 14, and 14/7 = 2)"),
    ],
    exit=[
        dict(wide=True, prompt="Add 3/8 + 1/8.", svg=E((3, 8), "+", (1, 8), "=", (None, None)), work="", a="4/8"),
        dict(wide=True, prompt="Add 3/5 + 4/5. Write it as a mixed number too.", svg=E((3, 5), "+", (4, 5), "=", (None, 5), "=", M(None, None, None), fs=30), work="", a="7/5 = 1 2/5"),
    ],
)

# ---------- Guide D (Y4 Spr B3 Step 11), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y4 · Spring · Block 3 · Step 11 · Add two or more fractions"
L["guide_url"] = "https://drive.google.com/file/d/1zUIzD5Uo0Xi1wyV5SBaPSoFsGEMX14li/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>To add fractions with the same denominator, add the numerators and keep the denominator: “When the denominators are the same, to add the fractions I add the numerators.”</p>
<div class="dnm"><b>Do not miss:</b> the denominator names the size of the parts. It does not get added (1/3 + 1/3 = 2/3, not 2/6). Shade both amounts on ONE bar, not two wholes.</div>
<h4>Key model</h4><p>One bar (or number line) and a part-whole model: one whole split into equal parts.</p>
<h4>Avoid</h4><p>Different denominators; insisting on simplifying.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: multiply facts, money, add 3-digit numbers, shapes.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Count in unit fractions: 1/5, 2/5, 3/5, 4/5.</li><li>Denominator = number of equal parts: 7 parts, 2 shaded.</li><li>Improper fractions: 6/5 is more than 1.</li></ul>
<div class="dnm"><b>Gate:</b> if a student thinks the parts change size when you add, stay here. Fold two identical strips into quarters; shade 1/4 on each; combine to show 1/4 + 1/4 = 2/4 of one whole (instructional assistant pre-teach).</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>numerator</b> = how many parts (add these)</li><li><b>denominator</b> = parts in one whole (stays the same)</li><li><b>mixed number</b> = wholes and a fraction</li></ul>
<h4>Teacher words</h4><ul><li>“Are the denominators the same? Why does that matter?”</li><li>“The parts are the same size, so I just count them.”</li><li>“Add the numerators. Does the denominator change? No.”</li><li>“Is your answer greater than 1? How many whole ones?”</li></ul>
<h4>Routine</h4><p>Read it, shade one bar, count the parts, say it, write it. Say the unit: “2 sevenths”, not “2 over 7”.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Unit-fraction language: “2 sevenths + 4 sevenths = 6 sevenths”.</li><li>Model on one bar, then write 2/7 + 4/7 = 6/7.</li><li>State the rule: add the numerators, keep the denominator.</li><li>Three fractions on one bar (4/8 + 1/8 + 2/8).</li><li>Past 1: 8/5 = 1 3/5.</li></ol>
<h4>Watch for</h4><ul><li><b>Adding denominators:</b> “The parts stay sevenths. Only count how many.”</li><li><b>Two bars as two wholes:</b> shade both on one bar.</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A shades or points; partner B says “___ ninths + ___ ninths = ___ ninths”; swap.</p>
<h4>Watch for</h4><ul><li><b>Leaving 12/9 stuck:</b> “How many ninths make 1? 9/9 = 1, so 12/9 = 1 3/9.”</li><li><b>Miscounting on the number line:</b> count each jump aloud, not the marks.</li></ul>
<h4>If stuck</h4><p>Use smaller numerators (1/5 + 2/5), then return.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep fraction strips on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: add two same-denominator fractions within 1 on one model. Leave three-fraction sums past 1 and the ★★★ problems until the rule is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>3/8 + 1/8 = 4/8. Shows: adds numerators, keeps the denominator.</li><li>3/5 + 4/5 = 7/5 = 1 2/5. Shows: adding past 1 and converting to a mixed number.</li></ul>
<h4>Show call</h4><p>Tariq: “3/9 + 2/9 = 5/18.” “Is Tariq correct? How do you know?” (No: the parts are still ninths, so 5/9.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: the 4 warm-up boxes and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stem</h4><p>“When the denominators are the same, I add the numerators.”</p><h4>Support</h4><p>Fraction strips and colored pencils for shading.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    ell="Point to the key word in each box: “times”, “dirhams”, “plus”, “right angles”.",
    tier2="Read the boxes aloud. Have a multiplication chart, play QR 1 notes, base ten blocks and a paper corner to test right angles.",
    watch="Students who write 2 dirhams for QR 2. Response: “QR 1 is 100 dirhams. How many dirhams in QR 2?”")
L["learn_guide"] = _gd(intro="In this lesson we will add 2 or 3 fractions with the same denominator.", point="Same-size parts: add how many parts, keep the part size. The denominator names the size of the parts, so it does not change when we add.", ell="Pre-teach 3 words only: numerator, denominator, mixed number. Say the unit: “2 sevenths”.",
                       student="“When the denominators are the same, I add the numerators.” Rehearse: choral, partner, on your own.",
                       tier2="Model before procedure: shade on one bar before writing anything. Keep the bar visible.")
for p, g in zip(L["prereq"], [
    _gd(intro="In this problem we count in fifths.",
        point="Count in unit fractions: each count adds 1 more fifth, the part size stays fifths.", say="“1 fifth, 2 fifths, 3 fifths…”",
        ell="Choral count with a clap on each fifth. Frame: “After 2 fifths comes ___ fifths.”",
        tier2="Count along a fifths strip, pointing.",
        watch="Writing 3/6, 4/7 (changing the denominator). Response: “We are counting fifths. The bottom stays 5.”"),
    _gd(intro="In this problem we count the equal parts and the shaded parts.",
        point="The denominator is the number of equal parts in one whole.", say="“How many equal parts? How many shaded?”",
        ell="Point: “denominator = bottom = parts in the whole.”",
        tier2="Give a strip folded into 7; students touch and count every part, then the shaded ones.",
        watch="Writing 2/5 (counting only the unshaded parts as the bottom). Response: “Count all the parts for the bottom number.”",
        stuck="Gate: fold a strip into 7; shade 2; name it 2/7."),
    _gd(intro="In this problem we find out if 6/5 is more than 1 whole.",
        point="An improper fraction is more than 1.", say="“How many fifths make 1? So is 6/5 more than 1?”",
        ell="Pre-teach “more than” and “whole” with a gesture: hands wide for more. Frame: “6/5 is more than 1 because ___.”",
        tier2="Show 5/5 = 1 whole bar, then 1 fifth more.",
        watch="Saying No because 6 and 5 are close. Response: “5 fifths fill one bar. Is there any left over?”"),
]): p["guide"] = g
for p, g in zip(L["ido"], [
    _gd(intro="In this problem we add 2/7 + 4/7 on one bar.",
        point="Add on one bar: 2/7 + 4/7 = 6/7.", say="“2 sevenths + 4 sevenths = 6 sevenths.”", student="“The denominators are the same, so I add the numerators.”",
        ell="Chorus the unit words with the bar.",
        tier2="Shade on a real sevenths strip in two colors before writing the numbers.",
        watch="Writing 6/14 (adding denominators). Response: “Count the parts on the bar. Are there 14?”"),
    _gd(intro="In this problem we add 3 fractions: 4/8 + 1/8 + 2/8.",
        point="Three fractions: add all the numerators.", say="“4 + 1 + 2 = 7. 7 eighths.”",
        ell="Point to each “+” and say “plus”. Frame: “4 eighths plus 1 eighth plus 2 eighths is ___ eighths.”",
        tier2="One color per fraction on the same bar.",
        watch="Adding only the first two. Response: “Touch each fraction as you add it.”"),
    _gd(intro="In this problem we add 3/5 + 3/5 + 2/5. The answer is more than 1.",
        point="Totals past 1: 8/5 = 1 3/5.", say="“5 fifths make 1 whole. 3 fifths more.”", student="“8/5 is the same as 1 and 3/5.”",
        ell="Teach “the same as” with a two-hand balance gesture; students repeat the stem.",
        tier2="Fill one fifths strip fully, then move the leftover fifths onto a second strip.",
        watch="Stopping at 8/5 without the mixed number. Response: “Is 8/5 more than 1? How many wholes?”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="In this problem we find the missing part in a part-whole model.",
        point="Part-whole: the whole is the total.", say="“2 ninths and what make 6 ninths?”",
        ell="Partners say the stem together.",
        tier2="Count on with fingers from 2 to 6 ninths; the fingers raised are the missing part.",
        watch="Writing 4/18 or 8/9. Response: “The whole is 6/9. The parts must be smaller.”"),
    _gd(intro="In this problem we add 2/5 + 4/5 and write a mixed number.",
        point="Add past 1: 6/5 = 1 1/5.", say="“How many fifths make 1 whole?”",
        ell="Frame: “6/5 is the same as 1 and ___ fifth.” Choral, then partners.",
        tier2="Forced choice: “Is 6/5 more or less than 1?”",
        watch="Writing 6/10. Response: “The parts are fifths. Keep the 5.”"),
    _gd(intro="In this problem we count on 8 ninths on a number line.",
        point="Number line: start at the first fraction and count on.", say="“Start at 4/9. 5 ninths, 6 ninths … 12 ninths.”",
        ell="Students say each jump aloud in unit words: “5 ninths, 6 ninths…”.",
        tier2="Draw each of the 8 jumps as an arc and tally them under the line.",
        watch="Counting marks, not jumps. Response: “Count the jumps. The first jump lands on 5/9.”",
        stuck="Use a 0 to 1 line in fifths first."),
    _gd(intro="In this problem we check Tariq's answer.",
        point="Spot the error: adding denominators.", student="“Tariq is wrong. The parts are still tenths, so 9/10.”",
        ell="Pre-teach “correct”. Frame: “Tariq is not correct because ___.”",
        tier2="Shade 4/10 and 5/10 on one tenths strip and count: are there 20 parts?",
        watch="Agreeing because 10 + 10 = 20. Response: “Did the parts get smaller? No, they are still tenths.”",
        reveals="Whether the student sees the denominator as the part size."),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="Add 1/5 + 2/5. Use the bar.",
        point="1 fifth + 2 fifths = 3 fifths. The parts stay fifths, so only the number of parts changes.",
        steps="1. Are the denominators the same? Yes, fifths. 2. Add the numerators: 1 + 2 = 3. 3. Keep the 5. 4. Write 3/5.",
        tell="“Look at the bottom numbers first. If they match, add only the top numbers.”",
        ell="Frame: “1 fifth plus 2 fifths is ___ fifths.” Say it before writing.",
        tier2="Shade 1 part, then 2 more; count.",
        watch="Writing 3/10. Response: “Count the parts in the bar. Still 5.”"),
    _gd(intro="Add 3/8 + 3/8. Use the bar.",
        point="3 eighths + 3 eighths = 6 eighths. The bar still has 8 equal parts, so the denominator stays 8.",
        steps="1. Check the denominators: both 8. 2. Add 3 + 3 = 6. 3. Keep the 8. 4. Write 6/8.",
        tell="“The bottom number tells you the size of the parts. It does not change.”",
        ell="Partner whisper: “3 eighths plus 3 eighths is 6 eighths.”",
        tier2="Count the shaded parts on the bar with a finger, then write the number.",
        watch="Writing 6/16. Response: “Are there 16 parts on the bar?”"),
    _gd(intro="Find the whole in the part-whole model.",
        point="The two parts join to make the whole: 2 sevenths + 2 sevenths = 4 sevenths.",
        steps="1. Find the two parts: 2/7 and 2/7. 2. Add the numerators: 2 + 2. 3. Keep sevenths. 4. Write 4/7 in the whole.",
        tell="“The two parts go together to make the whole at the top.”",
        ell="Point to “part” and “whole” in the model. Frame: “The parts are ___ and ___. The whole is ___.”",
        tier2="Lay 2 seventh pieces and 2 more in two piles, then push them together.",
        watch="Writing 4/14. Response: “The parts are sevenths, so the whole is in sevenths.”"),
    _gd(intro="Add 3 fractions. Write a mixed number.",
        point="★★ Three fractions past 1: 14/11 = 1 3/11.",
        steps="1. Add all three numerators: 4 + 4 + 6 = 14. 2. Keep elevenths: 14/11. 3. 11/11 is 1 whole. 4. 14/11 = 1 3/11.",
        tell="“Add all three. Then check: is the top bigger than the bottom? Then it is more than 1.”",
        ell="Frame: “14/11 is the same as 1 and ___ elevenths.”",
        tier2="Use the two bars: the first bar is 1 whole.",
        watch="Adding only two numerators (8/11). Response: “Touch each fraction. Did you add all three?”",
        reveals="Adds three numerators and regroups."),
    _gd(intro="Find 2 missing numerators. Find 2 ways.",
        point="★★ Missing numerators: any pair that makes 9.",
        steps="1. The denominators are all 4. 2. Find two numbers that add to 9. 3. Write them on top. 4. Find a different pair for the second way.",
        tell="“The bottom numbers are done. You only need two top numbers that make 9.”",
        ell="Frame: “___ + ___ = 9, so ___/4 + ___/4 = 9/4.”",
        tier2="Give 9 counters to split into two groups; each split is an answer.",
        watch="Changing the denominator (e.g. 4/8 + 5/8). Response: “The bottom numbers stay 4. Only the top numbers make 9.”", reveals="Understands that only numerators add."),
    _gd(intro="Check Omar's answer.",
        point="★★ Omar's error: adding denominators.", student="“Omar is wrong. 3/4 + 3/4 = 6/4.”",
        steps="1. Check the denominators: both quarters. 2. Add the numerators: 3 + 3 = 6. 3. Keep quarters: 6/4. 4. Compare with Omar's 6/8.",
        tell="“Look at Omar's bottom number. Should it change when you add?”",
        ell="Frame: “Omar is not correct because the parts are still ___.”",
        tier2="Shade 3/4 on one quarter strip and 3/4 on another; count quarters, not eighths.",
        watch="Agreeing with Omar. Response: “Are the parts quarters or eighths?”",
        reveals="Value of the denominator."),
    _gd(intro="Add 3 walks. Write the total in km.",
        point="★★★ Add three distances: 15/8 km = 1 7/8 km.",
        steps="1. Write the three fractions: 5/8 + 7/8 + 3/8. 2. Add the numerators: 15. 3. 15/8 km. 4. 8/8 is 1 km, so 1 7/8 km.",
        tell="“Put together: add all three. Check if your answer is more than 1 km.”",
        ell="Pre-teach “altogether” (add them all) and “km” (kilometer). Frame: “They walk ___ km.”",
        tier2="Draw two bars of eighths.",
        watch="Adding only two walks, or writing 15/24. Response: “Who walks? Add all three. The parts stay eighths.”",
        reveals="Applies the rule in context. Skip if overloaded."),
    _gd(intro="Find the missing fraction. The total is 2.",
        point="★★★ 2 wholes = 14/7, so the missing part is 4/7.",
        steps="1. Change 2 into sevenths: 14/7. 2. Add what you know: 5 + 5 = 10. 3. 10 + ? = 14. 4. The missing part is 4/7.",
        tell="“The answer is 2 wholes. First work out how many sevenths make 2.”",
        ell="Frame: “2 wholes is ___ sevenths.” Point to the 2 and say “2 wholes”.",
        tier2="“How many sevenths make 2?” (14).",
        watch="Writing 2/7 (treating 2 as a numerator). Response: “2 is 2 whole bars. How many sevenths is that?”",
        reveals="Reasons about wholes as fractions."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="Add 3/8 + 1/8.",
        point="Add the numerators, keep the denominator: the parts are still eighths.",
        ell="Read the problem aloud once; point to “add”.",
        tier2="Fraction strips on the table; no adult prompting.",
        watch="Writing 4/16. Note it; that student still adds denominators.",
        reveals="Students who write 4/16 still add denominators: reteach with one bar tomorrow."),
    _gd(intro="Add 3/5 + 4/5. Write a mixed number too.",
        point="Add past 1 and write a mixed number.",
        ell="Point to “mixed number” on the word wall before students start.",
        tier2="Allow a fifths strip to fill one whole; no adult prompting.",
        watch="Stopping at 7/5, or writing 1 7/5. Note who cannot regroup.",
        reveals="Adds past 1 and converts: 7/5 = 1 2/5."),
]): p["guide"] = g

finish(L, {})

# R7 (page cap: the last I Do is taught on the slides only)
L["ido"][-1]["sheet"] = False

# R7 (page cap: I Do 2 is taught on the slides only too)
L["ido"][1]["sheet"] = False

# ---------- 27 Nov gap fix: warm-up box notes, a support card and tools on every problem (defs/_g3gap.py)
from defs._g3gap import done, S, W, wmul, wadd, FB, NL, MON, SH  # noqa: E402
from defs._yb24 import fword as _fw  # noqa: E402


def _fr(n, d):
    return f"{n}/{d}"


def fadd(nums, d, who=None):
    """support card: add fractions with denominator d on one bar (and a second bar past 1)."""
    t = sum(nums); bars = -(-t // d)
    plus = " + ".join(_fr(n, d) for n in nums)
    con = [f"Fold paper strips into {d} equal parts.", f"Shade {nums[0]} parts" + "".join(f", then {n} more in a new color" for n in nums[1:]) + ".",
           f"Count all the shaded parts: {t}. Each part is still 1/{d}."]
    if t > d: con.append(f"{d} parts fill 1 whole strip. {t - d} parts go on the next strip: {t // d} {_fr(t % d, d)}." if t % d else f"{t} parts fill {t // d} whole strips.")
    vis = [f"Draw a bar with {d} equal parts" + (f" and a second bar" if bars > 1 else "") + ".", f"Shade {plus} in different colors.", f"Count the shaded parts: {_fr(t, d)}."]
    return S(con, vis, f"“The parts stay the same size. Add how many parts.”",
             [FB(d, t, bars=bars), NL(0, bars, den=d, labels="all", marks=[_fr(t, d)])], who)


done(L, warm=[
    wmul(8, 4),
    W("In this box we change riyals to dirhams.", ["100 dirhams make QR 1.", "QR 2 is 2 lots of 100 dirhams.", "QR 2 = 200 dirhams."],
      "QR 1 = 100 dh, so QR 2 = 200 dh.", "Frame: “QR 2 is ___ dirhams.”", "Show 2 play QR 1 notes. Swap each for 2 coins of 50 dh.",
      "Writing 2 dirhams. Response: “QR 1 is 100 dirhams. How many dirhams in QR 2?”", [MON([1, 1], [])],
      S(["Put 2 play QR 1 notes on the table.", "Swap each note for 100 dh in coins (2 coins of 50 dh).", "Count the coins: 50, 100, 150, 200."],
        ["Draw 2 notes. Write 100 dh under each.", "100 + 100 = 200."], "“Each riyal is 100 dirhams.”", [MON([1, 1], []), MON([], [50, 50, 50, 50])])),
    wadd(475, 238),
    W("In this box we count the right angles in a rectangle.", ["Find each corner.", "Test each corner with a paper square corner.", "4 right angles."],
      "Every corner of a rectangle is a right angle.", "Frame: “A rectangle has ___ right angles.”", "Give a paper corner to test each corner.",
      "Writing 2 or 0. Response: “Touch each corner. Test it with the paper corner.”", [SH("rectangle", show=("angles",))],
      S(["Fold a paper corner (a right angle).", "Put it in each corner of a book. It fits 4 times."], ["Draw the rectangle. Draw a small square in each corner.", "Count the small squares: 4."],
        "“A right angle is a square corner. A rectangle has 4.”", [SH("rectangle", show=("angles",))])),
], sup={
    "prereq": [
        S(["Fold a strip into 5 equal parts.", "Touch each part and count: 1 fifth, 2 fifths, 3 fifths, 4 fifths."], ["Draw a 0 to 1 number line in fifths.", "Write each fifth under its mark."],
          "“Count in fifths. The bottom number stays 5.”", [NL(0, 1, den=5, labels="all"), FB(5, 4)]),
        S(["Fold a strip into 7 equal parts. Shade 2.", "Count all the parts: 7. Count the shaded parts: 2."], ["Draw the bar. Write a number in each part: 1 to 7.", "Circle the shaded parts: 2."],
          "“7 equal parts in the whole. 2 are shaded.”", [FB(7, 2)]),
        S(["Fold 2 strips into 5 parts.", "Shade all 5 parts of the first strip: 1 whole.", "Shade 1 more part on the second strip: more than 1."],
          ["Draw a 0 to 2 number line in fifths.", "Mark 6 fifths: it is past 1."], "“5 fifths make 1 whole. 6 fifths is more.”", [FB(5, 6, bars=2), NL(0, 2, den=5, labels="all", marks=["6/5"])]),
    ],
    "ido": [fadd([2, 4], 7), fadd([4, 1, 2], 8), fadd([3, 3, 2], 5)],
    "wedo": [
        S(["Fold a strip into 9 parts. Shade 6 parts: the whole is 6/9.", "Cover 2 parts with a hand: 2/9.", "Count the parts still showing: 4/9."],
          ["Draw a bar of 6 ninths. Ring 2 ninths.", "Count the ninths not ringed."], "“2 ninths and how many ninths make 6 ninths?”", [FB(9, 6), NL(0, 1, den=9, labels="all", marks=["2/9", "6/9"])]),
        fadd([2, 4], 5),
        S(["Put a counter on 4/9 on a floor number line in ninths.", "Jump 8 times. Say each ninth: 5 ninths … 12 ninths.", "9/9 is 1 whole. 3 more ninths."],
          ["Draw a 0 to 2 number line in ninths. Start at 4/9.", "Draw 8 jumps. Mark where you land."], "“Count the jumps, not the marks.”",
          [NL(0, 2, den=9, labels="all", marks=["4/9", "12/9"]), FB(9, 12, bars=2)]),
        S(["Fold a strip into 10 parts. Shade 4, then 5 more.", "Count the shaded parts: 9. Count all the parts: still 10."], ["Draw one tenths bar. Shade 4 and 5 in 2 colors.", "There are 10 parts, not 20: 9/10."],
          "“The parts are still tenths. Only the number of parts adds.”", [FB(10, 9)]),
    ],
    "youdo": [
        fadd([1, 2], 5), fadd([3, 3], 8),
        S(["Fold a strip into 7 parts. Shade 2, then 2 more.", "Count the shaded parts: 4/7. That is the whole of the model."], ["Draw the part-whole model with a bar under it.", "Shade 2 sevenths and 2 sevenths. Count."],
          "“The 2 parts join to make the whole.”", [FB(7, 4)]),
        fadd([4, 4, 6], 11),
        S(["Take 9 counters. Split them into 2 groups.", "Each group is a top number. Try 4 and 5, then 2 and 7."], ["Draw 2 bars in quarters, 9 quarters in all.", "Draw a line to split the 9 quarters into 2 parts."],
          "“The bottom numbers stay 4. Two top numbers make 9.”", [FB(4, 9, bars=3), NL(0, 3, den=4, labels="all", marks=["9/4"])]),
        S(["Fold 2 strips into quarters. Shade 3 on each.", "Count the quarters: 6. Are they eighths? No."], ["Draw a 0 to 2 number line in quarters.", "Jump 3 quarters, then 3 more: 6/4."],
          "“The parts are still quarters, so the answer is 6 quarters.”", [FB(4, 6, bars=2), NL(0, 2, den=4, labels="all", marks=["6/4"])]),
        fadd([5, 7, 3], 8),
        S(["Fold 2 strips into 7 parts: 14 parts make 2 wholes.", "Shade 5, then 5 more: 10 parts.", "Count the parts left to fill 2 wholes: 4."],
          ["Draw 2 bars in sevenths. Shade 5 and 5.", "Count the white parts: 4/7."], "“2 wholes is 14 sevenths. What is missing?”", [FB(7, 14, bars=2), NL(0, 2, den=7, labels="all", marks=["10/7", "2"])]),
    ],
    "exit": [fadd([3, 1], 8), fadd([3, 4], 5)],
})

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 3 CCSS: Adding fractions is Grade 4 (4.NF.B.3a)."
