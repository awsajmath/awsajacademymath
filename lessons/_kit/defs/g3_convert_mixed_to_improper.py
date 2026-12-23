"""G3 · Convert mixed numbers to improper fractions.
Sources: WRM Y4 Spring Block 3 (Fractions) Step 7 teaching slides, worksheet, answers, TA pre-teach, TA worksheet,
true or false and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn as svg: whole bars of the same
length cut into equal parts (count the parts in the wholes, then add the extra parts), a number line in quarters
with whole numbers above and improper fractions below, and the stem sentence written out step by step.
Pitched at the Year 4 step: bar models first, then the stem, then 'multiply the wholes by the denominator'."""
from lessons import SBOX, BOX, choices, yes_no, lines, _gd as _gd_old  # noqa: F401
from defs._yb18 import gd as _gd, upgrade, Wm, wq, calc as wcalc
from defs._yb24 import finish as yfinish
from lessons import coins_svg
import svg as SV
from defs._w09_g3g4 import M, nl, xeq, bubble, strack, row, col, R, C1, C2, C3
from defs._g4_fractions_b import fbars

B = lambda rows, unit=110, h=50, write=False: fbars(rows, unit=unit, h=h, gap=12, fs=30, bgap=10, write=write)
CV = lambda w, n, d, fs=36: xeq([M(w, n, d), "=", (None, d)], fs=fs, write=True)


def stem(plural, single=None):
    """The WRM stem sentence, cut to 2 frame lines (the equation under the bars takes the final answer)."""
    more = single or plural
    return (f'<p class="frame">The whole number is {BOX} That is {BOX} {plural}.</p>'
            f'<p class="frame">{BOX} + {BOX} more {more} = {BOX} {plural}</p>')


def qline(top=None, boxes=(), arrows=None, w=600, fs=26):
    """0 to 4 in quarters: whole numbers above, improper fractions (4/4, 8/4, 12/4, 16/4) under the wholes."""
    return nl(4, 0, 4, w=w, fs=fs, top={0: "0", 4: "1", 8: "2", 12: "3", 16: "4"},
              marks={0: "0", 4: (4, 4), 8: (8, 4), 12: (12, 4), 16: (16, 4)}, boxes=boxes, arrows=arrows)


L = dict(
    id="G3_Convert_mixed_numbers_to_improper_fractions", warm_h=30, check_h=48,
    tools=["grid", "numberline", "multchart", "counters"],
    grade="Grade 3",
    title="Convert mixed numbers to improper fractions",
    ican="I can count all the equal parts to change a mixed number into an improper fraction.",
    ccss="3.NF.A.1, 4.NF.B.3.B",
    wrm="WRM Year 4 · Spring Block 3 · Step 7",
    warm_domains=["Place value", "Add and subtract", "Time", "Money"],
    warm=[
        dict(low=dict(q=f'<p class="big">463 = 400 + {SBOX} + 3</p>', a="60", slide="463 = 400 + ___ + 3"),
             high=dict(q=f'What number is 7 hundreds and 15 ones?<p class="big">{SBOX}</p>', a="715", slide="What number is 7 hundreds and 15 ones?")),
        dict(low=dict(q=f'<p class="big">46 + 37 = {SBOX}</p>', a="83", slide="46 + 37 = ___"),
             high=dict(q=f'<p class="big">412 − 175 = {SBOX}</p>', a="237", slide="412 − 175 = ___")),
        dict(low=dict(q=f'Quarter past 9.<p class="big">9:{SBOX}</p>', a="15", slide="Quarter past 9 = 9:___"),
             high=dict(q=f'The minute hand points to 8. It is<p class="big">2:{SBOX}</p>', a="40", slide="The minute hand points to 8. It is 2:___")),
        dict(low=dict(q=f'3 quarters (25¢ each).<p class="big">{SBOX} ¢</p>', a="75¢", slide="3 quarters = ___ cents"),
             high=dict(q=f'2 quarters and 4 dimes.<p class="big">{SBOX} ¢</p>', a="90¢", slide="2 quarters and 4 dimes = ___ cents")),
    ],
    prereq=[
        dict(q=f'How many fifths in 1 whole? {B([R(5, 5, lab=None)], unit=200, h=40)}<p class="frame">{SBOX} fifths</p>', a="5",
             slide="How many fifths in 1 whole?"),
        dict(q=f'Count in 3s. {strack(["3", "6", "9", None, None], cw=64, ch=56, fs=28)}', a="12, 15", slide="Count in 3s: 3, 6, 9, ___, ___"),
        dict(q=f'Circle the mixed number.{choices(["7/4", "1 3/4"])}', a="1 3/4", slide="Which is the mixed number: 7/4 or 1 3/4?"),
    ],
    intro=dict(
        vocab=[("mixed number", "a whole number and a fraction"),
               ("improper fraction", "the top is the same as or greater than the bottom"),
               ("convert", "write the same amount a different way")],
        svg=col(B([R(4, 5, nb=2, lab=None)], unit=150, h=50), xeq([M(1, 1, 4), "=", (4, 4), "+", (1, 4), "=", (5, 4)], fs=34), gap=8),
        rule="Count the parts in all the wholes. Then add the extra parts. The denominator stays the same.",
        stem="Each whole is worth ___ quarters. All the wholes are worth ___. Adding the extra parts, altogether there are ___.",
    ),
    ido=[
        dict(prompt="Same bar, two names. Write 1 2/3 as an improper fraction.",
             svg=col(B([R(3, 5, nb=2, lab=None)], unit=150, h=50), CV(1, 2, 3), gap=8), a="1 2/3 = 5/3",
             notes="SAY: 'This is 1 whole and 2 thirds: 1 2/3.' Point to the first bar: 'Each whole is 3 thirds.' Count every shaded part: 1, 2, 3, 4, 5. 'There are 5 thirds: 5/3. Same bar, two names.'"),
        dict(prompt="Write each whole number as quarters.",
             svg=B([R(4, 4, nb=1, lab="box"), R(4, 8, nb=2, fill=C2, lab="box"), R(4, 12, nb=3, fill=C3, lab="box")], unit=110, h=44, write=True),
             a="1 = 4/4, 2 = 8/4, 3 = 12/4",
             notes="SAY: 'Each whole is worth 4 quarters.' Count on in 4s: 4, 8, 12. 'So 2 wholes are 8 quarters: 2 × 4 = 8.' Show the pattern: 'I can multiply the whole number by the denominator.'"),
        dict(prompt="Convert 3 4/5. Say the stem.",
             svg=col(B([R(5, 19, nb=4, lab=None)], unit=110, h=48), CV(3, 4, 5), gap=8),
             a="3 wholes = 15 fifths. 4 more fifths. 15 + 4 = 19. So 3 4/5 = 19/5.",
             notes="THINK ALOUD: 'The whole number is 3. Each whole is worth 5 fifths. 3 wholes: 5, 10, 15 fifths (3 × 5 = 15). There are 4 more fifths. 15 + 4 = 19. So the improper fraction is 19/5.' Point to the 4 extra parts: 'Don't forget these.'"),
    ],
    wedo=[
        dict(prompt="Use the stem to convert 2 3/6.",
             svg=col(B([R(6, 15, nb=3, lab=None)], unit=120, h=48), CV(2, 3, 6), gap=8),
             work=stem("sixths"), a="2 wholes = 12 sixths. 3 more sixths. 12 + 3 = 15. So 2 3/6 = 15/6.",
             notes="Partner A says the whole number and counts the wholes in 6s (6, 12). Partner B adds the extra parts (12 + 3 = 15). Both say the full stem. ASK: 'Did the denominator change?' (No, still sixths.)"),
        dict(wide=True, prompt="Use the number line to convert 1 3/4.", svg=qline(arrows={7: M(1, 3, 4)}, w=620), work=CV(1, 3, 4, fs=32),
             a="1 3/4 = 7/4",
             notes="Point to 1 on top and 4/4 below: 'Same point.' Count on 3 quarters from 4/4: 5/4, 6/4, 7/4. 'Land on the mark.' 1 3/4 = 7/4."),
        dict(prompt="Convert 2 1/3. Talal says 3/3. Ahmed says 6/3. Who is right?",
             svg=col(row(bubble("Talal", [M(2, 1, 3), "=", (3, 3)], fs=34), bubble("Ahmed", [M(2, 1, 3), "=", (6, 3)], fs=34), gap=24),
                     B([R(3, 7, nb=3, lab=None)], unit=100, h=44), gap=10),
             work=choices(["Talal", "Ahmed", "Neither"]) + f'<p class="frame">2 1/3 = {BOX}</p>',
             a="Neither. 2 wholes = 6 thirds, add 1 more third: 7/3.",
             notes="ASK: 'What did Talal do?' (Added 2 + 1.) 'Each whole is 3 thirds, not 1.' 'What did Ahmed do?' (2 × 3 = 6.) 'Ahmed found the wholes but forgot the extra third.' Count the bars: 3, 6, 7. 7/3."),
        dict(prompt="True or false? The missing numerator is 16 every time.",
             svg=row(xeq([M(2, 4, 6), "=", (None, 6)], fs=28), xeq([M(5, 1, 3), "=", (None, 3)], fs=28), xeq([M(3, 1, 5), "=", (None, 5)], fs=28), gap=30),
             work=choices(["True", "False"]), a="True. 16/6, 16/3 and 16/5.",
             notes="Split the class: each table does one. 2 × 6 + 4 = 16. 5 × 3 + 1 = 16. 3 × 5 + 1 = 16. SAY: 'Same numerator, different denominators: they are different amounts.'"),
    ],
    youdo=[
        dict(stars=1, prompt="Write the mixed number and the improper fraction.", svg=col(B([R(3, 8, nb=3, lab=None)], unit=120, h=50),
             xeq([M(None, None, 3), "=", (None, 3)], fs=36, write=True), gap=10), a="2 2/3 = 8/3"),
        dict(stars=1, prompt="Write each whole number as an improper fraction.",
             svg=col(row(xeq(["4 =", (None, 4)], fs=34), xeq(["8 =", (None, 2)], fs=34), gap=50),
                     row(xeq(["3 =", (None, 5)], fs=34), xeq(["5 =", (None, 6)], fs=34), gap=50), gap=6),
             a="16/4, 16/2, 15/5, 30/6"),
        dict(stars=1, prompt="Use the stem to convert 2 1/4.", svg=col(B([R(4, 9, nb=3, lab=None)], unit=110, h=46), CV(2, 1, 4), gap=8),
             work=stem("quarters", "quarter"), a="2 wholes = 8 quarters. 1 more quarter. 8 + 1 = 9. So 2 1/4 = 9/4."),
        dict(stars=2, wide=True, prompt="Use the number line to convert.", svg=qline(w=640),
             work=f'{row(CV(2, 2, 4, fs=32), CV(3, 3, 4, fs=32), gap=60)}', a="2 2/4 = 10/4, 3 3/4 = 15/4"),
        dict(stars=2, prompt="Convert 3 1/6. Multiply, then add.",
             svg=col(row(xeq(["3 × 6 =", "box"], fs=30), xeq(["box", "+ 1 =", "box"], fs=30), gap=40), CV(3, 1, 6, fs=32), gap=4),
             a="3 × 6 = 18, 18 + 1 = 19, so 3 1/6 = 19/6"),
        dict(stars=2, prompt="Complete. What do you notice?",
             svg=col(xeq([M(4, 2, 3), "=", (14, 3)], fs=30), row(xeq([M(5, 2, 3), "=", (None, 3)], fs=30), xeq([M(6, 2, 3), "=", (None, 3)], fs=30), gap=40), gap=4),
             work=f'<p class="frame">The numerator goes up by {BOX}</p>', a="17/3, 20/3. 1 more whole adds 3 thirds: up by 3."),
        dict(stars=3, prompt="Dhiyab knows this fact. Use it to convert.", svg=bubble("Dhiyab", [M(4, 5, 8), "=", (37, 8)], fs=30),
             work=f'{row(xeq([M(4, 4, 8), "=", (None, 8)], fs=32, write=True), xeq([M(5, 5, 8), "=", (None, 8)], fs=32, write=True), gap=40)}',
             a="4 4/8 = 36/8 (1 less eighth). 5 5/8 = 45/8 (1 more whole = 8 more eighths)."),
        dict(stars=3, prompt="Find a missing improper fraction. Convert both mixed numbers first.",
             svg=xeq([M(3, 5, 7), "&lt;", (None, 7), "&lt;", M(5, 2, 7)], fs=34, write=True),
             a="3 5/7 = 26/7 and 5 2/7 = 37/7, so any of 27/7 to 36/7, e.g. 30/7"),
    ],
    exit=[
        dict(wide=True, work="", prompt="Convert 2 3/5 to an improper fraction. Count the parts in the wholes, then add.",
             svg=row(B([R(5, 13, nb=3, lab=None)], unit=120, h=50), CV(2, 3, 5), gap=30),
             a="10/5 + 3/5 = 13/5"),
        dict(wide=True, work="", prompt="Talal says 3 1/4 = 5/4. Is Talal right? Write the correct improper fraction.",
             svg=row(bubble("Talal", [M(3, 1, 4), "=", (5, 4)], fs=30), CV(3, 1, 4), gap=40),
             a="No. 3 wholes = 12 quarters, + 1 = 13/4"),
    ],
)
L["exit"][1]["work"] = yes_no()

# ---------- Guide D (Y4 Spr B3 Step 7), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y4 · Spring · Block 3 · Step 7 · Convert mixed numbers to improper fractions"
L["guide_url"] = "https://drive.google.com/file/d/1cq1ach9lfyn9IHCQbSRXbxoRnr8xigRX/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>A mixed number and an improper fraction can name the same amount. Count the parts in all the wholes, then add the extra parts: “Each whole is worth ___. All the wholes are worth ___. Adding the extra parts, altogether there are ___.”</p>
<div class="dnm"><b>Do not miss:</b> wholes → parts (whole × denominator), then ADD the fractional part: 2 3/5 = 10/5 + 3/5 = 13/5.</div>
<h4>Key model</h4><p>Bar model and number line; times tables for the wholes.</p>
<h4>Avoid</h4><p>A bare “× then add” rule with no picture. Students only memorize it.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>Students do one side: ★ Try this or ★★ Challenge. 4 minutes. Rotate: place value, add and subtract, time, money.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Parts in 1 whole: 5 fifths.</li><li>Count in the denominator: 3, 6, 9, 12, 15.</li><li>Mixed number or improper fraction: 1 3/4 is mixed.</li></ul>
<div class="dnm"><b>Gate:</b> if students cannot say how many parts are in 2 or 3 wholes, stay here. Run the instructional assistant pre-teach: bar models, 3 4/5 → 19/5 and 2 1/4 → 9/4, touch counting every part.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>mixed number</b> = a whole number and a fraction</li><li><b>improper fraction</b> = top the same as or greater than the bottom</li><li><b>convert</b> = write the same amount a different way (the amount does not change)</li></ul>
<h4>Teacher words</h4><ul><li>“What is the whole number? What is the fraction part?”</li><li>“How many parts in 1 whole? In all the wholes?”</li><li>“Now add the extra parts. Don't forget them.”</li></ul>
<h4>Routine</h4><p>Read it, model it (split each whole, count the parts), say the stem, solve it, check it. Rehearse: choral, partner, alone.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Same bar, two names: 1 2/3 = 5/3.</li><li>Whole numbers as quarters: 1 = 4/4, 2 = 8/4, 3 = 12/4 (multiply the whole by the denominator).</li><li>The full stem: 3 4/5 = 15/5 + 4/5 = 19/5.</li></ol>
<h4>Watch for</h4><ul><li><b>Adds whole + numerator (3 4/5 = 7/5):</b> “Each whole is 5 fifths, not 1.”</li><li><b>Forgets the fractional part (15/5):</b> point to the last parts: “How many more?”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A counts the parts in the wholes, partner B adds the extra parts. Both say the stem.</p>
<h4>Watch for</h4><ul><li><b>Talal (2 + 1 = 3/3):</b> “Each whole is 3 thirds.”</li><li><b>Ahmed (2 × 3 = 6/3):</b> “You found the wholes. Now add the extra part.”</li><li><b>Number line:</b> “Count the jumps, not the marks.”</li></ul>
<h4>If stuck</h4><p>Smaller numbers first (1 1/4), times table square on the table.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Fraction strips, a 0 to 4 number line and a times table square on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: count parts in the wholes, add the fractional part, say the stem. Leave the ★★★ problems (Dhiyab, missing number) until the bar method is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>2 3/5 = 10/5 + 3/5 = 13/5. Shows: wholes → parts, then add.</li><li>Talal, 3 1/4 = 5/4: No, 13/4. Shows: can justify the correct conversion.</li></ul>
<h4>Show call</h4><p>Talal (3 + 2 = 5/4) and Ahmed (3 × 2 = 6/4) for 3 1/4: “What did each get wrong? What is correct?” (13/4.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (one side) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stem</h4><p>“The whole number is ___. That is ___ fifths. There are ___ more fifths. ___ + ___ = ___. So the improper fraction is ___.”</p><h4>Support</h4><p>Fraction strips, cubes, a number line and a times table square.</p>""",
}
L["warm_guide"] = _gd(point="Warm-up is review, not new learning. Students choose one side.",
                      tier2="Read the ★ questions aloud. Have real quarters and dimes and a clock face on the table.")
L["learn_guide"] = _gd(point="Count the parts in all the wholes, then add the extra parts. The denominator stays the same.",
                       ell="Pre-teach 3 words: mixed number, improper fraction, convert. Gesture “convert”: turn a card over, same card.",
                       student="“Each whole is worth ___ quarters. All the wholes are worth ___. Adding the extra parts, altogether there are ___.” Rehearse: choral, partner, alone.",
                       tier2="Model before rule: lay fraction strips and touch count every part. Keep the bar up while students convert.")
for p, g in zip(L["prereq"], [
    _gd(point="The denominator is the parts in 1 whole.", say="“How many equal parts in this whole?”",
        ell="Frame: “There are 5 fifths in 1 whole.” Chorus it.", tier2="Touch and count each part.",
        watch="Saying 1 (one bar). Response: “Count the parts, not the bar.”"),
    _gd(point="Count in the denominator to find the parts in the wholes.", say="“3, 6, 9… what comes next?”",
        ell="Choral count with a clap on each 3.", tier2="Times table square: read down the 3 column.",
        watch="Counting on by 1 (10, 11). Response: “Jump 3 each time.”",
        stuck="Gate: if counting in 3s, 4s and 5s is not secure, give the times table square for the whole lesson."),
    _gd(point="Know which is the mixed number.", say="“Which one has a whole number and a fraction?”",
        ell="Point to the whole number and say “whole”, the fraction and say “part”.", tier2="Forced choice: hold up each card, thumbs up or down.",
        watch="Circling 7/4 because the top is big. Response: “A mixed number has a whole number in front.”"),
]): p["guide"] = g
for p, g in zip(L["ido"], [
    _gd(point="Same bar, two names: 1 2/3 = 5/3.", say="“Count every shaded third.”", student="“1 2/3 is the same as 5/3.”",
        ell="Point to “mixed number” and “improper fraction” on the vocab card as you say each name.",
        tier2="Fraction strips: lay 1 whole and 2 thirds, then count the pieces.",
        steps="1. Count the parts in 1 whole: 3. 2. Count all shaded parts: 5. 3. Write 5/3.",
        watch="Writing 5/6 (all parts as the bottom). Response: “The bottom is the parts in ONE whole.”"),
    _gd(point="Whole numbers as fractions: whole × denominator.", say="“Each whole is worth 4 quarters. 2 wholes?”",
        student="“2 wholes are 8 quarters. 2 = 8/4.”",
        ell="Frame: “___ wholes are ___ quarters.” Partners take turns per row.", tier2="Count on in 4s on fingers: 4, 8, 12.",
        steps="1. Parts in 1 whole: 4. 2. Count the bars in 4s. 3. Write over 4.",
        watch="Writing 2/4 for 2 wholes. Response: “2 is the wholes. Count the quarters.”"),
    _gd(point="The full stem: 3 4/5 = 15/5 + 4/5 = 19/5.", say="“The whole number is 3. That is 15 fifths. Now the extra parts.”",
        student="“3 wholes are 15 fifths. 4 more fifths. 15 + 4 = 19. 19/5.”",
        ell="Echo each line of the stem. Point to each box as you say it.", tier2="Cover the last bar, count the wholes in 5s, uncover and add 4.",
        steps="1. Whole number: 3. 2. 3 × 5 = 15 fifths. 3. Add 4 more: 19. 4. Write 19/5.",
        watch="Writing 7/5 (3 + 4). Response: “Each whole is 5 fifths, not 1.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="Stem with sixths: 12 + 3 = 15, so 15/6.", say="“How many sixths in 2 wholes?”",
        student="“2 wholes are 12 sixths. 3 more sixths. 15/6.”",
        ell="Partners say alternate lines of the stem.", tier2="Count on in 6s with a times table square.",
        watch="Writing 12/6 (forgot the extra parts). Response: “You found the wholes. Now add the extra parts.”"),
    _gd(point="Count on from a whole on the number line: 1 3/4 = 7/4.", say="“Find 1. Below it is 4/4. Count on 3 quarters.”",
        student="“4/4, 5/4, 6/4, 7/4. 1 3/4 is 7/4.”",
        ell="Point up (whole numbers) and down (improper fractions). Frame: “It is the same point.”",
        tier2="Jump a finger along each quarter and say the fraction.",
        steps="1. Find 1 on top. 2. Read 4/4 below it. 3. Count on 3 jumps. 4. Write 7/4.",
        watch="Counting the tick marks, not the jumps (6/4). Response: “Count the jumps between the marks.”"),
    _gd(point="Spot both errors: Talal adds, Ahmed forgets the extra part.", say="“What did Talal do? What did Ahmed do?”",
        student="“Neither. 2 wholes are 6 thirds, plus 1 more is 7/3.”",
        ell="Frame: “Talal is wrong because ___. Ahmed is wrong because ___.”", tier2="Point to the bars: count all the shaded thirds.",
        watch="Choosing Ahmed (6/3 looks right). Response: “6/3 is exactly 2. Where is the 1/3?”"),
    _gd(point="Different mixed numbers can have the same numerator.", say="“Check each one: multiply, then add.”",
        student="“True. 2 × 6 + 4 = 16, 5 × 3 + 1 = 16, 3 × 5 + 1 = 16.”",
        ell="Forced choice first: “True or false?” Then “because ___.”", tier2="Give each student one to check with a bar sketch.",
        watch="Thinking 16/6, 16/3 and 16/5 are equal. Response: “Same top, different parts. Sixths are smaller than thirds.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="Read both names from the bars: 2 2/3 = 8/3.",
        steps="1. Count the full bars: 2. 2. Count the extra thirds: 2. 3. Count all the shaded thirds: 8. 4. Write 2 2/3 = 8/3.",
        tell="“Full bars are the whole number. Count every shaded part for the top.”",
        ell="Frame: “There are 2 wholes and 2 more thirds.”", tier2="Number each shaded part as you count.",
        watch="Writing 8/9 (all parts as the bottom). Response: “The bottom is the parts in ONE bar.”"),
    _gd(point="Whole numbers as fractions: whole × denominator.",
        steps="1. Look at the bottom: parts in 1 whole. 2. Multiply: whole × bottom. 3. Write the top.",
        tell="“4 wholes, 4 quarters in each: 4 × 4.”",
        ell="Frame: “___ wholes are ___ quarters.”", tier2="Times table square. Do 4 = 16/4 together first.",
        watch="Writing 4/4 for 4. Response: “4/4 is only 1 whole. 4 wholes is 16 quarters.”"),
    _gd(point="Use the stem with quarters: 2 1/4 = 9/4.",
        steps="1. Whole number: 2. 2. 2 × 4 = 8 quarters. 3. 1 more quarter: 8 + 1 = 9. 4. Write 9/4.",
        tell="“Say each line of the stem. Don't forget the extra quarter.”",
        ell="Whisper the stem to a partner before writing.", tier2="Cover the extra quarter, count the wholes in 4s, then uncover.",
        watch="Writing 8/4. Response: “Point to the last quarter. Did you add it?”"),
    _gd(point="★★ Count on from a whole on the number line.",
        steps="1. Find the whole number on top. 2. Read the fraction below it. 3. Count on the extra quarters. 4. Write it.",
        tell="“2 is 8/4. Count on 2 more jumps.”",
        ell="Frame: “2 is 8/4, so 2 2/4 is ___.”", tier2="Jump a finger along the jumps and say each quarter.",
        watch="Counting from 0 each time, or counting marks. Response: “Start at the whole. Count the jumps.”"),
    _gd(point="★★ Multiply, then add: 3 × 6 + 1 = 19, so 19/6.",
        steps="1. Multiply the whole by the denominator: 3 × 6 = 18. 2. Add the numerator: 18 + 1 = 19. 3. Keep the bottom: 19/6.",
        tell="“Multiply, then add. The bottom stays 6.”",
        ell="Students say each step: “Multiply, then add.”", tier2="Sketch 3 bars in sixths and 1 more sixth.",
        watch="Writing 18/6 or 10/6 (3 + 6 + 1). Response: “Each whole is 6 sixths. Then add the 1.”"),
    _gd(point="★★ Pattern: 1 more whole adds 3 thirds.",
        steps="1. Check 4 2/3 = 14/3. 2. 5 2/3: 5 × 3 + 2 = 17. 3. 6 2/3: 6 × 3 + 2 = 20. 4. Look: up by 3.",
        tell="“What changes each time? What stays the same?”",
        ell="Frame: “The numerator goes up by ___ because ___.”", tier2="Work out one, then add 3 for the next.",
        watch="Thinking it goes up by 1. Response: “1 more WHOLE, not 1 more part. A whole is 3 thirds.”"),
    _gd(point="★★★ Use a known fact: 1 less part = 1 less; 1 more whole = 8 more.", student="“4 4/8 is 1 eighth less: 36/8. 5 5/8 is 1 whole more: 45/8.”",
        steps="1. 4 4/8 has 1 eighth less than 4 5/8: 37 − 1 = 36. 2. 5 5/8 has 1 whole more: 37 + 8 = 45.",
        tell="“Compare with Dhiyab's number. What is different?”",
        ell="Frame: “It is 1 ___ less, so ___.”", tier2="Work it out with × then +, then compare with 37/8.",
        watch="Adding 1 for 1 more whole (38/8). Response: “1 whole is 8 eighths. Add 8.”",
        reveals="Understands what each part of the mixed number is worth."),
    _gd(point="★★★ Convert both ends first, then choose a top between them.", student="“3 5/7 is 26/7 and 5 2/7 is 37/7, so 30/7 works.”",
        steps="1. 3 5/7: 3 × 7 + 5 = 26. 2. 5 2/7: 5 × 7 + 2 = 37. 3. Pick a top between 26 and 37, over 7.",
        tell="“Write both mixed numbers as sevenths first.”",
        ell="Frame: “___ is between 26/7 and 37/7.”", tier2="Give the two conversions; student picks the number.",
        watch="Writing 26/7 or 37/7 (the ends). Response: “It must be bigger than 26/7 and smaller than 37/7.”",
        reveals="Uses conversion to compare. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="2 3/5 = 10/5 + 3/5 = 13/5.", reveals="Wholes → parts, then adds the fractional part.",
        ell="Read the question aloud. Stem on the board: “The whole number is ___. That is ___ fifths.”",
        tier2="The bar is on the page; let them count. No other help.",
        watch="Writing 10/5 (forgot the 3) or 5/5 (2 + 3). Note it: re-teach with the bar tomorrow."),
    _gd(point="Talal is wrong: 3 1/4 = 13/4.", reveals="Can justify the correct conversion, not just compute it.",
        ell="Read Talal's bubble aloud. Frame: “No, because each whole is ___ quarters.”",
        tier2="Read the yes or no question aloud. Times table square allowed.",
        watch="Writing 12/4 (forgot the 1). Note it: “You found the wholes, now add the extra part.”"),
]): p["guide"] = g


# ---------- Year build yb27 (25 Nov): spaced 4-box warm-up, student line, intro / steps / tools on every problem,
# the WHY (each whole is d parts, so wholes × d parts, then the extra parts), test formats (4-option choice, true or
# false, who is right), the two-step "convert both, then find between" problem gets a working grid (work=True).
# Teacher wording has no slash fractions (yfinish). ----------
MX = lambda w, n, d: {"k": "mixedfrac", "whole": w, "num": n, "den": d, "show": "mixed"}
FB = lambda d, shaded: {"k": "fractionbar", "den": d, "shaded": shaded}
NL4 = {"k": "numberline", "from": 0, "to": 4, "den": 4, "labels": "all"}

L["youdo"][5] = dict(stars=2, prompt="Circle the improper fraction equal to 5 2/3.",
                     work=choices(["7/3", "10/3", "17/3", "15/3"]), a="17/3")
L["youdo"][7]["work"] = True
L["youdo"][7]["multistep"] = True
L["youdo"][7]["prompt"] = ("1. Convert 3 5/7 and 5 2/7. 2. Write an improper fraction between them."
                           f'<p class="frame">{BOX} sevenths</p>')
L["youdo"][7].pop("svg", None)

# pictures with no write-in cells + the conversion as a large frame line (the sheet then sizes the bars by the cell,
# so two problems can share a row; the answer box is stacked: a box over the printed denominator)
from defs._yb18 import nc
FQ = lambda w, n, d: f'<p class="frame">{w} {n}/{d} = <span class="sfrac fbox"><span class="fn">{BOX}</span><span class="fd">{d}</span></span></p>'
BB = lambda d, tot, nb, unit=60, h=50: nc(B([R(d, tot, nb=nb, lab=None)], unit=unit, h=h))
L["prereq"][1].update(q=f'Count in 3s.<p class="big">9, 12, {SBOX}</p>', a="15", slide="Count in 3s: 9, 12, ___")
L["ido"][0].update(svg=BB(3, 5, 2, 90), work=FQ(1, 2, 3))
L["ido"][2].update(svg=BB(5, 19, 4, 64), work=FQ(3, 4, 5))
L["wedo"][0].update(prompt="Convert 2 3/6. Say the stem.", svg=BB(6, 15, 3, 72), work=FQ(2, 3, 6))
L["wedo"][1].update(work=FQ(1, 3, 4))
L["youdo"][2].update(prompt="Convert 2 1/4. Say the stem.", svg=BB(4, 9, 3, 70), work=FQ(2, 1, 4))
L["youdo"][3].update(work=FQ(2, 2, 4) + FQ(3, 3, 4))
L["exit"][0].update(svg=BB(5, 13, 3, 80), work=FQ(2, 3, 5))

FB_ = lambda n, d: f'<span class="sfrac fbox"><span class="fn">{n}</span><span class="fd">{d}</span></span>'
L["prereq"][0]["q"] = f'How many fifths in 1 whole? {nc(B([R(5, 5, lab=None)], unit=120, h=40))}<p class="big">{SBOX}</p>'
L["ido"][1].update(prompt="Write 2 and 3 as quarters.", svg=nc(B([R(4, 8, nb=2, fill=C2, lab=None), R(4, 12, nb=3, fill=C3, lab=None)], unit=80, h=46)),
                   work=f'<p class="frame">2 = {FB_(BOX, 4)} &nbsp; 3 = {FB_(BOX, 4)}</p>', a="2 = 8/4, 3 = 12/4")
L["youdo"][0].update(svg=nc(B([R(3, 8, nb=3, lab=None)], unit=90, h=50)), work=f'<p class="frame">{BOX} {FB_(BOX, 3)} = {FB_(BOX, 3)}</p>')
L["youdo"][6].update(work=FQ(4, 4, 8) + FQ(5, 5, 8))

WARM4 = [
    wcalc("8 × 4 =", "32", "Multiplication facts", "fluency"),
    Wm(wq("Complete.", None, "1 m = {B} cm"), "100", "1 m = ___ cm", "Measurement", "last term"),
    Wm(wq("Write the number.<br>4 thousands, 0 hundreds, 6 tens, 2 ones.", None, "{B}"), "4,062",
       "4 thousands, 0 hundreds, 6 tens, 2 ones = ___", "Place value", "last month"),
    wcalc("5,236 − 1,415 =", "3,821", "Subtraction (4-digit)", "last week"),
]
upgrade(L, {
    "prereq": [
        dict(intro="In this problem we count the fifths in 1 whole.", tools=[FB(5, 5)], steps=["Touch each part.", "Count: 1, 2, 3, 4, 5.", "Write 5."],
             point="The denominator tells how many equal parts make 1 whole: 5 fifths fill 1 bar."),
        dict(intro="In this problem we count in 3s.", tools=[{"k": "numberline", "from": 0, "to": 15, "labels": "all", "jumps": [[0, 3, "+3"], [3, 6, "+3"], [6, 9, "+3"], [9, 12, "+3"], [12, 15, "+3"]]}],
             steps=["Say 3, 6, 9, 12.", "Add 3 more to 12.", "Write 15."], point="Counting in 3s is how we count thirds in many wholes: 1 whole is 3 thirds, 2 wholes is 6 thirds."),
        dict(intro="In this problem we find the mixed number.", tools=[MX(1, 3, 4)], steps=["Look for a whole number in front.", "1 3/4 has a whole number.", "Circle 1 3/4."]),
    ],
    "ido": [
        dict(intro="In this problem one bar has two names.", tools=[MX(1, 2, 3)],
             point="Converting does not change the amount: the same shaded parts are 1 whole and 2 thirds, or 5 thirds."),
        dict(intro="In this problem we write whole numbers as quarters.", tools=[FB(4, 12), NL4],
             point="Each whole is 4 quarters, so 2 wholes is 2 groups of 4 = 8 quarters. That is why we can multiply the whole number by the denominator."),
        dict(intro="In this problem we convert 3 4/5 with the stem.", tools=[MX(3, 4, 5), {"k": "multchart"}],
             point="3 wholes are 3 groups of 5 fifths = 15 fifths. Then add the 4 extra fifths: 19 fifths. The denominator stays 5 because the parts are still fifths."),
    ],
    "wedo": [
        dict(intro="In this problem we convert 2 3/6 with the stem.", tools=[MX(2, 3, 6)],
             steps=["Each whole is 6 sixths.", "2 wholes: 6, 12 sixths.", "Add 3 more: 12 + 3 = 15.", "Write 15/6."]),
        dict(intro="In this problem we use the number line.", tools=[NL4],
             steps=["Find 1 on top. Below it is 4/4.", "Count on 3 quarters: 5/4, 6/4, 7/4.", "Write 7/4."],
             point="The number line shows both names at the same point: 1 3/4 and 7 quarters are the same distance from 0."),
        dict(intro="In this problem we check Talal and Ahmed.", tools=[MX(2, 1, 3)],
             steps=["Talal added 2 + 1: wrong.", "Ahmed did 2 × 3 = 6 but did not add the 1 third.", "2 wholes = 6 thirds, add 1: 7/3.", "Circle Neither."]),
        dict(intro="In this problem we decide if it is true or false.", tools=[MX(2, 4, 6), MX(5, 1, 3), MX(3, 1, 5)],
             steps=["2 × 6 + 4 = 16.", "5 × 3 + 1 = 16.", "3 × 5 + 1 = 16.", "All are 16: circle True."]),
    ],
    "youdo": [
        dict(intro="In this problem we read the bars two ways.", tools=[MX(2, 2, 3)]),
        dict(intro="In this problem we write whole numbers as fractions.", tools=[FB(4, 16), {"k": "multchart"}],
             point="A whole number is full bars: 4 wholes of quarters is 4 × 4 = 16 quarters."),
        dict(intro="In this problem we use the stem for 2 1/4.", tools=[MX(2, 1, 4)]),
        dict(intro="In this problem we use the number line.", tools=[NL4]),
        dict(intro="In this problem we multiply, then add.", tools=[MX(3, 1, 6), {"k": "multchart"}],
             point="3 × 6 counts the sixths in 3 wholes; + 1 adds the extra sixth."),
        dict(intro="In this problem we choose the right improper fraction.", tools=[MX(5, 2, 3)],
             point="Work it out, then circle: 5 wholes = 15 thirds, add 2 thirds = 17 thirds.",
             steps="1. Each whole is 3 thirds. 2. 5 wholes: 5 × 3 = 15 thirds. 3. Add 2 more: 17 thirds. 4. Circle 17/3.",
             tell="“Work it out first. Then find it in the list. Watch out for 7/3 and 15/3.”",
             ell="Frame: “5 wholes are ___ thirds. Add ___. That is ___ thirds.”", tier2="Draw 5 bars in thirds, or use the mixed number tool.",
             watch="Circling 7/3 (5 + 2) or 15/3 (forgot the 2 thirds). Response: “How many thirds in 1 whole? Did you add the extra parts?”"),
        dict(intro="In this problem we use a fact we know.", tools=[MX(4, 5, 8)]),
        dict(intro="In this problem we convert two numbers, then find one between.", tools=[MX(3, 5, 7), MX(5, 2, 7)],
             steps="1. 3 5/7: 3 × 7 = 21, + 5 = 26/7. 2. 5 2/7: 5 × 7 = 35, + 2 = 37/7. 3. Pick a numerator from 27 to 36 over 7. 4. Write it in the box.",
             tell="“Two steps. Convert both on the grid first. Then choose.”"),
    ],
    "exit": [
        dict(intro="In this problem we convert 2 3/5.", tools=[MX(2, 3, 5)],
             steps=["2 wholes = 10 fifths.", "Add 3 fifths: 13 fifths.", "Write 13/5."]),
        dict(intro="In this problem we check Talal.", tools=[MX(3, 1, 4)],
             steps=["3 wholes = 12 quarters.", "Add 1 quarter: 13 quarters.", "Circle No. Write 13/4."]),
    ],
}, WARM4, "In this lesson we will change mixed numbers into improper fractions. We count the parts in the wholes, then add the extra parts.",
   "Multiplication chart for 8 × 4; a meter stick; a place value chart for 4,062; the column grid for 5,236 − 1,415.",
   learn=dict(intro="In this part we learn 3 words: mixed number, improper fraction, convert.",
              point="Each whole is made of d equal parts, so the wholes give whole × d parts; the extra parts are added on. The amount stays the same, only the name changes."))
yfinish(L)

# R7 (page cap: the last I Do is taught on the slides only)
L["ido"][-1]["sheet"] = False

# R7 (page cap: I Do 2 is taught on the slides only too)
L["ido"][1]["sheet"] = False

# ---------- 27 Nov gap fix: warm-up box notes, a support card on every problem (defs/_g3gap.py)
from defs._g3gap import done, S, W, wmul, wsub, PV, FB, NL, MIX, MULT  # noqa: E402
from defs._yb24 import fword as _fw  # noqa: E402

PLU = {2: "halves", 3: "thirds", 4: "quarters", 5: "fifths", 6: "sixths", 7: "sevenths", 8: "eighths"}


def m2i(w, n, d, extra=None):
    """support card: mixed number w n/d to an improper fraction."""
    t = w * d + n; p = PLU[d]
    return S([f"Take {w} whole paper strip{'s' if w > 1 else ''} cut into {d} {p}, and {n} more {p if n > 1 else _fw(1, d).split(' ', 1)[1]}.",
              f"Count the {p} in the wholes: {w} × {d} = {w * d}.", f"Add the {n} more: {w * d} + {n} = {t}. So {w} {n}/{d} = {t}/{d}."],
             [f"Draw {w} bar{'s' if w > 1 else ''} in {d} parts, all shaded, and 1 bar with {n} parts shaded.", f"Write a number in every shaded part: 1 to {t}."],
             f"“Each whole is {d} {p}. Count all the {p}.”", [MIX(w, n, d, "improper"), FB(d, t, bars=w + 1)], extra)


done(L, warm=[
    wmul(8, 4),
    W("In this box we change 1 m to centimeters.", ["A meter stick has 100 small spaces.", "Each space is 1 cm.", "1 m = 100 cm."],
      "1 meter is 100 centimeters.", "Frame: “1 m is ___ cm.”", "Hold up a meter stick. Count the cm in tens.",
      "Writing 10. Response: “Count the tens on the meter stick: 10, 20 … 100.”", [{"k": "ruler", "unit": "cm", "length": 30}],
      S(["Lay a meter stick on the floor.", "Count the cm in tens: 10, 20 … 100."], ["Draw a long bar. Split it into 10 parts of 10 cm.", "10 × 10 = 100 cm."],
        "“1 meter is 100 centimeters.”", [{"k": "convert", "pair": "m-cm", "rows": [1, 2]}])),
    W("In this box we write 4 thousands, 0 hundreds, 6 tens, 2 ones.", ["Write each digit in its column.", "0 hundreds: write 0 to hold the place.", "4,062."],
      "A 0 holds an empty place.", "Frame: “The number is ___.”", "Build it with place value counters in a Th H T O chart.",
      "Writing 462. Response: “There are 0 hundreds. Write a 0 to hold the place.”", [PV(4062)],
      S(["Put 4 thousand counters, 0 hundreds, 6 tens and 2 ones in a chart.", "Read each column: 4, 0, 6, 2."], ["Draw the Th H T O chart. Write the digits.", "Write 0 in the empty column."],
        "“0 hundreds still needs a 0.”", [PV(4062)])),
    wsub(5236, 1415),
], sup={
    "prereq": [
        S(["Fold a strip into 5 equal parts.", "Count the parts: 5 fifths fill the whole."], ["Draw a bar in 5 parts. Shade all 5.", "Write 5/5 = 1."], "“5 fifths make 1 whole.”", [FB(5, 5)]),
        S(["Make towers of 3 cubes. Count in 3s as you add each tower.", "3, 6, 9, 12, 15."], ["Draw a number line. Jump in 3s from 0.", "Write where each jump lands."], "“Count on 3 each time.”",
          [NL(0, 15, 3, labels="all", jumps=[[0, 3, "+3"], [3, 6, "+3"], [6, 9, "+3"], [9, 12, "+3"], [12, 15, "+3"]])]),
        S(["Make 1 3/4 with 1 whole quarter strip and 3 more quarters.", "A mixed number has wholes and a fraction."], ["Draw 1 whole bar and 3 quarters.", "1 3/4 shows the whole. 7/4 counts only quarters."],
          "“A mixed number has a whole number and a fraction.”", [MIX(1, 3, 4)]),
    ],
    "ido": [
        m2i(1, 2, 3),
        S(["Take 3 strips cut into quarters.", "Count the quarters in each whole: 4, 8, 12.", "1 = 4/4, 2 = 8/4, 3 = 12/4."], ["Draw a 0 to 3 number line in quarters.", "Write the quarters under 1, 2 and 3."],
          "“Each whole is 4 quarters.”", [FB(4, 12, bars=3), NL(0, 4, den=4, labels="all")]),
        m2i(3, 4, 5, "Multiply, then add: 3 × 5 + 4 = 19."),
    ],
    "wedo": [
        m2i(2, 3, 6),
        S(["Make a floor line from 0 to 2 in quarters.", "Jump from 0 in quarters to 1 3/4. Count the hops: 7."], ["Draw the line. Write 4/4 under 1.", "Count on 3 quarters: 5/4, 6/4, 7/4."],
          "“Count the quarters from 0.”", [NL(0, 2, den=4, labels="all", marks=["7/4"])]),
        m2i(2, 1, 3, "Talal forgot the 2 wholes. Ahmed forgot the 1 more third."),
        S(["Make 2 4/6, 5 1/3 and 3 1/5 with strips.", "Count all the parts in each: 16, 16, 16."], ["Draw the bars for each one.", "2 × 6 + 4, 5 × 3 + 1, 3 × 5 + 1: all 16."],
          "“Wholes times parts, then add the extra parts.”", [MIX(2, 4, 6, "improper"), MIX(5, 1, 3, "improper"), MIX(3, 1, 5, "improper")]),
    ],
    "youdo": [
        m2i(2, 2, 3),
        S(["Take quarter strips: count 4 wholes in quarters: 16.", "Do the same for halves (8 wholes), fifths (3 wholes) and sixths (5 wholes)."], ["Draw the bars.", "Wholes × parts in each whole."],
          "“A whole number is a number of full strips.”", [FB(4, 16, bars=4), MULT(4, 4)]),
        m2i(2, 1, 4),
        S(["Make a floor line from 0 to 4 in quarters.", "Jump to 2 2/4: 10 jumps. Jump to 3 3/4: 15 jumps."], ["Draw the line. Write 4/4, 8/4, 12/4 under 1, 2, 3.", "Count on the extra quarters."],
          "“Count the quarters from 0.”", [NL(0, 4, den=4, labels="all", marks=["10/4", "15/4"])]),
        m2i(3, 1, 6, "Multiply, then add: 3 × 6 + 1 = 19."),
        m2i(5, 2, 3),
        S(["Make 4 5/8 with strips: 37 eighths.", "Take away 1 eighth: 4 4/8 = 36/8.", "Add 1 whole (8 eighths) to 4 5/8: 5 5/8 = 45/8."], ["Draw 4 5/8 as bars.", "Cross out 1 part. Then draw 1 more whole bar."],
          "“1 less part is 1 less eighth. 1 more whole is 8 more eighths.”", [MIX(4, 5, 8, "improper"), MIX(5, 5, 8, "improper")]),
        S(["Make 3 5/7 and 5 2/7 with strips: 26 and 37 sevenths.", "Any number of sevenths from 27 to 36 is between them."], ["Draw a number line in sevenths from 3 to 6.", "Mark 26/7 and 37/7. Pick a mark between them."],
          "“Change both to sevenths. Then find a number between.”", [MIX(3, 5, 7, "improper"), MIX(5, 2, 7, "improper")]),
    ],
    "exit": [
        m2i(2, 3, 5),
        m2i(3, 1, 4, "Talal counted only 1 whole."),
    ],
})

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 3 CCSS: Converting mixed numbers is Grade 4 (4.NF.B.3b-c)."
