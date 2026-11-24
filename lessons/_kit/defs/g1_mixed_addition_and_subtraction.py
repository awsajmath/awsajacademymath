"""G1 · Mixed addition and subtraction.
Sources: WRM Y2 Autumn Block 2 Step 19 teaching slides, worksheet, TA pre-teach and TA worksheet, answers, true or false,
and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn for SPED/ELL: one big number line,
organised base 10 and simple bar models. Every problem starts with the same move: read the symbol, then act."""
import svg
from lessons import BOX, SBOX, lines, yes_no, choices, _gd

_F = 'font-family="Andika, sans-serif"'
RED, BLUE = "#d62828", "#1f5fbf"


# ---------- small drawings for this lesson ----------
def jline(start, end, jumps=(), unit=34):
    """number line, every number labelled. jumps: (from, to) drawn as 1-steps above the line: + red, - blue."""
    n = end - start
    W, y = n * unit + 28, 50
    body = f'<line x1="10" y1="{y}" x2="{14+n*unit}" y2="{y}" stroke="#222" stroke-width="2.5"/>'
    for i in range(n + 1):
        x = 14 + i * unit
        body += (f'<line x1="{x}" y1="{y-9}" x2="{x}" y2="{y+9}" stroke="#222" stroke-width="2"/>'
                 f'<text x="{x}" y="{y+34}" {_F} font-size="22" text-anchor="middle">{start+i}</text>')
    for a, b in jumps:
        step = 1 if b > a else -1
        c = RED if step > 0 else BLUE
        for v in range(a, b, step):
            x1, x2 = 14 + (v - start) * unit, 14 + (v + step - start) * unit
            tip = (f'{x2},{y-5} {x2-7},{y-14} {x2+1},{y-15}' if step > 0 else f'{x2},{y-5} {x2+7},{y-14} {x2-1},{y-15}')
            body += (f'<path d="M{x1},{y-6} Q{(x1+x2)/2},{y-40} {x2},{y-6}" fill="none" stroke="{c}" stroke-width="2.5"/>'
                     f'<polygon points="{tip}" fill="{c}"/>')
    return svg._svg(W, y + 44, body)


def bar(whole, parts, widths=None, W=320, h=48):
    """bar model: the whole on top, the parts below. None = an empty box to write in."""
    widths = widths or [1] * len(parts)
    tot = sum(widths)
    def cell(x, y, w, v, fill):
        t = f'<text x="{x+w/2}" y="{y+h/2+8}" {_F} font-size="23" text-anchor="middle">{v}</text>' if v is not None else ""
        return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill if v is not None else "white"}" stroke="#222" stroke-width="2.2"/>' + t
    body = cell(4, 4, W, whole, "#fff1c9")
    x = 4
    for p, wd in zip(parts, widths):
        w = W * wd / tot
        body += cell(x, 4 + h, w, p, "#dcebfa")
        x += w
    return svg._svg(W + 8, 2 * h + 8, body).replace('<svg ', '<svg data-write="1" ', 1)


def b10(tens, ones, s=14, cross_t=0, cross_o=0):
    """base 10: rods (tens) left, cubes (ones) in pairs from the bottom. cross_* = how many to cross out (from the right / top)."""
    body, x = "", 4
    H = max(10, ((ones + 1) // 2) * 1.4) * s + 8
    base = H - 4
    for t in range(tens):
        body += svg._rod(x, base - 10 * s, s)
        if t >= tens - cross_t:
            body += f'<line x1="{x-4}" y1="{base+2}" x2="{x+s+4}" y2="{base-10*s-2}" stroke="{BLUE}" stroke-width="3"/>'
        x += s + 7
    x += 12
    for o in range(ones):
        cx, cy = x + (o % 2) * (s + 6), base - (o // 2 + 1) * (s + 6) + 6
        body += f'<rect x="{cx}" y="{cy}" width="{s}" height="{s}" fill="#d62828" stroke="#222" stroke-width="1.3"/>'
        if o >= ones - cross_o:
            body += (f'<line x1="{cx-3}" y1="{cy-3}" x2="{cx+s+3}" y2="{cy+s+3}" stroke="{BLUE}" stroke-width="2.6"/>'
                     f'<line x1="{cx+s+3}" y1="{cy-3}" x2="{cx-3}" y2="{cy+s+3}" stroke="{BLUE}" stroke-width="2.6"/>')
    w = x + (2 * (s + 6) if ones else 0) + 4
    return svg._svg(w, H, body)


def compare(n1, a, n2, more, W=300, h=46):
    """comparison bars: n1 has a; n2 has a and `more` more (bar drawn as a + more, total left for students)."""
    lw = 96
    u = W / (a + more)
    def box(x, y, w, v, fill):
        return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" stroke="#222" stroke-width="2.2"/>'
                f'<text x="{x+w/2}" y="{y+h/2+8}" {_F} font-size="23" text-anchor="middle">{v}</text>')
    y2 = h + 22
    body = (f'<text x="4" y="{h/2+11}" {_F} font-weight="700" font-size="21">{n1}</text>' + box(lw, 4, a * u, a, "#dcebfa")
            + f'<text x="4" y="{y2+h/2+7}" {_F} font-weight="700" font-size="21">{n2}</text>' + box(lw, y2, a * u, a, "#dcebfa")
            + box(lw + a * u, y2, more * u, more, "#fde2a8"))
    return svg._svg(lw + W + 6, y2 + h + 6, body)


def arrow(label="exchange", w=120):
    body = (f'<line x1="8" y1="70" x2="{w-14}" y2="70" stroke="#222" stroke-width="3"/>'
            f'<polygon points="{w-4},70 {w-18},62 {w-18},78" fill="#222"/>'
            f'<text x="{w/2}" y="54" {_F} font-size="16" text-anchor="middle">{label}</text>')
    return svg._svg(w, 140, body)


NL54 = jline(54, 64)
NL35 = jline(35, 45)

L = dict(
    id="G1_Mixed_addition_and_subtraction", warm_h=30, check_h=46,
    tools=["numberline", "rod", "cube", "pv10", "hundred"],
    grade="Grade 1",
    title="Mixed addition and subtraction",
    ican="I can look at the symbol and choose to add or subtract.",
    ccss="1.NBT.C.4, 1.OA.A.1",
    wrm="WRM Year 2 · Autumn Block 2 · Step 19",
    warm_domains=["Money", "Data", "Time", "Shapes"],
    warm=[
        dict(low=dict(q=f'Which coin is worth more?{choices(["a dime", "a nickel"])}', a="a dime", slide="Which coin is worth more: a dime or a nickel?"),
             high=dict(q=f'2 dimes and 1 nickel =<p class="big">{SBOX} cents</p>', a="25", slide="2 dimes and 1 nickel = ___ cents")),
        dict(low=dict(q=f'Class vote. How many ✓? {SBOX}<p class="big">✓ ✗ ✓ ✓ ✓ ✗ ✓ ✗</p>', a="5", slide="Class vote. How many ✓? ✓ ✗ ✓ ✓ ✓ ✗ ✓ ✗"),
             high=dict(q=f'Which has more votes, ✓ or ✗? {SBOX}<p class="big">✗ ✗ ✓ ✗ ✓ ✗ ✓ ✗ ✗</p>', a="✗ (6 ✗, 3 ✓)", slide="Which has more votes, ✓ or ✗? ✗ ✗ ✓ ✗ ✓ ✗ ✓ ✗ ✗")),
        dict(low=dict(q=f'Which time is <b>later</b>?{choices(["4 o’clock", "half past 4"])}', a="half past 4", slide="Which time is later: 4 o’clock or half past 4?"),
             high=dict(q=f'The short hand is between 9 and 10. The long hand points to 6. What time is it?<p class="big">half past {SBOX}</p>', a="half past 9", slide="The short hand is between 9 and 10. The long hand points to 6. What time is it? half past ___")),
        dict(low=dict(q=f'Which has fewer sides?{choices(["a square", "a triangle"])}', a="a triangle", slide="Which has fewer sides: a square or a triangle?"),
             high=dict(q=f'2 squares have {SBOX} corners altogether.', a="8", slide="2 squares have ___ corners altogether.")),
    ],
    prereq=[
        dict(q=f'<p class="big">63 − 21</p>Circle one.{choices(["add", "subtract"])}', a="subtract", slide="63 − 21: add or subtract?"),
        dict(q=f'<p class="big">31 + 26 = {SBOX}</p>', a="57", slide="31 + 26 = ___"),
        dict(q=f'<div class="vis">{svg.rod(10, 12)}</div><p class="frame">1 ten = {SBOX} ones</p>', a="10", slide="1 ten = ___ ones"),
    ],
    intro=dict(
        vocab=[("add +", "join, count on"), ("subtract −", "take away, find the difference"), ("exchange", "swap 1 ten for 10 ones")],
        svg=svg.stack(jline(54, 64, [(58, 63)], unit=40), jline(54, 64, [(61, 55)], unit=40), gap=8),
        rule="Look at the symbol first. + means add: jump on. − means subtract: jump back.",
        stem="The symbol is ___, so I ___.",
    ),
    ido=[
        dict(prompt="Use the number line.", svg=NL54, work=f'<p class="frame">58 + 5 = {BOX} &nbsp;&nbsp; 61 − 6 = {BOX}</p>', a="63 · 55",
             notes="DO: Point to the + sign. SAY: 'This is an addition, so I add. I jump on.' Draw 5 jumps from 58 to 63. Then point to the − sign. SAY: 'This is a subtraction, so I subtract. I jump back.' Draw 6 jumps back from 61 to 55. ASK: 'Why did the tens digit change both times?'"),
        dict(prompt="What is the difference between 72 and 46?", svg=svg.side_by_side(svg.base10(7, 2, s=12), arrow(), b10(6, 12, s=12, cross_t=4, cross_o=6), gap=10),
             work=f'<p class="frame">12 ones − 6 ones = {SBOX} ones</p><p class="frame">6 tens − 4 tens = {SBOX} tens</p><p class="frame">72 − 46 = {BOX}</p>',
             a="6 ones · 2 tens · 72 − 46 = 26",
             notes="SAY: 'Difference means subtract.' Build ONLY 72. Ones first: 'Can I take 6 from 2? No.' Exchange 1 ten for 10 ones: now 6 tens and 12 ones. Cross out 6 ones, then 4 tens. 2 tens and 6 ones = 26. Watch for 34 (6 − 2 in the ones)."),
        dict(prompt="Complete the bar models.", svg=svg.side_by_side(bar(44, [15, None], [15, 29], W=220, h=40), bar(None, [29, 44], [29, 44], W=220, h=40), gap=30),
             work=f'<p class="frame">44 − 15 = {BOX} &nbsp;&nbsp; 29 + 44 = {BOX}</p>', a="29 · 73",
             notes="SAY: 'The top is the whole. The bottom is the parts.' Top bar: 'A part is missing, so I subtract: 44 − 15 = 29.' Bottom bar: 'The whole is missing, so I add: 29 + 44 = 73.' ASK: 'What is the same? What is different?'"),
    ],
    wedo=[
        dict(prompt="Use the number line.", svg=NL35, work=f'<p class="frame">37 + 6 = {BOX} &nbsp;&nbsp; 44 − 7 = {BOX}</p>', a="43 · 37",
             notes="ASK: 'Point to the symbol. Add or subtract?' Partners say the stem, then jump: on for +, back for −. Check the start: put a finger on 37 first."),
        dict(prompt="Use base 10.", svg=svg.base10(4, 5), work=f'<p class="frame">45 + 23 = {BOX} &nbsp;&nbsp; 45 − 23 = {BOX}</p>', a="68 · 22",
             notes="ASK: 'Same numbers. Why are the answers different?' (the symbol). Ones first each time. Add: 5 + 3, 4 tens + 2 tens. Subtract: take away 3 ones, then 2 tens."),
        dict(prompt="Complete the bar model.", svg=bar(48, [13, None], [13, 35]), work=f'<p class="frame">48 − 13 = {BOX}</p>', a="35",
             notes="ASK: 'Is the whole missing or a part?' (a part). 'So add or subtract?' (subtract). Cold call one student to say the stem."),
        dict(prompt="Rosie scored 23 goals. Sam scored 14 more. How many goals did Sam score?",
             svg=compare("Rosie", 23, "Sam", 14),
             work=f'<p class="frame">23 {SBOX} 14 = {BOX}</p>', a="23 + 14 = 37",
             notes="SAY: '14 more than Rosie. More than means Sam has more. So I add.' Draw two bars: Rosie 23, Sam 23 and 14 more. 23 + 14 = 37."),
    ],
    youdo=[
        dict(stars=1, prompt="Use the number line.", svg=NL35, work=f'<p class="frame">37 + 2 = {BOX} &nbsp;&nbsp; 44 − 3 = {BOX}</p>', a="39 · 41"),
        dict(stars=1, prompt="Use base 10.", svg=svg.base10(3, 6), work=f'<p class="frame">36 + 21 = {BOX} &nbsp;&nbsp; 36 − 21 = {BOX}</p>', a="57 · 15"),
        dict(stars=1, prompt="Complete the bar model.", svg=bar(None, [26, 35], [26, 35]), work=f'<p class="frame">26 + 35 = {BOX}</p>', a="61"),
        dict(stars=2, prompt="Complete the bar model. Write + or −.", svg=bar(56, [23, None], [23, 33]), work=f'<p class="frame">56 {SBOX} 23 = {BOX}</p>', a="56 − 23 = 33"),
        dict(stars=2, prompt="Complete the bar model. Write + or −.", svg=bar(82, [None, 36], [46, 36]), work=f'<p class="frame">82 {SBOX} 36 = {BOX}</p>', a="82 − 36 = 46"),
        dict(stars=2, prompt="Ron has 34 counters. 17 are blue. The rest are green. How many are green?",
             svg=bar(34, [17, None], [17, 17]),
             work=f'<p class="frame">34 {SBOX} 17 = {BOX}</p>', a="34 − 17 = 17 green"),
        dict(stars=3, prompt="Mo has 34 blue counters. Mo has 17 more green counters than blue. How many green counters?",
             svg=compare("blue", 34, "green", 17),
             work=f'<p class="frame">34 {SBOX} 17 = {BOX}</p>', a="34 + 17 = 51 green"),
        dict(stars=3, prompt="Sam has 35. Kim has 16 less than Sam. Max has 28 more than Kim. Find Max.",
             work=f'<p class="frame">Kim: 35 − 16 = {BOX}</p><p class="frame">Max: {BOX} + 28 = {BOX}</p>', a="Kim 19 · Max 47"),
    ],
    exit=[
        dict(wide=True, prompt="Use base 10. Read the symbol first.", svg=svg.base10(4, 5),
             work=f'<p class="frame">45 + 16 = {BOX}</p><p class="frame">45 − 16 = {BOX}</p>', a="61 · 29"),
        dict(wide=True, prompt="Jo says: 11 more than my number is 68. What is Jo's number?", svg=bar(68, [None, 11], [57, 11]),
             work=f'<p class="frame">68 {SBOX} 11 = {BOX}</p><p class="frame">Jo\'s number is {BOX}</p>', a="68 − 11 = 57"),
    ],
)

# ---------- Guide D (Y2 Aut B2 Step 19), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y2 · Autumn · Block 2 · Step 19 · Mixed addition and subtraction"
L["guide_url"] = "https://drive.google.com/file/d/1yFPtfCITOguas0hcru2yq3nG2j_G1oFb/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>Read the symbol first, is it + or −? Then choose the action: “This is an addition, so I add. This is a subtraction, so I subtract.”</p>
<div class="dnm"><b>Do not miss:</b> the symbol decides the action. + is join or count on. − is take away or find the difference. Look at the ones first, and exchange 1 ten for 10 ones when the ones cannot take away.</div>
<h4>Key model</h4><p>Number line (on for +, back for −), base 10 with exchange, and the bar model (whole and parts).</p>
<h4>Avoid</h4><p>The formal column method. It is not taught yet. Do not let the words “sum” or “difference” decide on their own.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>Students do one side: ★ Try this or ★★ Challenge. 4 minutes. Rotate: money, data, time, shapes.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Read + and −: 63 − 21 is a subtraction.</li><li>Add two 2-digit numbers, no exchange: 31 + 26 = 57.</li><li>1 ten = 10 ones.</li></ul>
<div class="dnm"><b>Gate:</b> if adding and subtracting two 2-digit numbers without exchange is not secure, stay there. Run the TA pre-teach: build 17 + 21, then 48 − 14 with base 10, before mixing in exchanges.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>add (+)</b> = join, count on</li><li><b>subtract (−)</b> = take away, find the difference</li><li><b>exchange</b> = swap 1 ten for 10 ones</li></ul>
<h4>Teacher words</h4><ul><li>“Look at the symbol first: add or subtract?”</li><li>“Which column do we look at first? The ones.”</li><li>“Can the ones take away? If not, exchange 1 ten for 10 ones.”</li><li>“Difference means subtract. How far apart are they?”</li></ul>
<h4>Routine</h4><p>Read the symbol, model it, say the action, do it, check. Rehearse: choral, partner, on your own.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Read the symbol: + or −?</li><li>Say the action: “I add / I subtract.”</li><li>Choose a model: number line, or base 10 (ones first).</li><li>Exchange only if the ones cannot take away.</li><li>Say the answer in a full sentence.</li><li>Only then: bar models and word problems.</li></ol>
<h4>Watch for</h4><ul><li><b>Uses one method for every sign:</b> “Point to the symbol. Add or subtract? Now do that.”</li><li><b>72 − 46 = 34:</b> took 2 from 6. “You cannot take 6 from 2. Exchange 1 ten.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A points to the symbol and says the stem, partner B does the jumps or moves the blocks; swap.</p>
<h4>Watch for</h4><ul><li><b>Builds both numbers to subtract:</b> “Do we need to make both? Build only 45, then take 23 away.”</li><li><b>“More than” word problems:</b> draw two bars and compare.</li></ul>
<h4>If stuck</h4><p>Give a no-exchange pair first (45 − 23), then step back up to one that crosses a ten.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep base 10 and a number line on every table.</p>
<h4>Skip if overloaded</h4><p>Protect: read the symbol, model with base 10 or the number line, answer. Leave the ★★★ “thinking of a number” problems until the + or − choice is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>45 + 16 = 61 and 45 − 16 = 29. Shows: chooses + or − and exchanges across a ten.</li><li>11 more than my number is 68: 68 − 11 = 57. Shows: turns “more than” into a subtraction to find the part.</li></ul>
<h4>Show call</h4><p>Show 57 + 21 and 57 − 21 side by side (78 and 36): “Same numbers. Why are the answers different? Which symbol tells you what to do?”</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (one side) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stem</h4><p>“The symbol is ___, so I ___.” Teacher models: “This is an addition, so I add.”</p><h4>Support</h4><p>Keep base 10 (rods and cubes) and a 0 to 100 number line on the tables.</p>""",
}
L["warm_guide"] = _gd(point="Warm-up is review, not new learning. Students choose one side.", tier2="Read the ★ questions aloud. Let students point before they write.")
for p, g in zip(L["prereq"], [
    _gd(point="Read the symbol before the numbers.", say="“Is this add or subtract? How do you know?”",
        ell="Point to the symbol and name it: “minus, subtract”. Frame: “The symbol is ___, so I ___.”",
        tier2="Give two cards, + and −; students hold up the one that matches.",
        watch="Looking only at the numbers. Response: “Point to the symbol first. What does it say?”"),
    _gd(point="Add two 2-digit numbers, no exchange.", say="“Show 31 + 26 with base 10. Ones first.”",
        ell="Frame: “1 one + 6 ones = ___ ones. 3 tens + 2 tens = ___ tens.”",
        tier2="Build 31, add 2 rods and 6 cubes, count.",
        watch="Adding a ten to a one. Response: “Ones with ones, tens with tens.”",
        stuck="Gate: if this is not secure, run the TA pre-teach (17 + 21, then 48 − 14 with base 10) before the main lesson."),
    _gd(point="1 ten is the same as 10 ones.", say="“How many ones in 1 ten?”",
        ell="Hold up a rod: “one ten”, then 10 cubes: “ten ones”. Frame: “1 ten = ___ ones.”",
        tier2="Lay 10 cubes next to a rod. Same length.",
        watch="Saying 1: “Count the cubes in the rod.”"),
]): p["guide"] = g
L["learn_guide"] = _gd(point="The symbol decides the action: + join or count on, − take away or find the difference.",
                       ell="Pre-teach 3 words only: add, subtract, exchange. Say each word, students repeat and point to the symbol.",
                       student="“This is an addition, so I add.” / “This is a subtraction, so I subtract.” Rehearse: choral, partner, on your own.",
                       tier2="Forced choice first: “add or subtract?” Point to the symbol before touching any numbers.")
for p, g in zip(L["ido"], [
    _gd(point="Number line: jump on for +, jump back for −.", say="“This is an addition, so I jump on. This is a subtraction, so I jump back.”",
        student="“58 + 5 = 63. 61 − 6 = 55.”", ell="Gesture: hand moves right for add, left for subtract. Students copy.",
        tier2="Students put a finger on the start number and count each jump aloud.",
        watch="Jumping the wrong way: “Point to the symbol. On or back?”"),
    _gd(point="Exchange 1 ten for 10 ones when the ones cannot take away.", say="“Can I take 6 ones from 2 ones? No. Exchange 1 ten for 10 ones.”",
        student="“I exchanged 1 ten for 10 ones. 12 ones − 6 ones = 6 ones.”",
        ell="Pre-teach “difference” as “take away to find how far apart”. Act out “exchange” by swapping a rod for 10 cubes.",
        tier2="Physically break a rod into 10 cubes, then recount.",
        watch="Taking the smaller digit from the larger (6 − 2 = 4, answer 34). Also: building both 72 and 46. Build only 72."),
    _gd(point="Bar model: whole missing, so add. Part missing, so subtract.", say="“The top is the whole. The bottom is the parts. What is missing?”",
        student="“A part is missing, so I subtract.” / “The whole is missing, so I add.”", ell="Point and say: whole (top), part (bottom).",
        tier2="Cover the missing box with a sticky note and ask: “Whole or part?”",
        watch="Adding both bars the same way. Response: “What is missing, the whole or a part?”",
        reveals="Whether students choose + or − from the structure, not from a key word."),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="Read the symbol, then jump.", say="“Finger on 37. Add or subtract? On or back?”",
        ell="Partners say the stem before they jump.",
        tier2="Students draw each jump as a small arc and count the arcs.",
        watch="Counting the start number as a jump (37 + 6 = 42). Response: “Start on 37. The first jump lands on 38.”"),
    _gd(point="Same numbers, different symbol, different answer.", say="“Why are the answers different?”", student="“This is a subtraction, so I take away 23.”",
        ell="Frame: “The answers are different because the symbol is different.”",
        tier2="Build only 45. For −, take blocks away. For +, put blocks in.",
        watch="Building both 45 and 23 to subtract. Response: “Build only 45. Take 23 away.”"),
    _gd(point="A part is missing, so subtract.", say="“Is the whole missing or a part?”",
        ell="Forced choice: “whole or part?”",
        tier2="Build 48 and take away 13 with base 10.",
        watch="Adding 48 + 13 because both numbers are shown. Response: “48 is the whole. A part is missing, so subtract.”",
        stuck="Cover the 13 part. Count up from 13 to 48 on a number line."),
    _gd(point="“More than” here means add.", say="“Sam scored more. So is Sam's number bigger or smaller?”", ell="Act it out: Sam holds Rosie's 23 and 14 more.",
        watch="“Difference”, “more than” and “less than” must be turned into + or −: the words alone do not decide.", tier2="Draw 2 bars: Rosie 23, Sam 23 and 14."),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="★ Number line: on for +, back for −.",
        steps="1. Point to the symbol. 2. Finger on the start number. 3. Jump on for +, back for −, and count the jumps.",
        tell="“Look at the symbol first. One adds, one subtracts.”",
        ell="Frame: “The symbol is ___, so I jump ___.”",
        tier2="Put a finger on the start number first.",
        watch="Jumping on for both. Response: “Point to the symbol. Is it + or −?”"),
    _gd(point="★ Base 10: ones first, no exchange.",
        steps="1. Read the symbol. 2. Build only 36. 3. Ones first, then tens: put in for +, take away for −.",
        tell="“Same numbers, two symbols. Check each one.”",
        ell="Frame: “This is an addition, so I add.” Then “This is a subtraction, so I subtract.”",
        tier2="Build 36 with rods and cubes; add 2 rods and 1 cube, then rebuild and take them away.",
        watch="Adding when the sign is −: “Point to the symbol.”"),
    _gd(point="★ Bar model: the whole is missing, so add.",
        steps="1. Find what is missing: the whole. 2. Whole missing means add. 3. Add the ones, exchange if 10 or more, then the tens.",
        tell="“The top bar is the whole. Look out: the ones make more than 10.”",
        ell="Point and say “whole” and “part”. Frame: “The whole is missing, so I add.”",
        tier2="Build 26 and 35 with base 10, then count.",
        watch="26 + 35: 6 + 5 = 11 ones. Exchange 10 ones for 1 ten."),
    _gd(point="★★ Part missing: students choose the symbol.", student="“A part is missing, so I subtract.”",
        steps="1. Find the whole: 56. 2. A part is missing, so write −. 3. Take 23 from 56.",
        tell="“You write the symbol. Is the whole or a part missing?”",
        ell="Forced choice: “+ or −?” then the stem.",
        tier2="Cover the missing part with a sticky note; build 56 and take 23 away.",
        watch="Adding 56 + 23 because both numbers are shown. Response: “56 is the whole. What is missing?”"),
    _gd(point="★★ Part missing with exchange: 82 − 36.",
        steps="1. A part is missing, so write −. 2. Ones: can 2 take away 6? No. Exchange 1 ten. 3. 12 − 6, then 7 tens − 3 tens.",
        tell="“Look out: the ones cannot take away. You need to exchange.”",
        ell="Frame: “I exchanged 1 ten for 10 ones.”",
        tier2="Build only 82; break a rod into 10 cubes before taking away.",
        watch="Taking 2 from 6 (answer 54). “Can 2 ones take away 6? Exchange.”", reveals="Can choose − and exchange across a ten."),
    _gd(point="★★ Word problem: the total and one part are given.", say="“34 is the whole. 17 is a part. What is missing?”",
        steps="1. 34 is the whole. 2. 17 blue is a part, green is the missing part. 3. 34 − 17, exchanging 1 ten.",
        tell="“The rest means the other part. Find what is left.”",
        ell="Pre-teach “the rest”. Frame: “___ counters are green.”",
        tier2="Draw a bar model: 34 on top, 17 and ? below.",
        watch="Adding to 51. Response: “34 is all the counters. Can green be more than all of them?”",
        reveals="Turns a story into a subtraction."),
    _gd(point="★★★ “17 more” means add.",
        steps="1. Green has the same as blue and 17 more. 2. So add: 34 + 17. 3. Exchange the ones: 11 ones = 1 ten 1 one.",
        tell="“Read carefully: more green. Is green bigger or smaller?”",
        ell="Act it out: blue is 34, green is 34 and 17 more. Frame: “There are ___ green.”",
        tier2="Draw two bars: blue 34, green 34 and 17.",
        watch="Subtracting because there are two numbers: “Does Mo have more green or fewer?”"),
    _gd(point="★★★ Multi-step: one clue at a time.", say="“Start with Sam. Then Kim. Then Max.”",
        steps="1. Kim has 16 less than 35: subtract. 2. Write Kim's number. 3. Max has 28 more than Kim: add.",
        tell="“Look out: less means subtract, more means add. Do one clue at a time.”",
        ell="Pre-teach “less than” and “more than” with hand down and hand up.",
        tier2="Cover the Max line until Kim is done.",
        watch="Stopping after one step (19). Response: “That is Kim. Now find Max.”",
        stuck="Write each result down before the next clue. Skip if overloaded.", reveals="Can chain + and − across steps."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="45 + 16 = 61 and 45 − 16 = 29.",
        ell="Students read each symbol aloud first: “plus, add” and “minus, subtract”.",
        tier2="Base 10 on the table; one calculation at a time, the other covered.",
        watch="Same answer for both, or no exchange in 45 − 16. Response: “Read the symbol. Can 5 ones take away 6?”",
        reveals="Chooses + or − and exchanges when crossing a ten. 45 − 16 = 31 means 6 − 5 was taken the wrong way."),
    _gd(point="11 more than my number is 68, so my number is 68 − 11 = 57.",
        ell="Frame: “68 is the whole, so I subtract. Jo's number is ___.”",
        tier2="Point to the bar: 68 is the whole, 11 is a part, the other part is missing.",
        watch="Adding 68 + 11 = 79 because of “more”. Response: “Look at the bar. Is the whole or a part missing?”",
        reveals="Turns “more than” into a subtraction to find the part. 79 means the student added from the key word."),
]): p["guide"] = g
