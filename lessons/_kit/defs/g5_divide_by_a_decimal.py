"""G5 · Divide by a decimal (custom CCSS lesson, 5.NBT.B.7).
No White Rose step exists. Problems are written from the standard, its Essential Element and the ideas of the
MW4K 'Dividing by Tenths' and 'Dividing Whole Numbers by Decimals' sheets (reworded and redrawn). Pictures:
tenths strips grouped to show 'how many ___ in ___', hundredths grids shaded in equal groups, and a place value
chart where both numbers move one place (× 10) so the divisor is a whole number."""
from lessons import BOX, SBOX, choices, yes_no, lines, _gd
from defs._g4_problems import S
from defs._g5_w09 import strip, hgrid, dpv, W
from defs._g5_algebra import vstack as _vstack
import re

C1, C2 = "#7fb8e0", "#f5b26b"


def strip_q(*a, **k):
    """the grouped tenths strip WITHOUT the group numbers (they would give the answer away); students number the groups."""
    return W(re.sub(r'<text[^>]*fill="#E08A1E"[^>]*>\d+</text>', "", strip(*a, **k)))


def groups_grid(n, size, cell=22, write=False):
    """a hundredths grid with n hundredths shaded in alternating groups of `size`."""
    runs = [(size, C1 if i % 2 == 0 else C2) for i in range(n // size)]
    return hgrid(shade=runs, cell=cell, write=write)


L = dict(
    id="G5_Divide_by_a_decimal", warm_h=30, check_h=44,
    tools=["grid", "pvchart", "numberline", "counters"],
    grade="Grade 5",
    title="Divide by a decimal",
    ican="I can divide by a decimal by asking “how many groups?” and by making the divisor a whole number.",
    ccss="5.NBT.B.7",
    wrm="Custom CCSS lesson · #53",
    warm_domains=["Fractions", "Measurement", "Time", "Geometry"],
    warm=[
        dict(low=dict(q=f'<p class="big">⅖ + ⅕ = {BOX}</p>', a="⅗", slide="⅖ + ⅕ = ___"),
             high=dict(q=f'<p class="big">2 − ⅗ = {BOX}</p>', a="1⅖", slide="2 − ⅗ = ___")),
        dict(low=dict(q=f'<p class="big">5 feet = {BOX} inches</p>', a="60", slide="5 feet = ___ inches"),
             high=dict(q=f'<p class="big">2 yards 1 foot = {BOX} feet</p>', a="7", slide="2 yards 1 foot = ___ feet")),
        dict(low=dict(q=f'Break starts at 10:15. It lasts 20 minutes.<p class="big">It ends at {BOX}</p>', a="10:35", slide="Break starts at 10:15. It lasts 20 minutes. It ends at ___"),
             high=dict(q=f'A bus leaves at 8:40. The trip takes 1 hour 35 minutes.<p class="big">It arrives at {BOX}</p>', a="10:15", slide="A bus leaves at 8:40. The trip takes 1 hour 35 minutes. It arrives at ___")),
        dict(low=dict(q=f'How many right angles make a full turn?<p class="big">{BOX}</p>', a="4", slide="How many right angles make a full turn?"),
             high=dict(q=f'<p class="big">A ¾ turn = {BOX}°</p>', a="270°", slide="A ¾ turn = ___°")),
    ],
    prereq=[
        dict(q=f'<p class="frame">How many 2s in 10? {SBOX}</p>', a="5", slide="How many 2s are in 10?"),
        dict(q=f'<p class="big">0.6 × 10 = {BOX}</p>', a="6", slide="0.6 × 10 = ___"),
        dict(q=f'<p class="frame">2.4 = {SBOX} tenths</p>', a="24", slide="2.4 = ___ tenths"),
    ],
    intro=dict(
        vocab=[("divisor", "the number you divide by"), ("quotient", "the answer to ÷"),
               ("how many groups", "how many of the divisor fit")],
        svg=strip(10, 2),
        rule="1 ÷ 0.2 asks: how many 0.2s fit in 1? Five. To divide by a decimal, make the divisor a whole number: multiply both numbers by 10.",
        stem="There are ___ groups of ___ in ___.",
    ),
    ido=[
        dict(prompt="How many 0.2s are in 1? 1 ÷ 0.2 = ?",
             svg=strip(10, 2),
             work=S("There are □ groups of 0.2 in 1.", "1 ÷ 0.2 = □"), a="5. 1 ÷ 0.2 = 5.",
             notes="DO: “This strip is 1 whole: 10 tenths.” Ring 2 tenths at a time. SAY: “Each group is 0.2. How many groups? 5.” “1 ÷ 0.2 = 5. The answer is bigger than 1, because 0.2 is small.”"),
        dict(prompt="How many 0.3s are in 1.2? 1.2 ÷ 0.3 = ?",
             svg=strip(12, 3),
             work=S("12 tenths ÷ 3 tenths = □", "1.2 ÷ 0.3 = □"), a="4. 1.2 ÷ 0.3 = 4.",
             notes="THINK ALOUD: “1.2 is 12 tenths. Groups of 3 tenths: 1, 2, 3, 4.” “12 tenths ÷ 3 tenths is the same as 12 ÷ 3 = 4.”"),
        dict(prompt="Make the divisor a whole number: 3.6 ÷ 0.4",
             # picture fixes (G5): 3.6 first (3 ones, 6 tenths), then 36 after × 10 (the chart showed only 36)
             svg=W(_vstack(dpv([0, 3, 6], cols=("Tens", "Ones", "Tenths"), cw=130, per_row=3, r=16, gap=34, labels="3.6"),
                           dpv([3, 6, 0], cols=("Tens", "Ones", "Tenths"), cw=130, per_row=3, r=16, gap=34,
                               labels="× 10: 3.6 → 36,  0.4 → 4"), gap=14)),
             work=S("3.6 ÷ 0.4 = 36 ÷ 4 = □"), a="9",
             notes="SAY: “Dividing by 0.4 is tricky. Multiply BOTH numbers by 10: the groups stay the same.” Show the digits of 3.6 moving one place left: 36. “0.4 becomes 4. 36 ÷ 4 = 9.” Check: 9 × 0.4 = 3.6."),
    ],
    wedo=[
        dict(prompt="Each color group is 0.12. How many groups? 0.48 ÷ 0.12 = ?",
             svg=groups_grid(48, 12, write=True),
             work=S("0.48 ÷ 0.12 = □"), a="4",
             notes="ASK: “How many hundredths are shaded?” 48. “Each group is 12 hundredths. Count the groups.” 4. “48 hundredths ÷ 12 hundredths = 48 ÷ 12 = 4.”"),
        dict(prompt="How many 0.5s are in 2? 2 ÷ 0.5 = ?",
             svg=strip_q(4, 1, unit_lab="0.5", cell=90, fs=24, whole_every=2),
             work=S("2 ÷ 0.5 = □"), a="4",
             notes="ASK: “How many halves in 1 whole?” 2. “In 2 wholes?” 4. Partners say: “There are 4 groups of 0.5 in 2.”"),
        dict(prompt="Make the divisor a whole number: 4.8 ÷ 0.6",
             work=S("4.8 × 10 = □ &nbsp; 0.6 × 10 = □", "□ ÷ □ = □"), a="48 ÷ 6 = 8",
             notes="ASK: “What do we multiply both by?” 10. “48 ÷ 6 = 8.” Check: 8 × 0.6 = 4.8."),
        dict(prompt="How many quarters ($0.25) make $3.00?",
             work=S("$3.00 ÷ $0.25 = □", "300 ÷ 25 = □"), a="12",
             notes="ASK: “How many quarters in $1?” 4. “In $3?” 12. Link: “× 100 both: 300 ÷ 25 = 12.”"),
    ],
    youdo=[
        dict(stars=1, prompt="How many 0.5s are in 1? 1 ÷ 0.5 = ?",
             svg=strip_q(10, 5), work=S("1 ÷ 0.5 = □"), a="2"),
        dict(stars=1, prompt="How many 0.2s are in 0.8? 0.8 ÷ 0.2 = ?",
             svg=strip_q(8, 2), work=S("0.8 ÷ 0.2 = □"), a="4"),
        dict(stars=1, prompt="Each color group is 0.12. 0.36 ÷ 0.12 = ?",
             svg=groups_grid(36, 12), work=S("0.36 ÷ 0.12 = □"), a="3"),
        dict(stars=2, prompt="Make the divisor a whole number: 2.7 ÷ 0.9",
             work=S("□ ÷ □ = □"), a="27 ÷ 9 = 3"),
        dict(stars=2, prompt="Make the divisor a whole number: 5.6 ÷ 0.7",
             work=S("□ ÷ □ = □"), a="56 ÷ 7 = 8"),
        dict(stars=2, prompt="Make the divisor a whole number: 6 ÷ 0.2",
             work=S("□ ÷ □ = □"), a="60 ÷ 2 = 30"),
        dict(stars=3, prompt="Bilal says: “3 ÷ 0.5 = 1.5.” Is Bilal correct? Explain.",
             work=yes_no() + lines(2), a="No. There are 2 halves in each whole, so 6 halves in 3. 3 ÷ 0.5 = 6."),
        dict(stars=3, prompt="Pencils cost $0.35 each. How many pencils can you buy with $2.80?",
             work=S("□ ÷ □ = □", "□ pencils"), a="280 ÷ 35 = 8 pencils"),
    ],
    exit=[
        dict(wide=True, prompt="Work out 2.4 ÷ 0.3.",
             work=S("□ ÷ □ = □"), a="24 ÷ 3 = 8"),
        dict(wide=True, prompt="How many 0.2s are in 0.6? Draw or explain.",
             work=S("0.6 ÷ 0.2 = □") + lines(1), a="3 (6 tenths ÷ 2 tenths = 3)"),
    ],
)

# ---------- Our custom guide (Guide D format), keyed to problem types ----------
L["guide_src"] = "Our custom guide (Guide D format) · 5.NBT.B.7"
L["guide_url"] = ""
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>Dividing by a decimal asks “how many groups of the divisor fit?”; model it with tenths strips and hundredths grids, then make the divisor a whole number by multiplying both numbers by 10. “There are ___ groups of ___ in ___.”</p>
<div class="dnm"><b>Do not miss:</b> dividing by a number less than 1 gives a BIGGER answer (3 ÷ 0.5 = 6). Multiply BOTH numbers by 10, never just one.</div>
<h4>Key model</h4><p>Tenths strip in groups → hundredths grid in color groups → place value chart: both numbers × 10.</p>
<h4>Avoid</h4><p>Saying “move the point”: the point stays and the digits move. Multiplying only the divisor by 10.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>Students do one side: ★ Try this or ★★ Challenge. 4 minutes. Rotate: fractions, measurement, time, geometry.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>5 twos in 10.</li><li>0.6 × 10 = 6.</li><li>2.4 = 24 tenths.</li></ul>
<div class="dnm"><b>Gate:</b> students must see division as “how many groups” and multiply a decimal by 10. If not, practice with counters: “How many 2s in 10?”</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>divisor</b> = the number you divide by</li><li><b>quotient</b> = the answer</li><li><b>how many groups</b> = how many of the divisor fit</li></ul>
<h4>Routine</h4><p>Read it as “how many ___ in ___?” → model or × 10 both → divide → check by multiplying.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>1 ÷ 0.2: group a tenths strip in 2s: 5.</li><li>1.2 ÷ 0.3: 12 tenths ÷ 3 tenths = 4.</li><li>3.6 ÷ 0.4: × 10 both: 36 ÷ 4 = 9.</li></ol>
<h4>Watch for</h4><ul><li><b>Expects a smaller answer:</b> “0.2 is small, so many fit.”</li><li><b>× 10 one number only:</b> “Both numbers, or the groups change.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A reads it as “How many ___ in ___?” Partner B models or scales. Swap.</p>
<h4>Watch for</h4><ul><li><b>2 ÷ 0.5 = 1:</b> “How many halves in 1? In 2?”</li><li><b>Quarters:</b> “4 quarters make $1.”</li></ul>
<h4>If stuck</h4><p>Back to the strip. Forced choice: “Is the answer bigger or smaller than 2?”</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Tenths strips, hundredths grids and a place value chart on every desk.</p>
<h4>Skip if overloaded</h4><p>Protect: the strip and grid problems (how many groups). Leave ★★★ until × 10 both is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>2.4 ÷ 0.3 = 8. Shows: makes the divisor whole.</li><li>0.6 ÷ 0.2 = 3. Shows: “how many groups” meaning.</li></ul>
<h4>Show call</h4><p>A student writes 4 ÷ 0.5 = 2. “How many halves are in 1? In 4?” (8)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (one side) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“There are ___ groups of ___ in ___.” “I multiply both by 10: ___ ÷ ___.”</p><h4>Support</h4><p>Tenths strips, hundredths grids, a place value chart, play coins.</p>""",
}
L["warm_guide"] = _gd(point="Warm-up is review, not new learning. Students choose one side.",
                      tier2="Read the ★ questions aloud. Allow fraction strips and a clock.")
for p, g in zip(L["prereq"], [
    _gd(point="Division as “how many groups”.", say="“How many 2s fit in 10?”",
        ell="Frame: “There are 5 twos in 10.”", tier2="10 counters: make groups of 2.",
        watch="Writing 20 (multiplying). “How many groups of 2?”",
        stuck="Gate: if this is weak, practice grouping with counters first."),
    _gd(point="× 10 moves digits one place.", say="“6 tenths × 10?”",
        ell="Frame: “0.6 times 10 is 6.”", tier2="Place value chart: slide 6 one place left.",
        watch="Writing 0.60. “× 10 makes it 10 times bigger.”"),
    _gd(point="A decimal as tenths.", say="“2 ones is 20 tenths, plus 4.”",
        ell="Frame: “2.4 is 24 tenths.”", tier2="Tenths strip: count 24.",
        watch="Writing 2.4 or 240. “How many tenths in 2 wholes?”"),
]): p["guide"] = g
L["learn_guide"] = _gd(point="Read ÷ a decimal as “how many groups of it fit?” Then × 10 both to make the divisor whole.",
                       ell="Pre-teach 3 words: divisor, quotient, how many groups. Point to each part of 1 ÷ 0.2 = 5.",
                       student="“There are ___ groups of ___ in ___.” Rehearse: choral, partner, on your own.",
                       tier2="EE access: equal groups first; give a tenths strip to ring in groups.")
for p, g in zip(L["ido"], [
    _gd(point="1 ÷ 0.2 = 5 groups.", say="“Each group is 0.2. How many groups?”",
        student="“There are 5 groups of 0.2 in 1.”",
        steps="1. The strip is 1: 10 tenths. 2. Ring 2 tenths at a time. 3. Count the groups: 5.",
        ell="Point to one group: “0.2”. Count groups aloud.", tier2="Real tenths strip; color each group.",
        watch="Answering 0.5 or 0.2. “We count groups: whole numbers.”"),
    _gd(point="12 tenths ÷ 3 tenths = 12 ÷ 3.", say="“1.2 is 12 tenths.”",
        student="“There are 4 groups of 0.3 in 1.2.”",
        steps="1. 1.2 = 12 tenths. 2. Groups of 3 tenths. 3. Count: 4.",
        ell="Frame: “12 tenths divided by 3 tenths is 4.”", tier2="Count the groups on the strip.",
        watch="Answering 0.4. “Count groups: 4 groups, not 0.4.”"),
    _gd(point="× 10 both: 36 ÷ 4 = 9.", say="“Multiply BOTH by 10. The groups stay the same.”",
        student="“I multiply both by 10: 36 ÷ 4.”",
        steps="1. 3.6 × 10 = 36. 2. 0.4 × 10 = 4. 3. 36 ÷ 4 = 9. 4. Check: 9 × 0.4 = 3.6.",
        ell="Gesture both hands moving up together.", tier2="Place value chart: slide both numbers.",
        watch="Only × 10 the divisor (3.6 ÷ 4 = 0.9). “Both numbers, or the answer changes.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="48 hundredths in groups of 12: 4.", say="“How many color groups?”",
        ell="Frame: “There are 4 groups of 0.12 in 0.48.”", tier2="Count squares in one group first: 12.",
        watch="Writing 0.04. “Count the groups: 4.”"),
    _gd(point="2 halves in 1, so 4 in 2.", say="“How many halves in 1 whole?”",
        ell="Teach “half” = 0.5. Fold paper.", tier2="Two paper strips cut in halves.",
        watch="Answering 1 (2 × 0.5). “How many 0.5s fit in 2?”"),
    _gd(point="× 10 both: 48 ÷ 6 = 8.", say="“What makes 0.6 a whole number?”",
        ell="Frame: “I multiply both by 10.”", tier2="Fill the × 10 line first.",
        watch="48 ÷ 0.6. “Multiply BOTH by 10.”"),
    _gd(point="4 quarters in $1, so 12 in $3.", say="“How many quarters in $1?”",
        ell="Teach “quarter” = 25 cents.", tier2="Play quarters: make $3.",
        watch="Answering 0.75 (3 × 0.25). “How many quarters fit?”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="1 ÷ 0.5 = 2 groups.",
        steps="1. Look at the groups on the strip. 2. Count them. 3. Write 2.",
        tell="“Count the groups, not the small boxes.”",
        ell="Frame: “There are 2 groups of 0.5 in 1.”", tier2="Point to each group and count.",
        watch="Writing 5 or 0.5. “How many colored groups?”"),
    _gd(point="0.8 ÷ 0.2 = 4 groups.",
        steps="1. 0.8 = 8 tenths. 2. Groups of 2 tenths. 3. Count: 4.",
        tell="“Each group is 0.2. Count the groups.”",
        ell="Frame: “There are 4 groups of 0.2 in 0.8.”", tier2="Ring the groups with a pencil.",
        watch="Writing 0.4. “Count groups: whole numbers.”"),
    _gd(point="0.36 ÷ 0.12 = 3 groups.",
        steps="1. Each color is 12 hundredths. 2. Count the color groups. 3. Write 3.",
        tell="“Look at the colors. Count each group once.”",
        ell="Frame: “There are 3 groups of 0.12.”", tier2="Count squares in one group first.",
        watch="Writing 36. “Count the groups, not the squares.”"),
    _gd(point="★★ × 10 both: 27 ÷ 9 = 3.",
        steps="1. 2.7 × 10 = 27. 2. 0.9 × 10 = 9. 3. 27 ÷ 9 = 3.",
        tell="“Make 0.9 whole. Do the same to 2.7.”",
        ell="Frame: “I multiply both by 10: 27 ÷ 9.”", tier2="Place value chart for each number.",
        watch="Writing 0.3. “Check: 0.3 × 0.9 is not 2.7.”"),
    _gd(point="★★ × 10 both: 56 ÷ 7 = 8.",
        steps="1. 5.6 → 56. 2. 0.7 → 7. 3. 56 ÷ 7 = 8. 4. Check: 8 × 0.7 = 5.6.",
        tell="“Use the 7 times table after you scale.”",
        ell="Say each step aloud.", tier2="Times table square: the 7 row.",
        watch="Only scaling 0.7 (5.6 ÷ 7). “Both numbers.”"),
    _gd(point="★★ × 10 both: 60 ÷ 2 = 30.",
        steps="1. 6 × 10 = 60. 2. 0.2 × 10 = 2. 3. 60 ÷ 2 = 30.",
        tell="“× 10: the digit 6 moves one place left. 6 ones become 6 tens: 60.”",
        ell="Frame: “There are 30 groups of 0.2 in 6.”", tier2="5 groups of 0.2 in 1, so 6 × 5.",
        watch="Writing 3 (6 ÷ 2). “Did you × 10 the 6 too?”"),
    _gd(point="★★★ ÷ by less than 1 gives a bigger answer.",
        steps="1. How many 0.5 in 1? Two. 2. In 3: 3 × 2 = 6. 3. Bilal is wrong.",
        tell="“Dividing by a half: the answer gets bigger.”",
        ell="Frame: “Bilal is not correct because ___.”", tier2="3 paper strips cut in halves; count.",
        watch="Agreeing (3 × 0.5). “That is 3 halves. How many halves in 3?”", reveals="Understands the size of the quotient. Skip if overloaded."),
    _gd(point="★★★ Money: × 100 both: 280 ÷ 35 = 8.",
        steps="1. $2.80 → 280 cents. 2. $0.35 → 35 cents. 3. 280 ÷ 35 = 8.",
        tell="“Change dollars to cents first.”",
        ell="Teach “cents” and “each”.", tier2="Count on in 35s: 35, 70, 105 …",
        watch="Answering 0.8. “You can only buy whole pencils.”", reveals="Divides money by money. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="× 10 both: 24 ÷ 3 = 8.", reveals="Makes the divisor whole.",
        ell="Read it aloud.", tier2="Place value chart allowed. No other help.",
        watch="Writing 0.8. Note it: re-teach × 10 both with a check."),
    _gd(point="6 tenths ÷ 2 tenths = 3.", reveals="Understands “how many groups”.",
        ell="Read it aloud. Teach “draw or explain”.", tier2="Allow a tenths strip.",
        watch="Writing 0.3. Note it: re-teach with the strip."),
]): p["guide"] = g


# ---------- Upgrade (year batch yb25, 24 Nov rules): 4 spaced warm-up boxes, student lines, Qatari money (QR, not
# US coins), test formats (true or false, multiple choice), a multi-step money problem with grid paper beside it.
from defs._yb25 import up, mc, tf_rows
FR = lambda t: f'<p class="frame">{t}</p>'
L["wedo"][3] = dict(prompt="A coin is QR 0.25. How many of these coins make QR 3?",
                    work=FR("3.00 ÷ 0.25 = 300 ÷ 25") + FR(f"= {BOX} coins"), a="12 coins",
                    notes="ASK: “How many QR 0.25 coins make QR 1?” 4. “QR 3?” 12. Link: “× 100 both: 300 ÷ 25 = 12.”",
                    guide=_gd(point="Money: 4 coins of QR 0.25 make QR 1, so 12 make QR 3. × 100 both: 300 ÷ 25 = 12.",
                              say="“How many QR 0.25 coins make QR 1?”", ell="Teach “coin” and “make”. Frame: “___ coins make QR 3.”",
                              tier2="Play coins: QR 0.25 coins, make QR 1, then QR 3.",
                              watch="Answering 0.75 (multiplied). Response: “Is it more or fewer than 3 coins? Count them.”"))
L["youdo"][4] = dict(stars=2, wide=True, prompt="Circle True or False.",
                     work=tf_rows("5.6 ÷ 0.7 = 8", "1.5 ÷ 0.5 = 0.3", "4 ÷ 0.2 = 20"),
                     a="True (56 ÷ 7), False (15 ÷ 5 = 3), True (40 ÷ 2)",
                     guide=_gd(point="★★ True or false: make the divisor a whole number, then check.",
                               steps="1. × 10 both numbers. 2. Divide the whole numbers. 3. Compare with the answer given. 4. Circle.",
                               tell="“Dividing by a number less than 1 makes the answer BIGGER.”",
                               ell="Frame: “It is false because ___ ÷ ___ = ___.”", tier2="Tenths strip for 1.5 ÷ 0.5: count the halves.",
                               watch="Circling True for 1.5 ÷ 0.5 = 0.3. Response: “How many 0.5s are in 1.5? Is it less than 1?”"))
L["youdo"][5] = dict(stars=2, prompt="Find 6 ÷ 0.2. Circle the answer.", work=mc(["3", "30", "0.3", "12"]), a="b) 30 (60 ÷ 2)",
                     guide=_gd(point="★★ 6 ÷ 0.2 = 60 ÷ 2 = 30: there are 5 groups of 0.2 in each 1, so 30 in 6.",
                               steps="1. × 10 both: 60 ÷ 2. 2. 60 ÷ 2 = 30. 3. Check: 5 in each 1, 5 × 6 = 30. 4. Circle b).",
                               tell="“Is the answer bigger or smaller than 6? Then choose.”",
                               ell="Read the choices aloud. Frame: “There are ___ groups of 0.2 in 6.”",
                               tier2="Tenths strip: count the 0.2s in 1 (5), then in 6.",
                               watch="Circling 3 (6 ÷ 2). Response: “× 10 BOTH numbers: 60 ÷ 2.”"))
L["youdo"][7] = dict(stars=3, prompt="Sara has QR 5. She buys a pen for QR 2.20. She spends the rest on stickers. A sticker costs QR 0.35. How many stickers does she buy?",
                     work=FR(f"5 − 2.20 = QR {BOX}") + FR(f"{BOX} ÷ 0.35 = {BOX} stickers"), multistep=True,
                     a="5 − 2.20 = QR 2.80. 2.80 ÷ 0.35 = 280 ÷ 35 = 8 stickers",
                     guide=_gd(point="★★★ Two steps: subtract to find the money left, then divide by the decimal: 280 ÷ 35 = 8.",
                               steps="1. 5 − 2.20 = 2.80. 2. 2.80 ÷ 0.35: × 100 both. 3. 280 ÷ 35 = 8. 4. 8 stickers.",
                               tell="“2 steps: find the money left first. Then divide.”",
                               ell="Teach “the rest” = what is left. Frame: “Sara has QR ___ left.”",
                               tier2="Play coins for step 1. Count in 35s to 280 for step 2.",
                               watch="Dividing 5 by 0.35 first. Response: “She spends QR 2.20 first. What is left?”",
                               reveals="Multi-step money problem with a decimal divisor."))
L["guide"]["We Do"] = L["guide"]["We Do"].replace("<li><b>Quarters:</b> “4 quarters make $1.”</li>",
                                                  "<li><b>QR 0.25 coins:</b> “4 coins of QR 0.25 make QR 1.”</li>")
up(L,
   warm4=[
       dict(q='<p class="big">9 × 8 =</p>', a="72", slide="9 × 8 = ___", strand="Multiply", when="fluency", calc=True),
       dict(q=f'Circle the larger decimal.{mc(["0.38", "0.4"])}', a="b) 0.4", slide="Which is larger: 0.38 or 0.4?", strand="Decimals", when="last week"),
       dict(q='<p class="big">46 × 23 =</p>', a="1,058", slide="46 × 23 = ___", strand="Multiply", when="last month", calc=True),
       dict(q=f'A rectangular prism is 4 cm long, 3 cm wide and 2 cm tall. Find the volume.<p class="frame">{BOX} cm³</p>', a="24 cm³",
            slide="A rectangular prism is 4 cm long, 3 cm wide and 2 cm tall. Find the volume.", strand="Measurement", when="last term"),
   ],
   student_intro="In this lesson we will divide by a decimal. We ask: how many groups of the divisor fit?",
   strands=["multiply facts", "decimals", "multiply", "measurement"],
   tier2="Read each box aloud. Allow a multiplication chart, a place value chart, grid paper and cubes for the volume.",
   learn_intro="In this part we learn 3 words: divisor, quotient and how many groups.",
   prereq=["In this problem we find how many 2s are in 10.", "In this problem we multiply a decimal by 10.",
           "In this problem we write a decimal in tenths."],
   ido=["In this problem we find how many 0.2s are in 1.", "In this problem we find how many 0.3s are in 1.2.",
        "In this problem we make the divisor a whole number."],
   wedo=["In this problem we count groups of 0.12 on a grid.", "In this problem we find how many 0.5s are in 2.",
         "In this problem we multiply both numbers by 10.", "In this problem we find how many QR 0.25 coins make QR 3."],
   youdo=["In this problem we find how many 0.5s are in 1.", "In this problem we find how many 0.2s are in 0.8.",
          "In this problem we count groups of 0.12 on a grid.", "In this problem we make the divisor a whole number.",
          "In this problem we decide true or false.", "In this problem we choose the answer to 6 ÷ 0.2.",
          "In this problem we check what Bilal says.", "In this problem we find how many stickers Sara buys."],
   exit=["In this problem we find 2.4 ÷ 0.3.", "In this problem we find how many 0.2s are in 0.6."])
from defs._yb25 import split_frames
L["prereq"][1] = dict(q='<p class="big">0.6 × 10 =</p>', a="6", slide="0.6 × 10 = ___", calc=True, guide=L["prereq"][1]["guide"])
L["prereq"][2]["q"] = f'<p class="frame">2.4 =</p><p class="frame">{BOX} tenths</p>'
split_frames(L)
L["prereq"][1].update(q=f'<p class="frame">0.6 × 10 = {BOX}</p>', calc=False)
L["prereq"][1]["q"] = f'<p class="frame">0.6 × 10</p><p class="frame">= {BOX}</p>'
L["youdo"][7]["work"] = FR(f'Money left: <span style="white-space:nowrap">QR {BOX}</span>') + FR(f"Stickers: {BOX}")


# ---- 26 Nov additions: support card on every problem, warm-up guides, tools pre-loaded with each problem's numbers ----
from lessons import _gd as _gdl


def SC(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _support(L, cards, warm):
    for sec, lst in cards.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            g = p.get("guide", "")
            kw = getattr(g, "kw", None)
            if kw is not None:
                kw = dict(kw, support=s); kw.setdefault("tools", s["tools"])
                g2 = type(g)(_gdl(**kw)); g2.kw = kw; p["guide"] = g2
            else:
                p["guide"] = ("" if "gtools" in g else _gdl(tools=s["tools"])) + g + _gdl(support=s)
    assert len(warm) == 4
    L["warm4_guides"] = [_gdl(**w) for w in warm]
    for w, g in zip(L["warm4"], L["warm4_guides"]): w["guide"] = g

def _grp(total, size, ans, den=10):
    """how many groups of `size` (a decimal) in `total`: tenths (den 10) or hundredths (den 100)"""
    nt, ns = round(total * den), round(size * den)
    unit = "tenths" if den == 10 else "hundredths"
    tools = ([{"k": "fractionbar", "den": 10, "shaded": nt, "bars": max(1, -(-nt // 10))}] if den == 10 else [{"k": "decimalgrid", "shaded": nt}]) + \
            [{"k": "numberline", "from": 0, "to": max(1, -(-nt // den)), "step": 1 / den, "labels": "ends",
              "jumps": [[round(i * size, 2), round((i + 1) * size, 2), ""] for i in range(ans)]}]
    return SC([f"Show {total} as {nt} {unit} (tenths strips{' or a hundredths grid' if den == 100 else ''}).", f"Make groups of {ns} {unit} ({size}).", f"Count the groups: {ans}."],
              [f"Number line 0 to {max(1, -(-nt // den))}: jump in {size}s from 0 to {total}.", f"Count the jumps: {ans}. So {total} ÷ {size} = {ans}."],
              f"“{total} ÷ {size} asks: how many {size}s fit in {total}? {nt} {unit} ÷ {ns} {unit} is {nt} ÷ {ns}.”", tools)
def _x10(a, b, ans, k=10):
    A, B = round(a * k), round(b * k)
    return SC([f"Put {a} on a place value chart with counters. Make every counter {k} times bigger: {A:,}.", f"Do the same to {b}: {B}.",
               f"Share {A:,} into groups of {B}: {ans} groups."],
              [f"Number line: {ans} jumps of {b} reach {a}.", f"Scaled up {k} times: {ans} jumps of {B} reach {A:,}. Same number of jumps."],
              f"“× {k} both numbers: the jumps get bigger, but the number of jumps stays the same.”",
              [{"k": "pvchart", "cols": ["T", "O", "t", "h"] if k == 10 else ["H", "T", "O", "t", "h"], "digits": a}, {"k": "column", "op": "÷", "a": A, "b": B}])
_support(L, {
    "prereq": [SC(["Take 10 counters.", "Make groups of 2: 5 groups."], ["Number line 0 to 10: jumps of 2.", "Count the jumps: 5."], "“How many 2s fit in 10?”",
                  [{"k": "equalgroups", "groups": 5, "each": 2, "total": 10}]),
               SC(["Put 6 tenth counters on a place value chart.", "Make each 10 times bigger: 10 tenths is 1 one, so 6 tenths become 6 ones."], ["Draw the chart; arrow from tenths to ones.", "0.6 × 10 = 6."],
                  "“× 10: each digit is worth 10 times more.”", [{"k": "pvchart", "cols": ["T", "O", "t"], "digits": "0.6"}]),
               SC(["Show 2.4 with 2 whole strips and 4 tenths.", "Cut each whole into 10 tenths: 20 + 4 = 24 tenths."], ["Draw 2 bars of 10 tenths and 4 more tenths.", "Count: 24."],
                  "“1 whole is 10 tenths.”", [{"k": "fractionbar", "den": 10, "shaded": 24, "bars": 3}])],
    "ido": [_grp(1, 0.2, 5), _grp(1.2, 0.3, 4), _x10(3.6, 0.4, 9)],
    "wedo": [_grp(0.48, 0.12, 4, 100), _grp(2, 0.5, 4), _x10(4.8, 0.6, 8),
             SC(["Take QR 3 in play money: 3 QR 1 notes.", "Swap each QR 1 for 4 coins of 25 dirhams (QR 0.25).", "Count the coins: 12."],
                ["Bar of 3 wholes, each cut into 4 quarters.", "3 × 4 = 12 parts."], "“4 coins of QR 0.25 make QR 1, so QR 3 is 12 coins.”",
                [{"k": "coins", "coins": [25] * 12, "price": "QR 3"}, {"k": "fractionbar", "den": 4, "shaded": 12, "bars": 3}])],
    "youdo": [_grp(1, 0.5, 2), _grp(0.8, 0.2, 4), _grp(0.36, 0.12, 3, 100), _x10(2.7, 0.9, 3),
              SC(["Check 1.5 ÷ 0.5 with strips: 1.5 is 15 tenths, groups of 5 tenths: 3 groups (not 0.3).", "Check 4 ÷ 0.2: 5 groups in each 1, so 20 in 4."],
                 ["Number line 0 to 2: jumps of 0.5 to 1.5: 3 jumps.", "× 10 both: 56 ÷ 7 = 8, 15 ÷ 5 = 3, 40 ÷ 2 = 20."], "“Dividing by a number less than 1 gives an answer bigger than the number.”",
                 [{"k": "numberline", "from": 0, "to": 2, "step": 0.1, "labels": "ends", "jumps": [[0, 0.5, ""], [0.5, 1, ""], [1, 1.5, ""]]}, {"k": "column", "op": "÷", "a": 56, "b": 7}]),
              _x10(6, 0.2, 30), _grp(3, 0.5, 6),
              SC(["Play money: QR 5. Take away QR 2.20 for the pen: QR 2.80 left.", "Make groups of QR 0.35 (35 dirhams) from QR 2.80: 8 groups."],
                 ["Bar: QR 5 = QR 2.20 + ?. The ? is QR 2.80.", "Count on in 35s: 35, 70, 105, 140, 175, 210, 245, 280: 8."], "“First the money left, then how many QR 0.35 fit.”",
                 [{"k": "barmodel", "mode": "partwhole", "whole": 5, "parts": [2.2, "?"], "unit": "QR"}, {"k": "column", "op": "÷", "a": 280, "b": 35}])],
    "exit": [_x10(2.4, 0.3, 8), _grp(0.6, 0.2, 3)],
}, [
    dict(intro="In this box we multiply 9 by 8.", point="9 × 8 is 10 eights take away 1 eight: 80 − 8 = 72.", steps=["10 × 8 = 80.", "80 − 8 = 72."],
         ell="Frame: “9 times 8 is ___.”", tier2="Multiplication chart: the 8 column.", watch="Saying 63 or 81. Response: “10 eights, then take one 8 away.”",
         tools=[{"k": "array", "rows": 9, "cols": 8, "showTotal": True}],
         support=SC(["Make 10 rows of 8 cubes. Take 1 row away.", "Count: 72."], ["Draw a 10 by 8 array. Cross out 1 row.", "80 − 8 = 72."], "“9 eights is 1 eight less than 10 eights.”",
                    [{"k": "array", "rows": 9, "cols": 8, "showTotal": True}])),
    dict(intro="In this box we compare 2 decimals.", point="0.4 is 4 tenths = 40 hundredths; 0.38 is 38 hundredths. 40 hundredths is more.",
         steps=["Compare the tenths: 3 and 4.", "4 tenths is more: 0.4 is larger."], ell="Frame: “___ is larger than ___.”", tier2="Shade both on a hundred grid.",
         watch="Choosing 0.38 because 38 > 4. Response: “Compare the tenths first.”", tools=[{"k": "decimalgrid", "shaded": 40}, {"k": "decimalgrid", "shaded": 38}],
         support=SC(["Put 0.38 and 0.4 with counters on a place value chart.", "4 tenths beats 3 tenths."], ["Shade 38 and 40 squares on two hundred grids.", "40 is more."],
                    "“Tenths are worth more than hundredths. Compare the tenths first.”", [{"k": "decimalgrid", "shaded": 40}, {"k": "decimalgrid", "shaded": 38}])),
    dict(intro="In this box we multiply 46 by 23.", point="46 × 23 = 46 × 20 + 46 × 3 = 920 + 138 = 1,058.", steps=["46 × 3 = 138.", "46 × 20 = 920.", "920 + 138 = 1,058."],
         ell="Frame: “46 times 23 is ___.”", tier2="Area model with 4 parts.", watch="Forgetting the 20 is 2 tens (writing 92). Response: “2 tens times 46 is 920.”",
         tools=[{"k": "column", "op": "x", "a": 46, "b": 23}],
         support=SC(["Build the area model with base-10 pieces: 40 + 6 by 20 + 3.", "Find each part: 800, 120, 120, 18."], ["Draw the area model.", "800 + 120 + 120 + 18 = 1,058."],
                    "“We split both numbers into tens and ones and multiply every part.”", [{"k": "column", "op": "x", "a": 46, "b": 23}, {"k": "grid", "cols": 46, "rows": 23}])),
    dict(intro="In this box we find the volume of a rectangular prism.", point="One layer is 4 × 3 = 12 cubes; 2 layers: 24 cm³.", steps=["4 × 3 = 12.", "12 × 2 = 24."],
         ell="Frame: “The volume is ___ cm³.”", tier2="Build it with cubes.", watch="Adding 4 + 3 + 2 = 9. Response: “How many cubes in one layer?”",
         tools=[{"k": "volume", "l": 4, "w": 3, "h": 2, "layers": True}],
         support=SC(["Build one layer: 4 by 3 = 12 cubes.", "Stack a second layer: 24."], ["Draw the rectangular prism with layers.", "12 + 12 = 24."], "“Volume counts the cubes that fill it.”",
                    [{"k": "volume", "l": 4, "w": 3, "h": 2, "layers": True}])),
])

# ---------- best tools (G5 wave, 27 Nov; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# numberline fractionbar column pvchart decimalgrid (lesson order); word problems: barbuilder (planned) then barmodel. Support: (concrete_tool, visual_tool).
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "array", "rows": 9, "cols": 8, "showTotal": True}, {"k": "multchart", "col": 8, "hit": [9, 8]}, {"k": "areamodel", "a": 8, "b": 9, "split": [[8], [5, 4]]}],
        [{"k": "decimalgrid", "shaded": 40}, {"k": "pvchart", "digits": "0.40", "cols": ["O", "t", "h"]}, {"k": "thousandgrid", "shaded": 400}],
        [{"k": "column", "op": "x", "a": 46, "b": 23}, {"k": "grid", "cols": 46, "rows": 23}, {"k": "pvchart", "digits": "46", "cols": ["T", "O"]}],
        [{"k": "volume", "l": 4, "w": 3, "h": 2, "layers": True}, {"k": "array", "rows": 3, "cols": 4, "showTotal": True}, {"k": "multchart", "col": 4, "hit": [3, 4]}],
    ],
    "prereq": [
        [{"k": "equalgroups", "groups": 5, "each": 2, "total": 10}, {"k": "array", "rows": 5, "cols": 2, "showTotal": True}, {"k": "sharemat", "total": 10, "groups": 5, "mode": "share"}],
        [{"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 1, "labels": "ends", "marks": [0.6]}, {"k": "pvchart", "cols": ["T", "O", "t"], "digits": "0.6"}, {"k": "decimalgrid", "grid": 100, "shaded": 60}],
        [{"k": "numberline", "from": 0, "to": 3, "den": 10, "labels": "ends", "marks": [{"at": "24/10", "show": "?", "answer": "24/10"}]}, {"k": "fractionbar", "den": 10, "shaded": 24, "bars": 3}, {"k": "paperfold", "shape": "strip", "parts": 10}],
    ],
    "ido": [
        [{"k": "numberline", "from": 0, "to": 1, "step": 0.1, "labels": "ends", "jumps": [[0.0, 0.2, ""], [0.2, 0.4, ""], [0.4, 0.6, ""], [0.6, 0.8, ""], [0.8, 1.0, ""]]}, {"k": "fractionbar", "den": 10, "shaded": 10, "bars": 1}, {"k": "paperfold", "shape": "strip", "parts": 10, "shade": 10}],
        [{"k": "numberline", "from": 0, "to": 2, "step": 0.1, "labels": "ends", "jumps": [[0.0, 0.3, ""], [0.3, 0.6, ""], [0.6, 0.9, ""], [0.9, 1.2, ""]]}, {"k": "fractionbar", "den": 10, "shaded": 12, "bars": 2}, {"k": "paperfold", "shape": "strip", "parts": 10}],
        [{"k": "numberline", "from": 3, "to": 4, "step": 0.1, "decimals": 1, "labels": "ends", "marks": [3.6]}, {"k": "column", "op": "÷", "a": 36, "b": 4}, {"k": "pvchart", "cols": ["T", "O", "t", "h"], "digits": 3.6}],
    ],
    "wedo": [
        [{"k": "numberline", "from": 0, "to": 1, "step": 0.01, "labels": "ends", "jumps": [[0.0, 0.12, ""], [0.12, 0.24, ""], [0.24, 0.36, ""], [0.36, 0.48, ""]]}, {"k": "pvchart", "digits": "0.48", "cols": ["O", "t", "h"]}, {"k": "decimalgrid", "shaded": 48}],
        [{"k": "numberline", "from": 0, "to": 2, "step": 0.1, "labels": "ends", "jumps": [[0.0, 0.5, ""], [0.5, 1.0, ""], [1.0, 1.5, ""], [1.5, 2.0, ""]]}, {"k": "fractionbar", "den": 10, "shaded": 20, "bars": 2}, {"k": "paperfold", "shape": "strip", "parts": 10}],
        [{"k": "numberline", "from": 4, "to": 5, "step": 0.1, "decimals": 1, "labels": "ends", "marks": [4.8]}, {"k": "column", "op": "÷", "a": 48, "b": 6}, {"k": "pvchart", "cols": ["T", "O", "t", "h"], "digits": 4.8}],
        [{"k": "numberline", "from": 0, "to": 3, "den": 4, "labels": "ends", "marks": [{"at": "12/4", "show": "?", "answer": "12/4"}]}, {"k": "fractionbar", "den": 4, "shaded": 12, "bars": 3}, {"k": "paperfold", "shape": "strip", "parts": 4}],
    ],
    "youdo": [
        [{"k": "numberline", "from": 0, "to": 1, "step": 0.1, "labels": "ends", "jumps": [[0.0, 0.5, ""], [0.5, 1.0, ""]]}, {"k": "fractionbar", "den": 10, "shaded": 10, "bars": 1}, {"k": "paperfold", "shape": "strip", "parts": 10, "shade": 10}],
        [{"k": "numberline", "from": 0, "to": 1, "step": 0.1, "labels": "ends", "jumps": [[0.0, 0.2, ""], [0.2, 0.4, ""], [0.4, 0.6, ""], [0.6, 0.8, ""]]}, {"k": "fractionbar", "den": 10, "shaded": 8, "bars": 1}, {"k": "paperfold", "shape": "strip", "parts": 10, "shade": 8}],
        [{"k": "numberline", "from": 0, "to": 1, "step": 0.01, "labels": "ends", "jumps": [[0.0, 0.12, ""], [0.12, 0.24, ""], [0.24, 0.36, ""]]}, {"k": "pvchart", "digits": "0.36", "cols": ["O", "t", "h"]}, {"k": "decimalgrid", "shaded": 36}],
        [{"k": "numberline", "from": 2, "to": 3, "step": 0.1, "decimals": 1, "labels": "ends", "marks": [2.7]}, {"k": "column", "op": "÷", "a": 27, "b": 9}, {"k": "pvchart", "cols": ["T", "O", "t", "h"], "digits": 2.7}],
        [{"k": "numberline", "from": 0, "to": 2, "step": 0.1, "labels": "ends", "jumps": [[0, 0.5, ""], [0.5, 1, ""], [1, 1.5, ""]]}, {"k": "column", "op": "÷", "a": 56, "b": 7}, {"k": "pvchart", "digits": "56", "cols": ["T", "O"]}],
        [{"k": "column", "op": "÷", "a": 60, "b": 2}, {"k": "pvchart", "cols": ["T", "O", "t", "h"], "digits": 6}, {"k": "base10", "a": 6, "op": "show"}],
        [{"k": "numberline", "from": 0, "to": 3, "step": 0.1, "labels": "ends", "jumps": [[0.0, 0.5, ""], [0.5, 1.0, ""], [1.0, 1.5, ""], [1.5, 2.0, ""], [2.0, 2.5, ""], [2.5, 3.0, ""]]}, {"k": "fractionbar", "den": 10, "shaded": 30, "bars": 3}, {"k": "paperfold", "shape": "strip", "parts": 10}],
        [{"k": "barbuilder", "story": "Sara has QR 5. She buys a pen for QR 2.20. She spends the rest on stickers. A sticker costs QR 0.35. How many stickers does she buy?", "target": {"mode": "partwhole", "whole": 5, "parts": [2.2, "?"], "unit": "QR", "k": "barmodel"}}, {"k": "barmodel", "mode": "partwhole", "whole": 5, "parts": [2.2, "?"], "unit": "QR"}, {"k": "column", "op": "÷", "a": 280, "b": 35}],
    ],
    "exit": [
        [{"k": "numberline", "from": 2, "to": 3, "step": 0.1, "decimals": 1, "labels": "ends", "marks": [2.4]}, {"k": "column", "op": "÷", "a": 24, "b": 3}, {"k": "pvchart", "cols": ["T", "O", "t", "h"], "digits": 2.4}],
        [{"k": "numberline", "from": 0, "to": 1, "step": 0.1, "labels": "ends", "jumps": [[0.0, 0.2, ""], [0.2, 0.4, ""], [0.4, 0.6, ""]]}, {"k": "fractionbar", "den": 10, "shaded": 6, "bars": 1}, {"k": "paperfold", "shape": "strip", "parts": 10, "shade": 6}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "counters", "n": 72, "rows": 8}, {"k": "array", "rows": 9, "cols": 8, "showTotal": True}),
        ({"k": "pvchart", "digits": "0.40", "cols": ["O", "t", "h"]}, {"k": "decimalgrid", "shaded": 40}),
        ({"k": "pvchart", "digits": "46", "cols": ["T", "O"]}, {"k": "areamodel", "a": 46, "b": 23, "split": "place"}),
        ({"k": "volume", "l": 4, "w": 3, "h": 2, "layers": True}, {"k": "array", "rows": 3, "cols": 4, "showTotal": True}),
    ],
    "prereq": [
        ({"k": "sharemat", "total": 10, "groups": 5, "mode": "share"}, {"k": "equalgroups", "groups": 5, "each": 2, "total": 10}),
        ({"k": "pvchart", "cols": ["T", "O", "t"], "digits": "0.6"}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 1, "labels": "ends", "marks": [0.6]}),
        ({"k": "fractionstrips", "dens": [1, 10]}, {"k": "fractionbar", "den": 10, "shaded": 24, "bars": 3}),
    ],
    "ido": [
        ({"k": "fractionstrips", "dens": [1, 10], "shade": {"10": 10}}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "labels": "ends", "jumps": [[0.0, 0.2, ""], [0.2, 0.4, ""], [0.4, 0.6, ""], [0.6, 0.8, ""], [0.8, 1.0, ""]]}),
        ({"k": "fractionstrips", "dens": [1, 10]}, {"k": "numberline", "from": 0, "to": 2, "step": 0.1, "labels": "ends", "jumps": [[0.0, 0.3, ""], [0.3, 0.6, ""], [0.6, 0.9, ""], [0.9, 1.2, ""]]}),
        ({"k": "pvchart", "cols": ["T", "O", "t", "h"], "digits": 3.6}, {"k": "numberline", "from": 3, "to": 4, "step": 0.1, "decimals": 1, "labels": "ends", "marks": [3.6]}),
    ],
    "wedo": [
        ({"k": "decimalgrid", "shaded": 48}, {"k": "numberline", "from": 0, "to": 1, "step": 0.01, "labels": "ends", "jumps": [[0.0, 0.12, ""], [0.12, 0.24, ""], [0.24, 0.36, ""], [0.36, 0.48, ""]]}),
        ({"k": "fractionstrips", "dens": [1, 10]}, {"k": "numberline", "from": 0, "to": 2, "step": 0.1, "labels": "ends", "jumps": [[0.0, 0.5, ""], [0.5, 1.0, ""], [1.0, 1.5, ""], [1.5, 2.0, ""]]}),
        ({"k": "pvchart", "cols": ["T", "O", "t", "h"], "digits": 4.8}, {"k": "numberline", "from": 4, "to": 5, "step": 0.1, "decimals": 1, "labels": "ends", "marks": [4.8]}),
        ({"k": "coins", "coins": [25, 25, 25, 25, 25, 25, 25, 25, 25, 25, 25, 25], "price": "QR 3"}, {"k": "fractionbar", "den": 4, "shaded": 12, "bars": 3}),
    ],
    "youdo": [
        ({"k": "fractionstrips", "dens": [1, 10], "shade": {"10": 10}}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "labels": "ends", "jumps": [[0.0, 0.5, ""], [0.5, 1.0, ""]]}),
        ({"k": "fractionstrips", "dens": [1, 10], "shade": {"10": 8}}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "labels": "ends", "jumps": [[0.0, 0.2, ""], [0.2, 0.4, ""], [0.4, 0.6, ""], [0.6, 0.8, ""]]}),
        ({"k": "decimalgrid", "shaded": 36}, {"k": "numberline", "from": 0, "to": 1, "step": 0.01, "labels": "ends", "jumps": [[0.0, 0.12, ""], [0.12, 0.24, ""], [0.24, 0.36, ""]]}),
        ({"k": "pvchart", "cols": ["T", "O", "t", "h"], "digits": 2.7}, {"k": "numberline", "from": 2, "to": 3, "step": 0.1, "decimals": 1, "labels": "ends", "marks": [2.7]}),
        ({"k": "pvchart", "digits": "56", "cols": ["T", "O"]}, {"k": "numberline", "from": 0, "to": 2, "step": 0.1, "labels": "ends", "jumps": [[0, 0.5, ""], [0.5, 1, ""], [1, 1.5, ""]]}),
        ({"k": "pvchart", "cols": ["T", "O", "t", "h"], "digits": 6}, {"k": "column", "op": "÷", "a": 60, "b": 2}),
        ({"k": "fractionstrips", "dens": [1, 10]}, {"k": "numberline", "from": 0, "to": 3, "step": 0.1, "labels": "ends", "jumps": [[0.0, 0.5, ""], [0.5, 1.0, ""], [1.0, 1.5, ""], [1.5, 2.0, ""], [2.0, 2.5, ""], [2.5, 3.0, ""]]}),
        ({"k": "barmodel", "mode": "partwhole", "whole": 5, "parts": [2.2, "?"], "unit": "QR"}, {"k": "column", "op": "÷", "a": 280, "b": 35}),
    ],
    "exit": [
        ({"k": "pvchart", "cols": ["T", "O", "t", "h"], "digits": 2.4}, {"k": "numberline", "from": 2, "to": 3, "step": 0.1, "decimals": 1, "labels": "ends", "marks": [2.4]}),
        ({"k": "fractionstrips", "dens": [1, 10], "shade": {"10": 6}}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "labels": "ends", "jumps": [[0.0, 0.2, ""], [0.2, 0.4, ""], [0.4, 0.6, ""]]}),
    ],
})
