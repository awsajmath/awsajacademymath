"""G3 · Equivalent fraction families.
Sources: WRM Y4 Spring Block 3 (Fractions) Step 10 teaching slides, worksheet, TA pre-teach and TA worksheet,
true or false, answers, and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn for SPED/ELL:
a bar above the same bar with every part split by dashed lines, fraction walls read straight down, and
stacked-fraction equations with write-in boxes."""
import svg
from lessons import BOX, SBOX, lines, yes_no, choices, _gd
from defs._g3_fractions import eqm, col, row, barsm
from defs._g4_fractions import split_bars
from defs.g4_recognise_equivalent_fractions import wall
from defs._w10_g2g3 import part_split, family_bars, WR
from defs._cc_b2 import finish

E = lambda *items, fs=34: eqm(list(items), fs=fs)
pic = lambda *s: col(*s, gap=14)


def _clock(h, m, r=100):
    """a plain clock face: 12 numbers, hour and minute hands."""
    import math
    cx = cy = r + 6
    b = f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="white" stroke="#222" stroke-width="4"/>'
    for k in range(1, 13):
        a = math.radians(k * 30 - 90)
        b += f'<text x="{cx + 0.78*r*math.cos(a):.1f}" y="{cy + 0.78*r*math.sin(a) + 8:.1f}" font-family="Andika, sans-serif" font-size="26" font-weight="700" text-anchor="middle">{k}</text>'
    am = math.radians(m * 6 - 90); ah = math.radians((h % 12 + m / 60) * 30 - 90)
    b += f'<line x1="{cx}" y1="{cy}" x2="{cx + 0.62*r*math.cos(am):.1f}" y2="{cy + 0.62*r*math.sin(am):.1f}" stroke="#1f6fb2" stroke-width="5" stroke-linecap="round"/>'
    b += f'<line x1="{cx}" y1="{cy}" x2="{cx + 0.42*r*math.cos(ah):.1f}" y2="{cy + 0.42*r*math.sin(ah):.1f}" stroke="#222" stroke-width="7" stroke-linecap="round"/>'
    b += f'<circle cx="{cx}" cy="{cy}" r="6" fill="#222"/>'
    return svg._svg(2 * cx, 2 * cy, b)


def _pvchart(digits, w=92, h=56):
    """a place value chart Th H T O with the digits written in."""
    heads = ["Th", "H", "T", "O"][-len(digits):]   # line the heads up with the digits (524 = H T O)
    b = ""
    for i, (t, d) in enumerate(zip(heads, digits)):
        x = 4 + i * w
        b += f'<rect x="{x}" y="4" width="{w}" height="{h*0.7:.0f}" fill="#e9eef4" stroke="#222" stroke-width="2.5"/>'
        b += f'<text x="{x + w/2}" y="{4 + h*0.5:.0f}" font-family="Andika, sans-serif" font-size="24" font-weight="700" text-anchor="middle">{t}</text>'
        b += f'<rect x="{x}" y="{4 + h*0.7:.0f}" width="{w}" height="{h}" fill="white" stroke="#222" stroke-width="2.5"/>'
        b += f'<text x="{x + w/2}" y="{4 + h*0.7 + h*0.72:.0f}" font-family="Andika, sans-serif" font-size="36" font-weight="700" text-anchor="middle">{d}</text>'
    return svg._svg(8 + len(heads) * w, round(8 + h * 1.7), b)


CLOCK = _clock(6, 15)


def GROW(s):
    """an invisible white square first in the picture: the sheet sizes a picture from its write-in cells, so this
    lets a small check picture grow to fill its cell."""
    import re
    m = re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)"', s)
    q = round(min(140, max(24, float(m.group(1)) * 0.2)))
    i = s.index('>') + 1
    return s[:i] + f'<rect x="0" y="0" width="{q}" height="{q}" fill="white" stroke="white" stroke-width="0"/>' + s[i:]
PV = _pvchart("524")   # off-grade audit 27 Nov: was 3,524 (4-digit place value is 4.NBT.A.2)

L = dict(
    id="G3_Equivalent_fraction_families", warm_h=30, check_h=48,
    tools=["grid", "numberline", "counters", "dots"],
    grade="Grade 3",
    title="Equivalent fraction families",
    ican="I can split every part equally to find a family of equivalent fractions.",
    ccss="3.NF.A.3.B, 4.NF.A.1",
    wrm="WRM Year 4 · Spring Block 3 · Step 10",
    student_intro="In this lesson we will split every part equally to find a family of equivalent fractions.",
    warm4=[
        dict(q='<p class="big">36 ÷ 4 =</p>', a="9", slide="36 ÷ 4 = ___", strand="Divide", when="fluency", calc=True),
        dict(q=f'Write the time.<div class="vis">{CLOCK}</div><p class="frame">{BOX} : {BOX}</p>', a="6:15",
             slide="What time does the clock show?", strand="Time", when="last term", calc=False),
        dict(q='<p class="big">604 − 258 =</p>', a="346", slide="604 − 258 = ___", strand="Add and subtract", when="last month", calc=True),
        dict(q=f'Write the number.<div class="vis">{PV}</div><p class="frame">{BOX}</p>', a="524",
             slide="5 hundreds, 2 tens, 4 ones = ___", strand="Place value", when="last term", calc=False),
    ],
    prereq=[
        dict(q=f'Same amount shaded?<div class="vis">{GROW(pic(barsm(2, 1, w=220, h=50), barsm(4, 2, w=220, h=50)))}</div>{choices(["Yes", "No"])}', a="Yes: 1/2 = 2/4", slide="1/2 and 2/4: same amount shaded?"),
        dict(q=f'Count the parts.<div class="vis">{barsm(6, 2, w=280, h=44)}</div><p class="frame">{SBOX} equal parts</p><p class="frame">{SBOX} shaded</p>', a="6 equal parts, 2 shaded (2/6)", slide="How many equal parts? How many are shaded?"),
        dict(q=f'Which number is the denominator?<div class="vis">{E((3, 5), fs=44)}</div>{choices(["3", "5"])}', a="5 (the number of equal parts)", slide="In 3/5, which number is the denominator?"),
    ],
    intro=dict(
        vocab=[("equivalent", "the same amount"), ("split equally", "into same-size parts"), ("fraction family", "all fractions equal to one amount")],
        svg=pic(wall([(5, 3), (10, 6), (15, 9)], w=420, h=40, whole=False), E((3, 5), "=", (6, 10), "=", (9, 15), fs=30)),
        rule="Split EVERY part into the same number of equal parts. The shaded amount stays the same, so the fractions are equivalent.",
        stem="If I divide each part into ___ equal parts, ___ is equivalent to ___.",
    ),
    ido=[
        dict(prompt="Split each fifth into 2 equal parts.", svg=pic(split_bars(5, 3, 2, w=360), E((3, 5), "=", (None, 10))), work="", a="6/10",
             notes="SAY: '3 fifths are shaded.' Draw a dashed line through EVERY fifth. ASK: 'How many parts now?' (10). 'How many shaded?' (6). SAY: 'If I divide each part into 2 equal parts, 3/5 is equivalent to 6/10.' ASK: 'Is the shaded amount still the same?' (Yes.)"),
        dict(prompt="Now split each fifth into 3 equal parts.", svg=pic(family_bars(5, 3, [2, 3], w=360), E((3, 5), "=", (6, 10), "=", (None, 15), fs=30)), work="", a="9/15. Family: 3/5 = 6/10 = 9/15",
             notes="SAY: 'We do not only split in 2. Split each fifth into 3.' Count: 15 parts, 9 shaded. SAY: '3/5 = 6/10 = 9/15. This is a fraction family: all the same amount.'"),
        dict(prompt="Split each quarter into 3 equal parts.", svg=pic(split_bars(4, 1, 3, w=360), E((1, 4), "=", (None, 12))), work="", a="3/12",
             notes="THINK ALOUD: 'Every quarter gets two dashed lines, not just the shaded one.' Count: 12 parts, 3 shaded. SAY: 'If I divide each part into 3 equal parts, 1/4 is equivalent to 3/12.'"),
    ],
    wedo=[
        dict(prompt="Split each part. Complete the family.", svg=pic(family_bars(4, 2, [2, 3], w=340), E((2, 4), "=", (None, 8), "=", (None, 12), fs=30)),
             work="", a="2/4 = 4/8 = 6/12",
             notes="Partner A counts the parts, partner B counts the shaded parts, for each bar. Both say: 'If I divide each part into ___ equal parts, 2/4 is equivalent to ___.'"),
        dict(prompt="Use the fraction wall. Read straight down.", svg=pic(wall([(3, 2), (6, 4), (12, 8)], w=400, h=40, whole=False), E((2, 3), "=", (None, 6), "=", (None, 12), fs=30)),
             work="", a="2/3 = 4/6 = 8/12",
             notes="Run a finger down the edge of the shading. SAY: 'All the shading ends at the same place, so all these fractions are equal.' Count the sixths (4), then the twelfths (8)."),
        dict(prompt="Use the fraction wall. Read straight up.", svg=pic(wall([(3, 1), (6, 2), (12, 4)], w=400, h=40, whole=False), E((4, 12), "=", (None, 6), "=", (None, 3), fs=30)),
             work="", a="4/12 = 2/6 = 1/3",
             notes="Start at 4/12 at the bottom. Move up: 'How many sixths cover the same amount?' (2.) 'How many thirds?' (1.) SAY: '4/12, 2/6 and 1/3 are one family.'"),
        dict(prompt="Ali says 2/5 is equal to 2/4. Do you agree?", svg=pic(barsm(5, 2, w=320, h=40), barsm(4, 2, w=320, h=40)),
             work=yes_no() + f'<p class="frame">The shaded amounts are {SBOX}.</p>', wide=True, a="No. The shaded amounts are different (2/5 is less than 2/4)",
             notes="ASK: 'Same length bars? Same amount shaded?' (No.) SAY: 'The same numerator does not make them equal. The shading must end in the same place.'"),
    ],
    youdo=[
        dict(stars=1, prompt="Shade the bottom bar to show the same amount.", svg=pic(split_bars(2, 1, 3, w=330, shade_bottom=False), E((1, 2), "=", (None, 6))), work="", a="3/6"),
        dict(stars=1, prompt="Shade the bottom bar to show the same amount.", svg=pic(split_bars(2, 1, 4, w=330, shade_bottom=False), E((1, 2), "=", (None, 8))), work="", a="4/8"),
        dict(stars=1, prompt="Shade the bottom bar to show the same amount.", svg=pic(split_bars(4, 1, 2, w=330, shade_bottom=False), E((1, 4), "=", (None, 8))), work="", a="2/8"),
        dict(stars=2, prompt="Use the fraction wall to complete the family.", svg=pic(wall([(2, 1), (4, 2), (8, 4)], w=360, h=44, whole=False), E((1, 2), "=", (None, 4), "=", (None, 8), fs=30)),
             work="", a="1/2 = 2/4 = 4/8"),
        dict(stars=2, prompt="Use the fraction wall to complete the family.", svg=pic(wall([(5, 1), (10, 2), (15, 3)], w=390, h=44, whole=False, labels=False), E((1, 5), "=", (None, 10), "=", (None, 15), fs=30)),
             work="", a="1/5 = 2/10 = 3/15"),
        dict(stars=2, prompt="Complete the family.", svg=pic(family_bars(5, 2, [2, 3], w=330), E((2, 5), "=", (None, 10), "=", (None, 15), fs=30)),
             work="", a="2/5 = 4/10 = 6/15"),
        dict(stars=3, prompt="Mariam says 1/3 = 2/4. What mistake has Mariam made?", svg=pic(part_split(3, 1, [0], 2, w=330), E((1, 3), "=", (None, 6), fs=30)),
             work=choices(["Mariam split only one part.", "Mariam shaded too much."]), a="Mariam split only one part. Split every third: 1/3 = 2/6"),
        dict(stars=3, prompt="Amir says, “I can find all the equivalent fractions by splitting each part in half.” Do you agree?", svg=pic(split_bars(3, 1, 3, w=330), E((1, 3), "=", (None, 9), fs=30)),
             work=yes_no(), a="No. 1/3 = 3/9 comes from splitting each part into 3, not halves"),
    ],
    exit=[
        dict(prompt="Split each third into 3 equal parts. Complete.", svg=row(split_bars(3, 2, 3, w=180), E((2, 3), "=", (None, 9), fs=44)), work="", a="2/3 = 6/9"),
        dict(prompt="Write one fraction equal to 4/6.", svg=E((4, 6), "=", (None, None), fs=44), work="",
             a="2/3 or 8/12 (any equal fraction, e.g. 6/9, 12/18)"),
    ],
)

# ---------- Guide D (Y4 Spr B3 Step 10), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y4 · Spring · Block 3 · Step 10 · Equivalent fraction families"
L["guide_url"] = "https://drive.google.com/file/d/143fZuKRVnENNfK2f38lreH6HEzFm5kMj/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>If you split every part of a fraction equally into the same number of smaller parts, you make an equivalent fraction: “If I divide each part into ___ equal parts, then ___ is equivalent to ___.”</p>
<div class="dnm"><b>Do not miss:</b> split EVERY part, split it equally, and not only in 2. The shaded amount stays the same; the fraction looks different.</div>
<h4>Key model</h4><p>A bar split into smaller parts, then the fraction wall read straight down.</p>
<h4>Avoid</h4><p>A bare × or ÷ rule with no picture. Implying parts can only be split in two. Going beyond 1 before within 1 is secure.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: divide facts, time, subtract 3-digit numbers, place value.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Equivalent: 1/2 and 2/4 are the same amount.</li><li>Read a bar: parts and shaded parts.</li><li>Numerator and denominator.</li></ul>
<div class="dnm"><b>Gate:</b> if equivalent is not secure, stay here. Run the instructional assistant pre-teach: shade 1/2 on a strip, split each part into 2 (2/4), then into 3 (3/6). Same shaded amount, more parts.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>equivalent</b> = the same amount</li><li><b>split equally</b> = into same-size parts</li><li><b>fraction family</b> = all the fractions equal to one amount</li></ul>
<h4>Teacher words</h4><ul><li>“Split each part into the same number of equal smaller parts.”</li><li>“How many other ways could you split each part?”</li><li>“Why must you split ALL the parts, and split them equally?”</li><li>“Is the shaded amount still the same?”</li></ul>
<h4>Routine</h4><p>Shade it, split each part, count the new parts, say it, write it.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Start with a shaded bar (3/5).</li><li>Split every part into the same number of equal parts.</li><li>Count the new shaded parts and the new total.</li><li>Say the stem: “3/5 is equivalent to 6/10.”</li><li>Try a different split (into 3) to grow the family.</li></ol>
<h4>Watch for</h4><ul><li><b>Splits only some parts:</b> “Split ALL the parts the same way, then recount.”</li><li><b>Counts lines, not parts:</b> “Count the equal parts shaded, then all the parts.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A counts all the parts, partner B counts the shaded parts; both say the stem; swap.</p>
<h4>Watch for</h4><ul><li><b>Same numerator = equal (Ali):</b> “Does the shading end in the same place?”</li><li><b>“Family” unclear:</b> point down a wall column: “all equal to 1/3”.</li></ul>
<h4>If stuck</h4><p>Pre-fold a strip so the parts are equal. Ask “same shaded amount?” before naming the fraction.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep fraction strips and a fraction wall on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: split each part equally and build one family with the wall. Leave the ★★★ Mariam and Amir problems until splitting is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>2/3 split into 3: 6/9. Shows: splits each part equally and recounts.</li><li>One fraction equal to 4/6: 2/3 or 8/12. Shows: chooses a split (or joins parts) to write any equivalent fraction (NF test Q9).</li></ul>
<h4>Show call</h4><p>Noor splits each quarter of 1/4 into 4 equal parts and writes 1/16. “Do you agree?” (No: 16 parts, 4 of them shaded, so 1/4 = 4/16. Count the new shaded parts.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: the 4 warm-up boxes and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“If I divide each part into ___ equal parts, ___ is equivalent to ___.” “3/5 = 6/10 = 9/15: they are the same amount.”</p><h4>Support</h4><p>Fraction strips, a fraction wall and colored pencils.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    ell="Point to the key word in each box: “divide”, “time”, “minus”, “thousands”.",
    tier2="Read the boxes aloud. Have a multiplication chart, a clock, base ten blocks and a place value chart.",
    watch="Students who read the clock as 3:30 (hands swapped). Response: “The short hand shows the hour. The long hand shows the minutes.”")
L["learn_guide"] = _gd(intro="In this lesson we will split every part equally to find a family of equivalent fractions.", point="Split every part equally: the shading ends in the same place, so it is the same amount. There are more parts, and more of them are shaded, by the same number of times.",
                       ell="Pre-teach 3 words only: equivalent, split equally, fraction family. Point down a wall column: “all the same amount”.",
                       student="“If I divide each part into ___ equal parts, ___ is equivalent to ___.” Rehearse: choral, partner, on your own.",
                       tier2="Model before procedure: fold or split a paper strip before writing anything. Keep the bar visible.")
for p, g in zip(L["prereq"], [
    _gd(intro="In this problem we check if 1/2 and 2/4 are the same amount.",
        point="Equivalent means the same amount.", say="“Does the shading end in the same place?”",
        ell="Frame: “1/2 and 2/4 are the same amount.” Run a finger along both bars.",
        tier2="Lay one paper strip on top of the other to compare.",
        watch="Saying no because 2/4 has more parts. Response: “More parts, but is the shaded amount the same?”",
        stuck="Gate: if equivalent is not secure, run the instructional assistant pre-teach (1/2 to 2/4 to 3/6) before the lesson."),
    _gd(intro="In this problem we count the equal parts and the shaded parts.",
        point="Count all the equal parts, then the shaded parts.", say="“How many equal parts? How many shaded?”",
        ell="Frame: “There are ___ equal parts. ___ are shaded.”",
        tier2="Touch and count each part; tick each shaded part.",
        watch="Counting only the white parts (4). Response: “All the parts first: 6. Then the shaded: 2.”"),
    _gd(intro="In this problem we find the denominator.",
        point="The denominator is the bottom number: how many equal parts.", say="“Top is shaded, bottom is all the parts.”",
        ell="Point: top = numerator, bottom = denominator. Chorus both words.",
        tier2="Forced choice: “Is the denominator on the top or the bottom?”",
        watch="Choosing 3. Response: “The denominator is the bottom number. It tells all the parts.”"),
]): p["guide"] = g
for p, g in zip(L["ido"], [
    _gd(intro="In this problem we split each fifth into 2 equal parts.",
        point="Split every part into 2: 3/5 = 6/10.", say="“Split each part into the same number of equal smaller parts.”",
        student="“If I divide each part into 2 equal parts, 3/5 is equivalent to 6/10.”",
        ell="Gesture “split” with a chopping hand. Frame: “If I divide each part into ___ …”",
        tier2="Fold a fifths strip in half; count the new parts.",
        steps="1. Split every fifth. 2. Count all the parts: 10. 3. Count the shaded parts: 6. 4. Write 6/10.",
        watch="Writing 3/10 (counting old shaded parts). Response: “Count the new small parts that are shaded.”"),
    _gd(intro="In this problem we split each fifth into 3 equal parts.",
        point="Not only halves: split each part into 3 for 9/15.", say="“How else could you split each part?”",
        student="“3/5 = 6/10 = 9/15. They are the same amount.”",
        ell="Pre-teach “family”: “all the fractions equal to 3/5.”",
        tier2="Keep the first split bar beside the new one.",
        watch="“You can only split in half.” Response: “Split each into 3. Is the shading the same? Yes.”"),
    _gd(intro="In this problem we split each quarter into 3 equal parts.",
        point="Split EVERY part, not only the shaded one.", say="“Every quarter gets two lines.”",
        student="“If I divide each part into 3 equal parts, 1/4 is equivalent to 3/12.”",
        ell="Frame: “1/4 is equivalent to ___.”",
        tier2="Tick each quarter once it has its dashed lines.",
        watch="Splitting only the shaded quarter (writing 3/6). Response: “Split ALL the parts the same way, then recount.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="In this problem we split each part 2 ways. We complete the family.",
        point="Two splits give two members of one family.", say="“Split into 2, then into 3.”",
        student="“2/4 = 4/8 = 6/12.”",
        ell="Partners use the stem for each bar, then read the family aloud.",
        tier2="Do the top bar first; cover the second until the first is done.",
        watch="Writing 4/12 for the second bar. Response: “Count the shaded small parts again: 6.”"),
    _gd(intro="In this problem we read a family straight down the fraction wall.",
        point="Read a family straight down the wall.", say="“The shading ends in the same place.”",
        student="“2/3 = 4/6 = 8/12.”",
        ell="Point down the wall edge while saying “all equal”. Frame: “2/3 is equivalent to ___.”",
        tier2="Lay a ruler on the edge of the shading.",
        watch="Counting the white parts. Response: “Count only the shaded parts in each row.”"),
    _gd(intro="In this problem we read a family straight up the fraction wall.",
        point="A family can go up the wall too: fewer, bigger parts.", say="“Start at 4/12. Move up.”",
        student="“4/12 = 2/6 = 1/3.”",
        ell="Frame: “4/12 is the same amount as ___.”",
        tier2="Lay a ruler on the edge of the shading.",
        watch="Writing 2/3. Response: “How many thirds are shaded? Count: 1.”"),
    _gd(intro="In this problem we check what Ali says.",
        point="Same numerator does not mean equivalent.", say="“Same length bars. Does the shading end in the same place?”",
        student="“I disagree. 2/5 is less than 2/4.”",
        ell="Pre-teach “agree / disagree” with thumbs up / down. Frame: “I disagree because ___.”",
        tier2="Cut out both bars and lay them on top of each other.",
        watch="Agreeing because both have 2 shaded. Response: “Are the parts the same size? Fifths are smaller.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem we shade the bottom bar. Show the same amount as 1/2.",
        point="Shade the same amount on a split bar.",
        steps="1. Shade the same part as the top bar. 2. Count all the small parts. 3. Count the shaded small parts. 4. Write it.",
        tell="“Your shading must end in the same place as the top bar.”",
        ell="Frame: “1/2 is equivalent to ___.”",
        tier2="Lay a ruler down from the end of the top shading.",
        watch="Shading 1 small part. Response: “Shade under all of the top shading.”"),
    _gd(intro="In this problem we shade the bottom bar. Show the same amount as 1/2.",
        point="Shade the same amount: halves into eighths.",
        steps="1. Shade under the top shading. 2. Count all parts: 8. 3. Count shaded. 4. Write it.",
        tell="“Count the small parts, not the dashed lines.”",
        ell="Frame: “If I divide each part into 4 equal parts, 1/2 is ___.”",
        tier2="Number each small part 1 to 8.",
        watch="Writing 3/8 (counting lines). Response: “Count the shaded spaces, not the lines.”"),
    _gd(intro="In this problem we shade the bottom bar. Show the same amount as 1/4.",
        point="Shade the same amount: quarters into eighths.",
        steps="1. Shade under the top shading. 2. Count all parts. 3. Count shaded. 4. Write it.",
        tell="“Look at the top bar first. How much is shaded?”",
        ell="Frame: “1/4 is equivalent to ___.”",
        tier2="Cover the top bar except the shaded quarter.",
        watch="Writing 1/8. Response: “The shaded quarter is now 2 small parts.”"),
    _gd(intro="In this problem we use the fraction wall. Complete the family of 1/2.",
        point="★★ Read a family down the wall.",
        steps="1. Find 1/2 on the top row. 2. Go straight down. 3. Count the shaded parts in each row. 4. Write each one.",
        tell="“All the shading ends in the same place. Count it in each row.”",
        ell="Point down the wall: “all equal to 1/2.”",
        tier2="Lay a ruler on the edge of the shading.",
        watch="Writing 1/4 and 1/8 (copying the numerator). Response: “Count the shaded parts in that row.”"),
    _gd(intro="In this problem we use the fraction wall. Complete the family of 1/5.",
        point="★★ A family with fifths.",
        steps="1. Find 1/5. 2. Go straight down. 3. Count the tenths shaded. 4. Count the fifteenths shaded.",
        tell="“Each fifth splits into 2 tenths and into 3 fifteenths.”",
        ell="Frame: “1/5 = ___ = ___. They are a family.”",
        tier2="Use a ruler down the edge; count tenths first.",
        watch="Writing 2/15. Response: “Count the shaded parts in the bottom row: 3.”"),
    _gd(intro="In this problem we count the parts in each bar. Complete the family of 2/5.",
        point="★★ Split the same fraction two ways.",
        steps="1. Middle bar: each fifth into 2. Count. 2. Bottom bar: each fifth into 3. Count. 3. Write the family.",
        tell="“All the bars show 2/5. Only the number of small parts changes.”",
        ell="Frame: “If I divide each part into ___ equal parts, 2/5 is ___.”",
        tier2="Do one bar at a time; cover the other.",
        watch="Writing 6/10 (counting unshaded). Response: “Count the shaded small parts.”"),
    _gd(intro="In this problem we find Mariam's mistake.",
        point="★★★ Mariam split only one part.", student="“Mariam split only one part. Split every part: 1/3 = 2/6.”",
        steps="1. Look at each third. 2. Is every third split? 3. Say Mariam's mistake. 4. Split all of them: 2/6.",
        tell="“Check every part. Is every part split the same way?”",
        ell="Frame: “Mariam's mistake is ___.”",
        tier2="Give a strip to split correctly, then compare.",
        watch="Agreeing because 2 parts are shaded. Response: “Are all 4 parts the same size?”",
        reveals="Whether the student knows all parts must be split equally."),
    _gd(intro="In this problem we check what Amir says.",
        point="★★★ You can split into 3, 4 … not only halves.", student="“I disagree. Split each part into 3: 1/3 = 3/9.”",
        steps="1. Read Amir. 2. Look at the bar: each third is split into 3. 3. Count: 3/9. 4. Can halving make ninths?",
        tell="“Look at how each part is split. Is it in half?”",
        ell="Thumbs up / down for agree. Frame: “I disagree because ___.”",
        tier2="Halve a strip twice (sixths, twelfths) and look for ninths.",
        watch="Agreeing with Amir. Response: “Split each part into 3. Do you still get an equivalent fraction?”",
        reveals="Whether the student sees splitting into any equal number."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="In this problem we split each third into 3 equal parts.",
        point="Split each part equally and recount.",
        ell="Read the prompt aloud. Frame: “2/3 is equivalent to ___.”",
        tier2="Allow a paper strip.",
        watch="Writing 2/9. Response: “Count the shaded small parts.”",
        reveals="Splits each part equally and recounts: 6/9."),
    _gd(intro="In this problem we write one fraction equal to 4/6.",
        point="Split each sixth into 2 equal parts (8/12), or join the sixths in pairs (2/3): the shaded amount stays the same.",
        steps=["Look at the bar: 4 of 6 parts shaded.", "Split each part into 2: 8 of 12. Or join pairs: 2 of 3.", "Write one of them."],
        ell="Frame: “4/6 is equivalent to ___.”",
        tier2="Allow the fraction wall.",
        watch="Writing 5/7 (adding 1 to both). Response: “Split each part equally. How many parts now? How many shaded?”",
        reveals="Writes any equivalent fraction (assessment format: list one equivalent fraction)."),
]): p["guide"] = g

finish(L, {})


# ---------- Visual / concrete support card for every problem (QA 27 Nov) ----------
S = lambda concrete, visual, say, ideas, tools: dict(concrete=concrete, visual=visual, say=say, ideas=ideas, tools=tools)
FB = lambda d, k, bars=1: {"k": "fractionbar", "den": d, "shaded": k, "bars": bars}
FL = lambda *dens: {"k": "fractionlines", "dens": list(dens), "to": 1}


def SPL(d, k, m, ideas=None):
    """support: split each of d parts (k shaded) into m equal parts."""
    return S([f"Fold a paper strip into {d} equal parts. Shade {k}.", f"Fold each part again into {m}.", f"Count all the small parts: {d * m}. Count the shaded ones: {k * m}."],
             [f"Draw a bar in {d} parts. Shade {k}.", f"Draw {m - 1} dashed line{'s' if m > 2 else ''} in EVERY part.", f"Write {k * m} over {d * m}."],
             f"“Split every part into {m}. The shading stays the same, so the fractions are equal.”",
             ideas or "Lay the new strip on the old one: the shading ends in the same place.", [FB(d, k), FB(d * m, k * m)])


_SUP = {
    "prereq": [
        S(["Take a halves strip and a quarters strip.", "Shade 1 half and 2 quarters.", "Lay one on the other: the same length."], ["Draw 2 bars the same length.", "Shade 1 of 2 and 2 of 4.", "Draw a line down: the shading ends in the same place."],
          "“Equivalent means the same amount.”", "Fold a paper strip in half, then in half again.", [FB(2, 1), FB(4, 2)]),
        S(["Put 6 cubes in a row. Make 2 of them red.", "Count all: 6. Count red: 2."], ["Number each part 1 to 6.", "Tick the shaded parts."],
          "“All the equal parts first, then the shaded parts.”", "Touch each part as you count.", [FB(6, 2)]),
        S(["Shade 3 parts of a fifths strip.", "Count all the parts: 5. That is the denominator."], ["Draw a bar in 5 parts. Shade 3.", "Write 5 under the line: all the parts."],
          "“The bottom number tells how many equal parts in 1 whole.”", "Point: top is shaded, bottom is all.", [FB(5, 3)]),
    ],
    "ido": [SPL(5, 3, 2), SPL(5, 3, 3, "Keep the bar split in 2 next to it: 6 tenths and 9 fifteenths are the same amount."), SPL(4, 1, 3, "Tick each quarter once it has its 2 dashed lines.")],
    "wedo": [
        SPL(4, 2, 2, "Then split each quarter into 3: 6 of 12."),
        S(["Lay thirds, sixths and twelfths strips under each other.", "Shade 2 thirds.", "Shade sixths and twelfths up to the same place: 4 and 8."], ["Draw a ruler line down from the end of 2 thirds.", "Count the parts before the line in each row."],
          "“The shading ends in the same place, so they are equal.”", "Use a ruler on the edge of the shading.", [FL(3, 6, 12), FB(3, 2)]),
        S(["Shade 4 twelfths on a strip.", "Lay a sixths strip above: 2 sixths cover the same.", "Lay a thirds strip above: 1 third covers the same."], ["Draw a line up from the end of 4 twelfths.", "Count the bigger parts before the line."],
          "“Going up the wall, the parts are bigger, so there are fewer of them.”", "Use a ruler on the edge of the shading.", [FL(3, 6, 12), FB(12, 4)]),
        S(["Shade 2 fifths and 2 quarters on 2 strips the same length.", "Lay them side by side.", "The shading ends in different places."], ["Draw 2 bars the same length.", "Shade 2 of 5 and 2 of 4.", "Draw a line down from the end of 2 quarters."],
          "“Same numerator does not mean the same amount. Fifths are smaller parts.”", "Cut out both bars and lay one on the other.", [FB(5, 2), FB(4, 2)]),
    ],
    "youdo": [SPL(2, 1, 3), SPL(2, 1, 4), SPL(4, 1, 2),
              S(["Lay halves, quarters and eighths strips under each other.", "Shade 1 half.", "Shade quarters and eighths to the same place: 2 and 4."], ["Draw a ruler line down from the end of 1 half.", "Count the shaded parts in each row."],
                "“All the shading ends in the same place.”", "Use a ruler on the edge of the shading.", [FL(2, 4, 8), FB(2, 1)]),
              S(["Lay fifths, tenths and fifteenths strips under each other.", "Shade 1 fifth.", "Shade tenths and fifteenths to the same place: 2 and 3."], ["Draw a ruler line down from the end of 1 fifth.", "Count the shaded parts in each row."],
                "“Each fifth is 2 tenths, or 3 fifteenths.”", "Count the tenths first.", [FB(5, 1), FB(10, 2), FB(15, 3)]),
              SPL(5, 2, 2, "Then split each fifth into 3: 6 of 15."),
              S(["Fold a strip into thirds. Shade 1.", "Fold only the shaded third: the parts are not equal now.", "Fold EVERY third in 2: 2 of 6."], ["Draw Mariam's bar.", "Draw dashed lines in every third.", "Count: 2 shaded of 6."],
                "“Split every part, or the parts are not equal.”", "Ask: are all the parts the same size?", [FB(3, 1), FB(6, 2)]),
              S(["Fold a thirds strip: shade 1.", "Fold each third into 3: 3 of 9.", "Halving gives sixths or twelfths, never ninths."], ["Draw a bar in thirds with 2 dashed lines in each part.", "Count: 3 shaded of 9."],
                "“We can split each part into 2, 3, 4 ... not only halves.”", "Halve a strip twice and look for ninths.", [FB(3, 1), FB(9, 3)])],
    "exit": [SPL(3, 2, 3, "Exit ticket: support only after the student tries alone."),
             S(["Fold a sixths strip. Shade 4.", "Fold each sixth in 2: 8 of 12. Or join the sixths in pairs: 2 of 3."], ["Draw a bar in 6 parts, 4 shaded.", "Draw a dashed line in every part. Count."],
               "“Split every part equally, or join equal parts. The shading stays the same.”", "Exit ticket: support only after the student tries alone.", [FB(6, 4), FB(12, 8), FB(3, 2)])],
}
for _sec, _ss in _SUP.items():
    assert len(_ss) == len(L[_sec]), _sec
    for _p, _s in zip(L[_sec], _ss):
        _p["guide"] = _p.get("guide", "") + _gd(support=_s)

# ---------- Warm-up teacher wording, tools and support for each of the 4 boxes (QA 27 Nov) ----------
L["warm4_guides"] = [
    _gd(intro="In this box we divide 36 ÷ 4.", steps=["Share 36 into 4 equal groups.", "Think: 4 × ? = 36.", "4 × 9 = 36, so 9."],
        point="Division undoes multiplication: 4 × 9 = 36, so 36 ÷ 4 = 9.", ell="Frame: “36 ÷ 4 = ___.”", tier2="Give a multiplication chart, 4s column.",
        watch="Writing 32 (36 − 4). Response: “÷ means share into equal groups.”", tools=[{"k": "barmodel", "mode": "share", "total": 36, "groups": 4, "each": "?", "answer": 9}, {"k": "multchart", "col": 4}],
        support=dict(concrete=["Share 36 counters into 4 cups, 1 at a time.", "Count 1 cup: 9."], visual=["Draw 4 circles.", "Draw dots in turn until 36.", "Count 1 circle."],
                     say="“4 times what is 36?”", ideas="Count in 4s to 36 on fingers.", tools=[{"k": "equalgroups", "groups": 4, "each": "?", "total": 36, "answer": 9}])),
    _gd(intro="In this box we read the time.", steps=["The short hand is just past 6: the hour is 6.", "The long hand is on 3: count in 5s, 15 minutes.", "Write 6:15."],
        point="The long hand counts minutes in 5s: 3 numbers is 15 minutes.", ell="Frame: “It is ___ : ___.”", tier2="Give a clock with hands.",
        watch="Writing 3:30 (hands swapped). Response: “The short hand shows the hour.”", tools=[{"k": "clock", "time": "6:15"}],
        support=dict(concrete=["Set a play clock to 6:00.", "Move the long hand to 3: 5, 10, 15."], visual=["Draw the clock face.", "Write 5, 10, 15 next to 1, 2, 3."],
                     say="“Short hand: hour. Long hand: minutes in 5s.”", ideas="15 minutes is a quarter of the way round.", tools=[{"k": "clock", "time": "6:15"}])),
    _gd(intro="In this box we subtract 604 − 258.", steps=["Ones: 4 − 8? No tens to exchange: exchange 1 hundred for 10 tens.", "Exchange 1 ten for 10 ones: 14 − 8 = 6.", "Tens: 9 − 5 = 4.", "Hundreds: 5 − 2 = 3. Answer: 346."],
        point="With 0 tens, we exchange a hundred first, then a ten.", ell="Frame: “604 − 258 = ___.”", tier2="Give base 10 blocks to make 604.",
        watch="Writing 454 (smaller from bigger in each column). Response: “Top number first: 4 − 8. Exchange.”", tools=[{"k": "column", "op": "−", "a": 604, "b": 258}],
        support=dict(concrete=["Make 604 with 6 hundreds and 4 ones.", "Exchange 1 hundred for 10 tens, then 1 ten for 10 ones.", "Take away 258. Count: 346."],
                     visual=["Draw a number line.", "Count on from 258 to 300 (42), then to 600 (300), then to 604 (4).", "42 + 300 + 4 = 346."],
                     say="“No tens? Exchange a hundred first.”", ideas="Count on from 258 instead of taking away.", tools=[{"k": "column", "op": "−", "a": 604, "b": 258}])),
    _gd(intro="In this box we write a number from a place value chart.", steps=["Read each column: 5 hundreds, 2 tens, 4 ones.", "Write the digits in order.", "Write 524."],
        point="Each digit's place gives its value: the 5 is 5 hundreds.", ell="Frame: “The number is ___.”", tier2="Give place value counters.",
        watch="Writing 524 with the digits mixed. Response: “Read from the hundreds to the ones.”", tools=[{"k": "pvchart", "digits": 524}],
        support=dict(concrete=["Put 5 hundred, 2 ten and 4 one counters on a chart.", "Read the counts in order: 524."], visual=["Copy the chart.", "Read it aloud: five hundred twenty-four."],
                     say="“Hundreds, tens, ones: in that order.”", ideas="Use arrow cards: 500 + 20 + 4.", tools=[{"k": "pvchart", "digits": 524}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g

# ---------- best tools (G3 best-tools wave, 27 Nov; handoff/team/BESTTOOLS.md) ----------
# Each problem's 2-3 best tools, best first, pre-loaded with its own numbers (rank 1 = the model that shows the
# problem's structure; planned tools show as coming soon, at least one built tool in every row), then the Visual /
# concrete support card's (concrete_tool, visual_tool). Called last, after any no_slash / post-processing.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "barmodel", "mode": "share", "total": 36, "groups": 4, "each": "?", "answer": 9}, {"k": "array", "rows": 4, "cols": 9, "showTotal": True}, {"k": "sharemat", "total": 36, "groups": 4, "mode": "share", "answer": 9}],
        [{"k": "clock", "time": "6:15"}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "all", "marks": [{"at": 15, "show": "?", "answer": 15}], "label": "Minutes past the hour"}, {"k": "countingstick", "step": 5, "ask": [3]}],
        [{"k": "base10", "a": 604, "b": 258, "op": "-", "cols": ["H", "T", "O"]}, {"k": "column", "op": "-", "a": 604, "b": 258}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 604}],
        [{"k": "pvchart", "digits": 524}, {"k": "base10", "a": 524, "op": "show", "cols": ["H", "T", "O"]}, {"k": "arrowcards", "n": 524, "split": True}],
    ],
    "prereq": [
        [{"k": "fractionstrips", "dens": [1, 2, 4], "shade": {"2": 1, "4": 2}}, {"k": "numberline", "from": 0, "to": 1, "den": 2, "labels": "ends", "marks": [{"at": "1/2", "show": "?"}]}, {"k": "fractionbar", "den": 2, "shaded": 1, "bars": 1}],
        [{"k": "fractionstrips", "dens": [1, 6], "shade": {"6": 2}}, {"k": "numberline", "from": 0, "to": 1, "den": 6, "labels": "ends", "marks": [{"at": "2/6", "show": "?"}]}, {"k": "fractionbar", "den": 6, "shaded": 2, "bars": 1}],
        [{"k": "fractionstrips", "dens": [1, 5], "shade": {"5": 3}}, {"k": "numberline", "from": 0, "to": 1, "den": 5, "labels": "ends", "marks": [{"at": "3/5", "show": "?"}]}, {"k": "fractionbar", "den": 5, "shaded": 3, "bars": 1}],
    ],
    "ido": [
        [{"k": "fractionstrips", "dens": [1, 5, 10], "shade": {"5": 3, "10": 6}}, {"k": "numberline", "from": 0, "to": 1, "den": 5, "labels": "ends", "marks": [{"at": "3/5", "show": "?"}]}, {"k": "fractionbar", "den": 5, "shaded": 3, "bars": 1}],
        [{"k": "fractionstrips", "dens": [1, 5, 15], "shade": {"5": 3, "15": 9}}, {"k": "numberline", "from": 0, "to": 1, "den": 5, "labels": "ends", "marks": [{"at": "3/5", "show": "?"}]}, {"k": "fractionbar", "den": 5, "shaded": 3, "bars": 1}],
        [{"k": "fractionstrips", "dens": [1, 4, 12], "shade": {"4": 1, "12": 3}}, {"k": "numberline", "from": 0, "to": 1, "den": 4, "labels": "ends", "marks": [{"at": "1/4", "show": "?"}]}, {"k": "fractionbar", "den": 4, "shaded": 1, "bars": 1}],
    ],
    "wedo": [
        [{"k": "fractionstrips", "dens": [1, 4, 8], "shade": {"4": 2, "8": 4}}, {"k": "numberline", "from": 0, "to": 1, "den": 4, "labels": "ends", "marks": [{"at": "2/4", "show": "?"}]}, {"k": "fractionbar", "den": 4, "shaded": 2, "bars": 1}],
        [{"k": "fractionlines", "dens": [3, 6, 12], "to": 1}, {"k": "fractionstrips", "dens": [1, 3, 6, 12], "shade": {"3": 2}}, {"k": "numberline", "from": 0, "to": 1, "den": 3, "labels": "ends", "marks": [{"at": "2/3", "show": "?"}]}],
        [{"k": "fractionlines", "dens": [3, 6, 12], "to": 1}, {"k": "fractionstrips", "dens": [1, 3, 6, 12], "shade": {"12": 4}}, {"k": "numberline", "from": 0, "to": 1, "den": 12, "labels": "ends", "marks": [{"at": "4/12", "show": "?"}]}],
        [{"k": "fractionstrips", "dens": [1, 4, 5], "shade": {"5": 2, "4": 2}}, {"k": "numberline", "from": 0, "to": 1, "den": 5, "labels": "ends", "marks": [{"at": "2/5", "show": "?"}]}, {"k": "fractionbar", "den": 5, "shaded": 2, "bars": 1}],
    ],
    "youdo": [
        [{"k": "fractionstrips", "dens": [1, 2, 6], "shade": {"2": 1, "6": 3}}, {"k": "numberline", "from": 0, "to": 1, "den": 2, "labels": "ends", "marks": [{"at": "1/2", "show": "?"}]}, {"k": "fractionbar", "den": 2, "shaded": 1, "bars": 1}],
        [{"k": "fractionstrips", "dens": [1, 2, 8], "shade": {"2": 1, "8": 4}}, {"k": "numberline", "from": 0, "to": 1, "den": 2, "labels": "ends", "marks": [{"at": "1/2", "show": "?"}]}, {"k": "fractionbar", "den": 2, "shaded": 1, "bars": 1}],
        [{"k": "fractionstrips", "dens": [1, 4, 8], "shade": {"4": 1, "8": 2}}, {"k": "numberline", "from": 0, "to": 1, "den": 4, "labels": "ends", "marks": [{"at": "1/4", "show": "?"}]}, {"k": "fractionbar", "den": 4, "shaded": 1, "bars": 1}],
        [{"k": "fractionlines", "dens": [2, 4, 8], "to": 1}, {"k": "fractionstrips", "dens": [1, 2, 4, 8], "shade": {"2": 1}}, {"k": "numberline", "from": 0, "to": 1, "den": 2, "labels": "ends", "marks": [{"at": "1/2", "show": "?"}]}],
        [{"k": "fractionstrips", "dens": [1, 5, 10, 15], "shade": {"5": 1, "10": 2, "15": 3}}, {"k": "numberline", "from": 0, "to": 1, "den": 5, "labels": "ends", "marks": [{"at": "1/5", "show": "?"}]}, {"k": "fractionbar", "den": 5, "shaded": 1, "bars": 1}],
        [{"k": "fractionstrips", "dens": [1, 5, 10], "shade": {"5": 2, "10": 4}}, {"k": "numberline", "from": 0, "to": 1, "den": 5, "labels": "ends", "marks": [{"at": "2/5", "show": "?"}]}, {"k": "fractionbar", "den": 5, "shaded": 2, "bars": 1}],
        [{"k": "fractionstrips", "dens": [1, 3, 6], "shade": {"3": 1, "6": 2}}, {"k": "numberline", "from": 0, "to": 1, "den": 3, "labels": "ends", "marks": [{"at": "1/3", "show": "?"}]}, {"k": "fractionbar", "den": 3, "shaded": 1, "bars": 1}],
        [{"k": "fractionstrips", "dens": [1, 3, 9], "shade": {"3": 1, "9": 3}}, {"k": "numberline", "from": 0, "to": 1, "den": 3, "labels": "ends", "marks": [{"at": "1/3", "show": "?"}]}, {"k": "fractionbar", "den": 3, "shaded": 1, "bars": 1}],
    ],
    "exit": [
        [{"k": "fractionstrips", "dens": [1, 3, 9], "shade": {"3": 2, "9": 6}}, {"k": "numberline", "from": 0, "to": 1, "den": 3, "labels": "ends", "marks": [{"at": "2/3", "show": "?"}]}, {"k": "fractionbar", "den": 3, "shaded": 2, "bars": 1}],
        [{"k": "fractionstrips", "dens": [1, 3, 6, 12], "shade": {"6": 4, "12": 8, "3": 2}}, {"k": "numberline", "from": 0, "to": 1, "den": 6, "labels": "ends", "marks": [{"at": "4/6", "show": "?"}]}, {"k": "fractionbar", "den": 6, "shaded": 4, "bars": 1}],
    ],
})
set_support_tools(L, {
    "warm": [
        ({"k": "sharemat", "total": 36, "groups": 4, "mode": "share", "answer": 9}, {"k": "equalgroups", "groups": 4, "each": "?", "total": 36, "answer": 9}),
        ({"k": "clock", "time": "6:15"}, {"k": "clock", "time": "6:15"}),
        ({"k": "column", "op": "-", "a": 604, "b": 258}, {"k": "base10", "a": 604, "b": 258, "op": "-", "cols": ["H", "T", "O"]}),
        ({"k": "pvchart", "digits": 524}, {"k": "pvchart", "digits": 524}),
    ],
    "prereq": [
        ({"k": "paperfold", "shape": "strip", "parts": 2, "shade": 1}, {"k": "numberline", "from": 0, "to": 1, "den": 2, "labels": "ends", "marks": [{"at": "1/2", "show": "?"}]}),
        ({"k": "fractionbar", "den": 6, "shaded": 2, "bars": 1}, {"k": "fractionstrips", "dens": [1, 6], "shade": {"6": 2}}),
        ({"k": "paperfold", "shape": "strip", "parts": 5, "shade": 3}, {"k": "numberline", "from": 0, "to": 1, "den": 5, "labels": "ends", "marks": [{"at": "3/5", "show": "?"}]}),
    ],
    "ido": [
        ({"k": "paperfold", "shape": "strip", "parts": 5, "shade": 3}, {"k": "numberline", "from": 0, "to": 1, "den": 5, "labels": "ends", "marks": [{"at": "3/5", "show": "?"}]}),
        ({"k": "paperfold", "shape": "strip", "parts": 5, "shade": 3}, {"k": "fractionbar", "den": 5, "shaded": 3, "bars": 1}),
        ({"k": "paperfold", "shape": "strip", "parts": 4, "shade": 1}, {"k": "fractionbar", "den": 4, "shaded": 1, "bars": 1}),
    ],
    "wedo": [
        ({"k": "paperfold", "shape": "strip", "parts": 4, "shade": 2}, {"k": "numberline", "from": 0, "to": 1, "den": 4, "labels": "ends", "marks": [{"at": "2/4", "show": "?"}]}),
        ({"k": "paperfold", "shape": "strip", "parts": 3, "shade": 2}, {"k": "numberline", "from": 0, "to": 1, "den": 3, "labels": "ends", "marks": [{"at": "2/3", "show": "?"}]}),
        ({"k": "paperfold", "shape": "strip", "parts": 12, "shade": 4}, {"k": "numberline", "from": 0, "to": 1, "den": 12, "labels": "ends", "marks": [{"at": "4/12", "show": "?"}]}),
        ({"k": "paperfold", "shape": "strip", "parts": 5, "shade": 2}, {"k": "numberline", "from": 0, "to": 1, "den": 5, "labels": "ends", "marks": [{"at": "2/5", "show": "?"}]}),
    ],
    "youdo": [
        ({"k": "paperfold", "shape": "strip", "parts": 2, "shade": 1}, {"k": "fractionbar", "den": 2, "shaded": 1, "bars": 1}),
        ({"k": "paperfold", "shape": "strip", "parts": 2, "shade": 1}, {"k": "fractionbar", "den": 2, "shaded": 1, "bars": 1}),
        ({"k": "paperfold", "shape": "strip", "parts": 4, "shade": 1}, {"k": "numberline", "from": 0, "to": 1, "den": 4, "labels": "ends", "marks": [{"at": "1/4", "show": "?"}]}),
        ({"k": "paperfold", "shape": "strip", "parts": 2, "shade": 1}, {"k": "numberline", "from": 0, "to": 1, "den": 2, "labels": "ends", "marks": [{"at": "1/2", "show": "?"}]}),
        ({"k": "paperfold", "shape": "strip", "parts": 5, "shade": 1}, {"k": "numberline", "from": 0, "to": 1, "den": 5, "labels": "ends", "marks": [{"at": "1/5", "show": "?"}]}),
        ({"k": "paperfold", "shape": "strip", "parts": 5, "shade": 2}, {"k": "numberline", "from": 0, "to": 1, "den": 5, "labels": "ends", "marks": [{"at": "2/5", "show": "?"}]}),
        ({"k": "paperfold", "shape": "strip", "parts": 3, "shade": 1}, {"k": "fractionbar", "den": 3, "shaded": 1, "bars": 1}),
        ({"k": "paperfold", "shape": "strip", "parts": 3, "shade": 1}, {"k": "fractionbar", "den": 3, "shaded": 1, "bars": 1}),
    ],
    "exit": [
        ({"k": "paperfold", "shape": "strip", "parts": 3, "shade": 2}, {"k": "fractionbar", "den": 3, "shaded": 2, "bars": 1}),
        ({"k": "paperfold", "shape": "strip", "parts": 6, "shade": 4}, {"k": "numberline", "from": 0, "to": 1, "den": 6, "labels": "ends", "marks": [{"at": "4/6", "show": "?"}]}),
    ],
})

# Picture fixes G3 (Tim, 4 Dec: clocks): every analog clock prints at least 3.5 cm across (defs/_pic_size.py).
from defs._pic_size import clocks_on_paper as _clocks  # noqa: E402
_clocks(L)
