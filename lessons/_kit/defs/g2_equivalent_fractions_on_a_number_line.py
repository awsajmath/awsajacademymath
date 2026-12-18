"""G2 · Equivalent fractions on a number line (support block lesson).
Sources: WRM Year 3 Spring Block 3 (Fractions A) Step 9 teaching slides, worksheet, TA pre-teach, answers and its
Guide D teaching guide (Curriculum Hub). Pictures are redrawn for SPED/ELL: 0 to 1 number lines of the SAME length
stacked with 0 and 1 lined up, an orange dashed line straight down through the fractions that are in line, and
stacked-fraction equations with write-in boxes. No multiply or divide rule (Guide D: not this step)."""
import math
import svg
from lessons import BOX, SBOX, choices, _gd
from defs._g4_fractions import eqm, col
from defs._g4_fractions_b import xeq
from defs.g4_recognise_equivalent_fractions import _frac, _box
from defs._cc_b2 import poly, finish, sheet_guide

E = lambda *items, fs=60: eqm(list(items), fs=fs)
pic = lambda *s: col(*s, gap=14)
ORANGE = "#E08A1E"
FNT = 'font-family="Andika, sans-serif"'


def lines(ds, w=340, fs=None, ring=(), boxes=None, hide=None, gap=None, lens=None, x0=24):
    """Number lines from 0 to 1 stacked one under another, all the same length (w) with 0 and 1 lined up.
    ds: the denominator of each line (top first). Every tick is labeled below as a stacked fraction; 0 and 1 are
    whole numbers. ring: fractions (n, d) to mark with an orange dashed line straight down through every line.
    boxes: {row: {tick, ...}} write-in boxes instead of labels. hide: {row: {tick, ...}} no label.
    lens: a different length for each line (a WRONG drawing, for a mistake problem)."""
    boxes, hide = boxes or {}, hide or {}
    fs = fs or {12: 18, 10: 21, 9: 22, 8: 24}.get(max(ds), 26)
    gap = gap or (fs * 2.6 + 34)
    body, y = "", 18
    ys = []
    for r, d in enumerate(ds):
        L_ = (lens[r] if lens else w)
        body += f'<line x1="{x0}" y1="{y}" x2="{x0 + L_}" y2="{y}" stroke="#222" stroke-width="3"/>'
        for i in range(d + 1):
            x = x0 + L_ * i / d
            big = i in (0, d)
            body += f'<line x1="{x:.1f}" y1="{y - (14 if big else 10)}" x2="{x:.1f}" y2="{y + (14 if big else 10)}" stroke="#222" stroke-width="{3 if big else 2}"/>'
            if i in boxes.get(r, ()):
                body += _box(x - fs * 0.7, y + 16, fs * 1.4, fs * 2.3)
            elif i in hide.get(r, ()):
                pass
            elif big:
                body += f'<text x="{x:.1f}" y="{y + 18 + fs * 1.1:.1f}" {FNT} font-size="{fs + 4}" font-weight="700" text-anchor="middle">{i // d}</text>'
            else:
                body += _frac(x, y + 18 + fs * 1.1, i, d, fs)
        ys.append(y)
        y += gap
    for n, d in ring:
        x = x0 + w * n / d
        body += f'<line x1="{x:.1f}" y1="{ys[0] - 16}" x2="{x:.1f}" y2="{ys[-1] + 16}" stroke="{ORANGE}" stroke-width="3" stroke-dasharray="7 6"/>'
        for yy in ys:
            body += f'<circle cx="{x:.1f}" cy="{yy}" r="6" fill="{ORANGE}"/>'
    W = x0 * 2 + max(lens or [w])
    # an invisible white square in the corner: the sheet sizes a picture from its write-in cells, so this lets the
    # lines grow to fill their cell (a picture with no cells keeps its small natural size)
    # (its size, 1/5 of the width, keeps a 2-line picture in a half-width cell)
    q = round(min(140, max(24, W * 0.2)))
    body = f'<rect x="0" y="0" width="{q}" height="{q}" fill="white" stroke="white" stroke-width="0"/>' + body
    s = svg._svg(round(W), round(y - gap + fs * 2.6 + 26), body)
    return s.replace('<svg ', '<svg data-write="1" ', 1) if boxes else s


def _clock(h, m, r=100):
    """a plain clock face: 12 numbers, hour and minute hands."""
    cx = cy = r + 6
    b = f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#fefefe" stroke="#222" stroke-width="4"/>'
    for k in range(1, 13):
        a = math.radians(k * 30 - 90)
        b += f'<text x="{cx + 0.78*r*math.cos(a):.1f}" y="{cy + 0.78*r*math.sin(a) + 9:.1f}" {FNT} font-size="26" font-weight="700" text-anchor="middle">{k}</text>'
    am = math.radians(m * 6 - 90); ah = math.radians((h % 12 + m / 60) * 30 - 90)
    b += f'<line x1="{cx}" y1="{cy}" x2="{cx + 0.62*r*math.cos(am):.1f}" y2="{cy + 0.62*r*math.sin(am):.1f}" stroke="#1f6fb2" stroke-width="5" stroke-linecap="round"/>'
    b += f'<line x1="{cx}" y1="{cy}" x2="{cx + 0.42*r*math.cos(ah):.1f}" y2="{cy + 0.42*r*math.sin(ah):.1f}" stroke="#222" stroke-width="7" stroke-linecap="round"/>'
    b += f'<circle cx="{cx}" cy="{cy}" r="6" fill="#222"/>'
    return svg._svg(2 * cx, 2 * cy, b)


NL = lambda d, marks=(): {"k": "numberline", "from": 0, "to": 1, "den": d, "marks": [round(k / d, 4) for k in marks]}
FL = lambda dens, marks=(): {"k": "fractionlines", "dens": list(dens), "marks": list(marks)}

L = dict(
    id="G2_Equivalent_fractions_on_a_number_line", warm_h=30, check_h=48,
    tools=["numberline", "fractionbar", "fractionstrips", "ruler"],
    grade="Grade 2",
    title="Equivalent fractions on a number line",
    ican="I can use number lines to find equivalent fractions.",
    ccss="3.NF.A.2, 3.NF.A.3.A",
    wrm="WRM Year 3 · Spring Block 3 · Step 9",
    student_intro="In this lesson we will use number lines to find fractions that are the same amount.",
    warm4=[
        dict(q='<p class="big">3 × 10 =</p>', a="30", slide="3 × 10 = ___", strand="Multiply", when="fluency", calc=True),
        dict(q=f'Write the time.<div class="vis">{_clock(4, 30)}</div><p class="frame">{BOX} : {BOX}</p>', a="4:30",
             slide="What time does the clock show?", strand="Time", when="last term", calc=False),
        dict(q='<p class="big">45 + 38 =</p>', a="83", slide="45 + 38 = ___", strand="Add and subtract", when="last month", calc=True),
        dict(q=f'Count the sides.<div class="vis">{poly(6, r=50)}</div><p class="frame">{BOX} sides</p>', a="6",
             slide="How many sides does a hexagon have?", strand="Shapes", when="last term", calc=False),
    ],
    prereq=[
        dict(q=f'Write the missing fraction.<div class="vis">{lines([4], w=230, fs=30, boxes={0: {2}}, x0=20)}</div>', a="2/4", slide="0, 1/4, ___, 3/4, 1: what is the missing fraction?"),
        dict(q=f'Write the whole number.<div class="vis">{xeq([(4, 4), "=", "box"], fs=56)}</div>', a="1", slide="4/4 = ___"),
        dict(q=f'Equivalent means:{choices(["the same amount", "bigger"])}', a="the same amount", slide="What does equivalent mean?"),
    ],
    intro=dict(
        vocab=[("equivalent", "the same amount"), ("number line", "numbers at points on a line"), ("in line", "straight up and down from each other")],
        svg=pic(lines([2, 4], w=380, ring=[(1, 2)]), E((1, 2), "=", (2, 4), fs=48)),
        rule="Use number lines of the same length. 0 and 1 line up. Fractions that are in line are equivalent.",
        stem="I know ___ is equivalent to ___ because they are in line.",
    ),
    ido=[
        dict(prompt="1/2 is in line with which quarter?", svg=pic(lines([2, 4], ring=[(1, 2)]), E((1, 2), "=", (None, 4))), work='', a="1/2 = 2/4",
             notes="SAY: 'Two lines. The same length. 0 is under 0. 1 is under 1.' Trace the orange line down from 1/2. 'It lands on 2/4. 1/2 is equivalent to 2/4.'"),
        dict(wide=True, prompt="1/3 and 2/3: find the ninths in line.", svg=pic(lines([3, 9], ring=[(1, 3), (2, 3)]), E((1, 3), "=", (None, 9)), E((2, 3), "=", (None, 9))), work='',
             a="1/3 = 3/9 and 2/3 = 6/9",
             notes="Trace each orange line down. SAY: '1/3 is in line with 3/9. 2/3 is in line with 6/9.' ASK: 'What do you notice?' (3 ninths in each third.)"),
        dict(prompt="Find the tenths in line with 1/5.", svg=pic(lines([5, 10], ring=[(1, 5)]), E((1, 5), "=", (None, 10))), work='', a="1/5 = 2/10",
             notes="SAY: 'Fifths on top, tenths below. Two lines lined up: a double number line.' Trace down from 1/5: '2/10. They are in line, so 1/5 is equivalent to 2/10.'"),
    ],
    wedo=[
        dict(prompt="Find the eighths in line with 1/4.", svg=pic(lines([4, 8], ring=[(1, 4)]), E((1, 4), "=", (None, 8))), work='', a="1/4 = 2/8",
             notes="Partner A traces the orange line. Partner B reads the eighth. Both say: 'I know 1/4 is equivalent to 2/8 because they are in line.'"),
        dict(prompt="Find the tenths in line with 1/2.", svg=pic(lines([2, 10]), E((1, 2), "=", (None, 10))), work='', a="1/2 = 5/10",
             notes="No orange line this time. Lay a ruler straight down from 1/2. ASK: 'Which tenth is in line?' (5/10.)"),
        dict(prompt="Find the fifths in line with 4/10.", svg=pic(lines([10, 5]), E((4, 10), "=", (None, 5))), work='', a="4/10 = 2/5",
             notes="Start on the top line at 4/10. Ruler straight down. SAY: 'Bigger parts below: fifths. 4/10 is in line with 2/5.'"),
        dict(prompt="Is 1/3 equivalent to 2/6? Circle.", svg=lines([3, 6]), work=choices(["Yes", "No"]), a="Yes. 1/3 and 2/6 are in line.",
             notes="ASK: 'Are 0 and 1 in line?' (Yes.) 'Is 2/6 straight under 1/3?' (Yes.) Chorus the stem."),
    ],
    youdo=[
        dict(stars=1, prompt="Find the sixths in line with 1/2.", svg=pic(lines([2, 6], ring=[(1, 2)]), E((1, 2), "=", (None, 6))), work='', a="3/6"),
        dict(stars=1, prompt="Find the sixths in line with 1/3.", svg=pic(lines([3, 6], ring=[(1, 3)]), E((1, 3), "=", (None, 6))), work='', a="2/6"),
        dict(stars=1, prompt="Find the eighths in line with 3/4.", svg=pic(lines([4, 8], ring=[(3, 4)]), E((3, 4), "=", (None, 8))), work='', a="6/8"),
        dict(stars=2, prompt="Find the tenths in line with 3/5.", svg=pic(lines([5, 10]), E((3, 5), "=", (None, 10))), work='', a="6/10"),
        dict(stars=2, prompt="Find the thirds in line with 4/6.", svg=pic(lines([6, 3]), E((4, 6), "=", (None, 3))), work='', a="2/3"),
        dict(stars=2, prompt="Find the twelfths in line with 5/6.", svg=pic(lines([6, 12]), E((5, 6), "=", (None, 12))), work='', a="10/12"),
        dict(stars=3, prompt="Ebtisam draws these lines. What mistake has Ebtisam made? Circle.", svg=lines([2, 4], lens=[170, 340]),
             work=choices(["The lines are not the same length.", "The lines start at 0."]).replace('<p class="choices">', '<p class="choices" style="display:flex;flex-direction:column;align-items:center;gap:5mm">'), a="The lines are not the same length, so 0 and 1 do not line up."),
        dict(stars=3, prompt="Complete. Use the number lines.", svg=pic(lines([3, 6, 9]), E((2, 3), "=", (None, 6), "=", (None, 9), fs=46)), work='', a="4/6 and 6/9"),
    ],
    exit=[
        dict(wide=True, prompt="Complete. Use the number lines.", svg=pic(lines([2, 4, 6, 8], w=380), E((1, 2), "=", (None, 4), "=", (None, 6), "=", (None, 8), fs=58)), work='',
             a="2/4, 3/6, 4/8"),
        dict(wide=True, prompt="Why must the number lines be the same length? Circle.", svg=lines([3, 5], lens=[240, 340]),
             work=choices(["So 0 and 1 line up.", "So the lines look nice."]), a="So 0 and 1 line up and we can compare the fractions."),
    ],
)

L["guide_src"] = "Guide D · WRM Y3 · Spring · Block 3 · Step 9 · Equivalent fractions on a number line"
L["guide_url"] = "https://drive.google.com/file/d/1gMraaxta_GsQzWTWZ2o3iyseiQSz_28o/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>Equivalent fractions sit at the same point: stack two 0 to 1 number lines of the same length, and fractions that are in line are equal: “I know ___ is equivalent to ___ because they are in line.”</p>
<div class="dnm"><b>Do not miss:</b> the lines must be the same length, with 0 and 1 in line. Read straight down, not across.</div>
<h4>Key model</h4><p>Two (or more) 0 to 1 lines stacked with 0 and 1 lined up; an orange dashed line straight down through the matching points.</p>
<h4>Avoid</h4><p>A multiply or divide rule for numerator and denominator. Lines that start or end out of line.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes, easy to hard. 4 minutes. Read every box aloud. Rotate: multiply facts, time, add 2-digit numbers, shapes.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Label a number line in quarters.</li><li>4/4 = 1.</li><li>Equivalent = the same amount.</li></ul>
<div class="dnm"><b>Gate:</b> if students cannot label a marked line or say “4/4 = 1”, stay here. Run the instructional assistant pre-teach: label two equal lines and line up 0 and 1.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>equivalent</b> = the same amount</li><li><b>number line</b> = numbers at points on a line</li><li><b>in line</b> = straight up and down from each other</li></ul>
<h4>Teacher words</h4><ul><li>“What are the start and end numbers of each line?”</li><li>“Are 0 and 1 in line?”</li><li>“Which fractions are in line with 1/2?”</li></ul>
<h4>Routine</h4><p>Line up 0 and 1, trace straight down, say the pair, write it.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Halves over quarters: 1/2 = 2/4.</li><li>Thirds over ninths: 1/3 = 3/9, 2/3 = 6/9.</li><li>Fifths over tenths: 1/5 = 2/10.</li></ol>
<h4>Watch for</h4><ul><li><b>Reads the next mark across, not down:</b> “Trace straight down with a ruler.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>A traces down with a ruler, B reads the fraction; both say the stem.</p>
<h4>Watch for</h4><ul><li><b>Thinks bigger numbers = bigger fraction:</b> “2/4 sits on 1/2. Same point, same amount.”</li></ul>
<h4>If stuck</h4><p>Lay two equal paper strips on the lines and fold them.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Rulers on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: equal-length lines, read straight down, state the pair. Leave the ★★★ problems until 1/2 = 2/4 is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>1/2 = 2/4 = 3/6 = 4/8. Shows: reads a family from lined-up lines.</li><li>Same length so 0 and 1 line up. Shows: understands the model.</li></ul>
<h4>Show call</h4><p>Show two lines of different lengths (thirds over fifths). “2/3 is in line with 3/5. Are they equivalent?” (No: the lines are not the same length.)</p>""",
    "Sheet": sheet_guide("“The number lines start at 0 and end at 1.” “I know ___ is equivalent to ___ because they are in line.”",
                         "A ruler to read straight down, paper strips of one length, fraction strips."),
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    ell="Point to the key word in each box: “times”, “time”, “plus”, “sides”.",
    tier2="Read the boxes aloud. Have a multiplication chart, a real clock, base ten blocks and a hexagon shape.",
    watch="Students who read the clock as 6:20 (hands swapped). Response: “The short hand shows the hour.”")
L["learn_guide"] = _gd(intro="In this lesson we will use number lines to find fractions that are the same amount.",
    point="Equivalent fractions are at the same point. When two lines are the same length, fractions that are in line show the same distance from 0, so they are the same amount.",
    ell="Pre-teach 3 words: equivalent, number line, in line. Gesture “in line”: one hand above the other.",
    student="“I know ___ is equivalent to ___ because they are in line.” Choral, partner, alone.",
    tier2="Lay two paper strips of one length on the lines: fold one in half, one in quarters. The folds are in line.",
    watch="Students who read across to the next mark. Response: “Straight down. Use a ruler.”")

finish(L, {
    "prereq": [
        dict(intro="In this problem we find the missing fraction on the line.", point="The line is in quarters: count 1/4, 2/4, 3/4.",
             steps=["Count the jumps from 0.", "Each jump is 1/4.", "The missing one is 2/4."],
             ell="Frame: “The missing fraction is ___.”", tier2="Jump a finger along the line: 1 quarter, 2 quarters.",
             watch="Writing 2/2. Response: “Count the jumps from 0. How many jumps make 1? 4.”", tools=[NL(4, [2])],
             stuck="Gate: label quarters on a paper strip first."),
        dict(intro="In this problem we write 4/4 as a whole number.", point="4 quarters make 1 whole.",
             steps=["Count 4 quarters.", "That is the whole line.", "Write 1."], ell="Frame: “4/4 is ___ whole.”",
             tier2="Show 4 quarter pieces making 1 strip.", watch="Writing 4. Response: “4 quarters make how many wholes?”", tools=[NL(4, [4])]),
        dict(intro="In this problem we say what equivalent means.", point="Equivalent means the same amount (equal value).",
             steps=["Read both words.", "Circle the same amount."], ell="Link to “equal”. Chorus: “Equivalent means the same amount.”",
             tier2="Forced choice with two equal strips.", watch="Circling “bigger”. Response: “Equivalent is like equal: the same.”"),
    ],
    "ido": [
        dict(intro="In this problem we find the quarter in line with 1/2.", point="Same length lines, 0 and 1 in line: 2/4 is straight under 1/2, so 1/2 = 2/4.",
             steps=["Check 0 and 1 are in line.", "Trace down from 1/2.", "Read 2/4."],
             say="“Are 0 and 1 in line? Trace straight down.”", student="“I know 1/2 is equivalent to 2/4 because they are in line.”",
             ell="Gesture “in line” with one hand above the other.", tier2="Two paper strips: halves and quarters, laid on the lines.",
             watch="Reading 1/4 (the first mark). Response: “Trace straight down from 1/2.”", tools=[FL([2,4], ["1/2"])]),
        dict(intro="In this problem we find the ninths in line with 1/3 and 2/3.", point="Each third is 3 ninths, so 1/3 = 3/9 and 2/3 = 6/9.",
             steps=["Trace down from 1/3: 3/9.", "Trace down from 2/3: 6/9.", "Write both."],
             say="“What do you notice?”", student="“1/3 is equivalent to 3/9.”",
             ell="Frame: “___ is in line with ___.”", tier2="Cover one orange line. Do one at a time.",
             watch="Writing 2/9 for 1/3. Response: “Count the ninths from 0 to the orange line: 3.”", tools=[FL([3,9], ["1/3", "2/3"])]),
        dict(intro="In this problem we use a double number line.", point="Fifths on top, tenths below, lined up: 1/5 = 2/10.",
             steps=["Find 1/5.", "Trace down.", "Read 2/10."],
             say="“Two lines, lined up: a double number line.”", student="“1/5 is equivalent to 2/10.”",
             ell="Frame: “1/5 is in line with ___.”", tier2="Count the tenth jumps from 0 to the line: 1, 2.",
             watch="Writing 1/10. Response: “Count the tenths from 0.”", tools=[FL([5,10], ["1/5"])]),
    ],
    "wedo": [
        dict(intro="In this problem we find the eighths in line with 1/4.", point="Each quarter is 2 eighths: 1/4 = 2/8.",
             steps=["Trace down from 1/4.", "Read the eighth.", "Write 2/8."],
             ell="Partners: A traces, B says the stem.", tier2="Ruler straight down.",
             watch="Writing 1/8. Response: “Count the eighths from 0: 2.”", tools=[FL([4,8], ["1/4"])]),
        dict(intro="In this problem we find the tenths in line with 1/2.", point="Half of the line is 5 tenths: 1/2 = 5/10.",
             steps=["Lay a ruler down from 1/2.", "Read the tenth.", "Write 5/10."],
             ell="Frame: “1/2 is equivalent to ___.”", tier2="Count the tenth jumps from 0.",
             watch="Writing 2/10. Response: “Use the ruler. Which tenth is straight under 1/2?”", tools=[FL([2,10], ["1/2"])]),
        dict(intro="In this problem we start on the tenths line.", point="4/10 is in line with 2/5: we can read up or down.",
             steps=["Find 4/10 on the top line.", "Trace down.", "Read 2/5."],
             ell="Frame: “4/10 is in line with ___.”", tier2="Ruler straight down.",
             watch="Writing 4/5. Response: “Are 4/10 and 4/5 in line? Look again.”", tools=[FL([10,5], ["4/10"])]),
        dict(intro="In this problem we check if 1/3 and 2/6 are equivalent.", point="2/6 is straight under 1/3, so they are equivalent.",
             steps=["Check 0 and 1 line up.", "Trace down from 1/3.", "Circle Yes."],
             ell="Frame: “Yes, because they are in line.”", tier2="Forced choice: point to 2/6: “In line?”",
             watch="Circling No because the numbers are different. Response: “Different numbers, same point.”", tools=[FL([3,6], ["1/3"])]),
    ],
    "youdo": [
        dict(intro="Find the sixths in line with 1/2.", point="Half of the line is 3 sixths: 1/2 = 3/6.",
             steps=["1. Trace down the orange line.", "2. Read the sixth.", "3. Write it."],
             tell="“Read straight down. Do not read across.”", ell="Frame: “1/2 is equivalent to ___.”",
             tier2="Count the sixth jumps from 0.", watch="Writing 2/6. Response: “Count the sixths from 0: 3.”", tools=[FL([2,6], ["1/2"])]),
        dict(intro="Find the sixths in line with 1/3.", point="1 third is 2 sixths: 1/3 = 2/6.",
             steps=["1. Trace down the orange line.", "2. Read the sixth.", "3. Write it."],
             tell="“0 is under 0. 1 is under 1. Now read down.”", ell="Frame: “1/3 is equivalent to ___.”",
             tier2="Ruler on the orange line.", watch="Writing 1/6. Response: “Count the sixths from 0.”", tools=[FL([3,6], ["1/3"])]),
        dict(intro="Find the eighths in line with 3/4.", point="Each quarter is 2 eighths, so 3 quarters are 6 eighths.",
             steps=["1. Trace down the orange line.", "2. Read the eighth.", "3. Write it."],
             tell="“Start at 3/4, not 1/4.”", ell="Frame: “3/4 is equivalent to ___.”",
             tier2="Count the eighth jumps from 0.", watch="Writing 3/8. Response: “Is 3/8 in line with 3/4?”", tools=[FL([4,8], ["3/4"])]),
        dict(intro="Find the tenths in line with 3/5.", point="No orange line: use a ruler. Each fifth is 2 tenths, so 3/5 = 6/10: the same distance from 0.",
             steps=["1. Find 3/5.", "2. Lay a ruler straight down.", "3. Read the tenth.", "4. Write it."],
             tell="“Use your ruler. Keep it straight.”", ell="Frame: “3/5 is equivalent to ___.”",
             tier2="Count the tenths from 0.", watch="Writing 3/10. Response: “Trace straight down from 3/5.”", tools=[FL([5,10], ["3/5"])]),
        dict(intro="Find the thirds in line with 4/6.", point="Read up from the sixths: 2 sixths make 1 third, so 4/6 = 2/3. Same point, same amount.",
             steps=["1. Find 4/6 on the top line.", "2. Trace down.", "3. Read the third.", "4. Write it."],
             tell="“The thirds are on the bottom line.”", ell="Frame: “4/6 is equivalent to ___.”",
             tier2="Ruler straight down.", watch="Writing 4/3. Response: “Is 4/3 on this line?”", tools=[FL([6,3], ["4/6"])]),
        dict(intro="Find the twelfths in line with 5/6.", point="Each sixth is 2 twelfths, so 5 sixths are 10 twelfths.",
             steps=["1. Find 5/6.", "2. Trace down.", "3. Read the twelfth.", "4. Write it."],
             tell="“The marks are close. Go slowly with the ruler.”", ell="Frame: “5/6 is equivalent to ___.”",
             tier2="Count back from 1: 12/12, 11/12, 10/12.", watch="Writing 5/12. Response: “Trace down from 5/6.”", tools=[FL([6,12], ["5/6"])]),
        dict(intro="Find Ebtisam's mistake.", point="The lines are not the same length, so 0 and 1 do not line up and the marks cannot be compared.",
             steps=["1. Look at 0 on each line.", "2. Look at 1 on each line.", "3. Are they in line?", "4. Circle the mistake."],
             tell="“Check the ends first.”", ell="Frame: “Ebtisam's mistake is ___.”",
             tier2="Lay a ruler down from the 1 on the top line.", watch="Circling “start at 0”. Response: “Both start at 0. Do they end in the same place?”",
             reveals="Knows the lines must be the same length."),
        dict(intro="Complete with the 3 number lines.", point="2/3 is in line with 4/6 and 6/9: a family of equivalent fractions.",
             steps=["1. Find 2/3.", "2. Trace down to the sixths.", "3. Trace down to the ninths.", "4. Write both."],
             tell="“One straight line down through all 3 lines.”", ell="Frame: “2/3 = ___ = ___.”",
             tier2="Ruler straight down from 2/3.", watch="Writing 2/6. Response: “Is 2/6 straight under 2/3?”",
             reveals="Reads a family from lined-up lines.", tools=[FL([3,6,9], ["2/3"])]),
    ],
    "exit": [
        dict(intro="Complete with the 4 number lines.", point="1/2 is in line with 2/4, 3/6 and 4/8.",
             ell="Read aloud once. Frame: “1/2 = ___ = ___ = ___.”", tier2="Allow a ruler.",
             watch="Writing 2/4, 2/6, 2/8. Response: note it; reteach “read straight down”.", reveals="Reads a family of equivalents."),
        dict(intro="Say why the lines must be the same length.", point="So 0 and 1 line up and the fractions can be compared.",
             ell="Frame: “The lines must be the same length so ___.”", tier2="Allow a ruler.",
             watch="Circling “look nice”. Response: note it; reteach with Laith's lines.", reveals="Understands the model's condition."),
    ],
})


# ---- 27 Nov (player QA gaps): Visual / concrete support card on every problem; tools on every problem; warm-up wording
from defs._g2gap import S, close_gaps, NLF, FBAR, BUN, COL, CLK, SHAPE, ARR  # noqa: E402

STRIPS = "Cut paper strips the same length. Fold them and lay them one above the other, 0 ends lined up."


def _fl(dens, marks):
    return {"k": "fractionlines", "dens": list(dens), "marks": list(marks)}


def _eq(d1, n1, d2, n2):
    return S([STRIPS, f"Fold one into {d1} parts, the other into {d2} parts.", f"Find the fold under {n1} of {d1}: it is {n2} of {d2}."],
             ["Draw 2 lines the same length, 0 and 1 lined up.", f"Mark {d1} parts on one and {d2} parts on the other. Draw a line straight down."],
             "“In line means the same place, so the same amount.”", [_fl([d1, d2], [f"{n1}/{d1}"]), FBAR(d1, n1), FBAR(d2, n2)])


close_gaps(L, {
    "prereq": [
        S(["Fold a strip into 4. Write 0 at the start, then count the folds: 1, 2, 3, 4 quarters."], ["Draw a line 0 to 1 with 4 equal jumps. Count the jumps."], "“2 jumps of a quarter is 2 quarters.”", [NLF(1, 4, marks=[0.5])]),
        S(["Fold a strip into 4. Color all 4 parts: the whole strip."], ["Draw 4 quarter jumps from 0. They land on 1."], "“4 quarters make 1 whole.”", [NLF(1, 4, marks=[1.0]), FBAR(4, 4)]),
        S(["Fold 2 strips: 1 half and 2 quarters. Lay them one above the other.", "The same length is colored."], ["Draw 2 bars. Shade the same length."], "“Equivalent means the same amount.”", [FBAR(2, 1), FBAR(4, 2)]),
    ],
    "ido": [
        _eq(2, 1, 4, 2),
        S([STRIPS, "Fold one into 3, the other into 9.", "Under 1 third: 3 ninths. Under 2 thirds: 6 ninths."], ["Draw 2 lines the same length.", "Draw lines straight down from each third."], "“Each third is 3 ninths.”", [_fl([3, 9], ["1/3", "2/3"])]),
        _eq(5, 1, 10, 2),
    ],
    "wedo": [_eq(4, 1, 8, 2), _eq(2, 1, 10, 5), _eq(10, 4, 5, 2), _eq(3, 1, 6, 2)],
    "youdo": [
        _eq(2, 1, 6, 3), _eq(3, 1, 6, 2), _eq(4, 3, 8, 6), _eq(5, 3, 10, 6), _eq(6, 4, 3, 2), _eq(6, 5, 12, 10),
        S(["Cut 2 strips of different lengths. Fold each in half.", "The halves are not in line. Now cut them the same length."], ["Draw 2 lines of different lengths. 1 is not lined up."], "“The lines must be the same length so 0 and 1 line up.”", [_fl([2, 4], ["1/2"])]),
        S([STRIPS, "Fold into 3, 6 and 9.", "Find the folds under 2 thirds: 4 sixths, 6 ninths."], ["Draw 3 lines the same length. Draw a line down from 2 thirds."], "“The same place on every line.”", [_fl([3, 6, 9], ["2/3"])]),
    ],
    "exit": [
        S([STRIPS, "Fold into 2, 4, 6 and 8.", "Find the folds under 1 half."], ["Draw the lines. Draw a line down from 1 half."], "“1 half is 2 quarters, 3 sixths, 4 eighths.”", [_fl([2, 4, 6, 8], ["1/2"])]),
        S(["Cut 2 strips of different lengths. Fold each in half: not in line.", "Same length strips: in line."], ["Draw 2 lines: 0 and 1 lined up."], "“Same length lines so we can compare.”", [_fl([3, 6], ["1/3"])]),
    ],
}, [
    dict(intro="In this box we find 3 × 10.", steps=["3 groups of 10.", "Count in 10s: 10, 20, 30."], point="3 tens is 30.",
         ell="Frame: “3 groups of 10 is ___.”", tier2="Use 3 rods.", watch="Writing 13. Response: “3 groups of 10. Count in 10s.”", tools=[BUN(30)],
         support=S(["Put out 3 rods. Count in 10s."], ["Draw 3 sticks of 10."], "“3 tens is 30.”", [BUN(30)])),
    dict(intro="In this box we read half past.", steps=["The long hand is on 6: half past.", "The short hand is past 4.", "Write 4:30."], point="Long hand on 6: 30 minutes.",
         ell="Frame: “It is half past ___.”", tier2="Move the hands on a clock.", watch="Writing 5:30. Response: “The short hand has not reached 5.”", tools=[CLK("4:30")],
         support=S(["Set a clock to 4:00. Move the long hand to 6."], ["Draw the clock. Shade the half."], "“Half way round: 30 minutes.”", [CLK("4:30")])),
    dict(intro="In this box we add 45 + 38.", steps=["Ones: 5 + 8 = 13. Exchange.", "Tens: 4 + 3 + 1 = 8.", "Write 83."], point="13 ones is 1 ten and 3 ones.",
         ell="Frame: “45 + 38 = ___.”", tier2="Build with base 10.", watch="Writing 73. Response: “Add the exchanged ten.”", tools=[COL("+", 45, 38)],
         support=S(["Build 45 and 38. Swap 10 cubes for a rod: 83."], ["Draw sticks and dots. Ring 10 dots."], "“10 ones make 1 ten.”", [BUN(83), COL("+", 45, 38)])),
    dict(intro="In this box we count the sides of a hexagon.", steps=["Put a dot on one side.", "Count each side once: 6."], point="A hexagon has 6 sides.",
         ell="Frame: “A hexagon has ___ sides.”", tier2="Make it with 6 straws.", watch="Counting a side twice. Response: “Start at the dot.”", tools=[SHAPE("hexagon")],
         support=S(["Make a hexagon with 6 straws."], ["Number each side 1 to 6."], "“6 sides.”", [SHAPE("hexagon")])),
])

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 2 CCSS: Equivalent fractions are Grade 3 (3.NF.A.3a)."


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 3 × 10 with your number cards.', choices=[20, 30, 40], answer=30, correct_when='Shows 30 (the number cards): 30', tool={'k': 'bundles', 'tens': 3, 'ones': 0}),
        dict(mode='tap', card='word', prompt='Point to the clock that shows the time.', choices=['3:30', '4:30', '5:30'], answer='4:30', correct_when='Points to or taps 4:30: 4:30', tool={'k': 'clock', 'time': '4:30'}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 45 + 38 with your number cards.', choices=[82, 83, 84], answer=83, correct_when='Shows 83 (the number cards): 83'),
        dict(mode='hold_up', card='fingers', prompt='Show how many sides on your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'shapes2d', 'shape': 'hexagon', 'show': ['sides']}),
    ],
    "prereq": [
        dict(mode='tap', card='picture', prompt='Point to the right fraction.', choices=['1 quarter', '2 quarters', '3 quarters'], answer='2 quarters', correct_when='Points to or taps 2 quarters: 2 quarters', tool={'k': 'numberline', 'from': 0, 'to': 1, 'den': 4, 'marks': [0.5]}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[0, 1, 2], answer=1, correct_when='Shows 1 (fingers or the 1 card): 1', tool={'k': 'numberline', 'from': 0, 'to': 1, 'den': 4, 'marks': [1.0]}),
        dict(mode='say', prompt='Tell me your answer.', frame='the same ___.', correct_when='Says it (or points while the adult says it): the same amount', tool={'k': 'fractionbar', 'den': 2, 'shaded': 1}),
    ],
    "ido": [
        dict(mode='tap', card='picture', prompt='Point to the equal fraction.', choices=['1 quarter', '2 quarters', '3 quarters'], answer='2 quarters', correct_when='Points to or taps 2 quarters: 1 half = 2 quarters', tool={'k': 'fractionlines', 'dens': [2, 4], 'marks': ['1/2']}),
        dict(mode='say', prompt='Tell me the equal fractions.', frame='___ and ___.', correct_when='Says them (or points to them on the lines): 1 third = 3 ninths and 2 thirds = 6 ninths', tool={'k': 'fractionlines', 'dens': [3, 9], 'marks': ['1/3', '2/3']}),
        dict(mode='tap', card='picture', prompt='Point to the equal fraction.', choices=['1 tenth', '2 tenths', '3 tenths'], answer='2 tenths', correct_when='Points to or taps 2 tenths: 1 fifth = 2 tenths', tool={'k': 'fractionlines', 'dens': [5, 10], 'marks': ['1/5']}),
    ],
    "wedo": [
        dict(mode='tap', card='picture', prompt='Point to the equal fraction.', choices=['1 eighth', '2 eighths', '3 eighths'], answer='2 eighths', correct_when='Points to or taps 2 eighths: 1 quarter = 2 eighths', tool={'k': 'fractionlines', 'dens': [4, 8], 'marks': ['1/4']}),
        dict(mode='tap', card='picture', prompt='Point to the equal fraction.', choices=['4 tenths', '5 tenths', '6 tenths'], answer='5 tenths', correct_when='Points to or taps 5 tenths: 1 half = 5 tenths', tool={'k': 'fractionlines', 'dens': [2, 10], 'marks': ['1/2']}),
        dict(mode='tap', card='picture', prompt='Point to the equal fraction.', choices=['1 fifth', '2 fifths', '3 fifths'], answer='2 fifths', correct_when='Points to or taps 2 fifths: 4 tenths = 2 fifths', tool={'k': 'fractionlines', 'dens': [10, 5], 'marks': ['4/10']}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is 1 third equivalent to 2 sixths?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes: Yes. 1 third and 2 sixths are in line.', tool={'k': 'fractionlines', 'dens': [3, 6], 'marks': ['1/3']}),
    ],
    "youdo": [
        dict(mode='tap', card='picture', prompt='Point to the right fraction.', choices=['2 sixths', '3 sixths', '4 sixths'], answer='3 sixths', correct_when='Points to or taps 3 sixths: 3 sixths', tool={'k': 'fractionlines', 'dens': [2, 6], 'marks': ['1/2']}),
        dict(mode='tap', card='picture', prompt='Point to the right fraction.', choices=['1 sixth', '2 sixths', '3 sixths'], answer='2 sixths', correct_when='Points to or taps 2 sixths: 2 sixths', tool={'k': 'fractionlines', 'dens': [3, 6], 'marks': ['1/3']}),
        dict(mode='tap', card='picture', prompt='Point to the right fraction.', choices=['5 eighths', '6 eighths', '7 eighths'], answer='6 eighths', correct_when='Points to or taps 6 eighths: 6 eighths', tool={'k': 'fractionlines', 'dens': [4, 8], 'marks': ['3/4']}),
        dict(mode='tap', card='picture', prompt='Point to the right fraction.', choices=['5 tenths', '6 tenths', '7 tenths'], answer='6 tenths', correct_when='Points to or taps 6 tenths: 6 tenths', tool={'k': 'fractionlines', 'dens': [5, 10], 'marks': ['3/5']}),
        dict(mode='tap', card='picture', prompt='Point to the right fraction.', choices=['1 third', '2 thirds', '3 thirds'], answer='2 thirds', correct_when='Points to or taps 2 thirds: 2 thirds', tool={'k': 'fractionlines', 'dens': [6, 3], 'marks': ['4/6']}),
        dict(mode='tap', card='picture', prompt='Point to the right fraction.', choices=['9 twelfths', '10 twelfths', '11 twelfths'], answer='10 twelfths', correct_when='Points to or taps 10 twelfths: 10 twelfths', tool={'k': 'fractionlines', 'dens': [6, 12], 'marks': ['5/6']}),
        dict(mode='say', prompt='Tell me your answer.', frame='The lines are not the same length, so 0 and ___ do not line up.', correct_when='Says it (or points while the adult says it): The lines are not the same length, so 0 and 1 do not line up.', tool={'k': 'fractionlines', 'dens': [2, 4], 'marks': ['1/2']}),
        dict(mode='say', prompt='Tell me the fractions.', frame='___, ___.', correct_when='Says them (or points to them on the line): 4 sixths and 6 ninths', tool={'k': 'fractionlines', 'dens': [3, 6, 9], 'marks': ['2/3']}),
    ],
    "exit": [
        dict(mode='say', prompt='Tell me the fractions.', frame='___, ___, ___.', correct_when='Says them (or points to them on the line): 2 quarters, 3 sixths, 4 eighths'),
        dict(mode='say', prompt='Tell me your answer and how you know.', frame='I know because ___.', correct_when='Says it (or points while the adult says it): So 0 and 1 line up and we can compare the fractions.'),
    ],
})
