"""G1 · Mixed addition and subtraction.
Sources: WRM Y2 Autumn Block 2 Step 19 teaching slides, worksheet, TA pre-teach and TA worksheet, answers, true or false,
and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn for SPED/ELL: one big number line,
organized base 10 and simple bar models. Every problem starts with the same move: read the symbol, then act."""
import svg
from lessons import BOX, SBOX, lines, yes_no, choices, _gd


def choices(items):
    """choice chips; the inline margin keeps them apart on the slides too (the player has no .ch style)."""
    return '<p class="choices">' + "".join(f'<span class="ch" style="margin:0 .45em">{n}</span>' for n in items) + '</p>'

_F = 'font-family="Andika, sans-serif"'
RED, BLUE = "#d62828", "#1f5fbf"


# ---------- small drawings for this lesson ----------
def jline(start, end, jumps=(), unit=34):
    """number line, every number labeled. jumps: (from, to) drawn as 1-steps above the line: + red, - blue."""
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




from defs._k_w09 import trk
from defs._cc_b1 import fr, frs, vis, big, w4

NL54 = jline(54, 64)
NL35 = jline(35, 45)


def T_NL(lo, hi, jumps=()):
    return {"k": "numberline", "from": lo, "to": hi, "labels": "all", "jumps": [list(j) for j in jumps]}


def T_BAR(whole, parts):
    return {"k": "barmodel", "mode": "partwhole", "whole": whole, "parts": parts}


def T_CMP(l1, v1, l2, v2, diff="?"):
    return {"k": "barmodel", "mode": "compare", "bars": [{"label": l1, "value": v1}, {"label": l2, "value": v2}], "diff": diff}


def T_B(n):
    return {"k": "bundles", "tens": n // 10, "ones": n % 10}


def T_PV(n):
    return {"k": "pvchart", "cols": ["T", "O"], "digits": n}


SYM = "Write + or −."
W4, WARM = w4([
    dict(q=big("8 + 8 = {B}"), a="16", slide="8 + 8 = ___", strand="Add facts", when="fluency", calc=True),
    dict(q=f'What time is it?{vis(svg.clock(3, 0, r=52))}{big("{B} o’clock")}', a="3 o’clock", slide="What time is it? ___ o’clock",
         strand="Time", when="last term"),
    dict(q=f'Count on.{vis(trk([97, 98, None, None], cell=62, h=56, fs=26))}', a="99, 100", slide="Count on: 97, 98, ___, ___",   # 27 Nov: was 117, 118 (count to 120 is this grade)
        
         strand="Counting", when="last month"),
    dict(q=f'10 more than 46 is{big("{B}")}', a="56", slide="10 more than 46 is ___", strand="Place value", when="last week"),
])

L = dict(
    id="G1_Mixed_addition_and_subtraction", warm_h=30, check_h=46,
    tools=["numberline", "bundles", "barmodel", "pvchart", "hundred"],
    grade="Grade 1",
    title="Mixed addition and subtraction",
    ican="I can look at the symbol and choose to add or subtract.",
    ccss="1.NBT.C.4, 1.OA.A.1",
    wrm="WRM Year 2 · Autumn Block 2 · Step 19",
    warm_domains=["Add facts", "Time", "Counting", "Place value"],
    warm4=W4, warm=WARM,
    prereq=[
        dict(q=f'<p class="big">63 − 21</p>Circle one.{choices(["add", "subtract"])}', a="subtract", slide="63 − 21: add or subtract?"),
        dict(q=big("31 + 26 = {B}"), a="57", slide="31 + 26 = ___", calc=True),
        dict(q=f'<div class="vis">{svg.rod(10, 12)}</div>{big("1 ten = {B} ones")}', a="10", slide="1 ten = ___ ones"),
    ],
    intro=dict(
        vocab=[("add +", "join, count on"), ("subtract −", "take away, find the difference"), ("exchange", "swap 1 ten for 10 ones")],
        svg=svg.stack(jline(54, 64, [(58, 63)], unit=40), jline(54, 64, [(61, 55)], unit=40), gap=8),
        rule="Look at the symbol first. + means add: jump on. − means subtract: jump back.",
        stem="The symbol is ___, so I ___.",
    ),
    ido=[
        dict(wide=True, prompt="Use the number line.", svg=NL54, work=fr("58 + 5 = {B} &nbsp;&nbsp; 61 − 6 = {B}"), a="63 · 55",
             notes="DO: Point to the + sign. SAY: “This is an addition, so I add. I jump on.” Draw 5 jumps from 58 to 63. Then point to the − sign: “This is a subtraction, so I jump back.” 6 jumps back from 61 to 55."),
        dict(wide=True, prompt="Find the difference between 72 and 46.", svg=svg.side_by_side(svg.base10(7, 2, s=12), arrow(), b10(6, 12, s=12, cross_t=4, cross_o=6), gap=10),
             work=fr("72 − 46 = {B}"), a="26",
             notes="SAY: “Difference means subtract.” Build ONLY 72. Ones first: “Can I take 6 from 2? No.” Exchange 1 ten for 10 ones: 6 tens and 12 ones. Cross out 6 ones, then 4 tens. 2 tens and 6 ones = 26."),
    ],
    wedo=[
        dict(wide=True, prompt="Use the number line.", svg=NL35, work=fr("37 + 6 = {B} &nbsp;&nbsp; 44 − 7 = {B}"), a="43 · 37",
             notes="ASK: “Point to the symbol. Add or subtract?” Partners say the stem, then jump: on for +, back for −."),
        dict(prompt="Use base 10.", svg=svg.base10(4, 5), work=frs("45 + 23 = {B}", "45 − 23 = {B}"), a="68 · 22",
             notes="ASK: “Same numbers. Why are the answers different?” (the symbol). Ones first each time."),
        dict(prompt="Complete the bar model.", svg=bar(48, [13, None], [13, 35], W=220, h=54), work=fr("48 − 13 = {B}"), a="35",
             notes="ASK: “Is the whole missing or a part?” (a part). “So add or subtract?” (subtract)."),
        dict(wide=True, prompt="Mariam scored 23 goals. Omar scored 14 more than Mariam. How many goals did Omar score?",
             svg=compare("Mariam", 23, "Omar", 14), work=fr("23 {S} 14 = {B}"), a="23 + 14 = 37",
             notes="SAY: “14 more than Mariam. Omar has more. So I add.” 23 + 14 = 37."),
    ],
    youdo=[
        dict(stars=1, wide=True, prompt="Use the number line.", svg=NL35, work=fr("37 + 2 = {B} &nbsp;&nbsp; 44 − 3 = {B}"), a="39 · 41"),
        dict(stars=1, prompt="Use base 10.", svg=svg.base10(3, 6), work=frs("36 + 21 = {B}", "36 − 21 = {B}"), a="57 · 15"),
        dict(stars=1, prompt="Complete the bar model.", svg=bar(None, [26, 35], [26, 35], W=220, h=54), work=fr("26 + 35 = {B}"), a="61"),
        dict(stars=2, prompt=f"Complete the bar model. {SYM}", svg=bar(56, [23, None], [23, 33], W=220, h=54), work=frs("56 {S} 23 =", "{B}"), a="56 − 23 = 33"),
        dict(stars=2, wide=True, prompt=f"Complete the bar model. {SYM}", svg=bar(82, [None, 36], [46, 36]), work=fr("82 {S} 36 = {B}"), a="82 − 36 = 46"),
        dict(stars=2, wide=True, prompt="Ali has 34 counters. 17 are blue. The rest are green. How many are green?",
             svg=bar(34, [17, None], [17, 17]), work=fr("34 {S} 17 = {B}"), a="34 − 17 = 17 green"),
        dict(stars=3, prompt="Yousef has 34 blue. Yousef has 17 more green than blue. How many green?",
             svg=compare("blue", 34, "green", 17, W=170), work=frs("34 {S} 17 =", "{B}"), a="34 + 17 = 51 green"),
        dict(stars=3, wide=True, calc=False, prompt="Sara has 35. Noor has 16 less than Sara. Huda has 28 more than Noor. Find Huda's number.",
             work=frs("Noor: 35 − 16 = {B}", "Huda: {B} + 28 = {B}"), a="Noor 19 · Huda 47"),
    ],
    exit=[
        dict(wide=True, prompt="Use base 10. Read the symbol first.", svg=svg.base10(4, 5),
             work=fr("45 + 16 = {B} &nbsp;&nbsp; 45 − 16 = {B}"), a="61 · 29"),
        dict(wide=True, prompt="Fatima says: “11 more than my number is 68.” What is Fatima's number?", svg=bar(68, [None, 11], [57, 11]),
             work=fr("68 {S} 11 = {B}"), a="68 − 11 = 57"),
    ],
)

# ---------- Guide D (Y2 Aut B2 Step 19), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y2 · Autumn · Block 2 · Step 19 · Mixed addition and subtraction"
L["guide_url"] = "https://drive.google.com/file/d/1yFPtfCITOguas0hcru2yq3nG2j_G1oFb/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>Read the symbol first, is it + or −? Then choose the action: “This is an addition, so I add. This is a subtraction, so I subtract.”</p>
<div class="dnm"><b>Do not miss:</b> the symbol decides the action. + is join or count on. − is take away or find the difference. Look at the ones first, and exchange 1 ten for 10 ones when the ones cannot take away.</div>
<h4>Key model</h4><p>Number line (on for +, back for −), base 10 with exchange, and the bar model (whole and parts).</p>
<h4>Avoid</h4><p>The column method: not taught yet. Do not let the words “more” or “difference” decide on their own: look at the model.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: add facts, time, counting, place value.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Read + and −: 63 − 21 is a subtraction.</li><li>Add two 2-digit numbers, no exchange: 31 + 26 = 57.</li><li>1 ten = 10 ones.</li></ul>
<div class="dnm"><b>Gate:</b> if adding and subtracting two 2-digit numbers without exchange is not secure, stay there. Run the TA pre-teach: build 17 + 21, then 48 − 14 with base 10.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>add (+)</b> = join, count on</li><li><b>subtract (−)</b> = take away, find the difference</li><li><b>exchange</b> = swap 1 ten for 10 ones</li></ul>
<h4>Teacher words</h4><ul><li>“Look at the symbol first: add or subtract?”</li><li>“Which do we look at first? The ones.”</li><li>“Can the ones take away? If not, exchange 1 ten for 10 ones.”</li></ul>
<h4>Routine</h4><p>Read the symbol, model it, say the action, do it, check. Choral, partner, alone.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Read the symbol: + or −?</li><li>Say the action: “I add / I subtract.”</li><li>Choose a model: number line, or base 10 (ones first).</li><li>Exchange only if the ones cannot take away.</li><li>Say the answer in a full sentence.</li></ol>
<h4>Watch for</h4><ul><li><b>Uses one action for every sign:</b> “Point to the symbol. Add or subtract?”</li><li><b>72 − 46 = 34:</b> took 2 from 6. “You cannot take 6 from 2. Exchange 1 ten.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A points to the symbol and says the stem, partner B jumps or moves the blocks; swap.</p>
<h4>Watch for</h4><ul><li><b>Builds both numbers to subtract:</b> “Build only 45, then take 23 away.”</li><li><b>“More than” word problems:</b> draw two bars and compare.</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep base 10 and a number line on every table.</p>
<h4>Skip if overloaded</h4><p>Protect: read the symbol, model with base 10 or the number line, answer. Leave the ★★★ problems until the + or − choice is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>45 + 16 = 61 and 45 − 16 = 29. Shows: chooses + or − and exchanges across a ten.</li><li>11 more than my number is 68: 68 − 11 = 57. Shows: finds the missing part from the bar.</li></ul>
<h4>Show call</h4><p>Show 57 + 21 and 57 − 21 side by side (78 and 36): “Same numbers. Why are the answers different?”</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stem</h4><p>“The symbol is ___, so I ___.”</p><h4>Support</h4><p>Base 10 (rods and cubes) and a 0 to 100 number line on the tables.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    tools=[{"k": "clock", "time": "3:00"}, {"k": "hundred", "end": 100, "window": [91, 100], "hide": [99, 100]}],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    ell="Read each box aloud; point to the key word (time, count on, 10 more).",
    tier2="Read every box aloud. Allow cubes, a hundred square and base 10.",
    watch="Box 4: writing 47 (1 more). Response: “10 more: the tens digit changes. 46, 56.”")
for p, g in zip(L["prereq"], [
    _gd(intro="In this problem we read the symbol.",
        steps=["Point to the symbol: −.", "Say: “minus, subtract.”", "Circle subtract."],
        tools=[T_NL(40, 65, [(63, 42, "−21")])],
        point="Read the symbol before the numbers.", say="“Is this add or subtract? How do you know?”",
        ell="Point to the symbol and name it: “minus, subtract”.", tier2="Give two cards, + and −; students hold up the match.",
        watch="Looking only at the numbers. Response: “Point to the symbol first. What does it say?”"),
    _gd(intro="In this problem we add two 2-digit numbers.",
        steps=["Ones first: 1 + 6 = 7.", "Tens: 3 tens + 2 tens = 5 tens.", "Write 57."],
        tools=[T_B(31), T_PV(57)],
        point="Ones with ones, tens with tens.", say="“Show 31 + 26 with base 10. Ones first.”",
        ell="Frame: “1 one + 6 ones = ___ ones.”", tier2="Build 31, add 2 rods and 6 cubes, count.",
        watch="Adding a ten to a one. Response: “Ones with ones, tens with tens.”",
        stuck="Gate: if this is not secure, run the TA pre-teach (17 + 21, then 48 − 14 with base 10)."),
    _gd(intro="In this problem we count the ones in 1 ten.",
        steps=["Look at the rod.", "Count the cubes in it: 10.", "Write 10."],
        tools=[T_B(10), {"k": "tenframe", "count": 10}],
        point="1 ten is the same as 10 ones.", say="“How many ones in 1 ten?”",
        ell="Hold up a rod: “one ten”; 10 cubes: “ten ones”.", tier2="Lay 10 cubes next to a rod.",
        watch="Saying 1. Response: “Count the cubes in the rod.”"),
]): p["guide"] = g
L["learn_guide"] = _gd(intro="In this part we learn 3 words: add, subtract, exchange.",
    steps=["Point to +: “add, jump on.”", "Point to −: “subtract, jump back.”", "Swap a rod for 10 cubes: “exchange.”"],
    tools=[T_NL(54, 64, [(58, 63, "+5"), (61, 55, "−6")]), T_B(72)],
    point="The symbol decides the action: + joins, so the number gets bigger; − takes away, so it gets smaller.",
    ell="Pre-teach 3 words only: add, subtract, exchange. Gesture: hand right for add, left for subtract.",
    student="“This is an addition, so I add.” / “This is a subtraction, so I subtract.” Rehearse: choral, partner, on your own.",
    tier2="Forced choice first: “add or subtract?” Point to the symbol before touching any numbers.",
    watch="Starting on the numbers before the symbol. Response: “Symbol first. What does it tell you to do?”")
for p, g in zip(L["ido"], [
    _gd(intro="In this problem we jump on for + and back for −.",
        steps=["Point to +: jump on 5 from 58.", "Land on 63.", "Point to −: jump back 6 from 61.", "Land on 55."],
        tools=[T_NL(54, 64, [(58, 63, "+5"), (61, 55, "−6")])],
        point="Number line: on for +, back for −, because adding makes more and subtracting makes less.",
        say="“This is an addition, so I jump on. This is a subtraction, so I jump back.”",
        student="“58 + 5 = 63. 61 − 6 = 55.”", ell="Gesture: hand moves right for add, left for subtract.",
        tier2="Finger on the start number; count each jump aloud.",
        watch="Jumping the wrong way. Response: “Point to the symbol. On or back?”"),
    _gd(intro="In this problem we find the difference between 72 and 46.",
        steps=["Difference: subtract. Build only 72.", "Ones: 2 − 6? No. Exchange 1 ten for 10 ones.", "12 − 6 = 6 ones. 6 tens − 4 tens = 2 tens.", "Say: “72 − 46 = 26.”"],
        tools=[T_B(72), T_PV(72), T_NL(40, 75, [(72, 32, "−40"), (32, 26, "−6")])],
        point="Exchange 1 ten for 10 ones when the ones cannot take away: the number stays 72, it is just shown another way.",
        say="“Can I take 6 ones from 2 ones? No. Exchange 1 ten for 10 ones.”",
        student="“I exchanged 1 ten for 10 ones.”",
        ell="Act out “exchange”: swap a rod for 10 cubes.", tier2="Break a real rod into 10 cubes, then recount.",
        watch="6 − 2 in the ones (answer 34). Response: “Take 6 from the top number's ones: 2. Can you? Exchange.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="In this problem we read the symbol, then jump.",
        steps=["Finger on 37. + means jump on 6.", "Land on 43.", "Finger on 44. − means jump back 7.", "Land on 37."],
        tools=[T_NL(35, 45, [(37, 43, "+6"), (44, 37, "−7")])],
        point="Read the symbol, then jump.", say="“Finger on 37. Add or subtract? On or back?”",
        student="“The symbol is +, so I jump on.”", ell="Partners say the stem before they jump.",
        tier2="Draw each jump as a small arc and count the arcs.",
        watch="Counting the start as a jump (37 + 6 = 42). Response: “The first jump lands on 38.”"),
    _gd(intro="In this problem we use the same numbers with 2 symbols.",
        steps=["Build only 45.", "+: put in 2 tens and 3 ones: 68.", "Build 45 again.", "−: take away 2 tens and 3 ones: 22."],
        tools=[T_B(45), T_PV(45)],
        point="Same numbers, different symbol, different answer.", say="“Why are the answers different?”",
        student="“This is a subtraction, so I take away 23.”", ell="Frame: “The answers are different because the symbol is different.”",
        tier2="For +, put blocks in. For −, take blocks away.",
        watch="Building both 45 and 23 to subtract. Response: “Build only 45. Take 23 away.”"),
    _gd(intro="In this problem a part is missing in the bar model.",
        steps=["The top bar is the whole: 48.", "13 is a part. A part is missing.", "Part missing: subtract. 48 − 13 = 35."],
        tools=[T_BAR(48, [13, "?"]), T_B(48)],
        point="A part is missing, so subtract: whole − part = part.", say="“Is the whole missing or a part?”",
        student="“A part is missing, so I subtract.”", ell="Forced choice: “whole or part?”",
        tier2="Build 48 and take away 13 with base 10.",
        watch="Adding 48 + 13. Response: “48 is the whole. A part is missing, so subtract.”"),
    _gd(intro="In this problem we compare 2 bars.",
        steps=["Mariam's bar: 23.", "Omar has the same and 14 more.", "So add: 23 + 14 = 37."],
        tools=[T_CMP("Mariam", 23, "Omar", 37, 14), T_NL(20, 40, [(23, 33, "+10"), (33, 37, "+4")])],
        point="Omar's bar is Mariam's 23 and 14 more, so we add to find Omar.", say="“Omar scored more. Is his number bigger or smaller?”",
        student="“Omar scored 37 goals.”", ell="Act it out: Omar holds Mariam's 23 and 14 more.",
        tier2="Build 2 cube towers: 23, then 23 and 14.",
        watch="Subtracting because of two numbers. Response: “Look at the bars. Is Omar's bar longer?”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem we add and subtract on a number line.",
        steps=["Point to the symbol.", "Finger on the start number.", "Jump on for +, back for −. Count the jumps."],
        tools=[T_NL(35, 45, [(37, 39, "+2"), (44, 41, "−3")])],
        point="★ Number line: on for +, back for −.", tell="“Look at the symbol first. One adds, one subtracts.”",
        ell="Frame: “The symbol is ___, so I jump ___.”", tier2="Put a finger on the start number first.",
        watch="Jumping on for both. Response: “Point to the symbol. Is it + or −?”"),
    _gd(intro="In this problem we use base 10 with 2 symbols.",
        steps=["Read the symbol.", "Build only 36.", "Ones first, then tens: put in for +, take away for −."],
        tools=[T_B(36), T_PV(36)],
        point="★ Base 10: ones first, no exchange.", tell="“Same numbers, two symbols. Check each one.”",
        ell="Frame: “This is an addition, so I add.”", tier2="Build 36; add 2 rods and 1 cube, then rebuild and take them away.",
        watch="Adding when the sign is −. Response: “Point to the symbol.”"),
    _gd(intro="In this problem the whole is missing.",
        steps=["The whole is missing: add.", "Ones: 6 + 5 = 11. Exchange 10 ones for 1 ten.", "Tens: 2 + 3 + 1 = 6 tens. 61."],
        tools=[T_BAR("?", [26, 35]), T_B(26)],
        point="★ Whole missing: add.", tell="“Look out: the ones make more than 10.”",
        ell="Frame: “The whole is missing, so I add.”", tier2="Build 26 and 35 with base 10, then count.",
        watch="Writing 51 (no exchange). Response: “11 ones: exchange 10 ones for 1 ten.”"),
    _gd(intro="In this problem we choose the symbol.",
        steps=["The whole is 56.", "A part is missing: write −.", "56 − 23 = 33."],
        tools=[T_BAR(56, [23, "?"]), T_B(56)],
        point="★★ The model, not a key word, tells us + or −.", student="“A part is missing, so I subtract.”",
        tell="“You write the symbol. Is the whole or a part missing?”",
        ell="Forced choice: “+ or −?” then the stem.", tier2="Cover the missing part; build 56 and take 23 away.",
        watch="Writing +. Response: “56 is the whole. What is missing?”"),
    _gd(intro="In this problem we subtract with an exchange.",
        steps=["A part is missing: write −.", "Ones: 2 − 6? No. Exchange 1 ten.", "12 − 6 = 6, 7 tens − 3 tens = 4 tens: 46."],
        tools=[T_BAR(82, ["?", 36]), T_B(82)],
        point="★★ Part missing with exchange: 82 − 36.", tell="“Look out: the ones cannot take away. Exchange.”",
        ell="Frame: “I exchanged 1 ten for 10 ones.”", tier2="Build only 82; break a rod into 10 cubes.",
        watch="Answer 54 (6 − 2). Response: “Can 2 ones take away 6? Exchange.”", reveals="Chooses − and exchanges across a ten."),
    _gd(intro="In this problem we find the green counters.",
        steps=["34 is the whole.", "17 blue is a part; green is the missing part.", "34 − 17: exchange 1 ten. 17."],
        tools=[T_BAR(34, [17, "?"]), T_B(34)],
        point="★★ “The rest” is the missing part.", tell="“The rest means the other part.”",
        ell="Pre-teach “the rest”. Frame: “___ counters are green.”", tier2="Count out 34 counters; take 17 away.",
        watch="Adding to 51. Response: “34 is all the counters. Can green be more than all?”"),
    _gd(intro="In this problem green is 17 more than blue.",
        steps=["Blue: 34.", "Green: 34 and 17 more. Add.", "34 + 17: 11 ones, exchange. 51."],
        tools=[T_CMP("blue", 34, "green", 51, 17), T_B(34)],
        point="★★★ “17 more” here means add: the green bar is longer.", tell="“Is green bigger or smaller than blue?”",
        ell="Act it out with 2 cube towers.", tier2="Draw two bars: blue 34, green 34 and 17.",
        watch="Subtracting. Response: “Does Yousef have more green or fewer?”"),
    _gd(intro="In this problem we do one clue at a time.",
        steps=["Noor: 16 less than 35. Subtract: 19.", "Write 19.", "Huda: 28 more than Noor. Add: 19 + 28 = 47."],
        tools=[T_NL(15, 50, [(35, 19, "−16"), (19, 47, "+28")]), T_B(35)],
        point="★★★ Multi-step: the answer to one step starts the next.", say="“Start with Sara. Then Noor. Then Huda.”",
        tell="“Less than: subtract. More than: add. One clue at a time.”",
        ell="Pre-teach “less than” (hand down) and “more than” (hand up).", tier2="Cover the Huda line until Noor is done.",
        watch="Stopping at 19. Response: “That is Noor. Now find Huda.”", stuck="Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="In this problem we add and subtract with base 10.",
        steps=["Read each symbol first.", "45 + 16: 11 ones, exchange: 61.", "45 − 16: exchange 1 ten: 29."],
        tools=[T_B(45), T_PV(45)],
        point="Chooses + or − and exchanges.", ell="Read each symbol aloud first.",
        tier2="Base 10 on the table; one at a time, the other covered.",
        watch="Same answer for both, or 31 for 45 − 16. Note it; do not correct during the exit ticket.",
        reveals="61 and 29. 31 means 6 − 5 was taken the wrong way."),
    _gd(intro="In this problem we find Fatima's number.",
        steps=["68 is the whole.", "11 is a part; Fatima's number is the missing part.", "68 − 11 = 57."],
        tools=[T_BAR(68, ["?", 11]), T_NL(50, 70, [(68, 58, "−10"), (58, 57, "−1")])],
        point="The bar shows a missing part, so subtract.", ell="Frame: “68 is the whole, so I subtract.”",
        tier2="Point to the bar: whole and parts.",
        watch="79 (added because of “more”). Note it for tomorrow.", reveals="57: uses the model, not the key word."),
]): p["guide"] = g

L["student_intro"] = "In this lesson we will look at the symbol and choose to add or subtract."


# ---- 27 Nov (content gaps): Visual / concrete support on every problem, warm-up box notes
from defs._gapg1 import S, add_support, warm_guides, W, TF, NL, BUN, PV, HUND, COL, BARPW, BARCMP, CLOCK, ADD2, SUB2  # noqa: E402


def _nl(a, b, op):
    """a number line step across a 10 (+ or −)."""
    r = a + b if op == "+" else a - b
    ten = (a // 10 + 1) * 10 if op == "+" else a // 10 * 10
    first = abs(ten - a); rest = b - first
    return S([f"Put {a} on a floor number line (or bead string).", f"{'Jump on' if op == '+' else 'Jump back'} {first} to {ten}.", f"Then {rest} more: {r}."],
             [f"Draw a number line from {min(a, r) - 2} to {max(a, r) + 2}.", f"Draw 2 jumps: {first} to the ten, then {rest}."],
             f"“{'Add' if op == '+' else 'Take'} {b}: {first} to make the ten, then {rest}.”",
             [NL(min(a, r) - 2, max(a, r) + 2, [a, ten, f"{op}{first}"], [ten, r, f"{op}{rest}"], labels="all")])


def _jumps(a, b, sign):
    """the jumps for a ± b on a number line: stop at the ten only when the jump crosses it."""
    r = a + b if sign == "+" else a - b
    t = (a // 10 + 1) * 10 if sign == "+" else a // 10 * 10
    if (sign == "+" and r <= t) or (sign == "−" and r >= t) or t == a:
        return [[a, r, f"{sign}{b}"]], f"Jump {'on' if sign == '+' else 'back'} {b}: {r}."
    f = abs(t - a)
    return [[a, t, f"{sign}{f}"], [t, r, f"{sign}{b - f}"]], f"Jump {'on' if sign == '+' else 'back'} {f} to {t}, then {b - f} more: {r}."


def _two(a, b, c, d):
    """2 number line facts on one card: + jumps go right, − jumps go left."""
    j1, w1 = _jumps(a, b, "+"); j2, w2 = _jumps(c, d, "−")
    lo, hi = min(a, c - d) - 1, max(a + b, c) + 1
    return S([f"Stand on {a} on a floor number line.", w1, f"Stand on {c}.", w2],
             ["Draw the number line.", f"+ {b}: the jumps go right. − {d}: the jumps go left."],
             "“+ jumps right. − jumps left.”", [NL(lo, hi, *j1, labels="all"), NL(lo, hi, *j2, labels="all")])


def _bars(a, b):
    """add and subtract the same 2 numbers with base 10."""
    return S([f"Build {a} with rods and cubes.", f"Add {b}: put {b // 10} rods and {b % 10} cubes with it. Count: {a + b}.", f"Build {a} again. Take away {b}: {a - b}."],
             [f"Draw {a} as sticks and dots.", f"Draw {b} more for +. Cross out {b} for −."], "“Read the symbol first: + or −.”",
             [BUN(a), COL("+", a, b), COL("-", a, b)])


add_support(L, {
    "prereq": [
        S(["Build 63 with rods and cubes.", "The − sign means take away. Take 21."], ["Circle the sign: −.", "Minus means subtract."], "“Read the symbol first. − means subtract.”",
          [BUN(63), COL("-", 63, 21)]),
        ADD2(31, 26),
        S(["Count 10 cubes.", "Snap them into 1 tower: 1 ten."], ["Draw 1 rod. Draw 10 dots next to it."], "“1 ten is 10 ones.”", [BUN(10), TF(10)]),
    ],
    "ido": [
        _two(58, 5, 61, 6),
        S(["Build 46 and 72 with rods and cubes.", "Count on from 46 to 50: 4. Then 50 to 72: 22.", "4 + 22 = 26."], ["Draw a number line from 46 to 72.", "Jump 4 to 50, then 22 to 72."],
          "“Difference: count on from the smaller number.”", [NL(40, 75, [46, 50, "+4"], [50, 72, "+22"], labels="all"), BARCMP("72", 72, "46", 46)]),
    ],
    "wedo": [
        _two(37, 6, 44, 7),
        _bars(45, 23),
        SUB2(48, 13, say="“The whole is 48. One part is 13. Find the other part.”", extra=[BARPW(48, [13, "?"])]),
        S(["Make Mariam's 23 with rods and cubes.", "Make Omar's: 23 and 14 more.", "Count Omar's: 37."], ["Draw 2 bars: Mariam 23, Omar 23 and 14 more.", "23 + 14 = 37."],
          "“14 more than 23: add.”", [BARCMP("Omar", 37, "Mariam", 23, diff=14), COL("+", 23, 14)]),
    ],
    "youdo": [
        _two(37, 2, 44, 3),
        _bars(36, 21),
        ADD2(26, 35, extra=[BARPW("?", [26, 35])]),
        SUB2(56, 23, say="“The whole is 56. Take the part: 56 − 23.”", extra=[BARPW(56, [23, "?"])]),
        SUB2(82, 36, say="“The whole is 82. Take the part: 82 − 36.”", extra=[BARPW(82, ["?", 36])]),
        SUB2(34, 17, say="“All 34. Take the 17 blue. The rest are green.”", extra=[BARPW(34, [17, "?"])]),
        S(["Make 34 blue with rods and cubes.", "Green is 34 and 17 more.", "Count green: 51."], ["Draw 2 bars: blue 34, green 34 and 17 more.", "34 + 17 = 51."],
          "“More than: add.”", [BARCMP("green", 51, "blue", 34, diff=17), COL("+", 34, 17)]),
        S(["Make Sara's 35.", "Noor: take 16 away: 19.", "Huda: 19 and 28 more: 47."], ["Draw a number line.", "Jump back 16 from 35. Then jump on 28."],
          "“Find Noor first. Then Huda.”", [NL(15, 50, [35, 19, "−16"], [19, 47, "+28"], labels="all"), COL("-", 35, 16), COL("+", 19, 28)]),
    ],
    "exit": [
        _bars(45, 16),
        S(["Make 68 with rods and cubes.", "Take away the 11 more: 57.", "Check: 57 and 11 more is 68."], ["Draw a bar of 68: ? and 11.", "68 − 11 = 57."],
          "“11 more than her number is 68. Take the 11 away.”", [BARPW(68, ["?", 11]), COL("-", 68, 11)]),
    ],
})

warm_guides(L, [
    W("In this box we double 8.", ["8 + 8.", "Fill a ten frame: 8 + 2 = 10.", "10 and 6 is 16."], "Double 8 is 16.",
      "Frame: “8 + 8 = ___.”", "Use two ten frames.", "Writing 15 or 88. Response: “Show 8 and 8 more. Count them.”", [TF(8, 8)],
      S(["Put 8 counters on each ten frame.", "Move 2 to fill the first frame: 10 and 6."], ["Draw 2 ten frames with 8 dots.", "Count: 16."], "“8 and 8 is 16.”", [TF(8, 8)])),
    W("In this box we tell the time.", ["The minute hand points to 12.", "The hour hand points to 3.", "It is 3 o’clock."], "Minute hand on 12 means o’clock.",
      "Frame: “It is ___ o’clock.”", "Use a toy clock.", "Writing 12 o’clock. Response: “Read the short hand.”", [CLOCK("3:00", digital=False, hands=True)],
      S(["Set a toy clock to 3 o’clock.", "Point to the short hand: 3."], ["Draw the clock. Hour hand to 3, minute hand to 12."], "“The hour hand points to 3.”", [CLOCK("3:00", digital=False, hands=True)])),
    W("In this box we count on from 98.", ["Say 97, 98.", "Count on 1: 99.", "Then 100."], "Count on 1 each time.",
      "Frame: “After 98 comes ___.”", "Use a hundred square.", "Writing 910 for 100. Response: “After 99 comes 100.”", [HUND([97, 98, 99, 100], end=100, window=[81, 100])],
      S(["Point along a hundred square: 97, 98, 99, 100."], ["Draw a number track 95 to 100.", "Fill in 99 and 100."], "“1 more each time.”",
        [{"k": "numbertrack", "from": 95, "to": 100, "hide": [99, 100]}])),
    W("In this box we find 10 more than 46.", ["46 is 4 tens and 6 ones.", "Add 1 ten: 5 tens.", "Write 56."], "10 more: the tens digit goes up 1.",
      "Frame: “10 more than 46 is ___.”", "Build 46 and add 1 rod.", "Writing 47 (1 more). Response: “10 more is 1 more ten.”", [BUN(46), HUND([46, 56])],
      S(["Build 46 with rods and cubes.", "Add 1 rod. Count: 56."], ["Find 46 on a hundred square.", "Go down 1 row: 56."], "“10 more: 1 more ten.”", [BUN(56), HUND([46, 56])])),
])


# ---- 27 Nov (best tools, G1 wave): every problem's 2-3 best tools, ranked (lesson model first), pre-loaded with its
# values, and each Visual / concrete support card's concrete + visual tool (handoff/team/BESTTOOLS.md). Keep this LAST.
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "tenframe", "count": 8, "frames": 2, "count2": 8}, {"k": "numberline", "from": 0, "to": 20, "jumps": [[8, 10, "+2"], [10, 16, "+6"]]}, {"k": "partwhole", "whole": "?", "parts": [8, 8], "answer": 16}],
        [{"k": "clock", "time": "3:00", "digital": False, "hands": True}, {"k": "clock", "time": "3:00", "digital": True}],
        [{"k": "hundred", "shade": [97, 98, 99, 100], "end": 100, "window": [81, 100]}, {"k": "numbertrack", "from": 95, "to": 100, "hide": [99, 100]}, {"k": "numberline", "from": 80, "to": 100, "step": 1, "labels": "ends", "marks": [97, 98, 99, 100]}],
        [{"k": "bundles", "tens": 4, "ones": 6}, {"k": "hundred", "shade": [46, 56]}, {"k": "base10", "a": 46, "op": "show", "cols": ["T", "O"]}],
    ],
    "prereq": [
        [{"k": "numberline", "from": 40, "to": 65, "labels": "all", "jumps": [[63, 42, "−21"]]}, {"k": "base10", "a": 63, "b": 21, "op": "-", "cols": ["T", "O"]}, {"k": "bundles", "tens": 6, "ones": 3}],
        [{"k": "numberline", "from": 30, "to": 60, "step": 1, "labels": "ends", "jumps": [[31, 57, "+26"]]}, {"k": "base10", "a": 31, "b": 26, "op": "+", "cols": ["T", "O"], "answer": 57}, {"k": "bundles", "tens": 3, "ones": 1}],
        [{"k": "base10", "a": 10, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 1, "ones": 0}, {"k": "pvchart", "cols": ["T", "O"], "digits": 10}],
    ],
    "ido": [
        [{"k": "numberline", "from": 54, "to": 64, "labels": "all", "jumps": [[58, 63, "+5"], [61, 55, "−6"]]}, {"k": "base10", "a": 58, "b": 3, "op": "-", "cols": ["T", "O"]}, {"k": "bundles", "tens": 5, "ones": 8}],
        [{"k": "numberline", "from": 40, "to": 75, "labels": "all", "jumps": [[72, 32, "−40"], [32, 26, "−6"]]}, {"k": "base10", "a": 72, "b": 46, "op": "-", "cols": ["T", "O"]}, {"k": "bundles", "tens": 7, "ones": 2}],
    ],
    "wedo": [
        [{"k": "numberline", "from": 35, "to": 45, "labels": "all", "jumps": [[37, 43, "+6"], [44, 37, "−7"]]}, {"k": "base10", "a": 37, "b": 0, "op": "-", "cols": ["T", "O"]}, {"k": "bundles", "tens": 3, "ones": 7}],
        [{"k": "base10", "a": 45, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 4, "ones": 5}, {"k": "pvchart", "cols": ["T", "O"], "digits": 45}],
        [{"k": "barmodel", "mode": "partwhole", "whole": 48, "parts": [13, "?"]}, {"k": "base10", "a": 48, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 4, "ones": 8}],
        [{"k": "numberline", "from": 20, "to": 40, "labels": "all", "jumps": [[23, 33, "+10"], [33, 37, "+4"]]}, {"k": "base10", "a": 23, "b": 14, "op": "+", "cols": ["T", "O"]}, {"k": "bundles", "tens": 2, "ones": 3}],
    ],
    "youdo": [
        [{"k": "numberline", "from": 35, "to": 45, "labels": "all", "jumps": [[37, 39, "+2"], [44, 41, "−3"]]}, {"k": "base10", "a": 37, "b": 4, "op": "+", "cols": ["T", "O"]}, {"k": "bundles", "tens": 3, "ones": 7}],
        [{"k": "base10", "a": 36, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 3, "ones": 6}, {"k": "pvchart", "cols": ["T", "O"], "digits": 36}],
        [{"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [26, 35]}, {"k": "base10", "a": 26, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 2, "ones": 6}],
        [{"k": "barmodel", "mode": "partwhole", "whole": 56, "parts": [23, "?"]}, {"k": "base10", "a": 56, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 5, "ones": 6}],
        [{"k": "barmodel", "mode": "partwhole", "whole": 82, "parts": ["?", 36]}, {"k": "base10", "a": 82, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 8, "ones": 2}],
        [{"k": "base10", "a": 34, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 3, "ones": 4}, {"k": "barmodel", "mode": "partwhole", "whole": 34, "parts": [17, "?"]}],
        [{"k": "base10", "a": 34, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 3, "ones": 4}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "blue", "value": 34}, {"label": "green", "value": 51}], "diff": 17}],
        [{"k": "numberline", "from": 15, "to": 50, "labels": "all", "jumps": [[35, 19, "−16"], [19, 47, "+28"]]}, {"k": "base10", "a": 35, "b": 12, "op": "+", "cols": ["T", "O"]}, {"k": "bundles", "tens": 3, "ones": 5}],
    ],
    "exit": [
        [{"k": "base10", "a": 45, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 4, "ones": 5}, {"k": "pvchart", "cols": ["T", "O"], "digits": 45}],
        [{"k": "numberline", "from": 50, "to": 70, "labels": "all", "jumps": [[68, 58, "−10"], [58, 57, "−1"]]}, {"k": "base10", "a": 68, "b": 11, "op": "-", "cols": ["T", "O"]}, {"k": "bundles", "tens": 6, "ones": 8}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "tenframe", "count": 8, "frames": 2, "count2": 8}, {"k": "tenframe", "count": 8, "count2": 8, "frames": 2}),
        ({"k": "clock", "time": "3:00", "digital": False, "hands": True}, {"k": "clock", "time": "3:00", "digital": True}),
        ({"k": "hundred", "shade": [97, 98, 99, 100], "end": 100, "window": [81, 100]}, {"k": "numbertrack", "from": 95, "to": 100, "hide": [99, 100]}),
        ({"k": "base10", "a": 46, "op": "show", "cols": ["T", "O"]}, {"k": "hundred", "shade": [46, 56]}),
    ],
    "prereq": [
        ({"k": "base10", "a": 63, "b": 21, "op": "-", "cols": ["T", "O"]}, {"k": "bundles", "tens": 6, "ones": 3}),
        ({"k": "base10", "a": 31, "b": 26, "op": "+", "cols": ["T", "O"], "answer": 57}, {"k": "bundles", "tens": 3, "ones": 1}),
        ({"k": "bundles", "tens": 1, "ones": 0}, {"k": "dotcards", "n": 10, "layout": "frame"}),
    ],
    "ido": [
        ({"k": "numberline", "from": 54, "to": 64, "labels": "all", "jumps": [[58, 60, "+2"], [60, 63, "+3"]]}, {"k": "numberline", "from": 54, "to": 64, "labels": "all", "jumps": [[61, 60, "−1"], [60, 55, "−5"]]}),
        ({"k": "base10", "a": 72, "b": 46, "op": "-", "cols": ["T", "O"]}, {"k": "numberline", "from": 40, "to": 75, "labels": "all", "jumps": [[46, 50, "+4"], [50, 72, "+22"]]}),
    ],
    "wedo": [
        ({"k": "numberline", "from": 36, "to": 45, "labels": "all", "jumps": [[37, 40, "+3"], [40, 43, "+3"]]}, {"k": "numberline", "from": 36, "to": 45, "labels": "all", "jumps": [[44, 40, "−4"], [40, 37, "−3"]]}),
        ({"k": "base10", "a": 45, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 4, "ones": 5}),
        ({"k": "base10", "a": 48, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 4, "ones": 8}),
        ({"k": "base10", "a": 23, "b": 14, "op": "+", "cols": ["T", "O"]}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "Omar", "value": 37}, {"label": "Mariam", "value": 23}], "diff": 14}),
    ],
    "youdo": [
        ({"k": "numberline", "from": 36, "to": 45, "labels": "all", "jumps": [[37, 39, "+2"]]}, {"k": "numberline", "from": 36, "to": 45, "labels": "all", "jumps": [[44, 41, "−3"]]}),
        ({"k": "base10", "a": 36, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 3, "ones": 6}),
        ({"k": "base10", "a": 26, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 2, "ones": 6}),
        ({"k": "base10", "a": 56, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 5, "ones": 6}),
        ({"k": "base10", "a": 82, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 8, "ones": 2}),
        ({"k": "base10", "a": 34, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 3, "ones": 4}),
        ({"k": "base10", "a": 34, "op": "show", "cols": ["T", "O"]}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "green", "value": 51}, {"label": "blue", "value": 34}], "diff": 17}),
        ({"k": "numberline", "from": 15, "to": 50, "labels": "all", "jumps": [[35, 19, "−16"], [19, 47, "+28"]]}, {"k": "column", "op": "-", "a": 35, "b": 16}),
    ],
    "exit": [
        ({"k": "base10", "a": 45, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 4, "ones": 5}),
        ({"k": "base10", "a": 68, "b": 11, "op": "-", "cols": ["T", "O"]}, {"k": "barmodel", "mode": "partwhole", "whole": 68, "parts": ["?", 11]}),
    ],
})

# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 8 + 8 with your number cards.', choices=[15, 16, 17], answer=16, correct_when='Shows 16 (the number cards): 16', tool={'k': 'tenframe', 'count': 8, 'frames': 2, 'count2': 8}),
        dict(mode='tap', card='word', prompt='Point to the right time.', choices=["2 o'clock", "3 o'clock", "4 o'clock"], answer="3 o'clock", correct_when="Points to or taps 3 o'clock: 3 o’clock", tool={'k': 'clock', 'time': '3:00', 'digital': False, 'hands': True}),
        dict(mode='hold_up', card='number', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'Show the 1st missing number.', 'choices': [98, 99, 100], 'answer': 99, 'card': 'number'}, {'prompt': 'Show the 2nd missing number.', 'choices': [99, 100, 101], 'answer': 100, 'card': 'number'}], correct_when='Says 99 and 100 (or holds up the cards): 99, 100', tool={'k': 'hundred', 'shade': [97, 98, 99, 100], 'end': 100, 'window': [81, 100]}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[55, 56, 57], answer=56, correct_when='Shows 56 (the number cards): 56', tool={'k': 'bundles', 'tens': 4, 'ones': 6}),
    ],
    "prereq": [
        dict(mode='tap', card='word', prompt='Point to the right one.', choices=['add', 'subtract'], answer='subtract', correct_when='Points to or taps subtract: subtract', tool={'k': 'numberline', 'from': 40, 'to': 65, 'labels': 'all', 'jumps': [[63, 42, '−21']]}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 31 + 26 with your number cards.', choices=[56, 57, 58], answer=57, correct_when='Shows 57 (the number cards): 57', tool={'k': 'numberline', 'from': 30, 'to': 60, 'step': 1, 'labels': 'ends', 'jumps': [[31, 57, '+26']]}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 (fingers or the 10 card): 10', tool={'k': 'base10', 'a': 10, 'op': 'show', 'cols': ['T', 'O']}),
    ],
    "ido": [
        dict(mode='hold_up', card='number', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '58 + 5 = ___ 61 − 6 = ...', 'choices': [62, 63, 64], 'answer': 63, 'card': 'number'}, {'prompt': '58 + 5 = 63 61 − 6 = ___.', 'choices': [54, 55, 56], 'answer': 55, 'card': 'number'}], correct_when='Says 63 and 55 (or holds up the cards): 63 · 55', tool={'k': 'numberline', 'from': 54, 'to': 64, 'labels': 'all', 'jumps': [[58, 63, '+5'], [61, 55, '−6']]}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[25, 26, 27], answer=26, correct_when='Shows 26 (the number cards): 26', tool={'k': 'numberline', 'from': 40, 'to': 75, 'labels': 'all', 'jumps': [[72, 32, '−40'], [32, 26, '−6']]}),
    ],
    "wedo": [
        dict(mode='hold_up', card='number', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '37 + 6 = ___ 44 − 7 = ...', 'choices': [42, 43, 44], 'answer': 43, 'card': 'number'}, {'prompt': '37 + 6 = 43 44 − 7 = ___.', 'choices': [36, 37, 38], 'answer': 37, 'card': 'number'}], correct_when='Says 43 and 37 (or holds up the cards): 43 · 37', tool={'k': 'numberline', 'from': 35, 'to': 45, 'labels': 'all', 'jumps': [[37, 43, '+6'], [44, 37, '−7']]}),
        dict(mode='hold_up', card='number', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '45 + 23 = ___.', 'choices': [67, 68, 69], 'answer': 68, 'card': 'number'}, {'prompt': '45 − 23 = ___.', 'choices': [21, 22, 23], 'answer': 22, 'card': 'number'}], correct_when='Says 68 and 22 (or holds up the cards): 68 · 22', tool={'k': 'base10', 'a': 45, 'op': 'show', 'cols': ['T', 'O']}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[34, 35, 36], answer=35, correct_when='Shows 35 (the number cards): 35', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': 48, 'parts': [13, '?']}),
        dict(mode='say', prompt='Tell me the answers, then show each number with your cards.', frame='23 ___ 14 = ___', correct_when='Says 23, 14 and 37 (or holds up the cards): 23 + 14 = 37', tool={'k': 'numberline', 'from': 20, 'to': 40, 'labels': 'all', 'jumps': [[23, 33, '+10'], [33, 37, '+4']]}),
    ],
    "youdo": [
        dict(mode='hold_up', card='number', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '37 + 2 = ___ 44 − 3 = ...', 'choices': [38, 39, 40], 'answer': 39, 'card': 'number'}, {'prompt': '37 + 2 = 39 44 − 3 = ___.', 'choices': [40, 41, 42], 'answer': 41, 'card': 'number'}], correct_when='Says 39 and 41 (or holds up the cards): 39 · 41', tool={'k': 'numberline', 'from': 35, 'to': 45, 'labels': 'all', 'jumps': [[37, 39, '+2'], [44, 41, '−3']]}),
        dict(mode='hold_up', card='number', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '36 + 21 = ___.', 'choices': [56, 57, 58], 'answer': 57, 'card': 'number'}, {'prompt': '36 − 21 = ___.', 'choices': [14, 15, 16], 'answer': 15, 'card': 'number'}], correct_when='Says 57 and 15 (or holds up the cards): 57 · 15', tool={'k': 'base10', 'a': 36, 'op': 'show', 'cols': ['T', 'O']}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[60, 61, 62], answer=61, correct_when='Shows 61 (the number cards): 61', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': '?', 'parts': [26, 35]}),
        dict(mode='say', prompt='Tell me the answers, then show each number with your cards.', frame='56 ___ 23 =, ___', correct_when='Says 56, 23 and 33 (or holds up the cards): 56 − 23 = 33', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': 56, 'parts': [23, '?']}),
        dict(mode='say', prompt='Tell me the answers, then show each number with your cards.', frame='82 ___ 36 = ___', correct_when='Says 82, 36 and 46 (or holds up the cards): 82 − 36 = 46', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': 82, 'parts': ['?', 36]}),
        dict(mode='say', prompt='Tell me the answers, then show each number with your cards.', frame='34 ___ 17 = ___', correct_when='Says 34, 17 and 17 (or holds up the cards): 34 − 17 = 17 green', tool={'k': 'base10', 'a': 34, 'op': 'show', 'cols': ['T', 'O']}),
        dict(mode='say', prompt='Tell me the answers, then show each number with your cards.', frame='34 ___ 17 =, ___', correct_when='Says 34, 17 and 51 (or holds up the cards): 34 + 17 = 51 green', tool={'k': 'base10', 'a': 34, 'op': 'show', 'cols': ['T', 'O']}),
        dict(mode='say', prompt='Tell me the answers, then show each number with your cards.', frame='Noor: 35 − 16 = ___, Huda: ___ + 28 = ___', correct_when='Says 19 and 47 (or holds up the cards): Noor 19 · Huda 47', tool={'k': 'numberline', 'from': 15, 'to': 50, 'labels': 'all', 'jumps': [[35, 19, '−16'], [19, 47, '+28']]}),
    ],
    "exit": [
        dict(mode='hold_up', card='number', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '45 + 16 = ___ 45 − 16 = ...', 'choices': [60, 61, 62], 'answer': 61, 'card': 'number'}, {'prompt': '45 + 16 = 61 45 − 16 = ___.', 'choices': [28, 29, 30], 'answer': 29, 'card': 'number'}], correct_when='Says 61 and 29 (or holds up the cards): 61 · 29', tool={'k': 'base10', 'a': 45, 'op': 'show', 'cols': ['T', 'O']}),
        dict(mode='say', prompt='Tell me the answers, then show each number with your cards.', frame='68 ___ 11 = ___', correct_when='Says 68, 11 and 57 (or holds up the cards): 68 − 11 = 57', tool={'k': 'numberline', 'from': 50, 'to': 70, 'labels': 'all', 'jumps': [[68, 58, '−10'], [58, 57, '−1']]}),
    ],
})
