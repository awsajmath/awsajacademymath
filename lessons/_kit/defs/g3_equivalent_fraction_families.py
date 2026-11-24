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
    heads = ["Th", "H", "T", "O"]
    b = ""
    for i, (t, d) in enumerate(zip(heads, digits)):
        x = 4 + i * w
        b += f'<rect x="{x}" y="4" width="{w}" height="{h*0.7:.0f}" fill="#e9eef4" stroke="#222" stroke-width="2.5"/>'
        b += f'<text x="{x + w/2}" y="{4 + h*0.5:.0f}" font-family="Andika, sans-serif" font-size="24" font-weight="700" text-anchor="middle">{t}</text>'
        b += f'<rect x="{x}" y="{4 + h*0.7:.0f}" width="{w}" height="{h}" fill="white" stroke="#222" stroke-width="2.5"/>'
        b += f'<text x="{x + w/2}" y="{4 + h*0.7 + h*0.72:.0f}" font-family="Andika, sans-serif" font-size="36" font-weight="700" text-anchor="middle">{d}</text>'
    return svg._svg(8 + 4 * w, round(8 + h * 1.7), b)


CLOCK = _clock(6, 15)


def GROW(s):
    """an invisible white square first in the picture: the sheet sizes a picture from its write-in cells, so this
    lets a small check picture grow to fill its cell."""
    import re
    m = re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)"', s)
    q = round(min(140, max(24, float(m.group(1)) * 0.2)))
    i = s.index('>') + 1
    return s[:i] + f'<rect x="0" y="0" width="{q}" height="{q}" fill="white" stroke="white" stroke-width="0"/>' + s[i:]
PV = _pvchart("3524")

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
        dict(q=f'Write the number.<div class="vis">{PV}</div><p class="frame">{BOX}</p>', a="3,524",
             slide="3 thousands, 5 hundreds, 2 tens, 4 ones = ___", strand="Place value", when="last term", calc=False),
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
             work=yes_no() + f'<p class="frame">The shaded amounts are {BOX}.</p>', a="No. The shaded amounts are different (2/5 is less than 2/4)",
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
        dict(wide=True, prompt="Split each part of 2/3 into 3 equal parts. 2/3 = ___/9", svg=pic(split_bars(3, 2, 3, w=340), E((2, 3), "=", (None, 9))), work="", a="2/3 = 6/9"),
        dict(wide=True, prompt="Complete the family: 3/4 = ___/8 = ___/12", svg=E((3, 4), "=", (None, 8), "=", (None, 12)), work="", a="3/4 = 6/8 = 9/12"),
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
<div class="dnm"><b>Gate:</b> if equivalent is not secure, stay here. Run the TA pre-teach: shade 1/2 on a strip, split each part into 2 (2/4), then into 3 (3/6). Same shaded amount, more parts.</div>""",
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
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>2/3 split into 3: 6/9. Shows: splits each part equally and recounts.</li><li>3/4 = 6/8 = 9/12. Shows: builds a family, not just one step.</li></ul>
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
        stuck="Gate: if equivalent is not secure, run the TA pre-teach (1/2 to 2/4 to 3/6) before the lesson."),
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
    _gd(intro="Shade the bottom bar. Show the same amount as 1/2.",
        point="Shade the same amount on a split bar.",
        steps="1. Shade the same part as the top bar. 2. Count all the small parts. 3. Count the shaded small parts. 4. Write it.",
        tell="“Your shading must end in the same place as the top bar.”",
        ell="Frame: “1/2 is equivalent to ___.”",
        tier2="Lay a ruler down from the end of the top shading.",
        watch="Shading 1 small part. Response: “Shade under all of the top shading.”"),
    _gd(intro="Shade the bottom bar. Show the same amount as 1/2.",
        point="Shade the same amount: halves into eighths.",
        steps="1. Shade under the top shading. 2. Count all parts: 8. 3. Count shaded. 4. Write it.",
        tell="“Count the small parts, not the dashed lines.”",
        ell="Frame: “If I divide each part into 4 equal parts, 1/2 is ___.”",
        tier2="Number each small part 1 to 8.",
        watch="Writing 3/8 (counting lines). Response: “Count the shaded spaces, not the lines.”"),
    _gd(intro="Shade the bottom bar. Show the same amount as 1/4.",
        point="Shade the same amount: quarters into eighths.",
        steps="1. Shade under the top shading. 2. Count all parts. 3. Count shaded. 4. Write it.",
        tell="“Look at the top bar first. How much is shaded?”",
        ell="Frame: “1/4 is equivalent to ___.”",
        tier2="Cover the top bar except the shaded quarter.",
        watch="Writing 1/8. Response: “The shaded quarter is now 2 small parts.”"),
    _gd(intro="Use the fraction wall. Complete the family of 1/2.",
        point="★★ Read a family down the wall.",
        steps="1. Find 1/2 on the top row. 2. Go straight down. 3. Count the shaded parts in each row. 4. Write each one.",
        tell="“All the shading ends in the same place. Count it in each row.”",
        ell="Point down the wall: “all equal to 1/2.”",
        tier2="Lay a ruler on the edge of the shading.",
        watch="Writing 1/4 and 1/8 (copying the numerator). Response: “Count the shaded parts in that row.”"),
    _gd(intro="Use the fraction wall. Complete the family of 1/5.",
        point="★★ A family with fifths.",
        steps="1. Find 1/5. 2. Go straight down. 3. Count the tenths shaded. 4. Count the fifteenths shaded.",
        tell="“Each fifth splits into 2 tenths and into 3 fifteenths.”",
        ell="Frame: “1/5 = ___ = ___. They are a family.”",
        tier2="Use a ruler down the edge; count tenths first.",
        watch="Writing 2/15. Response: “Count the shaded parts in the bottom row: 3.”"),
    _gd(intro="Count the parts in each bar. Complete the family of 2/5.",
        point="★★ Split the same fraction two ways.",
        steps="1. Middle bar: each fifth into 2. Count. 2. Bottom bar: each fifth into 3. Count. 3. Write the family.",
        tell="“All the bars show 2/5. Only the number of small parts changes.”",
        ell="Frame: “If I divide each part into ___ equal parts, 2/5 is ___.”",
        tier2="Do one bar at a time; cover the other.",
        watch="Writing 6/10 (counting unshaded). Response: “Count the shaded small parts.”"),
    _gd(intro="Find Mariam's mistake.",
        point="★★★ Mariam split only one part.", student="“Mariam split only one part. Split every part: 1/3 = 2/6.”",
        steps="1. Look at each third. 2. Is every third split? 3. Say Mariam's mistake. 4. Split all of them: 2/6.",
        tell="“Check every part. Is every part split the same way?”",
        ell="Frame: “Mariam's mistake is ___.”",
        tier2="Give a strip to split correctly, then compare.",
        watch="Agreeing because 2 parts are shaded. Response: “Are all 4 parts the same size?”",
        reveals="Whether the student knows all parts must be split equally."),
    _gd(intro="Check what Amir says.",
        point="★★★ You can split into 3, 4 … not only halves.", student="“I disagree. Split each part into 3: 1/3 = 3/9.”",
        steps="1. Read Amir. 2. Look at the bar: each third is split into 3. 3. Count: 3/9. 4. Can halving make ninths?",
        tell="“Look at how each part is split. Is it in half?”",
        ell="Thumbs up / down for agree. Frame: “I disagree because ___.”",
        tier2="Halve a strip twice (sixths, twelfths) and look for ninths.",
        watch="Agreeing with Amir. Response: “Split each part into 3. Do you still get an equivalent fraction?”",
        reveals="Whether the student sees splitting into any equal number."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="Split each third into 3 equal parts.",
        point="Split each part equally and recount.",
        ell="Read the prompt aloud. Frame: “2/3 is equivalent to ___.”",
        tier2="Allow a paper strip.",
        watch="Writing 2/9. Response: “Count the shaded small parts.”",
        reveals="Splits each part equally and recounts: 6/9."),
    _gd(intro="Complete the family of 3/4.",
        point="Build a family, not just one step.",
        ell="Frame: “3/4 = ___ = ___.”",
        tier2="Allow the fraction wall.",
        watch="Writing 4/8 and 5/12 (adding 1). Response: “Split each quarter into 2: how many shaded?”",
        reveals="Builds a family: 6/8 and 9/12."),
]): p["guide"] = g

finish(L, {})
