"""G2 · Odd and even numbers (custom CCSS lesson #12, 2.OA.C.3).
No White Rose step: written from CCSS 2.OA.C.3 and its Essential Element EE.2.OA.3 (equally distribute even numbers
of objects between two groups). MW4K sheets the site lists for it used as problem ideas, reworded and redrawn:
Number Sense 02 Group in Pairs (circle pairs, write odd or even), 13 Count and Identify, 01 Odd and Even
(circle the odd / even numbers), 08 Writing Double Facts (8 = ___ + ___, 14 marbles, 10 children in 2 rows).
Pictures for SPED/ELL: counters in pairs (green rings, the one left over in red), cubes in pairs, 2 rows
(flat end = even, one sticking out = odd), and 2 equal groups for the doubles fact."""
import svg
from lessons import BOX, SBOX, lines, choices, _gd
from defs.g2_the_4_times_table import track4

_F = 'font-family="Andika, sans-serif"'
BLUE, RED, GREEN, YEL = "#2f86d6", "#e04a3a", "#2e9b4f", "#f2c300"


def _write(s):
    return s.replace('<svg ', '<svg data-write="1" ', 1)


def _obj(cx, cy, r, kind, color):
    """one object: a counter, a star or an apple."""
    if kind == "star":
        import math
        pts = " ".join(f'{cx + (r if i % 2 == 0 else r * 0.45) * math.sin(i * math.pi / 5):.1f},'
                       f'{cy - (r if i % 2 == 0 else r * 0.45) * math.cos(i * math.pi / 5):.1f}' for i in range(10))
        return f'<polygon points="{pts}" fill="{YEL}" stroke="#222" stroke-width="1.6" stroke-linejoin="round"/>'
    if kind == "apple":
        return (f'<circle cx="{cx}" cy="{cy+2}" r="{r*0.9}" fill="{RED}" stroke="#222" stroke-width="1.6"/>'
                f'<line x1="{cx}" y1="{cy-r*0.7}" x2="{cx+2}" y2="{cy-r*1.15}" stroke="#5a3a1a" stroke-width="3" stroke-linecap="round"/>'
                f'<ellipse cx="{cx+r*0.42}" cy="{cy-r*0.92}" rx="{r*0.32}" ry="{r*0.16}" fill="{GREEN}" stroke="#222" stroke-width="1"/>')
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{color}" stroke="#222" stroke-width="1.6"/>'


def pairs(n, per_row=8, r=17, gap=50, kind="counter", color=BLUE, rings=False):
    """n objects in rows, spaced so pairs can be circled. rings=True draws a green ring round each pair and a red
    dashed ring with 'left over' round an odd one out. rings=False leaves them for students to circle (data-write)."""
    rows = (n + per_row - 1) // per_row
    rowh = 2 * r + 34
    pad = 14
    body = ""
    for i in range(n):
        c, rw = i % per_row, i // per_row
        # a little extra space between pairs, so pairs read as pairs
        cx = pad + r + c * gap + (c // 2) * 8
        cy = pad + r + 6 + rw * rowh
        if rings and i % 2 == 0 and i + 1 < n:
            body += (f'<rect x="{cx-r-7}" y="{cy-r-8}" width="{gap+2*r+14}" height="{2*r+16}" rx="{r+8}" '
                     f'fill="#eaf6ee" stroke="{GREEN}" stroke-width="3"/>')
        if rings and i == n - 1 and n % 2 == 1:
            body += (f'<circle cx="{cx}" cy="{cy}" r="{r+9}" fill="#fdecea" stroke="{RED}" stroke-width="3" stroke-dasharray="6 4"/>'
                     f'<text x="{cx}" y="{cy+r+29}" {_F} font-size="16" font-weight="700" fill="{RED}" text-anchor="middle">left over</text>')
    for i in range(n):
        c, rw = i % per_row, i // per_row
        cx = pad + r + c * gap + (c // 2) * 8
        cy = pad + r + 6 + rw * rowh
        body += _obj(cx, cy, r, kind, color)
    cols = min(n, per_row)
    W = 2 * pad + 2 * r + (cols - 1) * gap + ((cols - 1) // 2) * 8
    if rings and n % 2 and (n - 1) % per_row == cols - 1:
        W += 12  # room for the 'left over' label under the last object
    H = 2 * pad + rows * rowh - 22 + (14 if rings and n % 2 else 0)
    out = svg._svg(W, H, body)
    return out if rings else _write(out)


def tower(n, s=34, label=True):
    """n cubes put in pairs, partners one above the other: 2 rows of cubes.
    Even: the end is flat. Odd: one red cube sticks out with no partner."""
    k = (n + 1) // 2
    pad = 6
    lab = 130 if label and n % 2 else 0
    W = pad * 2 + k * s + lab
    H = pad * 2 + 2 * s
    body = ""
    for i in range(n):
        col, row = i // 2, i % 2
        x = pad + col * s
        y = pad + row * s
        odd_end = (n % 2 == 1 and i == n - 1)
        body += f'<rect x="{x}" y="{y}" width="{s}" height="{s}" fill="{RED if odd_end else BLUE}" stroke="#222" stroke-width="1.8"/>'
        if odd_end and label:
            ym = y + s / 2
            body += (f'<line x1="{x+s+8}" y1="{ym}" x2="{x+s+26}" y2="{ym}" stroke="{RED}" stroke-width="3"/>'
                     f'<polygon points="{x+s+3},{ym} {x+s+13},{ym-6} {x+s+13},{ym+6}" fill="{RED}"/>'
                     f'<text x="{x+s+32}" y="{ym+6}" {_F} font-size="18" font-weight="700" fill="{RED}">no partner</text>')
    return svg._svg(W, H, body)


def two_boxes(a=0, b=0, w=None, r=14, gap=38, label=("Group 1", "Group 2"), hold=4):
    """2 groups side by side (rounded boxes). a, b counters in each; 0 leaves the box empty to draw in."""
    per = max(a, b, hold)
    cols = min(per, 4)
    rows = (per + cols - 1) // cols
    bw = w or (18 + cols * gap)
    bh = 34 + rows * gap
    body = ""
    for t, n in enumerate((a, b)):
        x0 = 4 + t * (bw + 26)
        body += (f'<rect x="{x0}" y="4" width="{bw}" height="{bh}" rx="14" fill="#fff8e1" stroke="#222" stroke-width="2"/>'
                 f'<text x="{x0+bw/2}" y="24" {_F} font-size="15" font-weight="700" text-anchor="middle">{label[t]}</text>')
        for i in range(n):
            cx = x0 + 9 + gap / 2 + (i % cols) * gap
            cy = 34 + gap / 2 + (i // cols) * gap - 4
            body += f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{BLUE}" stroke="#222" stroke-width="1.6"/>'
    out = svg._svg(8 + 2 * bw + 26, bh + 8, body)
    return out if (a or b) else _write(out)


def side(*items, gap=60):
    """pictures side by side with a big label under each: (svg, label)."""
    import re
    parts = []
    H = max(float(re.search(r'height="([\d.]+)"', s).group(1)) for s, _ in items)
    for s, lab in items:
        w = float(re.search(r'width="([\d.]+)"', s).group(1)); h = float(re.search(r'height="([\d.]+)"', s).group(1))
        inner = re.sub(r'^<svg[^>]*>|</svg>$', '', s)
        vb = re.search(r'viewBox="([^"]+)"', s).group(1)
        pic = svg._svg(w, H, f'<svg x="0" y="0" width="{w}" height="{h}" viewBox="{vb}">{inner}</svg>')
        cap = svg._svg(w, 34, f'<text x="{w/2}" y="26" {_F} font-size="22" font-weight="700" text-anchor="middle">{lab}</text>')
        parts.append(svg.stack(pic, cap, gap=6))
    return svg.side_by_side(*parts, gap=gap)


def speech_big(name, lines_, w=260):
    """a speech bubble with large text."""
    h = 44 + 36 * len(lines_)
    body = (f'<rect x="3" y="3" width="{w}" height="{h}" rx="16" fill="white" stroke="#222" stroke-width="2.5"/>'
            f'<polygon points="30,{h+2} 30,{h+22} 54,{h+2}" fill="white" stroke="#222" stroke-width="2.5" stroke-linejoin="round"/>'
            f'<rect x="28" y="{h-2}" width="28" height="5" fill="white"/>'
            f'<text x="18" y="32" {_F} font-weight="700" font-size="26">{name}:</text>')
    for k, t in enumerate(lines_):
        body += f'<text x="18" y="{70+k*36}" {_F} font-size="28">{t}</text>'
    return svg._svg(w + 6, h + 26, body)


def left_label(t, pic):
    """a big number to the left of a picture."""
    import re
    h = float(re.search(r'height="([\d.]+)"', pic).group(1))
    lab = svg._svg(44, h, f'<text x="2" y="{h/2+9}" {_F} font-size="26" font-weight="700">{t}</text>')
    return svg.side_by_side(lab, pic, gap=6)


def oe():
    """circle one: odd / even."""
    return '<span class="pick">odd</span> <span class="pick">even</span>'


def pairs_work(n):
    return (f'<p class="frame">{BOX} pairs. {BOX} left over.</p>'
            f'<p class="frame">{n} is {oe()}</p>')


def dbl(n=None):
    return f'<p class="frame">{n if n is not None else BOX} = {BOX} + {BOX}</p>'


L = dict(
    id="G2_Odd_and_even_numbers", warm_h=30, check_h=48,
    tools=["counters", "cube", "tenframe", "hundred"],
    grade="Grade 2",
    title="Odd and even numbers",
    ican="I can tell if a number is odd or even. I can write an even number as a double.",
    ccss="2.OA.C.3",
    wrm="Custom CCSS lesson · #12",
    warm_domains=["Number", "Add", "Shapes", "Length"],
    warm=[
        dict(low=dict(q=f'What is <b>1 more</b>?<p class="big">39 → {SBOX}</p>', a="40", slide="1 more than 39 is ___"),
             high=dict(q=f'What is <b>10 more</b>?<p class="big">57 → {SBOX}</p>', a="67", slide="10 more than 57 is ___")),
        dict(low=dict(q=f'<p class="big">34 + 25 = {SBOX}</p>', a="59", slide="34 + 25 = ___"),
             high=dict(q=f'<p class="big">47 + 38 = {SBOX}</p>', a="85", slide="47 + 38 = ___")),
        dict(low=dict(q=f'A quadrilateral has {SBOX} vertices.', a="4", slide="A quadrilateral has ___ vertices."),
             high=dict(q=f'A square-based pyramid has {SBOX} vertices.', a="5", slide="A square-based pyramid has ___ vertices.")),
        dict(low=dict(q=f'Which is <b>longer</b>?{choices(["8 cm", "3 m"])}', a="3 m", slide="Which is longer: 8 cm or 3 m?"),
             high=dict(q=f'A door is about…{choices(["2 cm", "2 m", "20 m"])}', a="2 m", slide="A door is about 2 cm, 2 m or 20 m tall?")),
    ],
    prereq=[
        dict(q=f'Count in 2s.<p class="big">2, 4, 6, {SBOX}</p>', a="8", slide="Count in 2s: 2, 4, 6, ___"),
        dict(q=f'<p class="big">5 + 5 = {SBOX}</p>', a="10", slide="5 + 5 = ___"),
        dict(q=f'Are the 2 groups <b>equal</b>?<div class="vis">{two_boxes(3, 3, r=11, gap=30, label=("", ""))}</div>'
               '<p class="frame"><span class="pick">Yes</span> <span class="pick">No</span></p>',
             a="Yes (3 and 3)", slide="Are the 2 groups equal? 3 counters and 3 counters."),
    ],
    intro=dict(
        vocab=[("pair", "2 together"), ("even", "every one has a partner"), ("odd", "1 is left over")],
        svg=side((svg.stack(pairs(6, per_row=6, rings=True), tower(6), gap=18), "6 is even"),
                 (svg.stack(pairs(7, per_row=8, rings=True), tower(7), gap=18), "7 is odd"), gap=50),
        rule="Make pairs. No one left over: even. 1 left over: odd. Even numbers end in 0, 2, 4, 6 or 8.",
        stem="___ is even. Every one has a partner.  ___ is odd. 1 is left over.",
    ),
    ido=[
        dict(prompt="Make pairs. Is 9 odd or even?", svg=pairs(9, per_row=6, rings=True), work=pairs_work(9),
             a="4 pairs. 1 left over. 9 is odd.",
             notes="DO: Ring 2 counters at a time with your finger. SAY: 'A pair is 2 together.' Count the pairs: 1, 2, 3, 4. Point to the last one. SAY: 'This one has no partner. 1 is left over, so 9 is odd.' Students say: '9 is odd. 1 is left over.'"),
        dict(prompt="Put 12 cubes in pairs. Is 12 odd or even? Write a doubles fact.",
             svg=svg.stack(left_label("12", tower(12)), left_label("11", tower(11)), gap=22)
             .replace('<svg ', '<svg style="max-height:330px" ', 1),
             work=f'<p class="frame">12 is {oe()}</p>' + dbl(12),
             a="12 is even (flat end). 12 = 6 + 6. (11 is odd: 1 cube has no partner.)",
             notes="DO: Build 12 with real cubes, in 2 rows, each cube with a partner. SAY: 'Look at the end. It is flat: every cube has a partner. 12 is even.' Run a finger along each row: 'This row is 6, this row is 6. 2 equal groups. 12 = 6 + 6. That is a doubles fact.' Then show 11: 'One cube sticks out. It has no partner. 11 is odd.'"),
    ],
    wedo=[
        dict(prompt="Circle the pairs. Is 11 odd or even?", svg=pairs(11, per_row=6, kind="star"), work=pairs_work(11),
             a="5 pairs. 1 left over. 11 is odd.",
             notes="Students circle 2 stars at a time on the sheet. ASK: 'How many pairs? Is any star left over?' Chorus: '11 is odd. 1 is left over.'"),
        dict(prompt="Count in 2s. Fill in the even numbers.",
             svg=track4(["0", "2", "4", "", "8", "", "12", "", "", "18", ""], w=60, h=52, per_row=6),
             work=f'<p class="frame">Even numbers end in {SBOX} {SBOX} {SBOX} {SBOX} {SBOX}</p>',
             a="6, 10, 14, 16, 20. They end in 0, 2, 4, 6, 8.",
             notes="Count in 2s together, finger on each box, whisper the odd numbers in between. ASK: 'Look at the last digit. What do you notice?' (0, 2, 4, 6, 8 again and again)."),
        dict(prompt="Share 14 counters into 2 equal groups. Draw them. Write the doubles fact.", svg=two_boxes(0, 0, hold=8),
             work=dbl(14), a="7 in each group. 14 = 7 + 7",
             notes="Partners deal 14 real counters: one for you, one for me. Then draw them. ASK: 'Are the groups equal? Is anything left over?' (no, so 14 is even). Say: '14 = 7 + 7.'"),
        dict(prompt="Is 16 odd or even? How do you know?", svg=tower(16),
             work=f'<p class="frame">16 is {oe()}</p>' + dbl(16),
             a="Even: flat end, every cube has a partner. 16 = 8 + 8",
             notes="Cold call: 'Look at the end. Is it flat?' Count the cubes in one row: 8. SAY: '8 and 8. 16 = 8 + 8. 16 is even.' Students say the stem to a partner."),
    ],
    youdo=[
        dict(stars=1, prompt="Circle the pairs. Is 7 odd or even?", svg=pairs(7, per_row=8, kind="apple"), work=pairs_work(7),
             a="3 pairs. 1 left over. 7 is odd."),
        dict(stars=1, prompt="Is 8 odd or even? Write the doubles fact.", svg=tower(8),
             work=f'<p class="frame">8 is {oe()}</p>' + dbl(8), a="Even. 8 = 4 + 4"),
        dict(stars=1, prompt="Circle odd or even.",
             work=f'<p class="frame">4 is {oe()}</p><p class="frame">9 is {oe()}</p><p class="frame">6 is {oe()}</p>',
             a="4 even · 9 odd · 6 even"),
        dict(stars=2, prompt="Complete the doubles facts.", work=dbl(4) + dbl(6) + dbl(20),
             a="4 = 2 + 2 · 6 = 3 + 3 · 20 = 10 + 10"),
        dict(stars=2, prompt="Circle the even numbers.", work=choices([3, 12, 15, 20]) + choices([17, 8, 19, 14]),
             a="12, 20, 8, 14"),
        dict(stars=2, prompt="10 children stand in 2 equal lines. How many in each line?", svg=two_boxes(0, 0, label=("Line 1", "Line 2"), hold=6),
             work=dbl(10), a="5 in each line. 10 = 5 + 5"),
        dict(stars=3, prompt="Saad says 13 is even. Is Saad correct?", svg=speech_big("Saad", ["13 is even.", "13 = 6 + 7"]),
             work='<p class="frame"><span class="pick">Yes</span> <span class="pick">No</span></p>'
                  f'<p class="frame">13 is {oe()}</p>',
             a="No. 6 and 7 are not equal. 13 is odd: 6 pairs and 1 left over."),
        dict(stars=3, prompt="I am even. I am between 11 and 15. I am not 12. What number am I?",
             work=f'<p class="frame">I am {BOX}</p>' + dbl(), a="14. 14 = 7 + 7"),
    ],
    exit=[
        dict(wide=True, prompt="Circle the pairs. Is 15 odd or even?", svg=pairs(15, per_row=8), work=pairs_work(15),
             a="7 pairs. 1 left over. 15 is odd."),
        dict(wide=True, prompt="18 is even. Write it as a doubles fact.", work=dbl(18), a="18 = 9 + 9"),
    ],
)

# ---------- Custom guide (Guide D format), keyed to problem types ----------
L["guide_src"] = "Awsaj custom guide (Guide D format) · 2.OA.C.3"
L["guide_url"] = ""
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>Make pairs: if every object has a partner the number is even, and if 1 is left over it is odd. An even number shares into 2 equal groups, so it is a double: “___ is even. ___ = ___ + ___.”</p>
<div class="dnm"><b>Do not miss:</b> even means 2 equal groups with nothing left over (8 = 4 + 4). 13 = 6 + 7 is not a double, so it does not make 13 even.</div>
<h4>Key model</h4><p>Counters ringed in pairs, then cubes in 2 rows (flat end = even), then 2 equal groups and the doubles fact.</p>
<h4>Avoid</h4><p>Teaching the last-digit rule before students have paired real objects. Numbers past 20 (CCSS 2.OA.C.3 is up to 20). Odd + even rules are a later lesson.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>Students do one side: ★ Try this or ★★ Challenge. 4 minutes. Rotate: number, add, shapes, length.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Count in 2s: 2, 4, 6, 8.</li><li>A double: 5 + 5 = 10.</li><li>Equal groups: are 3 and 3 the same?</li></ul>
<div class="dnm"><b>Gate:</b> if a student cannot count in 2s or see that two groups are equal, start with sharing: deal 6 or 8 cubes into 2 cups, “one for you, one for me”, and check the cups match (EE.2.OA.3).</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>pair</b> = 2 together</li><li><b>even</b> = every one has a partner</li><li><b>odd</b> = 1 is left over</li></ul>
<h4>Teacher words</h4><ul><li>“Make pairs. Is any one left over?”</li><li>“Is the end flat?”</li><li>“Can you share it into 2 equal groups? Write the doubles fact.”</li></ul>
<h4>Routine</h4><p>Build it, pair it, say it, write it. Rehearse the stem: choral, partner, on your own.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Ring counters in pairs: 9 is 4 pairs and 1 left over, so odd.</li><li>Build 12 cubes in 2 rows: the end is flat, so 12 is even. Each row is 6: 12 = 6 + 6, a doubles fact.</li><li>Build 11 the same way: one cube sticks out with no partner, so 11 is odd.</li></ol>
<h4>Watch for</h4><ul><li><b>Counts the pairs as the answer</b> (“9 is 4”): “4 pairs. Now, is any one left over?”</li><li><b>Thinks odd means strange or wrong:</b> say “odd means 1 has no partner”.</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A makes pairs or shares, partner B says the stem; swap.</p>
<h4>Watch for</h4><ul><li><b>Circles groups of 3 or loops one object twice:</b> touch 2, ring, move on.</li><li><b>Unequal groups when sharing</b> (6 and 8): deal one at a time, one for you, one for me.</li></ul>
<h4>If stuck</h4><p>Use real cubes and a smaller number (6 or 7), then come back.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep cubes and counters on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: make pairs to decide odd or even, and the doubles fact. Leave the ★★★ Saad and riddle problems until pairing is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>15 objects: 7 pairs, 1 left over, odd. Shows: pairing to decide odd or even.</li><li>18 = 9 + 9. Shows: an even number as a sum of two equal addends.</li></ul>
<h4>Show call</h4><p>Show 17 = 8 + 9: “Is this a doubles fact? Is 17 even?” (no: 8 and 9 are not equal, 1 is left over).</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (one side) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“___ is even. Every one has a partner.” “___ is odd. 1 is left over.” “___ = ___ + ___.”</p><h4>Support</h4><p>Keep cubes, counters and 2 paper cups (for sharing) on the tables.</p>""",
}
L["warm_guide"] = _gd(point="Warm-up is review, not new learning. Students choose one side.", tier2="Read the ★ questions aloud. Use a 100 square for 1 more and 10 more. Have base ten and a pyramid shape on the table.")
for p, g in zip(L["prereq"], [
    _gd(point="Count on in 2s from 2.", say="“2, 4, 6… what comes next?”",
        ell="Point to each number as the class says it. Frame: “After 6 comes ___.”",
        tier2="Say the numbers quietly and the 2s loudly: 1, <b>2</b>, 3, <b>4</b>. Or tap a number track.",
        watch="Counting in 1s (writing 7). Response: “Each step is 2. 6 and 2 more is…?”",
        stuck="Gate: if counting in 2s is not secure, pair cubes and count the pairs in 2s before the lesson."),
    _gd(point="Know a double: 5 + 5.", say="“5 and 5 more. How many?”",
        ell="Show two open hands: “5 and 5.” Frame: “5 and 5 is ___.”",
        tier2="Show 5 fingers on each hand.",
        watch="Writing 9 or 11 (counting on wrong). Response: “Count all my fingers with me.”",
        stuck="Doubles are the doubles facts of today's lesson. If not secure, model with cubes."),
    _gd(point="See if 2 groups are equal.", say="“Count each group. Are they the same?”",
        ell="Teach “equal” = the same. Students point to each group and say the number.",
        tier2="EE.2.OA.3: match the counters one to one with a finger across the two boxes.",
        watch="Answering from the box size, not the counters. Response: “Count the counters in each box.”"),
]): p["guide"] = g
L["learn_guide"] = _gd(point="Make pairs. No one left over: even. 1 left over: odd.",
                       ell="Pre-teach 3 words only: pair, even, odd. Say each word, students repeat, point to the picture. Gesture: two fingers together for “pair”.",
                       student="“6 is even. Every one has a partner. 7 is odd. 1 is left over.” Rehearse: choral, partner, on your own.",
                       tier2="Model before procedure: students pair real counters before they look at a picture. EE.2.OA.3: deal even numbers of objects into 2 equal groups, one for you, one for me.")
for p, g in zip(L["ido"], [
    _gd(point="Ring objects 2 at a time. Is any one left over?", say="“A pair is 2 together. How many pairs? Is any one left over?”",
        student="“There are 4 pairs and 1 left over. 9 is odd.”",
        ell="Point and say “partner” as you ring each pair; students echo.",
        tier2="EE.2.OA.3: students pair 9 real counters on the table, sliding each pair to one side.",
        watch="Giving 4 (the number of pairs) as the answer. Response: “4 pairs. Now look: is 9 odd or even?”"),
    _gd(point="Cubes in 2 rows: a flat end is even, one cube sticking out is odd. The 2 rows are 2 equal groups: a doubles fact.",
        say="“Look at the end. Is it flat? How many in this row? And this one? 12 = 6 + 6.”",
        student="“12 is even. The end is flat. 12 = 6 + 6. 11 is odd. 1 cube has no partner.”",
        ell="Gesture “flat” with a flat hand at the end of the rows. Frame: “The end is flat, so ___ is even.”",
        tier2="EE.2.OA.3: students deal real cubes into 2 rows, one for you, one for me, then run a finger along the end.",
        watch="Writing 12 = 5 + 7 (parts not equal): “Are the rows the same length?” Counting all the cubes again instead of looking at the end."),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="Circle 2 at a time, then check for one left over.", say="“Touch 2, circle, move on. How many pairs? Any left over?”",
        student="“There are 5 pairs and 1 left over. 11 is odd.”",
        ell="Partners say the stem together, then one alone.",
        tier2="Put a cube on each star, then pair the cubes before circling.",
        watch="Circling 3 together or looping one star twice. Response: “Touch 2, circle, move on.”"),
    _gd(point="Counting in 2s from 0 gives the even numbers. They end in 0, 2, 4, 6 or 8.", say="“Look at the last digit. What do you notice?”",
        ell="Pre-teach “last digit” by pointing to the ones digit. Frame: “Even numbers end in ___.”",
        tier2="Whisper the odd numbers, say the even numbers loudly, tapping each box.",
        watch="Writing 11 after 10 (counting in 1s). Response: “Each step is 2. 10 and 2 more is 12.”",
        reveals="Whether the student sees the 0, 2, 4, 6, 8 pattern."),
    _gd(point="Share an even number into 2 equal groups and write the double.", say="“One for you, one for me. Is anything left over?”",
        student="“There are 7 in each group. 14 = 7 + 7. 14 is even.”",
        ell="Chant “one for you, one for me” while dealing. Frame: “___ in each group.”",
        tier2="EE.2.OA.3: deal 14 real counters first, then draw them.",
        watch="Unequal groups (6 and 8). Response: “Count each group. Are they the same?”",
        stuck="Drop to 8 counters, then come back to 14."),
    _gd(point="Use the 2 rows: flat end means even. One row is half.", say="“Is the end flat? How many in one row?”",
        student="“16 is even. 16 = 8 + 8.”",
        ell="Students answer “How do you know?” with the stem: “The end is flat. Every cube has a partner.”",
        tier2="Build 16 with real cubes in 2 rows; cover one row and count the other.",
        watch="Writing 16 = 10 + 6. Response: “Are 10 and 6 equal? Find two numbers that are the same.”",
        stuck="Forced choice: “Is 16 = 8 + 8 or 9 + 7 a doubles fact?”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="Pair objects, then decide odd or even.",
        steps="1. Circle 2 apples. 2. Keep circling 2 at a time. 3. Is one left over? 4. Write odd or even.",
        tell="“Touch 2, circle, move on. Look for one with no partner.”",
        ell="Frame: “There are ___ pairs and ___ left over. 7 is ___.”",
        tier2="Put a cube on each apple, then pair the cubes.",
        watch="Writing 3 (the pairs) as the answer. Response: “3 pairs. Is 7 odd or even?”"),
    _gd(point="Flat end: even. One row gives the doubles fact.",
        steps="1. Look at the end of the rows. 2. Flat? It is even. 3. Count one row. 4. Write 8 = ___ + ___.",
        tell="“Both numbers in the doubles fact are the same.”",
        ell="Gesture “flat” with a flat hand. Frame: “8 is even. 8 = ___ + ___.”",
        tier2="Build it with real cubes.",
        watch="8 = 5 + 3 (parts not equal). Response: “Are 5 and 3 the same? Count one row.”"),
    _gd(point="Odd or even for numbers to 10.",
        steps="1. Make the number with cubes or dots. 2. Make pairs. 3. One left over? Circle odd. None? Circle even.",
        tell="“Make pairs for each number. Check for one left over.”",
        ell="Students say each answer aloud: “4 is even.” “9 is odd.”",
        tier2="Build each number with cubes in pairs.",
        watch="Calling 9 even because it is “big”. Response: “Big or small does not matter. Make pairs.”"),
    _gd(point="★★ Even number as a sum of two equal addends.",
        steps="1. Share the number into 2 equal groups. 2. Count one group. 3. Write it twice: “___ + ___”.",
        tell="“The two numbers must be the same. Check: add them back.”",
        ell="Frame: “6 is 3 and 3.” Say each fact before writing.",
        tier2="Halve with cubes in 2 cups, one for you, one for me.",
        watch="Writing 20 = 15 + 5 (not equal parts). Response: “Are 15 and 5 the same? Share it into 2 cups.”",
        reveals="Whether the student links even and doubles. Tier 2: halve with cubes in 2 cups."),
    _gd(point="★★ Spot even numbers by the last digit or by pairing.",
        steps="1. Look at the last digit. 2. Is it 0, 2, 4, 6 or 8? 3. Circle it.",
        tell="“Look at the last digit. Even numbers end in 0, 2, 4, 6 or 8.”",
        ell="Students say “even” or “odd” for each number before circling.",
        tier2="Check each with cubes, or on the 2s track from the We Do.",
        watch="Choosing 15 or 17 because they are near 14 or 16. Response: “What is the last digit? Is it on the even list?”",
        reveals="Whether the last-digit pattern is secure."),
    _gd(point="★★ Word problem: 2 equal lines is sharing into 2 equal groups.", say="“Draw the children one at a time, one in each line.”",
        steps="1. Draw one dot in Line 1, one in Line 2. 2. Keep going to 10 dots. 3. Count one line. 4. Write 10 = ___ + ___.",
        tell="“The 2 lines must be equal. Draw one in each line at a time.”",
        ell="Pre-teach “line” (children standing one behind another). Frame: “There are ___ in each line.”",
        tier2="EE.2.OA.3: draw dots in the 2 lines one at a time.",
        watch="Writing 10 = 2 + 8. Response: “Is each line the same? Count them.”"),
    _gd(point="★★★ Two parts are not enough: they must be equal.", student="“Saad is wrong. 6 and 7 are not equal. 13 is odd.”",
        steps="1. Look at Saad's fact: 6 + 7. 2. Are the parts equal? 3. Make pairs with 13. 4. One left over? Then odd.",
        tell="“Even means 2 equal groups. Check if 6 and 7 are the same.”",
        ell="Pre-teach “correct” = right. Frame: “Saad is not correct because ___.”",
        tier2="Build 13 cubes in 2 rows. Point to the one that sticks out.",
        watch="Agreeing with Saad because 13 = 6 + 7 is true. Response: “It adds up, but are the groups equal?”",
        reveals="Whether the student knows even means 2 EQUAL groups. Skip if overloaded."),
    _gd(point="★★★ Reason with clues: even, between 11 and 15, not 12.",
        steps="1. Write 12, 13, 14. 2. Cross out the odd ones. 3. Cross out 12. 4. Write the doubles fact.",
        tell="“Use one clue at a time. Cross out as you go.”",
        ell="Pre-teach “between” with two hands and a gap. Read each clue aloud together.",
        tier2="List 11 to 15 and cross out the odd ones, then 12.",
        watch="Answering 13 (between, but odd). Response: “Check clue 1. Is 13 even?”",
        reveals="Applying odd and even to a riddle. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="Circle pairs in 15 objects: 7 pairs, 1 left over, odd.",
        ell="Students use the stem: “There are ___ pairs and ___ left over.”",
        tier2="Allow cubes to place on the objects.",
        watch="Writing 7 as the answer. Response: “7 pairs. Is 15 odd or even?”",
        reveals="Pairing to decide odd or even. Students who answer 7 counted pairs only."),
    _gd(point="Write 18 as a doubles fact: 18 = 9 + 9.",
        ell="Read the prompt aloud. Point to the two boxes: “the same number”.",
        tier2="Allow 18 cubes and 2 cups to share.",
        watch="Writing 10 + 8. Response: “Are the two numbers the same?”",
        reveals="An even number as a sum of two equal addends. Students who write 10 + 8 need more sharing with cubes."),
]): p["guide"] = g

# ---------- Upgrade (year build yb07, 24 Nov rules): 4 spaced warm-up boxes, student lines, intro on every note ----------
from defs._yb07 import w4 as _w4, big as _big, add_intros as _add_intros, warm_guide as _warm_guide, upgrade_notes as _upgrade_notes
L["warm4"], L["warm"] = _w4([
    dict(q=_big("3 × 5 = {B}"), a="15", slide="3 × 5 = ___", strand="Times tables", when="last week", calc=True),
    dict(q=_big("60 + {B} = 100"), a="40", slide="60 + ___ = 100", strand="Bonds to 100", when="last month"),
    dict(q=f'A quadrilateral has {SBOX} vertices.', a="4", slide="A quadrilateral has ___ vertices.", strand="Shapes", when="last term"),
    dict(q=_big("47 + 38 = {B}"), a="85", slide="47 + 38 = ___", strand="Add", when="last term", calc=True),
])
L["warm_domains"] = ["Times tables", "Bonds to 100", "Shapes", "Add"]
L["guide"]["Warm-up"] = """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: times tables, bonds to 100, shapes, add.</p>"""
L["guide"]["Sheet"] = L["guide"]["Sheet"].replace("warm-up (one side)", "warm-up (4 boxes)")
L["warm_guide"] = _warm_guide("Read every box aloud. Help: count in 3s 5 times; count on in 10s from 60; touch each corner as you count; add tens, then ones.")
L["student_intro"] = "In this lesson we will find out if a number is odd or even, and write an even number as a double."
_add_intros(L, {
    "prereq": ["In this problem we count in 2s.", "In this problem we add a double: 5 + 5.", "In this problem we check if 2 groups are equal."],
    "ido": ["In this problem we make pairs with 9 counters.", "In this problem we put 12 cubes in pairs and write a double."],
    "wedo": ["In this problem we circle pairs in 11.", "In this problem we count in 2s and find the even numbers.",
             "In this problem we share 14 into 2 equal groups.", "In this problem we decide if 16 is odd or even."],
    "youdo": ["In this problem we circle pairs in 7.", "In this problem we look at 8 cubes and write a double.", "In this problem we circle odd or even for 3 numbers.",
              "In this problem we complete doubles facts.", "In this problem we find the even numbers.", "In this problem 10 children make 2 equal lines.",
              "In this problem we check if Saad is correct about 13.", "In this problem we solve a number riddle."],
    "exit": ["In this problem we circle pairs in 15.", "In this problem we write 18 as a double."],
}, learn="In this part we learn 3 words: pair, even and odd.")
_upgrade_notes(L)


# ---- 27 Nov (G2 gaps, half B): Visual / concrete support card on every problem; tools on every problem;
# teacher wording and pre-loaded tools for each of the 4 warm-up boxes (defs/_g2b.py)
from defs._g2b import S, sup, W, warm, NL, EQ, ARR, BUN, TF, HUND, CNT, CUBES, PW, COL, SH2


def _pairs(n):
    p, r = divmod(n, 2)
    odd = r == 1
    return S([f"Count out {n} cubes.", f"Snap them into pairs: {p} pairs" + (", 1 left over." if odd else ", none left over."),
              "1 left over: odd. None left: even."],
             [f"Draw {n} dots in 2 rows.", "Every dot has a partner: even." if not odd else "1 dot has no partner: odd."],
             f"“{n} is {'odd' if odd else 'even'}.”", [CNT(n, 2), CUBES([p + r, p])])


def _dbl(n):
    h = n // 2
    return S([f"Share {n} cubes into 2 equal towers: {h} and {h}.", "The towers match: even."], [f"Draw 2 equal bars of {h}. Together they make {n}."],
             f"“{n} is {h} + {h}: a doubles fact.”", [CUBES([h, h]), PW(n, [h, h])])


sup(L, {
    "prereq": [
        S(["Jump a counter on a number line in 2s: 2, 4, 6, 8."], ["Draw jumps of 2. Write each number."], "“2 more each time.”",
          [NL(0, 10, jumps=[[0, 2, "+2"], [2, 4, "+2"], [4, 6, "+2"], [6, 8, "+2"]]), CNT(8, 2)]),
        S(["Show 5 fingers and 5 more.", "Count all: 10."], ["Draw 2 ten frame rows of 5. Count: 10."], "“5 and 5 is 10.”", [TF(5, 5)]),
        S(["Build 2 towers of 3 cubes.", "Stand them side by side: the same height."], ["Draw 2 groups of 3 dots. Match them in pairs."],
          "“Equal groups match one to one.”", [CUBES([3, 3]), CNT(6, 2)]),
    ],
    "ido": [_pairs(9),
            S(["Put 12 cubes in pairs: 6 pairs, none left. Even.", "Make 2 towers of 6: 6 + 6 = 12.", "Try 11: 1 cube has no partner."],
              ["Draw 12 dots in 2 rows of 6. Flat end: even."], "“Every cube has a partner: even.”", [CUBES([6, 6]), CNT(12, 2)])],
    "wedo": [_pairs(11),
             S(["Jump on a number line in 2s from 0 to 20.", "Say the numbers you land on: the even numbers."], ["Shade every 2nd square on a 1 to 20 square.", "Look at the last digits: 0, 2, 4, 6, 8."],
               "“Even numbers end in 0, 2, 4, 6 or 8.”", [HUND(window=[1, 20], multiples=2), NL(0, 20, 2)]),
             _dbl(14), _dbl(16)],
    "youdo": [_pairs(7), _dbl(8),
              S(["Build 4, 9 and 6 with cubes in pairs.", "4: no spare. 9: 1 spare. 6: no spare."], ["Draw each number as dots in 2 rows."],
                "“1 left over: odd. None: even.”", [CNT(9, 2), CUBES([2, 2])]),
              S(["Share each number into 2 equal towers: 4 is 2 and 2, 6 is 3 and 3, 20 is 10 and 10."], ["Draw 2 equal bars for each number."],
                "“Even numbers split into 2 equal parts.”", [CUBES([3, 3]), PW(20, [10, 10])]),
              S(["Write each number on a card. Build the ones with cubes in pairs.", "No spare: even. Circle it."], ["Shade the even numbers on a 1 to 20 square: every 2nd one."],
                "“Even: every cube has a partner.”", [HUND([3, 8, 12, 14, 15, 17, 19, 20], window=[1, 20]), CNT(15, 2)]),
              S(["Line up 10 children (or cubes) in 2 equal lines.", "Count one line: 5."], ["Draw 10 dots in 2 rows of 5."], "“10 is 5 + 5.”", [CUBES([5, 5]), EQ(2, 5)]),
              S(["Try to make 2 equal towers from 13 cubes: 6 and 7.", "They are not equal. 6 pairs and 1 left over: odd."], ["Draw 13 dots in 2 rows. 1 dot has no partner."],
                "“13 has 1 left over, so it is odd.”", [CUBES([7, 6]), CNT(13, 2)]),
              S(["Lay number cards 11 to 15 in a row.", "Turn over the odd ones and 12. 14 is left."], ["Draw 11 to 15 on a number line. Cross out 11, 12, 13, 15."],
                "“Even, between 11 and 15, not 12: 14.”", [NL(10, 16, marks=[14]), CUBES([7, 7])])],
    "exit": [_pairs(15), _dbl(18)],
})

warm(L, [
    W("In this box we find 3 × 5.", ["3 groups of 5.", "Count in 5s: 5, 10, 15.", "Write 15."],
      "3 × 5 is 3 equal groups of 5.", "Frame: “3 groups of 5 is ___.”", "Hold up 3 hands. Count the fingers in 5s.",
      "Writing 8 (3 + 5). Response: “× means groups. Count in 5s.”", [EQ(3, 5), ARR(3, 5)],
      S(["Make 3 groups of 5 counters.", "Count in 5s: 5, 10, 15."], ["Draw 3 rows of 5 dots."], "“3 fives is 15.”", [ARR(3, 5)])),
    W("In this box we find the bond to 100.", ["60 is 6 tens.", "10 tens make 100.", "6 tens and 4 tens: 40."],
      "Bonds to 10 help: 6 + 4 = 10, so 60 + 40 = 100.", "Frame: “60 and ___ make 100.”", "Use 10 rods. Hide 6.",
      "Writing 50 or 4. Response: “6 and 4 make 10, so 60 and 40 make 100.”", [PW(100, [60, "?"], answer=40)],
      S(["Lay 10 rods. Cover 6 of them.", "Count the rods you can see: 40."], ["Draw a bar of 100. Mark 60. The rest is 40."],
        "“6 tens and 4 tens make 10 tens.”", [PW(100, [60, "?"], answer=40), BUN(100)])),
    W("In this box we count the vertices of a quadrilateral.", ["A vertex is a corner.", "Touch each corner once.", "Count: 4."],
      "A quadrilateral has 4 sides and 4 vertices.", "Frame: “A quadrilateral has ___ vertices.”", "Give a square card. Put a counter on each corner.",
      "Counting the sides and corners together (8). Response: “Only the corners.”", [SH2(["square", "rectangle"], ["vertices"])],
      S(["Put a counter on each corner of a rectangle card.", "Count the counters: 4."], ["Draw a 4-sided shape. Dot each corner. Count: 4."],
        "“Corners are vertices.”", [SH2(["square", "rectangle"], ["vertices"])])),
    W("In this box we add 47 and 38.", ["Ones: 7 + 8 = 15.", "Exchange 10 ones for 1 ten. Write 5.", "Tens: 4 + 3 + 1 = 8. Write 85."],
      "15 ones is 1 ten and 5 ones, so the tens get 1 more.", "Frame: “15 ones is 1 ten and 5 ones.”", "Build both numbers with base 10.",
      "Writing 715 or 75. Response: “15 ones: exchange 10 for 1 ten.”", [COL("+", 47, 38)],
      S(["Build 47 and 38 with rods and cubes.", "Put the ones together: 15. Swap 10 for 1 rod.", "Count: 8 tens and 5 ones."],
        ["Draw sticks and dots. Circle 10 dots: 1 new ten. 85."], "“10 ones make 1 ten.”", [BUN(85), COL("+", 47, 38)])),
])

# ---------- best tools (best-tools wave G2; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# Cubes in pairs first (one left over is odd), then sharing into 2, then the 100 square pattern.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "equalgroups", "groups": 3, "each": 5, "total": "?", "answer": 15}, {"k": "array", "rows": 3, "cols": 5, "showTotal": True}, {"k": "numberline", "from": 0, "to": 15, "step": 5, "labels": "all", "jumps": [[0, 5, "+5"], [5, 10, "+5"], [10, 15, "+5"]]}],
        [{"k": "barmodel", "mode": "partwhole", "whole": 100, "parts": [60, "?"], "answer": 40}, {"k": "bundles", "tens": 10, "ones": 0}, {"k": "partwhole", "whole": 100, "parts": [60, "?"], "answer": 40}],
        [{"k": "shapes2d", "shapes": ["square", "rectangle"], "show": ["vertices"]}, {"k": "geoboard", "size": 5, "shapes": [[[0, 0], [3, 0], [3, 3], [0, 3]], [[0, 0], [4, 0], [4, 2], [0, 2]]], "show": ["sides"]}, {"k": "dots"}],
        [{"k": "column", "op": "+", "a": 47, "b": 38}, {"k": "bundles", "tens": 8, "ones": 5}, {"k": "base10", "a": 47, "b": 38, "op": "+"}],
    ],
    "prereq": [
        [{"k": "cube", "towers": [4, 4]}, {"k": "sharemat", "total": 8, "groups": 2, "mode": "share", "pairs": True}, {"k": "counters", "n": 8, "rows": 2}],
        [{"k": "tenframe", "count": 5, "count2": 5, "frames": 2}, {"k": "partwhole", "whole": "?", "parts": [5, 5], "answer": 10}],
        [{"k": "cubes", "towers": [3, 3]}, {"k": "sharemat", "total": 6, "groups": 2, "mode": "share", "pairs": True}, {"k": "counters", "n": 6, "rows": 2}],
    ],
    "ido": [
        [{"k": "cubes", "towers": [5, 4]}, {"k": "sharemat", "total": 9, "groups": 2, "mode": "share", "pairs": True}, {"k": "counters", "n": 9, "rows": 2}],
        [{"k": "cubes", "towers": [6, 6]}, {"k": "sharemat", "total": 12, "groups": 2, "mode": "share", "pairs": True}, {"k": "counters", "n": 12, "rows": 2}],
    ],
    "wedo": [
        [{"k": "cubes", "towers": [6, 5]}, {"k": "sharemat", "total": 11, "groups": 2, "mode": "share", "pairs": True}, {"k": "counters", "n": 11, "rows": 2}],
        [{"k": "hundred", "window": [1, 20], "multiples": 2}, {"k": "numberline", "from": 0, "to": 20, "step": 2, "labels": "all"}],
        [{"k": "cubes", "towers": [7, 7]}, {"k": "barmodel", "mode": "partwhole", "whole": 14, "parts": [7, 7]}],
        [{"k": "cubes", "towers": [8, 8]}, {"k": "barmodel", "mode": "partwhole", "whole": 16, "parts": [8, 8]}],
    ],
    "youdo": [
        [{"k": "cubes", "towers": [4, 3]}, {"k": "sharemat", "total": 7, "groups": 2, "mode": "share", "pairs": True}, {"k": "counters", "n": 7, "rows": 2}],
        [{"k": "cubes", "towers": [4, 4]}, {"k": "barmodel", "mode": "partwhole", "whole": 8, "parts": [4, 4]}],
        [{"k": "cubes", "towers": [2, 2]}, {"k": "sharemat", "total": 9, "groups": 2, "mode": "share", "pairs": True}, {"k": "counters", "n": 9, "rows": 2}],
        [{"k": "cubes", "towers": [3, 3]}, {"k": "barmodel", "mode": "partwhole", "whole": 20, "parts": [10, 10]}],
        [{"k": "cube", "towers": [8, 7]}, {"k": "sharemat", "total": 15, "groups": 2, "mode": "share", "pairs": True}, {"k": "counters", "n": 15, "rows": 2}],
        [{"k": "cubes", "towers": [5, 5]}, {"k": "sharemat", "total": 10, "groups": 2, "mode": "share", "answer": 5}, {"k": "numberline", "from": 0, "to": 10, "step": 5, "labels": "all", "jumps": [[0, 5, "+5"], [5, 10, "+5"]]}],
        [{"k": "cubes", "towers": [7, 6]}, {"k": "sharemat", "total": 13, "groups": 2, "mode": "share", "pairs": True}, {"k": "counters", "n": 13, "rows": 2}],
        [{"k": "cubes", "towers": [7, 7]}, {"k": "hundred", "shade": [14]}, {"k": "numberline", "from": 10, "to": 16, "step": 1, "labels": "all", "marks": [14]}],
    ],
    "exit": [
        [{"k": "cubes", "towers": [8, 7]}, {"k": "sharemat", "total": 15, "groups": 2, "mode": "share", "pairs": True}, {"k": "counters", "n": 15, "rows": 2}],
        [{"k": "cubes", "towers": [9, 9]}, {"k": "barmodel", "mode": "partwhole", "whole": 18, "parts": [9, 9]}],
    ],
})
# the Visual / concrete support card's own tools: (concrete_tool, visual_tool) per problem
set_support_tools(L, {
    "warm": [
        ({"k": "equalgroups", "groups": 3, "each": 5, "total": "?", "answer": 15}, {"k": "array", "rows": 3, "cols": 5, "showTotal": True}),
        ([{"k": "base10", "a": 100, "op": "show"}, {"k": "pvchart", "digits": 100}], {"k": "barmodel", "mode": "partwhole", "whole": 100, "parts": [60, "?"], "answer": 40}),
        ({"k": "shapes2d", "shapes": ["square", "rectangle"], "show": ["vertices"]}, [{"k": "geoboard", "size": 5, "shapes": [[[0, 0], [3, 0], [3, 3], [0, 3]], [[0, 0], [4, 0], [4, 2], [0, 2]]], "show": ["sides"]}, {"k": "shapes2d", "shapes": ["square", "rectangle"], "show": ["vertices"]}]),
        ([{"k": "base10", "a": 47, "b": 38, "op": "+"}, {"k": "pvchart", "digits": 47}], {"k": "bundles", "tens": 8, "ones": 5}),
    ],
    "prereq": [
        ({"k": "counters", "n": 8, "rows": 2}, {"k": "numberline", "from": 0, "to": 10, "step": 1, "labels": "all", "jumps": [[0, 2, "+2"], [2, 4, "+2"], [4, 6, "+2"], [6, 8, "+2"]]}),
        ({"k": "tenframe", "count": 5, "count2": 5, "frames": 2}, {"k": "tenframe", "count": 5, "count2": 5, "frames": 2}),
        ({"k": "cubes", "towers": [3, 3]}, {"k": "counters", "n": 6, "rows": 2}),
    ],
    "ido": [
        ({"k": "cubes", "towers": [5, 4]}, {"k": "counters", "n": 9, "rows": 2}),
        ({"k": "cubes", "towers": [6, 6]}, {"k": "counters", "n": 12, "rows": 2}),
    ],
    "wedo": [
        ({"k": "cubes", "towers": [6, 5]}, {"k": "counters", "n": 11, "rows": 2}),
        ({"k": "numberline", "from": 0, "to": 20, "step": 2, "labels": "all"}, {"k": "hundred", "window": [1, 20], "multiples": 2}),
        ({"k": "cubes", "towers": [7, 7]}, {"k": "barmodel", "mode": "partwhole", "whole": 14, "parts": [7, 7]}),
        ({"k": "cubes", "towers": [8, 8]}, {"k": "barmodel", "mode": "partwhole", "whole": 16, "parts": [8, 8]}),
    ],
    "youdo": [
        ({"k": "cubes", "towers": [4, 3]}, {"k": "counters", "n": 7, "rows": 2}),
        ({"k": "cubes", "towers": [4, 4]}, {"k": "barmodel", "mode": "partwhole", "whole": 8, "parts": [4, 4]}),
        ({"k": "cubes", "towers": [2, 2]}, {"k": "counters", "n": 9, "rows": 2}),
        ({"k": "cubes", "towers": [3, 3]}, {"k": "barmodel", "mode": "partwhole", "whole": 20, "parts": [10, 10]}),
        ({"k": "cube", "towers": [8, 7]}, {"k": "hundred", "shade": [3, 8, 12, 14, 15, 17, 19, 20], "window": [1, 20]}),
        ({"k": "cubes", "towers": [5, 5]}, {"k": "equalgroups", "groups": 2, "each": 5, "total": "?", "answer": 10}),
        ({"k": "cubes", "towers": [7, 6]}, {"k": "counters", "n": 13, "rows": 2}),
        ({"k": "cubes", "towers": [7, 7]}, {"k": "numberline", "from": 10, "to": 16, "step": 1, "labels": "all", "marks": [14]}),
    ],
    "exit": [
        ({"k": "cubes", "towers": [8, 7]}, {"k": "counters", "n": 15, "rows": 2}),
        ({"k": "cubes", "towers": [9, 9]}, {"k": "barmodel", "mode": "partwhole", "whole": 18, "parts": [9, 9]}),
    ],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 3 × 5 with your number cards.', choices=[14, 15, 16], answer=15, correct_when='Shows 15 (the number cards): 15', tool={'k': 'equalgroups', 'groups': 3, 'each': 5, 'total': '?', 'answer': 15}),
        dict(mode='hold_up', card='number', prompt='Show the missing number with your number cards.', choices=[30, 40, 50], answer=40, correct_when='Shows 40 (the number cards): 40', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': 100, 'parts': [60, '?'], 'answer': 40}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'shapes2d', 'shapes': ['square', 'rectangle'], 'show': ['vertices']}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 47 + 38 with your number cards.', choices=[84, 85, 86], answer=85, correct_when='Shows 85 (the number cards): 85', tool={'k': 'bundles', 'tens': 8, 'ones': 5}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8', tool={'k': 'cube', 'towers': [4, 4]}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 5 + 5 on your fingers or a card.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 (fingers or the 10 card): 10', tool={'k': 'tenframe', 'count': 5, 'count2': 5, 'frames': 2}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: are the 2 groups equal?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes: Yes (3 and 3)', tool={'k': 'cubes', 'towers': [3, 3]}),
    ],
    "ido": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 pairs (fingers or the 4 card): 4 pairs. 1 left over. 9 is odd.', tool={'k': 'cubes', 'towers': [5, 4]}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[11, 12, 13], answer=12, correct_when='Shows 12 is even (the number cards): 12 is even (flat end). 12 = 6 + 6. (11 is odd: 1 cube has no partner.)', tool={'k': 'cubes', 'towers': [6, 6]}),
    ],
    "wedo": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 pairs (fingers or the 5 card): 5 pairs. 1 left over. 11 is odd.', tool={'k': 'cubes', 'towers': [6, 5]}),
        dict(mode='say', prompt='Tell me your answer.', frame='6, 10, 14, 16, ___.', correct_when='Says it (or points while the adult says it): 6, 10, 14, 16, 20. They end in 0, 2, 4, 6, 8.', tool={'k': 'hundred', 'window': [1, 20], 'multiples': 2}),
        dict(mode='say', prompt='Tell me your answer.', frame='There are 7 in each group. 14 = 7 + 7. ___ is even.', correct_when='Says it (or points while the adult says it): 7 in each group. 14 = 7 + 7', tool={'k': 'cubes', 'towers': [7, 7]}),
        dict(mode='say', prompt='Tell me your answer and how you know.', frame='16 is even. 16 = 8 + ___.', correct_when='Says it (or points while the adult says it): Even: flat end, every cube has a partner. 16 = 8 + 8', tool={'k': 'cubes', 'towers': [8, 8]}),
    ],
    "youdo": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 pairs (fingers or the 3 card): 3 pairs. 1 left over. 7 is odd.', tool={'k': 'cubes', 'towers': [4, 3]}),
        dict(mode='say', prompt='Tell me your answer.', frame='It is ___.', correct_when='Says it (or points while the adult says it): Even. 8 = 4 + 4', tool={'k': 'cubes', 'towers': [4, 4]}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ and ... and ....', 'choices': [3, 4, 5], 'answer': 4, 'card': 'fingers'}, {'prompt': '4 and ___ and ....', 'choices': [8, 9, 10], 'answer': 9, 'card': 'fingers'}, {'prompt': '4 and 9 and ___.', 'choices': [5, 6, 7], 'answer': 6, 'card': 'fingers'}], correct_when='Says them (or holds up the number cards): 4 even · 9 odd · 6 even', tool={'k': 'cubes', 'towers': [2, 2]}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4 = 2 + 2 · 6 = 3 + 3 · 20 = 10 + 10', tool={'k': 'cubes', 'towers': [3, 3]}),
        dict(mode='hold_up', card='number', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'They are ___.', 'choices': [11, 12, 13], 'answer': 12, 'card': 'number'}, {'prompt': 'Show the 2nd missing number.', 'choices': [19, 20, 21], 'answer': 20, 'card': 'number'}, {'prompt': 'Show the 3rd missing number.', 'choices': [7, 8, 9], 'answer': 8, 'card': 'fingers'}, {'prompt': 'Show the 4th missing number.', 'choices': [13, 14, 15], 'answer': 14, 'card': 'number'}], correct_when='Says them (or points to them): 12, 20, 8, 14', tool={'k': 'cube', 'towers': [8, 7]}),
        dict(mode='say', prompt='Tell me your answer.', frame='___ in each line.', correct_when='Says it (or points while the adult says it): 5 in each line. 10 = 5 + 5', tool={'k': 'cubes', 'towers': [5, 5]}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Saad correct?', choices=['yes', 'no'], answer='no', correct_when='Shows no: No. 6 and 7 are not equal. 13 is odd: 6 pairs and 1 left over.', tool={'k': 'cubes', 'towers': [7, 6]}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[13, 14, 15], answer=14, correct_when='Points to or taps 14: 14. 14 = 7 + 7', tool={'k': 'cubes', 'towers': [7, 7]}),
    ],
    "exit": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 pairs (fingers or the 7 card): 7 pairs. 1 left over. 15 is odd.', tool={'k': 'cubes', 'towers': [8, 7]}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[17, 18, 19], answer=18, correct_when='Shows 18 (the number cards): 18 = 9 + 9', tool={'k': 'cubes', 'towers': [9, 9]}),
    ],
})
