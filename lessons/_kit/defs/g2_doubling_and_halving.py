"""G2 · Doubling and halving.
Sources: WRM Y2 Spring Block 2 Step 11 teaching slides, worksheet, TA pre-teach and TA worksheet, true or false,
and its Guide D teaching guide (Curriculum Hub; filed under the site's G1 resources, taught in Grade 2).
Pictures are redrawn for SPED/ELL: ten frames with the first amount in red and the same amount again in yellow
(double), counters dealt into 2 equal boxes (half), and tens rods for double 40."""
import svg
from lessons import BOX, SBOX, lines, yes_no, choices, _gd

_F = 'font-family="Andika, sans-serif"'
RED, YEL, BLUE, TEAL = "#e04a3a", "#f2c300", "#2f86d6", "#1f8a8a"


def tframes(red, yellow=0, cell=32, gap=10, side=False):
    """ten frames (5 x 2): `red` counters, then `yellow` more. Enough frames for the total, stacked
    (or side by side with side=True)."""
    total = red + yellow
    nf = max(1, (total + 9) // 10)
    body = ""
    for f in range(nf):
        for i in range(10):
            k = f * 10 + i
            c, r = i % 5, i // 5
            if side:
                x, y = 3 + f * (5 * cell + gap) + c * cell, 3 + r * cell
            else:
                x, y = 3 + c * cell, 3 + f * (2 * cell + gap) + r * cell
            body += f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" fill="white" stroke="#222" stroke-width="2"/>'
            if k < total:
                col = RED if k < red else YEL
                body += f'<circle cx="{x+cell/2}" cy="{y+cell/2}" r="{cell*0.36}" fill="{col}" stroke="#222" stroke-width="1.3"/>'
    if side:
        return svg._svg(6 + nf * 5 * cell + (nf - 1) * gap, 6 + 2 * cell, body)
    return svg._svg(6 + 5 * cell, 6 + nf * 2 * cell + (nf - 1) * gap, body)


def blank_frames(n=1, cell=32, gap=10):
    """empty ten frames to draw counters in."""
    return tframes(0, 0, cell, gap).replace('<svg ', '<svg data-write="1" ', 1) if n == 1 else \
        svg.stack(*[tframes(0, 0, cell)] * n, gap=gap).replace('<svg ', '<svg data-write="1" ', 1)


def arrow(h, w=64, label=None, color=TEAL):
    y = h / 2
    body = (f'<line x1="6" y1="{y}" x2="{w-14}" y2="{y}" stroke="{color}" stroke-width="4"/>'
            f'<polygon points="{w-16},{y-9} {w-2},{y} {w-16},{y+9}" fill="{color}"/>')
    if label:
        body += f'<text x="{w/2-4}" y="{y-12}" {_F} font-size="15" font-weight="700" fill="{color}" text-anchor="middle">{label}</text>'
    return svg._svg(w, h, body)


def _h(s):
    import re
    return float(re.search(r'height="([\d.]+)"', s).group(1))


def _mid(s, H):
    """pad an svg vertically so it sits in the middle of height H."""
    import re
    w = float(re.search(r'width="([\d.]+)"', s).group(1)); h = _h(s)
    inner = re.sub(r'^<svg[^>]*>|</svg>$', '', s)
    vb = re.search(r'viewBox="([^"]+)"', s).group(1)
    return svg._svg(w, H, f'<svg x="0" y="{(H-h)/2}" width="{w}" height="{h}" viewBox="{vb}">{inner}</svg>')


def down_arrow(w, h=52, label=None, color=TEAL):
    x = w / 2
    body = (f'<line x1="{x}" y1="4" x2="{x}" y2="{h-14}" stroke="{color}" stroke-width="4"/>'
            f'<polygon points="{x-9},{h-16} {x+9},{h-16} {x},{h-2}" fill="{color}"/>')
    if label:
        body += f'<text x="{x+14}" y="{h/2+6}" {_F} font-size="17" font-weight="700" fill="{color}">{label}</text>'
    return svg._svg(w, h, body)


def _w(s):
    import re
    return float(re.search(r'width="([\d.]+)"', s).group(1))


def _ctr(s, W):
    """pad an svg horizontally so it sits in the middle of width W."""
    import re
    w = _w(s); h = _h(s)
    inner = re.sub(r'^<svg[^>]*>|</svg>$', '', s)
    vb = re.search(r'viewBox="([^"]+)"', s).group(1)
    return svg._svg(W, h, f'<svg x="{(W-w)/2}" y="0" width="{w}" height="{h}" viewBox="{vb}">{inner}</svg>')


def pair(a, b, label=None, write=False, v=False):
    """before -> after, with an arrow between. v=True stacks them (before on top) for half-width cells."""
    if v:
        W = max(_w(a), _w(b))
        out = svg.stack(_ctr(a, W), down_arrow(W, 52, label), _ctr(b, W), gap=4)
        return out.replace('<svg ', '<svg data-write="1" ', 1) if write else out
    H = max(_h(a), _h(b))
    out = svg.side_by_side(_mid(a, H), arrow(H, 70 if label else 64, label), _mid(b, H), gap=10)
    return out.replace('<svg ', '<svg data-write="1" ', 1) if write else out


def two_way(a, b):
    """a <-> b with 'double' on the top arrow and 'halve' on the bottom one: they undo each other."""
    H = max(_h(a), _h(b)) + 20; w = 90; y1, y2 = H / 2 - 12, H / 2 + 12  # +20 keeps both labels inside the picture
    body = (f'<line x1="6" y1="{y1}" x2="{w-14}" y2="{y1}" stroke="{TEAL}" stroke-width="4"/>'
            f'<polygon points="{w-16},{y1-8} {w-2},{y1} {w-16},{y1+8}" fill="{TEAL}"/>'
            f'<text x="{w/2}" y="{y1-10}" {_F} font-size="15" font-weight="700" fill="{TEAL}" text-anchor="middle">double</text>'
            f'<line x1="14" y1="{y2}" x2="{w-6}" y2="{y2}" stroke="{BLUE}" stroke-width="4"/>'
            f'<polygon points="16,{y2-8} 2,{y2} 16,{y2+8}" fill="{BLUE}"/>'
            f'<text x="{w/2}" y="{y2+24}" {_F} font-size="15" font-weight="700" fill="{BLUE}" text-anchor="middle">halve</text>')
    return svg.side_by_side(_mid(a, H), svg._svg(w, H, body), _mid(b, H), gap=8)


def halves(n, r=13, gap=34, color=RED, show=True):
    """n counters dealt into 2 equal boxes, one above the other (2 equal parts).
    show=False leaves the boxes empty for students to draw in."""
    per = n // 2
    bw = 16 + per * gap; bh = 2 * r + 18
    body = ""
    for b in range(2):
        y = 3 + b * (bh + 12)
        body += f'<rect x="3" y="{y}" width="{bw}" height="{bh}" rx="10" fill="#fff8e1" stroke="#222" stroke-width="2"/>'
        if show:
            for i in range(per):
                body += f'<circle cx="{3+8+gap/2+i*gap}" cy="{y+bh/2}" r="{r}" fill="{color}" stroke="#222" stroke-width="1.3"/>'
    out = svg._svg(bw + 6, 2 * bh + 18, body)
    return out if show else out.replace('<svg ', '<svg data-write="1" ', 1)


def cubes_box(n, s=30, color=BLUE, w=None):
    """a row of n cubes in a rounded box; n=0 gives an empty box of width w to draw in."""
    bw = w or (24 + n * (s + 8) - 8)
    body = f'<rect x="3" y="3" width="{bw}" height="{s+30}" rx="12" fill="white" stroke="#222" stroke-width="2"/>'
    for i in range(n):
        body += f'<rect x="{15+i*(s+8)}" y="18" width="{s}" height="{s}" fill="{color}" stroke="#222" stroke-width="1.6"/>'
    return svg._svg(bw + 6, s + 36, body)


def rods(n, s=12):
    return svg.side_by_side(*[svg.rod(10, s)] * n, gap=6)


def two_groups(a, b, r=11, gap=30):
    """two boxes of counters, one above the other, drawn flat (one svg) so it scales cleanly."""
    bw = 12 + max(a, b) * gap; bh = 2 * r + 16
    body = ""
    for k, n in enumerate((a, b)):
        y = 3 + k * (bh + 10)
        body += f'<rect x="3" y="{y}" width="{bw}" height="{bh}" rx="9" fill="#fff8e1" stroke="#222" stroke-width="2"/>'
        for i in range(n):
            body += f'<circle cx="{3+6+gap/2+i*gap}" cy="{y+bh/2}" r="{r}" fill="{BLUE}" stroke="#222" stroke-width="1.3"/>'
    return svg._svg(bw + 6, 2 * bh + 16, body)


def labelled(label, s):
    """a big letter label (A, B) to the left of a picture."""
    H = _h(s)
    lab = svg._svg(34, H, f'<text x="6" y="{H/2+10}" {_F} font-size="28" font-weight="700">{label}</text>')
    return svg.side_by_side(lab, s, gap=4)


def frame(t):
    return f'<p class="frame">{t}</p>'


SP = "&nbsp;" * 7


def roomy(pic):
    """mark a key picture so the sheet gives it the bigger minimum height (students may circle or tick on it)."""
    return pic if 'data-write' in pic[:200] else pic.replace('<svg ', '<svg data-write="1" ', 1)


def pw(pic, work):
    """picture left, writing right, inside the work (sheet only: slides drop the picture, as exit slides show text only)."""
    return (f'<div class="pw"><div class="vis" style="flex:1 1 0">{pic}</div>'
            f'<div class="pwork" style="flex:1.25 1 0">{work}</div></div>')


L = dict(
    id="G2_Doubling_and_halving", warm_h=30, check_h=48,
    tools=["tenframe", "counters", "cube", "rod", "numberline"],
    grade="Grade 2",
    title="Doubling and halving",
    ican="I can double a number (× 2) and halve a number (÷ 2).",
    ccss="2.OA.C.3, 3.OA.A.1, 3.OA.A.2",
    wrm="WRM Year 2 · Spring Block 2 · Step 11",
    prereq=[
        dict(q=f'<p class="big">16 ÷ 2 = {SBOX}</p>', a="8", slide="16 ÷ 2 = ___"),
        dict(q=f'<p class="big">6 + 6 = {SBOX}</p>', a="12", slide="6 + 6 = ___"),
        dict(q=f'Are the 2 parts <b>equal</b>?<div class="vis">{two_groups(4, 3)}</div>{yes_no()}',
             a="No (4 and 3)", slide="Are the 2 parts equal? 4 counters and 3 counters."),
    ],
    intro=dict(
        vocab=[("double", "the same amount again (× 2)"), ("half", "one of 2 equal parts (÷ 2)"), ("inverse", "it undoes")],
        svg=two_way(tframes(3), tframes(3, 3)),
        rule="Double: add the same amount again. Double 3 = 3 + 3 = 6. Half: split into 2 equal parts. Half of 6 = 3.",
        stem="Double ___ is ___.  Half of ___ is ___.",
    ),
    ido=[
        dict(prompt="Double 4.", svg=pair(tframes(4), tframes(4, 4), "double", v=True),
             work=frame(f'4 + 4 = {BOX}') + frame(f'4 × 2 = {BOX}') + frame(f'Double 4 = {BOX}'),
             a="4 + 4 = 8, 4 × 2 = 8, double 4 = 8",
             notes="DO: Point to the 4 red counters. SAY: 'Double means the same amount again.' Add 4 yellow counters, one at a time. SAY: '4 and 4 more. 4 + 4 = 8. That is 2 groups of 4: 4 × 2 = 8. Double 4 is 8.' ASK: 'Did we add 2, or the same amount again?'"),
        dict(prompt="Half of 8.", svg=pair(tframes(8), halves(8), "halve", v=True),
             work=frame(f'8 ÷ 2 = {BOX}') + frame(f'Halve 8 = {BOX}'),
             a="8 ÷ 2 = 4, half of 8 = 4",
             notes="DO: Deal the 8 counters one by one into 2 boxes: 'one for you, one for you.' SAY: 'Are the 2 parts equal? Yes: 4 and 4. Half of 8 is 4. 8 ÷ 2 = 4.' ASK: 'Is half of 8 the same as 8 take away 2?' (No: 8 - 2 = 6.)"),
    ],
    wedo=[
        dict(prompt="Which picture shows doubling? Circle A or B.",
             svg=svg.stack(labelled("A", pair(tframes(3), tframes(3, 3))), labelled("B", pair(tframes(3), tframes(3, 2))), gap=18),
             work=choices(["A", "B"]), a="A (3 and 3 more = 6). B only adds 2.",
             notes="ASK: 'In A, how many red? How many yellow? Same amount again?' Then B: '3 red, 2 yellow. Is that the same amount again?' Students point, then say: 'A shows doubling. B adds 2.'"),
        dict(prompt="Double 6.", svg=pair(tframes(6), tframes(6, 6), "double", v=True),
             work=frame(f'6 + 6 = {BOX}') + frame(f'6 × 2 = {BOX}') + frame(f'Double 6 = {BOX}'),
             a="6 + 6 = 12, 6 × 2 = 12, double 6 = 12",
             notes="Partners: A says 'double 6 is 6 + 6', B says 'that is 6 × 2'. Count the counters together to check: 12."),
        dict(prompt="Half of 12. Then find the missing number.", svg=pair(tframes(12), halves(12, r=11, gap=28), "halve", v=True),
             work=frame(f'12 ÷ 2 = {BOX}') + frame(f'Double {BOX} = 12'),
             a="12 ÷ 2 = 6, so double 6 = 12",
             notes="Deal the 12 counters into 2 boxes together: 'one for you, one for you.' ASK: 'Are the 2 parts equal?' Choral: 'Half of 12 is 6. 12 ÷ 2 = 6.' THINK ALOUD: 'Double what is 12? Halving undoes doubling. Half of 12 is 6, so double 6 is 12.'"),
        dict(prompt="Double 4 is 8. So what is double 40?", svg=pair(rods(4), rods(8), "double"),
             work=frame(f'Double 4 = {BOX}') + frame(f'Double 40 = {BOX}'),
             a="Double 4 = 8, so double 40 = 80",
             notes="SAY: '4 tens. Double it: 8 tens. 8 tens is 80.' Cold call: 'Double 3 is 6, so double 30 is?' (60)."),
    ],
    youdo=[
        dict(stars=1, prompt="Draw the double. Complete.", svg=pair(cubes_box(5), cubes_box(0, w=310), write=True, v=True),
             work=frame(f'Double 5 = {BOX}'), a="Draw 5 more cubes (10 in all). Double 5 = 10"),
        dict(stars=1, prompt="Complete. Double 7 is 7 + 7.",
             work=frame(f'Double 7 = {BOX} × 2') + frame(f'Double 7 = {BOX}'), a="7 · 14"),
        dict(stars=1, prompt="Draw counters to show half of 6.", svg=pair(tframes(6), halves(6, show=False), "halve", write=True),
             work=frame(f'Halve 6 = {BOX}'), a="3 in each box. Half of 6 = 3"),
        dict(stars=2, prompt="Majid says half of 18 is 16. Is Majid correct?",
             svg=svg.stack(svg.speech("Majid", "Half of 18 is 16.", 200), tframes(18), gap=10),
             work=yes_no() + frame(f'Halve 18 = {BOX}'), a="No. Majid took away 2. Half of 18 = 9"),
        dict(stars=2, prompt="Complete.",
             work=frame(f'14 ÷ 2 = {BOX}') + frame(f'Halve 4 = {BOX}'), a="7 · 2"),
        dict(stars=2, prompt="Work out.",
             work=frame(f'Double 20 = {BOX}') + frame(f'Halve 60 = {BOX}') + frame(f'Double 50 = {BOX}'), a="40 · 30 · 100"),
        dict(stars=3, prompt="Is Joud correct?",
             svg=svg.stack(svg.speech("Saad", "Half of my number is 4.", 200), svg.speech("Joud", "Saad's number is 2.", 200), gap=8),
             work=yes_no() + frame(f'Saad\'s number is {BOX}'), a="No. Joud halved 4. Double 4 = 8, so Saad's number is 8"),
        dict(stars=3, prompt="Find the missing numbers.",
             work=frame(f'Double {BOX} = 10') + frame(f'Halve {BOX} = 10') + frame(f'Double {BOX} = 20'), a="5 · 20 · 10"),
    ],
    exit=[
        dict(wide=True, prompt="Double 8.",
             work=pw(pair(tframes(8), blank_frames(2), "double", v=True), frame(f'8 + 8 = {BOX}') + frame(f'8 × 2 = {BOX}') + frame(f'Double 8 = {BOX}')),
             a="8 + 8 = 16, 8 × 2 = 16, double 8 = 16"),
        dict(wide=True, prompt="Half of 10.",
             work=pw(pair(tframes(10), halves(10, r=12, gap=30, show=False), "halve", v=True), frame(f'10 ÷ 2 = {BOX}') + frame(f'Halve 10 = {BOX}')),
             a="10 ÷ 2 = 5, half of 10 = 5"),
    ],
)

# ---------- Guide D (Y2 Spr B2 Step 11), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y2 · Spring · Block 2 · Step 11 · Doubling and halving"
L["guide_url"] = "https://drive.google.com/file/d/1HKzE47va5dWHzDhqmRlJIZN-eDhxWxvd/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>Doubling means × 2 (add the same amount again) and halving means ÷ 2 (split into 2 equal parts), and doubling and halving undo each other: “Double ___ is ___.” · “Half of ___ is ___.”</p>
<div class="dnm"><b>Do not miss:</b> double = × 2, the same amount again (not + 2). Half = ÷ 2, 2 equal parts (not - 2). They undo each other.</div>
<h4>Key model</h4><p>Ten frames: fill the same amount again to double; deal the counters into 2 equal boxes to halve.</p>
<h4>Avoid</h4><p>Halving odd numbers (no equal whole parts yet). Teaching “half” as a fraction of a shape here.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: add facts, place value, money in dirhams, time.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>A ÷ 2 fact: 16 ÷ 2.</li><li>Add a number to itself: 6 + 6.</li><li>Equal parts: “Are the two parts equal?”</li></ul>
<div class="dnm"><b>Gate:</b> if students cannot recall × 2 / ÷ 2 facts or add a number to itself, doubling and halving have no anchor. Secure these first: rehearse on a 2s track and run the instructional assistant pre-teach.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>double</b> = the same amount again (× 2)</li><li><b>half</b> = one of 2 equal parts (÷ 2)</li><li><b>inverse</b> = it undoes</li></ul>
<h4>Teacher words</h4><ul><li>“Does this show doubling? How do you know?”</li><li>“Doubling is the same amount again. Is that adding 2?”</li><li>“Are the two parts equal? Then it is halved.”</li><li>“You know double 4 is 8. So what is double 40?”</li></ul>
<h4>Routine</h4><p>See it, touch it, say it, write it. Rehearse the stem: choral, partner, on your own.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Double with a ten frame: the same amount again.</li><li>Write it as + same and as × 2.</li><li>Halve: deal into 2 equal parts; write ÷ 2.</li></ol><p>In We Do, link them: half of 12 is 6, so double 6 = 12 (halving undoes doubling).</p>
<h4>Watch for</h4><ul><li><b>Doubles by adding 2:</b> “Double is the same amount again. Show 4, then 4 more.”</li><li><b>Halves by taking 2 away:</b> “Split into 2 equal groups. How many in one?”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A says the double or half, partner B says it as × 2 or ÷ 2; swap.</p>
<h4>Watch for</h4><ul><li><b>Halves unequally:</b> “Deal one by one until both parts match.”</li><li><b>Stuck on double 40:</b> “Use double 4, then the same with tens.”</li></ul>
<h4>If stuck</h4><p>Forced choice: “Doubling or adding 2?” · “Halving or taking 2?” Then “How do you know?”</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep ten frames and counters on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: double = × 2 and half = ÷ 2 with a ten frame, and the inverse link. Leave double 20 / half of 60 and the ★★★ missing numbers until the concrete model is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>Double 8 = 16: 8 + 8 and 8 × 2. Shows: doubling as + same and × 2.</li><li>Half of 10 = 5: 10 ÷ 2 = 5. Shows: halving as ÷ 2 into 2 equal parts.</li></ul>
<h4>Show call</h4><p>Show “Double ? = 18”. “How can halving help you find the missing number?” Draw out double and halve as inverses.</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: the 4 warm-up boxes and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“Double ___ is ___. It is ___ × 2.” “Half of ___ is ___. It is ___ ÷ 2.” “Halving undoes doubling.”</p><h4>Support</h4><p>Keep ten frames, counters and cubes on the tables.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier, 3 and 4 harder.",
    ell="Read each box aloud once. Point to the key word.", tier2="Have ten frames, base 10 blocks, play dirham coins and a clock on the table.",
    watch="Students who stop at box 1. Response: “Do box 2 next. Then try box 3.”")
for p, g in zip(L["prereq"], [
    _gd(point="Recall a ÷ 2 fact.", say="“16 ÷ 2? How do you know?”",
        ell="Read “÷ 2” as “shared into 2”. Frame: “16 shared into 2 is ___.”",
        tier2="Count in 2s on fingers or along a 2s number track, or deal 16 counters into 2 cups.",
        watch="Writing 14 (16 take away 2). Response: “Share 16 into 2 equal groups. How many in one?”",
        stuck="Gate: if × 2 and ÷ 2 facts are not secure, rehearse on a 2s track and run the instructional assistant pre-teach first."),
    _gd(point="Add a number to itself.", say="“6 + 6? How do you know?”",
        ell="Show 6 fingers and 6 fingers: “6 and 6 more.” Frame: “6 and 6 is ___.”",
        tier2="Build both numbers on ten frames and count all.",
        watch="6 + 6 = 8 (adding 2). Response: “Add 6, not 2. Show me 6 and 6 more.”"),
    _gd(point="Equal means the same number in each part.", say="“Are the two parts equal? How do you know?”",
        ell="Point to each part and say “equal” or “not equal”. Gesture equal with two flat level hands.",
        tier2="Line up the two groups one to one so the extra counter stands out.",
        watch="Saying yes because there are 2 parts. Response: “Count each part. Are they the same?”"),
]): p["guide"] = g
L["learn_guide"] = _gd(point="Doubling is the same amount again (× 2). Halving is 2 equal parts (÷ 2). One undoes the other.",
                       ell="Pre-teach 3 words only: double, half, inverse. Say each word, students repeat, point to the picture.",
                       student="“Double ___ is ___.” “Half of ___ is ___.” Rehearse: choral, partner, on your own.",
                       tier2="Model before procedure: fill a ten frame, then the same again to double; deal counters into 2 boxes to halve. Keep the before and after visible.")
for p, g in zip(L["ido"], [
    _gd(point="Double = the same amount again = + same = × 2.", say="“Double 4: 4 and 4 more. 4 + 4 = 8. 4 × 2 = 8.”",
        student="“Double 4 is 8. It is 4 × 2.”",
        ell="Point to the red 4, then the yellow 4: “same again”. Students echo the stem twice.",
        tier2="Build 4 on a ten frame, then 4 more on a second frame before writing.",
        watch="Doubling is not adding 2. Response: “Is 4 to 6 doubling? No, that is + 2.”"),
    _gd(point="Half = 2 equal parts = ÷ 2.", say="“Deal them: one for you, one for you. Are the 2 parts equal?”",
        student="“Half of 8 is 4. It is 8 ÷ 2.”",
        ell="Pre-teach “deal” by dealing cards. Gesture “half” with a hand cutting down the middle.",
        tier2="Students deal real counters into 2 boxes.",
        watch="Halving by taking away 2 (half of 8 = 6). Response: “Split into 2 equal groups. How many in one?”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="Doubling is the same amount again, not adding 2.", say="“Does this show doubling? How do you know?”",
        student="“A shows doubling: 3 and 3 more. B adds 2.”",
        ell="Point to A and B. Frame: “___ shows doubling because ___.”",
        tier2="Cover the red counters in each picture and count the yellow: is it 3?",
        watch="Choosing B because it got bigger. Response: “Count the yellow counters. Same as the red?”",
        stuck="Forced choice: “Doubling or adding 2?”"),
    _gd(point="Double 6 as + same and × 2.", say="“Say it as an add. Now as a times.”", student="“Double 6 is 12. It is 6 × 2.”",
        ell="Partners say the stem together, then one alone.",
        tier2="Two ten frames: fill 6, then 6 more.",
        watch="Writing 6 × 2 = 8. Response: “6 × 2 is 6 and 6 more. Count both frames.”"),
    _gd(point="Half of 12 as ÷ 2, then the inverse: halving undoes doubling, so double 6 = 12.", say="“Are the two parts equal? Then it is halved. Which undoes doubling?”",
        student="“Half of 12 is 6. Halving undoes doubling, so double 6 is 12.”",
        ell="Gesture: hands apart for double, hands together for halve. Pre-teach “undo”.",
        tier2="Deal 12 counters into 2 boxes, then push them back together to show double 6.",
        watch="Unequal parts (7 and 5): “Deal one by one until both parts match.” Doubling 12 for the missing number: “Double makes it bigger. We need a smaller number.”"),
    _gd(point="Scale a known fact: double 4 = 8, so double 40 = 80.", say="“You know double 4 is 8. So what is double 40?”",
        student="“4 tens doubled is 8 tens. Double 40 is 80.”",
        ell="Say “tens” as you point to each rod. Frame: “Double 4 tens is ___ tens.”",
        tier2="Use tens rods: 4 rods, then 4 more.",
        watch="Writing 44 or 48. Response: “Count the rods. 8 tens is…?”",
        stuck="Say it in tens: “double 4 tens is 8 tens.”"),
]): p["guide"] = g
# sheet order: Double 6, Half of 12, Double 40 (builds on double 4 from I Do), then "which shows doubling"
L["wedo"] = [L["wedo"][i] for i in (1, 2, 3, 0)]   # 27 Nov: Double 40 before "which shows doubling" (the last We Do is the first to leave the sheet)
for p, g in zip(L["youdo"], [
    _gd(point="Draw the same amount again.",
        steps="1. Count the cubes: 5. 2. Draw the same number again. 3. Count all of them.",
        tell="“Double means the same again. Draw exactly 5 more.”",
        ell="Frame: “Double 5 is ___.” Say it, then write it.",
        tier2="Build 5 cubes, copy it with 5 more, then draw.",
        watch="Drawing 2 cubes (5 + 2 = 7). Response: “Count what you drew. Is it the same as 5?”"),
    _gd(point="Double as + same and × 2.",
        steps="1. Read “7 + 7”. 2. Write it as 7 × 2. 3. Work out the answer.",
        tell="“Double 7 means 7 + 7, and that is 7 × 2.”",
        ell="Students read each line aloud: “Double 7 is 7 times 2.”",
        tier2="Show 7 and 7 on two ten frames.",
        watch="Writing 2 in the first box (2 × 2). Response: “What are we doubling? Put that number first.”"),
    _gd(point="Deal into 2 equal parts.",
        steps="1. Count the counters: 6. 2. Deal one in each box, again and again. 3. Count one box.",
        tell="“Both boxes must have the same number.”",
        ell="Pre-teach “deal”. Frame: “Half of 6 is ___.”",
        tier2="Deal real counters one by one into 2 boxes first.",
        watch="Unequal parts (4 and 2). Response: “Are they equal? Move one across.”"),
    _gd(point="★★ Half is not take away 2.", student="“Majid is wrong. Majid took away 2. Half of 18 is 9.”",
        steps="1. Share 18 into 2 equal groups. 2. Count one group. 3. Compare with Majid. 4. Is Majid correct?",
        tell="“Look at what Majid did. Halving is sharing into 2, not taking away.”",
        ell="Pre-teach “correct” = right. Frame: “Majid is not correct because ___.”",
        tier2="Deal 18 counters into 2 boxes.",
        watch="Agreeing with Majid because 16 is smaller. Response: “Is 16 one of 2 equal parts of 18?”",
        reveals="Whether the student halves or subtracts 2."),
    _gd(point="★★ Half as ÷ 2.",
        steps="1. Half means ÷ 2. 2. Share the number into 2 equal parts. 3. Check: double your answer.",
        tell="“Check each one: double the answer to get back.”",
        ell="Read “÷ 2” as “shared into 2”. Frame: “Half of 14 is ___.”",
        tier2="Build 14 on two ten frames, then deal into 2 boxes.",
        watch="Half of 14 = 12 (taking 2). Response: “Double 12 is 24, not 14. Share it.”"),
    _gd(point="★★ Scale with tens: double 2 tens, half of 6 tens.", say="“Double 2 is 4, so double 20 is?”",
        steps="1. Say it in tens: 20 is 2 tens. 2. Double or halve the tens. 3. Write the number.",
        tell="“Use the small fact: double 2, half of 6, double 5. Then make it tens.”",
        ell="Frame: “Double 2 tens is ___ tens.”",
        tier2="Use tens rods to build each number.",
        watch="Writing 22 for double 20. Response: “2 tens and 2 tens is how many tens?”",
        reveals="Uses a known fact with tens. Skip if overloaded."),
    _gd(point="★★★ Joud halved when Joud should double: halving undoes doubling.", say="“Which undoes which? Double makes bigger, half makes smaller.”",
        student="“Joud is wrong. Double 4 is 8. Saad's number is 8.”",
        steps="1. Half of Saad's number is 4. 2. To go back, double 4. 3. Compare with Joud's 2.",
        tell="“Saad's number is bigger than 4, because half of it is 4.”",
        ell="Frame: “Half of ___ is 4, so Saad's number is ___.”",
        tier2="Deal 8 counters into 2 boxes to show half is 4. Try Joud's 2: half of 2 is 1.",
        watch="Agreeing with Joud. Response: “Check: half of 2 is 1, not 4.”",
        reveals="Whether the student uses the inverse."),
    _gd(point="★★★ Missing numbers: use the inverse.",
        steps="1. Double ___ = 10: halve 10. 2. Half of ___ = 10: double 10. 3. Check each one.",
        tell="“Do the opposite to find the missing number. Then check.”",
        ell="Pre-teach “opposite”: double and half. Frame: “Double ___ is 10.”",
        tier2="Forced choice: “Is it 5 or 20?” Build with counters to check.",
        watch="Double ___ = 10 answered 20 (doubling, not halving). Response: “Double 20 is 40. Try smaller.”",
        reveals="Double and halve as inverses. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="Double 8 as + same and × 2.",
        ell="Students say the stem: “Double 8 is ___.”",
        tier2="Allow counters on the two ten frames.",
        watch="Writing 10. Response: “That is 8 + 2. Double means 8 + 8.”",
        reveals="Doubling as + same and × 2. Students who write 10 are adding 2."),
    _gd(point="Half of 10 as ÷ 2.",
        ell="Students say the stem: “Half of 10 is ___.”",
        tier2="Allow counters to deal into the 2 boxes.",
        watch="Writing 8. Response: “Share into 2 equal parts.”",
        reveals="Halving as ÷ 2 into 2 equal parts. Students who write 8 are taking 2 away."),
]): p["guide"] = g

# ---------- 27 Nov: new design: 4-box spaced warm-up (practice from Grade 1), student intro, intro + pre-loaded tools
# and a visual / concrete support card on every problem ----------
from lessons import coins_svg  # noqa: E402

L["student_intro"] = "In this lesson we will double a number (× 2) and halve a number (÷ 2). Double means the same amount again. Half means 2 equal parts."
L["warm4"] = [
    dict(q='<p class="big">9 + 6 =</p>', a="15", slide="9 + 6 = ___", strand="Add facts", when="fluency", calc=True),
    dict(q=f'Count the tens and ones. Write the number.<div class="vis">{svg.base10(5, 6)}</div><p class="frame">{BOX}</p>', a="56",
         slide="Count the tens and ones. Write the number. ___", strand="Place value", when="last month"),
    dict(q=f'Count the money.<div class="vis">{coins_svg([10, 10, 5, 1], grade="Grade 2")}</div><p class="big">{BOX} dirhams</p>', a="26 dirhams",
         slide="Count the money: 10 dh, 10 dh, 5 dh, 1 dh. ___ dirhams", strand="Money", when="last term"),
    dict(q=f'Write the time.<div class="vis">{svg.clock(7, 30, r=80)}</div><p class="frame">half past {BOX}</p>', a="half past 7",
         slide="Write the time. Half past ___", strand="Time", when="last week"),
]
L["warm"] = [dict(low=w, high=w) for w in L["warm4"]]
L["warm_domains"] = [w["strand"] for w in L["warm4"]]
L["warm4_guides"] = [
    _gd(intro="In this box we add 9 and 6.", steps=["Start at 9.", "Add 1 to make 10.", "Add 5 more: 15."], point="Make 10 first: 6 is 1 and 5, so 9 + 1 = 10 and 10 + 5 = 15.",
        ell="Frame: “9 and 6 make ___.”", tier2="2 ten frames: 9 counters and 6 counters.", watch="Writing 14. Response: “Count on from 9: 10, 11, 12, 13, 14, 15.”",
        tools=[{"k": "tenframe", "count": 9, "count2": 6}],
        support=dict(concrete=["Put 9 counters in a ten frame.", "Move 1 of the 6 to fill it.", "10 and 5 more: 15."], visual=["Draw a number line.", "Jump 1 from 9 to 10, then 5 to 15."],
                     say="“Make 10 first.”", ideas="Link: 10 + 6 = 16, so 9 + 6 is 1 less: 15.",
                     tools=[{"k": "numberline", "from": 0, "to": 20, "step": 1, "labels": "all", "jumps": [[9, 10, "+1"], [10, 15, "+5"]]}])),
    _gd(intro="In this box we count tens and ones.", steps=["Count the rods in 10s: 10, 20, 30, 40, 50.", "Count on the cubes: 51, 52 ... 56.", "Write 56."],
        point="Each rod is 1 ten. 5 tens and 6 ones is 56.", ell="Frame: “5 tens and 6 ones is ___.”", tier2="Build it with real rods and cubes.",
        watch="Writing 65 (ones first). Response: “Tens first. How many tens?”", tools=[{"k": "bundles", "tens": 5, "ones": 6}],
        support=dict(concrete=["Build 5 rods and 6 cubes.", "Count rods in 10s, then cubes in 1s."], visual=["Draw a tens and ones chart.", "Write 5 under T and 6 under O."],
                     say="“5 tens, 6 ones: 56.”", ideas="Ask: what is 10 more? (66)", tools=[{"k": "pvchart", "cols": ["T", "O"], "digits": 56}])),
    _gd(intro="In this box we count dirham coins.", steps=["Start with the biggest: 10, 20.", "Add 5: 25.", "Add 1: 26."], point="Count on from the biggest coin so we count fewer steps.",
        ell="Frame: “There are ___ dirhams.”", tier2="Real or paper coins to touch.", watch="Writing 4 (counts coins). Response: “Read each coin.”",
        tools=[{"k": "coins", "coins": [10, 10, 5, 1], "grade": "Grade 2"}],
        support=dict(concrete=["Lay out 10 dh, 10 dh, 5 dh, 1 dh.", "Touch each coin and count on: 10, 20, 25, 26."], visual=["Draw a number line.", "Jump 10, 10, 5, 1."],
                     say="“Count on from the biggest coin.”", ideas="Ask: which coins make 26 another way?",
                     tools=[{"k": "numberline", "from": 0, "to": 30, "step": 1, "labels": "all", "jumps": [[0, 10, "+10"], [10, 20, "+10"], [20, 25, "+5"], [25, 26, "+1"]]}])),
    _gd(intro="In this box we read the time.", steps=["The long hand points to 6: half past.", "The short hand is between 7 and 8.", "Half past 7."],
        point="The long hand on 6 is half way round: half an hour past 7.", ell="Frame: “It is half past ___.”", tier2="Use a real clock; move the long hand from 12 to 6.",
        watch="Writing half past 8. Response: “The short hand has passed 7, not 8 yet.”", tools=[{"k": "clock", "time": "7:30"}],
        support=dict(concrete=["Set a clock to 7 o’clock.", "Move the long hand half way round to 6."], visual=["Draw a clock. Shade half the face from 12 to 6."],
                     say="“Half past 7.”", ideas="Fold a paper circle in half to show half an hour.", tools=[{"k": "clock", "time": "7:30"}])),
]

TF_ = lambda n, n2=0: {"k": "tenframe", "count": n, "count2": n2} if n + n2 <= 10 else {"k": "tenframe", "count": n, "count2": n2, "frames": 2}
EG = lambda g, e: {"k": "equalgroups", "groups": g, "each": e, "total": g * e}
DBL = lambda n: dict(concrete=[f"Make {n} with counters.", f"Make {n} more beside it.", f"Count all: {2 * n}."],
                     visual=[f"Draw {n} dots in red and {n} dots in yellow.", f"Count all: {2 * n}."],
                     say=f"“Double {n} is {n} + {n}. It is {n} × 2.”", tools=[TF_(n, n), EG(2, n)],
                     ideas=f"Doubles make even numbers: {2 * n} splits into 2 equal parts.")
HLF = lambda n: dict(concrete=[f"Take {n} counters.", "Deal them into 2 cups: one for you, one for you.", f"Count one cup: {n // 2}."],
                     visual=[f"Draw {n} dots.", "Draw a line to split them into 2 equal groups.", f"Count one group: {n // 2}."],
                     say=f"“Half of {n} is {n // 2}. {n} ÷ 2 = {n // 2}.”", tools=[EG(2, n // 2), TF_(n)],
                     ideas=f"Check: double {n // 2} is {n}.")
ROD = lambda a, b, say: dict(concrete=[f"Take {a} ten rods.", "Do the same fact with the rods.", f"Count the rods in 10s: {b}."],
                             visual=["Draw the rods as sticks.", "Count them in 10s."], say=say,
                             tools=[{"k": "bundles", "tens": b // 10, "ones": 0}], ideas="Say the small fact first, then the same with tens.")
plan = {
    "prereq": [("In this problem we share 16 into 2 equal groups.", [EG(2, 8)], HLF(16)),
               ("In this problem we add 6 to itself.", [TF_(6, 6)], DBL(6)),
               ("In this problem we check if 2 parts are equal.", [{"k": "counters", "red": 4, "yellow": 3}],
                dict(concrete=["Make a row of 4 and a row of 3.", "Match them one to one: 1 is left over."], visual=["Draw lines to match the counters.", "One has no partner: not equal."],
                     say="“Equal means the same number in each part.”", tools=[{"k": "counters", "red": 4, "yellow": 3}], ideas="Move 1 counter: can you make them equal? (No: 7 is odd.)"))],
    "ido": [("In this problem we double 4.", [TF_(4, 4), EG(2, 4)], DBL(4)),
            ("In this problem we halve 8.", [EG(2, 4), TF_(8)], HLF(8))],
    "wedo": [("In this problem we double 6.", [TF_(6, 6), EG(2, 6)], DBL(6)),
             ("In this problem we halve 12, then use it to double.", [EG(2, 6), TF_(12)], HLF(12)),
             ("In this problem we use double 4 to find double 40.", [{"k": "bundles", "tens": 8, "ones": 0}], ROD(4, 80, "“Double 4 tens is 8 tens: 80.”")),
             ("In this problem we find the picture that shows doubling.", [TF_(3, 3), TF_(3, 2)],
              dict(concrete=["Make 3 red counters, then 3 yellow: double.", "Make 3 red, then 2 yellow: + 2."], visual=["Count the yellow in A and B.", "Same as the red? That is double."],
                   say="“Double is the same amount again, not + 2.”", tools=[TF_(3, 3), TF_(3, 2)], ideas="Students build their own doubling picture and a +2 picture."))],
    "youdo": [("In this problem we draw the double of 5.", [TF_(5, 5), EG(2, 5)], DBL(5)),
              ("In this problem we write double 7 as × 2.", [TF_(7, 7), EG(2, 7)], DBL(7)),
              ("In this problem we draw half of 6.", [EG(2, 3), TF_(6)], HLF(6)),
              ("In this problem we check Majid's answer for half of 18.", [EG(2, 9), TF_(18)], HLF(18)),
              ("In this problem we halve 14 and 4.", [EG(2, 7), EG(2, 2)], HLF(14)),
              ("In this problem we double and halve tens.", [{"k": "bundles", "tens": 4, "ones": 0}, {"k": "bundles", "tens": 6, "ones": 0}],
               ROD(2, 40, "“Double 2 tens is 4 tens. Half of 6 tens is 3 tens. Double 5 tens is 10 tens: 100.”")),
              ("In this problem we check Joud's answer.", [EG(2, 4)], HLF(8)),
              ("In this problem we find missing numbers with the inverse.", [EG(2, 5), EG(2, 10)],
               dict(concrete=["Double ___ = 10: deal 10 counters into 2 cups: 5.", "Half of ___ = 10: make 10 twice: 20."], visual=["Draw 2 equal bars for each.", "Write the known part, find the missing one."],
                    say="“Do the opposite: halve to undo double, double to undo half.”", tools=[EG(2, 5), EG(2, 10)], ideas="Check each answer by doing the fact forward."))],
    "exit": [("In this problem we double 8.", [TF_(8, 8), EG(2, 8)], DBL(8)),
             ("In this problem we halve 10.", [EG(2, 5), TF_(10)], HLF(10))],
}
for sec, rows in plan.items():
    assert len(rows) == len(L[sec]), (sec, len(rows), len(L[sec]))
    for p, (intro, tools, sup) in zip(L[sec], rows):
        p["guide"] = _gd(intro=intro, tools=tools) + p.get("guide", "") + _gd(support=sup)

# ---------- best tools (best-tools wave G2; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# Two equal groups first (double), sharing into 2 (half), then ten frames.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "tenframe", "count": 9, "count2": 6}, {"k": "numberline", "from": 0, "to": 20, "step": 1, "labels": "all", "jumps": [[9, 10, "+1"], [10, 15, "+5"]]}, {"k": "partwhole", "whole": "?", "parts": [9, 6], "answer": 15}],
        [{"k": "bundles", "tens": 5, "ones": 6}, {"k": "pvchart", "cols": ["T", "O"], "digits": 56}, {"k": "base10", "a": 56, "op": "show"}],
        [{"k": "coins", "coins": [10, 10, 5, 1], "grade": "Grade 2"}, {"k": "numberline", "from": 0, "to": 30, "step": 1, "labels": "all", "jumps": [[0, 10, "+10"], [10, 20, "+10"], [20, 25, "+5"], [25, 26, "+1"]]}, {"k": "hundred", "shade": [10, 20, 25, 26], "window": [1, 30]}],
        [{"k": "clock", "time": "7:30"}, {"k": "fractioncircles", "den": 4, "shaded": 2}],
    ],
    "prereq": [
        [{"k": "equalgroups", "groups": 2, "each": 8, "total": 16}, {"k": "sharemat", "total": 16, "groups": 2, "mode": "share", "answer": 8}, {"k": "tenframe", "count": 16, "count2": 0, "frames": 2}],
        [{"k": "equalgroups", "groups": 2, "each": 6, "total": 12}, {"k": "sharemat", "total": 12, "groups": 2, "mode": "share", "answer": 6}, {"k": "tenframe", "count": 6, "count2": 6, "frames": 2}],
        [{"k": "tenframe", "count": 4, "count2": 3}, {"k": "counters", "red": 4, "yellow": 3}],
    ],
    "ido": [
        [{"k": "equalgroups", "groups": 2, "each": 4, "total": 8}, {"k": "sharemat", "total": 8, "groups": 2, "mode": "share", "answer": 4}, {"k": "tenframe", "count": 4, "count2": 4}],
        [{"k": "equalgroups", "groups": 2, "each": 4, "total": 8}, {"k": "sharemat", "total": 8, "groups": 2, "mode": "share", "answer": 4}, {"k": "tenframe", "count": 8, "count2": 0}],
    ],
    "wedo": [
        [{"k": "equalgroups", "groups": 2, "each": 6, "total": 12}, {"k": "sharemat", "total": 12, "groups": 2, "mode": "share", "answer": 6}, {"k": "tenframe", "count": 6, "count2": 6, "frames": 2}],
        [{"k": "equalgroups", "groups": 2, "each": 6, "total": 12}, {"k": "sharemat", "total": 12, "groups": 2, "mode": "share", "answer": 6}, {"k": "tenframe", "count": 12, "count2": 0, "frames": 2}],
        [{"k": "bundles", "tens": 8, "ones": 0}, {"k": "pvchart", "digits": 80}],
        [{"k": "tenframe", "count": 3, "count2": 3}, {"k": "rekenrek", "beads": 20, "show": 6}],
    ],
    "youdo": [
        [{"k": "equalgroups", "groups": 2, "each": 5, "total": 10}, {"k": "sharemat", "total": 10, "groups": 2, "mode": "share", "answer": 5}, {"k": "tenframe", "count": 5, "count2": 5}],
        [{"k": "equalgroups", "groups": 2, "each": 7, "total": 14}, {"k": "sharemat", "total": 14, "groups": 2, "mode": "share", "answer": 7}, {"k": "tenframe", "count": 7, "count2": 7, "frames": 2}],
        [{"k": "equalgroups", "groups": 2, "each": 3, "total": 6}, {"k": "sharemat", "total": 6, "groups": 2, "mode": "share", "answer": 3}, {"k": "tenframe", "count": 6, "count2": 0}],
        [{"k": "equalgroups", "groups": 2, "each": 9, "total": 18}, {"k": "sharemat", "total": 18, "groups": 2, "mode": "share", "answer": 9}, {"k": "tenframe", "count": 18, "count2": 0, "frames": 2}],
        [{"k": "equalgroups", "groups": 2, "each": 7, "total": 14}, {"k": "sharemat", "total": 14, "groups": 2, "mode": "share", "answer": 7}, {"k": "tenframe", "count": 14, "count2": 0, "frames": 2}],
        [{"k": "bundles", "tens": 4, "ones": 0}, {"k": "pvchart", "digits": 40}],
        [{"k": "equalgroups", "groups": 2, "each": 4, "total": 8}, {"k": "sharemat", "total": 8, "groups": 2, "mode": "share", "answer": 4}, {"k": "tenframe", "count": 8, "count2": 0}],
        [{"k": "equalgroups", "groups": 2, "each": 5, "total": 10}, {"k": "sharemat", "total": 10, "groups": 2, "mode": "share", "answer": 5}, {"k": "array", "rows": 2, "cols": 5}],
    ],
    "exit": [
        [{"k": "equalgroups", "groups": 2, "each": 8, "total": 16}, {"k": "sharemat", "total": 16, "groups": 2, "mode": "share", "answer": 8}, {"k": "tenframe", "count": 8, "count2": 8, "frames": 2}],
        [{"k": "equalgroups", "groups": 2, "each": 5, "total": 10}, {"k": "sharemat", "total": 10, "groups": 2, "mode": "share", "answer": 5}, {"k": "tenframe", "count": 10, "count2": 0}],
    ],
})
# the Visual / concrete support card's own tools: (concrete_tool, visual_tool) per problem
set_support_tools(L, {
    "warm": [
        ({"k": "tenframe", "count": 9, "count2": 6}, {"k": "numberline", "from": 0, "to": 20, "step": 1, "labels": "all", "jumps": [[9, 10, "+1"], [10, 15, "+5"]]}),
        ([{"k": "base10", "a": 56, "op": "show"}, {"k": "bundles", "tens": 5, "ones": 6}], {"k": "pvchart", "cols": ["T", "O"], "digits": 56}),
        ({"k": "coins", "coins": [10, 10, 5, 1], "grade": "Grade 2"}, {"k": "numberline", "from": 0, "to": 30, "step": 1, "labels": "all", "jumps": [[0, 10, "+10"], [10, 20, "+10"], [20, 25, "+5"], [25, 26, "+1"]]}),
        ({"k": "clock", "time": "7:30"}, {"k": "fractioncircles", "den": 4, "shaded": 2}),
    ],
    "prereq": [
        ({"k": "equalgroups", "groups": 2, "each": 8, "total": 16}, {"k": "numberline", "from": 0, "to": 16, "step": 8, "labels": "all", "jumps": [[0, 8, "+8"], [8, 16, "+8"]]}),
        ({"k": "tenframe", "count": 6, "count2": 6, "frames": 2}, {"k": "array", "rows": 2, "cols": 6}),
        ({"k": "counters", "red": 4, "yellow": 3}, {"k": "cube", "towers": [4, 3]}),
    ],
    "ido": [
        ({"k": "tenframe", "count": 4, "count2": 4}, {"k": "array", "rows": 2, "cols": 4}),
        ({"k": "equalgroups", "groups": 2, "each": 4, "total": 8}, {"k": "numberline", "from": 0, "to": 8, "step": 4, "labels": "all", "jumps": [[0, 4, "+4"], [4, 8, "+4"]]}),
    ],
    "wedo": [
        ({"k": "tenframe", "count": 6, "count2": 6, "frames": 2}, {"k": "array", "rows": 2, "cols": 6}),
        ({"k": "equalgroups", "groups": 2, "each": 6, "total": 12}, {"k": "numberline", "from": 0, "to": 12, "step": 6, "labels": "all", "jumps": [[0, 6, "+6"], [6, 12, "+6"]]}),
        ({"k": "bundles", "tens": 8, "ones": 0}, {"k": "bundles", "tens": 8, "ones": 0}),
        ({"k": "tenframe", "count": 3, "count2": 3}, {"k": "tenframe", "count": 3, "count2": 3}),
    ],
    "youdo": [
        ({"k": "tenframe", "count": 5, "count2": 5}, {"k": "array", "rows": 2, "cols": 5}),
        ({"k": "tenframe", "count": 7, "count2": 7, "frames": 2}, {"k": "array", "rows": 2, "cols": 7}),
        ({"k": "equalgroups", "groups": 2, "each": 3, "total": 6}, {"k": "numberline", "from": 0, "to": 6, "step": 3, "labels": "all", "jumps": [[0, 3, "+3"], [3, 6, "+3"]]}),
        ({"k": "equalgroups", "groups": 2, "each": 9, "total": 18}, {"k": "numberline", "from": 0, "to": 18, "step": 9, "labels": "all", "jumps": [[0, 9, "+9"], [9, 18, "+9"]]}),
        ({"k": "equalgroups", "groups": 2, "each": 7, "total": 14}, {"k": "numberline", "from": 0, "to": 14, "step": 7, "labels": "all", "jumps": [[0, 7, "+7"], [7, 14, "+7"]]}),
        ({"k": "bundles", "tens": 4, "ones": 0}, {"k": "bundles", "tens": 4, "ones": 0}),
        ({"k": "equalgroups", "groups": 2, "each": 4, "total": 8}, {"k": "numberline", "from": 0, "to": 8, "step": 4, "labels": "all", "jumps": [[0, 4, "+4"], [4, 8, "+4"]]}),
        ({"k": "equalgroups", "groups": 2, "each": 5, "total": 10}, {"k": "array", "rows": 2, "cols": 5}),
    ],
    "exit": [
        ({"k": "tenframe", "count": 8, "count2": 8, "frames": 2}, {"k": "array", "rows": 2, "cols": 8}),
        ({"k": "equalgroups", "groups": 2, "each": 5, "total": 10}, {"k": "numberline", "from": 0, "to": 10, "step": 5, "labels": "all", "jumps": [[0, 5, "+5"], [5, 10, "+5"]]}),
    ],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 9 + 6 with your number cards.', choices=[14, 15, 16], answer=15, correct_when='Shows 15 (the number cards): 15', tool={'k': 'tenframe', 'count': 9, 'count2': 6}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[55, 56, 57], answer=56, correct_when='Shows 56 (the number cards): 56', tool={'k': 'bundles', 'tens': 5, 'ones': 6}),
        dict(mode='tap', card='word', prompt='Point to how much money.', choices=['16 dirhams', '26 dirhams', '36 dirhams'], answer='26 dirhams', correct_when='Points to or taps 26 dirhams: 26 dirhams', tool={'k': 'coins', 'coins': [10, 10, 5, 1], 'grade': 'Grade 2'}),
        dict(mode='tap', card='word', prompt='Point to the clock that shows the time.', choices=['half past 6', 'half past 7', 'half past 8'], answer='half past 7', correct_when='Points to or taps half past 7: half past 7', tool={'k': 'clock', 'time': '7:30'}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 16 ÷ 2 on your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8', tool={'k': 'equalgroups', 'groups': 2, 'each': 8, 'total': 16}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 6 + 6 with your number cards.', choices=[11, 12, 13], answer=12, correct_when='Shows 12 (the number cards): 12', tool={'k': 'equalgroups', 'groups': 2, 'each': 6, 'total': 12}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: are the 2 parts equal?', choices=['yes', 'no'], answer='no', correct_when='Shows no: No (4 and 3)', tool={'k': 'tenframe', 'count': 4, 'count2': 3}),
    ],
    "ido": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 4 + 4 on your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 4 + 4 = 8, 4 × 2 = 8, double 4 = 8', tool={'k': 'equalgroups', 'groups': 2, 'each': 4, 'total': 8}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 8 ÷ 2 on your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 8 ÷ 2 = 4, half of 8 = 4', tool={'k': 'equalgroups', 'groups': 2, 'each': 4, 'total': 8}),
    ],
    "wedo": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 6 + 6 with your number cards.', choices=[11, 12, 13], answer=12, correct_when='Shows 12 (the number cards): 6 + 6 = 12, 6 × 2 = 12, double 6 = 12', tool={'k': 'equalgroups', 'groups': 2, 'each': 6, 'total': 12}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 12 ÷ 2 on your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 12 ÷ 2 = 6, so double 6 = 12', tool={'k': 'equalgroups', 'groups': 2, 'each': 6, 'total': 12}),
        dict(mode='say', prompt='Tell me your answer.', frame='4 tens doubled is 8 tens. Double 40 is ___.', correct_when='Says it (or points while the adult says it): Double 4 = 8, so double 40 = 80', tool={'k': 'bundles', 'tens': 8, 'ones': 0}),
        dict(mode='tap', card='word', prompt='Which picture shows doubling: point to A or B.', choices=['A', 'B'], answer='A', correct_when='Shows A: A (3 and 3 more = 6). B only adds 2.', tool={'k': 'tenframe', 'count': 3, 'count2': 3}),
    ],
    "youdo": [
        dict(mode='say', prompt='There are 5 cubes: draw 5 more and tell me double 5.', frame='Draw 5 more cubes (___ in all).', correct_when='Says it (or points while the adult says it): Draw 5 more cubes (10 in all). Double 5 = 10', tool={'k': 'equalgroups', 'groups': 2, 'each': 5, 'total': 10}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 7 + 7 with your number cards.', choices=[13, 14, 15], answer=14, correct_when='Shows 14 (the number cards): 7 · 14', tool={'k': 'equalgroups', 'groups': 2, 'each': 7, 'total': 14}),
        dict(mode='build', prompt='Use counters in equal groups to show half of 6.', correct_when='Builds it: 3 in each box. Half of 6 = 3', tool={'k': 'equalgroups', 'groups': 2, 'each': 3, 'total': 6}),
        dict(mode='hold_up', card='yesno', prompt='Majid says half of 18 is 16: show yes or no, is Majid correct?', choices=['yes', 'no'], answer='no', correct_when='Shows no: No. Majid took away 2. Half of 18 = 9', tool={'k': 'equalgroups', 'groups': 2, 'each': 9, 'total': 18}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '14 ÷ 2 = ___', 'choices': [6, 7, 8], 'answer': 7, 'card': 'fingers'}, {'prompt': 'Halve 4 = ___', 'choices': [1, 2, 3], 'answer': 2, 'card': 'fingers'}], correct_when='Says them (or holds up the number cards): 7 · 2', tool={'k': 'equalgroups', 'groups': 2, 'each': 7, 'total': 14}),
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': 'Double 20 = ___', 'choices': [39, 40, 41], 'answer': 40, 'card': 'number'}, {'prompt': 'Halve 60 = ___', 'choices': [29, 30, 31], 'answer': 30, 'card': 'number'}, {'prompt': 'Double 50 = ___', 'choices': [99, 100, 101], 'answer': 100, 'card': 'number'}], correct_when='Says them (or holds up the number cards): 40 · 30 · 100', tool={'k': 'bundles', 'tens': 4, 'ones': 0}),
        dict(mode='hold_up', card='yesno', prompt='Saad says half of his number is 4 and Joud says it is 2: show yes or no, is Joud correct?', choices=['yes', 'no'], answer='no', correct_when="Shows no: No. Joud halved 4. Double 4 = 8, so Saad's number is 8", tool={'k': 'equalgroups', 'groups': 2, 'each': 4, 'total': 8}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'Double ___ = 10', 'choices': [4, 5, 6], 'answer': 5, 'card': 'fingers'}, {'prompt': 'Halve ___ = 10', 'choices': [19, 20, 21], 'answer': 20, 'card': 'number'}, {'prompt': 'Double ___ = 20', 'choices': [9, 10, 11], 'answer': 10, 'card': 'fingers'}], correct_when='Says them (or holds up the number cards): 5 · 20 · 10', tool={'k': 'equalgroups', 'groups': 2, 'each': 5, 'total': 10}),
    ],
    "exit": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 8 + 8 with your number cards.', choices=[15, 16, 17], answer=16, correct_when='Shows 16 (the number cards): 8 + 8 = 16, 8 × 2 = 16, double 8 = 16', tool={'k': 'equalgroups', 'groups': 2, 'each': 8, 'total': 16}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 10 ÷ 2 on your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 10 ÷ 2 = 5, half of 10 = 5', tool={'k': 'equalgroups', 'groups': 2, 'each': 5, 'total': 10}),
    ],
})
